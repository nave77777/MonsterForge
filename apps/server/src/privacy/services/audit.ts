import type { Store } from '../../store/Store.js';
import type { AuditEntry } from '../types.js';
import { newId } from '../../auth/crypto.js';

export interface Actor {
  id: string;
  role: string;
}

/** Append-only audit trail for sensitive administrative actions and data access (spec §8, §11). */
export class AuditService {
  constructor(private readonly store: Store) {}

  async record(actor: Actor, action: string, target: string, detail = '', ipPrefix = 'unknown') {
    const entry: AuditEntry = {
      id: newId(),
      actorId: actor.id,
      actorRole: actor.role,
      action,
      target,
      detail: detail.slice(0, 2000),
      ipPrefix,
      createdAt: new Date().toISOString(),
    };
    await this.store.collection<AuditEntry>('auditLog').insert(entry);
    return entry;
  }

  async list(limit = 200) {
    const rows = await this.store.collection<AuditEntry>('auditLog').list();
    return rows.sort((a, b) => b.createdAt.localeCompare(a.createdAt)).slice(0, limit);
  }
}
