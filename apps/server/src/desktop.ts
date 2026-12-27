/**
 * Entry point used by the desktop app (desktop/). The Electron main process sets
 * STORAGE_DIR (per-user data), ASSETS_DIR (bundled parts library) and WEB_DIST
 * before importing this module, then calls startDesktopServer().
 */
import type { Server } from 'node:http';
import type { AddressInfo } from 'node:net';
import { config } from './config.js';
import { createContext } from './context.js';
import { createApp } from './app.js';
import { syncAssetsFromStorage } from './assets/registry.js';

export async function startDesktopServer(preferredPorts: number[]) {
  const ctx = await createContext();
  const sync = await syncAssetsFromStorage(ctx);
  console.log(`[assets] ${sync.registered.length} registered, ${sync.errors.length} errors`);
  for (const e of sync.errors.slice(0, 5)) console.warn(`[assets] ${e.file}: ${e.message}`);
  const app = createApp(ctx);

  // Bind to loopback only: the app's server is never reachable from the network.
  const listen = (port: number) =>
    new Promise<Server>((resolve, reject) => {
      const s = app.listen(port, '127.0.0.1');
      s.once('listening', () => resolve(s));
      s.once('error', reject);
    });

  let server: Server | null = null;
  for (const port of [...preferredPorts, 0]) {
    try {
      server = await listen(port);
      break;
    } catch (err) {
      if ((err as NodeJS.ErrnoException).code !== 'EADDRINUSE') throw err;
    }
  }
  if (!server) throw new Error('Could not open a local port');
  const { port } = server.address() as AddressInfo;
  console.log(`MonsterForge desktop server on http://127.0.0.1:${port} (data: ${config.storageDir})`);

  return {
    url: `http://127.0.0.1:${port}`,
    async close() {
      const closed = new Promise((r) => server!.close(r));
      // Let a request that is still saving finish, then drop whatever is left open.
      server!.closeIdleConnections();
      const cut = setTimeout(() => server!.closeAllConnections(), 2000);
      await closed;
      clearTimeout(cut);
      const results = await Promise.allSettled([ctx.repo.close(), ctx.store.close()]);
      for (const r of results) if (r.status === 'rejected') throw r.reason;
    },
  };
}
