import { useEffect, useState, type FormEvent } from 'react';
import { Camera, Database, HardDrive, KeyRound, Pencil, RefreshCw, Trash2, Upload, Wrench } from 'lucide-react';
import {
  AssetManifestSchema,
  CATEGORY_INFO,
  MATERIAL_PRESETS,
  MATERIAL_PRESET_DEFS,
  PART_CATEGORIES,
  SocketSchema,
  type AssetRecord,
  type MaterialPreset,
  type PartCategory,
  type SystemInfo,
} from '@monsterforge/shared';
import { z } from 'zod';
import { api } from '../api/client';
import { useCatalog } from '../editor/catalog';
import { AssetThumb } from '../editor/PartLibrary';
import { PreviewBaker } from '../three/previewBaker';
import { Button, EmptyState, IconButton, Spinner, toast } from '../components/ui';

interface FormState {
  id: string;
  name: string;
  category: PartCategory;
  description: string;
  tags: string;
  defaultMaterial: MaterialPreset;
  defaultColor: string;
  mirrorable: boolean;
  defaultScale: number;
  anchor: string;
  sockets: string;
  editing: boolean;
}

const EMPTY: FormState = {
  id: '',
  name: '',
  category: 'head',
  description: '',
  tags: '',
  defaultMaterial: 'flesh',
  defaultColor: '',
  mirrorable: true,
  defaultScale: 1,
  anchor: '0, 0, 0',
  sockets: '[]',
  editing: false,
};

const toSlug = (s: string) =>
  s
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '_')
    .replace(/^_|_$/g, '')
    .slice(0, 63);

export function WorkshopPage() {
  const { assets, status, load, replace, remove } = useCatalog();
  const [info, setInfo] = useState<SystemInfo | null>(null);
  const [form, setForm] = useState<FormState>(EMPTY);
  const [model, setModel] = useState<File | null>(null);
  const [preview, setPreview] = useState<File | null>(null);
  const [busy, setBusy] = useState<string | null>(null);
  const [progress, setProgress] = useState<{ done: number; total: number } | null>(null);

  useEffect(() => {
    load();
    api.system().then(setInfo).catch(() => setInfo(null));
  }, [load]);

  const set = <K extends keyof FormState>(k: K, v: FormState[K]) => setForm((f) => ({ ...f, [k]: v }));

  const edit = (a: AssetRecord) => {
    setForm({
      id: a.id,
      name: a.name,
      category: a.category,
      description: a.description,
      tags: a.tags.join(', '),
      defaultMaterial: a.defaultMaterial,
      defaultColor: a.defaultColor ?? '',
      mirrorable: a.mirrorable,
      defaultScale: a.defaultScale,
      anchor: a.anchor.join(', '),
      sockets: JSON.stringify(a.sockets, null, 2),
      editing: true,
    });
    setModel(null);
    setPreview(null);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    let sockets: unknown;
    try {
      sockets = z.array(SocketSchema).parse(JSON.parse(form.sockets || '[]'));
    } catch (err) {
      toast.error(`Sockets JSON is invalid: ${err instanceof z.ZodError ? err.issues[0]?.message : (err as Error).message}`);
      return;
    }
    const anchor = form.anchor.split(',').map((n) => Number(n.trim()));
    const manifest = {
      id: form.id || toSlug(form.name),
      name: form.name,
      category: form.category,
      description: form.description,
      tags: form.tags.split(',').map((t) => t.trim()).filter(Boolean),
      defaultMaterial: form.defaultMaterial,
      ...(form.defaultColor ? { defaultColor: form.defaultColor } : {}),
      mirrorable: form.mirrorable,
      defaultScale: form.defaultScale,
      anchor,
      sockets,
      source: 'upload' as const,
    };
    const check = AssetManifestSchema.safeParse(manifest);
    if (!check.success) {
      toast.error(`${check.error.issues[0].path.join('.')}: ${check.error.issues[0].message}`);
      return;
    }
    if (!form.editing && !model) {
      toast.error('Choose a .glb model file.');
      return;
    }
    setBusy('upload');
    try {
      const saved = await api.uploadAsset(check.data, model, preview);
      replace(saved);
      toast.success(`${form.editing ? 'Updated' : 'Added'} “${saved.name}”`);
      setForm(EMPTY);
      setModel(null);
      setPreview(null);
      (document.getElementById('asset-form') as HTMLFormElement | null)?.reset();
    } catch (err) {
      toast.error((err as Error).message);
    } finally {
      setBusy(null);
    }
  };

  const sync = async () => {
    setBusy('sync');
    try {
      const r = await api.syncAssets();
      await load(true);
      toast.success(`Indexed ${r.registered.length} assets${r.removed.length ? `, removed ${r.removed.length}` : ''}`);
      r.errors.forEach((e) => toast.error(`${e.file}: ${e.message}`));
    } catch (err) {
      toast.error((err as Error).message);
    } finally {
      setBusy(null);
    }
  };

  const bake = async (all: boolean) => {
    const todo = assets.filter((a) => all || !a.previewUrl);
    if (!todo.length) {
      toast.info('Every part already has a preview.');
      return;
    }
    setBusy('bake');
    setProgress({ done: 0, total: todo.length });
    const baker = new PreviewBaker(384);
    try {
      for (const [i, a] of todo.entries()) {
        const png = await baker.render(a);
        replace(await api.setAssetPreview(a.id, png));
        setProgress({ done: i + 1, total: todo.length });
      }
      toast.success(`Baked ${todo.length} previews`);
    } catch (err) {
      toast.error((err as Error).message);
    } finally {
      baker.dispose();
      setBusy(null);
      setProgress(null);
    }
  };

  const del = async (a: AssetRecord) => {
    if (!confirm(`Delete “${a.name}” and its files? Creatures using it will show a missing-part marker.`)) return;
    try {
      await api.deleteAsset(a.id);
      remove(a.id);
      toast.info(`Deleted ${a.name}`);
    } catch (err) {
      toast.error((err as Error).message);
    }
  };

  return (
    <div className="page workshop">
      <header className="page-head">
        <div>
          <span className="eyebrow">Asset management</span>
          <h1>Workshop</h1>
          <p className="muted">Add, replace and index the 3D parts that appear in the Forge.</p>
        </div>
      </header>

      <div className="status-row">
        <div className="status-card">
          <Database size={18} />
          <div>
            <span className="muted small">Database</span>
            <b>{info ? (info.database === 'postgres' ? 'PostgreSQL' : 'File (dev)') : '—'}</b>
          </div>
        </div>
        <div className="status-card">
          <HardDrive size={18} />
          <div>
            <span className="muted small">Storage</span>
            <b>{info?.storage ?? '—'}</b>
          </div>
        </div>
        <div className="status-card">
          <Wrench size={18} />
          <div>
            <span className="muted small">Assets · previews</span>
            <b className="mono">
              {assets.length} · {assets.filter((a) => a.previewUrl).length}
            </b>
          </div>
        </div>
        <div className="status-card">
          <KeyRound size={18} />
          <div>
            <span className="muted small">Access</span>
            <b>Admin role (your own account)</b>
          </div>
        </div>
      </div>

      <div className="workshop__cols">
        <form id="asset-form" className="card asset-form" onSubmit={submit}>
          <h2>{form.editing ? `Edit ${form.id}` : 'Add a part'}</h2>
          <div className="form-grid">
            <label className="field-v">
              <span>Name</span>
              <input required value={form.name} onChange={(e) => set('name', e.target.value)} placeholder="Gargoyle Head" />
            </label>
            <label className="field-v">
              <span>ID</span>
              <input
                value={form.id}
                disabled={form.editing}
                onChange={(e) => set('id', toSlug(e.target.value))}
                placeholder={toSlug(form.name) || 'gargoyle_head'}
              />
            </label>
            <label className="field-v">
              <span>Category</span>
              <select value={form.category} onChange={(e) => set('category', e.target.value as PartCategory)}>
                {PART_CATEGORIES.map((c) => (
                  <option key={c} value={c}>
                    {CATEGORY_INFO[c].label}
                  </option>
                ))}
              </select>
            </label>
            <label className="field-v">
              <span>Default material</span>
              <select value={form.defaultMaterial} onChange={(e) => set('defaultMaterial', e.target.value as MaterialPreset)}>
                {MATERIAL_PRESETS.map((m) => (
                  <option key={m} value={m}>
                    {MATERIAL_PRESET_DEFS[m].label}
                  </option>
                ))}
              </select>
            </label>
            <label className="field-v span-2">
              <span>Description</span>
              <input value={form.description} onChange={(e) => set('description', e.target.value)} />
            </label>
            <label className="field-v">
              <span>Tags (comma separated)</span>
              <input value={form.tags} onChange={(e) => set('tags', e.target.value)} placeholder="gothic, stone" />
            </label>
            <label className="field-v">
              <span>Default colour (optional)</span>
              <input value={form.defaultColor} onChange={(e) => set('defaultColor', e.target.value)} placeholder="#6b5a4a" />
            </label>
            <label className="field-v">
              <span>Anchor x, y, z</span>
              <input value={form.anchor} onChange={(e) => set('anchor', e.target.value)} />
            </label>
            <label className="field-v">
              <span>Default scale</span>
              <input type="number" step="0.05" min="0.05" value={form.defaultScale} onChange={(e) => set('defaultScale', Number(e.target.value))} />
            </label>
            <label className="check span-2">
              <input type="checkbox" checked={form.mirrorable} onChange={(e) => set('mirrorable', e.target.checked)} />
              Can be mirrored onto paired sockets (left ↔ right)
            </label>
            <label className="field-v span-2">
              <span>Sockets (JSON) — attachment points in model space</span>
              <textarea rows={5} className="mono" value={form.sockets} onChange={(e) => set('sockets', e.target.value)} spellCheck={false} />
            </label>
            <label className="field-v file">
              <span>Model (.glb){form.editing && ' — leave empty to keep'}</span>
              <input type="file" accept=".glb,model/gltf-binary" onChange={(e) => setModel(e.target.files?.[0] ?? null)} />
            </label>
            <label className="field-v file">
              <span>Preview image (optional)</span>
              <input type="file" accept="image/png,image/jpeg,image/webp" onChange={(e) => setPreview(e.target.files?.[0] ?? null)} />
            </label>
          </div>
          <div className="btn-row">
            {form.editing && (
              <Button type="button" variant="ghost" onClick={() => setForm(EMPTY)}>
                Cancel
              </Button>
            )}
            <Button type="submit" variant="primary" icon={Upload} busy={busy === 'upload'}>
              {form.editing ? 'Save part' : 'Upload part'}
            </Button>
          </div>
        </form>

        <div className="card pipeline">
          <h2>Pipeline</h2>
          <p className="muted small">
            Blender exports land in <code>storage/assets/&lt;category&gt;/&lt;id&gt;/</code> as <code>model.glb</code> +{' '}
            <code>asset.json</code>. Re-index after copying files in.
          </p>
          <Button icon={RefreshCw} busy={busy === 'sync'} onClick={sync}>
            Re-index storage
          </Button>
          <p className="muted small">Render catalog thumbnails in your browser and store them with each asset.</p>
          <div className="btn-row">
            <Button icon={Camera} busy={busy === 'bake'} onClick={() => bake(false)}>
              Bake missing previews
            </Button>
            <Button variant="ghost" disabled={!!busy} onClick={() => bake(true)}>
              Re-bake all
            </Button>
          </div>
          {progress && (
            <div className="progress" role="progressbar" aria-valuenow={progress.done} aria-valuemax={progress.total}>
              <i style={{ width: `${(progress.done / progress.total) * 100}%` }} />
              <span className="mono small">
                {progress.done}/{progress.total}
              </span>
            </div>
          )}
        </div>
      </div>

      <section className="card">
        <h2>Catalog</h2>
        {status === 'loading' && <Spinner />}
        {status === 'ready' && !assets.length && (
          <EmptyState icon={Wrench} title="The shelves are empty">
            Run <code>npm run assets:demo</code> for the demo set, or upload a part above.
          </EmptyState>
        )}
        {assets.length > 0 && (
          <div className="table-wrap">
            <table className="asset-table">
              <thead>
                <tr>
                  <th />
                  <th>Part</th>
                  <th>Category</th>
                  <th>Sockets</th>
                  <th>Triangles</th>
                  <th>Source</th>
                  <th />
                </tr>
              </thead>
              <tbody>
                {assets.map((a) => (
                  <tr key={a.id}>
                    <td className="asset-table__thumb">
                      <AssetThumb asset={a} />
                    </td>
                    <td>
                      <b>{a.name}</b>
                      <div className="mono muted small">{a.id}</div>
                    </td>
                    <td>{CATEGORY_INFO[a.category].label}</td>
                    <td className="mono">{a.sockets.length}</td>
                    <td className="mono">{a.stats?.triangles.toLocaleString() ?? '—'}</td>
                    <td>
                      <span className={`tag tag--${a.source}`}>{a.source}</span>
                    </td>
                    <td className="asset-table__actions">
                      <IconButton icon={Pencil} label="Edit" onClick={() => edit(a)} />
                      <IconButton icon={Trash2} label="Delete" className="danger" onClick={() => del(a)} />
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </div>
  );
}
