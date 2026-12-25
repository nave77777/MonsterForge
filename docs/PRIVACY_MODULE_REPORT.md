# Privacy, User Settings & Legal Protection Module — final report

Date: 2026-11-25. This report covers engineering status only. It is not a statement of legal compliance, and MonsterForge has no legal immunity because of this module.

## Verification actually performed

| Check | Result |
|---|---|
| Backend tests (`npm test -w @monsterforge/server`, node:test, in-memory store) | **34 / 34 passed.** Output in `docs-test-run.txt` |
| Web consent tests (`consent.test.ts`) | **5 / 5 passed** |
| TypeScript typecheck, all workspaces | Passed (exit 0) |
| Manual browser run on localhost (dev file store) | See below |

Manual browser checks:
- Cookie banner offers equal "Reject all optional" and "Accept all" buttons; choosing one records consent server-side (201).
- Signing up without ticking terms is rejected by the server (400).
- Signing up with a US adult test account succeeds and redirects to privacy settings, where every option is off by default.
- Toggling a setting persists (PATCH 200).
- The data dashboard renders.
- The legal center shows the review banner and placeholders.
- `/admin` shows "No access" for a normal user.
- After a reload, the home page has no console errors.

Not run:
- tests against a live PostgreSQL database;
- load or penetration testing;
- email delivery;
- in the browser: the admin dashboard as an admin, and the MFA enrolment, export download and deletion flows. The backend tests cover these.

## Fully implemented

- **Accounts, one auth system:**
  - signup, login, logout;
  - email verification, password reset;
  - session list and revoke;
  - account lockout and rate limits;
  - TOTP MFA with encrypted secrets and hashed recovery codes.
- **Settings pages:** Account, Privacy, Security, Privacy & data, Cookies, Reports & decisions.
- **Privacy defaults and enforcement:** private by default; profile, directory, community, search, remix and attribution switches are enforced on the server. Inaccessible content returns 404.
- **Data rights:** plain-language data summary; JSON export (no secrets); account deletion with re-authentication and typed confirmation; remixes of deleted users show "Deleted creator".
- **Cookie consent:** granular categories; reject is as easy as accept; versioned and recorded server-side; optional loaders are gated; consent can be changed or withdrawn at any time.
- **Content ownership:**
  - publishing is an explicit dialog with a summary;
  - unpublish is available;
  - remix requires permission and records source attribution;
  - creator pages are opt-in.
- **Reporting and moderation:**
  - user reports; copyright notice and counter-notice forms;
  - moderator queue and actions with a statement of reasons;
  - appeals; user-visible decisions.
- **Admin dashboard:**
  - RBAC with user, moderator and admin roles;
  - tabs for reports, appeals, legal versions, privacy requests, consent log, incidents, audit log and roles;
  - every action is audit-logged.
  - The shared admin token was removed; roles are granted with `grant-role`.
- **Legal Document Center:**
  - 8 drafts, each with the mandatory banner and placeholders;
  - version history and effective dates;
  - acceptance records per version.

## Partially implemented

- **Age rules:**
  - per-jurisdiction minimum ages are enforced, and only the pass/fail result is stored;
  - the values are placeholders;
  - verified parental consent is **not** built, so affected users are blocked rather than admitted.
- **Retention:** the schedule is defined and shown to users, but no scheduled purge job exists and backup-restore replay of deletions is manual.
- **Incident response:** the phase log is in the admin dashboard; the runbook is a template with legal fields left blank.
- **Production database:** the Prisma schema, migration and store adapters typecheck but were never run against PostgreSQL.
- **Email:** a dev outbox only; no production provider is connected.

## Not implemented

- QR code for MFA enrolment.
- Malware scanning of uploads.
- Distributed rate limiting (needs Redis or similar).
- `MF_SECRET_KEY` rotation.
- Transparency reports.
- Automated statutory waiting periods for counter-notices (deliberately left out; for counsel to define).
- Internet deployment (hosting not yet chosen).

## Needs external legal review

Everything in [LEGAL_REVIEW_CHECKLIST.md](LEGAL_REVIEW_CHECKLIST.md):
- all 8 documents;
- age thresholds and parental consent;
- retention periods;
- incident notification criteria;
- the copyright procedure;
- moderation duties;
- processors and transfers.

## Needs production security review

Everything in the review list of [SECURITY.md](SECURITY.md), notably:
- the in-memory rate limiter;
- the untested Prisma path;
- CSP `unsafe-inline` styles;
- upload scanning;
- key rotation;
- a dependency audit and a penetration test.
