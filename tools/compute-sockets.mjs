// Computes attachment sockets from the actual geometry of each published part
// and writes them into storage/assets/<category>/<id>/asset.json.
// Usage: node tools/compute-sockets.mjs      (safe to run again)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import * as THREE from 'three';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const assets = path.join(root, 'storage', 'assets');
const eyesByHead = JSON.parse(fs.readFileSync(path.join(root, 'tools', 'head-eyes.json'), 'utf8'));
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const UP = V(0, 1, 0);

function loadMesh(file) {
  const b = fs.readFileSync(file);
  const jl = b.readUInt32LE(12);
  const j = JSON.parse(b.subarray(20, 20 + jl).toString('utf8'));
  const bin = b.subarray(28 + jl);
  const view = (i) => {
    const a = j.accessors[i];
    const v = j.bufferViews[a.bufferView];
    const c = Uint8Array.from(bin.subarray(v.byteOffset, v.byteOffset + v.byteLength));
    return a.componentType === 5125 ? new Uint32Array(c.buffer) : new Float32Array(c.buffer);
  };
  const p = j.meshes[0].primitives[0];
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(view(p.attributes.POSITION), 3));
  g.setIndex(new THREE.BufferAttribute(view(p.indices), 1));
  g.computeBoundingBox();
  return new THREE.Mesh(g, new THREE.MeshBasicMaterial({ side: THREE.DoubleSide }));
}

/** First hit from outside towards `through`, coming from direction `from`. */
function hit(mesh, through, from) {
  const d = from.clone().normalize();
  const ray = new THREE.Raycaster(through.clone().addScaledVector(d, 5), d.clone().negate(), 0, 10);
  const h = ray.intersectObject(mesh)[0];
  if (!h) return null;
  const n = h.face.normal.clone();
  if (n.dot(d) < 0) n.negate();
  return { p: h.point, n };
}

const euler = (q) => {
  const e = new THREE.Euler().setFromQuaternion(q, 'XYZ');
  return [e.x, e.y, e.z].map((v) => +v.toFixed(4));
};
const grow = (n) => euler(new THREE.Quaternion().setFromUnitVectors(UP, n.clone().normalize()));
const upright = (n0) => {
  const n = n0.clone().normalize();
  const z = V(0, -1, 0.35).normalize();
  z.addScaledVector(n, -z.dot(n)).normalize();
  return euler(new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(V(0, 0, 0).crossVectors(n, z), n, z)));
};
const socket = (name, label, p, n, accepts, frame, sink = 0.01) => ({
  name,
  label,
  position: p.clone().addScaledVector(n, -sink).toArray().map((v) => +v.toFixed(4)),
  rotation: frame === 'upright' ? upright(n) : grow(n),
  accepts,
  ...(frame === 'upright' ? { upright: true } : {}),
});
const pair = (s) => {
  const base = s.name;
  const [x, y, z] = s.position;
  const [rx, ry, rz] = s.rotation;
  return [
    { ...s, name: `${base}_l`, label: `${s.label} (left)`, mirror: `${base}_r` },
    { ...s, name: `${base}_r`, label: `${s.label} (right)`, mirror: `${base}_l`, position: [-x, y, z], rotation: [rx, -ry, -rz] },
  ];
};
const soften = (n, dir, k) => n.clone().multiplyScalar(1 - k).addScaledVector(dir.clone().normalize(), k).normalize();

function headSockets(id, mesh) {
  const out = [];
  const bb = mesh.geometry.boundingBox;
  const pos = mesh.geometry.getAttribute('position');
  let spec = eyesByHead[id];
  let e = spec?.pos ? V(spec.pos[0], spec.pos[2], -spec.pos[1]) : Array.isArray(spec) ? V(spec[0][0] || 0.07, spec[0][2], -spec[0][1]) : null;
  if (e && e.x < 0.03) e.x = 0.07;
  if (!e) {
    const y = bb.min.y + (bb.max.y - bb.min.y) * 0.62;
    const h = hit(mesh, V(bb.max.x * 0.4, y, 0), V(0, 0, 1));
    e = h ? h.p : V(0.07, y, 0.1);
  }
  const eyeDir = V(e.x, 0.02, e.z + 0.05).normalize();
  const eh = hit(mesh, e, eyeDir);
  if (eh) out.push(...pair(socket('eye', 'Eye', eh.p, soften(eh.n, eyeDir, 0.75), ['eyes'], 'upright', 0.012)));

  const crown = hit(mesh, V(0, 0, 0.01), UP);
  if (crown) out.push(socket('crown', 'Crown', crown.p, soften(crown.n, UP, 0.8), ['horns', 'fins', 'armor', 'accessories', 'spikes', 'special', 'eyes'], 'grow', 0.015));
  const hx = Math.max(0.045, e.x * 0.75);
  const hornDir = V(0.35, 1, 0);
  const horn = hit(mesh, V(hx, e.y, 0.0), hornDir);
  if (horn) out.push(...pair(socket('horn', 'Horn', horn.p, soften(horn.n, hornDir, 0.8), ['horns', 'ears', 'spikes', 'eyes', 'special'], 'grow', 0.015)));
  const earDir = V(1, 0.35, -0.1);
  const ear = hit(mesh, V(0, e.y + 0.02, -0.05), earDir);
  if (ear) out.push(...pair(socket('ear', 'Ear', ear.p, soften(ear.n, earDir, 0.7), ['ears', 'fins', 'special', 'horns', 'spikes'], 'upright', 0.015)));

  // Snout tip: the most forward point of the upper face.
  let tip = null;
  for (let i = 0; i < pos.count; i++) {
    if (Math.abs(pos.getX(i)) > 0.03 || pos.getY(i) < e.y - 0.14 || pos.getY(i) > e.y + 0.06) continue;
    if (!tip || pos.getZ(i) > tip.z) tip = V(pos.getX(i), pos.getY(i), pos.getZ(i));
  }
  const F = V(0, 0, 1);
  if (tip) {
    const nose = hit(mesh, V(0, tip.y, 0), F);
    if (nose) out.push(socket('nose', 'Nose', nose.p, soften(nose.n, V(0, 0.25, 1), 0.7), ['nose', 'horns', 'eyes'], 'upright', 0.012));
    const mouth = hit(mesh, V(0, tip.y - 0.06, 0), F);
    if (mouth) out.push(socket('mouth', 'Mouth', mouth.p, soften(mouth.n, F, 0.8), ['mouth'], 'upright', 0.02));
  }
  const brow = hit(mesh, V(0, e.y + 0.055, 0), F) ?? hit(mesh, V(0, e.y + 0.02, 0), F);
  if (brow) out.push(socket('brow', 'Forehead', brow.p, soften(brow.n, V(0, 0.5, 1), 0.6), ['eyes', 'horns', 'special', 'mouth'], 'upright', 0.012));
  const back = V(0, 0.45, -1);
  const nape = hit(mesh, V(0, e.y - 0.02, -0.02), back);
  if (nape) out.push(socket('nape', 'Nape', nape.p, soften(nape.n, back, 0.6), ['fins', 'spikes', 'special'], 'grow', 0.012));
  return out;
}

const centroid = (pos, keep) => {
  const c = V(0, 0, 0);
  let n = 0;
  for (let i = 0; i < pos.count; i++) {
    const v = V(pos.getX(i), pos.getY(i), pos.getZ(i));
    if (keep(v)) { c.add(v); n++; }
  }
  return n ? c.divideScalar(n) : null;
};

function handSocket(mesh) {
  const bb = mesh.geometry.boundingBox;
  const h = bb.max.y - bb.min.y;
  const c = centroid(mesh.geometry.getAttribute('position'), (v) => v.y < bb.min.y + h * 0.14);
  return [{ name: 'hand', label: 'Hand', position: c.toArray().map((v) => +v.toFixed(4)), rotation: [1.05, 0, 0], accepts: ['accessories', 'special', 'eyes', 'mouth'] }];
}

function tailSocket(mesh) {
  const pos = mesh.geometry.getAttribute('position');
  let tip = V(0, 0, 0);
  for (let i = 0; i < pos.count; i++) {
    const v = V(pos.getX(i), pos.getY(i), pos.getZ(i));
    if (v.lengthSq() > tip.lengthSq()) tip = v;
  }
  const L = tip.length();
  const c = centroid(pos, (v) => v.distanceTo(tip) > L * 0.08 && v.distanceTo(tip) < L * 0.16) ?? V(0, 0, 0);
  const d = tip.clone().sub(c).normalize();
  return [socket('tip', 'Tail tip', tip, d, ['special', 'spikes', 'eyes', 'mouth', 'accessories', 'fins'], 'grow', 0.05)];
}

function bodySockets(mesh, old) {
  const pos = mesh.geometry.getAttribute('position');
  mesh.geometry.computeVertexNormals();
  const nor = mesh.geometry.getAttribute('normal');
  const normalNear = (p, r) => {
    const n = V(0, 0, 0);
    for (let i = 0; i < pos.count; i++) if (V(pos.getX(i), pos.getY(i), pos.getZ(i)).distanceTo(p) < r) n.add(V(nor.getX(i), nor.getY(i), nor.getZ(i)));
    n.x = 0;
    return n.lengthSq() > 1e-6 ? n.normalize() : null;
  };
  return old.map((s) => {
    if (s.name !== 'spine' && s.name !== 'chest') return s;
    const p = V(...s.position);
    const n = normalNear(p, 0.3);
    if (!n) return s;
    const h = hit(mesh, p, n);
    const at = h && h.p.distanceTo(p) < 0.4 ? h.p : p;
    if (s.name === 'chest') return { ...socket('chest', 'Chest', at, n, [...new Set([...s.accepts, 'eyes', 'mouth'])], 'upright', 0.01) };
    // Fronts of dorsal strips point towards the head (forwards on four legs, upwards on two).
    return { ...socket('spine', 'Spine', at, n, [...new Set([...s.accepts, 'fins', 'eyes', 'mouth'])], 'grow', 0.01) };
  });
}

const FRONT = /^mf_armor_(001|002|003|007|01[1-9]|02\d|030)$|^mf_accessory_(011|012|019|028)$|^mf_special_(014|016|017|018|035)$/;
const PREFERS = [
  [/^mf_accessory_(00[1-9]|010|011|012)$/, ['hand']],
  [/^mf_accessory_(016|013)$|^mf_special_026$|^mf_armor_008$/, ['collar']],
  [/^mf_armor_006$|^mf_special_008$/, ['crown']],
  [/^mf_accessory_(02[1-8])$|^mf_special_(02[2-9]|03[0-4]|009|010|005)$|^mf_armor_002$/, ['spine']],
  [/^mf_accessory_029$|^mf_accessory_030$|^mf_armor_(001|029)$/, ['chest']],
  [/^mf_special_020$/, ['ear_l']],
  [/^mf_special_(003|019|016|017|018)$/, ['brow']],
];

const count = {};
for (const cat of fs.readdirSync(assets)) {
  for (const id of fs.readdirSync(path.join(assets, cat))) {
    const file = path.join(assets, cat, id, 'asset.json');
    if (!fs.existsSync(file)) continue;
    const m = JSON.parse(fs.readFileSync(file, 'utf8'));
    const mesh = () => loadMesh(path.join(assets, cat, id, m.model));
    if (cat === 'head') m.sockets = headSockets(id, mesh());
    else if (cat === 'arms') m.sockets = handSocket(mesh());
    else if (cat === 'tail') m.sockets = tailSocket(mesh());
    else if (cat === 'body') m.sockets = bodySockets(mesh(), m.sockets);
    if (!m.mount && FRONT.test(id)) m.mount = 'front';
    // The curved chest plates are sculpted round a small chest: enlarge them and hold them clear of the body.
    // Older parts that look along +Z; sculpting them again resets this.
    if (/^mf_(accessory_028|armor_0(01|12|14|17|18|24|27|29)|special_01[67])$/.test(id)) m.mount = 'front';
    if (/^mf_armor_0(3[1-9]|4[0-8])$/.test(id)) { m.defaultScale = 1.35; m.anchor = [0, 0, -0.06]; }
    if (/^mf_armor_0(5[7-9]|6\d|7[0-6])$/.test(id)) { m.defaultScale = 1.1; m.anchor = [0, 0, -0.06]; }
    for (const [re, names] of PREFERS) if (re.test(id)) m.prefers = names;
    m.license = 'CC-BY-4.0';
    count[cat] = (count[cat] ?? 0) + m.sockets.length;
    fs.writeFileSync(file, JSON.stringify(m, null, 2));
  }
}
console.log('sockets per category:', count);