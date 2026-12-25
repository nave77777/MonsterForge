/**
 * Generic record store used by the auth and privacy modules.
 *
 * Every record has a string `id`; timestamps are ISO strings. Queries are
 * equality filters only (so they map 1:1 onto SQL `WHERE` clauses); anything
 * richer is filtered in the service layer on small result sets.
 *
 * Implementations: FileStore (JSON file, dev + tests) and PrismaStore (PostgreSQL).
 */
export interface Collection<T extends { id: string }> {
  get(id: string): Promise<T | null>;
  find(where: Partial<T>): Promise<T[]>;
  findOne(where: Partial<T>): Promise<T | null>;
  list(): Promise<T[]>;
  insert(row: T): Promise<T>;
  update(id: string, patch: Partial<T>): Promise<T | null>;
  delete(id: string): Promise<boolean>;
  deleteWhere(where: Partial<T>): Promise<number>;
  count(where?: Partial<T>): Promise<number>;
}

export const COLLECTIONS = [
  'users',
  'sessions',
  'securityEvents',
  'passwordResets',
  'consents',
  'deletionRequests',
  'exportRequests',
  'reports',
  'moderationActions',
  'appeals',
  'legalDocuments',
  'legalVersions',
  'auditLog',
  'incidents',
] as const;
export type CollectionName = (typeof COLLECTIONS)[number];

export interface Store {
  readonly kind: 'file' | 'postgres';
  collection<T extends { id: string }>(name: CollectionName): Collection<T>;
  close(): Promise<void>;
}

export function matches<T>(row: T, where: Partial<T>): boolean {
  for (const [k, v] of Object.entries(where)) {
    if ((row as Record<string, unknown>)[k] !== v) return false;
  }
  return true;
}
