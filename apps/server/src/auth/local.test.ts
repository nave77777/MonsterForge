import assert from 'node:assert/strict';
import type { AddressInfo } from 'node:net';
import test from 'node:test';
import express from 'express';
import { localHostOnly, sameOriginOnly, securityHeaders } from './middleware.js';
import { request } from 'node:http';

/** node:http, because fetch() refuses to send Host, Origin and Sec-Fetch-Site. */
const get = (port: number, headers: Record<string, string>) =>
  new Promise<{ status: number; headers: Record<string, unknown> }>((resolve, reject) => {
    request({ host: '127.0.0.1', port, path: '/', headers }, (res) => {
      res.resume();
      resolve({ status: res.statusCode!, headers: res.headers });
    })
      .on('error', reject)
      .end();
  });

test('the desktop server answers only its own window', async () => {
  const app = express();
  app.use(localHostOnly, sameOriginOnly, securityHeaders(false));
  app.get('/', (_req, res) => void res.send('ok'));
  const server = app.listen(0, '127.0.0.1');
  await new Promise((r) => server.once('listening', r));
  const { port } = server.address() as AddressInfo;
  const own = `http://127.0.0.1:${port}`;
  try {
    assert.equal((await get(port, {})).status, 200);
    assert.equal((await get(port, { 'sec-fetch-site': 'none' })).status, 200);
    assert.equal((await get(port, { 'sec-fetch-site': 'same-origin', origin: own })).status, 200);

    assert.equal((await get(port, { 'sec-fetch-site': 'cross-site' })).status, 403);
    assert.equal((await get(port, { 'sec-fetch-site': 'same-site' })).status, 403);
    assert.equal((await get(port, { origin: 'https://evil.example' })).status, 403);
    assert.equal((await get(port, { origin: 'null' })).status, 403);
    assert.equal((await get(port, { host: 'evil.example' })).status, 403);

    const csp = String((await get(port, {})).headers['content-security-policy']);
    for (const rule of ["object-src 'none'", "frame-src 'none'", "frame-ancestors 'none'"]) assert.ok(csp.includes(rule), rule);
  } finally {
    server.close();
  }
});
