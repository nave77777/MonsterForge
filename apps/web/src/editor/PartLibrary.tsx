import { useMemo, useState } from 'react';
import { Search, Target, X, PackageOpen, RefreshCw } from 'lucide-react';
import { CATEGORY_INFO, PART_CATEGORIES, type AssetRecord, type PartCategory } from '@monsterforge/shared';
import { useCatalog } from './catalog';
import { useEditor } from './store';
import { socketsOf } from './assemble';
import { Button, CATEGORY_ICONS, EmptyState, Spinner } from '../components/ui';

export function AssetThumb({ asset }: { asset: AssetRecord }) {
  const Icon = CATEGORY_ICONS[asset.category];
  return asset.previewUrl ? (
    <img src={asset.previewUrl} alt="" loading="lazy" draggable={false} />
  ) : (
    <span className="thumb-fallback">
      <Icon size={30} strokeWidth={1.4} />
    </span>
  );
}

export function PartLibrary() {
  const { assets, status, error, load, byId } = useCatalog();
  const parts = useEditor((s) => s.parts);
  const targetSocket = useEditor((s) => s.targetSocket);
  const [category, setCategory] = useState<PartCategory | 'all'>('all');
  const [q, setQ] = useState('');

  const target = useMemo(() => {
    if (!targetSocket) return null;
    const parent = parts.find((p) => p.uid === targetSocket.parentUid);
    const socket = parent ? socketsOf(parent, byId).find((s) => s.name === targetSocket.socket) : undefined;
    return parent && socket ? { parent, socket } : null;
  }, [targetSocket, parts, byId]);

  const counts = useMemo(() => {
    const c: Partial<Record<PartCategory, number>> = {};
    for (const a of assets) c[a.category] = (c[a.category] ?? 0) + 1;
    return c;
  }, [assets]);

  const visible = useMemo(() => {
    const needle = q.trim().toLowerCase();
    return assets.filter((a) => {
      if (target && !target.socket.accepts.includes(a.category)) return false;
      if (!target && category !== 'all' && a.category !== category) return false;
      if (needle && !`${a.name} ${a.tags.join(' ')} ${a.category}`.toLowerCase().includes(needle)) return false;
      return true;
    });
  }, [assets, category, q, target]);

  const hasBody = parts.some((p) => byId[p.assetId]?.category === 'body');

  return (
    <aside className="panel library" aria-label="Part library">
      <header className="panel__head">
        <h2>Parts</h2>
        <span className="muted mono">{assets.length}</span>
      </header>

      <label className="search">
        <Search size={15} />
        <input value={q} onChange={(e) => setQ(e.target.value)} placeholder="Search parts, tags…" />
        {q && (
          <button className="search__clear" onClick={() => setQ('')} aria-label="Clear search">
            <X size={14} />
          </button>
        )}
      </label>

      {target ? (
        <div className="target-banner">
          <Target size={15} />
          <span>
            Attaching to <b>{target.parent.name}</b> · <span className="mono">{target.socket.name}</span>
          </span>
          <button onClick={() => useEditor.getState().setTargetSocket(null)} aria-label="Cancel socket target">
            <X size={14} />
          </button>
        </div>
      ) : (
        <nav className="cat-tabs" aria-label="Categories">
          <button className={category === 'all' ? 'is-active' : ''} onClick={() => setCategory('all')}>
            All
          </button>
          {PART_CATEGORIES.filter((c) => counts[c]).map((c) => {
            const Icon = CATEGORY_ICONS[c];
            return (
              <button
                key={c}
                className={category === c ? 'is-active' : ''}
                onClick={() => setCategory(c)}
                title={CATEGORY_INFO[c].hint}
              >
                <Icon size={14} />
                {CATEGORY_INFO[c].label}
              </button>
            );
          })}
        </nav>
      )}

      {!hasBody && status === 'ready' && !target && (
        <p className="hint">Start with a <b>body</b> — every other part snaps onto its sockets.</p>
      )}

      <div className="library__grid">
        {status === 'loading' && (
          <div className="center-fill">
            <Spinner />
          </div>
        )}
        {status === 'error' && (
          <EmptyState icon={PackageOpen} title="Couldn't reach the part vault" action={<Button icon={RefreshCw} onClick={() => load(true)}>Retry</Button>}>
            {error}
          </EmptyState>
        )}
        {status === 'ready' && !visible.length && (
          <EmptyState icon={PackageOpen} title="No parts match">
            Try another category or search term.
          </EmptyState>
        )}
        {visible.map((a) => (
          <button
            key={a.id}
            className="part-card"
            draggable
            onDragStart={(e) => {
              e.dataTransfer.setData('application/x-monsterforge-asset', a.id);
              e.dataTransfer.effectAllowed = 'copy';
            }}
            onClick={() => useEditor.getState().addPart(a)}
            title={`${a.name} — click to add, or drag onto the creature`}
          >
            <span className="part-card__thumb">
              <AssetThumb asset={a} />
            </span>
            <span className="part-card__name">{a.name}</span>
            <span className="part-card__cat">{CATEGORY_INFO[a.category].label}</span>
          </button>
        ))}
      </div>
    </aside>
  );
}
