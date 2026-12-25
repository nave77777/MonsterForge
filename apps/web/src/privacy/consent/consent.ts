/**
 * Consent manager (spec §4). Pure TypeScript — no DOM dependency — so it can be
 * unit tested. Optional technologies may only *register* a loader; the loader
 * runs exclusively after the user has consented to its category under the
 * current policy version.
 */
export type OptionalCategory = 'analytics' | 'functional' | 'marketing';
export type Choices = Record<OptionalCategory, boolean>;

export interface StoredConsent {
  policyVersion: string;
  choices: Choices;
  anonymousId: string;
  decidedAt: string;
}

export interface StorageLike {
  getItem(k: string): string | null;
  setItem(k: string, v: string): void;
}

export const CONSENT_KEY = 'mf_consent';
export const NO_OPTIONAL: Choices = { analytics: false, functional: false, marketing: false };

export class ConsentManager {
  private loaders: { category: OptionalCategory; name: string; load: () => void; loaded: boolean }[] = [];

  constructor(
    private readonly storage: StorageLike,
    readonly policyVersion: string,
    private readonly newId: () => string,
  ) {}

  read(): StoredConsent | null {
    try {
      const raw = this.storage.getItem(CONSENT_KEY);
      if (!raw) return null;
      const v = JSON.parse(raw) as StoredConsent;
      return v && v.choices ? v : null;
    } catch {
      return null;
    }
  }

  /** Ask again when there is no decision, or it was made under an older policy. */
  needsDecision(): boolean {
    const c = this.read();
    return !c || c.policyVersion !== this.policyVersion;
  }

  /** Effective choices: nothing optional until a decision under the current policy exists. */
  choices(): Choices {
    const c = this.read();
    if (!c || c.policyVersion !== this.policyVersion) return { ...NO_OPTIONAL };
    return { ...NO_OPTIONAL, ...c.choices };
  }

  anonymousId(): string {
    return this.read()?.anonymousId ?? this.newId();
  }

  decide(choices: Choices): StoredConsent {
    const stored: StoredConsent = { policyVersion: this.policyVersion, choices: { ...choices }, anonymousId: this.anonymousId(), decidedAt: new Date().toISOString() };
    try {
      this.storage.setItem(CONSENT_KEY, JSON.stringify(stored));
    } catch {
      /* storage blocked: the choice still applies for this page view */
    }
    this.memory = stored;
    this.flush();
    return stored;
  }

  private memory: StoredConsent | null = null;

  /** Register an optional technology. It loads now only if already consented; otherwise later, if ever. */
  register(category: OptionalCategory, name: string, load: () => void) {
    this.loaders.push({ category, name, load, loaded: false });
    this.flush();
  }

  private flush() {
    const ch = this.memory && this.memory.policyVersion === this.policyVersion ? this.memory.choices : this.choices();
    for (const l of this.loaders) {
      if (!l.loaded && ch[l.category]) {
        l.loaded = true;
        l.load();
      }
    }
  }

  loaded(): string[] {
    return this.loaders.filter((l) => l.loaded).map((l) => l.name);
  }
}
