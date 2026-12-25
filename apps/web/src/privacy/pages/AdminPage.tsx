/* Admin Legal & Privacy dashboard. Visibility of tabs is cosmetic; the server enforces every permission. */
/* eslint-disable @typescript-eslint/no-explicit-any */
import { useEffect, useState, type ReactNode } from 'react';
import { Link, NavLink, useParams } from 'react-router-dom';
import { ShieldCheck } from 'lucide-react';
import { adminApi, legalApi, type LegalDocMeta, type LegalVersion } from '../services/api';
import { useAuth } from '../services/auth';
import { Button, EmptyState, Spinner, toast } from '../../components/ui';

const msg = (e: unknown) => (e instanceof Error ? e.message : 'Request failed');
const when = (s?: string | null) => (s ? new Date(s).toLocaleString() : '—');

const TABS: { id: string; label: string; perm: string }[] = [
  { id: 'overview', label: 'Overview', perm: 'reports.review' },
  { id: 'reports', label: 'Reports', perm: 'reports.review' },
  { id: 'appeals', label: 'Appeals', perm: 'appeals.decide' },
  { id: 'legal', label: 'Legal documents', perm: 'legal.edit' },
  { id: 'privacy', label: 'Privacy requests', perm: 'privacy.requests.view' },
  { id: 'consents', label: 'Consent records', perm: 'consent.view' },
  { id: 'incidents', label: 'Security incidents', perm: 'incidents.manage' },
  { id: 'assets', label: 'Asset uploads', perm: 'assets.manage' },
  { id: 'roles', label: 'Roles', perm: 'roles.manage' },
  { id: 'audit', label: 'Audit log', perm: 'audit.view' },
];

export function AdminPage() {
  const { tab = 'overview' } = useParams();
  const can = useAuth((s) => s.can);
  const tabs = TABS.filter((t) => can(t.perm));
  if (!tabs.length) return <div className="page"><EmptyState icon={ShieldCheck} title="No access">This area is for moderators and administrators.</EmptyState></div>;
  return (
    <div className="page settings">
      <header className="page-head"><div><span className="eyebrow">Staff only</span><h1>Legal & privacy admin</h1></div></header>
      <div className="settings__layout">
        <nav className="settings__nav">{tabs.map((t) => <NavLink key={t.id} to={`/admin/${t.id}`}>{t.label}</NavLink>)}</nav>
        <div className="settings__body">
          {tab === 'overview' && <Overview />}
          {tab === 'reports' && <Reports />}
          {tab === 'appeals' && <Appeals />}
          {tab === 'legal' && <Legal />}
          {tab === 'privacy' && <PrivacyRequests />}
          {tab === 'consents' && <Consents />}
          {tab === 'incidents' && <Incidents />}
          {tab === 'assets' && <Assets />}
          {tab === 'roles' && <Roles />}
          {tab === 'audit' && <Audit />}
        </div>
      </div>
    </div>
  );
}

function useLoad<T>(fn: () => Promise<T>, deps: unknown[] = []) {
  const [data, setData] = useState<T | null>(null);
  const [tick, setTick] = useState(0);
  useEffect(() => {
    fn().then(setData).catch((e) => toast.error(msg(e)));
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [...deps, tick]);
  return [data, () => setTick((t) => t + 1)] as const;
}

const Card = ({ title, children }: { title: string; children: ReactNode }) => <section className="card settings-section"><h2>{title}</h2>{children}</section>;

async function run(fn: () => Promise<any>, after?: () => void) {
  try {
    const r = await fn();
    toast.success(r?.message ?? 'Done');
    after?.();
  } catch (e) {
    toast.error(msg(e));
  }
}

function Overview() {
  const [o] = useLoad(adminApi.overview);
  if (!o) return <Spinner />;
  const stat = (label: string, v: unknown) => v === undefined ? null : <div className="status-card"><div><span className="muted small">{label}</span><b className="mono">{String(v)}</b></div></div>;
  return (
    <>
      <div className="status-row">
        {stat('Open reports', o.openReports)}
        {stat('Open copyright cases', o.openCopyright)}
        {stat('Open appeals', o.openAppeals)}
        {stat('Deletion requests', o.deletionRequests)}
        {stat('Failed deletions', o.failedDeletions)}
        {stat('Data exports', o.exportRequests)}
        {stat('Open incidents', o.openIncidents)}
      </div>
      {o.legal && (
        <Card title="Legal documents">
          <ul className="list compact">{o.legal.map((d: LegalDocMeta) => <li key={d.slug} className="list-row"><span>{d.title}</span><span className="muted small">v{d.version} · {d.reviewStatus === 'approved_by_counsel' ? 'approved by counsel' : 'legal review required'}</span></li>)}</ul>
        </Card>
      )}
    </>
  );
}

function Reports() {
  const [status, setStatus] = useState('');
  const [list, reload] = useLoad(() => adminApi.reports(status || undefined), [status]);
  const [openId, setOpenId] = useState<string | null>(null);
  return (
    <Card title="Reports">
      <div className="btn-row" style={{ justifyContent: 'flex-start' }}>
        <select value={status} onChange={(e) => setStatus(e.target.value)} style={{ width: 'auto' }}>
          <option value="">All statuses</option>
          {['open', 'in_review', 'info_requested', 'actioned', 'dismissed', 'closed'].map((s) => <option key={s}>{s}</option>)}
        </select>
      </div>
      {!list ? <Spinner /> : list.length === 0 ? <p className="muted">No reports.</p> : (
        <ul className="list">
          {list.map((r: any) => (
            <li key={r.id} className="list-col">
              <button className="linklike" onClick={() => setOpenId(openId === r.id ? null : r.id)}><b>{r.id}</b> · {r.category} · {r.target.type} {r.target.id?.slice(0, 8) ?? ''}</button>
              <span className="muted small"><span className="tag">{r.status}</span> {when(r.createdAt)}{r.hasCounterNotice ? ' · counter-notice' : ''}</span>
              {openId === r.id && <ReportDetail id={r.id} onChange={reload} />}
            </li>
          ))}
        </ul>
      )}
    </Card>
  );
}

function ReportDetail({ id, onChange }: { id: string; onChange: () => void }) {
  const [r, reload] = useLoad(() => adminApi.report(id), [id]);
  const [note, setNote] = useState('');
  const [question, setQuestion] = useState('');
  const [reason, setReason] = useState('');
  const [days, setDays] = useState(7);
  if (!r) return <Spinner />;
  const refresh = () => (reload(), onChange());
  const target = r.target;
  return (
    <div className="report-detail">
      <p>{r.explanation}</p>
      <p className="muted small">Reporter: {r.reporter ? `@${r.reporter.username}` : 'anonymous'}{r.reporterContact ? ` · ${r.reporterContact}` : ''} · Content owner: {r.contentOwner ? `@${r.contentOwner.username}` : '—'}</p>
      {target.type === 'project' && target.id && <p><Link to={`/forge/${target.id}`} target="_blank">Open reported creation</Link> (access is audit-logged)</p>}
      {r.copyright && (
        <div className="publish-summary">
          <b>Copyright notice</b>
          <ul>
            <li>Claimant: {r.copyright.claimantName} ({r.copyright.claimantContact})</li>
            <li>Original work: {r.copyright.originalWork}</li>
            <li>Material: {r.copyright.infringingMaterial}</li>
            <li>Signed: {r.copyright.signature}</li>
          </ul>
          {r.copyright.counterNotice && (
            <>
              <b>Counter-notice ({r.copyright.counterNotice.status})</b>
              <p>{r.copyright.counterNotice.statement}</p>
              <p className="muted small">{r.copyright.counterNotice.contact} · signed {r.copyright.counterNotice.signature}</p>
              <div className="btn-row" style={{ justifyContent: 'flex-start' }}>
                {['under_review', 'accepted', 'rejected'].map((s) => <Button key={s} variant="ghost" onClick={() => run(() => adminApi.counterNoticeStatus(id, s), refresh)}>{s.replace('_', ' ')}</Button>)}
              </div>
            </>
          )}
          <p className="muted small">Statutory steps and deadlines are not automated — follow the jurisdiction procedure configured by counsel.</p>
        </div>
      )}
      {r.moderatorNotes.length > 0 && <ul className="list compact">{r.moderatorNotes.map((n: any, i: number) => <li key={i} className="list-row"><span>{n.note}</span><span className="muted small">{when(n.at)}</span></li>)}</ul>}
      {r.infoRequests.map((q: any, i: number) => <p key={i} className="small">Q: {q.question} — {q.answer ? `A: ${q.answer}` : <i>awaiting answer</i>}</p>)}
      <div className="inline-form"><input placeholder="Internal note" value={note} onChange={(e) => setNote(e.target.value)} /><Button onClick={() => run(() => adminApi.note(id, note), () => (setNote(''), refresh()))}>Add note</Button></div>
      {r.reporter && <div className="inline-form"><input placeholder="Ask the reporter for more information" value={question} onChange={(e) => setQuestion(e.target.value)} /><Button onClick={() => run(() => adminApi.requestInfo(id, question), () => (setQuestion(''), refresh()))}>Request info</Button></div>}
      <fieldset className="fieldset">
        <legend>Decision</legend>
        <input placeholder="Reason (shown to the affected user)" value={reason} onChange={(e) => setReason(e.target.value)} />
        <div className="btn-row" style={{ justifyContent: 'flex-start' }}>
          {target.type === 'project' && <>
            <Button onClick={() => run(() => adminApi.act({ reportId: id, target, action: 'hide_content', reason }), refresh)}>Hide temporarily</Button>
            <Button variant="danger" onClick={() => run(() => adminApi.act({ reportId: id, target, action: 'remove_content', reason }), refresh)}>Remove</Button>
          </>}
          {r.contentOwner && <>
            <input type="number" min={1} max={3650} value={days} onChange={(e) => setDays(Number(e.target.value))} style={{ width: 80 }} aria-label="Restriction days" />
            <Button onClick={() => run(() => adminApi.act({ reportId: id, target: { type: 'user', id: r.contentOwner.id }, action: 'restrict_account', reason, restrictDays: days }), refresh)}>Restrict account</Button>
          </>}
          <Button variant="ghost" onClick={() => run(() => adminApi.act({ reportId: id, target, action: 'no_action', reason: reason || 'No violation found' }), refresh)}>No action</Button>
          <Button variant="ghost" onClick={() => run(() => adminApi.resolve(id, 'closed', reason || 'Closed'), refresh)}>Close</Button>
        </div>
      </fieldset>
    </div>
  );
}

function Appeals() {
  const [list, reload] = useLoad(adminApi.appeals);
  const [text, setText] = useState<Record<string, string>>({});
  if (!list) return <Spinner />;
  return (
    <Card title="Appeals">
      {list.length === 0 ? <p className="muted">No appeals.</p> : (
        <ul className="list">
          {list.map((a: any) => (
            <li key={a.id} className="list-col">
              <b>@{a.user?.username}</b> appeals <i>{a.action?.action?.replace(/_/g, ' ')}</i> ({a.action?.reason}) <span className="tag">{a.status}</span>
              <p>{a.statement}</p>
              {a.status === 'open' ? (
                <div className="inline-form">
                  <input placeholder="Decision explanation" value={text[a.id] ?? ''} onChange={(e) => setText({ ...text, [a.id]: e.target.value })} />
                  <Button onClick={() => run(() => adminApi.decideAppeal(a.id, 'upheld', text[a.id] ?? ''), reload)}>Uphold</Button>
                  <Button variant="primary" onClick={() => run(() => adminApi.decideAppeal(a.id, 'overturned', text[a.id] ?? ''), reload)}>Overturn</Button>
                </div>
              ) : <p className="muted small">{a.decision}</p>}
            </li>
          ))}
        </ul>
      )}
    </Card>
  );
}

function Legal() {
  const [docs] = useLoad(legalApi.index);
  const [slug, setSlug] = useState('terms');
  const [versions, reload] = useLoad(() => adminApi.legalVersions(slug), [slug]);
  const [draft, setDraft] = useState({ version: '', body: '', changeNote: '' });
  const [date, setDate] = useState('');
  const [counsel, setCounsel] = useState('');
  const current = versions?.find((v: LegalVersion) => v.status === 'current');
  return (
    <Card title="Legal documents">
      <p className="review-banner">Drafts stay marked “legal review required” until you record counsel's approval for a specific version.</p>
      <select value={slug} onChange={(e) => setSlug(e.target.value)}>{docs?.map((d) => <option key={d.slug} value={d.slug}>{d.title}</option>)}</select>
      {!versions ? <Spinner /> : (
        <ul className="list">
          {versions.map((v: LegalVersion) => (
            <li key={v.id} className="list-col">
              <span><b>{v.version}</b> <span className="tag">{v.status}</span> <span className="tag">{v.reviewStatus.replace(/_/g, ' ')}</span> <span className="muted small">{v.changeNote} · {when(v.createdAt)}</span></span>
              <div className="inline-form">
                {v.status === 'draft' && <><input type="date" value={date} onChange={(e) => setDate(e.target.value)} aria-label="Effective date" /><Button onClick={() => run(() => adminApi.publish(slug, v.id, date), reload)} disabled={!date}>Publish as current</Button></>}
                {v.reviewStatus !== 'approved_by_counsel' && <><input placeholder="Counsel reference (name, date, memo id)" value={counsel} onChange={(e) => setCounsel(e.target.value)} /><Button variant="ghost" onClick={() => confirm('Record that a qualified lawyer approved this exact version?') && run(() => adminApi.approve(slug, v.id, counsel), reload)}>Record counsel approval</Button></>}
              </div>
            </li>
          ))}
        </ul>
      )}
      <h3>New draft version</h3>
      <div className="form">
        <div className="form-row">
          <label className="field-v"><span>Version</span><input value={draft.version} onChange={(e) => setDraft({ ...draft, version: e.target.value })} placeholder="0.2.0" /></label>
          <label className="field-v"><span>Change note</span><input value={draft.changeNote} onChange={(e) => setDraft({ ...draft, changeNote: e.target.value })} /></label>
        </div>
        <textarea rows={14} className="mono" value={draft.body} onChange={(e) => setDraft({ ...draft, body: e.target.value })} placeholder="Markdown body" />
        <div className="btn-row">
          <Button variant="ghost" onClick={() => current && setDraft({ ...draft, body: current.body })}>Start from current text</Button>
          <Button variant="primary" onClick={() => run(() => adminApi.createDraft(slug, draft), () => (setDraft({ version: '', body: '', changeNote: '' }), reload()))}>Save draft</Button>
        </div>
      </div>
    </Card>
  );
}

function PrivacyRequests() {
  const [d, reload] = useLoad(adminApi.privacyRequests);
  if (!d) return <Spinner />;
  return (
    <>
      <Card title="Account deletion requests">
        {d.deletions.length === 0 ? <p className="muted">None.</p> : (
          <ul className="list">
            {d.deletions.map((x: any) => (
              <li key={x.id} className="list-col">
                <span><b>{x.id.slice(0, 8)}</b> <span className="tag">{x.status}</span> <span className="muted small">{when(x.createdAt)} · backups expire after {when(x.backupPurgeAfter)}</span></span>
                <span className="muted small">{x.steps.map((s: any) => `${s.step}: ${s.status}`).join(' · ')}</span>
                {x.status === 'failed' && <Button onClick={() => run(() => adminApi.retryDeletion(x.id), reload)}>Retry</Button>}
              </li>
            ))}
          </ul>
        )}
      </Card>
      <Card title="Data export requests">
        <ul className="list compact">{d.exports.map((x: any) => <li key={x.id} className="list-row"><span>{x.userId.slice(0, 8)} · {Math.round(x.byteSize / 1024)} KB</span><span className="muted small">{when(x.createdAt)} · {x.status}</span></li>)}</ul>
      </Card>
    </>
  );
}

function Consents() {
  const [list] = useLoad(adminApi.consents);
  if (!list) return <Spinner />;
  return (
    <Card title="Consent records">
      <div className="table-wrap">
        <table className="doc-table">
          <thead><tr><th>When</th><th>Subject</th><th>Choices</th><th>Policy</th><th>Source</th></tr></thead>
          <tbody>{list.map((c: any) => <tr key={c.id}><td>{when(c.createdAt)}</td><td>{c.subjectType} {c.subjectId.slice(0, 8)}</td><td>{Object.entries(c.choices).filter(([k]) => k !== 'essential').map(([k, v]) => `${k}:${v ? 'on' : 'off'}`).join(' ')}</td><td>{c.policyVersion}</td><td>{c.source}</td></tr>)}</tbody>
        </table>
      </div>
    </Card>
  );
}

const PHASES = ['detection', 'containment', 'investigation', 'recovery', 'user_notification', 'regulatory_notification', 'documentation', 'prevention', 'closed'];

function Incidents() {
  const [list, reload] = useLoad(adminApi.incidents);
  const [f, setF] = useState({ title: '', severity: 'medium', summary: '', affectedData: '' });
  const [step, setStep] = useState<Record<string, { phase: string; note: string }>>({});
  return (
    <>
      <Card title="Open an incident">
        <p className="muted small">Follow docs/INCIDENT_RESPONSE.md. User and regulator notification duties depend on jurisdiction and must be confirmed with counsel.</p>
        <div className="form">
          <div className="form-row">
            <input placeholder="Title" value={f.title} onChange={(e) => setF({ ...f, title: e.target.value })} />
            <select value={f.severity} onChange={(e) => setF({ ...f, severity: e.target.value })}>{['low', 'medium', 'high', 'critical'].map((s) => <option key={s}>{s}</option>)}</select>
          </div>
          <textarea placeholder="Summary" value={f.summary} onChange={(e) => setF({ ...f, summary: e.target.value })} />
          <input placeholder="Affected data (if known)" value={f.affectedData} onChange={(e) => setF({ ...f, affectedData: e.target.value })} />
          <div className="btn-row"><Button variant="primary" onClick={() => run(() => adminApi.createIncident(f), reload)}>Open incident</Button></div>
        </div>
      </Card>
      <Card title="Incident log">
        {!list ? <Spinner /> : list.length === 0 ? <p className="muted">No incidents recorded.</p> : (
          <ul className="list">
            {list.map((i: any) => (
              <li key={i.id} className="list-col">
                <span><b>{i.id}</b> {i.title} <span className="tag">{i.severity}</span> <span className="tag">{i.phase}</span> {i.usersNotified && <span className="tag">users notified</span>} {i.regulatorNotified && <span className="tag">regulator notified</span>}</span>
                <span className="muted small">{i.timeline.map((t: any) => `${t.phase}: ${t.note}`).join(' → ')}</span>
                <div className="inline-form">
                  <select value={step[i.id]?.phase ?? i.phase} onChange={(e) => setStep({ ...step, [i.id]: { note: step[i.id]?.note ?? '', phase: e.target.value } })}>{PHASES.map((p) => <option key={p}>{p}</option>)}</select>
                  <input placeholder="What was done" value={step[i.id]?.note ?? ''} onChange={(e) => setStep({ ...step, [i.id]: { phase: step[i.id]?.phase ?? i.phase, note: e.target.value } })} />
                  <Button onClick={() => run(() => adminApi.advanceIncident(i.id, { ...step[i.id], usersNotified: step[i.id]?.phase === 'user_notification' || undefined, regulatorNotified: step[i.id]?.phase === 'regulatory_notification' || undefined }), reload)}>Record</Button>
                </div>
              </li>
            ))}
          </ul>
        )}
      </Card>
    </>
  );
}

function Assets() {
  const [list] = useLoad(adminApi.assetUploads);
  return (
    <Card title="Asset uploads">
      <p className="muted small">Parts uploaded through the Workshop (admin-only). Manage them in the <Link to="/workshop">Workshop</Link>.</p>
      {!list ? <Spinner /> : list.length === 0 ? <p className="muted">No uploaded parts — the library comes from the production pipeline.</p> : (
        <ul className="list compact">{list.map((a: any) => <li key={a.id} className="list-row"><span>{a.name} ({a.category})</span><span className="muted small">{when(a.updatedAt)}</span></li>)}</ul>
      )}
    </Card>
  );
}

function Roles() {
  const [f, setF] = useState({ username: '', role: 'moderator' });
  return (
    <Card title="Roles">
      <p className="muted small">Every staff member uses their own account — never share an admin login. Role changes are audit-logged.</p>
      <div className="inline-form">
        <input placeholder="username" value={f.username} onChange={(e) => setF({ ...f, username: e.target.value })} />
        <select value={f.role} onChange={(e) => setF({ ...f, role: e.target.value })}>{['user', 'moderator', 'admin'].map((r) => <option key={r}>{r}</option>)}</select>
        <Button variant="primary" onClick={() => run(() => adminApi.setRole(f.username, f.role))}>Set role</Button>
      </div>
    </Card>
  );
}

function Audit() {
  const [list] = useLoad(adminApi.auditLog);
  if (!list) return <Spinner />;
  return (
    <Card title="Audit log">
      <div className="table-wrap">
        <table className="doc-table">
          <thead><tr><th>When</th><th>Actor</th><th>Action</th><th>Target</th><th>Detail</th></tr></thead>
          <tbody>{list.map((e: any) => <tr key={e.id}><td>{when(e.createdAt)}</td><td>{e.actorRole} {e.actorId.slice(0, 8)}</td><td>{e.action}</td><td className="mono small">{e.target}</td><td>{e.detail}</td></tr>)}</tbody>
        </table>
      </div>
    </Card>
  );
}
