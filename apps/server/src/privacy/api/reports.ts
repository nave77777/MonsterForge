/** User-facing reporting, appeals and counter-notice endpoints (spec §5, §6). */
import { Router } from 'express';
import { z } from 'zod';
import type { AppContext } from '../../context.js';
import { route } from '../../http.js';
import { noStore, rateLimit, requireAuth } from '../../auth/middleware.js';
import { CounterNoticeSchema, ReportInput } from '../services/moderation.js';
import { REPORT_CATEGORIES } from '../types.js';

export function reportRoutes(ctx: AppContext) {
  const r = Router();
  r.use(noStore);

  r.get('/reports/categories', (_req, res) => {
    res.json(REPORT_CATEGORIES);
  });

  // Anyone may report (signed-in or not); rate limited against flooding.
  r.post(
    '/reports',
    rateLimit({ windowMs: 60 * 60_000, max: 20 }),
    route(async (req, res) => {
      const input = ReportInput.parse(req.body);
      const report = await ctx.moderation.submit(input, req.auth?.user ?? null);
      res.status(201).json({ id: report.id, status: report.status, message: `Thanks — report ${report.id} was received. A moderator will review it; reporting alone doesn't remove content.` });
    }),
  );

  r.get(
    '/reports/mine',
    requireAuth,
    route(async (req, res) => {
      const rows = await ctx.moderation.mine(req.auth!.user);
      res.json(rows.map((x) => ({ id: x.id, category: x.category, target: x.target, status: x.status, resolution: x.resolution, createdAt: x.createdAt, openQuestion: x.infoRequests.find((q) => !q.answer)?.question ?? null })));
    }),
  );

  r.post(
    '/reports/:id/answer',
    requireAuth,
    route(async (req, res) => {
      const { answer } = z.object({ answer: z.string().trim().min(1).max(4000) }).parse(req.body);
      await ctx.moderation.answerInfo(req.auth!.user, req.params.id, answer);
      res.json({ message: 'Answer sent to the moderators.' });
    }),
  );

  r.post(
    '/reports/:id/counter-notice',
    requireAuth,
    route(async (req, res) => {
      const input = CounterNoticeSchema.parse(req.body);
      await ctx.moderation.counterNotice(req.auth!.user, req.params.id, input);
      res.json({ message: 'Counter-notice received. A moderator will review it.' });
    }),
  );

  /** Decisions affecting the signed-in user's content or account (they can appeal these). */
  r.get(
    '/moderation/decisions',
    requireAuth,
    route(async (req, res) => {
      const actions = await ctx.moderation.actionsAgainst(req.auth!.user.id);
      const appeals = await ctx.moderation.appeals().find({ userId: req.auth!.user.id });
      const copyrightReports = (await ctx.moderation.list()).filter((x) => x.category === 'copyright' && x.target.type === 'project');
      const mineCopyright = [];
      for (const x of copyrightReports) if ((await ctx.moderation.contentOwner(x.target)) === req.auth!.user.id) mineCopyright.push(x);
      res.json({
        decisions: actions.map((a) => ({ id: a.id, action: a.action, target: a.target, reason: a.reason, createdAt: a.createdAt, reversed: !!a.reversedAt, appeal: appeals.find((ap) => ap.actionId === a.id) ?? null })),
        copyrightClaims: mineCopyright.map((x) => ({ reportId: x.id, target: x.target, status: x.status, claimant: x.copyright?.claimantName, originalWork: x.copyright?.originalWork, counterNotice: x.copyright?.counterNotice ? { status: x.copyright.counterNotice.status, submittedAt: x.copyright.counterNotice.submittedAt } : null })),
      });
    }),
  );

  r.post(
    '/appeals',
    requireAuth,
    route(async (req, res) => {
      const { actionId, statement } = z.object({ actionId: z.string().max(100), statement: z.string().trim().min(10).max(4000) }).parse(req.body);
      const ap = await ctx.moderation.appeal(req.auth!.user, actionId, statement);
      res.status(201).json({ id: ap.id, status: ap.status, message: 'Appeal submitted. A different moderator will review it.' });
    }),
  );

  return r;
}
