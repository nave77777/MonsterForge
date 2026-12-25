import { useEffect, useState, type FormEvent, type ReactNode } from 'react';
import { NavLink, useNavigate, useParams } from 'react-router-dom';
import { Cookie, Database, Flag, Lock, Shield, User } from 'lucide-react';
import { accountApi, privacyApi, reportApi, type PrivacySettings, type SessionInfo } from '../services/api';
import { useAuth } from '../services/auth';
import { useConsent } from '../consent/useConsent';
import { Button, Spinner, timeAgo, toast } from '../../components/ui';

const msg = (e: unknown) => (e instanceof Error ? e.message : 'Something went wrong.');

const TABS = [
  { id: 'account', label: 'Account', icon: User },
  { id: 'privacy', label: 'Privacy', icon: Lock },
  { id: 'security', label: 'Security', icon: Shield },
  { id: 'data', label: 'Privacy & data', icon: Database },
  { id: 'cookies', label: 'Cookies', icon: Cookie },
  { id: 'reports', label: 'Reports & decisions', icon: Flag },
];

export function SettingsPage() {
  const { tab = 'account' } = useParams();
  return (
    <div className="page settings">
      <header className="page-head">
        <div>
          <span className="eyebrow">Your account</span>
          <h1>Settings</h1>
        </div>
      </header>
      <div className="settings__layout">
        <nav className="settings__nav" aria-label="Settings sections">
          {TABS.map((t) => (
            <NavLink key={t.id} to={`/settings/${t.id}`} className={({ isActive }) => (isActive || (tab === t.id) ? 'active' : '')}>
              <t.icon size={16} /> {t.label}
            </NavLink>
          ))}
        </nav>
        <div className="settings__body">
          {tab === 'account' && <AccountTab />}
          {tab === 'privacy' && <PrivacyTab />}
          {tab === 'security' && <SecurityTab />}
          {tab === 'data' && <DataTab />}
          {tab === 'cookies' && <CookiesTab />}
          {tab === 'reports' && <ReportsTab />}
        </div>
      </div>
    </div>
  );
}

function Section({ title, children, intro }: { title: string; intro?: ReactNode; children: ReactNode }) {
  return (
    <section className="card settings-section">
      <h2>{title}</h2>
      {intro && <p className="muted">{intro}</p>}
      {children}
    </section>
  );
}

// ------------------------------------------------------------------ account

function AccountTab() {
  const { user, refresh } = useAuth();
  const [profile, setProfile] = useState({ displayName: user!.displayName, username: user!.username });
  const [email, setEmail] = useState({ email: user!.email, password: '' });
  const [avatarV, setAvatarV] = useState(0);

  const run = async (fn: () => Promise<{ message: string }>) => {
    try {
      toast.success((await fn()).message);
      await refresh();
    } catch (e) {
      toast.error(msg(e));
    }
  };

  return (
    <>
      <Section title="Profile" intro="Shown only if your profile is public. A nickname is fine — we never require your real name.">
        <div className="avatar-row">
          <span className="avatar-lg">
            {user!.hasAvatar ? <img src={`/api/users/${user!.id}/avatar?v=${avatarV}`} alt="" /> : <User size={28} />}
          </span>
          <label className="btn btn--secondary">
            Upload picture
            <input
              type="file"
              hidden
              accept="image/png,image/jpeg,image/webp"
              onChange={async (e) => {
                const f = e.target.files?.[0];
                if (f) await run(() => accountApi.setAvatar(f));
                setAvatarV((v) => v + 1);
              }}
            />
          </label>
          {user!.hasAvatar && <Button variant="ghost" onClick={() => run(accountApi.removeAvatar)}>Remove</Button>}
        </div>
        <form className="form" onSubmit={(e: FormEvent) => (e.preventDefault(), run(() => accountApi.updateProfile(profile)))}>
          <div className="form-row">
            <label className="field-v"><span>Display name</span><input value={profile.displayName} maxLength={40} onChange={(e) => setProfile({ ...profile, displayName: e.target.value })} /></label>
            <label className="field-v"><span>Username</span><input value={profile.username} pattern="[a-z0-9_]{3,24}" onChange={(e) => setProfile({ ...profile, username: e.target.value.toLowerCase() })} /></label>
          </div>
          <div className="btn-row"><Button variant="primary" type="submit">Save profile</Button></div>
        </form>
        <p className="muted small">Account created {new Date(user!.createdAt).toLocaleDateString()}.</p>
      </Section>
      <Section title="Email address" intro="Changing it requires your password. We'll notify your old address.">
        <form className="form" onSubmit={(e) => (e.preventDefault(), run(() => accountApi.changeEmail(email.password, email.email)))}>
          <div className="form-row">
            <label className="field-v"><span>Email</span><input type="email" value={email.email} onChange={(e) => setEmail({ ...email, email: e.target.value })} /></label>
            <label className="field-v"><span>Current password</span><input type="password" autoComplete="current-password" value={email.password} onChange={(e) => setEmail({ ...email, password: e.target.value })} /></label>
          </div>
          <div className="btn-row"><Button type="submit">Update email</Button></div>
        </form>
      </Section>
      <Section title="Delete account" intro="Permanently delete your account and creations. You'll find this under Privacy & data.">
        <NavLink className="btn btn--danger" to="/settings/data#delete">Go to account deletion</NavLink>
      </Section>
    </>
  );
}

// ------------------------------------------------------------------ privacy

const PRIVACY_ROWS: { key: keyof PrivacySettings; label: string; on: string; off: string }[] = [
  { key: 'profileVisibility', label: 'Public profile', on: 'Anyone can open your profile page and see your display name and published creations.', off: 'Only you can see your profile page.' },
  { key: 'showInCreatorListings', label: 'List me in the creator directory', on: 'Your profile appears in public creator listings.', off: 'You are not listed anywhere (people need a direct link).' },
  { key: 'allowOthersToViewCreations', label: 'Let others see creations I publish', on: 'Creations you explicitly publish are visible to others.', off: 'Nobody else can see any of your creations — even ones marked as published.' },
  { key: 'showInCommunitySearch', label: 'Show my published creations in community search & gallery', on: 'Published creations you add to the gallery can be found in community search.', off: 'Your creations never appear in community search or the gallery.' },
  { key: 'allowRemix', label: 'Allow remixes', on: 'People can copy creations you publish with "remix allowed" into their own projects. Your credit stays attached.', off: 'Nobody can remix your creations.' },
  { key: 'allowInspiration', label: 'Allow "inspired by" links', on: 'People can start a new, empty project that credits your published creation as its inspiration (no geometry is copied).', off: 'Nobody can link their project to yours as inspiration.' },
  { key: 'securityNotifications', label: 'Security emails', on: 'We email you about password, email, two-step and sign-out changes.', off: 'No security emails (not recommended).' },
];

function PrivacyTab() {
  const { refresh } = useAuth();
  const [s, setS] = useState<PrivacySettings | null>(null);
  const [saving, setSaving] = useState<string | null>(null);
  useEffect(() => {
    privacyApi.settings().then(setS).catch((e) => toast.error(msg(e)));
  }, []);
  if (!s) return <Spinner />;

  const toggle = async (key: keyof PrivacySettings, value: boolean) => {
    const patch: Partial<PrivacySettings> = key === 'profileVisibility' ? { profileVisibility: value ? 'public' : 'private' } : { [key]: value };
    setSaving(key);
    try {
      const r = await privacyApi.updateSettings(patch);
      setS(r.privacy);
      toast.success(r.message);
      await refresh();
    } catch (e) {
      toast.error(`Not saved: ${msg(e)}`);
    } finally {
      setSaving(null);
    }
  };

  return (
    <Section title="Privacy" intro="Everything starts private. Changes apply immediately on our servers — not just on this screen.">
      <ul className="setting-list">
        {PRIVACY_ROWS.map((row) => {
          const value = row.key === 'profileVisibility' ? s.profileVisibility === 'public' : (s[row.key] as boolean);
          const disabled = row.key === 'showInCreatorListings' && s.profileVisibility !== 'public';
          return (
            <li key={row.key} className="setting-row">
              <div>
                <b>{row.label}</b>
                <p className="muted small">{value ? row.on : row.off}</p>
                {disabled && <p className="muted small">Requires a public profile.</p>}
              </div>
              <label className="switch">
                <input type="checkbox" role="switch" aria-label={row.label} checked={value} disabled={disabled || saving === row.key} onChange={(e) => toggle(row.key, e.target.checked)} />
                <i />
              </label>
            </li>
          );
        })}
      </ul>
      <p className="muted small">Publishing a single creation is always a separate, explicit step in the Vault or the editor.</p>
    </Section>
  );
}

// ------------------------------------------------------------------ security

function SecurityTab() {
  const { user, refresh, set } = useAuth();
  const nav = useNavigate();
  const [sessions, setSessions] = useState<SessionInfo[] | null>(null);
  const [events, setEvents] = useState<Awaited<ReturnType<typeof accountApi.securityEvents>>>([]);
  const [pw, setPw] = useState({ current: '', next: '' });
  const [mfa, setMfa] = useState<{ secret: string; otpauthUrl: string } | null>(null);
  const [code, setCode] = useState('');
  const [codes, setCodes] = useState<string[] | null>(null);
  const [disable, setDisable] = useState({ password: '', code: '' });

  const load = () => {
    accountApi.sessions().then(setSessions).catch((e) => toast.error(msg(e)));
    accountApi.securityEvents().then(setEvents).catch(() => undefined);
  };
  useEffect(load, []);

  const run = async (fn: () => Promise<{ message: string }>, after?: () => void) => {
    try {
      toast.success((await fn()).message);
      after?.();
      load();
    } catch (e) {
      toast.error(msg(e));
    }
  };

  return (
    <>
      <Section title="Password">
        <form className="form" onSubmit={(e) => (e.preventDefault(), run(() => accountApi.changePassword(pw.current, pw.next), () => setPw({ current: '', next: '' })))}>
          <div className="form-row">
            <label className="field-v"><span>Current password</span><input type="password" autoComplete="current-password" value={pw.current} onChange={(e) => setPw({ ...pw, current: e.target.value })} required /></label>
            <label className="field-v"><span>New password (10+ characters)</span><input type="password" autoComplete="new-password" minLength={10} value={pw.next} onChange={(e) => setPw({ ...pw, next: e.target.value })} required /></label>
          </div>
          <p className="muted small">Changing your password signs out your other devices.</p>
          <div className="btn-row"><Button type="submit">Change password</Button></div>
        </form>
      </Section>

      <Section title="Two-step sign-in" intro="Adds a code from an authenticator app when you sign in.">
        {user!.mfaEnabled ? (
          <form className="form" onSubmit={(e) => (e.preventDefault(), run(() => accountApi.mfaDisable(disable.password, disable.code), refresh))}>
            <p className="form-ok">Two-step sign-in is on.</p>
            <div className="form-row">
              <label className="field-v"><span>Password</span><input type="password" value={disable.password} onChange={(e) => setDisable({ ...disable, password: e.target.value })} /></label>
              <label className="field-v"><span>Current code</span><input inputMode="numeric" value={disable.code} onChange={(e) => setDisable({ ...disable, code: e.target.value })} /></label>
            </div>
            <div className="btn-row"><Button variant="danger" type="submit">Turn off</Button></div>
          </form>
        ) : codes ? (
          <div>
            <p className="form-ok">Two-step sign-in is on. Save these one-time recovery codes somewhere safe — they won't be shown again.</p>
            <pre className="codes">{codes.join('\n')}</pre>
            <Button onClick={() => setCodes(null)}>I saved them</Button>
          </div>
        ) : mfa ? (
          <form
            className="form"
            onSubmit={async (e) => {
              e.preventDefault();
              try {
                const r = await accountApi.mfaConfirm(code);
                setCodes(r.recoveryCodes);
                setMfa(null);
                await refresh();
              } catch (err) {
                toast.error(msg(err));
              }
            }}
          >
            <p>Add this key to your authenticator app (or open the link on your phone), then enter the 6-digit code.</p>
            <p><code className="secret">{mfa.secret.replace(/(.{4})/g, '$1 ')}</code></p>
            <p><a href={mfa.otpauthUrl}>Open in authenticator app</a></p>
            <label className="field-v"><span>Code</span><input inputMode="numeric" autoComplete="one-time-code" value={code} onChange={(e) => setCode(e.target.value)} required /></label>
            <div className="btn-row"><Button variant="primary" type="submit">Confirm</Button></div>
          </form>
        ) : (
          <Button variant="primary" onClick={async () => setMfa(await accountApi.mfaSetup().catch((e) => (toast.error(msg(e)), null)))}>Set up two-step sign-in</Button>
        )}
      </Section>

      <Section title="Where you're signed in" intro="Approximate network and browser only — we never store your full IP address here.">
        {!sessions ? <Spinner /> : (
          <ul className="list">
            {sessions.map((s) => (
              <li key={s.id} className="list-row">
                <div>
                  <b>{s.browser.slice(0, 70) || 'Unknown browser'}</b> {s.current && <span className="tag">this device</span>}
                  <div className="muted small">Network {s.approximateNetwork} · active {timeAgo(s.lastSeenAt)} · signed in {new Date(s.createdAt).toLocaleDateString()}</div>
                </div>
                {!s.current && <Button variant="ghost" onClick={() => run(() => accountApi.revokeSession(s.id))}>Sign out</Button>}
              </li>
            ))}
          </ul>
        )}
        <div className="btn-row">
          <Button onClick={() => run(() => accountApi.revokeAll(false))}>Sign out other devices</Button>
          <Button variant="danger" onClick={() => run(() => accountApi.revokeAll(true), () => (set({ user: null }), nav('/login')))}>Sign out everywhere</Button>
        </div>
      </Section>

      <Section title="Recent security activity">
        <ul className="list compact">
          {events.length === 0 && <li className="muted">No events yet.</li>}
          {events.map((e) => (
            <li key={e.id} className="list-row">
              <span>{e.type.replace(/_/g, ' ')}{e.detail ? ` — ${e.detail}` : ''}</span>
              <span className="muted small">{new Date(e.createdAt).toLocaleString()} · {e.approximateNetwork}</span>
            </li>
          ))}
        </ul>
      </Section>
    </>
  );
}

// ------------------------------------------------------------------ data

function DataTab() {
  const { user, set } = useAuth();
  const nav = useNavigate();
  const [summary, setSummary] = useState<Awaited<ReturnType<typeof privacyApi.summary>> | null>(null);
  const [del, setDel] = useState({ password: '', mfaCode: '', confirmation: '', publicContent: 'remove' as 'remove' | 'anonymize' });
  const [busy, setBusy] = useState(false);
  const [result, setResult] = useState<string | null>(null);

  useEffect(() => {
    privacyApi.summary().then(setSummary).catch((e) => toast.error(msg(e)));
  }, []);

  if (result) {
    return (
      <Section title="Account deleted">
        <p className="form-ok" role="status">{result}</p>
        <Button onClick={() => nav('/')}>Go to the home page</Button>
      </Section>
    );
  }

  return (
    <>
      <Section title="What we store about you" intro="A plain-language summary. Download your data for the full details.">
        {!summary ? <Spinner /> : (
          <div className="data-grid">
            {summary.categories.map((c) => (
              <div key={c.category} className="data-card">
                <b>{c.category}</b>
                <ul>{c.items.map((i) => <li key={i}>{i}</li>)}</ul>
                <p className="muted small">Why: {c.why}</p>
              </div>
            ))}
          </div>
        )}
      </Section>

      <Section title="Download my data" intro="A JSON file with your profile, settings, projects, consent records and recent account activity. Passwords and security secrets are never included.">
        <a className="btn btn--primary" href="/api/privacy/export" download>Download my data</a>
        {summary && summary.requests.exports.length > 0 && <p className="muted small">Last export: {new Date(summary.requests.exports.at(-1)!.createdAt).toLocaleString()}</p>}
      </Section>

      <Section title="How long we keep things" intro={summary ? `Retention schedule ${summary.retention.version} (draft — subject to legal review).` : undefined}>
        {summary && (
          <div className="table-wrap">
            <table className="doc-table">
              <thead><tr><th>Data</th><th>Kept</th><th>When you delete your account</th></tr></thead>
              <tbody>{summary.retention.schedule.map((r) => <tr key={r.category}><td>{r.category}</td><td>{r.retention}</td><td>{r.onAccountDeletion}</td></tr>)}</tbody>
            </table>
          </div>
        )}
      </Section>

      <section className="card settings-section danger-zone" id="delete">
        <h2>Delete my account</h2>
        <ul>
          <li>You'll be signed out on every device.</li>
          <li>Your saved projects and pictures are deleted. Choose below what happens to creations you published.</li>
          <li>Remixes others made of your work keep existing, credited to "Deleted creator".</li>
          <li>Encrypted backups aren't edited — they expire within 35 days. Security logs without your name or email are kept up to 90 days.</li>
          <li>This can't be undone. Consider downloading your data first.</li>
        </ul>
        <form
          className="form"
          onSubmit={async (e) => {
            e.preventDefault();
            setBusy(true);
            try {
              const r = await privacyApi.deleteAccount({ ...del, mfaCode: del.mfaCode || undefined });
              setResult(`${r.message} Request ${r.requestId}.`);
              set({ user: null });
            } catch (err) {
              toast.error(msg(err));
            } finally {
              setBusy(false);
            }
          }}
        >
          <label className="field-v">
            <span>Published creations</span>
            <select value={del.publicContent} onChange={(e) => setDel({ ...del, publicContent: e.target.value as 'remove' | 'anonymize' })}>
              <option value="remove">Delete them too</option>
              <option value="anonymize">Keep them public without my name</option>
            </select>
          </label>
          <div className="form-row">
            <label className="field-v"><span>Password</span><input type="password" autoComplete="current-password" value={del.password} onChange={(e) => setDel({ ...del, password: e.target.value })} required /></label>
            {user!.mfaEnabled && <label className="field-v"><span>Two-step code</span><input inputMode="numeric" value={del.mfaCode} onChange={(e) => setDel({ ...del, mfaCode: e.target.value })} required /></label>}
          </div>
          <label className="field-v">
            <span>Type <b>DELETE MY ACCOUNT</b> to confirm</span>
            <input value={del.confirmation} onChange={(e) => setDel({ ...del, confirmation: e.target.value })} />
          </label>
          <div className="btn-row">
            <Button variant="danger" type="submit" busy={busy} disabled={del.confirmation !== 'DELETE MY ACCOUNT'}>Delete my account</Button>
          </div>
        </form>
        {summary && summary.requests.deletions.length > 0 && <p className="muted small">Earlier deletion requests: {summary.requests.deletions.map((d) => `${d.id.slice(0, 8)} (${d.status})`).join(', ')}</p>}
      </section>
    </>
  );
}

// ------------------------------------------------------------------ cookies

function CookiesTab() {
  const { choices, decide, open } = useConsent();
  const [history, setHistory] = useState<Awaited<ReturnType<typeof privacyApi.consentHistory>>>([]);
  const [policy, setPolicy] = useState<Awaited<ReturnType<typeof privacyApi.consentPolicy>> | null>(null);
  const [draft, setDraft] = useState(choices);
  useEffect(() => {
    privacyApi.consentHistory().then(setHistory).catch(() => undefined);
    privacyApi.consentPolicy().then(setPolicy).catch(() => undefined);
  }, []);

  return (
    <Section title="Cookies" intro="Essential cookies keep you signed in and protect forms. Everything else is optional and off unless you turn it on.">
      {policy && (
        <ul className="list compact">
          {policy.essential.map((c) => <li key={c.name} className="list-row"><code>{c.name}</code><span className="muted small">{c.purpose}</span></li>)}
        </ul>
      )}
      <p className="muted small">Optional technologies currently in use: {policy?.optional.length ? policy.optional.map((o) => o.name).join(', ') : 'none'}.</p>
      <ul className="setting-list">
        {(['analytics', 'functional', 'marketing'] as const).map((k) => (
          <li key={k} className="setting-row">
            <div><b>{k === 'functional' ? 'Optional features' : k[0].toUpperCase() + k.slice(1)}</b></div>
            <label className="switch"><input type="checkbox" role="switch" aria-label={k} checked={draft[k]} onChange={(e) => setDraft({ ...draft, [k]: e.target.checked })} /><i /></label>
          </li>
        ))}
      </ul>
      <div className="btn-row">
        <Button variant="ghost" onClick={open}>Show banner again</Button>
        <Button
          variant="primary"
          onClick={async () => {
            await decide(draft, 'settings', true);
            toast.success('Cookie choices saved.');
            setHistory(await privacyApi.consentHistory().catch(() => history));
          }}
        >
          Save cookie choices
        </Button>
      </div>
      {history.length > 0 && (
        <>
          <h3>Your recorded choices</h3>
          <ul className="list compact">
            {history.slice(0, 10).map((h) => (
              <li key={h.createdAt} className="list-row">
                <span>{Object.entries(h.choices).filter(([k]) => k !== 'essential').map(([k, v]) => `${k}: ${v ? 'on' : 'off'}`).join(' · ')}</span>
                <span className="muted small">{new Date(h.createdAt).toLocaleString()} · policy {h.policyVersion}</span>
              </li>
            ))}
          </ul>
        </>
      )}
    </Section>
  );
}

// ------------------------------------------------------------------ reports & decisions

function ReportsTab() {
  const [mine, setMine] = useState<Awaited<ReturnType<typeof reportApi.mine>> | null>(null);
  const [dec, setDec] = useState<Awaited<ReturnType<typeof reportApi.decisions>> | null>(null);
  const [appealText, setAppealText] = useState<Record<string, string>>({});
  const [answer, setAnswer] = useState<Record<string, string>>({});
  const [counter, setCounter] = useState<Record<string, { statement: string; contact: string; signature: string }>>({});
  const load = () => {
    reportApi.mine().then(setMine).catch((e) => toast.error(msg(e)));
    reportApi.decisions().then(setDec).catch((e) => toast.error(msg(e)));
  };
  useEffect(load, []);
  const run = async (fn: () => Promise<{ message: string }>) => {
    try {
      toast.success((await fn()).message);
      load();
    } catch (e) {
      toast.error(msg(e));
    }
  };

  return (
    <>
      <Section title="Decisions about my content" intro="If a moderator acted on your creation or account, you'll see it here and can appeal. A different moderator reviews appeals.">
        {!dec ? <Spinner /> : dec.decisions.length === 0 ? <p className="muted">No decisions.</p> : (
          <ul className="list">
            {dec.decisions.map((d) => (
              <li key={d.id} className="list-col">
                <b>{d.action.replace(/_/g, ' ')}</b> on {d.target.type} {d.target.id?.slice(0, 8)} — {d.reason} <span className="muted small">{new Date(d.createdAt).toLocaleDateString()}{d.reversed ? ' · reversed' : ''}</span>
                {d.appeal ? (
                  <p className="muted small">Appeal: {d.appeal.status}{d.appeal.decision ? ` — ${d.appeal.decision}` : ''}</p>
                ) : !d.reversed && d.action !== 'no_action' && (
                  <form className="inline-form" onSubmit={(e) => (e.preventDefault(), run(() => reportApi.appeal(d.id, appealText[d.id] ?? '')))}>
                    <input placeholder="Why should this be reconsidered?" value={appealText[d.id] ?? ''} onChange={(e) => setAppealText({ ...appealText, [d.id]: e.target.value })} minLength={10} required />
                    <Button type="submit">Appeal</Button>
                  </form>
                )}
              </li>
            ))}
          </ul>
        )}
      </Section>

      {dec && dec.copyrightClaims.length > 0 && (
        <Section title="Copyright claims about my creations" intro="If you believe a claim is mistaken, you can send a counter-notice. Legal procedures differ by country; a moderator reviews each one.">
          <ul className="list">
            {dec.copyrightClaims.map((c) => (
              <li key={c.reportId} className="list-col">
                <b>{c.reportId}</b> — claimed by {c.claimant}: “{c.originalWork}” <span className="tag">{c.status}</span>
                {c.counterNotice ? <p className="muted small">Counter-notice {c.counterNotice.status}</p> : (
                  <form className="form" onSubmit={(e) => (e.preventDefault(), run(() => reportApi.counterNotice(c.reportId, counter[c.reportId])))}>
                    <textarea placeholder="Explain why this is your original work or otherwise authorized" minLength={20} required value={counter[c.reportId]?.statement ?? ''} onChange={(e) => setCounter({ ...counter, [c.reportId]: { ...(counter[c.reportId] ?? { contact: '', signature: '' }), statement: e.target.value } })} />
                    <div className="form-row">
                      <input placeholder="Contact (email or address)" required value={counter[c.reportId]?.contact ?? ''} onChange={(e) => setCounter({ ...counter, [c.reportId]: { ...(counter[c.reportId] ?? { statement: '', signature: '' }), contact: e.target.value } })} />
                      <input placeholder="Signature (full name)" required value={counter[c.reportId]?.signature ?? ''} onChange={(e) => setCounter({ ...counter, [c.reportId]: { ...(counter[c.reportId] ?? { statement: '', contact: '' }), signature: e.target.value } })} />
                    </div>
                    <div className="btn-row"><Button type="submit">Send counter-notice</Button></div>
                  </form>
                )}
              </li>
            ))}
          </ul>
        </Section>
      )}

      <Section title="Reports I sent">
        {!mine ? <Spinner /> : mine.length === 0 ? <p className="muted">You haven't reported anything.</p> : (
          <ul className="list">
            {mine.map((r) => (
              <li key={r.id} className="list-col">
                <b>{r.id}</b> · {r.category} <span className="tag">{r.status.replace('_', ' ')}</span>
                {r.resolution && <p className="muted small">Outcome: {r.resolution}</p>}
                {r.openQuestion && (
                  <form className="inline-form" onSubmit={(e) => (e.preventDefault(), run(() => reportApi.answer(r.id, answer[r.id] ?? '')))}>
                    <span className="small">Moderator asks: {r.openQuestion}</span>
                    <input value={answer[r.id] ?? ''} onChange={(e) => setAnswer({ ...answer, [r.id]: e.target.value })} required />
                    <Button type="submit">Answer</Button>
                  </form>
                )}
              </li>
            ))}
          </ul>
        )}
      </Section>
    </>
  );
}
