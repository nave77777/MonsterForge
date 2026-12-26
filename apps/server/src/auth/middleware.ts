import type { NextFunction, Request, RequestHandler, Response } from 'express';
import { HttpError } from '../http.js';
import { ipPrefix, randomToken, safeEqual } from './crypto.js';
import type { SessionRecord, UserRecord } from './types.js';
import type { AccountService, ClientInfo } from './service.js';
import { can, type Permission } from '../privacy/permissions/roles.js';

declare module 'express-serve-static-core' {
  interface Request {
    auth: { user: UserRecord; session: SessionRecord } | null;
    /** Session exists but MFA code not yet entered. */
    pendingMfa: { user: UserRecord; session: SessionRecord } | null;
    client: ClientInfo;
  }
}

export interface CookieNames {
  session: string;
  csrf: string;
  secure: boolean;
}

export function parseCookies(header: string | undefined): Record<string, string> {
  const out: Record<string, string> = {};
  if (!header) return out;
  for (const part of header.split(';')) {
    const i = part.indexOf('=');
    if (i < 0) continue;
    const k = part.slice(0, i).trim();
    try {
      out[k] = decodeURIComponent(part.slice(i + 1).trim());
    } catch {
      /* ignore malformed */
    }
  }
  return out;
}

export function cookieString(name: string, value: string, opts: { httpOnly: boolean; secure: boolean; maxAgeSec?: number }) {
  const parts = [`${name}=${encodeURIComponent(value)}`, 'Path=/', 'SameSite=Lax'];
  if (opts.httpOnly) parts.push('HttpOnly');
  if (opts.secure) parts.push('Secure');
  if (opts.maxAgeSec !== undefined) parts.push(`Max-Age=${opts.maxAgeSec}`);
  return parts.join('; ');
}

/**
 * Desktop app: answer only requests addressed to this computer. Stops a web page
 * from reaching the local server through a domain re-pointed at 127.0.0.1.
 */
export const localHostOnly: RequestHandler = (req, res, next) => {
  if (/^(127\.0\.0\.1|localhost)(:\d+)?$/.test(req.headers.host ?? '')) return next();
  res.status(403).json({ error: { code: 'forbidden_host', message: 'Local access only' } });
};

/**
 * Desktop app: refuse requests that a web page in some browser sends to the local
 * server. Browsers mark those with Sec-Fetch-Site and/or a foreign Origin.
 */
export const sameOriginOnly: RequestHandler = (req, res, next) => {
  const site = req.headers['sec-fetch-site'];
  const origin = req.headers.origin;
  const foreign = (site !== undefined && site !== 'same-origin' && site !== 'none') || (origin !== undefined && origin !== `http://${req.headers.host}`);
  if (!foreign) return next();
  res.status(403).json({ error: { code: 'cross_site', message: 'Local access only' } });
};

/** Security headers (helmet-equivalent, no dependency). */
export function securityHeaders(production: boolean): RequestHandler {
  return (_req, res, next) => {
    res.setHeader('X-Content-Type-Options', 'nosniff');
    res.setHeader('X-Frame-Options', 'DENY');
    res.setHeader('Referrer-Policy', 'strict-origin-when-cross-origin');
    res.setHeader('Permissions-Policy', 'camera=(), microphone=(), geolocation=(), interest-cohort=()');
    res.setHeader('Cross-Origin-Opener-Policy', 'same-origin');
    res.setHeader('Cross-Origin-Resource-Policy', 'same-origin');
    res.setHeader('X-Permitted-Cross-Domain-Policies', 'none');
    res.setHeader(
      'Content-Security-Policy',
      [
        "default-src 'self'",
        // 'wasm-unsafe-eval' lets the 3D model decoder compile WebAssembly; it does not allow JS eval().
        "script-src 'self' 'wasm-unsafe-eval'",
        "style-src 'self' 'unsafe-inline'",
        "font-src 'self'",
        "img-src 'self' data: blob:",
        "connect-src 'self' blob: data:",
        "worker-src 'self' blob:",
        "object-src 'none'",
        "frame-src 'none'",
        "frame-ancestors 'none'",
        "base-uri 'self'",
        "form-action 'self'",
      ].join('; '),
    );
    if (production) res.setHeader('Strict-Transport-Security', 'max-age=31536000; includeSubDomains');
    next();
  };
}

/** Test-only knob: the integration suite drives many accounts from one IP. Never set in production. */
let RATE_SCALE = 1;
export function setRateLimitScale(scale: number) {
  RATE_SCALE = scale;
}

/** Fixed-window in-memory rate limiter keyed by client IP (+ optional key). Single-instance only. */
export function rateLimit(opts: { windowMs: number; max: number; key?: (req: Request) => string }): RequestHandler {
  const hits = new Map<string, { n: number; reset: number }>();
  return (req, res, next) => {
    const max = opts.max * RATE_SCALE;
    const now = Date.now();
    const k = `${req.ip}|${opts.key ? opts.key(req) : ''}`;
    let h = hits.get(k);
    if (!h || h.reset < now) {
      h = { n: 0, reset: now + opts.windowMs };
      hits.set(k, h);
    }
    h.n += 1;
    if (hits.size > 50_000) for (const [kk, v] of hits) if (v.reset < now) hits.delete(kk);
    if (h.n > max) {
      res.setHeader('Retry-After', String(Math.ceil((h.reset - now) / 1000)));
      next(new HttpError(429, 'rate_limited', 'Too many requests. Please slow down and try again shortly.'));
      return;
    }
    next();
  };
}

/** Attaches cookies, client info and the authenticated session (if any). */
export function authenticate(accounts: AccountService, names: CookieNames): RequestHandler {
  return (req, res, next) => {
    req.cookies = parseCookies(req.headers.cookie);
    req.client = { ipPrefix: ipPrefix(req.ip), userAgent: String(req.headers['user-agent'] ?? '').slice(0, 200) };
    req.auth = null;
    req.pendingMfa = null;
    // Ensure every browser has a CSRF token cookie (readable by JS, double-submit).
    if (!req.cookies[names.csrf]) {
      const t = randomToken(18);
      req.cookies[names.csrf] = t;
      res.append('Set-Cookie', cookieString(names.csrf, t, { httpOnly: false, secure: names.secure }));
    }
    accounts
      .resolve(req.cookies[names.session])
      .then((r) => {
        if (r?.session.mfaPending) req.pendingMfa = r;
        else if (r) req.auth = r;
        next();
      })
      .catch(next);
  };
}

/**
 * CSRF protection for cookie-authenticated, state-changing requests:
 * SameSite=Lax cookies plus a double-submit token in the `x-csrf-token` header.
 */
export function csrf(names: CookieNames): RequestHandler {
  return (req, _res, next) => {
    if (['GET', 'HEAD', 'OPTIONS'].includes(req.method)) return next();
    const header = String(req.headers['x-csrf-token'] ?? '');
    const cookie = req.cookies[names.csrf] ?? '';
    if (!header || !cookie || !safeEqual(header, cookie)) {
      return next(new HttpError(403, 'csrf', 'Security check failed. Reload the page and try again.'));
    }
    next();
  };
}

export const requireAuth: RequestHandler = (req, _res, next) => {
  if (!req.auth) return next(new HttpError(401, 'unauthenticated', 'Please sign in.'));
  next();
};

export function requirePermission(p: Permission): RequestHandler {
  return (req, _res, next) => {
    if (!req.auth) return next(new HttpError(401, 'unauthenticated', 'Please sign in.'));
    if (!can(req.auth.user.role, p)) return next(new HttpError(403, 'forbidden', 'You do not have access to this.'));
    next();
  };
}

/** Restricted accounts keep access to privacy controls, export and deletion — but cannot publish or upload. */
export const requireNotRestricted: RequestHandler = (req, _res, next) => {
  const u = req.auth?.user;
  if (u?.status === 'restricted' && (!u.restrictedUntil || new Date(u.restrictedUntil) > new Date())) {
    return next(new HttpError(403, 'restricted', `Your account is restricted${u.restrictionReason ? `: ${u.restrictionReason}` : ''}. You can still manage your privacy settings and data.`));
  }
  next();
};

export const noStore = (_req: Request, res: Response, next: NextFunction) => {
  res.setHeader('Cache-Control', 'no-store');
  next();
};
