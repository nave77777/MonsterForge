import { useEffect, useMemo, useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { ArrowRight, Hammer, Printer, Puzzle, Palette, Box } from 'lucide-react';
import { CATEGORY_INFO, PART_CATEGORIES, type ProjectSummary } from '@monsterforge/shared';
import { useCatalog } from '../editor/catalog';
import { useEditor } from '../editor/store';
import { TEMPLATES, assembleTemplate } from '../editor/templates';
import { Showcase } from '../three/Showcase';
import { api } from '../api/client';
import { useAuth } from '../privacy';
import { CATEGORY_ICONS, Spinner, timeAgo } from '../components/ui';

const STEPS = [
  { icon: Puzzle, title: 'Assemble', text: 'Snap bodies, heads, limbs, wings and tails onto sockets. Paired limbs mirror automatically.' },
  { icon: Palette, title: 'Shape & paint', text: 'Move, rotate and scale every part. Pick flesh, chitin, bone, metal or glow materials.' },
  { icon: Printer, title: 'Validate', text: 'The print check merges the creature and reports size, shells and open edges in millimetres.' },
  { icon: Box, title: 'Export', text: 'STL for your printer, GLB for game engines and AR, OBJ for everything else.' },
];

export function HomePage() {
  const { status, byId, assets, load } = useCatalog();
  const [specimen, setSpecimen] = useState(TEMPLATES[0].id);
  const [recent, setRecent] = useState<ProjectSummary[] | null>(null);
  const navigate = useNavigate();

  const signedIn = !!useAuth((s) => s.user);
  useEffect(() => {
    load();
  }, [load]);
  useEffect(() => {
    if (!signedIn) return setRecent([]);
    api.projects().then((p) => setRecent(p.slice(0, 4))).catch(() => setRecent([]));
  }, [signedIn]);

  const template = TEMPLATES.find((t) => t.id === specimen)!;
  const doc = useMemo(() => (status === 'ready' ? assembleTemplate(template, byId) : null), [status, template, byId]);

  const counts = useMemo(() => {
    const c: Record<string, number> = {};
    for (const a of assets) c[a.category] = (c[a.category] ?? 0) + 1;
    return c;
  }, [assets]);

  const remix = () => {
    if (!doc) return;
    useEditor.getState().load({ id: null, name: template.name, document: doc });
    useEditor.setState({ dirty: true });
    navigate('/forge');
  };

  return (
    <div className="home">
      <section className="hero">
        <div className="hero__copy">
          <span className="eyebrow">Creature workshop · 3D</span>
          <h1>
            Forge monsters
            <br />
            <span className="ember">part by part.</span>
          </h1>
          <p className="lede">
            Combine sculpted bodies, skulls, limbs, wings and tails into original creatures — then export them for the
            tabletop, the printer or your game engine.
          </p>
          <div className="hero__actions">
            <Link to="/forge" className="btn btn--primary btn--lg">
              <Hammer size={18} />
              <span>Start forging</span>
            </Link>
            <button className="btn btn--secondary btn--lg" onClick={remix} disabled={!doc}>
              <span>Remix the {template.name}</span>
              <ArrowRight size={16} />
            </button>
          </div>
          <dl className="hero__stats">
            <div>
              <dt>Parts in the vault</dt>
              <dd className="mono">{status === 'ready' ? assets.length : '—'}</dd>
            </div>
            <div>
              <dt>Categories</dt>
              <dd className="mono">{Object.keys(counts).length || '—'}</dd>
            </div>
            <div>
              <dt>Export formats</dt>
              <dd className="mono">3</dd>
            </div>
          </dl>
        </div>

        <div className="hero__stage">
          <div className="specimen-plate">
            <span className="mono">SPECIMEN</span>
            <b>{template.name}</b>
          </div>
          {doc ? (
            <Showcase key={specimen} parts={doc.parts} assets={byId} target={[0, 1.45, 0]} distance={7.6} />
          ) : (
            <div className="center-fill">
              <Spinner />
            </div>
          )}
          <div className="specimen-tabs" role="tablist" aria-label="Example creatures">
            {TEMPLATES.map((t, i) => (
              <button
                key={t.id}
                role="tab"
                aria-selected={t.id === specimen}
                className={t.id === specimen ? 'is-active' : ''}
                onClick={() => setSpecimen(t.id)}
              >
                <span className="mono">0{i + 1}</span> {t.name}
              </button>
            ))}
          </div>
        </div>
      </section>

      <section className="bench">
        <header className="section-head">
          <span className="eyebrow">The process</span>
          <h2>From loose parts to a printable miniature</h2>
        </header>
        <ol className="steps">
          {STEPS.map((s, i) => (
            <li key={s.title} className="step">
              <span className="step__num mono">{String(i + 1).padStart(2, '0')}</span>
              <s.icon size={22} className="step__icon" />
              <h3>{s.title}</h3>
              <p>{s.text}</p>
            </li>
          ))}
        </ol>
      </section>

      <section className="shelf">
        <header className="section-head section-head--row">
          <div>
            <span className="eyebrow">Part shelves</span>
            <h2>Every slot on the creature</h2>
          </div>
          <Link to="/parts" className="link-arrow">
            Browse all parts <ArrowRight size={15} />
          </Link>
        </header>
        <div className="shelf__grid">
          {PART_CATEGORIES.map((c) => {
            const Icon = CATEGORY_ICONS[c];
            return (
              <Link key={c} to={`/parts?category=${c}`} className="shelf__item">
                <Icon size={20} />
                <b>{CATEGORY_INFO[c].label}</b>
                <span className="muted small">{CATEGORY_INFO[c].hint}</span>
                <span className="shelf__count mono">{counts[c] ?? 0}</span>
              </Link>
            );
          })}
        </div>
      </section>

      {recent && recent.length > 0 && (
        <section className="recent">
          <header className="section-head section-head--row">
            <div>
              <span className="eyebrow">Your vault</span>
              <h2>Recently forged</h2>
            </div>
            <Link to="/vault" className="link-arrow">
              All monsters <ArrowRight size={15} />
            </Link>
          </header>
          <div className="project-grid">
            {recent.map((p) => (
              <Link key={p.id} to={`/forge/${p.id}`} className="project-card">
                <span className="project-card__thumb">{p.thumbnailUrl && <img src={p.thumbnailUrl} alt="" />}</span>
                <b>{p.name}</b>
                <span className="muted small">
                  {p.partCount} parts · {timeAgo(p.updatedAt)}
                </span>
              </Link>
            ))}
          </div>
        </section>
      )}
    </div>
  );
}
