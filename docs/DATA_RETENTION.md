# Data retention

The authoritative schedule is code: `apps/server/src/privacy/config/retention.ts`
(version `2026-11-25-draft`). The same table is shown to users on
Settings → Privacy & data and in the Privacy Policy draft.

**Every period below is an engineering proposal. Periods marked
[TO BE CONFIRMED BY COUNSEL] must be set by a lawyer per jurisdiction before launch.**

| Data | Retention | On account deletion |
|---|---|---|
| Account profile | While the account exists | Anonymized immediately; avatar deleted |
| Private projects | Until deleted | Deleted immediately |
| Published creations | Until unpublished/deleted | Deleted; others' remixes show "Deleted creator" |
| Sessions | 30 days max (7 idle) | Revoked immediately |
| Security events (no full IPs) | 90 days | Kept pseudonymously until expiry |
| Consent records | [TO BE CONFIRMED BY COUNSEL] | Kept pseudonymously |
| Reports, moderation, appeals, copyright notices | [TO BE CONFIRMED BY COUNSEL] | Reporter contact removed; kept pseudonymously |
| Deletion / export request records | [TO BE CONFIRMED BY COUNSEL] | Kept (no profile data) |
| Backups | 35 days rolling | Not rewritten; data ages out; restores must re-apply pending deletions |

## Deletion flow

1. The user re-enters their password (plus an MFA code if enabled) and types `DELETE MY ACCOUNT`.
2. Projects, avatar and sessions are deleted at once. The user row is anonymized. A `deletionRequests` record keeps the pseudonymous id and the date.
3. A backup restore must replay `deletionRequests`. **This runbook step is documented but not automated.**

## Not implemented

- No scheduled job purges expired security events or sessions. Expired sessions are rejected but stay stored; a cron or worker is needed in production.
- No automatic backup-restore replay of deletions.
