import { after, before, describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { Client, signup, startServer, type TestServer } from './helpers.js';
import { totp } from '../../auth/crypto.js';
import { checkAge } from '../config/age-rules.js';
import type { UserRecord } from '../../auth/types.js';
import { setRateLimitScale } from '../../auth/middleware.js';

let srv: TestServer;
before(async () => (srv = await startServer()));
after(async () => srv.close());

describe('authentication & sessions', () => {
  it('never returns password hashes or secrets', async () => {
    const { client } = await signup(srv);
    const me = await client.get('/api/auth/me');
    assert.equal(me.status, 200);
    const text = JSON.stringify(me.body);
    assert.ok(!text.includes('scrypt$'));
    assert.ok(!/passwordHash|secretEnc|tokenHash/.test(text));
  });

  it('rejects state-changing requests without the CSRF header', async () => {
    const { client } = await signup(srv);
    const r = await client.post('/api/projects', { name: 'x', document: {} }, { csrf: false });
    assert.equal(r.status, 403);
    assert.equal(r.body.error.code, 'csrf');
  });

  it('session revocation signs out the revoked device', async () => {
    const { client, email, password } = await signup(srv);
    const other = new Client(srv.url);
    assert.equal((await other.post('/api/auth/login', { email, password })).status, 200);
    assert.ok((await other.get('/api/auth/me')).body.user);
    const sessions = (await client.get('/api/account/sessions')).body as { id: string; current: boolean }[];
    assert.equal(sessions.length, 2);
    const target = sessions.find((s) => !s.current)!;
    assert.equal((await client.del(`/api/account/sessions/${target.id}`)).status, 200);
    assert.equal((await other.get('/api/auth/me')).body.user, null);
    assert.ok((await client.get('/api/auth/me')).body.user, 'current session still valid');
  });

  it('sign out everywhere revokes every session', async () => {
    const { client, email, password } = await signup(srv);
    const other = new Client(srv.url);
    await other.post('/api/auth/login', { email, password });
    await client.post('/api/account/sessions/revoke-all', { includeCurrent: true });
    assert.equal((await client.get('/api/auth/me')).body.user, null);
    assert.equal((await other.get('/api/auth/me')).body.user, null);
  });

  it('locks the account after repeated failed logins', async () => {
    const { email } = await signup(srv);
    const c = new Client(srv.url);
    for (let i = 0; i < 5; i++) assert.equal((await c.post('/api/auth/login', { email, password: 'wrong password!!' })).status, 401);
    const r = await c.post('/api/auth/login', { email, password: 'wrong password!!' });
    assert.equal(r.status, 429);
  });

  it('does not reveal whether an email exists on password reset', async () => {
    const { email } = await signup(srv);
    const c = new Client(srv.url);
    const a = await c.post('/api/auth/password/forgot', { email });
    const b = await c.post('/api/auth/password/forgot', { email: 'nobody@example.test' });
    assert.equal(a.status, b.status);
    assert.deepEqual(a.body, b.body);
  });

  it('password reset token works once and revokes sessions', async () => {
    const { client, email } = await signup(srv);
    await client.post('/api/auth/password/forgot', { email });
    const mail = srv.mailer.sent.filter((m) => m.to === email).pop()!;
    const token = /token=([\w-]+)/.exec(mail.text)![1];
    const anon = new Client(srv.url);
    assert.equal((await anon.post('/api/auth/password/reset', { token, password: 'a brand new password' })).status, 200);
    assert.equal((await anon.post('/api/auth/password/reset', { token, password: 'another new password' })).status, 400);
    assert.equal((await client.get('/api/auth/me')).body.user, null, 'old session revoked');
    assert.equal((await anon.post('/api/auth/login', { email, password: 'a brand new password' })).status, 200);
  });

  it('MFA: setup, login requires code, wrong code rejected', async () => {
    const { client, email, password, user } = await signup(srv);
    const setup = await client.post('/api/account/mfa/setup');
    const secret = setup.body.secret as string;
    const confirm = await client.post('/api/account/mfa/confirm', { code: totp(secret) });
    assert.equal(confirm.status, 200);
    assert.equal(confirm.body.recoveryCodes.length, 8);
    const stored = await srv.ctx.store.collection<UserRecord>('users').get(user.id);
    assert.ok(stored!.mfa.secretEnc && !stored!.mfa.secretEnc.includes(secret), 'secret encrypted at rest');

    const c = new Client(srv.url);
    const login = await c.post('/api/auth/login', { email, password });
    assert.equal(login.body.mfaPending, true);
    assert.equal((await c.get('/api/projects')).status, 401, 'pending MFA session is not authenticated');
    assert.equal((await c.post('/api/auth/mfa', { code: '000000' })).status, 401);
    assert.equal((await c.post('/api/auth/mfa', { code: totp(secret) })).status, 200);
    assert.ok((await c.get('/api/auth/me')).body.user);
  });

  it('age gate: blocks below minimum and where unavailable parental consent is required', async () => {
    const year = new Date().getUTCFullYear();
    const c = new Client(srv.url);
    const young = await c.post('/api/auth/signup', { email: 'kid@example.test', password: 'long enough pass', username: 'kid_one', displayName: 'K', jurisdiction: 'US', birthYear: year - 10, birthMonth: 1, acceptTerms: true });
    assert.equal(young.status, 403);
    assert.equal(young.body.error.code, 'below_minimum');
    assert.equal(checkAge('EU', year - 14, 1).ok, false);
    assert.equal(checkAge('US', year - 30, 1).ok, true);
  });

  it('rate-limits credential stuffing from one address (production limits)', async () => {
    const strict = await startServer({ rateScale: 1 });
    try {
      const c = new Client(strict.url);
      const statuses: number[] = [];
      for (let i = 0; i < 22; i++) statuses.push((await c.post('/api/auth/login', { email: `nobody${i}@example.test`, password: 'whatever pw' })).status);
      assert.equal(statuses.filter((s) => s === 401).length, 20);
      assert.equal(statuses.at(-1), 429);
    } finally {
      await strict.close();
      setRateLimitScale(100);
    }
  });

  it('stores only the age-check result, never the birth date', async () => {
    const { user } = await signup(srv);
    const stored = await srv.ctx.store.collection<UserRecord>('users').get(user.id);
    const text = JSON.stringify(stored);
    assert.ok(!text.includes('birth'));
    assert.equal(stored!.ageGate!.jurisdiction, 'US');
  });
});
