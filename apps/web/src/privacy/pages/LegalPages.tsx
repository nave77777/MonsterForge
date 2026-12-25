import { useEffect, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import { AlertTriangle, FileText } from 'lucide-react';
import { legalApi, type LegalDocMeta, type LegalVersion } from '../services/api';
import { Markdown } from '../components/Markdown';
import { EmptyState, Spinner } from '../../components/ui';

const REVIEW = 'PRE-LAUNCH LEGAL REVIEW REQUIRED — NOT APPROVED FOR PUBLICATION';

export function LegalCenterPage() {
  const [docs, setDocs] = useState<LegalDocMeta[] | null>(null);
  useEffect(() => {
    legalApi.index().then(setDocs).catch(() => setDocs([]));
  }, []);
  return (
    <div className="page">
      <header className="page-head">
        <div>
          <span className="eyebrow">Legal Center</span>
          <h1>Policies</h1>
          <p className="muted">Every document shows its version and effective date. Earlier versions stay available.</p>
        </div>
      </header>
      {docs?.some((d) => d.reviewStatus === 'legal_review_required') && (
        <div className="review-banner" role="note"><AlertTriangle size={18} /> {REVIEW}. These are drafts awaiting review by a qualified lawyer.</div>
      )}
      {!docs ? <Spinner /> : (
        <div className="legal-grid">
          {docs.map((d) => (
            <Link key={d.slug} to={`/legal/${d.slug}`} className="card legal-card">
              <FileText size={20} />
              <b>{d.title}</b>
              <span className="muted small">Version {d.version ?? '—'} · {d.effectiveDate ? `effective ${d.effectiveDate.slice(0, 10)}` : 'effective date not set'}</span>
              {d.reviewStatus === 'legal_review_required' && <span className="tag tag--demo">draft · legal review required</span>}
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}

export function LegalDocPage() {
  const { slug = '', versionId } = useParams();
  const [doc, setDoc] = useState<(LegalVersion & { title?: string; banner?: string | null }) | null>(null);
  const [history, setHistory] = useState<Omit<LegalVersion, 'body'>[]>([]);
  const [error, setError] = useState(false);

  useEffect(() => {
    setDoc(null);
    setError(false);
    (versionId ? legalApi.version(slug, versionId) : legalApi.current(slug)).then(setDoc).catch(() => setError(true));
    legalApi.history(slug).then(setHistory).catch(() => setHistory([]));
  }, [slug, versionId]);

  if (error) return <div className="page"><EmptyState icon={FileText} title="Document not found" action={<Link className="btn btn--primary" to="/legal">All policies</Link>} /></div>;
  if (!doc) return <div className="page"><Spinner /></div>;

  return (
    <div className="page legal-doc">
      <p className="muted small"><Link to="/legal">Legal Center</Link> / {doc.title ?? slug}</p>
      {doc.reviewStatus === 'legal_review_required' && <div className="review-banner" role="note"><AlertTriangle size={18} /> {REVIEW}</div>}
      <div className="doc-meta">
        <span>Version <b>{doc.version}</b></span>
        <span>{doc.effectiveDate ? `Effective ${doc.effectiveDate.slice(0, 10)}` : 'Effective date: [TO BE SET]'}</span>
        <span>{doc.status === 'current' ? 'Current version' : `Archived version${doc.publishedAt ? ` (published ${doc.publishedAt.slice(0, 10)})` : ''}`}</span>
      </div>
      <article className="card">
        <Markdown source={doc.body} />
      </article>
      {history.length > 1 && (
        <aside className="card">
          <h3>Version history</h3>
          <ul className="list compact">
            {history.map((h) => (
              <li key={h.id} className="list-row">
                <Link to={h.status === 'current' ? `/legal/${slug}` : `/legal/${slug}/v/${h.id}`}>{h.version}</Link>
                <span className="muted small">{h.status} · {h.effectiveDate?.slice(0, 10) ?? 'no effective date'} · {h.changeNote}</span>
              </li>
            ))}
          </ul>
        </aside>
      )}
    </div>
  );
}
