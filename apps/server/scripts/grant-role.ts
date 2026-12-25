/**
 * Grant a role to an existing account (bootstrap the first admin; there is no
 * shared admin login). Usage:
 *   npm run grant-role -w @monsterforge/server -- someone@example.com admin
 */
import { createContext } from '../src/context.js';
import type { UserRecord } from '../src/auth/types.js';
import { normalizeEmail } from '../src/auth/service.js';

const [email, role] = process.argv.slice(2);
if (!email || !['user', 'moderator', 'admin'].includes(role)) {
  console.error('Usage: grant-role <email> <user|moderator|admin>');
  process.exit(1);
}
const ctx = await createContext();
const users = ctx.store.collection<UserRecord>('users');
const u = await users.findOne({ emailNormalized: normalizeEmail(email) });
if (!u) {
  console.error('No account with that email. Sign up first.');
  process.exit(1);
}
await users.update(u.id, { role: role as UserRecord['role'] });
await ctx.audit.record({ id: 'cli', role: 'operator' }, 'user.role_changed', u.id, `${u.role} -> ${role} (via CLI)`);
console.log(`${u.username} is now ${role}.`);
await ctx.store.close();
