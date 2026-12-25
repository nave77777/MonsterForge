# Pre-launch legal review checklist

> This list is about a possible **online** version with accounts and a community.
> The desktop app has none of that and uses the short documents in
> `apps/server/src/privacy/legal/desktop/`. Those were not written by a lawyer either.

All eight documents in `apps/server/src/privacy/legal/drafts/` carry the banner
**PRE-LAUNCH LEGAL REVIEW REQUIRED — NOT APPROVED FOR PUBLICATION** and use
bracketed placeholders. A lawyer licensed in each target jurisdiction must complete the following.

## Documents

- [ ] Terms of Service (`terms.md`). Placeholders: entity, governing law, disputes, liability limits.
- [ ] Privacy Policy (`privacy.md`). Placeholders: controller, DPO/contact, legal bases, international transfers, processors.
- [ ] Cookie Policy (`cookies.md`). Check the listed cookies against the deployed site.
- [ ] Community Guidelines (`community-guidelines.md`).
- [ ] Intellectual Property Policy (`ip-policy.md`).
- [ ] User Content License (`content-license.md`). Covers the scope of licence to the platform and to remixers.
- [ ] Copyright / takedown procedure (`copyright.md`). Covers the notice and counter-notice process, designated agent [TO BE SET], and statutory requirements per country. The code does **not** apply any statutory waiting periods.
- [ ] Account Deletion & Data Policy (`account-deletion.md`).

Publishing a reviewed version: Admin → Legal → new version. Each version is stored with its effective date. Users' acceptances record the version they accepted.

## Configuration decisions

- [ ] Minimum ages per jurisdiction (`config/age-rules.ts`); set `confirmedByCounsel: true` once confirmed. The current values are placeholders.
- [ ] Parental consent: a verification method is not implemented, so users who would need it are blocked from signing up.
- [ ] Retention periods marked [TO BE CONFIRMED BY COUNSEL] (`config/retention.ts`).
- [ ] Incident notification criteria and deadlines (INCIDENT_RESPONSE.md).
- [ ] Whether a cookie-consent record and terms acceptance are sufficient evidence in each jurisdiction.
- [ ] Moderation: statement-of-reasons content, appeal handling, and any transparency-reporting duties.
- [ ] List of processors (hosting, email, analytics if ever added) and data-processing agreements.
