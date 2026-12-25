/**
 * Regression test: parts must stay on the creature however many are added.
 * (They used to move further away with every part once the sockets were full.)
 * Run from the repository root:  node --import tsx --test apps/web/src/editor/tests/placement.test.ts
 */
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { describe, it } from 'node:test';
import { fileURLToPath } from 'node:url';
import { AssetManifestSchema, type AssetRecord, type PartInstance } from '@monsterforge/shared';
import { placePart } from '../assemble';
import { TEMPLATES, assembleTemplate } from '../templates';

const dir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../../../../storage/assets');
const catalog: Record<string, AssetRecord> = {};
for (const cat of fs.readdirSync(dir))
  for (const id of fs.readdirSync(path.join(dir, cat))) {
    const f = path.join(dir, cat, id, 'asset.json');
    if (fs.existsSync(f)) catalog[id] = AssetManifestSchema.parse(JSON.parse(fs.readFileSync(f, 'utf8'))) as unknown as AssetRecord;
  }
const all = Object.values(catalog);
const bodies = all.filter((a) => a.category === 'body');
const samples = [...new Set(all.map((a) => a.category))].filter((c) => c !== 'body').flatMap((c) => all.filter((a) => a.category === c).slice(0, 3));

describe('part placement', () => {
  it('keeps every part attached and near a socket, on every body, after 300+ additions', () => {
    for (const body of bodies) {
      for (const select of ['last', 'none'] as const) {
        let parts: PartInstance[] = [];
        const add = (a: AssetRecord) => {
          const r = placePart(parts, catalog, a, { mirror: true, preferred: select === 'last' ? parts.at(-1)?.uid : null });
          parts = [...parts, ...r.added];
          for (const p of r.added) {
            if (a.category === 'body') continue;
            const parent = parts.find((q) => q.uid === p.parentUid);
            assert.ok(parent, `${a.id} on ${body.id} is not attached to anything`);
            const sockets = catalog[parent.assetId].sockets;
            const d = sockets.length
              ? Math.min(...sockets.map((s) => Math.hypot(...s.position.map((v, i) => v - p.transform.position[i]))))
              : Math.hypot(...p.transform.position);
            assert.ok(d < 0.34, `${a.id} on ${body.id} is ${d.toFixed(2)} away from its socket`);
          }
        };
        add(body);
        for (let round = 0; round < 6; round++) samples.forEach(add);
      }
    }
  });

  it('puts a part exactly where it is dropped on a surface', () => {
    const { added } = placePart([], catalog, bodies[0]);
    const r = placePart(added, catalog, samples[0], { surface: { parentUid: added[0].uid, position: [0.1, 0.2, 0.3], normal: [0, 0, 1] } });
    assert.deepEqual(r.primary.transform.position, [0.1, 0.2, 0.3]);
    assert.equal(r.primary.parentUid, added[0].uid);
  });

  it('builds every starter creature with all its parts on the intended sockets', () => {
    for (const t of TEMPLATES) {
      const { parts } = assembleTemplate(t, catalog);
      for (const e of t.recipe) {
        const [id, socket] = (typeof e === 'string' ? e : e[0]).split('@');
        const mine = parts.filter((p) => p.assetId === id);
        assert.ok(mine.length, `${t.id}: ${id} is missing`);
        if (socket) assert.ok(mine.some((p) => p.socket === socket), `${t.id}: ${id} is on ${mine.map((p) => p.socket)}, not ${socket}`);
      }
      assert.equal(parts.filter((p) => !p.parentUid).length, 1, `${t.id}: loose parts`);
    }
  });
});
