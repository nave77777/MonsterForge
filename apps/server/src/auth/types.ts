/** Core MonsterForge account entities (shared by the editor, privacy module and admin tools). */

export type Role = 'user' | 'moderator' | 'admin';
export type AccountStatus = 'active' | 'restricted' | 'deleted';

/**
 * Privacy-preserving defaults (spec §2): private profile, private creations,
 * no remixing, not listed, not searchable. Nothing becomes public without an
 * explicit user action.
 */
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

export const DEFAULT_PRIVACY: PrivacySettings = {
  profileVisibility: 'private',
  showInCreatorListings: false,
  defaultCreationVisibility: 'private',
  allowOthersToViewCreations: false,
  allowRemix: false,
  allowInspiration: false,
  showInCommunitySearch: false,
  securityNotifications: true,
};

export interface UserRecord {
  id: string;
  email: string | null; // null after deletion (anonymized)
  emailNormalized: string | null;
  username: string;
  displayName: string;
  passwordHash: string | null;
  role: Role;
  status: AccountStatus;
  restrictedUntil: string | null;
  restrictionReason: string | null;
  avatarKey: string | null;
  privacy: PrivacySettings;
  mfa: { enabled: boolean; secretEnc: string | null; pendingSecretEnc: string | null; recoveryHashes: string[] };
  ageGate: { jurisdiction: string; ruleVersion: string; passedAt: string } | null;
  failedLogins: number;
  lockedUntil: string | null;
  createdAt: string;
  updatedAt: string;
  deletedAt: string | null;
}

export interface SessionRecord {
  id: string;
  userId: string;
  tokenHash: string;
  createdAt: string;
  lastSeenAt: string;
  expiresAt: string;
  revokedAt: string | null;
  /** Coarse, privacy-preserving client info for the "active sessions" list. */
  ipPrefix: string;
  userAgent: string;
  /** True between password check and MFA code entry. */
  mfaPending: boolean;
}

export interface SecurityEvent {
  id: string;
  userId: string;
  type:
    | 'signup'
    | 'login'
    | 'login_failed'
    | 'logout'
    | 'session_revoked'
    | 'sessions_revoked_all'
    | 'password_changed'
    | 'password_reset_requested'
    | 'password_reset_completed'
    | 'email_changed'
    | 'mfa_enabled'
    | 'mfa_disabled'
    | 'account_locked'
    | 'privacy_changed'
    | 'data_exported'
    | 'deletion_requested';
  createdAt: string;
  ipPrefix: string;
  detail: string;
}

export interface PasswordReset {
  id: string;
  userId: string;
  tokenHash: string;
  createdAt: string;
  expiresAt: string;
  usedAt: string | null;
}
