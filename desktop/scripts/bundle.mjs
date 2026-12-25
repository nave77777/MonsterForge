// Bundles the Express server (apps/server/src/desktop.ts) into one ESM file the
// Electron main process imports in-process. Prisma is left out: the desktop app
// always uses the file-backed database in the user's AppData folder.
import { build } from 'esbuild';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, '..', '..');

await build({
  entryPoints: [path.join(root, 'apps/server/src/desktop.ts')],
  outfile: path.join(here, '..', 'app', 'server.mjs'),
  // Relative paths only: otherwise esbuild writes this computer's folder names (and the
  // Windows user name) into comments in the shipped file.
  absWorkingDir: root,
  preserveSymlinks: true,
  bundle: true,
  platform: 'node',
  format: 'esm',
  target: 'node20',
  // Not `external`: esbuild hoists the import to the top of the bundle, so the app
  // would fail at startup wherever node_modules/@prisma/client is not on the path
  // (i.e. every real install). Swap in a stub that only fails if Prisma is used.
  plugins: [
    {
      name: 'stub-prisma',
      setup(b) {
        b.onResolve({ filter: /^\.?prisma\/client$|^@prisma\/client$/ }, (args) => ({ path: args.path, namespace: 'prisma-stub' }));
        b.onLoad({ filter: /.*/, namespace: 'prisma-stub' }, () => ({
          contents: [
            "const fail = () => { throw new Error('PostgreSQL is not available in the desktop app'); };",
            'export class PrismaClient { constructor() { fail(); } }',
            'export const Prisma = new Proxy({}, { get: fail });',
          ].join('\n'),
          loader: 'js',
        }));
      },
    },
  ],
  banner: {
    js: [
      "import { createRequire as __mfCreateRequire } from 'node:module';",
      "import { fileURLToPath as __mfFileURLToPath } from 'node:url';",
      "import { dirname as __mfDirname } from 'node:path';",
      'const require = __mfCreateRequire(import.meta.url);',
      'const __filename = __mfFileURLToPath(import.meta.url);',
      'const __dirname = __mfDirname(__filename);',
    ].join('\n'),
  },
  logLevel: 'info',
});

// The legal documents for the desktop edition are read from disk at start; ship them next to the bundle.
const draftsOut = path.join(here, '..', 'app', 'legal-drafts');
fs.rmSync(draftsOut, { recursive: true, force: true });
fs.cpSync(path.join(root, 'apps/server/src/privacy/legal/desktop'), draftsOut, { recursive: true });
for (const f of ['LICENSE', 'LICENSE-ASSETS.md', 'THIRD_PARTY_NOTICES.txt']) fs.copyFileSync(path.join(root, f), path.join(here, '..', 'app', f));
console.log(`copied legal documents → ${path.relative(process.cwd(), draftsOut)}`);
