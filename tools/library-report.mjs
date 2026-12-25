// MonsterForge library QC: verifies every required asset and writes the final report.
// Usage: node tools/library-report.mjs
import fs from 'node:fs';
import path from 'node:path';

const LIB = path.resolve('MonsterForge');
const SPEC = { HEAD: 40, BODY: 30, LEG: 25, ARM: 20, WING: 20, TAIL: 20, SPECIAL: 35, ARMOR: 30, ACCESSORY: 30 };
const REQUIRED_META = ['id', 'name', 'category', 'subcategory', 'description', 'style', 'supported_printers', 'dimensions_mm',
  'polygon_count', 'material_names', 'origin', 'pivot', 'recommended_attachment_area', 'printability_status',
  'validation_warnings', 'source_file', 'browser_file', 'print_file', 'preview_file'];

const ids = Object.entries(SPEC).flatMap(([k, n]) => Array.from({ length: n }, (_, i) => `MF_${k}_${String(i + 1).padStart(3, '0')}`));
const size = (p) => (fs.existsSync(p) ? fs.statSync(p).size : 0);

const rows = [];
const problems = [];
for (const id of ids) {
  const files = {
    blend: path.join(LIB, 'Source', `${id}.blend`),
    glb: path.join(LIB, 'Exports', `${id}.glb`),
    stl: path.join(LIB, 'Exports', `${id}.stl`),
    png: path.join(LIB, 'Previews', `${id}.png`),
    json: path.join(LIB, 'Metadata', `${id}.json`),
  };
  const present = Object.fromEntries(Object.entries(files).map(([k, p]) => [k, size(p) > 0]));
  let meta = null;
  let metaError = null;
  if (present.json) {
    try {
      meta = JSON.parse(fs.readFileSync(files.json, 'utf8'));
      const missing = REQUIRED_META.filter((k) => !(k in meta));
      if (missing.length) metaError = `missing fields: ${missing.join(', ')}`;
    } catch (e) {
      metaError = `invalid JSON: ${e.message}`;
    }
  }
  let validation = null;
  const vp = path.join(LIB, 'Validation', `${id}.json`);
  if (size(vp)) validation = JSON.parse(fs.readFileSync(vp, 'utf8'));
  // GLB magic check.
  let glbOk = false;
  if (present.glb) {
    const fd = fs.openSync(files.glb, 'r');
    const b = Buffer.alloc(4);
    fs.readSync(fd, b, 0, 4, 0);
    fs.closeSync(fd);
    glbOk = b.toString('ascii') === 'glTF';
  }
  const complete = Object.values(present).every(Boolean) && !metaError && glbOk;
  if (!complete) problems.push({ id, present, metaError, glbOk });
  const revisions = fs.existsSync(path.join(LIB, 'Archive', id)) ? fs.readdirSync(path.join(LIB, 'Archive', id)).length : 0;
  rows.push({
    id,
    name: meta?.name ?? null,
    category: meta?.category ?? null,
    complete,
    files: present,
    printability_status: validation?.printability_status ?? null,
    watertight: validation?.watertight ?? null,
    shells: validation?.shells ?? null,
    self_intersecting_pairs: validation?.self_intersecting_pairs ?? null,
    resin: validation?.profiles?.resin_standard?.status ?? null,
    fdm: validation?.profiles?.['fdm_0.4mm']?.status ?? null,
    tris_browser: meta?.polygon_count?.browser ?? null,
    tris_print: meta?.polygon_count?.print ?? null,
    dimensions_mm: meta?.dimensions_mm ?? null,
    warnings: validation?.warnings ?? [],
    repairs_applied: validation?.repairs_applied ?? [],
    proposed_repairs: validation?.proposed_repairs ?? [],
    archived_revisions: revisions,
  });
}

const count = (f) => rows.filter(f).length;
const byCat = Object.keys(SPEC).map((k) => {
  const r = rows.filter((x) => x.id.startsWith(`MF_${k}_`));
  return `| ${k} | ${SPEC[k]} | ${r.filter((x) => x.complete).length} | ${r.filter((x) => x.printability_status === 'printable').length} | ${r.filter((x) => x.printability_status === 'needs_review').length} |`;
});

fs.mkdirSync(path.join(LIB, 'Reports'), { recursive: true });
fs.writeFileSync(path.join(LIB, 'library_index.json'), JSON.stringify({ generated: new Date().toISOString(), total: ids.length, assets: rows }, null, 2));

const md = `# MonsterForge asset library — production report

Generated ${new Date().toISOString()} by \`tools/library-report.mjs\` (counts read from the files on disk).

## Summary

- Required assets: **${ids.length}**
- Complete (all 5 files present, metadata valid, GLB header valid): **${count((r) => r.complete)}**
- Validation status \`printable\` (watertight, single shell, resin profile not failing): **${count((r) => r.printability_status === 'printable')}**
- Validation status \`needs_review\`: **${count((r) => r.printability_status === 'needs_review')}**
- Watertight print meshes: **${count((r) => r.watertight === true)}**
- Resin profile pass / warning / fail: ${count((r) => r.resin === 'pass')} / ${count((r) => r.resin === 'warning')} / ${count((r) => r.resin === 'fail')}
- FDM 0.4 mm profile pass / warning / fail: ${count((r) => r.fdm === 'pass')} / ${count((r) => r.fdm === 'warning')} / ${count((r) => r.fdm === 'fail')}
- Assets with archived earlier revisions: ${count((r) => r.archived_revisions > 0)}

| Category | Required | Complete | Printable | Needs review |
|---|---|---|---|---|
${byCat.join('\n')}

## How the assets were made

Every asset was generated inside Blender ${'5.3'} through Blender MCP: a volumetric (signed-distance) sculpt of
the part's anatomy is meshed with OpenVDB, decimated adaptively into a print mesh (≤60k triangles) and a browser
mesh (≤16k triangles), validated with bmesh/BVH checks, and exported (.blend, .glb, .stl in millimetres, .png, .json).
Reference scale: 1 editor unit = 25 mm (75 mm creature). Quality matches the approved ogre-head test; it is a
procedural sculpt, not hand-brushed ZBrush-level detail.

## Incomplete assets

${problems.length ? problems.map((p) => `- ${p.id}: files ${JSON.stringify(p.present)}${p.metaError ? `; ${p.metaError}` : ''}${p.glbOk ? '' : '; GLB missing/invalid'}`).join('\n') : 'None.'}

## Assets needing review

${rows.filter((r) => r.printability_status === 'needs_review').map((r) => `- **${r.id}** ${r.name ?? ''}: ${r.warnings.join('; ')}${r.proposed_repairs.length ? ` — proposed: ${r.proposed_repairs.join(' ')}` : ''}`).join('\n') || 'None.'}
`;
fs.writeFileSync(path.join(LIB, 'Reports', 'FINAL_REPORT.md'), md);
console.log(md.split('## How')[0]);
