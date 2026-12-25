import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import type { Store } from '../../store/Store.js';
import type { UserRecord } from '../../auth/types.js';
import { newId } from '../../auth/crypto.js';
import { config } from '../../config.js';
import { HttpError } from '../../http.js';
import type { AuditService } from './audit.js';
import { DESKTOP_DOCUMENTS, LEGAL_DOCUMENTS, type LegalDocument, type LegalVersion } from '../types.js';

// LEGAL_DRAFTS_DIR is set by the desktop app, whose bundled server lives elsewhere.
const DRAFTS = process.env.LEGAL_DRAFTS_DIR || path.join(path.dirname(fileURLToPath(import.meta.url)), '..', 'legal', config.desktop ? 'desktop' : 'drafts');
const DOCUMENTS: readonly { slug: string; title: string }[] = config.desktop ? DESKTOP_DOCUMENTS : LEGAL_DOCUMENTS;
export const REVIEW_BANNER = 'PRE-LAUNCH LEGAL REVIEW REQUIRED — NOT APPROVED FOR PUBLICATION';

/**
 * Versioned legal documents (spec §10). Publishing a new version archives the
 * previous one; nothing is ever overwritten. Versions remain marked
 * `legal_review_required` until an admin records counsel's approval.
 */
export class LegalService {
  constructor(
    private readonly store: Store,
    private readonly audit: AuditService,
  ) {}

  docs = () => this.store.collection<LegalDocument>('legalDocuments');
  versions = () => this.store.collection<LegalVersion>('legalVersions');

  /** Desktop app: show the documents bundled with this release, archiving older ones. */
  private async seedDesktop() {
    for (const d of DOCUMENTS) {
      const body = await fs.readFile(path.join(DRAFTS, `${d.slug}.md`), 'utf8');
      const doc = await this.docs().get(d.slug);
      const cur = doc?.currentVersionId ? await this.versions().get(doc.currentVersionId) : null;
      if (cur?.body === body) continue;
      const now = new Date().toISOString();
      const v: LegalVersion = {
        id: newId(),
        documentId: d.slug,
        version: config.version,
        status: 'current',
        reviewStatus: 'published',
        effectiveDate: now,
        body,
        changeNote: `Published with MonsterForge ${config.version}`,
        createdBy: 'system',
        createdAt: now,
        publishedAt: now,
      };
      if (cur) await this.versions().update(cur.id, { status: 'archived' });
      await this.versions().insert(v);
      if (doc) await this.docs().update(d.slug, { title: d.title, currentVersionId: v.id, updatedAt: now });
      else await this.docs().insert({ id: d.slug, title: d.title, currentVersionId: v.id, updatedAt: now });
    }
  }

  /** Load the bundled drafts the first time the store is empty. */
  async seed() {
    if (config.desktop) return this.seedDesktop();
    for (const d of LEGAL_DOCUMENTS) {
      if (await this.docs().get(d.slug)) continue;
      const body = await fs.readFile(path.join(DRAFTS, `${d.slug}.md`), 'utf8');
      const now = new Date().toISOString();
      const v: LegalVersion = {
        id: newId(),
        documentId: d.slug,
        version: '0.1.0-draft',
        status: 'current',
        reviewStatus: 'legal_review_required',
        effectiveDate: null,
        body,
        changeNote: 'Initial engineering draft for legal review',
        createdBy: 'system',
        createdAt: now,
        publishedAt: now,
      };
      await this.versions().insert(v);
      await this.docs().insert({ id: d.slug, title: d.title, currentVersionId: v.id, updatedAt: now });
    }
  }

  async index() {
    const docs = await this.docs().list();
    const out = [];
    for (const d of DOCUMENTS) {
      const doc = docs.find((x) => x.id === d.slug);
      const cur = doc?.currentVersionId ? await this.versions().get(doc.currentVersionId) : null;
      out.push({ slug: d.slug, title: d.title, version: cur?.version ?? null, effectiveDate: cur?.effectiveDate ?? null, reviewStatus: cur?.reviewStatus ?? null });
    }
    return out;
  }

  async current(slug: string) {
    const doc = await this.docs().get(slug);
    if (!doc?.currentVersionId) throw new HttpError(404, 'not_found', 'Document not found');
    const v = await this.versions().get(doc.currentVersionId);
    if (!v) throw new HttpError(404, 'not_found', 'Document not found');
    return { title: doc.title, ...v, banner: v.reviewStatus === 'legal_review_required' ? REVIEW_BANNER : null };
  }

  async history(slug: string) {
    const rows = await this.versions().find({ documentId: slug });
    return rows.filter((v) => v.status !== 'draft').sort((a, b) => b.createdAt.localeCompare(a.createdAt)).map(({ body: _b, ...meta }) => meta);
  }

  async version(slug: string, id: string) {
    const v = await this.versions().get(id);
    if (!v || v.documentId !== slug || v.status === 'draft') throw new HttpError(404, 'not_found', 'Version not found');
    return v;
  }

  async allVersions(slug: string) {
    return (await this.versions().find({ documentId: slug })).sort((a, b) => b.createdAt.localeCompare(a.createdAt));
  }

  async createDraft(admin: UserRecord, slug: string, input: { version: string; body: string; changeNote: string }) {
    if (!(await this.docs().get(slug))) throw new HttpError(404, 'not_found', 'Document not found');
    const existing = await this.versions().findOne({ documentId: slug, version: input.version });
    if (existing) throw new HttpError(409, 'version_exists', `Version ${input.version} already exists.`);
    const v: LegalVersion = {
      id: newId(),
      documentId: slug,
      version: input.version,
      status: 'draft',
      reviewStatus: 'legal_review_required',
      effectiveDate: null,
      body: input.body,
      changeNote: input.changeNote,
      createdBy: admin.id,
      createdAt: new Date().toISOString(),
      publishedAt: null,
    };
    await this.versions().insert(v);
    await this.audit.record(admin, 'legal.draft_created', `${slug}@${input.version}`, input.changeNote);
    return v;
  }

  async publish(admin: UserRecord, slug: string, versionId: string, effectiveDate: string) {
    const v = await this.versions().get(versionId);
    if (!v || v.documentId !== slug || v.status !== 'draft') throw new HttpError(404, 'not_found', 'Draft not found');
    const doc = (await this.docs().get(slug))!;
    if (doc.currentVersionId) await this.versions().update(doc.currentVersionId, { status: 'archived' });
    const now = new Date().toISOString();
    await this.versions().update(versionId, { status: 'current', effectiveDate, publishedAt: now });
    await this.docs().update(slug, { currentVersionId: versionId, updatedAt: now });
    await this.audit.record(admin, 'legal.published', `${slug}@${v.version}`, `effective ${effectiveDate}`);
  }

  /** Records that counsel approved a specific version (admin attestation; audit-logged). */
  async markApproved(admin: UserRecord, slug: string, versionId: string, counselReference: string) {
    const v = await this.versions().get(versionId);
    if (!v || v.documentId !== slug) throw new HttpError(404, 'not_found', 'Version not found');
    await this.versions().update(versionId, { reviewStatus: 'approved_by_counsel' });
    await this.audit.record(admin, 'legal.marked_approved', `${slug}@${v.version}`, counselReference);
  }
}
