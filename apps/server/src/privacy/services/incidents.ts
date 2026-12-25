import type { Store } from '../../store/Store.js';
import type { UserRecord } from '../../auth/types.js';
import { newId } from '../../auth/crypto.js';
import { HttpError } from '../../http.js';
import type { AuditService } from './audit.js';
import type { Incident, IncidentPhase } from '../types.js';

/** Administrative incident log following docs/INCIDENT_RESPONSE.md phases (spec §9). Admin-only. */
export class IncidentService {
  constructor(
    private readonly store: Store,
    private readonly audit: AuditService,
  ) {}

  private col = () => this.store.collection<Incident>('incidents');

  async create(admin: UserRecord, input: { title: string; severity: Incident['severity']; summary: string; affectedData: string }) {
    const now = new Date().toISOString();
    const inc: Incident = {
      id: `INC-${newId().slice(0, 8).toUpperCase()}`,
      ...input,
      phase: 'detection',
      usersNotified: false,
      regulatorNotified: false,
      timeline: [{ at: now, by: admin.id, phase: 'detection', note: 'Incident opened' }],
      createdBy: admin.id,
      createdAt: now,
      updatedAt: now,
    };
    await this.col().insert(inc);
    await this.audit.record(admin, 'incident.created', inc.id, input.severity);
    return inc;
  }

  async advance(admin: UserRecord, id: string, input: { phase: IncidentPhase; note: string; usersNotified?: boolean; regulatorNotified?: boolean }) {
    const inc = await this.col().get(id);
    if (!inc) throw new HttpError(404, 'not_found', 'Incident not found');
    const now = new Date().toISOString();
    await this.col().update(id, {
      phase: input.phase,
      usersNotified: input.usersNotified ?? inc.usersNotified,
      regulatorNotified: input.regulatorNotified ?? inc.regulatorNotified,
      timeline: [...inc.timeline, { at: now, by: admin.id, phase: input.phase, note: input.note }],
      updatedAt: now,
    });
    await this.audit.record(admin, 'incident.updated', id, `${input.phase}: ${input.note}`);
  }

  async list() {
    return (await this.col().list()).sort((a, b) => b.createdAt.localeCompare(a.createdAt));
  }
}
