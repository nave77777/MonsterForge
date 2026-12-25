import { after, before, describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { Client, createProject, signup, startServer, type TestServer } from './helpers.js';

let srv: TestServer;
before(async () => (srv = await startServer()));
after(async () => srv.close());

const allowViewing = (c: Client, extra: Record<string, unknown> = {}) =>
  c.patch('/api/privacy/settings', { allowOthersToViewCreations: true, ...extra });

describe('project privacy & publishing', () => {
  it('new projects and settings are private by default', async () => {
    const a = await signup(srv);
    const s = (await a.client.get('/api/privacy/settings')).body;
    assert.equal(s.profileVisibility, 'private');
    assert.equal(s.allowRemix, false);
    assert.equal(s.allowOthersToViewCreations, false);
    const p = await createProject(a.client);
    const got = (await a.client.get(`/api/projects/${p.id}`)).body;
    assert.equal(got.sharing.visibility, 'private');
    assert.equal(got.sharing.remix, 'disabled');
  });

  it('one user cannot read, edit, delete or thumbnail another user\'s private project by changing the id', async () => {
    const a = await signup(srv);
    const b = await signup(srv);
    const p = await createProject(a.client, 'secret monster');
    const anon = new Client(srv.url);
    for (const c of [b.client, anon]) {
      assert.equal((await c.get(`/api/projects/${p.id}`)).status, 404);
      assert.equal((await c.get(`/api/projects/${p.id}/thumbnail`)).status, 404);
    }
    assert.equal((await b.client.put(`/api/projects/${p.id}`, { name: 'hacked', document: { schemaVersion: 1, parts: [] } })).status, 404);
    assert.equal((await b.client.del(`/api/projects/${p.id}`)).status, 404);
    assert.equal((await b.client.post(`/api/projects/${p.id}/publish`, { confirm: true })).status, 404);
    const mine = (await b.client.get('/api/projects')).body as { id: string }[];
    assert.ok(!mine.some((x) => x.id === p.id));
    assert.equal((await a.client.get(`/api/projects/${p.id}`)).status, 200);
  });

  it('publishing requires explicit confirmation and the viewing setting', async () => {
    const a = await signup(srv);
    const p = await createProject(a.client);
    assert.equal((await a.client.post(`/api/projects/${p.id}/publish`, {})).status, 400, 'no confirm');
    const blocked = await a.client.post(`/api/projects/${p.id}/publish`, { confirm: true });
    assert.equal(blocked.status, 409);
    assert.equal(blocked.body.error.code, 'viewing_disabled');
    await allowViewing(a.client);
    assert.equal((await a.client.post(`/api/projects/${p.id}/publish`, { confirm: true })).status, 200);
    const anon = new Client(srv.url);
    assert.equal((await anon.get(`/api/projects/${p.id}`)).status, 200);
  });

  it('turning off "allow others to view" hides already-published work immediately (backend enforced)', async () => {
    const a = await signup(srv);
    await allowViewing(a.client);
    const p = await createProject(a.client);
    await a.client.post(`/api/projects/${p.id}/publish`, { confirm: true });
    const anon = new Client(srv.url);
    assert.equal((await anon.get(`/api/projects/${p.id}`)).status, 200);
    await a.client.patch('/api/privacy/settings', { allowOthersToViewCreations: false });
    assert.equal((await anon.get(`/api/projects/${p.id}`)).status, 404);
  });

  it('unpublishing makes a creation private again', async () => {
    const a = await signup(srv);
    await allowViewing(a.client);
    const p = await createProject(a.client);
    await a.client.post(`/api/projects/${p.id}/publish`, { confirm: true, inGallery: true });
    await a.client.post(`/api/projects/${p.id}/unpublish`);
    assert.equal((await new Client(srv.url).get(`/api/projects/${p.id}`)).status, 404);
  });

  it('remix is refused when disabled, even for a published creation', async () => {
    const a = await signup(srv);
    const b = await signup(srv);
    await allowViewing(a.client);
    const p = await createProject(a.client);
    await a.client.post(`/api/projects/${p.id}/publish`, { confirm: true });
    const r = await b.client.post(`/api/projects/${p.id}/remix`, { kind: 'remix' });
    assert.equal(r.status, 403);
    assert.equal(r.body.error.code, 'remix_not_allowed');
  });

  it('cannot publish with remix allowed while the account-level remix setting is off', async () => {
    const a = await signup(srv);
    await allowViewing(a.client);
    const p = await createProject(a.client);
    const r = await a.client.post(`/api/projects/${p.id}/publish`, { confirm: true, remix: 'allowed_with_attribution' });
    assert.equal(r.status, 409);
    assert.equal(r.body.error.code, 'remix_disabled');
  });

  it('remix enabled: creates a copy that preserves attribution and records the source', async () => {
    const a = await signup(srv);
    const b = await signup(srv);
    await allowViewing(a.client, { allowRemix: true });
    const p = await createProject(a.client, 'Original Beast');
    await a.client.post(`/api/projects/${p.id}/publish`, { confirm: true, remix: 'allowed_with_attribution' });
    const r = await b.client.post(`/api/projects/${p.id}/remix`, { kind: 'remix' });
    assert.equal(r.status, 201);
    assert.equal(r.body.remixOf.projectId, p.id);
    assert.equal(r.body.remixOf.projectName, 'Original Beast');
    const aName = (await a.client.get('/api/auth/me')).body.user.displayName;
    assert.equal(r.body.remixOf.ownerName, aName);
    assert.equal(r.body.sharing.visibility, 'private', 'remix starts private');
    // Attribution survives the remixer editing their copy.
    const full = (await b.client.get(`/api/projects/${r.body.id}`)).body;
    await b.client.put(`/api/projects/${r.body.id}`, { name: 'My edit', document: full.document });
    assert.equal((await b.client.get(`/api/projects/${r.body.id}`)).body.remixOf.projectId, p.id);
  });

  it('profile visibility: private profiles are 404 to others; public profiles show only visible creations', async () => {
    const a = await signup(srv);
    const anon = new Client(srv.url);
    assert.equal((await anon.get(`/api/creators/${a.user.username}`)).status, 404);
    assert.equal((await a.client.get(`/api/creators/${a.user.username}`)).status, 200, 'owner sees own profile');
    await a.client.patch('/api/privacy/settings', { profileVisibility: 'public', allowOthersToViewCreations: true });
    const pub = await createProject(a.client, 'shown');
    await createProject(a.client, 'hidden');
    await a.client.post(`/api/projects/${pub.id}/publish`, { confirm: true });
    const prof = await anon.get(`/api/creators/${a.user.username}`);
    assert.equal(prof.status, 200);
    assert.deepEqual(prof.body.creations.map((x: { name: string }) => x.name), ['shown']);
    assert.ok(!('email' in prof.body));
  });

  it('community gallery and creator listings require opt-in', async () => {
    const a = await signup(srv);
    await a.client.patch('/api/privacy/settings', { allowOthersToViewCreations: true, profileVisibility: 'public' });
    const p = await createProject(a.client, 'gallery piece');
    await a.client.post(`/api/projects/${p.id}/publish`, { confirm: true, inGallery: true });
    const anon = new Client(srv.url);
    const ids = () => anon.get('/api/community/creations').then((r) => r.body.map((x: { id: string }) => x.id));
    assert.ok(!(await ids()).includes(p.id), 'not in gallery until search opt-in');
    await a.client.patch('/api/privacy/settings', { showInCommunitySearch: true });
    assert.ok((await ids()).includes(p.id));
    const creators = () => anon.get('/api/creators').then((r) => r.body.map((x: { username: string }) => x.username));
    assert.ok(!(await creators()).includes(a.user.username));
    await a.client.patch('/api/privacy/settings', { showInCreatorListings: true });
    assert.ok((await creators()).includes(a.user.username));
  });
});
