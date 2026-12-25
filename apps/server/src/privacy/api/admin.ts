/**
 * Admin Legal & Privacy dashboard API (spec §6, §11). Every route is guarded by
 * a role permission; sensitive reads and every change are audit-logged.
 */
import { Router } from 'express';
import { z } from 'zod';
import type { AppContext } from '../../context.js';
import { HttpError, notFound, route } from '../../http.js';
import { noStore, requirePermission } from '../../auth/middleware.js';
import type { UserRecord } from '../../auth/types.js';
import { ContentRefSchema } from '../services/moderation.js';
import type { DeletionRequest, ExportRequest } from '../types.js';

const Status = z.enum(['open', 'in_review', 'info_requested', 'actioned', 'dismissed', 'closed']);

export function adminRoutes(ctx: AppContext) {
  const r = Router();
  r.use('/admin', noStore);
  const users = () => ctx.store.collection<UserRecord>('users');
  const who = async (id: string | null) => {
    if (!id) return null;
    const u = await users().get(id);
    return u ? { id: u.id, username: u.username, displayName: u.displayName, status: u.status } : { id, username: '(unknown)', displayName: '', status: 'deleted' };
  };

  // ------------------------------------------------------------ overview
  r.get(
    '/admin/overview',
    requirePermission('reports.review'),
    route(async (req, res) => {
      const isAdmin = req.auth!.user.role === 'admin';
      const reports = await ctx.moderation.list();
      res.json({
        role: req.auth!.user.role,
        openReports: reports.filter((x) => ['open', 'in_review', 'info_requested'].includes(x.status)).length,
        openCopyright: reports.filter((x) => x.category === 'copyright' && !['dismissed', 'closed', 'actioned'].includes(x.status)).length,
        openAppeals: (await ctx.moderation.listAppeals()).filter((a) => a.status === 'open').length,
        ...(isAdmin
          ? {
              deletionRequests: await ctx.store.collection('deletionRequests').count(),
              failedDeletions: await ctx.store.collection('deletionRequests').count({ status: 'failed' } as never),
              exportRequests: await ctx.store.collection('exportRequests').count(),
              openIncidents: (await ctx.incidents.list()).filter((i) => i.phase !== 'closed').length,
              legal: await ctx.legal.index(),
            }
          : {}),
      });
    }),
  );

  // ------------------------------------------------------------ reports & moderation
  r.get(
    '/admin/reports',
    requirePermission('reports.review'),
    route(async (req, res) => {
      const { status } = z.object({ status: Status.optional() }).parse(req.query);
      const rows = await ctx.moderation.list(status);
      res.json(rows.map((x) => ({ id: x.id, category: x.category, status: x.status, target: x.target, createdAt: x.createdAt, hasCounterNotice: !!x.copyright?.counterNotice })));
    }),
  );

  r.get(
    '/admin/reports/:id',
    requirePermission('reports.review'),
    route(async (req, res) => {
      const x = await ctx.moderation.get(req.params.id);
      await ctx.audit.record(req.auth!.user, 'report.viewed', x.id, '', req.client.ipPrefix);
      const owner = await ctx.moderation.contentOwner(x.target);
      res.json({ ...x, reporter: await who(x.reporterId), contentOwner: await who(owner) });
    }),
  );

  r.post(
    '/admin/reports/:id/note',
    requirePermission('reports.review'),
    route(async (req, res) => {
      const { note } = z.object({ note: z.string().trim().min(1).max(4000) }).parse(req.body);
      await ctx.moderation.addNote(req.auth!.user, req.params.id, note);
      res.json({ message: 'Note added.' });
    }),
  );

  r.post(
    '/admin/reports/:id/request-info',
    requirePermission('reports.review'),
    route(async (req, res) => {
      const { question } = z.object({ question: z.string().trim().min(5).max(2000) }).parse(req.body);
      await ctx.moderation.requestInfo(req.auth!.user, req.params.id, question);
      res.json({ message: 'Question sent to the reporter.' });
    }),
  );

  r.post(
    '/admin/reports/:id/resolve',
    requirePermission('reports.review'),
    route(async (req, res) => {
      const { status, resolution } = z.object({ status: z.enum(['dismissed', 'closed', 'actioned']), resolution: z.string().trim().min(3).max(2000) }).parse(req.body);
      await ctx.moderation.resolve(req.auth!.user, req.params.id, status, resolution);
      res.json({ message: `Report ${status}.` });
    }),
  );

  r.post(
    '/admin/reports/:id/counter-notice',
    requirePermission('reports.review'),
    route(async (req, res) => {
      const { status } = z.object({ status: z.enum(['under_review', 'accepted', 'rejected']) }).parse(req.body);
      await ctx.moderation.setCounterNoticeStatus(req.auth!.user, req.params.id, status);
      res.json({ message: 'Counter-notice status recorded.' });
    }),
  );

  r.post(
    '/admin/moderation/actions',
    requirePermission('moderation.act'),
    route(async (req, res) => {
      const input = z
        .object({
          reportId: z.string().max(100).nullable().optional(),
          target: ContentRefSchema,
          action: z.enum(['hide_content', 'unhide_content', 'remove_content', 'restrict_account', 'lift_restriction', 'no_action']),
          reason: z.string().trim().min(5).max(2000),
          restrictDays: z.number().int().min(1).max(3650).optional(),
        })
        .parse(req.body);
      if (input.target.type === 'user' && input.target.id === req.auth!.user.id) throw new HttpError(400, 'self_action', 'You cannot moderate your own account.');
      const action = await ctx.moderation.act(req.auth!.user, input);
      res.status(201).json({ id: action.id, message: 'Decision recorded.' });
    }),
  );

  r.get(
    '/admin/appeals',
    requirePermission('appeals.decide'),
    route(async (_req, res) => {
      const rows = await ctx.moderation.listAppeals();
      const out = [];
      for (const a of rows) out.push({ ...a, user: await who(a.userId), action: await ctx.moderation.actions().get(a.actionId) });
      res.json(out);
    }),
  );

  r.post(
    '/admin/appeals/:id/decide',
    requirePermission('appeals.decide'),
    route(async (req, res) => {
      const { outcome, decision } = z.object({ outcome: z.enum(['upheld', 'overturned']), decision: z.string().trim().min(5).max(2000) }).parse(req.body);
      await ctx.moderation.decideAppeal(req.auth!.user, req.params.id, outcome, decision);
      res.json({ message: `Appeal ${outcome}.` });
    }),
  );

  // ------------------------------------------------------------ legal documents
  r.get(
    '/admin/legal/:slug/versions',
    requirePermission('legal.edit'),
    route(async (req, res) => res.json(await ctx.legal.allVersions(req.params.slug))),
  );

  r.post(
    '/admin/legal/:slug/drafts',
    requirePermission('legal.edit'),
    route(async (req, res) => {
      const input = z.object({ version: z.string().regex(/^[0-9A-Za-z.\-]{1,30}$/), body: z.string().min(20).max(200_000), changeNote: z.string().trim().min(3).max(500) }).parse(req.body);
      res.status(201).json(await ctx.legal.createDraft(req.auth!.user, req.params.slug, input));
    }),
  );

  r.post(
    '/admin/legal/:slug/versions/:id/publish',
    requirePermission('legal.edit'),
    route(async (req, res) => {
      const { effectiveDate } = z.object({ effectiveDate: z.string().regex(/^\d{4}-\d{2}-\d{2}$/) }).parse(req.body);
      await ctx.legal.publish(req.auth!.user, req.params.slug, req.params.id, `${effectiveDate}T00:00:00.000Z`);
      res.json({ message: 'Version published. The previous version was archived.' });
    }),
  );

  r.post(
    '/admin/legal/:slug/versions/:id/approve',
    requirePermission('legal.edit'),
    route(async (req, res) => {
      const { counselReference, confirm } = z.object({ counselReference: z.string().trim().min(5).max(500), confirm: z.literal(true) }).parse(req.body);
      void confirm;
      await ctx.legal.markApproved(req.auth!.user, req.params.slug, req.params.id, counselReference);
      res.json({ message: 'Counsel approval recorded for this version.' });
    }),
  );

  // ------------------------------------------------------------ privacy requests & consent
  r.get(
    '/admin/privacy/requests',
    requirePermission('privacy.requests.view'),
    route(async (req, res) => {
      await ctx.audit.record(req.auth!.user, 'privacy.requests_viewed', 'deletion+export', '', req.client.ipPrefix);
      res.json({
        deletions: (await ctx.store.collection<DeletionRequest>('deletionRequests').list()).sort((a, b) => b.createdAt.localeCompare(a.createdAt)),
        exports: (await ctx.store.collection<ExportRequest>('exportRequests').list()).sort((a, b) => b.createdAt.localeCompare(a.createdAt)),
      });
    }),
  );

  r.post(
    '/admin/privacy/deletions/:id/retry',
    requirePermission('privacy.requests.view'),
    route(async (req, res) => {
      const d = await ctx.store.collection<DeletionRequest>('deletionRequests').get(req.params.id);
      if (!d || d.status !== 'failed') throw notFound('Failed deletion request');
      const u = await users().get(d.userId);
      if (!u) throw notFound('User');
      const result = await ctx.accountData.deleteAccount(u, req.client, d.publicContentPolicy);
      await ctx.audit.record(req.auth!.user, 'privacy.deletion_retried', d.id, result.request.status, req.client.ipPrefix);
      res.json({ status: result.request.status });
    }),
  );

  r.get(
    '/admin/consents',
    requirePermission('consent.view'),
    route(async (req, res) => {
      await ctx.audit.record(req.auth!.user, 'consent.viewed', 'consents', '', req.client.ipPrefix);
      res.json(await ctx.consent.all());
    }),
  );

  // ------------------------------------------------------------ incidents
  r.get('/admin/incidents', requirePermission('incidents.manage'), route(async (_req, res) => res.json(await ctx.incidents.list())));

  r.post(
    '/admin/incidents',
    requirePermission('incidents.manage'),
    route(async (req, res) => {
      const input = z.object({ title: z.string().trim().min(3).max(200), severity: z.enum(['low', 'medium', 'high', 'critical']), summary: z.string().trim().min(3).max(4000), affectedData: z.string().trim().max(2000) }).parse(req.body);
      res.status(201).json(await ctx.incidents.create(req.auth!.user, input));
    }),
  );

  r.post(
    '/admin/incidents/:id/advance',
    requirePermission('incidents.manage'),
    route(async (req, res) => {
      const input = z
        .object({
          phase: z.enum(['detection', 'containment', 'investigation', 'recovery', 'user_notification', 'regulatory_notification', 'documentation', 'prevention', 'closed']),
          note: z.string().trim().min(3).max(4000),
          usersNotified: z.boolean().optional(),
          regulatorNotified: z.boolean().optional(),
        })
        .parse(req.body);
      await ctx.incidents.advance(req.auth!.user, req.params.id, input);
      res.json({ message: 'Incident updated.' });
    }),
  );

  // ------------------------------------------------------------ assets, users, audit
  r.get(
    '/admin/asset-uploads',
    requirePermission('assets.manage'),
    route(async (_req, res) => {
      const rows = await ctx.repo.assets.list();
      res.json(rows.filter((a) => a.source === 'upload').map((a) => ({ id: a.id, name: a.name, category: a.category, updatedAt: a.updatedAt.toISOString(), reviewStatus: 'uploaded_by_admin' })));
    }),
  );

  r.post(
    '/admin/users/role',
    requirePermission('roles.manage'),
    route(async (req, res) => {
      const { username, role } = z.object({ username: z.string().max(40), role: z.enum(['user', 'moderator', 'admin']) }).parse(req.body);
      const u = await users().findOne({ username: username.toLowerCase() });
      if (!u || u.status === 'deleted') throw notFound('User');
      if (u.id === req.auth!.user.id) throw new HttpError(400, 'self_role', 'You cannot change your own role.');
      await users().update(u.id, { role });
      await ctx.audit.record(req.auth!.user, 'user.role_changed', u.id, `${u.role} -> ${role}`, req.client.ipPrefix);
      res.json({ message: `${u.username} is now ${role}.` });
    }),
  );

  r.get(
    '/admin/audit-log',
    requirePermission('audit.view'),
    route(async (_req, res) => {
      res.json(await ctx.audit.list(300));
    }),
  );

  return r;
}
