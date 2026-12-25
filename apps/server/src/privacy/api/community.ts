/** Public community endpoints. Everything here passes through the permission layer. */
import { Router } from 'express';
import { z } from 'zod';
import type { AppContext } from '../../context.js';
import { notFound, route } from '../../http.js';
import type { UserRecord } from '../../auth/types.js';
import { canViewProfile, inCommunityGallery, isPubliclyVisible } from '../permissions/projects.js';

const card = (p: { id: string; name: string; thumbnailKey: string | null; updatedAt: Date; remix: string; partCount: number; showAttribution: boolean }, owner: UserRecord | null) => ({
  id: p.id,
  name: p.name,
  partCount: p.partCount,
  thumbnailUrl: p.thumbnailKey ? `/api/projects/${p.id}/thumbnail?v=${p.updatedAt.getTime().toString(36)}` : null,
  remixAllowed: p.remix === 'allowed_with_attribution' && !!owner?.privacy.allowRemix,
  creator: owner && p.showAttribution ? { username: owner.username, displayName: owner.displayName } : null,
});

export function communityRoutes(ctx: AppContext) {
  const r = Router();
  const users = () => ctx.store.collection<UserRecord>('users');

  r.get(
    '/community/creations',
    route(async (req, res) => {
      const { q } = z.object({ q: z.string().max(80).optional() }).parse(req.query);
      const rows = await ctx.repo.projects.query({ visibility: 'public', inGallery: true });
      const cache = new Map<string, UserRecord | null>();
      const out = [];
      for (const p of rows) {
        if (!p.ownerId) continue;
        if (!cache.has(p.ownerId)) cache.set(p.ownerId, await users().get(p.ownerId));
        const owner = cache.get(p.ownerId)!;
        if (!inCommunityGallery(p, owner)) continue;
        if (q && !p.name.toLowerCase().includes(q.toLowerCase())) continue;
        out.push(card(p, owner));
      }
      res.json(out.slice(0, 200));
    }),
  );

  r.get(
    '/creators',
    route(async (_req, res) => {
      const all = await users().find({ status: 'active' });
      res.json(
        all
          .filter((u) => u.privacy.profileVisibility === 'public' && u.privacy.showInCreatorListings)
          .map((u) => ({ username: u.username, displayName: u.displayName, hasAvatar: !!u.avatarKey }))
          .slice(0, 200),
      );
    }),
  );

  r.get(
    '/creators/:username',
    route(async (req, res) => {
      const u = await users().findOne({ username: req.params.username.toLowerCase() });
      if (!u || !canViewProfile(req.auth?.user, u)) throw notFound('Creator');
      const projects = (await ctx.repo.projects.query({ ownerId: u.id, visibility: 'public' })).filter((p) => isPubliclyVisible(p, u));
      res.json({
        id: u.id,
        username: u.username,
        displayName: u.displayName,
        hasAvatar: !!u.avatarKey,
        memberSince: u.createdAt.slice(0, 7),
        creations: projects.map((p) => card(p, u)),
      });
    }),
  );

  r.get(
    '/users/:id/avatar',
    route(async (req, res) => {
      const u = await users().get(req.params.id);
      if (!u || !u.avatarKey || !canViewProfile(req.auth?.user, u)) throw notFound('Avatar');
      const buf = await ctx.storage.get(u.avatarKey);
      if (!buf) throw notFound('Avatar');
      const ext = u.avatarKey.split('.').pop();
      res.setHeader('Content-Type', ext === 'png' ? 'image/png' : ext === 'webp' ? 'image/webp' : 'image/jpeg');
      res.setHeader('Cache-Control', 'private, max-age=300');
      res.send(buf);
    }),
  );

  return r;
}
