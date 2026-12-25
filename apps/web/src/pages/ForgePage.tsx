import { useCallback, useEffect, useRef, useState } from 'react';
import { Link, useNavigate, useParams } from 'react-router-dom';
import {
  ArrowLeft,
  Download,
  FileDown,
  FileUp,
  Flag,
  FlipHorizontal2,
  Magnet,
  Move3d,
  PanelLeft,
  PanelRight,
  Redo2,
  Rotate3d,
  Save,
  Scaling,
  CircleDot,
  Skull,
  Undo2,
  Wand2,
} from 'lucide-react';
import { MonsterDocumentSchema } from '@monsterforge/shared';
import { api, ApiRequestError } from '../api/client';
import { useCatalog } from '../editor/catalog';
import { useEditor } from '../editor/store';
import { Viewport, captureThumbnail } from '../editor/Viewport';
import { PartLibrary } from '../editor/PartLibrary';
import { Inspector, Outliner } from '../editor/Inspector';
import { ExportDialog } from '../editor/ExportDialog';
import { TEMPLATES, assembleTemplate } from '../editor/templates';
import { download, slug } from '../three/exporters';
import { Button, EmptyState, IconButton, LogoMark, Spinner, toast } from '../components/ui';
import { ReportDialog, useAuth } from '../privacy';
import type { ProjectSummary } from '@monsterforge/shared';

export function ForgePage() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [viewing, setViewing] = useState<ProjectSummary | null>(null);
  const viewingRef = useRef<ProjectSummary | null>(null);
  viewingRef.current = viewing;
  const [reporting, setReporting] = useState(false);
  const remix = async (kind: 'remix' | 'inspiration') => {
    if (!viewing) return;
    if (!useAuth.getState().user) {
      navigate(`/login?next=${encodeURIComponent(`/forge/${viewing.id}`)}`);
      return;
    }
    try {
      const p = await api.remixProject(viewing.id, kind);
      toast.success(kind === 'remix' ? 'Remix created — it credits the original creator.' : 'New project created, credited as inspired by the original.');
      setViewing(null);
      useEditor.getState().load({ id: null, name: '' });
      navigate(`/forge/${p.id}`);
    } catch (e) {
      toast.error(e instanceof Error ? e.message : 'Could not remix');
    }
  };
  const catalogStatus = useCatalog((s) => s.status);
  const [loading, setLoading] = useState(!!id);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [saving, setSaving] = useState(false);
  const [exportOpen, setExportOpen] = useState(false);
  const [panels, setPanels] = useState(() => {
    const wide = typeof window === 'undefined' || window.innerWidth > 900;
    return { left: wide, right: wide };
  });
  const fileInput = useRef<HTMLInputElement>(null);

  const name = useEditor((s) => s.name);
  const dirty = useEditor((s) => s.dirty);
  const parts = useEditor((s) => s.parts);
  const gizmo = useEditor((s) => s.gizmo);
  const snap = useEditor((s) => s.snap);
  const mirrorMode = useEditor((s) => s.mirrorMode);
  const showSockets = useEditor((s) => s.showSockets);
  const canUndo = useEditor((s) => s.past.length > 0);
  const canRedo = useEditor((s) => s.future.length > 0);
  const ed = useEditor.getState();

  useEffect(() => {
    useCatalog.getState().load();
  }, []);

  // Load project (or start fresh) when the route id changes.
  useEffect(() => {
    if (!id) {
      if (useEditor.getState().projectId) useEditor.getState().load({ id: null, name: 'Untitled monster' });
      setLoading(false);
      return;
    }
    if (useEditor.getState().projectId === id) {
      setLoading(false);
      return;
    }
    let cancelled = false;
    setLoading(true);
    setLoadError(null);
    api
      .project(id)
      .then((p) => {
        if (cancelled) return;
        setViewing(p.isOwner ? null : p);
        useEditor.getState().load({ id: p.id, name: p.name, description: p.description, document: p.document });
      })
      .catch((err) => !cancelled && setLoadError(err instanceof ApiRequestError && err.status === 404 ? 'This monster no longer exists.' : String(err.message ?? err)))
      .finally(() => !cancelled && setLoading(false));
    return () => {
      cancelled = true;
    };
  }, [id]);

  const save = useCallback(async () => {
    const s = useEditor.getState();
    if (viewingRef.current) {
      toast.info('This creation belongs to someone else. Remix it (if allowed) to save your own copy.');
      return;
    }
    if (!useAuth.getState().user) {
      toast.info('Sign in to save — your monster stays in the editor while you do.');
      navigate(`/login?next=${encodeURIComponent('/forge')}`);
      return;
    }
    if (!s.parts.length) {
      toast.info('Add at least one part before saving.');
      return;
    }
    setSaving(true);
    try {
      const thumbnail = (await captureThumbnail(512)) ?? undefined;
      const payload = { name: s.name.trim() || 'Untitled monster', description: s.description, document: s.toDocument(), thumbnail };
      const saved = s.projectId ? await api.updateProject(s.projectId, payload) : await api.createProject(payload);
      useEditor.getState().markSaved(saved.id);
      toast.success('Monster saved to your vault');
      if (!s.projectId) navigate(`/forge/${saved.id}`, { replace: true });
    } catch (err) {
      toast.error(err instanceof Error ? `Save failed: ${err.message}` : 'Save failed');
    } finally {
      setSaving(false);
    }
  }, [navigate]);

  // Keyboard shortcuts.
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const el = e.target;
      if (el instanceof Element && el.closest('input, textarea, select, [contenteditable]')) return;
      const mod = e.ctrlKey || e.metaKey;
      const s = useEditor.getState();
      if (mod && e.key.toLowerCase() === 's') {
        e.preventDefault();
        void save();
      } else if (mod && e.key.toLowerCase() === 'z') {
        e.preventDefault();
        e.shiftKey ? s.redo() : s.undo();
      } else if (mod && e.key.toLowerCase() === 'y') {
        e.preventDefault();
        s.redo();
      } else if (mod && e.key.toLowerCase() === 'd') {
        e.preventDefault();
        if (s.selected) s.duplicate(s.selected);
      } else if (mod) {
        return;
      } else if (e.key === 'w' || e.key === 'W') s.setGizmo('translate');
      else if (e.key === 'e' || e.key === 'E') s.setGizmo('rotate');
      else if (e.key === 'r' || e.key === 'R') s.setGizmo('scale');
      else if (e.key === 'm' || e.key === 'M') s.setMirrorMode(!s.mirrorMode);
      else if (e.key === 'Delete' || e.key === 'Backspace') {
        if (s.selected) s.remove(s.selected);
      } else if (e.key === 'Escape') {
        s.select(null);
        s.setTargetSocket(null);
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [save]);

  // Warn before leaving with unsaved work.
  useEffect(() => {
    const onUnload = (e: BeforeUnloadEvent) => {
      if (useEditor.getState().dirty) e.preventDefault();
    };
    window.addEventListener('beforeunload', onUnload);
    return () => window.removeEventListener('beforeunload', onUnload);
  }, []);

  const exportJson = () => {
    const s = useEditor.getState();
    const blob = new Blob([JSON.stringify({ name: s.name, document: s.toDocument() }, null, 2)], { type: 'application/json' });
    download(blob, `${slug(s.name)}.monster.json`);
  };

  const importJson = async (file: File) => {
    try {
      const raw = JSON.parse(await file.text());
      const document = MonsterDocumentSchema.parse(raw.document ?? raw);
      useEditor.getState().load({ id: null, name: String(raw.name ?? file.name.replace(/\..*$/, '')).slice(0, 80), document });
      useEditor.setState({ dirty: true });
      navigate('/forge', { replace: true });
      toast.success(`Imported ${document.parts.length} parts`);
    } catch {
      toast.error('That file is not a valid MonsterForge project.');
    }
  };

  const startTemplate = (tid: string) => {
    const t = TEMPLATES.find((x) => x.id === tid)!;
    const doc = assembleTemplate(t, useCatalog.getState().byId);
    useEditor.getState().checkpoint();
    useEditor.setState({ parts: doc.parts, name: t.name, dirty: true, selected: null });
  };

  if (loadError) {
    return (
      <div className="page-center">
        <EmptyState icon={Skull} title="Monster not found" action={<Link className="btn btn--primary" to="/forge">Start a new one</Link>}>
          {loadError}
        </EmptyState>
      </div>
    );
  }

  const bodyless = !parts.length && catalogStatus === 'ready' && !loading;

  return (
    <div className={`forge${panels.left ? '' : ' no-left'}${panels.right ? '' : ' no-right'}`}>
      <header className="forge__bar">
        <div className="forge__bar-left">
          <Link to="/" className="forge__home" aria-label="MonsterForge home">
            <LogoMark size={26} />
          </Link>
          <Link to="/vault" className="icon-btn" aria-label="Back to vault" title="Back to vault">
            <ArrowLeft size={17} />
          </Link>
          <input
            className="forge__name"
            value={name}
            onChange={(e) => ed.setName(e.target.value)}
            aria-label="Monster name"
            spellCheck={false}
          />
          <span className={`save-state${dirty ? ' is-dirty' : ''}`}>{saving ? 'Saving…' : dirty ? 'Unsaved' : 'Saved'}</span>
        </div>

        <div className="forge__tools" role="toolbar" aria-label="Viewport tools">
          <IconButton icon={PanelLeft} label="Toggle part library" active={panels.left} onClick={() => setPanels((p) => ({ ...p, left: !p.left }))} />
          <span className="divider" />
          <IconButton icon={Undo2} label="Undo (Ctrl+Z)" disabled={!canUndo} onClick={ed.undo} />
          <IconButton icon={Redo2} label="Redo (Ctrl+Shift+Z)" disabled={!canRedo} onClick={ed.redo} />
          <span className="divider" />
          <IconButton icon={Move3d} label="Move (W)" active={gizmo === 'translate'} onClick={() => ed.setGizmo('translate')} />
          <IconButton icon={Rotate3d} label="Rotate (E)" active={gizmo === 'rotate'} onClick={() => ed.setGizmo('rotate')} />
          <IconButton icon={Scaling} label="Scale (R)" active={gizmo === 'scale'} onClick={() => ed.setGizmo('scale')} />
          <span className="divider" />
          <IconButton icon={Magnet} label="Snap to grid / 15°" active={snap} onClick={() => ed.setSnap(!snap)} />
          <IconButton icon={FlipHorizontal2} label="Auto-mirror paired parts (M)" active={mirrorMode} onClick={() => ed.setMirrorMode(!mirrorMode)} />
          <IconButton icon={CircleDot} label="Show sockets" active={showSockets} onClick={() => ed.setShowSockets(!showSockets)} />
          <span className="divider" />
          <IconButton icon={PanelRight} label="Toggle inspector" active={panels.right} onClick={() => setPanels((p) => ({ ...p, right: !p.right }))} />
        </div>

        <div className="forge__bar-right">
          <IconButton icon={FileUp} label="Import .monster.json" onClick={() => fileInput.current?.click()} />
          <IconButton icon={FileDown} label="Download project file" onClick={exportJson} disabled={!parts.length} />
          <input
            ref={fileInput}
            type="file"
            accept=".json,application/json"
            hidden
            onChange={(e) => {
              const f = e.target.files?.[0];
              if (f) void importJson(f);
              e.target.value = '';
            }}
          />
          <Button icon={Download} onClick={() => setExportOpen(true)} disabled={!parts.length}>
            Export
          </Button>
          <Button variant="primary" icon={Save} busy={saving} onClick={save}>
            Save
          </Button>
        </div>
      </header>

      {panels.left && <PartLibrary />}

      <main className="forge__stage">
        <Viewport />
        {viewing && (
          <div className="viewing-banner" role="note">
            <span>
              Viewing <b>{viewing.name}</b>
              {viewing.creator ? <> by <Link to={`/u/${viewing.creator.username}`}>{viewing.creator.displayName}</Link></> : ''} · read-only
              {viewing.remixOf && <> · {viewing.remixOf.kind === 'remix' ? 'remix of' : 'inspired by'} {viewing.remixOf.projectName} ({viewing.remixOf.ownerName})</>}
            </span>
            {viewing.can.remix && <Button variant="primary" onClick={() => remix('remix')}>Remix</Button>}
            {viewing.can.inspire && <Button onClick={() => remix('inspiration')}>Use as inspiration</Button>}
            {viewing.can.report && <Button variant="ghost" icon={Flag} onClick={() => setReporting(true)}>Report</Button>}
          </div>
        )}
        {reporting && viewing && <ReportDialog target={{ type: 'project', id: viewing.id }} onClose={() => setReporting(false)} />}
        {loading && (
          <div className="stage-overlay">
            <Spinner />
            <span>Unpacking your monster…</span>
          </div>
        )}
        {bodyless && (
          <div className="stage-overlay stage-overlay--start">
            <div className="start-card">
              <span className="eyebrow">New creature</span>
              <h2>Pick a body from the parts shelf — or start from a template</h2>
              <div className="template-row">
                {TEMPLATES.map((t) => (
                  <button key={t.id} className="template-card" onClick={() => startTemplate(t.id)}>
                    <Wand2 size={18} />
                    <b>{t.name}</b>
                    <span>{t.blurb}</span>
                  </button>
                ))}
              </div>
            </div>
          </div>
        )}
        <div className="stage-hint" aria-hidden>
          <span><kbd>LMB</kbd> orbit</span>
          <span><kbd>RMB</kbd> pan</span>
          <span><kbd>Wheel</kbd> zoom</span>
          <span><kbd>Del</kbd> remove</span>
        </div>
      </main>

      {panels.right && (
        <aside className="panel side" aria-label="Inspector">
          <Inspector />
          <Outliner />
        </aside>
      )}

      {exportOpen && <ExportDialog onClose={() => setExportOpen(false)} />}
    </div>
  );
}
