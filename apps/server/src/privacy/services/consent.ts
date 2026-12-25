import type { Store } from '../../store/Store.js';
import { newId } from '../../auth/crypto.js';
import { COOKIE_CATEGORIES, type ConsentRecord, type CookieCategory } from '../types.js';

/** Bump when the Cookie Policy changes materially; clients re-prompt when versions differ. */
export const COOKIE_POLICY_VERSION = '2026-11-25-draft';

/**
 * Registry of optional technologies. Anything listed here must be documented in
 * the Cookie Policy. MonsterForge currently ships NO analytics, functional or
 * marketing trackers — the categories exist so they can only ever be added
 * behind consent.
 */
export const OPTIONAL_TECHNOLOGIES: { category: Exclude<CookieCategory, 'essential'>; name: string; purpose: string }[] = [];

export const ESSENTIAL_COOKIES = [
  { name: 'mf_session', purpose: 'Keeps you signed in. HttpOnly, expires after 30 days or 7 days of inactivity.' },
  { name: 'mf_csrf', purpose: 'Protects forms against cross-site request forgery.' },
  { name: 'mf_consent', purpose: 'Remembers your cookie choices (stored in your browser).' },
];

export class ConsentService {
  constructor(private readonly store: Store) {}

  private col = () => this.store.collection<ConsentRecord>('consents');

  async record(subjectId: string, subjectType: ConsentRecord['subjectType'], choices: Partial<Record<CookieCategory, boolean>>, source: ConsentRecord['source']) {
    const normalized = Object.fromEntries(COOKIE_CATEGORIES.map((c) => [c, c === 'essential' ? true : choices[c] === true])) as Record<CookieCategory, boolean>;
    const rec: ConsentRecord = {
      id: newId(),
      subjectId,
      subjectType,
      choices: normalized,
      policyVersion: COOKIE_POLICY_VERSION,
      source,
      createdAt: new Date().toISOString(),
    };
    await this.col().insert(rec);
    return rec;
  }

  async history(subjectId: string) {
    return (await this.col().find({ subjectId })).sort((a, b) => b.createdAt.localeCompare(a.createdAt));
  }

  async latest(subjectId: string) {
    return (await this.history(subjectId))[0] ?? null;
  }

  async all(limit = 500) {
    return (await this.col().list()).sort((a, b) => b.createdAt.localeCompare(a.createdAt)).slice(0, limit);
  }
}
