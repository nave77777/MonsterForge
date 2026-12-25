import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Flag, Globe } from 'lucide-react';
import type { ProjectSummary } from '@monsterforge/shared';
import { api } from '../../api/client';
import { reportApi, type ContentRef } from '../services/api';
import { useAuth } from '../services/auth';
import { Button, Modal, toast } from '../../components/ui';

const CATEGORY_LABELS: Record<string, string> = {
  copyright: 'Copyright infringement',
  trademark: 'Trademark misuse',
  harassment: 'Harassment or bullying',
  inappropriate: 'Inappropriate content',
  malicious_upload: 'Malicious file or upload',
  illegal: 'Harmful or illegal content',
  impersonation: 'Impersonating a creator',
  security: 'Security vulnerability',
};

/** Report any content. Copyright reports collect the structured notice fields. */
export function ReportDialog({ target, onClose, defaultCategory }: { target: ContentRef; onClose: () => void; defaultCategory?: string }) {
  const user = useAuth((s) => s.user);
  const [category, setCategory] = useState(defaultCategory ?? 'inappropriate');
  const [explanation, setExplanation] = useState('');
  const [contact, setContact] = useState('');
  const [cr, setCr] = useState({ claimantName: '', claimantContact: '', originalWork: '', infringingMaterial: target.id ?? target.url ?? '', goodFaithStatement: false, accuracyStatement: false, signature: '' });
  const [busy, setBusy] = useState(false);
  const [done, setDone] = useState<string | null>(null);

  const submit = async () => {
    setBusy(true);
    try {
      const r = await reportApi.submit({ category, explanation, target, contact: contact || undefined, copyright: category === 'copyright' ? cr : undefined });
      setDone(r.message);
    } catch (e) {
      toast.error(e instanceof Error ? e.message : 'Report failed');
    } finally {
      setBusy(false);
    }
  };

  return (
    <Modal title="Report" onClose={onClose}>
      {done ? (
        <div className="form"><p className="form-ok" role="status">{done}</p>{user && <p className="muted small">Follow it in <Link to="/settings/reports" onClick={onClose}>Settings → Reports & decisions</Link>.</p>}<Button onClick={onClose}>Close</Button></div>
      ) : (
        <form className="form" onSubmit={(e) => (e.preventDefault(), void submit())}>
          <label className="field-v">
            <span>What's wrong?</span>
            <select value={category} onChange={(e) => setCategory(e.target.value)}>
              {Object.entries(CATEGORY_LABELS).map(([k, v]) => <option key={k} value={k}>{v}</option>)}
            </select>
          </label>
          <label className="field-v">
            <span>Explain (at least 10 characters)</span>
            <textarea rows={4} value={explanation} onChange={(e) => setExplanation(e.target.value)} minLength={10} required />
          </label>
          {category === 'copyright' && (
            <fieldset className="fieldset">
              <legend>Copyright notice</legend>
              <div className="form-row">
                <label className="field-v"><span>Your name (or the rights holder's)</span><input value={cr.claimantName} onChange={(e) => setCr({ ...cr, claimantName: e.target.value })} required /></label>
                <label className="field-v"><span>Contact details</span><input value={cr.claimantContact} onChange={(e) => setCr({ ...cr, claimantContact: e.target.value })} required /></label>
              </div>
              <label className="field-v"><span>Your original work (description and where it's published)</span><textarea rows={2} value={cr.originalWork} onChange={(e) => setCr({ ...cr, originalWork: e.target.value })} minLength={10} required /></label>
              <label className="field-v"><span>Infringing material on MonsterForge</span><input value={cr.infringingMaterial} onChange={(e) => setCr({ ...cr, infringingMaterial: e.target.value })} required /></label>
              <label className="check"><input type="checkbox" checked={cr.goodFaithStatement} onChange={(e) => setCr({ ...cr, goodFaithStatement: e.target.checked })} required /> <span>I believe in good faith that this use is not authorized by the rights holder or the law.</span></label>
              <label className="check"><input type="checkbox" checked={cr.accuracyStatement} onChange={(e) => setCr({ ...cr, accuracyStatement: e.target.checked })} required /> <span>The information in this notice is accurate.</span></label>
              <label className="field-v"><span>Signature (type your full name)</span><input value={cr.signature} onChange={(e) => setCr({ ...cr, signature: e.target.value })} required /></label>
              <p className="muted small">See the <Link to="/legal/copyright" onClick={onClose}>Copyright Reporting Policy</Link>. Reports are reviewed by a person; nothing is removed automatically.</p>
            </fieldset>
          )}
          {!user && category !== 'copyright' && (
            <label className="field-v"><span>Contact email (optional, so we can follow up)</span><input type="email" value={contact} onChange={(e) => setContact(e.target.value)} /></label>
          )}
          <div className="btn-row"><Button variant="ghost" type="button" onClick={onClose}>Cancel</Button><Button variant="primary" icon={Flag} busy={busy} type="submit">Send report</Button></div>
        </form>
      )}
    </Modal>
  );
}

/** Explicit publish flow: shows exactly what becomes public and asks for confirmation (spec §5). */
export function PublishDialog({ project, onClose, onDone }: { project: ProjectSummary; onClose: () => void; onDone: (p: ProjectSummary) => void }) {
  const { user, refresh } = useAuth();
  const priv = user?.privacy;
  const [remix, setRemix] = useState(false);
  const [gallery, setGallery] = useState(false);
  const [attribution, setAttribution] = useState(true);
  const [confirm, setConfirm] = useState(false);
  const [busy, setBusy] = useState(false);
  useEffect(() => {
    void refresh();
  }, [refresh]);

  const publish = async () => {
    setBusy(true);
    try {
      const p = await api.publishProject(project.id, { confirm: true, remix: remix ? 'allowed_with_attribution' : 'disabled', inGallery: gallery, showAttribution: attribution });
      toast.success(`“${p.name}” is now public.`);
      onDone(p);
      onClose();
    } catch (e) {
      toast.error(e instanceof Error ? e.message : 'Publishing failed');
    } finally {
      setBusy(false);
    }
  };

  const blocked = !priv?.allowOthersToViewCreations;
  return (
    <Modal title={`Publish “${project.name}”`} onClose={onClose}>
      <div className="form">
        <div className="publish-summary">
          <b>When you publish:</b>
          <ul>
            <li>Anyone with the link can view this monster, its parts and its preview image.</li>
            <li>{attribution ? 'Your display name is shown as the creator.' : 'Your name is not shown on this creation.'}</li>
            <li>{remix ? 'Others may copy it into their own projects as a remix. Each remix credits you and links back here.' : 'Nobody can remix it.'}</li>
            <li>{gallery ? (priv?.showInCommunitySearch ? 'It appears in the community gallery and search.' : 'It will appear in the gallery only after you turn on community search in Privacy settings.') : 'It is not listed in the community gallery.'}</li>
            <li>You can unpublish at any time. Remixes already made remain with their creators.</li>
          </ul>
        </div>
        {blocked && (
          <p className="form-error">Your privacy settings hide all your creations from others. Turn on “Let others see creations I publish” in <Link to="/settings/privacy" onClick={onClose}>Privacy settings</Link> first.</p>
        )}
        <label className="check"><input type="checkbox" checked={attribution} onChange={(e) => setAttribution(e.target.checked)} /> <span>Show my name as the creator</span></label>
        <label className="check"><input type="checkbox" checked={gallery} onChange={(e) => setGallery(e.target.checked)} /> <span>Include in the community gallery</span></label>
        <label className={`check${priv?.allowRemix ? '' : ' is-disabled'}`}>
          <input type="checkbox" checked={remix} disabled={!priv?.allowRemix} onChange={(e) => setRemix(e.target.checked)} />
          <span>Allow remixes (with credit){!priv?.allowRemix && ' — turn on “Allow remixes” in Privacy settings first'}</span>
        </label>
        <label className="check"><input type="checkbox" checked={confirm} onChange={(e) => setConfirm(e.target.checked)} /> <span>I understand what becomes public, and I have the rights to share this creation.</span></label>
        <div className="btn-row">
          <Button variant="ghost" onClick={onClose}>Cancel</Button>
          <Button variant="primary" icon={Globe} busy={busy} disabled={!confirm || blocked} onClick={publish}>Publish</Button>
        </div>
      </div>
    </Modal>
  );
}
