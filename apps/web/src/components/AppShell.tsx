import { useState } from 'react';
import { NavLink, Link, Outlet, useNavigate } from 'react-router-dom';
import { Hammer, LogIn, LogOut, Settings, ShieldCheck, User } from 'lucide-react';
import { Wordmark } from './ui';
import { useAuth, useConsent } from '../privacy';

function UserMenu() {
  const { user, logout, can, edition } = useAuth();
  const [open, setOpen] = useState(false);
  const nav = useNavigate();
  // The desktop app's own local profile has nothing to sign in to or out of.
  if (edition === 'desktop' && user && !user.email) return null;
  if (!user) {
    return (
      <Link to="/login" className="btn btn--ghost">
        <LogIn size={16} />
        <span>Sign in</span>
      </Link>
    );
  }
  return (
    <div className="user-menu">
      <button className="user-menu__btn" onClick={() => setOpen((o) => !o)} aria-expanded={open} aria-haspopup="menu">
        <span className="avatar-sm">{user.hasAvatar ? <img src={`/api/users/${user.id}/avatar`} alt="" /> : <User size={15} />}</span>
        <span className="user-menu__name">{user.displayName}</span>
      </button>
      {open && (
        <div className="user-menu__pop" role="menu" onMouseLeave={() => setOpen(false)}>
          <Link role="menuitem" to="/settings/account" onClick={() => setOpen(false)}><Settings size={14} /> Settings</Link>
          <Link role="menuitem" to="/settings/privacy" onClick={() => setOpen(false)}><ShieldCheck size={14} /> Privacy</Link>
          {can('reports.review') && <Link role="menuitem" to="/admin" onClick={() => setOpen(false)}><ShieldCheck size={14} /> Admin</Link>}
          <button role="menuitem" onClick={async () => (await logout(), setOpen(false), nav('/'))}><LogOut size={14} /> Sign out</button>
        </div>
      )}
    </div>
  );
}

export function AppShell() {
  const can = useAuth((s) => s.can);
  const openCookies = useConsent((s) => s.open);
  const desktop = useAuth((s) => s.edition === 'desktop');
  return (
    <div className="shell">
      <header className="topnav">
        <Link to="/" className="topnav__brand" aria-label="MonsterForge home">
          <Wordmark />
        </Link>
        <nav className="topnav__links" aria-label="Main">
          <NavLink to="/vault">My monsters</NavLink>
          {!desktop && <NavLink to="/community">Community</NavLink>}
          <NavLink to="/parts">Parts</NavLink>
          {can('assets.manage') && <NavLink to="/workshop">Workshop</NavLink>}
        </nav>
        <UserMenu />
        <Link to="/forge" className="btn btn--primary topnav__cta">
          <Hammer size={16} />
          <span>Open the Forge</span>
        </Link>
      </header>
      <main className="shell__main">
        <Outlet />
      </main>
      <footer className="footer">
        <span>MonsterForge · build original creatures part by part</span>
        <nav className="footer__links" aria-label="Legal">
          <Link to="/legal">Legal Center</Link>
          <Link to="/legal/privacy">Privacy</Link>
          <Link to="/legal/terms">Terms</Link>
          {desktop ? (
            <>
              <Link to="/legal/printing-safety">Printing safety</Link>
              <Link to="/legal/licenses">Licences</Link>
            </>
          ) : (
            <>
              <button className="linklike" onClick={openCookies}>Cookie settings</button>
              <Link to="/report">Report a problem</Link>
            </>
          )}
        </nav>
      </footer>
    </div>
  );
}
