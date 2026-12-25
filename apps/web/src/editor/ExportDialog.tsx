import { useEffect, useState } from 'react';
import { AlertTriangle, CheckCircle2, Download, Info, Printer, Box, FileCode2, XCircle } from 'lucide-react';
import { useEditor } from './store';
import { monsterRoot } from './Viewport';
import { buildPrintMesh, download, slug, toGLB, toOBJ, toSTL, type PrintReport } from '../three/exporters';
import { Button, Modal, Spinner, toast } from '../components/ui';

type Format = 'stl' | 'glb' | 'obj';

const FORMATS: { id: Format; label: string; desc: string; icon: typeof Box }[] = [
  { id: 'stl', label: 'STL — 3D print', desc: 'Single merged mesh in millimetres, Z-up, optional base.', icon: Printer },
  { id: 'glb', label: 'GLB — games & AR', desc: 'Coloured materials, metres, Y-up. Unity, Unreal, Godot, Blender.', icon: Box },
  { id: 'obj', label: 'OBJ — universal', desc: 'Plain geometry for any 3D package.', icon: FileCode2 },
];

const ISSUE_ICON = { ok: CheckCircle2, info: Info, warn: AlertTriangle, error: XCircle };

export function ExportDialog({ onClose }: { onClose: () => void }) {
  const name = useEditor((s) => s.name);
  const print = useEditor((s) => s.print);
  const partCount = useEditor((s) => s.parts.length);
  const [format, setFormat] = useState<Format>('stl');
  const [report, setReport] = useState<PrintReport | null>(null);
  const [checking, setChecking] = useState(false);
  const [busy, setBusy] = useState(false);

  // Re-run validation whenever print settings change (debounced).
  useEffect(() => {
    if (format !== 'stl') return;
    setChecking(true);
    const id = setTimeout(() => {
      try {
        const root = monsterRoot();
        if (!root) throw new Error('Viewport not ready');
        const { geometry, report } = buildPrintMesh(root, print);
        geometry.dispose();
        setReport(report);
      } catch (err) {
        setReport(null);
        toast.error(err instanceof Error ? err.message : 'Print check failed');
      } finally {
        setChecking(false);
      }
    }, 250);
    return () => clearTimeout(id);
  }, [format, print]);

  const run = async () => {
    const root = monsterRoot();
    if (!root) return;
    setBusy(true);
    try {
      const base = slug(name);
      if (format === 'stl') {
        const { geometry } = buildPrintMesh(root, print);
        download(toSTL(geometry), `${base}-${print.heightMm}mm.stl`);
        geometry.dispose();
      } else if (format === 'glb') {
        download(await toGLB(root), `${base}.glb`);
      } else {
        download(toOBJ(root), `${base}.obj`);
      }
      toast.success(`Exported ${format.toUpperCase()}`);
    } catch (err) {
      toast.error(err instanceof Error ? err.message : 'Export failed');
    } finally {
      setBusy(false);
    }
  };

  const setPrint = useEditor.getState().setPrint;

  return (
    <Modal title="Export creature" onClose={onClose} wide>
      <div className="export">
        <div className="export__formats" role="radiogroup" aria-label="Format">
          {FORMATS.map((f) => (
            <button
              key={f.id}
              role="radio"
              aria-checked={format === f.id}
              className={`format-card${format === f.id ? ' is-active' : ''}`}
              onClick={() => setFormat(f.id)}
            >
              <f.icon size={20} />
              <b>{f.label}</b>
              <span>{f.desc}</span>
            </button>
          ))}
        </div>

        {format === 'stl' && (
          <div className="export__print">
            <div className="print-settings">
              <label className="field">
                <span className="field__label">Height</span>
                <div className="slider">
                  <input
                    type="range"
                    min={20}
                    max={250}
                    step={1}
                    value={print.heightMm}
                    onChange={(e) => setPrint({ heightMm: Number(e.target.value) })}
                  />
                  <span className="mono">{print.heightMm} mm</span>
                </div>
              </label>
              <div className="chips">
                {[32, 54, 75, 120].map((h) => (
                  <button key={h} className={`chip${print.heightMm === h ? ' is-active' : ''}`} onClick={() => setPrint({ heightMm: h })}>
                    {h === 32 ? '32 mm · tabletop' : h === 54 ? '54 mm · heroic' : h === 75 ? '75 mm · display' : '120 mm · bust scale'}
                  </button>
                ))}
              </div>
              <label className="check">
                <input type="checkbox" checked={print.base} onChange={(e) => setPrint({ base: e.target.checked })} />
                Round display base
              </label>
              {print.base && (
                <label className="field">
                  <span className="field__label">Base Ø</span>
                  <div className="slider">
                    <input
                      type="range"
                      min={20}
                      max={120}
                      step={1}
                      value={print.baseDiameterMm}
                      onChange={(e) => setPrint({ baseDiameterMm: Number(e.target.value) })}
                    />
                    <span className="mono">{print.baseDiameterMm} mm</span>
                  </div>
                </label>
              )}
            </div>

            <div className="print-report" aria-busy={checking}>
              <h3>
                Print check {checking && <Spinner small />}
              </h3>
              {report ? (
                <>
                  <dl className="stats">
                    <div>
                      <dt>Size</dt>
                      <dd className="mono">{report.sizeMm.join(' × ')} mm</dd>
                    </div>
                    <div>
                      <dt>Triangles</dt>
                      <dd className="mono">{report.triangles.toLocaleString()}</dd>
                    </div>
                    <div>
                      <dt>Parts merged</dt>
                      <dd className="mono">{report.partsMerged}</dd>
                    </div>
                    <div>
                      <dt>Shells</dt>
                      <dd className="mono">{report.shells}</dd>
                    </div>
                  </dl>
                  <ul className="issues">
                    {report.issues.map((i, k) => {
                      const I = ISSUE_ICON[i.level];
                      return (
                        <li key={k} className={`issue issue--${i.level}`}>
                          <I size={15} />
                          <span>{i.message}</span>
                        </li>
                      );
                    })}
                  </ul>
                </>
              ) : (
                !checking && <p className="muted small">Add parts to run the print check.</p>
              )}
            </div>
          </div>
        )}

        <footer className="export__foot">
          <span className="muted small">{partCount} parts · {name}</span>
          <Button variant="primary" icon={Download} busy={busy} disabled={!partCount} onClick={run}>
            Download {format.toUpperCase()}
          </Button>
        </footer>
      </div>
    </Modal>
  );
}
