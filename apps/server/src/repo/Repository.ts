import type { AssetManifest, MonsterDocument, PartCategory } from '@monsterforge/shared';

export interface AssetRow {
  id: string;
  name: string;
  category: PartCategory;
  tags: string[];
  source: string;
  manifest: AssetManifest;
  modelKey: string;
  previewKey: string | null;
  createdAt: Date;
  updatedAt: Date;
}
export type AssetUpsert = Omit<AssetRow, 'createdAt' | 'updatedAt'>;

export interface RemixSource {
  projectId: string;
  projectName: string;
  ownerId: string | null;
  /** Attribution label frozen at remix time ("Deleted creator" if the account is later removed). */
  ownerName: string;
  kind: 'remix' | 'inspiration';
}

export interface ModerationState {
  state: 'visible' | 'hidden' | 'removed';
  reason: string | null;
  actionId: string | null;
}

export interface ProjectRow {
  id: string;
  name: string;
  description: string;
  document: MonsterDocument;
  partCount: number;
  thumbnailKey: string | null;
  /** Owning account; null only for legacy projects saved before accounts existed. */
  ownerId: string | null;
  /** Private by default. Public only through the explicit publish flow. */
  visibility: 'private' | 'public';
  remix: 'disabled' | 'allowed_with_attribution';
  inGallery: boolean;
  showAttribution: boolean;
  publishedAt: Date | null;
  remixOf: RemixSource | null;
  moderation: ModerationState | null;
  createdAt: Date;
  updatedAt: Date;
}
export type ProjectCreate = Omit<ProjectRow, 'id' | 'createdAt' | 'updatedAt'>;
export type ProjectUpdate = Partial<ProjectCreate>;
export interface ProjectQuery {
  ownerId?: string | null;
  visibility?: 'private' | 'public';
  inGallery?: boolean;
}

export const PROJECT_DEFAULTS = {
  ownerId: null,
  visibility: 'private',
  remix: 'disabled',
  inGallery: false,
  showAttribution: true,
  publishedAt: null,
  remixOf: null,
  moderation: null,
} as const satisfies Partial<ProjectRow>;

export interface AssetQuery {
  category?: PartCategory;
  q?: string;
}

/** Persistence boundary. Implemented by PrismaRepository (PostgreSQL) and FileRepository (dev). */
export interface Repository {
  readonly kind: 'postgres' | 'file';
  assets: {
    list(query?: AssetQuery): Promise<AssetRow[]>;
    get(id: string): Promise<AssetRow | null>;
    upsert(row: AssetUpsert): Promise<AssetRow>;
    delete(id: string): Promise<void>;
    ids(): Promise<string[]>;
  };
  projects: {
    list(): Promise<ProjectRow[]>;
    query(q: ProjectQuery): Promise<ProjectRow[]>;
    get(id: string): Promise<ProjectRow | null>;
    create(data: ProjectCreate): Promise<ProjectRow>;
    update(id: string, data: ProjectUpdate): Promise<ProjectRow | null>;
    delete(id: string): Promise<boolean>;
    count(): Promise<number>;
  };
  close(): Promise<void>;
}

export function matchesAssetQuery(row: AssetRow, query: AssetQuery = {}) {
  if (query.category && row.category !== query.category) return false;
  if (query.q) {
    const q = query.q.toLowerCase();
    const hay = [row.name, row.id, row.manifest.description, ...row.tags].join(' ').toLowerCase();
    if (!hay.includes(q)) return false;
  }
  return true;
}
