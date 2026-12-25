/**
 * Reporting, moderation, appeals and copyright notices (spec §5, §6).
 * Submitting a report NEVER changes content by itself; only an explicit,
 * recorded moderator action does.
 */
import { z } from 'zod';
import type { Store } from '../../store/Store.js';
import type { Repository } from '../../repo/Repository.js';
import type { UserRecord } from '../../auth/types.js';
import { newId } from '../../auth/crypto.js';
import { HttpError } from '../../http.js';
import type { AuditService } from './audit.js';
import {
  REPORT_CATEGORIES,
  type Appeal,
  type ContentRef,
  type ModerationAction,
  type ModerationActionType,
  type Report,
  type ReportStatus,
} from '../types.js';

export const ContentRefSchema = z.object({
  type: z.enum(['project', 'user', 'asset', 'other']),
  id: z.string().max(100).nullable(),
  url: z.string().max(500).nullable().optional(),
});

export const CopyrightSchema = z.object({
  claimantName: z.string().trim().min(1).max(200),
  claimantContact: z.string().trim().min(3).max(300),
  originalWork: z.string().trim().min(10).max(4000),
  infringingMaterial: z.string().trim().min(3).max(2000),
  goodFaithStatement: z.literal(true),
  accuracyStatement: z.literal(true),
  signature: z.string().trim().min(2).max(200),
});

export const ReportInput = z.object({
  category: z.enum(REPORT_CATEGORIES),
  explanation: z.string().trim().min(10).max(4000),
  target: ContentRefSchema,
  contact: z.string().trim().max(300).optional(),
  copyright: CopyrightSchema.optional(),
});

export const CounterNoticeSchema = z.object({
  statement: z.string().trim().min(20).max(4000),
  contact: z.string().trim().min(3).max(300),
  signature: z.string().trim().min(2).max(200),
});

export class ModerationService {
  constructor(
    private readonly store: Store,
    private readonly repo: Repository,
    private readonly audit: AuditService,
  ) {}

  reports = () => this.store.collection<Report>('reports');
  actions = () => this.store.collection<ModerationAction>('moderationActions');
  appeals = () => this.store.collection<Appeal>('appeals');

  // ------------------------------------------------------------ reports

  async submit(input: z.infer<typeof ReportInput>, reporter: UserRecord | null) {
    if (input.category === 'copyright' && !input.copyright) {
      throw new HttpError(400, 'copyright_details_required', 'Copyright reports need the notice details (claimant, work, statements, signature).');
    }
    const now = new Date().toISOString();
    const report: Report = {
      id: `RPT-${newId().slice(0, 8).toUpperCase()}`,
      category: input.category,
      explanation: input.explanation,
      target: { type: input.target.type, id: input.target.id, url: input.target.url ?? null },
      reporterId: reporter?.id ?? null,
      reporterContact: input.contact || reporter?.email || null,
      createdAt: now,
      updatedAt: now,
      status: 'open',
      resolution: null,
      moderatorNotes: [],
      infoRequests: [],
      copyright: input.copyright ?? null,
    };
    await this.reports().insert(report);
    return report;
  }

  async list(status?: ReportStatus) {
    const rows = status ? await this.reports().find({ status }) : await this.reports().list();
    return rows.sort((a, b) => b.createdAt.localeCompare(a.createdAt));
  }

  async get(id: string) {
    const r = await this.reports().get(id);
    if (!r) throw new HttpError(404, 'not_found', 'Report not found');
    return r;
  }

  async addNote(mod: UserRecord, id: string, note: string) {
    const r = await this.get(id);
    const notes = [...r.moderatorNotes, { by: mod.id, at: new Date().toISOString(), note }];
    await this.reports().update(id, { moderatorNotes: notes, status: r.status === 'open' ? 'in_review' : r.status, updatedAt: new Date().toISOString() });
    await this.audit.record(mod, 'report.note', id);
  }

  async requestInfo(mod: UserRecord, id: string, question: string) {
    const r = await this.get(id);
    await this.reports().update(id, {
      infoRequests: [...r.infoRequests, { by: mod.id, at: new Date().toISOString(), question }],
      status: 'info_requested',
      updatedAt: new Date().toISOString(),
    });
    await this.audit.record(mod, 'report.request_info', id);
  }

  async answerInfo(user: UserRecord, id: string, answer: string) {
    const r = await this.get(id);
    if (r.reporterId !== user.id) throw new HttpError(404, 'not_found', 'Report not found');
    const reqs = [...r.infoRequests];
    const open = reqs.findIndex((q) => !q.answer);
    if (open < 0) throw new HttpError(400, 'no_question', 'There is no open question on this report.');
    reqs[open] = { ...reqs[open], answer, answeredAt: new Date().toISOString() };
    await this.reports().update(id, { infoRequests: reqs, status: 'in_review', updatedAt: new Date().toISOString() });
  }

  async resolve(mod: UserRecord, id: string, status: Extract<ReportStatus, 'dismissed' | 'closed' | 'actioned'>, resolution: string) {
    await this.get(id);
    await this.reports().update(id, { status, resolution, updatedAt: new Date().toISOString() });
    await this.audit.record(mod, `report.${status}`, id, resolution);
  }

  /** Reports filed by a user (they can follow status and answer questions). */
  async mine(user: UserRecord) {
    return (await this.reports().find({ reporterId: user.id })).sort((a, b) => b.createdAt.localeCompare(a.createdAt));
  }

  // ------------------------------------------------------------ copyright counter-notice

  async counterNotice(user: UserRecord, reportId: string, input: z.infer<typeof CounterNoticeSchema>) {
    const r = await this.get(reportId);
    if (r.category !== 'copyright' || !r.copyright) throw new HttpError(400, 'not_copyright', 'Counter-notices apply to copyright reports only.');
    const owner = await this.contentOwner(r.target);
    if (owner !== user.id) throw new HttpError(404, 'not_found', 'Report not found');
    await this.reports().update(reportId, {
      copyright: { ...r.copyright, counterNotice: { submittedBy: user.id, ...input, submittedAt: new Date().toISOString(), status: 'received' } },
      status: 'in_review',
      updatedAt: new Date().toISOString(),
    });
  }

  async setCounterNoticeStatus(mod: UserRecord, reportId: string, status: 'under_review' | 'accepted' | 'rejected') {
    const r = await this.get(reportId);
    if (!r.copyright?.counterNotice) throw new HttpError(400, 'no_counter_notice', 'No counter-notice on this report.');
    await this.reports().update(reportId, { copyright: { ...r.copyright, counterNotice: { ...r.copyright.counterNotice, status } }, updatedAt: new Date().toISOString() });
    await this.audit.record(mod, 'copyright.counter_notice_status', reportId, status);
  }

  // ------------------------------------------------------------ actions

  async contentOwner(target: ContentRef): Promise<string | null> {
    if (target.type === 'project' && target.id) return (await this.repo.projects.get(target.id))?.ownerId ?? null;
    if (target.type === 'user' && target.id) return target.id;
    return null;
  }

  async act(
    mod: UserRecord,
    input: { reportId?: string | null; target: ContentRef; action: ModerationActionType; reason: string; restrictDays?: number },
  ) {
    const affectedUserId = await this.contentOwner(input.target);
    const action: ModerationAction = {
      id: newId(),
      reportId: input.reportId ?? null,
      target: input.target,
      affectedUserId,
      action: input.action,
      reason: input.reason,
      moderatorId: mod.id,
      createdAt: new Date().toISOString(),
      reversedAt: null,
    };
    await this.apply(action, input.restrictDays);
    await this.actions().insert(action);
    if (input.reportId) await this.reports().update(input.reportId, { status: input.action === 'no_action' ? 'dismissed' : 'actioned', resolution: `${input.action}: ${input.reason}`, updatedAt: new Date().toISOString() });
    await this.audit.record(mod, `moderation.${input.action}`, `${input.target.type}:${input.target.id}`, input.reason);
    return action;
  }

  private async apply(a: ModerationAction, restrictDays?: number) {
    const users = this.store.collection<UserRecord>('users');
    switch (a.action) {
      case 'hide_content':
      case 'remove_content':
      case 'unhide_content': {
        if (a.target.type !== 'project' || !a.target.id) throw new HttpError(400, 'bad_target', 'Content actions apply to projects.');
        const p = await this.repo.projects.get(a.target.id);
        if (!p) throw new HttpError(404, 'not_found', 'Project not found');
        const state = a.action === 'unhide_content' ? 'visible' : a.action === 'hide_content' ? 'hidden' : 'removed';
        await this.repo.projects.update(p.id, { moderation: { state, reason: a.reason, actionId: a.id } });
        return;
      }
      case 'restrict_account':
      case 'lift_restriction': {
        const id = a.affectedUserId;
        if (!id) throw new HttpError(400, 'bad_target', 'No account to restrict.');
        const restrict = a.action === 'restrict_account';
        await users.update(id, {
          status: restrict ? 'restricted' : 'active',
          restrictedUntil: restrict && restrictDays ? new Date(Date.now() + restrictDays * 86400_000).toISOString() : null,
          restrictionReason: restrict ? a.reason : null,
        });
        return;
      }
      case 'no_action':
        return;
    }
  }

  async actionsAgainst(userId: string) {
    return (await this.actions().find({ affectedUserId: userId })).sort((a, b) => b.createdAt.localeCompare(a.createdAt));
  }

  // ------------------------------------------------------------ appeals

  async appeal(user: UserRecord, actionId: string, statement: string) {
    const a = await this.actions().get(actionId);
    if (!a || a.affectedUserId !== user.id) throw new HttpError(404, 'not_found', 'Decision not found');
    if (await this.appeals().findOne({ actionId, status: 'open' })) throw new HttpError(409, 'appeal_open', 'An appeal for this decision is already open.');
    const ap: Appeal = { id: newId(), actionId, userId: user.id, statement, status: 'open', decision: null, decidedBy: null, createdAt: new Date().toISOString(), decidedAt: null };
    await this.appeals().insert(ap);
    return ap;
  }

  async decideAppeal(mod: UserRecord, appealId: string, outcome: 'upheld' | 'overturned', decision: string) {
    const ap = await this.appeals().get(appealId);
    if (!ap || ap.status !== 'open') throw new HttpError(404, 'not_found', 'Open appeal not found');
    const a = await this.actions().get(ap.actionId);
    if (a && a.moderatorId === mod.id && mod.role !== 'admin') {
      throw new HttpError(403, 'conflict_of_interest', 'A different moderator must review appeals of your own decisions.');
    }
    if (outcome === 'overturned' && a && !a.reversedAt) {
      const reverse: Record<string, ModerationActionType> = { hide_content: 'unhide_content', remove_content: 'unhide_content', restrict_account: 'lift_restriction' };
      if (reverse[a.action]) await this.act(mod, { target: a.target, action: reverse[a.action], reason: `Appeal ${ap.id} overturned: ${decision}` });
      await this.actions().update(a.id, { reversedAt: new Date().toISOString() });
    }
    await this.appeals().update(appealId, { status: outcome, decision, decidedBy: mod.id, decidedAt: new Date().toISOString() });
    await this.audit.record(mod, `appeal.${outcome}`, appealId, decision);
  }

  async listAppeals() {
    return (await this.appeals().list()).sort((a, b) => b.createdAt.localeCompare(a.createdAt));
  }
}
