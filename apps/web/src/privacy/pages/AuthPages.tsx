import { useEffect, useState, type FormEvent, type ReactNode } from 'react';
import { Link, Navigate, useLocation, useNavigate, useSearchParams } from 'react-router-dom';
import { LogIn } from 'lucide-react';
import { authApi } from '../services/api';
import { useAuth } from '../services/auth';
import { Button, Spinner, Wordmark } from '../../components/ui';

function AuthCard({ title, children, sub }: { title: string; sub?: ReactNode; children: ReactNode }) {
  return (
    <div className="auth-page">
      <Link to="/" className="auth-brand" aria-label="MonsterForge home">
        <Wordmark />
      </Link>
      <div className="auth-card card">
        <h1>{title}</h1>
        {sub && <p className="muted">{sub}</p>}
        {children}
      </div>
    </div>
  );
}

function ErrorLine({ error }: { error: string | null }) {
  return error ? <p className="form-error" role="alert">{error}</p> : null;
}

const msg = (e: unknown) => (e instanceof Error ? e.message : 'Something went wrong. Please try again.');

export function RequireAuth({ children }: { children: ReactNode }) {
  const { status, user } = useAuth();
  const loc = useLocation();
  if (status === 'loading') return <div className="page-center"><Spinner /></div>;
  if (!user) return <Navigate to={`/login?next=${encodeURIComponent(loc.pathname + loc.search)}`} replace />;
  return <>{children}</>;
}

export function LoginPage() {
  const [params] = useSearchParams();
  const next = params.get('next') || '/vault';
  const nav = useNavigate();
  const auth = useAuth();
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [code, setCode] = useState('');
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const finish = (r: Awaited<ReturnType<typeof authApi.login>>) => {
    auth.set(r);
    if (r.user) nav(next.startsWith('/') ? next : '/vault', { replace: true });
  };

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      finish(auth.mfaPending ? await authApi.mfa(code) : await authApi.login(email, password));
    } catch (err) {
      setError(msg(err));
    } finally {
      setBusy(false);
    }
  };

  return (
    <AuthCard title={auth.mfaPending ? 'Two-step sign-in' : 'Sign in'} sub={auth.mfaPending ? 'Enter the 6-digit code from your authenticator app, or a recovery code.' : undefined}>
      <form className="form" onSubmit={submit}>
        {auth.mfaPending ? (
          <label className="field-v">
            <span>Code</span>
            <input autoFocus inputMode="numeric" autoComplete="one-time-code" value={code} onChange={(e) => setCode(e.target.value)} required />
          </label>
        ) : (
          <>
            <label className="field-v">
              <span>Email</span>
              <input type="email" autoComplete="email" value={email} onChange={(e) => setEmail(e.target.value)} required />
            </label>
            <label className="field-v">
              <span>Password</span>
              <input type="password" autoComplete="current-password" value={password} onChange={(e) => setPassword(e.target.value)} required />
            </label>
          </>
        )}
        <ErrorLine error={error} />
        <Button variant="primary" icon={LogIn} busy={busy} type="submit">
          {auth.mfaPending ? 'Verify' : 'Sign in'}
        </Button>
      </form>
      {!auth.mfaPending && (
        <p className="auth-links">
          <Link to="/forgot-password">Forgot password?</Link> · <Link to={`/signup?next=${encodeURIComponent(next)}`}>Create an account</Link>
        </p>
      )}
    </AuthCard>
  );
}

export function SignupPage() {
  const [params] = useSearchParams();
  const nav = useNavigate();
  const auth = useAuth();
  const [rules, setRules] = useState<{ jurisdiction: string; label: string }[]>([]);
  const [f, setF] = useState({ email: '', password: '', username: '', displayName: '', jurisdiction: 'DEFAULT', birthYear: '', birthMonth: '', acceptTerms: false });
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    authApi.ageRules().then((r) => setRules(r.rules)).catch(() => setRules([{ jurisdiction: 'DEFAULT', label: 'Other / not listed' }]));
  }, []);

  const set = (k: keyof typeof f, v: string | boolean) => setF((s) => ({ ...s, [k]: v }));

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      const r = await authApi.signup({ ...f, birthYear: Number(f.birthYear), birthMonth: Number(f.birthMonth) });
      auth.set(r);
      const next = params.get('next');
      nav(next && next.startsWith('/') ? next : '/settings/privacy', { replace: true });
    } catch (err) {
      setError(msg(err));
    } finally {
      setBusy(false);
    }
  };

  const years = Array.from({ length: 100 }, (_, i) => new Date().getFullYear() - i);

  return (
    <AuthCard title="Create your account" sub="You don't need to use your real name. Your creations are private until you choose to share them.">
      <form className="form" onSubmit={submit}>
        <label className="field-v">
          <span>Email</span>
          <input type="email" autoComplete="email" value={f.email} onChange={(e) => set('email', e.target.value)} required />
        </label>
        <div className="form-row">
          <label className="field-v">
            <span>Username</span>
            <input value={f.username} onChange={(e) => set('username', e.target.value.toLowerCase())} pattern="[a-z0-9_]{3,24}" title="3–24 characters: a–z, 0–9 and _" required />
          </label>
          <label className="field-v">
            <span>Display name (any nickname)</span>
            <input value={f.displayName} onChange={(e) => set('displayName', e.target.value)} maxLength={40} required />
          </label>
        </div>
        <label className="field-v">
          <span>Password (at least 10 characters)</span>
          <input type="password" autoComplete="new-password" minLength={10} value={f.password} onChange={(e) => set('password', e.target.value)} required />
        </label>
        <fieldset className="fieldset">
          <legend>Age check</legend>
          <p className="muted small">We check this against the minimum age for your country. We store only whether the check passed — not your birth date.</p>
          <div className="form-row three">
            <label className="field-v">
              <span>Country / region</span>
              <select value={f.jurisdiction} onChange={(e) => set('jurisdiction', e.target.value)}>
                {rules.map((r) => <option key={r.jurisdiction} value={r.jurisdiction}>{r.label}</option>)}
              </select>
            </label>
            <label className="field-v">
              <span>Birth month</span>
              <select value={f.birthMonth} onChange={(e) => set('birthMonth', e.target.value)} required>
                <option value="">—</option>
                {Array.from({ length: 12 }, (_, i) => <option key={i} value={i + 1}>{new Date(2000, i, 1).toLocaleString(undefined, { month: 'long' })}</option>)}
              </select>
            </label>
            <label className="field-v">
              <span>Birth year</span>
              <select value={f.birthYear} onChange={(e) => set('birthYear', e.target.value)} required>
                <option value="">—</option>
                {years.map((y) => <option key={y} value={y}>{y}</option>)}
              </select>
            </label>
          </div>
        </fieldset>
        <label className="check">
          <input type="checkbox" checked={f.acceptTerms} onChange={(e) => set('acceptTerms', e.target.checked)} required />
          <span>
            I agree to the <Link to="/legal/terms" target="_blank">Terms of Service</Link> and have read the <Link to="/legal/privacy" target="_blank">Privacy Policy</Link>.
          </span>
        </label>
        <ErrorLine error={error} />
        <Button variant="primary" busy={busy} type="submit">Create account</Button>
      </form>
      <p className="auth-links">Already have an account? <Link to="/login">Sign in</Link></p>
    </AuthCard>
  );
}

export function ForgotPasswordPage() {
  const [email, setEmail] = useState('');
  const [done, setDone] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  return (
    <AuthCard title="Reset your password">
      {done ? (
        <p className="form-ok" role="status">{done}</p>
      ) : (
        <form
          className="form"
          onSubmit={async (e) => {
            e.preventDefault();
            setBusy(true);
            try {
              setDone((await authApi.forgot(email)).message);
            } catch (err) {
              setError(msg(err));
            } finally {
              setBusy(false);
            }
          }}
        >
          <label className="field-v">
            <span>Email</span>
            <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} required />
          </label>
          <ErrorLine error={error} />
          <Button variant="primary" busy={busy} type="submit">Send reset link</Button>
        </form>
      )}
      <p className="auth-links"><Link to="/login">Back to sign in</Link></p>
    </AuthCard>
  );
}

export function ResetPasswordPage() {
  const [params] = useSearchParams();
  const [password, setPassword] = useState('');
  const [done, setDone] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const token = params.get('token') ?? '';
  return (
    <AuthCard title="Choose a new password">
      {done ? (
        <p className="form-ok" role="status">{done} <Link to="/login">Sign in</Link></p>
      ) : (
        <form
          className="form"
          onSubmit={async (e) => {
            e.preventDefault();
            setBusy(true);
            try {
              setDone((await authApi.reset(token, password)).message);
            } catch (err) {
              setError(msg(err));
            } finally {
              setBusy(false);
            }
          }}
        >
          <label className="field-v">
            <span>New password (at least 10 characters)</span>
            <input type="password" autoComplete="new-password" minLength={10} value={password} onChange={(e) => setPassword(e.target.value)} required />
          </label>
          <ErrorLine error={error} />
          <Button variant="primary" busy={busy} type="submit" disabled={!token}>Update password</Button>
        </form>
      )}
    </AuthCard>
  );
}
