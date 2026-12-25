import { create } from 'zustand';
import { ConsentManager, type Choices } from './consent';
import { privacyApi } from '../services/api';

/** Must match COOKIE_POLICY_VERSION on the server; a mismatch re-prompts users. */
export const COOKIE_POLICY_VERSION = '2026-11-25-draft';

const memoryStorage = new Map<string, string>();
const storage = {
  getItem: (k: string) => {
    try {
      return localStorage.getItem(k);
    } catch {
      return memoryStorage.get(k) ?? null;
    }
  },
  setItem: (k: string, v: string) => {
    try {
      localStorage.setItem(k, v);
    } catch {
      memoryStorage.set(k, v);
    }
  },
};

export const consentManager = new ConsentManager(storage, COOKIE_POLICY_VERSION, () => crypto.randomUUID());

interface ConsentUi {
  bannerOpen: boolean;
  choices: Choices;
  open: () => void;
  close: () => void;
  decide: (choices: Choices, source: 'banner' | 'settings', signedIn: boolean) => Promise<void>;
}

export const useConsent = create<ConsentUi>((set) => ({
  bannerOpen: consentManager.needsDecision(),
  choices: consentManager.choices(),
  open: () => set({ bannerOpen: true }),
  close: () => set({ bannerOpen: false }),
  decide: async (choices, source, signedIn) => {
    const stored = consentManager.decide(choices);
    set({ bannerOpen: false, choices: stored.choices });
    // Record the choice + policy version server-side (proof of consent). Failure doesn't block the UI.
    await privacyApi.recordConsent({ anonymousId: signedIn ? undefined : stored.anonymousId, choices, source }).catch(() => undefined);
  },
}));
