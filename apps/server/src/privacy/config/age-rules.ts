/**
 * Jurisdiction-specific minimum-age rules (spec §7).
 *
 * ⚠ LEGAL REVIEW REQUIRED. The values below are engineering placeholders based on
 * commonly cited thresholds; they are NOT legal advice and must be confirmed by
 * counsel for every jurisdiction where MonsterForge operates. Unknown
 * jurisdictions fall back to the conservative DEFAULT rule.
 *
 * Only the *result* of the age check (passed, jurisdiction, rule version) is
 * stored — never the date of birth.
 */
export const AGE_RULES_VERSION = '2026-11-25-draft';

export interface AgeRule {
  jurisdiction: string;
  label: string;
  /** Below this age the account cannot be created at all. */
  minimumAge: number;
  /** Below this age verified parental consent is required (null = not required above minimumAge). */
  parentalConsentBelow: number | null;
  confirmedByCounsel: boolean;
}

export const AGE_RULES: AgeRule[] = [
  { jurisdiction: 'DEFAULT', label: 'Other / not listed', minimumAge: 16, parentalConsentBelow: null, confirmedByCounsel: false },
  { jurisdiction: 'US', label: 'United States', minimumAge: 13, parentalConsentBelow: null, confirmedByCounsel: false },
  { jurisdiction: 'EU', label: 'European Union (member-state ages vary 13–16)', minimumAge: 13, parentalConsentBelow: 16, confirmedByCounsel: false },
  { jurisdiction: 'UK', label: 'United Kingdom', minimumAge: 13, parentalConsentBelow: null, confirmedByCounsel: false },
  { jurisdiction: 'IL', label: 'Israel', minimumAge: 16, parentalConsentBelow: null, confirmedByCounsel: false },
];

/**
 * Verified parental consent is NOT implemented (it needs a legally reviewed,
 * privacy-preserving verification method). Users who would need it are blocked
 * from signing up, with an honest explanation.
 */
export const PARENTAL_CONSENT_AVAILABLE = false;

export function ruleFor(jurisdiction: string): AgeRule {
  return AGE_RULES.find((r) => r.jurisdiction === jurisdiction) ?? AGE_RULES[0];
}

export function ageFrom(birthYear: number, birthMonth: number, now = new Date()): number {
  let age = now.getUTCFullYear() - birthYear;
  if (now.getUTCMonth() + 1 < birthMonth) age -= 1;
  return age;
}

export type AgeDecision =
  | { ok: true }
  | { ok: false; reason: 'below_minimum' | 'parental_consent_required'; message: string };

export function checkAge(jurisdiction: string, birthYear: number, birthMonth: number, now = new Date()): AgeDecision {
  const rule = ruleFor(jurisdiction);
  const age = ageFrom(birthYear, birthMonth, now);
  if (age < rule.minimumAge) {
    return { ok: false, reason: 'below_minimum', message: `Sorry — you need to be at least ${rule.minimumAge} to create a MonsterForge account in ${rule.label}.` };
  }
  if (rule.parentalConsentBelow !== null && age < rule.parentalConsentBelow && !PARENTAL_CONSENT_AVAILABLE) {
    return {
      ok: false,
      reason: 'parental_consent_required',
      message: `In ${rule.label}, users under ${rule.parentalConsentBelow} need a parent's or guardian's consent. We can't collect that consent yet, so we can't create your account right now.`,
    };
  }
  return { ok: true };
}
