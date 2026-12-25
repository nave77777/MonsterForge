import { Router, type Response } from 'express';
import { z } from 'zod';
import { config } from '../config.js';
import type { AppContext } from '../context.js';
import { HttpError, route } from '../http.js';
import { cookieString, noStore, rateLimit } from './middleware.js';
import { selfView } from './service.js';
import { permissionsFor } from '../privacy/permissions/roles.js';
import { AGE_RULES, AGE_RULES_VERSION } from '../privacy/config/age-rules.js';

const Password = z.string().min(10, 'Use at least 10 characters').max(200);
const Email = z.string().trim().email().max(254);

export const SignupSchema = z.object({
  email: Email,
  password: Password,
  username: z.string().regex(/^[a-z0-9_]{3,24}$/, '3–24 characters: a–z, 0–9 and _'),
  displayName: z.string().trim().min(1).max(40),
  jurisdiction: z.string().max(8),
  birthYear: z.number().int().min(1900).max(new Date().getFullYear()),
  birthMonth: z.number().int().min(1).max(12),
  acceptTerms: z.literal(true),
});

export function authRoutes(ctx: AppContext) {
  const r = Router();
  r.use(noStore);
  const sessionCookie = (res: Response, token: string) =>
    res.append('Set-Cookie', cookieString(ctx.cookies.session, token, { httpOnly: true, secure: ctx.cookies.secure, maxAgeSec: 30 * 86400 }));
  const clearSession = (res: Response) =>
    res.append('Set-Cookie', cookieString(ctx.cookies.session, '', { httpOnly: true, secure: ctx.cookies.secure, maxAgeSec: 0 }));

  // Brute-force protection: per-IP limits on credential endpoints (plus per-account lockout in the service).
  const credLimit = rateLimit({ windowMs: 15 * 60_000, max: 20 });
  const mailLimit = rateLimit({ windowMs: 60 * 60_000, max: 5 });

  r.get('/auth/age-rules', (_req, res) => {
    res.json({ version: AGE_RULES_VERSION, rules: AGE_RULES.map(({ jurisdiction, label }) => ({ jurisdiction, label })) });
  });

  r.get(
    '/auth/me',
    route(async (req, res) => {
      const edition = config.desktop ? 'desktop' : 'web';
      if (req.pendingMfa) return res.json({ user: null, mfaPending: true, edition });
      let user = req.auth?.user;
      if (!user && config.desktop) {
        const local = await ctx.accounts.localProfile(req.client);
        if (local) {
          sessionCookie(res, local.token);
          user = local.user;
        }
      }
      if (!user) return res.json({ user: null, mfaPending: false, edition });
      res.json({ user: selfView(user), permissions: permissionsFor(user.role), mfaPending: false, edition });
    }),
  );

  r.post(
    '/auth/signup',
    credLimit,
    route(async (req, res) => {
      const input = SignupSchema.parse(req.body);
      const { user, token } = await ctx.accounts.signup(input, req.client);
      sessionCookie(res, token);
      res.status(201).json({ user: selfView(user), permissions: permissionsFor(user.role) });
    }),
  );

  r.post(
    '/auth/login',
    credLimit,
    route(async (req, res) => {
      const { email, password } = z.object({ email: Email, password: z.string().min(1).max(200) }).parse(req.body);
      const { user, token, mfaRequired } = await ctx.accounts.login(email, password, req.client);
      sessionCookie(res, token);
      if (mfaRequired) return res.json({ user: null, mfaPending: true });
      res.json({ user: selfView(user), permissions: permissionsFor(user.role), mfaPending: false });
    }),
  );

  r.post(
    '/auth/mfa',
    credLimit,
    route(async (req, res) => {
      if (!req.pendingMfa) throw new HttpError(400, 'no_pending_mfa', 'Sign in with your password first.');
      const { code } = z.object({ code: z.string().min(6).max(20) }).parse(req.body);
      const user = await ctx.accounts.completeMfa(req.pendingMfa.session, code, req.client);
      res.json({ user: selfView(user), permissions: permissionsFor(user.role) });
    }),
  );

  r.post(
    '/auth/logout',
    route(async (req, res) => {
      const s = req.auth?.session ?? req.pendingMfa?.session;
      if (s) {
        await ctx.accounts.sessions().update(s.id, { revokedAt: new Date().toISOString() });
        await ctx.accounts.event(s.userId, 'logout', req.client);
      }
      clearSession(res);
      res.status(204).end();
    }),
  );

  r.post(
    '/auth/password/forgot',
    mailLimit,
    route(async (req, res) => {
      const { email } = z.object({ email: Email }).parse(req.body);
      await ctx.accounts.requestPasswordReset(email, req.client);
      // Same answer whether or not the account exists.
      res.json({ ok: true, message: 'If an account uses that email, a reset link is on its way.' });
    }),
  );

  r.post(
    '/auth/password/reset',
    credLimit,
    route(async (req, res) => {
      const { token, password } = z.object({ token: z.string().min(20).max(200), password: Password }).parse(req.body);
      await ctx.accounts.resetPassword(token, password, req.client);
      clearSession(res);
      res.json({ ok: true, message: 'Password updated. All devices were signed out — sign in with your new password.' });
    }),
  );

  return r;
}
