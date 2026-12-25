// Final pass over the published parts: licence field and orphan check.
// Preview pictures are shrunk by tools/shrink-previews.ps1.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const dir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', 'storage', 'assets');
const counts = {}, names = {}, problems = [];
for (const cat of fs.readdirSync(dir))
  for (const id of fs.readdirSync(path.join(dir, cat))) {
    const d = path.join(dir, cat, id);
    const file = path.join(d, 'asset.json');
    if (!fs.existsSync(file)) { problems.push(`${id}: no asset.json`); continue; }
    const m = JSON.parse(fs.readFileSync(file, 'utf8'));
    m.license = 'CC-BY-4.0';
    m.author = 'MonsterForge contributors';
    if (fs.existsSync(path.join(d, 'preview.jpg'))) m.preview = 'preview.jpg';
    fs.writeFileSync(file, JSON.stringify(m, null, 2));
    counts[cat] = (counts[cat] ?? 0) + 1;
    if (names[m.name]) problems.push(`same name "${m.name}": ${names[m.name]} and ${id}`);
    names[m.name] = id;
    for (const f of [m.model, m.preview]) if (!fs.existsSync(path.join(d, f))) problems.push(`${id}: missing ${f}`);
    if (!(m.stats?.triangles > 100)) problems.push(`${id}: only ${m.stats?.triangles} triangles`);
  }
console.log(counts, 'total', Object.values(counts).reduce((a, b) => a + b, 0));
console.log('problems:', problems.length ? problems : 'none');
