/** Privacy & Legal Center API client (web side of apps/server/src/privacy). */
import { request } from '../../api/client';

export type Role = 'user' | 'moderator' | 'admin';

export interface PrivacySettings {
  profileVisibility: 'private' | 'public';
  showInCreatorListings: boolean;
  defaultCreationVisibility: 'private' | 'public';
  allowOthersToViewCreations: boolean;
  allowRemix: boolean;
  allowInspiration: boolean;
  showInCommunitySearch: boolean;
  securityNotifications: boolean;
}

export interface Me {
  id: string;
  email: string;
  username: string;
  displayName: string;
  role: Role;
  status: 'active' | 'restricted' | 'deleted';
  restrictedUntil: string | null;
  restrictionReason: string | null;
  hasAvatar: boolean;
  privacy: PrivacySettings;
  mfaEnabled: boolean;
  createdAt: string;
}

export interface MeResponse {
  user: Me | null;
  permissions?: string[];
  edition?: 'web' | 'desktop';
  mfaPending: boolean;
}

const json = (method: string, data?: unknown): RequestInit => ({ method, body: JSON.stringify(data ?? {}) });

export const authApi = {
  me: () => request<MeResponse>('/auth/me'),
  ageRules: () => request<{ version: string; rules: { jurisdiction: string; label: string }[] }>('/auth/age-rules'),
  signup: (d: Record<string, unknown>) => request<MeResponse>('/auth/signup', json('POST', d)),
  login: (email: string, password: string) => request<MeResponse>('/auth/login', json('POST', { email, password })),
  mfa: (code: string) => request<MeResponse>('/auth/mfa', json('POST', { code })),
  logout: () => request<void>('/auth/logout', { method: 'POST' }),
  forgot: (email: string) => request<{ message: string }>('/auth/password/forgot', json('POST', { email })),
  reset: (token: string, password: string) => request<{ message: string }>('/auth/password/reset', json('POST', { token, password })),
};

export interface SessionInfo {
  id: string;
  createdAt: string;
  lastSeenAt: string;
  approximateNetwork: string;
  browser: string;
  current: boolean;
}

export const accountApi = {
  updateProfile: (d: { displayName?: string; username?: string }) => request<{ user: Me; message: string }>('/account/profile', json('PATCH', d)),
  setAvatar: (file: File) => request<{ message: string }>('/account/avatar', { method: 'PUT', body: file, headers: { 'Content-Type': file.type } }),
  removeAvatar: () => request<{ message: string }>('/account/avatar', { method: 'DELETE' }),
  changePassword: (current: string, next: string) => request<{ message: string }>('/account/password', json('POST', { current, next })),
  changeEmail: (password: string, email: string) => request<{ message: string }>('/account/email', json('POST', { password, email })),
  sessions: () => request<SessionInfo[]>('/account/sessions'),
  revokeSession: (id: string) => request<{ message: string }>(`/account/sessions/${id}`, { method: 'DELETE' }),
  revokeAll: (includeCurrent: boolean) => request<{ message: string }>('/account/sessions/revoke-all', json('POST', { includeCurrent })),
  securityEvents: () => request<{ id: string; type: string; createdAt: string; approximateNetwork: string; detail: string }[]>('/account/security-events'),
  mfaSetup: () => request<{ secret: string; otpauthUrl: string }>('/account/mfa/setup', { method: 'POST' }),
  mfaConfirm: (code: string) => request<{ recoveryCodes: string[]; message: string }>('/account/mfa/confirm', json('POST', { code })),
  mfaDisable: (password: string, code: string) => request<{ message: string }>('/account/mfa/disable', json('POST', { password, code })),
};

export interface RetentionRule {
  category: string;
  purpose: string;
  storedIn: string;
  access: string;
  retention: string;
  onAccountDeletion: string;
}

export const privacyApi = {
  settings: () => request<PrivacySettings>('/privacy/settings'),
  updateSettings: (patch: Partial<PrivacySettings>) => request<{ privacy: PrivacySettings; message: string }>('/privacy/settings', json('PATCH', patch)),
  summary: () =>
    request<{
      categories: { category: string; items: string[]; why: string }[];
      retention: { version: string; schedule: RetentionRule[] };
      requests: { exports: { id: string; createdAt: string; status: string }[]; deletions: { id: string; createdAt: string; status: string }[] };
    }>('/privacy/summary'),
  deleteAccount: (d: { password: string; mfaCode?: string; confirmation: string; publicContent: 'remove' | 'anonymize' }) =>
    request<{ requestId: string; status: string; backupPurgeAfter: string; message: string }>('/privacy/delete-account', json('POST', d)),
  consentPolicy: () =>
    request<{ version: string; essential: { name: string; purpose: string }[]; optional: { category: string; name: string; purpose: string }[] }>('/consent/policy'),
  recordConsent: (d: { anonymousId?: string; choices: { analytics: boolean; functional: boolean; marketing: boolean }; source: 'banner' | 'settings' }) =>
    request<{ choices: Record<string, boolean>; policyVersion: string; recordedAt: string }>('/consent', json('POST', d)),
  consentHistory: () => request<{ choices: Record<string, boolean>; policyVersion: string; source: string; createdAt: string }[]>('/consent/mine'),
};

export interface ContentRef {
  type: 'project' | 'user' | 'asset' | 'other';
  id: string | null;
  url?: string | null;
}

export const reportApi = {
  categories: () => request<string[]>('/reports/categories'),
  submit: (d: Record<string, unknown>) => request<{ id: string; message: string }>('/reports', json('POST', d)),
  mine: () => request<{ id: string; category: string; target: ContentRef; status: string; resolution: string | null; createdAt: string; openQuestion: string | null }[]>('/reports/mine'),
  answer: (id: string, answer: string) => request<{ message: string }>(`/reports/${id}/answer`, json('POST', { answer })),
  counterNotice: (id: string, d: { statement: string; contact: string; signature: string }) => request<{ message: string }>(`/reports/${id}/counter-notice`, json('POST', d)),
  decisions: () =>
    request<{
      decisions: { id: string; action: string; target: ContentRef; reason: string; createdAt: string; reversed: boolean; appeal: { status: string; decision: string | null } | null }[];
      copyrightClaims: { reportId: string; target: ContentRef; status: string; claimant: string; originalWork: string; counterNotice: { status: string } | null }[];
    }>('/moderation/decisions'),
  appeal: (actionId: string, statement: string) => request<{ message: string }>('/appeals', json('POST', { actionId, statement })),
};

export interface LegalDocMeta {
  slug: string;
  title: string;
  version: string | null;
  effectiveDate: string | null;
  reviewStatus: string | null;
}
export interface LegalVersion {
  id: string;
  documentId: string;
  version: string;
  status: string;
  reviewStatus: string;
  effectiveDate: string | null;
  body: string;
  changeNote: string;
  createdAt: string;
  publishedAt: string | null;
}

export const legalApi = {
  index: () => request<LegalDocMeta[]>('/legal'),
  current: (slug: string) => request<LegalVersion & { title: string; banner: string | null }>(`/legal/${slug}`),
  history: (slug: string) => request<Omit<LegalVersion, 'body'>[]>(`/legal/${slug}/versions`),
  version: (slug: string, id: string) => request<LegalVersion>(`/legal/${slug}/versions/${id}`),
};

export interface CreationCard {
  id: string;
  name: string;
  partCount: number;
  thumbnailUrl: string | null;
  remixAllowed: boolean;
  creator: { username: string; displayName: string } | null;
}

export const communityApi = {
  creations: (q = '') => request<CreationCard[]>(`/community/creations${q ? `?q=${encodeURIComponent(q)}` : ''}`),
  creators: () => request<{ username: string; displayName: string; hasAvatar: boolean }[]>('/creators'),
  creator: (username: string) =>
    request<{ id: string; username: string; displayName: string; hasAvatar: boolean; memberSince: string; creations: CreationCard[] }>(`/creators/${encodeURIComponent(username)}`),
};

// eslint-disable-next-line @typescript-eslint/no-explicit-any
type Any = any;
export const adminApi = {
  overview: () => request<Any>('/admin/overview'),
  reports: (status?: string) => request<Any[]>(`/admin/reports${status ? `?status=${status}` : ''}`),
  report: (id: string) => request<Any>(`/admin/reports/${id}`),
  note: (id: string, note: string) => request<Any>(`/admin/reports/${id}/note`, json('POST', { note })),
  requestInfo: (id: string, question: string) => request<Any>(`/admin/reports/${id}/request-info`, json('POST', { question })),
  resolve: (id: string, status: string, resolution: string) => request<Any>(`/admin/reports/${id}/resolve`, json('POST', { status, resolution })),
  counterNoticeStatus: (id: string, status: string) => request<Any>(`/admin/reports/${id}/counter-notice`, json('POST', { status })),
  act: (d: Record<string, unknown>) => request<Any>('/admin/moderation/actions', json('POST', d)),
  appeals: () => request<Any[]>('/admin/appeals'),
  decideAppeal: (id: string, outcome: string, decision: string) => request<Any>(`/admin/appeals/${id}/decide`, json('POST', { outcome, decision })),
  legalVersions: (slug: string) => request<LegalVersion[]>(`/admin/legal/${slug}/versions`),
  createDraft: (slug: string, d: { version: string; body: string; changeNote: string }) => request<LegalVersion>(`/admin/legal/${slug}/drafts`, json('POST', d)),
  publish: (slug: string, id: string, effectiveDate: string) => request<Any>(`/admin/legal/${slug}/versions/${id}/publish`, json('POST', { effectiveDate })),
  approve: (slug: string, id: string, counselReference: string) => request<Any>(`/admin/legal/${slug}/versions/${id}/approve`, json('POST', { counselReference, confirm: true })),
  privacyRequests: () => request<Any>('/admin/privacy/requests'),
  retryDeletion: (id: string) => request<Any>(`/admin/privacy/deletions/${id}/retry`, { method: 'POST' }),
  consents: () => request<Any[]>('/admin/consents'),
  incidents: () => request<Any[]>('/admin/incidents'),
  createIncident: (d: Record<string, unknown>) => request<Any>('/admin/incidents', json('POST', d)),
  advanceIncident: (id: string, d: Record<string, unknown>) => request<Any>(`/admin/incidents/${id}/advance`, json('POST', d)),
  assetUploads: () => request<Any[]>('/admin/asset-uploads'),
  setRole: (username: string, role: string) => request<Any>('/admin/users/role', json('POST', { username, role })),
  auditLog: () => request<Any[]>('/admin/audit-log'),
};
