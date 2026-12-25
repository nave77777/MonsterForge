# Incident response (template)

The admin dashboard (Admin → Incidents) records incidents through these phases.
Each phase change is time-stamped, attributed and audit-logged:

`detection → containment → investigation → recovery → user_notification →
regulatory_notification → documentation → prevention → closed`

This document is a **template**. It intentionally does not state notification
deadlines or which regulator to contact. Those depend on jurisdiction and must
be filled in by counsel.

## Roles — [FILL IN]

- Incident lead: [NAME / CONTACT]
- Technical lead: [NAME / CONTACT]
- Legal / privacy contact: [NAME / CONTACT]
- Communications: [NAME / CONTACT]

## Steps

1. **Detection.** Open an incident in Admin → Incidents. Give it a title, a severity (low, medium, high or critical), a summary and the affected data.
2. **Containment.** Possible actions:
   - revoke sessions;
   - rotate `MF_SECRET_KEY` (manual, see SECURITY.md);
   - disable affected endpoints;
   - restrict accounts through moderation.
3. **Investigation.**
   - Use the audit log and the security-event log. Note that they keep only approximate networks, not full IPs.
   - Preserve evidence before changing anything.
4. **Recovery.** Restore service and verify integrity. A backup restore must re-apply pending account deletions.
5. **User notification.** Whether users must be notified, and when, is a legal decision: [DEADLINES/CRITERIA PER JURISDICTION — COUNSEL]. Tick "users notified" on the incident.
6. **Regulatory notification.** [REGULATOR(S), CRITERIA AND DEADLINES — COUNSEL]. Tick "regulator notified".
7. **Documentation.** Complete the timeline: facts, impact, decisions and who made them.
8. **Prevention.** Record follow-up fixes, then close the incident.
