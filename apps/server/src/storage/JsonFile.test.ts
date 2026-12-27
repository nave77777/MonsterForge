import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import test from 'node:test';
import { JsonFile } from './JsonFile.js';

const busy = () => Object.assign(new Error('busy'), { code: 'EPERM' });

async function setup(failRenames: number, retryMs: number[]) {
  const dir = await fs.mkdtemp(path.join(os.tmpdir(), 'mf-json-'));
  const file = path.join(dir, 'db.json');
  const s = { value: 0, fail: failRenames, renames: 0 };
  const io = {
    mkdir: fs.mkdir,
    writeFile: fs.writeFile,
    rename: async (a: string, b: string) => {
      s.renames++;
      if (s.fail > 0) {
        s.fail--;
        throw busy();
      }
      await fs.rename(a, b);
    },
  } as unknown as ConstructorParameters<typeof JsonFile>[2];
  return { s, json: new JsonFile(file, () => JSON.stringify(s.value), io, retryMs), read: async () => JSON.parse(await fs.readFile(file, 'utf8')), clean: () => fs.rm(dir, { recursive: true }) };
}

test('a file that is busy for a moment is retried', async () => {
  const t = await setup(2, [1, 1, 1]);
  t.s.value = 7;
  await t.json.save();
  assert.equal(await t.read(), 7);
  await t.clean();
});

test('a failed save does not block the ones after it', async () => {
  const t = await setup(1, []);
  t.s.value = 1;
  await assert.rejects(t.json.save(), { code: 'EPERM' });
  t.s.value = 2;
  await t.json.save();
  assert.equal(await t.read(), 2);
  await t.clean();
});

test('a save queued behind a failing one still reaches the disk', async () => {
  const t = await setup(1, []);
  const first = t.json.save();
  t.s.value = 5;
  const second = t.json.save();
  await assert.rejects(first);
  await second;
  assert.equal(await t.read(), 5);
  await t.clean();
});

test('closing saves what an earlier failure left behind', async () => {
  const t = await setup(1, []);
  t.s.value = 9;
  await assert.rejects(t.json.save());
  await t.json.close();
  assert.equal(await t.read(), 9);
  await t.clean();
});

test('many saves at once share writes and keep the last value', async () => {
  const t = await setup(0, []);
  await Promise.all(Array.from({ length: 200 }, (_, i) => ((t.s.value = i), t.json.save())));
  assert.equal(await t.read(), 199);
  assert.ok(t.s.renames <= 3, `${t.s.renames} writes`);
  await t.json.close();
  await t.clean();
});

test('writes never overlap, whenever the saves arrive', async () => {
  const dir = await fs.mkdtemp(path.join(os.tmpdir(), 'mf-json-'));
  const file = path.join(dir, 'db.json');
  let value = 0;
  let active = 0;
  let most = 0;
  const io = {
    mkdir: async () => undefined,
    writeFile: async (f: string, text: string) => {
      most = Math.max(most, ++active);
      await fs.writeFile(f, text);
    },
    rename: async (a: string, b: string) => {
      await fs.rename(a, b);
      active--;
    },
  } as unknown as ConstructorParameters<typeof JsonFile>[2];
  const json = new JsonFile(file, () => JSON.stringify(value), io, []);
  const saver = async () => {
    for (let i = 0; i < 40; i++) {
      value++;
      await json.save();
      for (let k = 0; k < i % 5; k++) await null;
    }
  };
  await Promise.all([saver(), saver(), saver()]);
  await json.close();
  assert.equal(most, 1);
  assert.equal(JSON.parse(await fs.readFile(file, 'utf8')), value);
  await fs.rm(dir, { recursive: true });
});
