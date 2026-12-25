/** Account, security, privacy-settings, data-rights and consent endpoints (spec §2–§4). */
import express, { Router } from 'express';
import { z } from 'zod';
import type { AppContext } from '../../context.js';
import { HttpError, route } from '../../http.js';
import { cookieString, noStore, rateLimit, requireAuth } from '../../auth/middleware.js';
import { selfView } from '../../auth/service.js';
import { PrivacySettingsPatch, ProfilePatch } from '../services/settings.js';
import { COOKIE_POLICY_VERSION, ESSENTIAL_COOKIES, OPTIONAL_TECHNOLOGIES } from '../services/consent.js';
import { RETENTION_POLICY_VERSION, RETENTION_SCHEDULE } from '../config/retention.js';
import { COOKIE_CATEGORIES, type DeletionRequest, type ExportRequest } from '../types.js';

const Password = z.string().min(10, 'Use at least 10 characters').max(200);

export function accountRoutes(ctx: AppContext) {
  const r = Router();
  r.use(noStore);

  // ------------------------------------------------------------ profile
  r.patch(
    '/account/profile',
    requireAuth,
    route(async (req, res) => {
      const patch = ProfilePatch.parse(req.body);
      const u = await ctx.settings.updateProfile(req.auth!.user, patch);
      res.json({ user: selfView(u!), message: 'Profile updated.' });
    }),
  );

  r.put(
    '/account/avatar',
    requireAuth,
    express.raw({ type: ['image/png', 'image/jpeg', 'image/webp'], limit: '1mb' }),
    route(async (req, res) => {
      if (!Buffer.isBuffer(req.body)) throw new HttpError(400, 'invalid_image', 'Send the image as PNG, JPEG or WebP.');
      await ctx.settings.setAvatar(req.auth!.user, req.body);
      res.json({ message: 'Profile picture updated.' });
    }),
  );

  r.delete(
    '/account/avatar',
    requireAuth,
    route(async (req, res) => {
      await ctx.settings.removeAvatar(req.auth!.user);
      res.json({ message: 'Profile picture removed.' });
    }),
  );

  // ------------------------------------------------------------ credentials & security
  const sensitive = rateLimit({ windowMs: 15 * 60_000, max: 15 });

  r.post(
    '/account/password',
    requireAuth,
    sensitive,
    route(async (req, res) => {
      const { current, next } = z.object({ current: z.string().min(1).max(200), next: Password }).parse(req.body);
      await ctx.accounts.changePassword(req.auth!.user, current, next, req.auth!.session, req.client);
      res.json({ message: 'Password changed. Your other devices were signed out.' });
    }),
  );

  r.post(
    '/account/email',
    requireAuth,
    sensitive,
    route(async (req, res) => {
      const { password, email } = z.object({ password: z.string().min(1).max(200), email: z.string().trim().email().max(254) }).parse(req.body);
      await ctx.accounts.changeEmail(req.auth!.user, password, email, req.client);
      res.json({ message: 'Email updated. A notice was sent to your previous address.' });
    }),
  );

  r.get(
    '/account/sessions',
    requireAuth,
    route(async (req, res) => {
      const rows = await ctx.accounts.listSessions(req.auth!.user.id);
      res.json(rows.map((s) => ({ id: s.id, createdAt: s.createdAt, lastSeenAt: s.lastSeenAt, approximateNetwork: s.ipPrefix, browser: s.userAgent, current: s.id === req.auth!.session.id })));
    }),
  );

  r.delete(
    '/account/sessions/:id',
    requireAuth,
    route(async (req, res) => {
      await ctx.accounts.revokeSession(req.auth!.user.id, req.params.id, req.client);
      res.json({ message: 'Session signed out.' });
    }),
  );

  r.post(
    '/account/sessions/revoke-all',
    requireAuth,
    route(async (req, res) => {
      const { includeCurrent } = z.object({ includeCurrent: z.boolean().default(true) }).parse(req.body ?? {});
      await ctx.accounts.revokeAll(req.auth!.user.id, req.client, includeCurrent ? undefined : req.auth!.session.id);
      if (includeCurrent) res.append('Set-Cookie', cookieString(ctx.cookies.session, '', { httpOnly: true, secure: ctx.cookies.secure, maxAgeSec: 0 }));
      res.json({ message: includeCurrent ? 'Signed out everywhere.' : 'Signed out all other devices.' });
    }),
  );

  r.get(
    '/account/security-events',
    requireAuth,
    route(async (req, res) => {
      const rows = await ctx.accounts.events().find({ userId: req.auth!.user.id });
      res.json(rows.sort((a, b) => b.createdAt.localeCompare(a.createdAt)).slice(0, 50).map(({ id, type, createdAt, ipPrefix, detail }) => ({ id, type, createdAt, approximateNetwork: ipPrefix, detail })));
    }),
  );

  r.post(
    '/account/mfa/setup',
    requireAuth,
    route(async (req, res) => {
      if (req.auth!.user.mfa.enabled) throw new HttpError(409, 'mfa_enabled', 'Two-step sign-in is already on.');
      res.json(await ctx.accounts.beginMfa(req.auth!.user));
    }),
  );

  r.post(
    '/account/mfa/confirm',
    requireAuth,
    sensitive,
    route(async (req, res) => {
      const { code } = z.object({ code: z.string().min(6).max(10) }).parse(req.body);
      const recoveryCodes = await ctx.accounts.confirmMfa(req.auth!.user, code, req.client);
      res.json({ recoveryCodes, message: 'Two-step sign-in is on. Save these recovery codes — they are shown only once.' });
    }),
  );

  r.post(
    '/account/mfa/disable',
    requireAuth,
    sensitive,
    route(async (req, res) => {
      const { password, code } = z.object({ password: z.string().min(1).max(200), code: z.string().min(6).max(10) }).parse(req.body);
      await ctx.accounts.disableMfa(req.auth!.user, password, code, req.client);
      res.json({ message: 'Two-step sign-in is off.' });
    }),
  );

  // ------------------------------------------------------------ privacy settings
  r.get(
    '/privacy/settings',
    requireAuth,
    route(async (req, res) => {
      res.json(req.auth!.user.privacy);
    }),
  );

  r.patch(
    '/privacy/settings',
    requireAuth,
    route(async (req, res) => {
      const patch = PrivacySettingsPatch.parse(req.body);
      const privacy = await ctx.settings.updatePrivacy(req.auth!.user, patch, req.client);
      res.json({ privacy, message: 'Privacy settings saved.' });
    }),
  );

  // ------------------------------------------------------------ data rights
  r.get(
    '/privacy/summary',
    requireAuth,
    route(async (req, res) => {
      res.json({
        categories: await ctx.settings.dataSummary(req.auth!.user),
        retention: { version: RETENTION_POLICY_VERSION, schedule: RETENTION_SCHEDULE },
        requests: {
          exports: await ctx.store.collection<ExportRequest>('exportRequests').find({ userId: req.auth!.user.id }),
          deletions: await ctx.store.collection<DeletionRequest>('deletionRequests').find({ userId: req.auth!.user.id }),
        },
      });
    }),
  );

  r.get(
    '/privacy/export',
    requireAuth,
    rateLimit({ windowMs: 60 * 60_000, max: 10 }),
    route(async (req, res) => {
      const json = await ctx.accountData.export(req.auth!.user, req.client);
      res.setHeader('Content-Type', 'application/json; charset=utf-8');
      res.setHeader('Content-Disposition', `attachment; filename="monsterforge-data-${req.auth!.user.username}.json"`);
      res.send(json);
    }),
  );

  r.post(
    '/privacy/delete-account',
    requireAuth,
    sensitive,
    route(async (req, res) => {
      const input = z
        .object({
          password: z.string().min(1).max(200),
          mfaCode: z.string().max(10).optional(),
          confirmation: z.literal('DELETE MY ACCOUNT'),
          publicContent: z.enum(['remove', 'anonymize']).default('remove'),
        })
        .parse(req.body);
      const u = req.auth!.user;
      await ctx.accounts.requireReauth(u, input.password, input.mfaCode);
      const result = await ctx.accountData.deleteAccount(u, req.client, input.publicContent);
      res.append('Set-Cookie', cookieString(ctx.cookies.session, '', { httpOnly: true, secure: ctx.cookies.secure, maxAgeSec: 0 }));
      res.json({ requestId: result.request.id, status: result.request.status, backupPurgeAfter: result.request.backupPurgeAfter, message: result.summary });
    }),
  );

  // ------------------------------------------------------------ consent
  r.get('/consent/policy', (_req, res) => {
    res.json({ version: COOKIE_POLICY_VERSION, categories: COOKIE_CATEGORIES, essential: ESSENTIAL_COOKIES, optional: OPTIONAL_TECHNOLOGIES });
  });

  r.post(
    '/consent',
    rateLimit({ windowMs: 60_000, max: 30 }),
    route(async (req, res) => {
      const input = z
        .object({
          anonymousId: z.string().uuid().optional(),
          choices: z.object({ analytics: z.boolean(), functional: z.boolean(), marketing: z.boolean() }).strict(),
          source: z.enum(['banner', 'settings']).default('banner'),
        })
        .parse(req.body);
      const subject = req.auth ? { id: req.auth.user.id, type: 'user' as const } : input.anonymousId ? { id: input.anonymousId, type: 'anonymous' as const } : null;
      if (!subject) throw new HttpError(400, 'no_subject', 'Missing consent subject.');
      const rec = await ctx.consent.record(subject.id, subject.type, input.choices, input.source);
      res.status(201).json({ choices: rec.choices, policyVersion: rec.policyVersion, recordedAt: rec.createdAt });
    }),
  );

  r.get(
    '/consent/mine',
    requireAuth,
    route(async (req, res) => {
      res.json((await ctx.consent.history(req.auth!.user.id)).map(({ id: _id, subjectId: _s, ...r }) => r));
    }),
  );

  return r;
}
