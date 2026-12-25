import { after, before, describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { randomUUID } from 'node:crypto';
import { Client, createProject, signup, startServer, type TestServer } from './helpers.js';
import type { UserRecord } from '../../auth/types.js';
import type { ConsentRecord, DeletionRequest } from '../types.js';

let srv: TestServer;
before(async () => (srv = await startServer()));
after(async () => srv.close());

describe('data rights', () => {
  it('export contains profile, projects, settings and consent — and no secrets', async () => {
    const a = await signup(srv);
    await createProject(a.client, 'exported monster');
    await a.client.post('/api/consent', { choices: { analytics: false, functional: true, marketing: false }, source: 'settings' });
    const r = await a.client.get('/api/privacy/export');
    assert.equal(r.status, 200);
    assert.match(r.headers.get('content-disposition') ?? '', /attachment/);
    const data = r.body;
    assert.equal(data.account.email, a.email);
    assert.equal(data.projects.length, 1);
    assert.equal(data.projects[0].name, 'exported monster');
    assert.ok(data.privacySettings);
    assert.equal(data.consentRecords.length, 1);
    const text = JSON.stringify(data);
    assert.ok(!/scrypt\$|passwordHash|secretEnc|tokenHash|recoveryHashes/.test(text));
    const summary = (await a.client.get('/api/privacy/summary')).body;
    assert.equal(summary.requests.exports.length, 1, 'export request recorded');
  });

  it('account deletion requires re-authentication and exact confirmation', async () => {
    const a = await signup(srv);
    assert.equal((await a.client.post('/api/privacy/delete-account', { password: 'wrong password!', confirmation: 'DELETE MY ACCOUNT' })).status, 401);
    assert.equal((await a.client.post('/api/privacy/delete-account', { password: a.password, confirmation: 'yes' })).status, 400);
    assert.ok((await a.client.get('/api/auth/me')).body.user, 'still exists');
  });

  it('account deletion runs the documented workflow', async () => {
    const a = await signup(srv);
    const b = await signup(srv);
    await a.client.patch('/api/privacy/settings', { allowOthersToViewCreations: true, allowRemix: true });
    const priv = await createProject(a.client, 'private one');
    const pub = await createProject(a.client, 'public one');
    await a.client.post(`/api/projects/${pub.id}/publish`, { confirm: true, remix: 'allowed_with_attribution' });
    const remix = (await b.client.post(`/api/projects/${pub.id}/remix`, { kind: 'remix' })).body;
    const other = new Client(srv.url);
    await other.post('/api/auth/login', { email: a.email, password: a.password });

    const r = await a.client.post('/api/privacy/delete-account', { password: a.password, confirmation: 'DELETE MY ACCOUNT' });
    assert.equal(r.status, 200);
    assert.equal(r.body.status, 'completed_primary');
    assert.match(r.body.message, /backups/i, 'honest about backups');

    // Sessions revoked everywhere.
    assert.equal((await a.client.get('/api/auth/me')).body.user, null);
    assert.equal((await other.get('/api/auth/me')).body.user, null);
    // Projects deleted.
    assert.equal(await srv.ctx.repo.projects.get(priv.id), null);
    assert.equal(await srv.ctx.repo.projects.get(pub.id), null);
    // Personal data anonymized, login impossible.
    const u = (await srv.ctx.store.collection<UserRecord>('users').get(a.user.id))!;
    assert.equal(u.status, 'deleted');
    assert.equal(u.email, null);
    assert.equal(u.passwordHash, null);
    assert.equal(u.displayName, 'Deleted creator');
    assert.equal((await new Client(srv.url).post('/api/auth/login', { email: a.email, password: a.password })).status, 401);
    // Remix keeps its source record but no longer names the person.
    const rm = await srv.ctx.repo.projects.get(remix.id);
    assert.equal(rm!.remixOf!.projectId, pub.id);
    assert.equal(rm!.remixOf!.ownerName, 'Deleted creator');
    // Request + steps recorded.
    const reqs = await srv.ctx.store.collection<DeletionRequest>('deletionRequests').find({ userId: a.user.id });
    assert.equal(reqs.length, 1);
    assert.ok(reqs[0].steps.every((s) => s.status === 'done'));
    assert.ok(new Date(reqs[0].backupPurgeAfter) > new Date());
  });
});

describe('consent', () => {
  it('records anonymous and signed-in choices with the policy version; essential always on', async () => {
    const anon = new Client(srv.url);
    const id = randomUUID();
    const r = await anon.post('/api/consent', { anonymousId: id, choices: { analytics: true, functional: false, marketing: false } });
    assert.equal(r.status, 201);
    assert.equal(r.body.choices.essential, true);
    assert.equal(r.body.choices.analytics, true);
    assert.ok(r.body.policyVersion);
    const a = await signup(srv);
    await a.client.post('/api/consent', { choices: { analytics: true, functional: true, marketing: false }, source: 'settings' });
    await a.client.post('/api/consent', { choices: { analytics: false, functional: false, marketing: false }, source: 'settings' });
    const hist = (await a.client.get('/api/consent/mine')).body;
    assert.equal(hist.length, 2, 'every change is recorded');
    assert.equal(hist[0].choices.analytics, false, 'latest choice first');
    const stored = await srv.ctx.store.collection<ConsentRecord>('consents').find({ subjectId: id });
    assert.equal(stored[0].subjectType, 'anonymous');
  });

  it('ships no optional trackers', async () => {
    const r = await new Client(srv.url).get('/api/consent/policy');
    assert.deepEqual(r.body.optional, []);
  });
});
