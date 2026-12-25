import type { Store } from '../store/Store.js';
import type { Mailer } from './mailer.js';
import { HttpError } from '../http.js';
import {
  burnPasswordTime,
  decrypt,
  encrypt,
  hashPassword,
  newId,
  newRecoveryCodes,
  newTotpSecret,
  randomToken,
  sha256,
  verifyPassword,
  verifyTotp,
} from './crypto.js';
import { DEFAULT_PRIVACY, type PasswordReset, type SecurityEvent, type SessionRecord, type UserRecord } from './types.js';
import { AGE_RULES_VERSION, checkAge } from '../privacy/config/age-rules.js';

export const LOCKOUT = { maxFailures: 5, lockMs: 15 * 60_000 };
const RESET_TTL_MS = 30 * 60_000;

export interface ClientInfo {
  ipPrefix: string;
  userAgent: string;
}

export const normalizeEmail = (e: string) => e.trim().toLowerCase();

/** Public, non-sensitive view of the signed-in user (never hashes, secrets or tokens). */
export function selfView(u: UserRecord) {
  return {
    id: u.id,
    email: u.email,
    username: u.username,
    displayName: u.displayName,
    role: u.role,
    status: u.status,
    restrictedUntil: u.restrictedUntil,
    restrictionReason: u.restrictionReason,
    hasAvatar: !!u.avatarKey,
    privacy: u.privacy,
    mfaEnabled: u.mfa.enabled,
    createdAt: u.createdAt,
  };
}

export class AccountService {
  constructor(
    private readonly store: Store,
    private readonly mailer: Mailer,
    private readonly opts: { sessionAbsoluteMs: number; sessionIdleMs: number; publicUrl: string },
  ) {}

  users = () => this.store.collection<UserRecord>('users');
  sessions = () => this.store.collection<SessionRecord>('sessions');
  events = () => this.store.collection<SecurityEvent>('securityEvents');

  async event(userId: string, type: SecurityEvent['type'], client: Partial<ClientInfo>, detail = '') {
    await this.events().insert({ id: newId(), userId, type, createdAt: new Date().toISOString(), ipPrefix: client.ipPrefix ?? 'unknown', detail });
    // Security notification for important changes (spec §2).
    const notify: SecurityEvent['type'][] = ['password_changed', 'email_changed', 'mfa_enabled', 'mfa_disabled', 'sessions_revoked_all', 'account_locked', 'password_reset_completed', 'deletion_requested'];
    if (notify.includes(type)) {
      const u = await this.users().get(userId);
      if (u?.email && u.privacy.securityNotifications) {
        await this.mailer.send({
          to: u.email,
          subject: `MonsterForge security notice: ${type.replace(/_/g, ' ')}`,
          text: `A security-relevant change was made to your MonsterForge account (${type.replace(/_/g, ' ')}). If this wasn't you, reset your password and sign out all sessions from Settings → Security.`,
        });
      }
    }
  }

  // ------------------------------------------------------------ signup / login

  async signup(
    input: { email: string; password: string; username: string; displayName: string; jurisdiction: string; birthYear: number; birthMonth: number },
    client: ClientInfo,
  ) {
    const age = checkAge(input.jurisdiction, input.birthYear, input.birthMonth);
    if (!age.ok) throw new HttpError(403, age.reason, age.message);
    const emailNormalized = normalizeEmail(input.email);
    if (await this.users().findOne({ emailNormalized })) {
      // Same response shape as success would leak existence; we return a generic error instead.
      throw new HttpError(409, 'signup_failed', 'Could not create an account with these details. If you already have an account, sign in or reset your password.');
    }
    if (await this.users().findOne({ username: input.username.toLowerCase() })) {
      throw new HttpError(409, 'username_taken', 'That username is taken.');
    }
    const now = new Date().toISOString();
    const user: UserRecord = {
      id: newId(),
      email: input.email.trim(),
      emailNormalized,
      username: input.username.toLowerCase(),
      displayName: input.displayName.trim(),
      passwordHash: await hashPassword(input.password),
      role: 'user',
      status: 'active',
      restrictedUntil: null,
      restrictionReason: null,
      avatarKey: null,
      privacy: { ...DEFAULT_PRIVACY },
      mfa: { enabled: false, secretEnc: null, pendingSecretEnc: null, recoveryHashes: [] },
      // Only the outcome of the age check is stored — never the birth date.
      ageGate: { jurisdiction: input.jurisdiction, ruleVersion: AGE_RULES_VERSION, passedAt: now },
      failedLogins: 0,
      lockedUntil: null,
      createdAt: now,
      updatedAt: now,
      deletedAt: null,
    };
    await this.users().insert(user);
    await this.event(user.id, 'signup', client);
    const token = await this.createSession(user.id, client, false);
    return { user, token };
  }

  /**
   * Desktop app only: a nameless local profile, so nobody has to type an email,
   * password or age into an app that never leaves their computer. If someone
   * already made a password-protected account here, that account stays in charge.
   */
  async localProfile(client: ClientInfo) {
    const active = await this.users().find({ status: 'active' });
    let user = active.find((u) => !u.emailNormalized && !u.passwordHash);
    if (!user) {
      if (active.length) return null;
      const now = new Date().toISOString();
      const id = newId();
      user = {
        id,
        email: null,
        emailNormalized: null,
        username: `local_${id.toLowerCase().replace(/[^a-z0-9]/g, '').slice(0, 12)}`,
        displayName: 'Monster maker',
        passwordHash: null,
        role: 'user',
        status: 'active',
        restrictedUntil: null,
        restrictionReason: null,
        avatarKey: null,
        privacy: { ...DEFAULT_PRIVACY },
        mfa: { enabled: false, secretEnc: null, pendingSecretEnc: null, recoveryHashes: [] },
        ageGate: null,
        failedLogins: 0,
        lockedUntil: null,
        createdAt: now,
        updatedAt: now,
        deletedAt: null,
      };
      await this.users().insert(user);
    }
    return { user, token: await this.createSession(user.id, client, false) };
  }

  async login(email: string, password: string, client: ClientInfo) {
    const u = await this.users().findOne({ emailNormalized: normalizeEmail(email) });
    const generic = new HttpError(401, 'invalid_credentials', 'Email or password is incorrect.');
    if (!u || u.status === 'deleted') {
      await burnPasswordTime(password);
      throw generic;
    }
    if (u.lockedUntil && new Date(u.lockedUntil) > new Date()) {
      throw new HttpError(429, 'locked', 'Too many failed attempts. Try again later or reset your password.');
    }
    if (!(await verifyPassword(password, u.passwordHash))) {
      const failed = u.failedLogins + 1;
      const lock = failed >= LOCKOUT.maxFailures;
      await this.users().update(u.id, {
        failedLogins: lock ? 0 : failed,
        lockedUntil: lock ? new Date(Date.now() + LOCKOUT.lockMs).toISOString() : u.lockedUntil,
      });
      await this.event(u.id, lock ? 'account_locked' : 'login_failed', client);
      throw generic;
    }
    await this.users().update(u.id, { failedLogins: 0, lockedUntil: null });
    const token = await this.createSession(u.id, client, u.mfa.enabled);
    if (!u.mfa.enabled) await this.event(u.id, 'login', client);
    return { user: u, token, mfaRequired: u.mfa.enabled };
  }

  async completeMfa(session: SessionRecord, code: string, client: ClientInfo) {
    const u = await this.users().get(session.userId);
    if (!u || !u.mfa.enabled || !u.mfa.secretEnc) throw new HttpError(400, 'mfa_not_enabled', 'MFA is not enabled.');
    const ok = verifyTotp(decrypt(u.mfa.secretEnc), code) || (await this.useRecoveryCode(u, code));
    if (!ok) {
      await this.event(u.id, 'login_failed', client, 'bad MFA code');
      throw new HttpError(401, 'invalid_code', 'That code is not valid.');
    }
    await this.sessions().update(session.id, { mfaPending: false });
    await this.event(u.id, 'login', client, 'with MFA');
    return u;
  }

  private async useRecoveryCode(u: UserRecord, code: string) {
    const h = sha256(code.trim().toUpperCase());
    if (!u.mfa.recoveryHashes.includes(h)) return false;
    await this.users().update(u.id, { mfa: { ...u.mfa, recoveryHashes: u.mfa.recoveryHashes.filter((x) => x !== h) } });
    return true;
  }

  // ------------------------------------------------------------ sessions

  async createSession(userId: string, client: ClientInfo, mfaPending: boolean) {
    const token = randomToken();
    const now = Date.now();
    await this.sessions().insert({
      id: newId(),
      userId,
      tokenHash: sha256(token),
      createdAt: new Date(now).toISOString(),
      lastSeenAt: new Date(now).toISOString(),
      expiresAt: new Date(now + this.opts.sessionAbsoluteMs).toISOString(),
      revokedAt: null,
      ipPrefix: client.ipPrefix,
      userAgent: client.userAgent.slice(0, 200),
      mfaPending,
    });
    return token;
  }

  /** Resolve a session token; enforces revocation, absolute expiry and idle timeout. */
  async resolve(token: string | undefined): Promise<{ session: SessionRecord; user: UserRecord } | null> {
    if (!token) return null;
    const s = await this.sessions().findOne({ tokenHash: sha256(token) });
    if (!s || s.revokedAt) return null;
    const now = Date.now();
    if (new Date(s.expiresAt).getTime() < now || new Date(s.lastSeenAt).getTime() + this.opts.sessionIdleMs < now) return null;
    const user = await this.users().get(s.userId);
    if (!user || user.status === 'deleted') return null;
    if (now - new Date(s.lastSeenAt).getTime() > 5 * 60_000) await this.sessions().update(s.id, { lastSeenAt: new Date(now).toISOString() });
    return { session: s, user };
  }

  async listSessions(userId: string) {
    const rows = await this.sessions().find({ userId });
    const now = Date.now();
    return rows
      .filter((s) => !s.revokedAt && new Date(s.expiresAt).getTime() > now)
      .sort((a, b) => b.lastSeenAt.localeCompare(a.lastSeenAt));
  }

  async revokeSession(userId: string, sessionId: string, client: ClientInfo) {
    const s = await this.sessions().get(sessionId);
    if (!s || s.userId !== userId) throw new HttpError(404, 'not_found', 'Session not found');
    await this.sessions().update(sessionId, { revokedAt: new Date().toISOString() });
    await this.event(userId, 'session_revoked', client);
  }

  async revokeAll(userId: string, client: ClientInfo | null, exceptSessionId?: string) {
    const rows = await this.sessions().find({ userId });
    const now = new Date().toISOString();
    for (const s of rows) if (!s.revokedAt && s.id !== exceptSessionId) await this.sessions().update(s.id, { revokedAt: now });
    if (client) await this.event(userId, 'sessions_revoked_all', client);
  }

  // ------------------------------------------------------------ credentials

  async requireReauth(u: UserRecord, password: string, mfaCode?: string) {
    if (!(await verifyPassword(password, u.passwordHash))) throw new HttpError(401, 'reauth_failed', 'Current password is incorrect.');
    if (u.mfa.enabled) {
      if (!mfaCode || !u.mfa.secretEnc || !verifyTotp(decrypt(u.mfa.secretEnc), mfaCode)) {
        throw new HttpError(401, 'mfa_required', 'Enter the current code from your authenticator app.');
      }
    }
  }

  async changePassword(u: UserRecord, current: string, next: string, session: SessionRecord, client: ClientInfo) {
    await this.requireReauth(u, current);
    await this.users().update(u.id, { passwordHash: await hashPassword(next), updatedAt: new Date().toISOString() });
    await this.revokeAll(u.id, null, session.id); // other devices must sign in again
    await this.event(u.id, 'password_changed', client);
  }

  async changeEmail(u: UserRecord, password: string, email: string, client: ClientInfo) {
    await this.requireReauth(u, password);
    const emailNormalized = normalizeEmail(email);
    const other = await this.users().findOne({ emailNormalized });
    if (other && other.id !== u.id) throw new HttpError(409, 'email_unavailable', 'That email cannot be used.');
    const old = u.email;
    await this.users().update(u.id, { email: email.trim(), emailNormalized, updatedAt: new Date().toISOString() });
    if (old) await this.mailer.send({ to: old, subject: 'Your MonsterForge email was changed', text: `The email on your account was changed to ${email}. If this wasn't you, contact support immediately.` });
    await this.event(u.id, 'email_changed', client);
  }

  /** Always succeeds from the caller's perspective (no account enumeration). */
  async requestPasswordReset(email: string, client: ClientInfo) {
    const u = await this.users().findOne({ emailNormalized: normalizeEmail(email) });
    if (!u || u.status === 'deleted' || !u.email) return;
    const token = randomToken();
    const now = Date.now();
    await this.store.collection<PasswordReset>('passwordResets').insert({
      id: newId(),
      userId: u.id,
      tokenHash: sha256(token),
      createdAt: new Date(now).toISOString(),
      expiresAt: new Date(now + RESET_TTL_MS).toISOString(),
      usedAt: null,
    });
    await this.mailer.send({
      to: u.email,
      subject: 'Reset your MonsterForge password',
      text: `Use this link within 30 minutes to choose a new password: ${this.opts.publicUrl}/reset-password?token=${token}\nIf you didn't ask for this, ignore this email.`,
    });
    await this.event(u.id, 'password_reset_requested', client);
  }

  async resetPassword(token: string, password: string, client: ClientInfo) {
    const resets = this.store.collection<PasswordReset>('passwordResets');
    const r = await resets.findOne({ tokenHash: sha256(token) });
    if (!r || r.usedAt || new Date(r.expiresAt) < new Date()) throw new HttpError(400, 'invalid_token', 'This reset link is invalid or has expired.');
    await resets.update(r.id, { usedAt: new Date().toISOString() });
    await this.users().update(r.userId, { passwordHash: await hashPassword(password), failedLogins: 0, lockedUntil: null, updatedAt: new Date().toISOString() });
    await this.revokeAll(r.userId, null);
    await this.event(r.userId, 'password_reset_completed', client);
  }

  // ------------------------------------------------------------ MFA

  async beginMfa(u: UserRecord) {
    const secret = newTotpSecret();
    await this.users().update(u.id, { mfa: { ...u.mfa, pendingSecretEnc: encrypt(secret) } });
    const label = encodeURIComponent(`MonsterForge:${u.username}`);
    return { secret, otpauthUrl: `otpauth://totp/${label}?secret=${secret}&issuer=MonsterForge&algorithm=SHA1&digits=6&period=30` };
  }

  async confirmMfa(u: UserRecord, code: string, client: ClientInfo) {
    if (!u.mfa.pendingSecretEnc) throw new HttpError(400, 'no_pending_mfa', 'Start MFA setup first.');
    const secret = decrypt(u.mfa.pendingSecretEnc);
    if (!verifyTotp(secret, code)) throw new HttpError(400, 'invalid_code', 'That code is not valid. Check your device clock and try again.');
    const codes = newRecoveryCodes();
    await this.users().update(u.id, { mfa: { enabled: true, secretEnc: encrypt(secret), pendingSecretEnc: null, recoveryHashes: codes.map((c) => sha256(c)) } });
    await this.event(u.id, 'mfa_enabled', client);
    return codes; // shown once, never stored in plain text
  }

  async disableMfa(u: UserRecord, password: string, code: string, client: ClientInfo) {
    await this.requireReauth(u, password, code);
    await this.users().update(u.id, { mfa: { enabled: false, secretEnc: null, pendingSecretEnc: null, recoveryHashes: [] } });
    await this.event(u.id, 'mfa_disabled', client);
  }
}
