import { AssetManifestSchema, type AssetManifest, type AssetRecord } from '@monsterforge/shared';
import type { AppContext } from '../context.js';
import type { AssetRow } from '../repo/Repository.js';

export const assetFolder = (m: Pick<AssetManifest, 'category' | 'id'>) => `assets/${m.category}/${m.id}`;

export function toAssetRecord(ctx: AppContext, row: AssetRow): AssetRecord {
  const v = encodeURIComponent(row.updatedAt.getTime().toString(36));
  return {
    ...row.manifest,
    modelUrl: `${ctx.storage.publicUrl(row.modelKey)}?v=${v}`,
    previewUrl: row.previewKey ? `${ctx.storage.publicUrl(row.previewKey)}?v=${v}` : null,
    createdAt: row.createdAt.toISOString(),
    updatedAt: row.updatedAt.toISOString(),
  };
}

/** Write a manifest to storage and index it in the database. */
export async function registerAsset(ctx: AppContext, manifest: AssetManifest) {
  const row = await indexAsset(ctx, manifest);
  await ctx.storage.put(`${assetFolder(manifest)}/asset.json`, Buffer.from(JSON.stringify(manifest, null, 2)));
  return row;
}

/** Index a manifest that is already in storage. */
async function indexAsset(ctx: AppContext, manifest: AssetManifest) {
  const folder = assetFolder(manifest);
  const modelKey = `${folder}/${manifest.model}`;
  if (!(await ctx.storage.exists(modelKey))) {
    throw new Error(`Model file missing for asset "${manifest.id}": ${modelKey}`);
  }
  const previewKey = manifest.preview ? `${folder}/${manifest.preview}` : null;
  const hasPreview = previewKey ? await ctx.storage.exists(previewKey) : false;
  return ctx.repo.assets.upsert({
    id: manifest.id,
    name: manifest.name,
    category: manifest.category,
    tags: manifest.tags.map((t) => t.toLowerCase()),
    source: manifest.source,
    manifest,
    modelKey,
    previewKey: hasPreview ? previewKey : null,
  });
}

export interface SyncReport {
  registered: string[];
  removed: string[];
  errors: { file: string; message: string }[];
}

/**
 * Rebuild the asset index from storage. Every `assets/<category>/<id>/asset.json`
 * is validated and upserted; index rows whose folder disappeared are removed.
 * This is how a drop of Blender-exported assets goes live.
 */
export async function syncAssetsFromStorage(ctx: AppContext): Promise<SyncReport> {
  const report: SyncReport = { registered: [], removed: [], errors: [] };
  const manifests = (await ctx.storage.list('assets')).filter((k) => k.endsWith('/asset.json'));
  const seen = new Set<string>();

  const register = async (key: string) => {
    try {
      const raw = JSON.parse((await ctx.storage.get(key))!.toString('utf8'));
      const manifest = AssetManifestSchema.parse(raw);
      const expected = `${assetFolder(manifest)}/asset.json`;
      if (expected !== key) throw new Error(`Folder must be ${expected} (category/id mismatch)`);
      if (seen.has(manifest.id)) throw new Error(`Duplicate asset id "${manifest.id}"`);
      seen.add(manifest.id);
      await indexAsset(ctx, manifest);
      report.registered.push(manifest.id);
    } catch (err) {
      report.errors.push({ file: key, message: err instanceof Error ? err.message : String(err) });
    }
  };
  // In groups, so the file database writes itself a few times instead of once per part.
  for (let i = 0; i < manifests.length; i += 100) await Promise.all(manifests.slice(i, i + 100).map(register));

  for (const id of await ctx.repo.assets.ids()) {
    if (!seen.has(id)) {
      await ctx.repo.assets.delete(id);
      report.removed.push(id);
    }
  }
  return report;
}
