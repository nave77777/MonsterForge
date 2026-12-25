/** Re-index asset storage into the database. Usage: npm run assets:sync */
import { createContext } from '../src/context.js';
import { syncAssetsFromStorage } from '../src/assets/registry.js';

const ctx = await createContext();
const report = await syncAssetsFromStorage(ctx);
console.log(`Registered ${report.registered.length} assets, removed ${report.removed.length}.`);
for (const e of report.errors) console.error(`  ✗ ${e.file}: ${e.message}`);
await ctx.repo.close();
process.exit(report.errors.length ? 1 : 0);
