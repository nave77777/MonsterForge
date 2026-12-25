/**
 * Data-retention schedule (spec §3, §9). Engineering proposal — retention
 * periods for security logs and legally required records MUST be confirmed by
 * counsel per jurisdiction before launch.
 */
export const BACKUP_RETENTION_DAYS = 35;
export const SECURITY_LOG_RETENTION_DAYS = 90;
export const RETENTION_POLICY_VERSION = '2026-11-25-draft';

export interface RetentionRule {
  category: string;
  purpose: string;
  storedIn: string;
  access: string;
  retention: string;
  onAccountDeletion: string;
}

export const RETENTION_SCHEDULE: RetentionRule[] = [
  {
    category: 'Account profile (email, username, display name, avatar)',
    purpose: 'Provide the account and sign-in',
    storedIn: 'Database: users; avatar in file storage',
    access: 'The user; admins only for support/legal requests (audit-logged)',
    retention: 'While the account exists',
    onAccountDeletion: 'Anonymized immediately (email, names, password hash, MFA removed; avatar deleted)',
  },
  {
    category: 'Monster projects (private)',
    purpose: 'Save the user\'s creations',
    storedIn: 'Database: projects; thumbnails in file storage',
    access: 'The owner; moderators/admins only when handling a report (audit-logged)',
    retention: 'Until the user deletes them or the account',
    onAccountDeletion: 'Deleted immediately',
  },
  {
    category: 'Published creations',
    purpose: 'Show creations the user chose to publish',
    storedIn: 'Database: projects',
    access: 'Public, according to the creation\'s and the user\'s visibility settings',
    retention: 'Until unpublished/deleted',
    onAccountDeletion: 'Deleted immediately; other users\' remixes keep a "Deleted creator" attribution',
  },
  {
    category: 'Sessions',
    purpose: 'Keep the user signed in; let them sign out devices',
    storedIn: 'Database: sessions (token hash, approximate network, browser string)',
    access: 'The user; systems',
    retention: '30 days maximum (7 days idle)',
    onAccountDeletion: 'Revoked immediately',
  },
  {
    category: 'Security events',
    purpose: 'Protect accounts, investigate abuse',
    storedIn: 'Database: securityEvents (no full IP addresses)',
    access: 'The user (own events); admins during incidents',
    retention: `${SECURITY_LOG_RETENTION_DAYS} days`,
    onAccountDeletion: `Kept under the pseudonymous account id until the ${SECURITY_LOG_RETENTION_DAYS}-day retention expires`,
  },
  {
    category: 'Consent records',
    purpose: 'Demonstrate which cookie choices were made under which policy version',
    storedIn: 'Database: consents',
    access: 'Admins (audit-logged)',
    retention: 'For the period required by law [TO BE CONFIRMED BY COUNSEL]',
    onAccountDeletion: 'Kept under the pseudonymous account id (no contact details)',
  },
  {
    category: 'Reports, moderation decisions, appeals, copyright notices',
    purpose: 'Run moderation and legally required notice procedures',
    storedIn: 'Database: reports, moderationActions, appeals',
    access: 'Moderators/admins',
    retention: 'As required for legal claims and notice procedures [TO BE CONFIRMED BY COUNSEL]',
    onAccountDeletion: 'Reporter contact details removed; records kept pseudonymously',
  },
  {
    category: 'Deletion & export request records',
    purpose: 'Prove that privacy requests were honoured',
    storedIn: 'Database: deletionRequests, exportRequests',
    access: 'Admins; the requesting user while the account exists',
    retention: '[TO BE CONFIRMED BY COUNSEL]',
    onAccountDeletion: 'Kept (contains no profile data)',
  },
  {
    category: 'Backups',
    purpose: 'Disaster recovery',
    storedIn: 'Hosting provider backups (configured at deployment)',
    access: 'Infrastructure admins only',
    retention: `${BACKUP_RETENTION_DAYS} days rolling`,
    onAccountDeletion: `Not rewritten; deleted data ages out within ${BACKUP_RETENTION_DAYS} days. Restores re-apply pending deletions.`,
  },
];
