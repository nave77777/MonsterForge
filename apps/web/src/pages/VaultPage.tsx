import { useEffect, useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { Copy, Ghost, Globe, Lock, Plus, Trash2, RefreshCw } from 'lucide-react';
import type { ProjectSummary } from '@monsterforge/shared';
import { api } from '../api/client';
import { useEditor } from '../editor/store';
import { Button, EmptyState, IconButton, Spinner, timeAgo, toast } from '../components/ui';
import { PublishDialog, useAuth } from '../privacy';

export function VaultPage() {
  const [projects, setProjects] = useState<ProjectSummary[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const desktop = useAuth((s) => s.edition === 'desktop');
  const [publishing, setPublishing] = useState<ProjectSummary | null>(null);
  const replace = (p: ProjectSummary) => setProjects((ps) => ps?.map((x) => (x.id === p.id ? { ...x, ...p } : x)) ?? null);
  const unpublish = async (p: ProjectSummary) => {
    try {
      replace(await api.unpublishProject(p.id));
      toast.info(`“${p.name}” is private again.`);
    } catch (e) {
      toast.error((e as Error).message);
    }
  };
  const navigate = useNavigate();

  const load = () => {
    setError(null);
    api
      .projects()
      .then(setProjects)
      .catch((e) => setError(e.message));
  };
  useEffect(load, []);

  const fresh = () => {
    useEditor.getState().load({ id: null, name: 'Untitled monster' });
    navigate('/forge');
  };

  const duplicate = async (p: ProjectSummary) => {
    try {
      const copy = await api.duplicateProject(p.id);
      setProjects((ps) => (ps ? [copy, ...ps] : [copy]));
      toast.success(`Duplicated “${p.name}”`);
    } catch (e) {
      toast.error((e as Error).message);
    }
  };

  const remove = async (p: ProjectSummary) => {
    if (!confirm(`Delete “${p.name}”? This cannot be undone.`)) return;
    try {
      await api.deleteProject(p.id);
      setProjects((ps) => ps?.filter((x) => x.id !== p.id) ?? null);
      if (useEditor.getState().projectId === p.id) useEditor.getState().load({ id: null, name: 'Untitled monster' });
      toast.info(`Deleted “${p.name}”`);
    } catch (e) {
      toast.error((e as Error).message);
    }
  };

  return (
    <div className="page">
      <header className="page-head">
        <div>
          <span className="eyebrow">Vault</span>
          <h1>My monsters</h1>
        </div>
        <Button variant="primary" icon={Plus} onClick={fresh}>
          New monster
        </Button>
      </header>

      {error && (
        <EmptyState icon={Ghost} title="The vault is locked" action={<Button icon={RefreshCw} onClick={load}>Retry</Button>}>
          {error}
        </EmptyState>
      )}
      {!projects && !error && (
        <div className="center-fill tall">
          <Spinner />
        </div>
      )}
      {projects && !projects.length && (
        <EmptyState
          icon={Ghost}
          title="No monsters yet"
          action={
            <Button variant="primary" icon={Plus} onClick={fresh}>
              Forge your first creature
            </Button>
          }
        >
          Everything you save in the Forge lands here, with a snapshot of the creature.
        </EmptyState>
      )}
      {projects && projects.length > 0 && (
        <div className="project-grid project-grid--lg">
          {projects.map((p) => (
            <article key={p.id} className="project-card">
              <Link to={`/forge/${p.id}`} className="project-card__thumb" aria-label={`Open ${p.name}`}>
                {p.thumbnailUrl ? <img src={p.thumbnailUrl} alt="" loading="lazy" /> : <Ghost size={32} />}
              </Link>
              <div className="project-card__meta">
                <Link to={`/forge/${p.id}`}>
                  <b>{p.name}</b>
                </Link>
                <span className="muted small">
                  {p.partCount} parts · edited {timeAgo(p.updatedAt)}
                </span>
                <span className="small">
                  {desktop ? null : p.sharing.visibility === 'public' ? (
                    <span className="tag tag--upload"><Globe size={10} /> public</span>
                  ) : (
                    <span className="tag"><Lock size={10} /> private</span>
                  )}
                  {p.moderation && <span className="tag tag--demo"> {p.moderation.state} by moderators</span>}
                </span>
                {p.remixOf && (
                  <span className="muted small">
                    {p.remixOf.kind === 'remix' ? 'Remix of' : 'Inspired by'} {p.remixOf.projectName} · {p.remixOf.ownerName}
                  </span>
                )}
              </div>
              <div className="project-card__actions">
                {desktop ? null : p.sharing.visibility === 'public' ? (
                  <IconButton icon={Lock} label="Unpublish (make private)" onClick={() => unpublish(p)} />
                ) : (
                  <IconButton icon={Globe} label="Publish…" onClick={() => setPublishing(p)} />
                )}
                <IconButton icon={Copy} label="Duplicate" onClick={() => duplicate(p)} />
                <IconButton icon={Trash2} label="Delete" className="danger" onClick={() => remove(p)} />
              </div>
            </article>
          ))}
        </div>
      )}
      {publishing && <PublishDialog project={publishing} onClose={() => setPublishing(null)} onDone={replace} />}
    </div>
  );
}
