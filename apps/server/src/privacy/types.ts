/** Privacy & Legal Center entities. */

export const COOKIE_CATEGORIES = ['essential', 'analytics', 'functional', 'marketing'] as const;
export type CookieCategory = (typeof COOKIE_CATEGORIES)[number];

export interface ConsentRecord {
  id: string;
  /** User id when signed in, otherwise a random anonymous consent id (no personal data). */
  subjectId: string;
  subjectType: 'user' | 'anonymous';
  choices: Record<CookieCategory, boolean>;
  policyVersion: string;
  source: 'banner' | 'settings' | 'signup';
  createdAt: string;
}

export type DeletionStatus = 'requested' | 'processing' | 'completed_primary' | 'failed';
export interface DeletionRequest {
  id: string;
  userId: string;
  status: DeletionStatus;
  createdAt: string;
  completedAt: string | null;
  /** Backups are not rewritten; copies age out after the documented retention. */
  backupPurgeAfter: string;
  steps: { step: string; status: 'done' | 'failed' | 'skipped'; at: string; detail?: string }[];
  publicContentPolicy: 'remove' | 'anonymize';
}

export interface ExportRequest {
  id: string;
  userId: string;
  createdAt: string;
  status: 'completed' | 'failed';
  byteSize: number;
}

export const REPORT_CATEGORIES = [
  'copyright',
  'trademark',
  'harassment',
  'inappropriate',
  'malicious_upload',
  'illegal',
  'impersonation',
  'security',
] as const;
export type ReportCategory = (typeof REPORT_CATEGORIES)[number];

export type ReportStatus = 'open' | 'in_review' | 'info_requested' | 'actioned' | 'dismissed' | 'closed';

export interface ContentRef {
  type: 'project' | 'user' | 'asset' | 'other';
  id: string | null;
  url?: string | null;
}

export interface CopyrightDetails {
  claimantName: string;
  claimantContact: string;
  originalWork: string;
  infringingMaterial: string;
  goodFaithStatement: boolean;
  accuracyStatement: boolean;
  signature: string;
  counterNotice?: {
    submittedBy: string;
    statement: string;
    contact: string;
    signature: string;
    submittedAt: string;
    status: 'received' | 'under_review' | 'accepted' | 'rejected';
  };
}

export interface Report {
  id: string;
  category: ReportCategory;
  explanation: string;
  target: ContentRef;
  reporterId: string | null;
  reporterContact: string | null;
  createdAt: string;
  updatedAt: string;
  status: ReportStatus;
  resolution: string | null;
  moderatorNotes: { by: string; at: string; note: string }[];
  infoRequests: { by: string; at: string; question: string; answer?: string; answeredAt?: string }[];
  copyright: CopyrightDetails | null;
}

export type ModerationActionType =
  | 'hide_content'
  | 'unhide_content'
  | 'remove_content'
  | 'restrict_account'
  | 'lift_restriction'
  | 'no_action';

export interface ModerationAction {
  id: string;
  reportId: string | null;
  target: ContentRef;
  /** Owner of the affected content/account (who may appeal). */
  affectedUserId: string | null;
  action: ModerationActionType;
  reason: string;
  moderatorId: string;
  createdAt: string;
  reversedAt: string | null;
}

export interface Appeal {
  id: string;
  actionId: string;
  userId: string;
  statement: string;
  status: 'open' | 'upheld' | 'overturned';
  decision: string | null;
  decidedBy: string | null;
  createdAt: string;
  decidedAt: string | null;
}

export const LEGAL_DOCUMENTS = [
  { slug: 'terms', title: 'Terms of Service' },
  { slug: 'privacy', title: 'Privacy Policy' },
  { slug: 'cookies', title: 'Cookie Policy' },
  { slug: 'community-guidelines', title: 'Community Guidelines' },
  { slug: 'ip-policy', title: 'Intellectual Property Policy' },
  { slug: 'content-license', title: 'User Content License' },
  { slug: 'copyright', title: 'Copyright Reporting Policy' },
  { slug: 'account-deletion', title: 'Account Deletion Policy' },
] as const;

/** Documents shown in the installed desktop app (legal/desktop/*.md). */
export const DESKTOP_DOCUMENTS = [
  { slug: 'terms', title: 'Terms of Use' },
  { slug: 'privacy', title: 'Privacy' },
  { slug: 'printing-safety', title: '3D Printing Safety' },
  { slug: 'licenses', title: 'Licences' },
] as const;

export interface LegalDocument {
  id: string; // slug
  title: string;
  currentVersionId: string | null;
  updatedAt: string;
}

export interface LegalVersion {
  id: string;
  documentId: string;
  version: string;
  status: 'draft' | 'current' | 'archived';
  /** Drafts must carry this until a lawyer approves them. */
  reviewStatus: 'legal_review_required' | 'approved_by_counsel' | 'published';
  effectiveDate: string | null;
  body: string;
  changeNote: string;
  createdBy: string;
  createdAt: string;
  publishedAt: string | null;
}

export interface AuditEntry {
  id: string;
  actorId: string;
  actorRole: string;
  action: string;
  target: string;
  detail: string;
  ipPrefix: string;
  createdAt: string;
}

export type IncidentPhase =
  | 'detection'
  | 'containment'
  | 'investigation'
  | 'recovery'
  | 'user_notification'
  | 'regulatory_notification'
  | 'documentation'
  | 'prevention'
  | 'closed';

export interface Incident {
  id: string;
  title: string;
  severity: 'low' | 'medium' | 'high' | 'critical';
  phase: IncidentPhase;
  summary: string;
  affectedData: string;
  usersNotified: boolean;
  regulatorNotified: boolean;
  timeline: { at: string; by: string; phase: IncidentPhase; note: string }[];
  createdBy: string;
  createdAt: string;
  updatedAt: string;
}
