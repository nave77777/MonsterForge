import { config } from './config.js';
import { createContext } from './context.js';
import { createApp } from './app.js';
import { syncAssetsFromStorage } from './assets/registry.js';

const ctx = await createContext();

// Index whatever is in asset storage on boot, so dropping files + restarting is enough.
const sync = await syncAssetsFromStorage(ctx);
console.log(`[assets] ${sync.registered.length} registered, ${sync.removed.length} removed, ${sync.errors.length} errors`);
for (const e of sync.errors) console.warn(`[assets] ${e.file}: ${e.message}`);
if (config.production && ctx.mailer.kind === 'outbox') {
  console.warn('[mail] No production email provider configured — password resets and security notices are only written to storage/outbox.');
}

const app = createApp(ctx);
const server = app.listen(config.port, config.host, () => {
  console.log(`MonsterForge API on http://${config.host}:${config.port}  (db: ${ctx.repo.kind}/${ctx.store.kind}, storage: ${config.storageDir})`);
});

const shutdown = async () => {
  server.close();
  await ctx.repo.close();
  await ctx.store.close();
  process.exit(0);
};
process.on('SIGINT', shutdown);
process.on('SIGTERM', shutdown);
