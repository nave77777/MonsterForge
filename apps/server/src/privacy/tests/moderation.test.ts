import { after, before, describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { Client, createProject, setRole, signup, startServer, type TestServer } from './helpers.js';

let srv: TestServer;
before(async () => (srv = await startServer()));
after(async () => srv.close());

async function publishedProject() {
  const owner = await signup(srv);
  await owner.client.patch('/api/privacy/settings', { allowOthersToViewCreations: true });
  const p = await createProject(owner.client, 'reported monster');
  await owner.client.post(`/api/projects/${p.id}/publish`, { confirm: true });
  return { owner, p };
}

describe('reporting & moderation', () => {
  it('a report never removes content by itself', async () => {
    const { p } = await publishedProject();
    const r = await new Client(srv.url).post('/api/reports', { category: 'inappropriate', explanation: 'This seems inappropriate to me.', target: { type: 'project', id: p.id } });
    assert.equal(r.status, 201);
    assert.match(r.body.id, /^RPT-/);
    assert.equal((await new Client(srv.url).get(`/api/projects/${p.id}`)).status, 200);
  });

  it('copyright reports require structured notice details', async () => {
    const { p } = await publishedProject();
    const c = new Client(srv.url);
    assert.equal((await c.post('/api/reports', { category: 'copyright', explanation: 'Copied from my original model', target: { type: 'project', id: p.id } })).status, 400);
    const ok = await c.post('/api/reports', {
      category: 'copyright',
      explanation: 'Copied from my original model',
      target: { type: 'project', id: p.id },
      copyright: { claimantName: 'Jane Rights', claimantContact: 'jane@example.test', originalWork: 'My sculpt published in 2025 at example.test', infringingMaterial: p.id, goodFaithStatement: true, accuracyStatement: true, signature: 'Jane Rights' },
    });
    assert.equal(ok.status, 201);
  });

  it('regular users cannot access admin or moderation endpoints', async () => {
    const u = await signup(srv);
    for (const path of ['/api/admin/overview', '/api/admin/reports', '/api/admin/audit-log', '/api/admin/consents', '/api/admin/privacy/requests', '/api/admin/incidents']) {
      assert.equal((await u.client.get(path)).status, 403, path);
      assert.equal((await new Client(srv.url).get(path)).status, 401, path);
    }
    assert.equal((await u.client.post('/api/admin/moderation/actions', { target: { type: 'project', id: 'x' }, action: 'hide_content', reason: 'nope nope' })).status, 403);
  });

  it('moderators cannot reach admin-only privacy data', async () => {
    const m = await signup(srv);
    await setRole(srv, m.user.id, 'moderator');
    assert.equal((await m.client.get('/api/admin/reports')).status, 200);
    assert.equal((await m.client.get('/api/admin/privacy/requests')).status, 403);
    assert.equal((await m.client.get('/api/admin/consents')).status, 403);
    assert.equal((await m.client.get('/api/admin/audit-log')).status, 403);
  });

  it('moderation decision hides content, is audit-logged, and can be appealed and overturned', async () => {
    const { owner, p } = await publishedProject();
    const rep = (await new Client(srv.url).post('/api/reports', { category: 'harassment', explanation: 'Name targets a real person.', target: { type: 'project', id: p.id } })).body;
    const mod = await signup(srv);
    await setRole(srv, mod.user.id, 'moderator');
    const act = await mod.client.post('/api/admin/moderation/actions', { reportId: rep.id, target: { type: 'project', id: p.id }, action: 'hide_content', reason: 'Targets a real person' });
    assert.equal(act.status, 201);
    assert.equal((await new Client(srv.url).get(`/api/projects/${p.id}`)).status, 404, 'hidden from public');
    const ownView = (await owner.client.get(`/api/projects/${p.id}`)).body;
    assert.equal(ownView.moderation.state, 'hidden', 'owner sees the decision');
    assert.equal((await owner.client.post(`/api/projects/${p.id}/publish`, { confirm: true })).status, 409);

    const decisions = (await owner.client.get('/api/moderation/decisions')).body.decisions;
    assert.equal(decisions.length, 1);
    const appeal = await owner.client.post('/api/appeals', { actionId: decisions[0].id, statement: 'It is a fictional monster name.' });
    assert.equal(appeal.status, 201);
    // The same moderator may not decide an appeal of their own decision.
    assert.equal((await mod.client.post(`/api/admin/appeals/${appeal.body.id}/decide`, { outcome: 'overturned', decision: 'Looks fine to me' })).status, 403);
    const mod2 = await signup(srv);
    await setRole(srv, mod2.user.id, 'moderator');
    assert.equal((await mod2.client.post(`/api/admin/appeals/${appeal.body.id}/decide`, { outcome: 'overturned', decision: 'Fictional, no real person.' })).status, 200);
    assert.equal((await new Client(srv.url).get(`/api/projects/${p.id}`)).status, 200, 'visible again');

    const admin = await signup(srv);
    await setRole(srv, admin.user.id, 'admin');
    const log = (await admin.client.get('/api/admin/audit-log')).body as { action: string }[];
    assert.ok(log.some((e) => e.action === 'moderation.hide_content'));
    assert.ok(log.some((e) => e.action === 'appeal.overturned'));
  });

  it('restricted accounts cannot publish but keep privacy controls', async () => {
    const { owner } = await publishedProject();
    const mod = await signup(srv);
    await setRole(srv, mod.user.id, 'moderator');
    await mod.client.post('/api/admin/moderation/actions', { target: { type: 'user', id: owner.user.id }, action: 'restrict_account', reason: 'Repeated spam', restrictDays: 7 });
    const p2 = await createProject(owner.client, 'new one');
    assert.equal((await owner.client.post(`/api/projects/${p2.id}/publish`, { confirm: true })).status, 403);
    assert.equal((await owner.client.get('/api/privacy/export')).status, 200);
  });
});

describe('legal documents', () => {
  it('seeds all 8 drafts marked for legal review', async () => {
    const idx = (await new Client(srv.url).get('/api/legal')).body as { slug: string; reviewStatus: string }[];
    assert.equal(idx.length, 8);
    assert.ok(idx.every((d) => d.reviewStatus === 'legal_review_required'));
    const terms = (await new Client(srv.url).get('/api/legal/terms')).body;
    assert.equal(terms.banner, 'PRE-LAUNCH LEGAL REVIEW REQUIRED — NOT APPROVED FOR PUBLICATION');
    assert.match(terms.body, /\[LEGAL ENTITY NAME\]/);
  });

  it('publishing a new version archives the previous one and preserves history', async () => {
    const admin = await signup(srv);
    await setRole(srv, admin.user.id, 'admin');
    const before = (await new Client(srv.url).get('/api/legal/privacy')).body;
    const draft = await admin.client.post('/api/admin/legal/privacy/drafts', { version: '0.2.0-draft', body: '# Privacy Policy\n\nUpdated draft text for review.', changeNote: 'Clarify retention' });
    assert.equal(draft.status, 201);
    assert.equal((await new Client(srv.url).get('/api/legal/privacy')).body.version, before.version, 'draft not public');
    assert.equal((await admin.client.post(`/api/admin/legal/privacy/versions/${draft.body.id}/publish`, { effectiveDate: '2027-01-01' })).status, 200);
    const now = (await new Client(srv.url).get('/api/legal/privacy')).body;
    assert.equal(now.version, '0.2.0-draft');
    const hist = (await new Client(srv.url).get('/api/legal/privacy/versions')).body as { version: string; status: string }[];
    assert.deepEqual(hist.map((h) => h.status).sort(), ['archived', 'current']);
    assert.equal((await new Client(srv.url).get(`/api/legal/privacy/versions/${before.id}`)).body.version, before.version);
    const user = await signup(srv);
    assert.equal((await user.client.post('/api/admin/legal/privacy/drafts', { version: '9', body: 'x'.repeat(30), changeNote: 'evil' })).status, 403);
  });
});
