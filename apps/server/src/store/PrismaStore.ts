import { PrismaClient } from '@prisma/client';
import type { Collection, CollectionName, Store } from './Store.js';

/** Collection name -> Prisma model delegate name (see prisma/schema.prisma). */
const MODEL: Record<CollectionName, string> = {
  users: 'user',
  sessions: 'session',
  securityEvents: 'securityEvent',
  passwordResets: 'passwordReset',
  consents: 'consentRecord',
  deletionRequests: 'deletionRequest',
  exportRequests: 'exportRequest',
  reports: 'report',
  moderationActions: 'moderationAction',
  appeals: 'appeal',
  legalDocuments: 'legalDocument',
  legalVersions: 'legalVersion',
  auditLog: 'auditLogEntry',
  incidents: 'incident',
};

// Timestamp columns are DateTime in PostgreSQL and ISO strings in the app.
const isDateKey = (k: string) => k.endsWith('At') || k === 'effectiveDate' || k === 'backupPurgeAfter';

function toDb(row: Record<string, unknown>) {
  const out: Record<string, unknown> = {};
  for (const [k, v] of Object.entries(row)) {
    if (v === undefined) continue;
    out[k] = isDateKey(k) && typeof v === 'string' ? new Date(v) : v;
  }
  return out;
}

function fromDb<T>(row: Record<string, unknown> | null): T | null {
  if (!row) return null;
  const out: Record<string, unknown> = {};
  for (const [k, v] of Object.entries(row)) out[k] = v instanceof Date ? v.toISOString() : v;
  return out as T;
}

type Delegate = {
  findUnique(a: unknown): Promise<Record<string, unknown> | null>;
  findMany(a: unknown): Promise<Record<string, unknown>[]>;
  findFirst(a: unknown): Promise<Record<string, unknown> | null>;
  create(a: unknown): Promise<Record<string, unknown>>;
  update(a: unknown): Promise<Record<string, unknown>>;
  delete(a: unknown): Promise<unknown>;
  deleteMany(a: unknown): Promise<{ count: number }>;
  count(a: unknown): Promise<number>;
};

/** PostgreSQL implementation. Enabled when DATABASE_URL is set. */
export class PrismaStore implements Store {
  readonly kind = 'postgres' as const;
  private readonly db = new PrismaClient();

  async connect() {
    await this.db.$connect();
    return this;
  }

  collection<T extends { id: string }>(name: CollectionName): Collection<T> {
    const d = (this.db as unknown as Record<string, Delegate>)[MODEL[name]];
    const where = (w: Partial<T>) => toDb(w as Record<string, unknown>);
    return {
      get: async (id) => fromDb<T>(await d.findUnique({ where: { id } })),
      find: async (w) => (await d.findMany({ where: where(w) })).map((r) => fromDb<T>(r)!),
      findOne: async (w) => fromDb<T>(await d.findFirst({ where: where(w) })),
      list: async () => (await d.findMany({})).map((r) => fromDb<T>(r)!),
      insert: async (row) => fromDb<T>(await d.create({ data: toDb(row as Record<string, unknown>) }))!,
      update: async (id, patch) => {
        try {
          return fromDb<T>(await d.update({ where: { id }, data: toDb(patch as Record<string, unknown>) }));
        } catch (err) {
          if ((err as { code?: string }).code === 'P2025') return null;
          throw err;
        }
      },
      delete: async (id) => (await d.deleteMany({ where: { id } })).count > 0,
      deleteWhere: async (w) => (await d.deleteMany({ where: where(w) })).count,
      count: async (w) => d.count({ where: w ? where(w) : {} }),
    };
  }

  async close() {
    await this.db.$disconnect();
  }
}
