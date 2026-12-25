import fs from 'node:fs/promises';
import path from 'node:path';
import { assertSafeKey, type StorageProvider } from './StorageProvider.js';

export class LocalStorage implements StorageProvider {
  readonly kind = 'local';

  constructor(
    readonly root: string,
    private readonly urlPrefix = '/files',
    /** Optional separate folder for the `assets/` prefix (desktop app: bundled, read-only library). */
    private readonly assetsRoot: string | null = null,
  ) {}

  private abs(key: string) {
    const parts = assertSafeKey(key).split('/');
    if (this.assetsRoot && parts[0] === 'assets') return path.join(this.assetsRoot, ...parts.slice(1));
    return path.join(this.root, ...parts);
  }

  /** Root directory a stored file key lives under (used by list()). */
  private rootFor(prefix: string) {
    return this.assetsRoot && prefix.split('/')[0] === 'assets' ? { dir: this.assetsRoot, keyPrefix: 'assets/' } : { dir: this.root, keyPrefix: '' };
  }

  async put(key: string, data: Buffer) {
    const file = this.abs(key);
    await fs.mkdir(path.dirname(file), { recursive: true });
    const tmp = `${file}.${process.pid}.tmp`;
    await fs.writeFile(tmp, data);
    await fs.rename(tmp, file);
  }

  async get(key: string) {
    try {
      return await fs.readFile(this.abs(key));
    } catch (err) {
      if ((err as NodeJS.ErrnoException).code === 'ENOENT') return null;
      throw err;
    }
  }

  async exists(key: string) {
    try {
      await fs.access(this.abs(key));
      return true;
    } catch {
      return false;
    }
  }

  async delete(key: string) {
    await fs.rm(this.abs(key), { force: true });
  }

  async deletePrefix(prefix: string) {
    await fs.rm(this.abs(prefix), { recursive: true, force: true });
  }

  async list(prefix: string) {
    const base = this.abs(prefix);
    const { dir: root, keyPrefix } = this.rootFor(prefix);
    const out: string[] = [];
    const walk = async (dir: string) => {
      let entries;
      try {
        entries = await fs.readdir(dir, { withFileTypes: true });
      } catch {
        return;
      }
      for (const e of entries) {
        const p = path.join(dir, e.name);
        if (e.isDirectory()) await walk(p);
        else out.push(keyPrefix + path.relative(root, p).split(path.sep).join('/'));
      }
    };
    await walk(base);
    return out.sort();
  }

  publicUrl(key: string) {
    return `${this.urlPrefix}/${assertSafeKey(key).split('/').map(encodeURIComponent).join('/')}`;
  }
}
