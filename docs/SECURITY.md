# Security controls

What is implemented, where, and what still needs a production security review.
Nothing here has been penetration-tested or audited.

## Implemented

| Control | Implementation |
|---|---|
| Password storage | scrypt with per-user salt (`auth/crypto.ts`); minimum 10 characters |
| Sessions | Random 256-bit tokens; only SHA-256 hashes stored; HttpOnly, SameSite=Lax, Secure + `__Host-` prefix in production; 30-day absolute / 7-day idle expiry; list & revoke devices |
| CSRF | Double-submit token (`mf_csrf` cookie + `x-csrf-token` header) on every state-changing request |
| Brute force | Per-IP rate limits on auth, report and export endpoints; account lockout after repeated failed logins |
| MFA | TOTP (RFC 6238); secret encrypted with AES-256-GCM using `MF_SECRET_KEY`; 10 single-use recovery codes stored hashed |
| Account recovery | Single-use, hashed, expiring email tokens; password reset revokes all sessions |
| Authorization | RBAC (`user` / `moderator` / `admin`) via a central permission table; project access checks return 404 to prevent IDOR / enumeration |
| Audit | Every admin/moderator action writes an audit-log entry (actor, action, target, time); audit log is append-only via the API |
| Privacy in logs | Security events store an approximate network (/24 or /48), not full IP addresses |
| Headers | CSP, HSTS (production), `X-Content-Type-Options`, `Referrer-Policy`, `frame-ancestors 'none'` |
| Input validation | Zod schemas on every request body; upload size limits |
| Desktop app | Server on 127.0.0.1 only; refuses other host names (DNS rebinding) and requests coming from web pages (`Sec-Fetch-Site` / `Origin`); window sandboxed, no outside requests, no webviews, no developer tools; Electron's run-as-Node, `NODE_OPTIONS` and inspector switches are turned off |
| Self-hosting | Listens on this computer only unless `HOST` is set |
| Uploads | GLB and image files are checked by their first bytes, not only by name; file names in manifests are restricted |
| Website | Content Security Policy without inline code, no third-party files, no referrer |
| Builds | GitHub Actions pinned to exact commits; only the publishing job can write; every build fails on a high-severity advisory in a shipped package; monthly Dependabot updates |
| Secrets | `MF_SECRET_KEY` required in production; dev key auto-generated outside source control |

## Needs production security review

- Rate limiter and lockout counters are **in-memory**: they reset on restart and do not work across several instances. Use Redis or similar before scaling out.
- `PrismaStore` / `PrismaRepository` have type-checked but **have not been run against a live PostgreSQL** database. All tests used the in-memory store.
- No real email provider. Verification and reset mail goes to `storage/outbox/`.
- No QR code for MFA enrolment; the secret is shown as text.
- No malware scanning of uploaded files (avatars, asset uploads).
- CSP still allows `'unsafe-inline'` styles (needed by the 3D UI); review it.
- Key rotation for `MF_SECRET_KEY` is not implemented.
- Backups, TLS termination, WAF and DDoS protection are hosting decisions, not yet made.
- `npm audit` (2026-12-26): no known problems in shipped packages. A few advisories remain in electron-builder's own dependencies, which only run while building the installer.
- A third-party penetration test has not been done.
