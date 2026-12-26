import { Router } from 'express';
import multer from 'multer';
import { z } from 'zod';
import { AssetManifestSchema, PartCategorySchema, PART_CATEGORIES, CATEGORY_INFO } from '@monsterforge/shared';
import type { AppContext } from '../context.js';
import { HttpError, notFound, route } from '../http.js';
import { requirePermission } from '../auth/middleware.js';
import { assetFolder, registerAsset, syncAssetsFromStorage, toAssetRecord } from '../assets/registry.js';

const upload = multer({ storage: multer.memoryStorage(), limits: { fileSize: 60 * 1024 * 1024, files: 2 } });

const IMAGE_TYPES: Record<string, string> = { 'image/png': 'png', 'image/jpeg': 'jpg', 'image/webp': 'webp' };

function isGlb(buf: Buffer) {
  return buf.length > 20 && buf.toString('ascii', 0, 4) === 'glTF' && buf.readUInt32LE(4) === 2;
}

/** The file's own first bytes must match the type the uploader claims. */
function isImage(buf: Buffer, ext: string) {
  if (ext === 'png') return buf.subarray(0, 8).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]));
  if (ext === 'jpg') return buf.length > 3 && buf[0] === 0xff && buf[1] === 0xd8 && buf[2] === 0xff;
  return buf.toString('latin1', 0, 4) === 'RIFF' && buf.toString('latin1', 8, 12) === 'WEBP';
}

export function assetRoutes(ctx: AppContext) {
  const r = Router();

  r.get(
    '/categories',
    route(async (_req, res) => {
      const rows = await ctx.repo.assets.list();
      res.json(
        PART_CATEGORIES.map((id) => ({
          id,
          ...CATEGORY_INFO[id],
          count: rows.filter((a) => a.category === id).length,
        })),
      );
    }),
  );

  r.get(
    '/assets',
    route(async (req, res) => {
      const query = z
        .object({ category: PartCategorySchema.optional(), q: z.string().max(80).optional() })
        .parse(req.query);
      const rows = await ctx.repo.assets.list(query);
      res.json(rows.map((row) => toAssetRecord(ctx, row)));
    }),
  );

  r.get(
    '/assets/:id',
    route(async (req, res) => {
      const row = await ctx.repo.assets.get(req.params.id);
      if (!row) throw notFound('Asset');
      res.json(toAssetRecord(ctx, row));
    }),
  );

  /** Create or replace an asset: multipart with `manifest` (JSON), `model` (.glb) and optional `preview`. */
  r.post(
    '/assets',
    requirePermission('assets.manage'),
    upload.fields([
      { name: 'model', maxCount: 1 },
      { name: 'preview', maxCount: 1 },
    ]),
    route(async (req, res) => {
      const files = (req.files ?? {}) as Record<string, Express.Multer.File[]>;
      let rawManifest: unknown;
      try {
        rawManifest = JSON.parse(String(req.body.manifest ?? ''));
      } catch {
        throw new HttpError(400, 'invalid_manifest', 'Field "manifest" must be JSON');
      }
      const manifest = AssetManifestSchema.parse({ source: 'upload', ...(rawManifest as object) });
      const folder = assetFolder(manifest);
      const existing = await ctx.repo.assets.get(manifest.id);

      const model = files.model?.[0];
      if (!model && !existing) throw new HttpError(400, 'model_required', 'A .glb model file is required');
      if (model && !isGlb(model.buffer)) throw new HttpError(400, 'invalid_model', 'Model must be a binary glTF 2.0 (.glb) file');

      // Category change: move to the new folder.
      if (existing && existing.category !== manifest.category) {
        const oldFolder = assetFolder(existing.manifest);
        for (const key of await ctx.storage.list(oldFolder)) {
          const buf = await ctx.storage.get(key);
          if (buf) await ctx.storage.put(`${folder}/${key.slice(oldFolder.length + 1)}`, buf);
        }
        await ctx.storage.deletePrefix(oldFolder);
      }

      manifest.model = 'model.glb';
      if (model) await ctx.storage.put(`${folder}/model.glb`, model.buffer);

      const preview = files.preview?.[0];
      if (preview) {
        const ext = IMAGE_TYPES[preview.mimetype];
        if (!ext || !isImage(preview.buffer, ext)) throw new HttpError(400, 'invalid_preview', 'Preview must be PNG, JPEG or WebP');
        manifest.preview = `preview.${ext}`;
        await ctx.storage.put(`${folder}/${manifest.preview}`, preview.buffer);
      } else if (existing?.manifest.preview) {
        manifest.preview = existing.manifest.preview;
      } else {
        delete manifest.preview;
      }

      const row = await registerAsset(ctx, manifest);
      res.status(existing ? 200 : 201).json(toAssetRecord(ctx, row));
    }),
  );

  /** Store a rendered preview image (PNG data URL) — used by the in-browser preview baker. */
  r.put(
    '/assets/:id/preview',
    requirePermission('assets.manage'),
    route(async (req, res) => {
      const { image } = z.object({ image: z.string().startsWith('data:image/png;base64,').max(3_000_000) }).parse(req.body);
      const png = Buffer.from(image.split(',')[1], 'base64');
      if (!isImage(png, 'png')) throw new HttpError(400, 'invalid_preview', 'Preview must be a PNG image');
      const row = await ctx.repo.assets.get(req.params.id);
      if (!row) throw notFound('Asset');
      const manifest = { ...row.manifest, preview: 'preview.png' };
      await ctx.storage.put(`${assetFolder(manifest)}/preview.png`, png);
      res.json(toAssetRecord(ctx, await registerAsset(ctx, manifest)));
    }),
  );

  r.delete(
    '/assets/:id',
    requirePermission('assets.manage'),
    route(async (req, res) => {
      const row = await ctx.repo.assets.get(req.params.id);
      if (!row) throw notFound('Asset');
      await ctx.storage.deletePrefix(assetFolder(row.manifest));
      await ctx.repo.assets.delete(row.id);
      res.status(204).end();
    }),
  );

  r.post(
    '/assets/sync',
    requirePermission('assets.manage'),
    route(async (_req, res) => {
      res.json(await syncAssetsFromStorage(ctx));
    }),
  );

  return r;
}
