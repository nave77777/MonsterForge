/**
 * Data export (access/portability) and account deletion (erasure) — spec §3.
 */
import type { Store } from '../../store/Store.js';
import type { Repository } from '../../repo/Repository.js';
import type { StorageProvider } from '../../storage/StorageProvider.js';
import type { UserRecord } from '../../auth/types.js';
import { DEFAULT_PRIVACY } from '../../auth/types.js';
import type { AccountService, ClientInfo } from '../../auth/service.js';
import { selfView } from '../../auth/service.js';
import { newId } from '../../auth/crypto.js';
import type { Appeal, ConsentRecord, DeletionRequest, ExportRequest, Report } from '../types.js';
import { BACKUP_RETENTION_DAYS, RETENTION_POLICY_VERSION, SECURITY_LOG_RETENTION_DAYS } from '../config/retention.js';

export class AccountDataService {
  constructor(
    private readonly store: Store,
    private readonly repo: Repository,
    private readonly storage: StorageProvider,
    private readonly accounts: AccountService,
  ) {}

  /** Structured export of everything tied to the account. Excludes hashes, secrets and tokens. */
  async export(u: UserRecord, client: ClientInfo) {
    const projects = await this.repo.projects.query({ ownerId: u.id });
    const since = Date.now() - SECURITY_LOG_RETENTION_DAYS * 86400_000;
    const data = {
      format: 'monsterforge-account-export',
      formatVersion: 1,
      exportedAt: new Date().toISOString(),
      account: selfView(u),
      ageCheck: u.ageGate,
      privacySettings: u.privacy,
      projects: projects.map((p) => ({
        id: p.id,
        name: p.name,
        description: p.description,
        createdAt: p.createdAt.toISOString(),
        updatedAt: p.updatedAt.toISOString(),
        sharing: { visibility: p.visibility, remix: p.remix, inGallery: p.inGallery, showAttribution: p.showAttribution, publishedAt: p.publishedAt?.toISOString() ?? null },
        remixOf: p.remixOf,
        moderation: p.moderation,
        document: p.document,
      })),
      sessions: (await this.accounts.listSessions(u.id)).map((s) => ({ createdAt: s.createdAt, lastSeenAt: s.lastSeenAt, expiresAt: s.expiresAt, approximateNetwork: s.ipPrefix, browser: s.userAgent })),
      securityEvents: (await this.accounts.events().find({ userId: u.id }))
        .filter((e) => new Date(e.createdAt).getTime() >= since)
        .map((e) => ({ type: e.type, at: e.createdAt, approximateNetwork: e.ipPrefix, detail: e.detail })),
      consentRecords: (await this.store.collection<ConsentRecord>('consents').find({ subjectId: u.id })).map(({ id: _id, ...r }) => r),
      reportsSubmitted: (await this.store.collection<Report>('reports').find({ reporterId: u.id })).map((r) => ({ id: r.id, category: r.category, explanation: r.explanation, target: r.target, status: r.status, createdAt: r.createdAt, resolution: r.resolution })),
      appeals: (await this.store.collection<Appeal>('appeals').find({ userId: u.id })).map(({ decidedBy: _d, ...a }) => a),
      privacyRequests: {
        exports: await this.store.collection<ExportRequest>('exportRequests').find({ userId: u.id }),
        deletions: await this.store.collection<DeletionRequest>('deletionRequests').find({ userId: u.id }),
      },
    };
    const json = JSON.stringify(data, null, 2);
    await this.store.collection<ExportRequest>('exportRequests').insert({ id: newId(), userId: u.id, createdAt: data.exportedAt, status: 'completed', byteSize: Buffer.byteLength(json) });
    await this.accounts.event(u.id, 'data_exported', client);
    return json;
  }

  /**
   * Delete the account. Every step is recorded; failures are recorded honestly and
   * the request is left in `failed` for an admin to retry.
   */
  async deleteAccount(u: UserRecord, client: ClientInfo, publicContentPolicy: DeletionRequest['publicContentPolicy'] = 'remove') {
    const col = this.store.collection<DeletionRequest>('deletionRequests');
    const now = new Date();
    const req: DeletionRequest = {
      id: newId(),
      userId: u.id,
      status: 'processing',
      createdAt: now.toISOString(),
      completedAt: null,
      backupPurgeAfter: new Date(now.getTime() + BACKUP_RETENTION_DAYS * 86400_000).toISOString(),
      steps: [],
      publicContentPolicy,
    };
    await col.insert(req);
    await this.accounts.event(u.id, 'deletion_requested', client);

    const step = async (name: string, fn: () => Promise<string | void>) => {
      try {
        const detail = (await fn()) ?? undefined;
        req.steps.push({ step: name, status: 'done', at: new Date().toISOString(), ...(detail ? { detail } : {}) });
      } catch (err) {
        req.steps.push({ step: name, status: 'failed', at: new Date().toISOString(), detail: err instanceof Error ? err.message : String(err) });
      }
      await col.update(req.id, { steps: req.steps });
    };

    await step('revoke_sessions', async () => {
      await this.accounts.revokeAll(u.id, null);
    });
    await step('delete_projects', async () => {
      const mine = await this.repo.projects.query({ ownerId: u.id });
      let removed = 0;
      for (const p of mine) {
        if (p.visibility === 'public' && publicContentPolicy === 'anonymize') {
          await this.repo.projects.update(p.id, { ownerId: null, showAttribution: false, inGallery: false });
        } else {
          await this.repo.projects.delete(p.id);
          await this.storage.deletePrefix(`projects/${p.id}`);
          removed++;
        }
      }
      return `${removed} deleted, ${mine.length - removed} anonymized`;
    });
    await step('update_remix_attribution', async () => {
      // Others' remixes keep the record of their source but no longer name the deleted person.
      const all = await this.repo.projects.list();
      let n = 0;
      for (const p of all) {
        if (p.remixOf?.ownerId === u.id) {
          await this.repo.projects.update(p.id, { remixOf: { ...p.remixOf, ownerId: null, ownerName: 'Deleted creator' } });
          n++;
        }
      }
      return `${n} remixes updated`;
    });
    await step('delete_avatar', async () => {
      if (u.avatarKey) await this.storage.delete(u.avatarKey);
      await this.storage.deletePrefix(`users/${u.id}`);
    });
    await step('delete_password_resets', async () => {
      await this.store.collection('passwordResets').deleteWhere({ userId: u.id } as never);
    });
    await step('remove_reporter_contact', async () => {
      const reports = this.store.collection<Report>('reports');
      for (const r of await reports.find({ reporterId: u.id })) await reports.update(r.id, { reporterContact: null });
    });
    await step('anonymize_account', async () => {
      await this.store.collection<UserRecord>('users').update(u.id, {
        email: null,
        emailNormalized: null,
        username: `deleted-${u.id.slice(0, 8)}`,
        displayName: 'Deleted creator',
        passwordHash: null,
        avatarKey: null,
        privacy: { ...DEFAULT_PRIVACY, securityNotifications: false },
        mfa: { enabled: false, secretEnc: null, pendingSecretEnc: null, recoveryHashes: [] },
        status: 'deleted',
        deletedAt: new Date().toISOString(),
        updatedAt: new Date().toISOString(),
      });
    });

    const failed = req.steps.some((s) => s.status === 'failed');
    req.status = failed ? 'failed' : 'completed_primary';
    req.completedAt = failed ? null : new Date().toISOString();
    await col.update(req.id, { status: req.status, completedAt: req.completedAt, steps: req.steps });
    return {
      request: req,
      summary: failed
        ? 'Some deletion steps failed. Your account is signed out and the request is queued for an administrator to complete.'
        : `Your account and personal data were deleted from our live systems. Copies in encrypted backups are not edited and expire within ${BACKUP_RETENTION_DAYS} days. Security logs (without your name or email) are kept for up to ${SECURITY_LOG_RETENTION_DAYS} days. Retention policy ${RETENTION_POLICY_VERSION}.`,
    };
  }
}
