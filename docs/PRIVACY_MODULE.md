# Privacy, User Settings & Legal Center — developer guide

> This module is an engineering implementation. It does **not** make MonsterForge
> legally compliant on its own and gives no legal immunity. Every legal text,
> age threshold and retention period is a draft that needs review by qualified counsel.

## Setup

```powershell
npm install
copy apps\server\.env.example apps\server\.env   # optional; defaults work in dev
npm run dev                                       # api :4400, web :5173
```

Make yourself an admin (after signing up in the browser):

```powershell
npm run grant-role -w @monsterforge/server -- you@example.com admin
```

Development email (verification, password reset, security notices) is not sent:
each message is written to `storage/outbox/*.json`. Production needs a real mail
provider wired into `apps/server/src/auth/mailer.ts` (`Mailer` interface).

Tests:

```powershell
npm test -w @monsterforge/server
```

```powershell
npx tsx --test apps/web/src/privacy/tests/consent.test.ts
```

## Layout

| Area | Path |
|---|---|
| Authentication (single system: sessions, CSRF, MFA, lockout) | `apps/server/src/auth/` |
| Privacy module (services, API, legal drafts, tests) | `apps/server/src/privacy/` |
| Age rules / retention schedule (config, legal review required) | `apps/server/src/privacy/config/` |
| Roles & permissions (RBAC) | `apps/server/src/privacy/permissions/` |
| Legal drafts (8 documents, versioned in DB at first boot) | `apps/server/src/privacy/legal/drafts/` |
| Web UI (auth, settings, legal center, community, admin, cookie banner) | `apps/web/src/privacy/` |
| Database schema / migration | `apps/server/prisma/` |

## API surface (all enforced server-side)

- `/api/auth/*`:
  - account: signup (with age check and terms acceptance), login, logout;
  - email: verify;
  - password: reset;
  - MFA: setup, enable, disable, recovery codes;
  - sessions: list, revoke.
- `/api/account/*`, `/api/privacy/*`:
  - profile and privacy settings;
  - data summary and JSON export;
  - account deletion with confirmation;
  - consent records.
- `/api/projects/*`: owner-only by default. Publish, unpublish and remix obey both the creation's sharing flags and the owner's privacy settings. Anything a requester may not see returns 404, not 403.
- `/api/community/*`: public profiles and published creations, shown only if the user opted in.
- `/api/reports/*`: content reports, copyright notices, counter-notices, appeals.
- `/api/legal/*`: current and past versions of each document, plus acceptance records.
- `/api/admin/*`: report queue, moderation actions, appeals, legal versions, privacy requests, consent log, incidents, audit log, roles. Every action is permission-checked and audit-logged.

## Defaults

New accounts start fully private:
- no public profile and no directory listing;
- nothing published, nothing searchable;
- remix and attribution links off.

Optional cookies are off until the user chooses. "Reject all" is as prominent as "Accept all". Optional scripts load only after consent; see `consentManager` in `apps/web/src/privacy/consent/`.

## Related documents

- [SECURITY.md](SECURITY.md)
- [DATA_RETENTION.md](DATA_RETENTION.md)
- [INCIDENT_RESPONSE.md](INCIDENT_RESPONSE.md)
- [LEGAL_REVIEW_CHECKLIST.md](LEGAL_REVIEW_CHECKLIST.md)
- [PRIVACY_MODULE_REPORT.md](PRIVACY_MODULE_REPORT.md)
