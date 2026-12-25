import { useEffect, useState } from 'react';
import {
  Copy,
  Eye,
  EyeOff,
  FlipHorizontal2,
  Link2Off,
  MousePointerClick,
  RotateCcw,
  Trash2,
  ChevronRight,
  Layers,
} from 'lucide-react';
import {
  CATEGORY_INFO,
  MATERIAL_PRESETS,
  MATERIAL_PRESET_DEFS,
  materialFromPreset,
  type PartInstance,
  type Transform,
  type Vec3,
} from '@monsterforge/shared';
import { useEditor } from './store';
import { useCatalog } from './catalog';
import { DEG2RAD, RAD2DEG } from './transforms';
import { Button, CATEGORY_ICONS, EmptyState, IconButton } from '../components/ui';

/* ----------------------------- number field ---------------------------- */

function NumberField({
  value,
  onCommit,
  step = 0.01,
  label,
  axis,
}: {
  value: number;
  onCommit: (v: number) => void;
  step?: number;
  label: string;
  axis: 'x' | 'y' | 'z';
}) {
  const [text, setText] = useState(fmt(value));
  useEffect(() => setText(fmt(value)), [value]);
  const commit = () => {
    const v = Number(text);
    if (Number.isFinite(v) && v !== value) onCommit(v);
    else setText(fmt(value));
  };
  return (
    <label className={`num num--${axis}`}>
      <span aria-hidden>{axis.toUpperCase()}</span>
      <input
        aria-label={`${label} ${axis}`}
        inputMode="decimal"
        value={text}
        onChange={(e) => setText(e.target.value)}
        onBlur={commit}
        onKeyDown={(e) => {
          if (e.key === 'Enter') (e.target as HTMLInputElement).blur();
          if (e.key === 'ArrowUp' || e.key === 'ArrowDown') {
            e.preventDefault();
            const d = (e.key === 'ArrowUp' ? 1 : -1) * step * (e.shiftKey ? 10 : 1);
            onCommit(round(value + d));
          }
        }}
      />
    </label>
  );
}

const round = (v: number) => Math.round(v * 1000) / 1000;
const fmt = (v: number) => String(round(v));

function Vec3Row({
  label,
  value,
  step,
  onChange,
}: {
  label: string;
  value: Vec3;
  step?: number;
  onChange: (v: Vec3) => void;
}) {
  return (
    <div className="field">
      <span className="field__label">{label}</span>
      <div className="vec3">
        {(['x', 'y', 'z'] as const).map((axis, i) => (
          <NumberField
            key={axis}
            axis={axis}
            label={label}
            step={step}
            value={value[i]}
            onCommit={(v) => {
              const next = [...value] as Vec3;
              next[i] = v;
              onChange(next);
            }}
          />
        ))}
      </div>
    </div>
  );
}

/* ------------------------------- inspector ----------------------------- */

export function Inspector() {
  const selected = useEditor((s) => s.selected);
  const parts = useEditor((s) => s.parts);
  const part = parts.find((p) => p.uid === selected);
  const asset = useCatalog((s) => (part ? s.byId[part.assetId] : undefined));

  if (!part) {
    return (
      <section className="inspector">
        <EmptyState icon={MousePointerClick} title="Nothing selected">
          Click a part in the viewport or the outliner to shape it. <kbd>W</kbd> <kbd>E</kbd> <kbd>R</kbd> switch move,
          rotate and scale.
        </EmptyState>
      </section>
    );
  }

  const ed = useEditor.getState();
  const twin = parts.find((p) => p.mirrorOf === part.uid);
  const t = part.transform;
  const setT = (patch: Partial<Transform>) => ed.setTransform(part.uid, { ...t, ...patch }, { commit: true });
  const uniform = Math.abs(t.scale[0] - t.scale[1]) < 1e-6 && Math.abs(t.scale[1] - t.scale[2]) < 1e-6;
  const Icon = asset ? CATEGORY_ICONS[asset.category] : Layers;

  return (
    <section className="inspector">
      <div className="inspector__title">
        <span className="inspector__icon">
          <Icon size={18} />
        </span>
        <div>
          <input
            className="inline-input"
            value={part.name}
            onChange={(e) => ed.rename(part.uid, e.target.value)}
            aria-label="Part name"
          />
          <div className="muted small">
            {asset ? CATEGORY_INFO[asset.category].label.replace(/s$/, '') : 'Missing asset'}
            {part.socket && (
              <>
                {' · '}
                <span className="mono">{part.socket}</span>
              </>
            )}
            {twin && ' · mirrored'}
          </div>
        </div>
      </div>

      <div className="section">
        <h3>Transform</h3>
        <Vec3Row label="Position" value={t.position} step={0.01} onChange={(position) => setT({ position })} />
        <Vec3Row
          label="Rotation °"
          step={1}
          value={t.rotation.map((r) => round(r * RAD2DEG)) as Vec3}
          onChange={(deg) => setT({ rotation: deg.map((d) => d * DEG2RAD) as Vec3 })}
        />
        <Vec3Row label="Scale" value={t.scale} step={0.05} onChange={(scale) => setT({ scale })} />
        <div className="field">
          <span className="field__label">Uniform</span>
          <input
            type="range"
            min={0.2}
            max={3}
            step={0.01}
            value={uniform ? t.scale[0] : (t.scale[0] + t.scale[1] + t.scale[2]) / 3}
            onPointerDown={() => ed.checkpoint()}
            onChange={(e) => {
              const k = Number(e.target.value);
              ed.setTransform(part.uid, { ...t, scale: [k, k, k] });
            }}
            aria-label="Uniform scale"
          />
        </div>
        <div className="btn-row">
          <Button variant="ghost" icon={RotateCcw} onClick={() => ed.resetToSocket(part.uid)}>
            Reset
          </Button>
        </div>
      </div>

      <div className="section">
        <h3>Material</h3>
        <div className="swatches">
          {MATERIAL_PRESETS.map((p) => {
            const def = MATERIAL_PRESET_DEFS[p];
            return (
              <button
                key={p}
                className={`swatch${part.material.preset === p ? ' is-active' : ''}`}
                style={{ '--sw': def.color } as React.CSSProperties}
                onClick={() => ed.setMaterial(part.uid, materialFromPreset(p))}
                title={def.label}
              >
                <i />
                <span>{def.label}</span>
              </button>
            );
          })}
        </div>
        <div className="field">
          <span className="field__label">Colour</span>
          <div className="color-field">
            <input
              type="color"
              value={part.material.color}
              onChange={(e) => ed.setMaterial(part.uid, { color: e.target.value })}
              aria-label="Colour"
            />
            <span className="mono">{part.material.color}</span>
          </div>
        </div>
        <Slider label="Roughness" value={part.material.roughness} onChange={(roughness) => ed.setMaterial(part.uid, { roughness })} />
        <Slider label="Metalness" value={part.material.metalness} onChange={(metalness) => ed.setMaterial(part.uid, { metalness })} />
      </div>

      <div className="section">
        <h3>Actions</h3>
        <div className="btn-grid">
          <Button icon={Copy} onClick={() => ed.duplicate(part.uid)}>
            Duplicate
          </Button>
          {twin ? (
            <Button icon={Link2Off} onClick={() => ed.unlinkMirror(twin.uid)}>
              Unlink mirror
            </Button>
          ) : (
            <Button icon={FlipHorizontal2} disabled={!part.parentUid} onClick={() => ed.addMirror(part.uid)}>
              Mirror
            </Button>
          )}
          <Button variant="danger" icon={Trash2} onClick={() => ed.remove(part.uid)}>
            Delete
          </Button>
        </div>
      </div>
    </section>
  );
}

function Slider({ label, value, onChange }: { label: string; value: number; onChange: (v: number) => void }) {
  const [v, setV] = useState(value);
  useEffect(() => setV(value), [value]);
  return (
    <div className="field">
      <span className="field__label">{label}</span>
      <div className="slider">
        <input
          type="range"
          min={0}
          max={1}
          step={0.01}
          value={v}
          onChange={(e) => setV(Number(e.target.value))}
          onPointerUp={() => v !== value && onChange(v)}
          onKeyUp={() => v !== value && onChange(v)}
          aria-label={label}
        />
        <span className="mono small">{v.toFixed(2)}</span>
      </div>
    </div>
  );
}

/* -------------------------------- outliner ----------------------------- */

export function Outliner() {
  const parts = useEditor((s) => s.parts);
  const selected = useEditor((s) => s.selected);
  const byId = useCatalog((s) => s.byId);

  const rows: { part: PartInstance; depth: number }[] = [];
  const walk = (parent: string | null, depth: number) => {
    for (const p of parts.filter((x) => x.parentUid === parent)) {
      rows.push({ part: p, depth });
      walk(p.uid, depth + 1);
    }
  };
  walk(null, 0);

  return (
    <section className="outliner">
      <header className="panel__head">
        <h2>Outliner</h2>
        <span className="muted mono">{parts.length}</span>
      </header>
      {!rows.length ? (
        <p className="muted small pad">The creature is empty.</p>
      ) : (
        <ul role="tree">
          {rows.map(({ part, depth }) => {
            const asset = byId[part.assetId];
            const Icon = asset ? CATEGORY_ICONS[asset.category] : Layers;
            const isSel = selected === part.uid || (part.mirrorOf && selected === part.mirrorOf);
            return (
              <li
                key={part.uid}
                role="treeitem"
                aria-selected={!!isSel}
                className={`${isSel ? 'is-selected' : ''}${part.mirrorOf ? ' is-mirror' : ''}${part.visible ? '' : ' is-hidden'}`}
                style={{ paddingLeft: 10 + depth * 14 }}
                onClick={() => useEditor.getState().select(part.uid)}
              >
                {depth > 0 && <ChevronRight size={12} className="tree-caret" />}
                <Icon size={14} />
                <span className="outliner__name">{part.name}</span>
                {part.mirrorOf && <FlipHorizontal2 size={12} className="muted" />}
                <IconButton
                  className="outliner__vis"
                  icon={part.visible ? Eye : EyeOff}
                  label={part.visible ? 'Hide' : 'Show'}
                  onClick={(e) => {
                    e.stopPropagation();
                    useEditor.getState().toggleVisible(part.uid);
                  }}
                />
              </li>
            );
          })}
        </ul>
      )}
    </section>
  );
}
