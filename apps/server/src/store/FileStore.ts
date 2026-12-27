import fs from 'node:fs/promises';
import { JsonFile } from '../storage/JsonFile.js';
import { COLLECTIONS, matches, type Collection, type CollectionName, type Store } from './Store.js';

type Data = Record<CollectionName, Record<string, { id: string }>>;

/**
 * JSON-file store for the desktop app, development and tests. Writes are
 * serialized and atomic (see JsonFile). Not for multi-instance production: use PrismaStore.
 */
export class FileStore implements Store {
  readonly kind = 'file' as const;
  private data = Object.fromEntries(COLLECTIONS.map((c) => [c, {}])) as Data;
  private readonly json: JsonFile | null;

  private constructor(file: string | null) {
    this.json = file ? new JsonFile(file, () => JSON.stringify(this.data)) : null;
  }

  /** file = null keeps everything in memory (tests). */
  static async open(file: string | null) {
    const s = new FileStore(file);
    if (file) {
      try {
        const raw = JSON.parse(await fs.readFile(file, 'utf8')) as Partial<Data>;
        for (const c of COLLECTIONS) s.data[c] = raw[c] ?? {};
      } catch (err) {
        if ((err as NodeJS.ErrnoException).code !== 'ENOENT') throw err;
      }
    }
    return s;
  }

  private async persist() {
    await this.json?.save();
  }

  collection<T extends { id: string }>(name: CollectionName): Collection<T> {
    const table = () => this.data[name] as unknown as Record<string, T>;
    const clone = <V>(v: V): V => structuredClone(v);
    return {
      get: async (id) => (table()[id] ? clone(table()[id]) : null),
      find: async (where) => Object.values(table()).filter((r) => matches(r, where)).map(clone),
      findOne: async (where) => {
        const r = Object.values(table()).find((x) => matches(x, where));
        return r ? clone(r) : null;
      },
      list: async () => Object.values(table()).map(clone),
      insert: async (row) => {
        if (table()[row.id]) throw new Error(`Duplicate id ${row.id} in ${name}`);
        table()[row.id] = clone(row);
        await this.persist();
        return clone(row);
      },
      update: async (id, patch) => {
        const cur = table()[id];
        if (!cur) return null;
        const next = { ...cur, ...clone(patch), id };
        table()[id] = next;
        await this.persist();
        return clone(next);
      },
      delete: async (id) => {
        if (!table()[id]) return false;
        delete table()[id];
        await this.persist();
        return true;
      },
      deleteWhere: async (where) => {
        const ids = Object.values(table()).filter((r) => matches(r, where)).map((r) => r.id);
        for (const id of ids) delete table()[id];
        if (ids.length) await this.persist();
        return ids.length;
      },
      count: async (where) => Object.values(table()).filter((r) => !where || matches(r, where)).length,
    };
  }

  async close() {
    await this.json?.close();
  }
}
