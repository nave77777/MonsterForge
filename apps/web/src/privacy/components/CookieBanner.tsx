import { useState } from 'react';
import { Link } from 'react-router-dom';
import { Cookie } from 'lucide-react';
import { consentManager, useConsent } from '../consent/useConsent';
import { useAuth } from '../services/auth';
import type { Choices } from '../consent/consent';

const CATS: { key: keyof Choices; label: string; text: string }[] = [
  { key: 'analytics', label: 'Analytics', text: 'Help us understand how the site is used. Not in use today.' },
  { key: 'functional', label: 'Optional features', text: 'Extra conveniences beyond the essentials. Not in use today.' },
  { key: 'marketing', label: 'Marketing', text: 'Advertising or marketing measurement. Not in use today.' },
];

/**
 * Consent banner: "Reject all" and "Accept all" have equal weight, nothing
 * optional is preselected, and the editor works fully whichever is chosen.
 */
export function CookieBanner() {
  const { bannerOpen, choices, decide, close } = useConsent();
  const signedIn = !!useAuth((s) => s.user);
  const ready = useAuth((s) => s.status === 'ready' && s.edition === 'web');
  const [custom, setCustom] = useState(false);
  const [draft, setDraft] = useState<Choices>(choices);
  if (!bannerOpen || !ready) return null;

  return (
    <div className="cookie-banner" role="dialog" aria-label="Cookie choices" aria-live="polite">
      <div className="cookie-banner__head">
        <Cookie size={18} />
        <b>Your cookie choices</b>
      </div>
      <p>
        We use only <b>essential</b> cookies to keep you signed in and protect forms. Optional cookies stay off unless you turn them on — and MonsterForge
        works fully either way. <Link to="/legal/cookies">Cookie Policy</Link>
      </p>
      {custom && (
        <div className="cookie-cats">
          <label className="check is-disabled">
            <input type="checkbox" checked disabled /> <span><b>Essential</b> — always on</span>
          </label>
          {CATS.map((c) => (
            <label key={c.key} className="check">
              <input type="checkbox" checked={draft[c.key]} onChange={(e) => setDraft({ ...draft, [c.key]: e.target.checked })} />
              <span>
                <b>{c.label}</b> — {c.text}
              </span>
            </label>
          ))}
        </div>
      )}
      <div className="cookie-banner__actions">
        <button className="btn btn--secondary" onClick={() => decide({ analytics: false, functional: false, marketing: false }, 'banner', signedIn)}>
          Reject all optional
        </button>
        <button className="btn btn--secondary" onClick={() => decide({ analytics: true, functional: true, marketing: true }, 'banner', signedIn)}>
          Accept all
        </button>
        {custom ? (
          <button className="btn btn--secondary" onClick={() => decide(draft, 'banner', signedIn)}>
            Save my choices
          </button>
        ) : (
          <button className="btn btn--ghost" onClick={() => setCustom(true)}>
            Choose…
          </button>
        )}
        {!consentManager.needsDecision() && (
          <button className="btn btn--ghost" onClick={close}>
            Close
          </button>
        )}
      </div>
    </div>
  );
}
