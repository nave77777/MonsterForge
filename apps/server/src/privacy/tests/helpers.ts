import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import type { AddressInfo } from 'node:net';
import { createContext, type AppContext } from '../../context.js';
import { createApp } from '../../app.js';
import { OutboxMailer } from '../../auth/mailer.js';
import type { UserRecord } from '../../auth/types.js';
import { setRateLimitScale } from '../../auth/middleware.js';

export interface TestServer {
  ctx: AppContext;
  url: string;
  mailer: OutboxMailer;
  close(): Promise<void>;
}

/** Isolated server: in-memory database, temp file storage, captured email. */
export async function startServer(opts: { rateScale?: number } = {}): Promise<TestServer> {
  setRateLimitScale(opts.rateScale ?? 100);
  const dir = await fs.mkdtemp(path.join(os.tmpdir(), 'mf-test-'));
  const mailer = new OutboxMailer(null);
  const ctx = await createContext({ memory: true, storageDir: dir, secretKey: 'test-secret-key', mailer });
  const app = createApp(ctx, { serveWeb: false });
  const server = await new Promise<import('node:http').Server>((resolve) => {
    const s = app.listen(0, () => resolve(s));
  });
  const { port } = server.address() as AddressInfo;
  return {
    ctx,
    mailer,
    url: `http://127.0.0.1:${port}`,
    close: async () => {
      await new Promise((r) => server.close(r));
      await fs.rm(dir, { recursive: true, force: true });
    },
  };
}

/** Browser-like client: keeps cookies and sends the CSRF header like the web app does. */
export class Client {
  cookies = new Map<string, string>();
  constructor(private readonly base: string) {}

  private store(res: Response) {
    for (const c of res.headers.getSetCookie()) {
      const [pair, ...attrs] = c.split(';');
      const i = pair.indexOf('=');
      const name = pair.slice(0, i).trim();
      const value = decodeURIComponent(pair.slice(i + 1));
      if (attrs.some((a) => a.trim().toLowerCase() === 'max-age=0')) this.cookies.delete(name);
      else this.cookies.set(name, value);
    }
  }

  async req(method: string, p: string, body?: unknown, opts: { csrf?: boolean; raw?: { type: string; data: Buffer } } = {}) {
    if (!this.cookies.has('mf_csrf')) this.store(await fetch(`${this.base}/api/system`));
    const headers: Record<string, string> = { cookie: [...this.cookies].map(([k, v]) => `${k}=${encodeURIComponent(v)}`).join('; ') };
    if (opts.csrf !== false) headers['x-csrf-token'] = this.cookies.get('mf_csrf') ?? '';
    let payload: BodyInit | undefined;
    if (opts.raw) {
      headers['content-type'] = opts.raw.type;
      payload = new Uint8Array(opts.raw.data);
    } else if (body !== undefined) {
      headers['content-type'] = 'application/json';
      payload = JSON.stringify(body);
    }
    const res = await fetch(`${this.base}${p}`, { method, headers, body: payload });
    this.store(res);
    const text = await res.text();
    let json: unknown = null;
    try {
      json = text ? JSON.parse(text) : null;
    } catch {
      json = text;
    }
    return { status: res.status, body: json as any, headers: res.headers }; // eslint-disable-line @typescript-eslint/no-explicit-any
  }

  get = (p: string) => this.req('GET', p);
  post = (p: string, b?: unknown, o?: { csrf?: boolean }) => this.req('POST', p, b ?? {}, o);
  put = (p: string, b?: unknown) => this.req('PUT', p, b);
  patch = (p: string, b?: unknown) => this.req('PATCH', p, b);
  del = (p: string, b?: unknown) => this.req('DELETE', p, b);
}

let n = 0;
export async function signup(srv: TestServer, overrides: Record<string, unknown> = {}) {
  n += 1;
  const c = new Client(srv.url);
  const creds = { email: `user${n}-${Date.now()}@example.test`, password: 'correct horse battery', username: `user${n}_${Math.floor(Math.random() * 1e6)}` };
  const res = await c.post('/api/auth/signup', {
    ...creds,
    displayName: `User ${n}`,
    jurisdiction: 'US',
    birthYear: 1990,
    birthMonth: 1,
    acceptTerms: true,
    ...overrides,
  });
  if (res.status !== 201) throw new Error(`signup failed: ${res.status} ${JSON.stringify(res.body)}`);
  return { client: c, user: res.body.user as { id: string; username: string; email: string }, ...creds };
}

export async function setRole(srv: TestServer, userId: string, role: UserRecord['role']) {
  await srv.ctx.store.collection<UserRecord>('users').update(userId, { role });
}

export const DOC = { schemaVersion: 1, parts: [], print: { heightMm: 75, base: true, baseDiameterMm: 32 } };

export async function createProject(c: Client, name = 'Test monster') {
  const r = await c.post('/api/projects', { name, document: DOC });
  if (r.status !== 201) throw new Error(`create project failed ${r.status} ${JSON.stringify(r.body)}`);
  return r.body as { id: string };
}
