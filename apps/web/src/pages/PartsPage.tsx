import { useEffect, useMemo, useState } from 'react';
import { useNavigate, useSearchParams } from 'react-router-dom';
import { Hammer, PackageOpen, Search, X } from 'lucide-react';
import {
  CATEGORY_INFO,
  MATERIAL_PRESET_DEFS,
  PART_CATEGORIES,
  materialFromPreset,
  type AssetRecord,
  type PartCategory,
  type PartInstance,
} from '@monsterforge/shared';
import { useCatalog } from '../editor/catalog';
import { useEditor } from '../editor/store';
import { AssetThumb } from '../editor/PartLibrary';
import { Showcase } from '../three/Showcase';
import { Button, CATEGORY_ICONS, EmptyState, IconButton, Spinner } from '../components/ui';

export function PartsPage() {
  const { assets, status, load } = useCatalog();
  const [params, setParams] = useSearchParams();
  const [q, setQ] = useState('');
  const [open, setOpen] = useState<AssetRecord | null>(null);
  const category = (params.get('category') as PartCategory | null) ?? null;

  useEffect(() => {
    load();
  }, [load]);

  const list = useMemo(() => {
    const n = q.trim().toLowerCase();
    return assets.filter(
      (a) =>
        (!category || a.category === category) &&
        (!n || `${a.name} ${a.tags.join(' ')} ${a.description}`.toLowerCase().includes(n)),
    );
  }, [assets, category, q]);

  return (
    <div className="page">
      <header className="page-head">
        <div>
          <span className="eyebrow">Catalog</span>
          <h1>Parts</h1>
          <p className="muted">Every piece snaps to sockets on bodies and heads. Click a part to inspect it in 3D.</p>
        </div>
        <label className="search search--wide">
          <Search size={15} />
          <input value={q} onChange={(e) => setQ(e.target.value)} placeholder="Search by name or tag" />
        </label>
      </header>

      <nav className="cat-tabs cat-tabs--page" aria-label="Categories">
        <button className={!category ? 'is-active' : ''} onClick={() => setParams({})}>
          All
        </button>
        {PART_CATEGORIES.map((c) => {
          const Icon = CATEGORY_ICONS[c];
          return (
            <button key={c} className={category === c ? 'is-active' : ''} onClick={() => setParams({ category: c })}>
              <Icon size={14} /> {CATEGORY_INFO[c].label}
            </button>
          );
        })}
      </nav>

      {status === 'loading' && (
        <div className="center-fill tall">
          <Spinner />
        </div>
      )}
      {status === 'ready' && !list.length && (
        <EmptyState icon={PackageOpen} title="Nothing on this shelf yet">
          New parts appear here as soon as they are added in the Workshop.
        </EmptyState>
      )}
      <div className="catalog-grid">
        {list.map((a) => (
          <button key={a.id} className="catalog-card" onClick={() => setOpen(a)}>
            <span className="catalog-card__thumb">
              <AssetThumb asset={a} />
            </span>
            <span className="catalog-card__body">
              <b>{a.name}</b>
              <span className="muted small">{CATEGORY_INFO[a.category].label}</span>
            </span>
            <span className="tag-row">
              {a.tags.slice(0, 3).map((t) => (
                <span key={t} className="tag">
                  {t}
                </span>
              ))}
            </span>
          </button>
        ))}
      </div>

      {open && <PartDetail asset={open} onClose={() => setOpen(null)} />}
    </div>
  );
}

function PartDetail({ asset, onClose }: { asset: AssetRecord; onClose: () => void }) {
  const navigate = useNavigate();
  const byId = useCatalog((s) => s.byId);
  const parts = useMemo<PartInstance[]>(
    () => [
      {
        uid: 'preview',
        assetId: asset.id,
        name: asset.name,
        parentUid: null,
        socket: null,
        mirrorOf: null,
        transform: { position: [0, 0, 0], rotation: [0, 0, 0], scale: [1, 1, 1] },
        material: materialFromPreset(asset.defaultMaterial, asset.defaultColor),
        visible: true,
      },
    ],
    [asset],
  );
  const size = asset.stats?.bounds ?? [1, 1, 1];
  const radius = Math.max(...size) / 2;

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => e.key === 'Escape' && onClose();
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [onClose]);

  const use = () => {
    const ed = useEditor.getState();
    ed.addPart(asset);
    navigate(ed.projectId ? `/forge/${ed.projectId}` : '/forge');
  };

  return (
    <div className="drawer-backdrop" onMouseDown={(e) => e.target === e.currentTarget && onClose()}>
      <aside className="drawer" role="dialog" aria-label={asset.name}>
        <header className="drawer__head">
          <div>
            <span className="eyebrow">{CATEGORY_INFO[asset.category].label}</span>
            <h2>{asset.name}</h2>
          </div>
          <IconButton icon={X} label="Close" onClick={onClose} />
        </header>
        <div className="drawer__stage">
          <Showcase parts={parts} assets={byId} centered target={[0, size[1] / 2, 0]} distance={Math.max(radius * 5.2, 0.9)} />
        </div>
        <div className="drawer__body">
          <p>{asset.description || 'No description yet.'}</p>
          <dl className="spec">
            <div>
              <dt>Default material</dt>
              <dd>{MATERIAL_PRESET_DEFS[asset.defaultMaterial].label}</dd>
            </div>
            <div>
              <dt>Sockets</dt>
              <dd>{asset.sockets.length ? asset.sockets.map((s) => s.name).join(', ') : 'none (leaf part)'}</dd>
            </div>
            <div>
              <dt>Triangles</dt>
              <dd className="mono">{asset.stats?.triangles.toLocaleString() ?? '—'}</dd>
            </div>
            <div>
              <dt>Mirrorable</dt>
              <dd>{asset.mirrorable ? 'Yes' : 'No'}</dd>
            </div>
            <div>
              <dt>Source</dt>
              <dd>{asset.source === 'demo' ? 'Temporary demo asset' : asset.author}</dd>
            </div>
          </dl>
          <Button variant="primary" icon={Hammer} onClick={use}>
            Use in the Forge
          </Button>
        </div>
      </aside>
    </div>
  );
}
