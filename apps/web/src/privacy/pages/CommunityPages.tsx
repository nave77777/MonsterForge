import { useEffect, useState } from 'react';
import { Link, useNavigate, useParams } from 'react-router-dom';
import { Flag, Ghost, Repeat, Search, ShieldAlert, User, Users } from 'lucide-react';
import { communityApi, type CreationCard } from '../services/api';
import { useAuth } from '../services/auth';
import { ReportDialog } from '../components/Dialogs';
import { Button, EmptyState, IconButton, Spinner } from '../../components/ui';

function Cards({ items }: { items: CreationCard[] }) {
  const [report, setReport] = useState<string | null>(null);
  return (
    <>
      <div className="project-grid project-grid--lg">
        {items.map((c) => (
          <article key={c.id} className="project-card">
            <Link to={`/forge/${c.id}`} className="project-card__thumb" aria-label={`Open ${c.name}`}>
              {c.thumbnailUrl ? <img src={c.thumbnailUrl} alt="" loading="lazy" /> : <Ghost size={32} />}
            </Link>
            <div className="project-card__meta">
              <Link to={`/forge/${c.id}`}><b>{c.name}</b></Link>
              <span className="muted small">
                {c.creator ? <Link to={`/u/${c.creator.username}`}>{c.creator.displayName}</Link> : 'Creator not shown'} · {c.partCount} parts
                {c.remixAllowed && <> · <Repeat size={11} /> remixable</>}
              </span>
            </div>
            <div className="project-card__actions">
              <IconButton icon={Flag} label="Report" onClick={() => setReport(c.id)} />
            </div>
          </article>
        ))}
      </div>
      {report && <ReportDialog target={{ type: 'project', id: report }} onClose={() => setReport(null)} />}
    </>
  );
}

export function CommunityPage() {
  const [q, setQ] = useState('');
  const [items, setItems] = useState<CreationCard[] | null>(null);
  const [creators, setCreators] = useState<{ username: string; displayName: string }[]>([]);
  useEffect(() => {
    const t = setTimeout(() => communityApi.creations(q).then(setItems).catch(() => setItems([])), 250);
    return () => clearTimeout(t);
  }, [q]);
  useEffect(() => {
    communityApi.creators().then(setCreators).catch(() => undefined);
  }, []);
  return (
    <div className="page">
      <header className="page-head">
        <div>
          <span className="eyebrow">Community</span>
          <h1>Gallery</h1>
          <p className="muted">Monsters their creators chose to publish and list here.</p>
        </div>
        <label className="search search--wide"><Search size={15} /><input value={q} onChange={(e) => setQ(e.target.value)} placeholder="Search creations" /></label>
      </header>
      {!items ? <Spinner /> : items.length === 0 ? (
        <EmptyState icon={Users} title="Nothing here yet">Creations appear when their creators publish them and opt into the gallery.</EmptyState>
      ) : <Cards items={items} />}
      {creators.length > 0 && (
        <section className="creators">
          <h2>Creators</h2>
          <div className="chips">{creators.map((c) => <Link key={c.username} className="chip" to={`/u/${c.username}`}>{c.displayName}</Link>)}</div>
        </section>
      )}
    </div>
  );
}

export function CreatorPage() {
  const { username = '' } = useParams();
  const [data, setData] = useState<Awaited<ReturnType<typeof communityApi.creator>> | null>(null);
  const [missing, setMissing] = useState(false);
  const [report, setReport] = useState(false);
  useEffect(() => {
    communityApi.creator(username).then(setData).catch(() => setMissing(true));
  }, [username]);
  if (missing) return <div className="page"><EmptyState icon={User} title="Profile not available">This profile doesn't exist or is private.</EmptyState></div>;
  if (!data) return <div className="page"><Spinner /></div>;
  return (
    <div className="page">
      <header className="page-head">
        <div className="creator-head">
          <span className="avatar-lg">{data.hasAvatar ? <img src={`/api/users/${data.id}/avatar`} alt="" /> : <User size={28} />}</span>
          <div>
            <span className="eyebrow">Creator</span>
            <h1>{data.displayName}</h1>
            <p className="muted">@{data.username} · member since {data.memberSince}</p>
          </div>
        </div>
        <Button variant="ghost" icon={Flag} onClick={() => setReport(true)}>Report profile</Button>
      </header>
      {data.creations.length === 0 ? <EmptyState icon={Ghost} title="No public creations" /> : <Cards items={data.creations} />}
      {report && <ReportDialog target={{ type: 'user', id: data.id }} defaultCategory="impersonation" onClose={() => setReport(false)} />}
    </div>
  );
}

export function ReportPage() {
  const nav = useNavigate();
  const user = useAuth((s) => s.user);
  const [open, setOpen] = useState<string | null>(null);
  return (
    <div className="page">
      <header className="page-head">
        <div>
          <span className="eyebrow">Trust & safety</span>
          <h1>Report a problem</h1>
          <p className="muted">To report a specific creation or profile, use the Report button next to it. Use this page for anything else.</p>
        </div>
      </header>
      <div className="legal-grid">
        <button className="card legal-card" onClick={() => setOpen('security')}><ShieldAlert size={20} /><b>Security vulnerability</b><span className="muted small">Found a way to access data you shouldn't? Tell us privately.</span></button>
        <button className="card legal-card" onClick={() => setOpen('copyright')}><Flag size={20} /><b>Copyright notice</b><span className="muted small">Your work is used on MonsterForge without permission.</span></button>
        <button className="card legal-card" onClick={() => setOpen('illegal')}><Flag size={20} /><b>Harmful or illegal content</b><span className="muted small">Anything else that breaks the law or our guidelines.</span></button>
      </div>
      {user && <p className="muted small">Track your reports in <Link to="/settings/reports">Settings → Reports & decisions</Link>.</p>}
      {open && <ReportDialog target={{ type: 'other', id: null, url: window.location.origin }} defaultCategory={open} onClose={() => (setOpen(null), nav('/report'))} />}
    </div>
  );
}
