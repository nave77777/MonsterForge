import { Router, type Request } from 'express';
import { z } from 'zod';
import { ProjectWriteSchema, PublishSchema, type Project, type ProjectSummary } from '@monsterforge/shared';
import type { AppContext } from '../context.js';
import { HttpError, notFound, route } from '../http.js';
import type { ProjectRow } from '../repo/Repository.js';
import { PROJECT_DEFAULTS } from '../repo/Repository.js';
import type { UserRecord } from '../auth/types.js';
import { requireAuth, requireNotRestricted } from '../auth/middleware.js';
import { canEdit, canRemix, canUseAsInspiration, canView } from '../privacy/permissions/projects.js';

const thumbKey = (id: string) => `projects/${id}/thumbnail.png`;

export function projectRoutes(ctx: AppContext) {
  const r = Router();
  const users = () => ctx.store.collection<UserRecord>('users');
  const ownerOf = async (p: ProjectRow) => (p.ownerId ? users().get(p.ownerId) : null);

  async function summary(p: ProjectRow, viewer: UserRecord | null, owner?: UserRecord | null): Promise<ProjectSummary> {
    owner = owner === undefined ? await ownerOf(p) : owner;
    const isOwner = !!viewer && viewer.id === p.ownerId;
    const staff = viewer?.role === 'moderator' || viewer?.role === 'admin';
    return {
      id: p.id,
      name: p.name,
      description: p.description,
      partCount: p.partCount,
      thumbnailUrl: p.thumbnailKey ? `/api/projects/${p.id}/thumbnail?v=${p.updatedAt.getTime().toString(36)}` : null,
      createdAt: p.createdAt.toISOString(),
      updatedAt: p.updatedAt.toISOString(),
      sharing: { visibility: p.visibility, remix: p.remix, inGallery: p.inGallery, showAttribution: p.showAttribution, publishedAt: p.publishedAt?.toISOString() ?? null },
      isOwner,
      creator: owner && owner.status !== 'deleted' && (p.showAttribution || isOwner) ? { username: owner.username, displayName: owner.displayName } : null,
      remixOf: p.remixOf ? { projectId: p.remixOf.projectId, projectName: p.remixOf.projectName, ownerName: p.remixOf.ownerName, kind: p.remixOf.kind } : null,
      moderation: (isOwner || staff) && p.moderation && p.moderation.state !== 'visible' ? { state: p.moderation.state, reason: p.moderation.reason } : null,
      can: {
        edit: canEdit(viewer, p),
        remix: canRemix(viewer, p, owner ?? null),
        inspire: canUseAsInspiration(viewer, p, owner ?? null),
        report: !isOwner,
      },
    };
  }

  /** Load a project the viewer may see; anything else is a 404 (no existence leak, no IDOR). */
  async function visible(req: Request) {
    const p = await ctx.repo.projects.get(req.params.id);
    if (!p) throw notFound('Project');
    const owner = await ownerOf(p);
    const viewer = req.auth?.user ?? null;
    if (!canView(viewer, p, owner)) throw notFound('Project');
    if (viewer && viewer.id !== p.ownerId && (viewer.role === 'moderator' || viewer.role === 'admin') && p.visibility !== 'public') {
      await ctx.audit.record(viewer, 'project.viewed_private', p.id, 'staff access to private project', req.client.ipPrefix);
    }
    return { p, owner };
  }

  async function owned(req: Request) {
    const p = await ctx.repo.projects.get(req.params.id);
    if (!p || !canEdit(req.auth?.user, p)) throw notFound('Project');
    return p;
  }

  r.get(
    '/projects',
    requireAuth,
    route(async (req, res) => {
      const rows = await ctx.repo.projects.query({ ownerId: req.auth!.user.id });
      res.json(await Promise.all(rows.map((p) => summary(p, req.auth!.user, req.auth!.user))));
    }),
  );

  r.get(
    '/projects/:id',
    route(async (req, res) => {
      const { p, owner } = await visible(req);
      const body: Project = { ...(await summary(p, req.auth?.user ?? null, owner)), document: p.document };
      res.json(body);
    }),
  );

  r.get(
    '/projects/:id/thumbnail',
    route(async (req, res) => {
      const { p } = await visible(req);
      const buf = p.thumbnailKey ? await ctx.storage.get(p.thumbnailKey) : null;
      if (!buf) throw notFound('Thumbnail');
      res.setHeader('Content-Type', 'image/png');
      res.setHeader('Cache-Control', p.visibility === 'public' ? 'public, max-age=300' : 'private, max-age=300');
      res.send(buf);
    }),
  );

  r.post(
    '/projects',
    requireAuth,
    route(async (req, res) => {
      const input = ProjectWriteSchema.parse(req.body);
      const user = req.auth!.user;
      let p = await ctx.repo.projects.create({
        ...PROJECT_DEFAULTS,
        name: input.name,
        description: input.description,
        document: input.document,
        partCount: input.document.parts.length,
        thumbnailKey: null,
        ownerId: user.id,
      });
      if (input.thumbnail) {
        await ctx.storage.put(thumbKey(p.id), Buffer.from(input.thumbnail.split(',')[1], 'base64'));
        p = (await ctx.repo.projects.update(p.id, { thumbnailKey: thumbKey(p.id) }))!;
      }
      res.status(201).json({ ...(await summary(p, user, user)), document: p.document });
    }),
  );

  r.put(
    '/projects/:id',
    requireAuth,
    route(async (req, res) => {
      const prev = await owned(req);
      const input = ProjectWriteSchema.parse(req.body);
      if (input.thumbnail) await ctx.storage.put(thumbKey(prev.id), Buffer.from(input.thumbnail.split(',')[1], 'base64'));
      const p = (await ctx.repo.projects.update(prev.id, {
        name: input.name,
        description: input.description,
        document: input.document,
        partCount: input.document.parts.length,
        ...(input.thumbnail ? { thumbnailKey: thumbKey(prev.id) } : {}),
      }))!;
      res.json({ ...(await summary(p, req.auth!.user, req.auth!.user)), document: p.document });
    }),
  );

  r.delete(
    '/projects/:id',
    requireAuth,
    route(async (req, res) => {
      const p = await owned(req);
      await ctx.repo.projects.delete(p.id);
      await ctx.storage.deletePrefix(`projects/${p.id}`);
      res.status(204).end();
    }),
  );

  r.post(
    '/projects/:id/duplicate',
    requireAuth,
    route(async (req, res) => {
      const src = await owned(req);
      const user = req.auth!.user;
      let p = await ctx.repo.projects.create({
        ...PROJECT_DEFAULTS,
        name: `${src.name} (copy)`.slice(0, 80),
        description: src.description,
        document: src.document,
        partCount: src.partCount,
        thumbnailKey: null,
        ownerId: user.id,
        remixOf: src.remixOf,
      });
      const thumb = src.thumbnailKey ? await ctx.storage.get(src.thumbnailKey) : null;
      if (thumb) {
        await ctx.storage.put(thumbKey(p.id), thumb);
        p = (await ctx.repo.projects.update(p.id, { thumbnailKey: thumbKey(p.id) }))!;
      }
      res.status(201).json(await summary(p, user, user));
    }),
  );

  // ------------------------------------------------------------ sharing

  r.post(
    '/projects/:id/publish',
    requireAuth,
    requireNotRestricted,
    route(async (req, res) => {
      const p = await owned(req);
      const input = PublishSchema.parse(req.body);
      const user = req.auth!.user;
      if (p.moderation && p.moderation.state !== 'visible') throw new HttpError(409, 'moderated', 'This creation is under a moderation decision and cannot be published.');
      if (!user.privacy.allowOthersToViewCreations) {
        throw new HttpError(409, 'viewing_disabled', 'Your privacy settings currently hide all your creations from others. Turn on "Let others see creations I publish" first.');
      }
      if (input.remix === 'allowed_with_attribution' && !user.privacy.allowRemix) {
        throw new HttpError(409, 'remix_disabled', 'Remixing is turned off in your privacy settings. Turn on "Allow remixes" first, or publish with remixing off.');
      }
      const updated = (await ctx.repo.projects.update(p.id, {
        visibility: 'public',
        remix: input.remix,
        inGallery: input.inGallery,
        showAttribution: input.showAttribution,
        publishedAt: new Date(),
      }))!;
      res.json(await summary(updated, user, user));
    }),
  );

  r.post(
    '/projects/:id/unpublish',
    requireAuth,
    route(async (req, res) => {
      const p = await owned(req);
      const updated = (await ctx.repo.projects.update(p.id, { visibility: 'private', inGallery: false, remix: 'disabled', publishedAt: null }))!;
      res.json(await summary(updated, req.auth!.user, req.auth!.user));
    }),
  );

  /** Copy a remixable creation into the viewer's own projects, preserving attribution. */
  r.post(
    '/projects/:id/remix',
    requireAuth,
    requireNotRestricted,
    route(async (req, res) => {
      const { kind } = z.object({ kind: z.enum(['remix', 'inspiration']).default('remix') }).parse(req.body ?? {});
      const { p, owner } = await visible(req);
      const user = req.auth!.user;
      const allowed = kind === 'remix' ? canRemix(user, p, owner) : canUseAsInspiration(user, p, owner);
      if (!allowed) throw new HttpError(403, `${kind}_not_allowed`, kind === 'remix' ? 'The creator has not allowed remixes of this creation.' : 'The creator has not allowed this creation to be used as inspiration.');
      const created = await ctx.repo.projects.create({
        ...PROJECT_DEFAULTS,
        name: `${kind === 'remix' ? 'Remix of' : 'Inspired by'} ${p.name}`.slice(0, 80),
        description: '',
        // A remix copies the geometry; "inspiration" starts empty but keeps the reference and credit.
        document: kind === 'remix' ? p.document : { schemaVersion: 1, parts: [], print: p.document.print },
        partCount: kind === 'remix' ? p.partCount : 0,
        thumbnailKey: null,
        ownerId: user.id,
        remixOf: { projectId: p.id, projectName: p.name, ownerId: owner?.id ?? null, ownerName: owner?.displayName ?? 'Unknown creator', kind },
      });
      res.status(201).json(await summary(created, user, user));
    }),
  );

  return r;
}
