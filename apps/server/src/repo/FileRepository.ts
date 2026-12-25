import fs from 'node:fs/promises';
import path from 'node:path';
import { randomUUID } from 'node:crypto';
import type {
  AssetQuery,
  AssetRow,
  AssetUpsert,
  ProjectCreate,
  ProjectRow,
  ProjectUpdate,
  Repository,
} from './Repository.js';
import { matchesAssetQuery, PROJECT_DEFAULTS, type ProjectQuery } from './Repository.js';

interface DbFile {
  assets: Record<string, AssetRow>;
  projects: Record<string, ProjectRow>;
}

const reviveDates = <T extends { createdAt: Date; updatedAt: Date }>(row: T): T => ({
  ...row,
  createdAt: new Date(row.createdAt),
  updatedAt: new Date(row.updatedAt),
});

/**
 * Zero-setup JSON database for local development and demos. Writes are
 * serialized and atomic (temp file + rename). Not meant for multi-instance
 * production — set DATABASE_URL to use PostgreSQL.
 */
export class FileRepository implements Repository {
  readonly kind = 'file' as const;
  private data: DbFile = { assets: {}, projects: {} };
  private writeChain: Promise<void> = Promise.resolve();

  private constructor(private readonly file: string | null) {}

  /** file = null keeps everything in memory (tests). */
  static async open(file: string | null) {
    const repo = new FileRepository(file);
    try {
      if (!file) return repo;
      const raw = JSON.parse(await fs.readFile(file, 'utf8')) as DbFile;
      for (const [k, v] of Object.entries(raw.assets ?? {})) repo.data.assets[k] = reviveDates(v);
      for (const [k, v] of Object.entries(raw.projects ?? {})) {
        const p = reviveDates({ ...PROJECT_DEFAULTS, ...v });
        repo.data.projects[k] = { ...p, publishedAt: p.publishedAt ? new Date(p.publishedAt) : null };
      }
    } catch (err) {
      if ((err as NodeJS.ErrnoException).code !== 'ENOENT') throw err;
    }
    return repo;
  }

  private persist() {
    if (!this.file) return this.writeChain;
    const file = this.file;
    this.writeChain = this.writeChain.then(async () => {
      await fs.mkdir(path.dirname(file), { recursive: true });
      const tmp = `${file}.tmp`;
      await fs.writeFile(tmp, JSON.stringify(this.data, null, 1));
      await fs.rename(tmp, file);
    });
    return this.writeChain;
  }

  assets = {
    list: async (query?: AssetQuery) =>
      Object.values(this.data.assets)
        .filter((r) => matchesAssetQuery(r, query))
        .sort((a, b) => a.category.localeCompare(b.category) || a.name.localeCompare(b.name)),
    get: async (id: string) => this.data.assets[id] ?? null,
    upsert: async (row: AssetUpsert) => {
      const now = new Date();
      const prev = this.data.assets[row.id];
      const next: AssetRow = { ...row, createdAt: prev?.createdAt ?? now, updatedAt: now };
      this.data.assets[row.id] = next;
      await this.persist();
      return next;
    },
    delete: async (id: string) => {
      delete this.data.assets[id];
      await this.persist();
    },
    ids: async () => Object.keys(this.data.assets),
  };

  projects = {
    list: async () =>
      Object.values(this.data.projects).sort((a, b) => b.updatedAt.getTime() - a.updatedAt.getTime()),
    query: async (q: ProjectQuery) =>
      Object.values(this.data.projects)
        .filter((p) => (q.ownerId === undefined || p.ownerId === q.ownerId) && (!q.visibility || p.visibility === q.visibility) && (q.inGallery === undefined || p.inGallery === q.inGallery))
        .sort((a, b) => b.updatedAt.getTime() - a.updatedAt.getTime()),
    get: async (id: string) => this.data.projects[id] ?? null,
    create: async (data: ProjectCreate) => {
      const now = new Date();
      const row: ProjectRow = { ...data, id: randomUUID(), createdAt: now, updatedAt: now };
      this.data.projects[row.id] = row;
      await this.persist();
      return row;
    },
    update: async (id: string, data: ProjectUpdate) => {
      const prev = this.data.projects[id];
      if (!prev) return null;
      const row: ProjectRow = { ...prev, ...data, updatedAt: new Date() };
      this.data.projects[id] = row;
      await this.persist();
      return row;
    },
    delete: async (id: string) => {
      if (!this.data.projects[id]) return false;
      delete this.data.projects[id];
      await this.persist();
      return true;
    },
    count: async () => Object.keys(this.data.projects).length,
  };

  async close() {
    await this.writeChain;
  }
}
