// Copies the public source (nothing private, nothing generated) into
// release/MonsterForge-source-<version>/ and refuses to finish if personal data
// is found. Usage: node tools/pack-source.mjs [word-that-must-not-appear ...]
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const { version } = JSON.parse(fs.readFileSync(path.join(root, 'package.json'), 'utf8'));
const out = path.join(root, 'release', `MonsterForge-source-${version}`);
// Keep .git: the folder is the clone that gets pushed to GitHub.
if (fs.existsSync(out)) for (const f of fs.readdirSync(out)) if (f !== '.git') fs.rmSync(path.join(out, f), { recursive: true, force: true });

const INCLUDE = [
  '.github', '.gitignore', 'README.md', 'LICENSE', 'LICENSE-ASSETS.md', 'THIRD_PARTY_NOTICES.txt', 'CONTRIBUTING.md', 'SECURITY.md',
  'package.json', 'package-lock.json', 'apps', 'packages', 'docs', 'tools', 'site', 'storage/assets',
  'desktop/app/main.mjs', 'desktop/build', 'desktop/scripts', 'desktop/package.json', 'desktop/package-lock.json',
];
const SKIP = /(^|[\\/])(node_modules|dist|__pycache__|\.env|\.ebcache|\.tmp)([\\/]|$)/;
for (const rel of INCLUDE) {
  const from = path.join(root, rel);
  if (!fs.existsSync(from)) { console.log('not found, skipped:', rel); continue; }
  fs.cpSync(from, path.join(out, rel), { recursive: true, filter: (s) => !SKIP.test(path.relative(root, s)) });
}

const words = [os.userInfo().username, root, root.replaceAll('\\', '/'), ...process.argv.slice(2)].filter((w) => w.length > 2).map((w) => w.toLowerCase());
const secret = path.join(root, 'storage', '.dev-secret');
if (fs.existsSync(secret)) words.push(fs.readFileSync(secret, 'utf8').trim().toLowerCase());
let files = 0, bytes = 0;
const bad = [];
const walk = (d) => {
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    const p = path.join(d, e.name);
    if (e.isDirectory()) { walk(p); continue; }
    const b = fs.readFileSync(p);
    files++; bytes += b.length;
    const t = b.toString('utf8').toLowerCase();
    for (const w of words) if (t.includes(w)) bad.push(path.relative(out, p));
  }
};
walk(out);
console.log(`${files} files, ${(bytes / 1e6).toFixed(1)} MB → ${path.relative(root, out)}`);
if (bad.length) { console.error('PERSONAL DATA FOUND IN:', [...new Set(bad)].slice(0, 20)); process.exit(1); }
console.log('no personal data found');
