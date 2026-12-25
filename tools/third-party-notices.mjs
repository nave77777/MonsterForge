// Collects the licence texts of every npm package that ships with MonsterForge
// (runtime dependencies only) into THIRD_PARTY_NOTICES.txt.
// Usage: node tools/third-party-notices.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const read = (p) => JSON.parse(fs.readFileSync(p, 'utf8'));
const NOT_SHIPPED = new Set(['@prisma/client']); // replaced by a stub in the desktop bundle
const found = new Map();

function resolve(name, from) {
  for (let d = from; ; d = path.dirname(d)) {
    const p = path.join(d, 'node_modules', name);
    if (fs.existsSync(path.join(p, 'package.json'))) return p;
    if (d === path.dirname(d)) return null;
  }
}
function walk(dir) {
  const pkg = read(path.join(dir, 'package.json'));
  for (const name of Object.keys({ ...pkg.dependencies, ...(pkg.peerDependencies ?? {}) })) {
    if (name.startsWith('@monsterforge/') || name.startsWith('@types/') || NOT_SHIPPED.has(name)) continue;
    const p = resolve(name, dir);
    if (!p) continue;
    const real = fs.realpathSync(p);
    if (found.has(real)) continue;
    const m = read(path.join(real, 'package.json'));
    const file = fs.readdirSync(real).find((f) => /^(licen[cs]e|copying)/i.test(f) && fs.statSync(path.join(real, f)).isFile());
    found.set(real, {
      name: m.name,
      version: m.version,
      license: typeof m.license === 'string' ? m.license : (m.license?.type ?? m.licenses?.map((l) => l.type).join(' OR ') ?? 'see text'),
      author: typeof m.author === 'string' ? m.author : (m.author?.name ?? ''),
      text: file ? fs.readFileSync(path.join(real, file), 'utf8').trim() : null,
    });
    walk(real);
  }
}
for (const w of ['apps/web', 'apps/server', 'packages/shared']) walk(path.join(root, w));

const list = [...found.values()].sort((a, b) => a.name.localeCompare(b.name));
const line = '='.repeat(78);
const out = [
  'THIRD-PARTY NOTICES',
  '',
  'MonsterForge includes or is built with the open-source packages below.',
  'Electron, Chromium and Node.js have their own notices in LICENSE.electron.txt',
  'and LICENSES.chromium.html in the program folder.',
  '',
  ...list.flatMap((p) => [
    line,
    `${p.name} ${p.version} - ${p.license}`,
    line,
    '',
    p.text ?? `Licensed under ${p.license}.${p.author ? ` Copyright ${p.author.replace(/\s*<[^>]*>/, '')}.` : ''}`,
    '',
  ]),
].join('\n');
fs.writeFileSync(path.join(root, 'THIRD_PARTY_NOTICES.txt'), out);

const by = {};
for (const p of list) by[p.license] = (by[p.license] ?? 0) + 1;
console.log(`${list.length} packages`, by);
const copyleft = list.filter((p) => /GPL|SSPL|CC-BY-NC|UNLICENSED/i.test(p.license));
console.log('needs attention:', copyleft.map((p) => `${p.name} (${p.license})`).join(', ') || 'none');
console.log('no licence file:', list.filter((p) => !p.text).map((p) => `${p.name} (${p.license})`).join(', ') || 'none');
