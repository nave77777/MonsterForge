import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
export const SERVER_ROOT = path.resolve(here, '..');
export const REPO_ROOT = path.resolve(SERVER_ROOT, '..', '..');

try {
  process.loadEnvFile(path.join(SERVER_ROOT, '.env'));
} catch {
  /* no .env file — defaults apply */
}

const production = process.env.NODE_ENV === 'production';
const storageDir = path.resolve(process.env.STORAGE_DIR || path.join(REPO_ROOT, 'storage'));

/**
 * MF_SECRET_KEY encrypts secrets at rest (MFA seeds). Required in production.
 * In development a random key is generated once and kept in storage/.dev-secret
 * (never committed; storage/ is git-ignored).
 */
function secretKey(): string {
  if (process.env.MF_SECRET_KEY) return process.env.MF_SECRET_KEY;
  if (production) throw new Error('MF_SECRET_KEY must be set in production');
  const file = path.join(storageDir, '.dev-secret');
  try {
    return fs.readFileSync(file, 'utf8').trim();
  } catch {
    const key = crypto.randomBytes(32).toString('base64url');
    fs.mkdirSync(storageDir, { recursive: true });
    fs.writeFileSync(file, key, { mode: 0o600 });
    return key;
  }
}

export const config = {
  /** True inside the installed Windows app: one person, one computer, no online service. */
  desktop: process.env.MF_EDITION === 'desktop',
  port: Number(process.env.PORT ?? 4400),
  /** This computer only, unless HOST says otherwise. Production sits behind a proxy and listens on all interfaces. */
  host: process.env.HOST || (production ? '0.0.0.0' : '127.0.0.1'),
  production,
  databaseUrl: process.env.DATABASE_URL || null,
  storageDir,
  /** Parts library. Defaults to <storage>/assets; the desktop app points it at the bundled, read-only copy. */
  assetsDir: path.resolve(process.env.ASSETS_DIR || path.join(storageDir, 'assets')),
  webDist: path.resolve(process.env.WEB_DIST || path.join(REPO_ROOT, 'apps', 'web', 'dist')),
  publicUrl: process.env.PUBLIC_URL || 'http://localhost:5173',
  secretKey: secretKey,
  /** Session lifetime: absolute 30 days, idle 7 days. */
  session: { absoluteMs: 30 * 86400_000, idleMs: 7 * 86400_000, cookie: production ? '__Host-mf_session' : 'mf_session' },
  csrfCookie: production ? '__Host-mf_csrf' : 'mf_csrf',
  version: '0.4.1',
};
