/**
 * Generates the TEMPORARY demonstration asset set (30 parts across 11 categories).
 *
 * These are procedural placeholder meshes built from primitives so the editor,
 * socket system, saving and export pipeline can be exercised end-to-end. They are
 * written in exactly the format the Blender pipeline produces:
 *
 *   storage/assets/<category>/<id>/model.glb
 *   storage/assets/<category>/<id>/asset.json
 *
 * Replacing them with sculpted assets = delete these folders, drop Blender exports
 * in, and run `npm run assets:sync` (or restart the server).
 *
 * Usage: npm run assets:demo   [--clean]  (clean removes existing demo-sourced assets first)
 */
import fs from 'node:fs/promises';
import path from 'node:path';
import * as THREE from 'three';
import { mergeGeometries, mergeVertices } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import {
  AssetManifestSchema,
  type AssetManifestInput,
  type PartCategory,
  type SocketDef,
  type Vec3,
} from '@monsterforge/shared';
import { config } from '../src/config.js';
import { geometryToGlb } from './glb.js';

/* ---------------------------- geometry kit ---------------------------- */

interface Xf {
  p?: Vec3;
  r?: Vec3;
  s?: Vec3 | number;
}

function xf<T extends THREE.BufferGeometry>(g: T, x: Xf = {}): T {
  const s = typeof x.s === 'number' ? [x.s, x.s, x.s] : (x.s ?? [1, 1, 1]);
  g.applyMatrix4(
    new THREE.Matrix4().compose(
      new THREE.Vector3(...(x.p ?? [0, 0, 0])),
      new THREE.Quaternion().setFromEuler(new THREE.Euler(...(x.r ?? [0, 0, 0]))),
      new THREE.Vector3(s[0], s[1], s[2]),
    ),
  );
  return g;
}

const sphere = (r: number, x?: Xf) => xf(new THREE.SphereGeometry(r, 36, 24), x);
const capsule = (r: number, len: number, x?: Xf) => xf(new THREE.CapsuleGeometry(r, len, 10, 24), x);
const cone = (r: number, h: number, x?: Xf) => xf(new THREE.ConeGeometry(r, h, 24, 2), x);
const cyl = (rt: number, rb: number, h: number, x?: Xf) => xf(new THREE.CylinderGeometry(rt, rb, h, 24, 2), x);
const torus = (R: number, r: number, arc = Math.PI * 2, x?: Xf) =>
  xf(new THREE.TorusGeometry(R, r, 14, 48, arc), x);

/** Tapered tube along a smooth curve, capped with spheres. */
function tube(points: Vec3[], r0: number, r1: number, x?: Xf): THREE.BufferGeometry[] {
  const curve = new THREE.CatmullRomCurve3(points.map((p) => new THREE.Vector3(...p)));
  const T = 56;
  const R = 16;
  const g = new THREE.TubeGeometry(curve, T, 1, R, false);
  const pos = g.attributes.position;
  const v = new THREE.Vector3();
  for (let i = 0; i <= T; i++) {
    const c = curve.getPointAt(i / T);
    const rad = r0 + (r1 - r0) * (i / T);
    for (let j = 0; j <= R; j++) {
      const k = i * (R + 1) + j;
      v.fromBufferAttribute(pos, k).sub(c).multiplyScalar(rad).add(c);
      pos.setXYZ(k, v.x, v.y, v.z);
    }
  }
  g.computeVertexNormals();
  const start = curve.getPointAt(0);
  const end = curve.getPointAt(1);
  return [
    xf(g, x),
    sphere(r0, { p: [start.x, start.y, start.z] }).applyMatrix4(matrixOf(x)),
    sphere(Math.max(r1, 0.004), { p: [end.x, end.y, end.z] }).applyMatrix4(matrixOf(x)),
  ];
}

function matrixOf(x: Xf = {}) {
  const s = typeof x.s === 'number' ? [x.s, x.s, x.s] : (x.s ?? [1, 1, 1]);
  return new THREE.Matrix4().compose(
    new THREE.Vector3(...(x.p ?? [0, 0, 0])),
    new THREE.Quaternion().setFromEuler(new THREE.Euler(...(x.r ?? [0, 0, 0]))),
    new THREE.Vector3(s[0], s[1], s[2]),
  );
}

/** Flat membrane from a 2D outline (XY plane), extruded along Z. */
function membrane(outline: [number, number][], depth: number, x?: Xf) {
  const shape = new THREE.Shape(outline.map(([a, b]) => new THREE.Vector2(a, b)));
  const g = new THREE.ExtrudeGeometry(shape, {
    depth,
    bevelEnabled: true,
    bevelThickness: depth * 0.4,
    bevelSize: depth * 0.4,
    bevelSegments: 2,
    curveSegments: 24,
  });
  g.translate(0, 0, -depth / 2);
  return xf(g, x);
}

type G = THREE.BufferGeometry | THREE.BufferGeometry[];

function build(...parts: G[]) {
  const list = parts.flat().map((g) => {
    const n = g.index ? g.toNonIndexed() : g.clone();
    for (const key of Object.keys(n.attributes)) if (key !== 'position' && key !== 'normal') n.deleteAttribute(key);
    n.clearGroups();
    return n;
  });
  const merged = mergeGeometries(list, false);
  if (!merged) throw new Error('merge failed');
  const welded = mergeVertices(merged, 1e-4);
  welded.computeBoundingBox();
  return welded;
}

/* ------------------------------ sockets ------------------------------- */

const S = (name: string, position: Vec3, accepts: PartCategory[], rotation: Vec3 = [0, 0, 0], mirror?: string): SocketDef => ({
  name,
  position,
  rotation,
  accepts,
  ...(mirror ? { mirror } : {}),
});

const pair = (base: string, p: Vec3, accepts: PartCategory[], r: Vec3 = [0, 0, 0]): SocketDef[] => [
  S(`${base}_l`, p, accepts, r, `${base}_r`),
  S(`${base}_r`, [-p[0], p[1], p[2]], accepts, [r[0], -r[1], -r[2]], `${base}_l`),
];

interface BodyLayout {
  neck: Vec3;
  neckRot?: Vec3;
  arm: Vec3;
  armRot?: Vec3;
  leg: Vec3;
  tail: Vec3;
  tailRot?: Vec3;
  wing: Vec3;
  spine: Vec3;
  chest: Vec3;
  collar: Vec3;
}

const bodySockets = (b: BodyLayout): SocketDef[] => [
  S('neck', b.neck, ['head'], b.neckRot),
  ...pair('arm', b.arm, ['arms'], b.armRot ?? [0, 0, 0.35]),
  ...pair('leg', b.leg, ['legs']),
  S('tail', b.tail, ['tail'], b.tailRot ?? [-0.25, 0, 0]),
  ...pair('wing', b.wing, ['wings'], [0, -0.35, 0.2]),
  S('spine', b.spine, ['spikes', 'accessories']),
  S('chest', b.chest, ['accessories', 'spikes']),
  S('collar', b.collar, ['accessories']),
];

const headSockets = (eye: Vec3 | null, cyclopsEye: Vec3 | null, mouth: Vec3, horn: Vec3, hornRot: Vec3, crown: Vec3): SocketDef[] => [
  ...(eye ? pair('eye', eye, ['eyes']) : []),
  ...(cyclopsEye ? [S('eye_c', cyclopsEye, ['eyes'])] : []),
  S('mouth', mouth, ['mouth']),
  ...pair('horn', horn, ['horns'], hornRot),
  S('crown', crown, ['horns', 'accessories']),
];

/* ------------------------------- catalog ------------------------------ */

interface Def {
  manifest: Omit<AssetManifestInput, 'model' | 'source' | 'stats'>;
  geometry: () => THREE.BufferGeometry;
}

const PI = Math.PI;

const DEFS: Def[] = [
  /* ------------------------------- bodies ------------------------------ */
  {
    manifest: {
      id: 'brute_torso',
      name: 'Brute Torso',
      category: 'body',
      description: 'Barrel-chested torso with heavy shoulders. A sturdy base for ogres and trolls.',
      tags: ['ogre', 'heavy', 'humanoid'],
      defaultMaterial: 'flesh',
      mirrorable: false,
      sockets: bodySockets({
        neck: [0, 0.72, 0.05],
        arm: [0.74, 0.36, 0],
        leg: [0.32, -0.62, 0],
        tail: [0, -0.35, -0.45],
        wing: [0.3, 0.42, -0.42],
        spine: [0, 0.5, -0.45],
        chest: [0, 0.2, 0.52],
        collar: [0, 0.6, 0.02],
      }),
    },
    geometry: () =>
      build(
        sphere(0.62, { s: [1.05, 1.15, 0.85] }),
        sphere(0.45, { p: [0, -0.3, 0.12] }),
        sphere(0.3, { p: [0.55, 0.35, 0] }),
        sphere(0.3, { p: [-0.55, 0.35, 0] }),
      ),
  },
  {
    manifest: {
      id: 'serpent_trunk',
      name: 'Serpent Trunk',
      category: 'body',
      description: 'Lean, upright serpentine trunk with a forward hunch.',
      tags: ['serpent', 'naga', 'lean'],
      defaultMaterial: 'scales',
      mirrorable: false,
      sockets: bodySockets({
        neck: [0, 0.92, 0.16],
        arm: [0.44, 0.45, 0.04],
        leg: [0.24, -0.6, 0],
        tail: [0, -0.52, -0.28],
        wing: [0.2, 0.52, -0.32],
        spine: [0, 0.42, -0.4],
        chest: [0, 0.3, 0.4],
        collar: [0, 0.78, 0.1],
      }),
    },
    geometry: () =>
      build(
        capsule(0.42, 0.9, { r: [0.18, 0, 0] }),
        sphere(0.3, { p: [0, 0.38, -0.2] }),
        sphere(0.36, { p: [0, -0.35, 0.02], s: [1.05, 0.9, 1] }),
      ),
  },
  {
    manifest: {
      id: 'beetle_carapace',
      name: 'Beetle Carapace',
      category: 'body',
      description: 'Wide, low armoured shell for insectoid and crustacean builds.',
      tags: ['insect', 'armor', 'shell'],
      defaultMaterial: 'chitin',
      mirrorable: false,
      sockets: bodySockets({
        neck: [0, 0.12, 0.78],
        neckRot: [1.1, 0, 0],
        arm: [0.74, 0.02, 0.38],
        armRot: [0, 0, 0.6],
        leg: [0.62, -0.25, -0.12],
        tail: [0, -0.05, -0.82],
        tailRot: [0, 0, 0],
        wing: [0.25, 0.4, -0.15],
        spine: [0, 0.46, -0.05],
        chest: [0, -0.12, 0.7],
        collar: [0, 0.1, 0.62],
      }),
    },
    geometry: () =>
      build(
        sphere(0.7, { s: [1.15, 0.65, 1.2] }),
        sphere(0.6, { p: [0, -0.14, 0], s: [1.1, 0.45, 1.1] }),
        torus(0.72, 0.035, PI, { p: [0, 0.02, 0], r: [0, PI / 2, 0], s: [1, 0.62, 1.15] }),
      ),
  },
  {
    manifest: {
      id: 'wraith_ribcage',
      name: 'Wraith Ribcage',
      category: 'body',
      description: 'Hollow spine and ribs — undead, skeletal and spectral creatures.',
      tags: ['undead', 'skeleton', 'bone'],
      defaultMaterial: 'bone',
      mirrorable: false,
      sockets: bodySockets({
        neck: [0, 0.68, 0],
        arm: [0.4, 0.46, 0.02],
        leg: [0.2, -0.62, 0],
        tail: [0, -0.62, -0.12],
        wing: [0.16, 0.42, -0.2],
        spine: [0, 0.3, -0.2],
        chest: [0, 0.22, 0.32],
        collar: [0, 0.58, 0],
      }),
    },
    geometry: () =>
      build(
        cyl(0.07, 0.09, 1.3, { p: [0, 0, -0.12] }),
        sphere(0.25, { p: [0, -0.55, -0.04], s: [1.4, 0.55, 1] }),
        ...[0.45, 0.28, 0.11, -0.06].map((y, i) =>
          torus(0.3 - i * 0.025, 0.035, PI * 1.7, { p: [0, y, 0.02], r: [PI / 2, 0, PI * 0.65], s: [1.1, 1, 1] }),
        ),
      ),
  },

  /* -------------------------------- heads ------------------------------ */
  {
    manifest: {
      id: 'ogre_head',
      name: 'Ogre Head',
      category: 'head',
      description: 'Broad skull with a heavy jaw and a jutting brow ridge.',
      tags: ['ogre', 'brute'],
      defaultMaterial: 'flesh',
      mirrorable: false,
      sockets: headSockets([0.13, 0.36, 0.27], null, [0, 0.13, 0.36], [0.22, 0.55, 0.04], [0, 0, -0.5], [0, 0.63, 0]),
    },
    geometry: () =>
      build(
        sphere(0.33, { p: [0, 0.32, 0.02], s: [1.05, 0.95, 1] }),
        sphere(0.26, { p: [0, 0.14, 0.14], s: [1.2, 0.7, 1.05] }),
        capsule(0.07, 0.3, { p: [0, 0.43, 0.24], r: [0, 0, PI / 2] }),
        cyl(0.13, 0.16, 0.14, { p: [0, 0.04, 0] }),
      ),
  },
  {
    manifest: {
      id: 'reptile_skull',
      name: 'Reptile Skull',
      category: 'head',
      description: 'Long-snouted lizard head for drakes and raptors.',
      tags: ['dragon', 'lizard', 'drake'],
      defaultMaterial: 'scales',
      mirrorable: false,
      sockets: headSockets([0.15, 0.34, 0.12], null, [0, 0.13, 0.52], [0.13, 0.45, -0.1], [-0.6, 0, -0.3], [0, 0.48, -0.06]),
    },
    geometry: () =>
      build(
        sphere(0.26, { p: [0, 0.26, 0], s: [0.9, 0.85, 1.1] }),
        capsule(0.14, 0.32, { p: [0, 0.2, 0.32], r: [PI / 2, 0, 0], s: [1, 1, 0.75] }),
        cyl(0.12, 0.14, 0.14, { p: [0, 0.05, -0.02] }),
      ),
  },
  {
    manifest: {
      id: 'cyclops_dome',
      name: 'Cyclops Dome',
      category: 'head',
      description: 'Round, smooth dome with a single central eye socket.',
      tags: ['cyclops', 'round'],
      defaultMaterial: 'flesh',
      mirrorable: false,
      sockets: headSockets(null, [0, 0.42, 0.33], [0, 0.17, 0.33], [0.26, 0.6, 0], [0, 0, -0.7], [0, 0.73, 0]),
    },
    geometry: () =>
      build(
        sphere(0.37, { p: [0, 0.37, 0] }),
        sphere(0.1, { p: [0.36, 0.38, 0], s: [0.5, 1, 1] }),
        sphere(0.1, { p: [-0.36, 0.38, 0], s: [0.5, 1, 1] }),
        cyl(0.14, 0.16, 0.1, { p: [0, 0.02, 0] }),
      ),
  },

  /* -------------------------------- eyes ------------------------------- */
  {
    manifest: {
      id: 'eye_orb',
      name: 'Ember Orb',
      category: 'eyes',
      description: 'A simple glowing eyeball.',
      tags: ['glow', 'simple'],
      defaultMaterial: 'glow',
      sockets: [],
    },
    geometry: () => build(sphere(0.085, { s: [1, 1, 0.85] })),
  },
  {
    manifest: {
      id: 'eye_stalk',
      name: 'Eye Stalk',
      category: 'eyes',
      description: 'Snail-like eye on a flexible stalk.',
      tags: ['stalk', 'alien'],
      defaultMaterial: 'slime',
      sockets: [],
    },
    geometry: () =>
      build(tube([[0, 0, 0], [0, 0.12, 0.02], [0, 0.22, 0.08]], 0.03, 0.022), sphere(0.06, { p: [0, 0.24, 0.1] })),
  },
  {
    manifest: {
      id: 'compound_eye',
      name: 'Compound Eye',
      category: 'eyes',
      description: 'Faceted insect eye cluster.',
      tags: ['insect', 'faceted'],
      defaultMaterial: 'obsidian',
      sockets: [],
    },
    geometry: () =>
      build(
        sphere(0.07, { s: [1, 1, 0.8] }),
        ...Array.from({ length: 6 }, (_, i) => {
          const a = (i / 6) * PI * 2;
          return sphere(0.038, { p: [Math.cos(a) * 0.06, Math.sin(a) * 0.06, 0.03] });
        }),
      ),
  },

  /* ------------------------------- mouths ------------------------------ */
  {
    manifest: {
      id: 'tusk_pair',
      name: 'Tusk Pair',
      category: 'mouth',
      description: 'Upturned lower tusks set in a thick lip.',
      tags: ['orc', 'boar'],
      defaultMaterial: 'bone',
      mirrorable: false,
      sockets: [],
    },
    geometry: () =>
      build(
        capsule(0.045, 0.2, { r: [0, 0, PI / 2] }),
        ...tube([[0.09, 0, 0.02], [0.11, 0.08, 0.05], [0.1, 0.16, 0.03]], 0.035, 0.004),
        ...tube([[-0.09, 0, 0.02], [-0.11, 0.08, 0.05], [-0.1, 0.16, 0.03]], 0.035, 0.004),
      ),
  },
  {
    manifest: {
      id: 'mandibles',
      name: 'Mandibles',
      category: 'mouth',
      description: 'Hooked pincer jaws for insectoids.',
      tags: ['insect', 'pincer'],
      defaultMaterial: 'chitin',
      mirrorable: false,
      sockets: [],
    },
    geometry: () =>
      build(
        ...tube([[0.05, 0, 0], [0.12, 0, 0.08], [0.08, -0.01, 0.18], [0.01, -0.02, 0.2]], 0.03, 0.006),
        ...tube([[-0.05, 0, 0], [-0.12, 0, 0.08], [-0.08, -0.01, 0.18], [-0.01, -0.02, 0.2]], 0.03, 0.006),
      ),
  },

  /* -------------------------------- horns ------------------------------ */
  {
    manifest: {
      id: 'ram_horn',
      name: 'Ram Horn',
      category: 'horns',
      description: 'Ridged horn that curls back and around.',
      tags: ['curl', 'goat', 'demon'],
      defaultMaterial: 'bone',
      sockets: [],
    },
    geometry: () =>
      build(
        tube(
          Array.from({ length: 9 }, (_, i): Vec3 => {
            const t = i / 8;
            const a = t * PI * 1.5;
            const r = 0.2 * (1 - t * 0.45);
            return [t * 0.12, Math.sin(a) * r, -Math.cos(a) * r + r * 0.9 - 0.02];
          }),
          0.075,
          0.012,
        ),
      ),
  },
  {
    manifest: {
      id: 'spire_horn',
      name: 'Spire Horn',
      category: 'horns',
      description: 'Tall, gently swept-back spike.',
      tags: ['spike', 'demon'],
      defaultMaterial: 'obsidian',
      sockets: [],
    },
    geometry: () => build(tube([[0, 0, 0], [0, 0.18, -0.03], [0.02, 0.36, -0.1], [0.04, 0.48, -0.2]], 0.06, 0.004)),
  },
  {
    manifest: {
      id: 'antler',
      name: 'Branching Antler',
      category: 'horns',
      description: 'Forked antler with two tines.',
      tags: ['stag', 'forest'],
      defaultMaterial: 'bone',
      sockets: [],
    },
    geometry: () =>
      build(
        tube([[0, 0, 0], [0.05, 0.2, -0.02], [0.1, 0.42, -0.06], [0.12, 0.6, -0.1]], 0.04, 0.012),
        tube([[0.05, 0.2, -0.02], [0.13, 0.27, 0.03], [0.2, 0.35, 0.05]], 0.022, 0.008),
        tube([[0.1, 0.42, -0.06], [0.2, 0.47, -0.04], [0.27, 0.55, -0.02]], 0.018, 0.006),
      ),
  },

  /* -------------------------------- arms ------------------------------- */
  {
    manifest: {
      id: 'brute_arm',
      name: 'Brute Arm',
      category: 'arms',
      description: 'Massive arm ending in a knuckled fist.',
      tags: ['ogre', 'strong'],
      defaultMaterial: 'flesh',
      sockets: [S('hand', [0, -0.88, 0.1], ['accessories'])],
    },
    geometry: () =>
      build(
        sphere(0.17),
        capsule(0.13, 0.32, { p: [0, -0.27, 0] }),
        sphere(0.12, { p: [0, -0.48, 0] }),
        capsule(0.12, 0.26, { p: [0, -0.66, 0.05], r: [-0.15, 0, 0] }),
        sphere(0.16, { p: [0, -0.88, 0.1], s: [1, 0.9, 1.05] }),
      ),
  },
  {
    manifest: {
      id: 'claw_arm',
      name: 'Raking Claw',
      category: 'arms',
      description: 'Lean, long arm with three hooked talons.',
      tags: ['claw', 'predator'],
      defaultMaterial: 'chitin',
      sockets: [],
    },
    geometry: () =>
      build(
        sphere(0.1),
        capsule(0.065, 0.36, { p: [0, -0.24, 0] }),
        sphere(0.07, { p: [0, -0.46, 0] }),
        capsule(0.055, 0.34, { p: [0, -0.66, 0.07], r: [-0.3, 0, 0] }),
        sphere(0.07, { p: [0, -0.86, 0.13] }),
        ...[-0.05, 0, 0.05].flatMap((dx) =>
          tube([[dx, -0.88, 0.14], [dx * 1.4, -1.0, 0.2], [dx * 1.6, -1.08, 0.3]], 0.025, 0.003),
        ),
      ),
  },
  {
    manifest: {
      id: 'tentacle',
      name: 'Tentacle',
      category: 'arms',
      description: 'Sinuous tapering tentacle.',
      tags: ['squid', 'eldritch', 'slime'],
      defaultMaterial: 'slime',
      sockets: [],
    },
    geometry: () =>
      build(
        tube(
          [
            [0, 0, 0],
            [0.08, -0.25, 0.05],
            [0, -0.5, 0.12],
            [-0.06, -0.72, 0.05],
            [0.04, -0.92, 0.12],
            [0.14, -1.02, 0.2],
          ],
          0.11,
          0.015,
        ),
      ),
  },

  /* -------------------------------- legs ------------------------------- */
  {
    manifest: {
      id: 'pillar_leg',
      name: 'Pillar Leg',
      category: 'legs',
      description: 'Thick stumpy leg with a broad flat foot. Very stable on prints.',
      tags: ['heavy', 'stable'],
      defaultMaterial: 'flesh',
      sockets: [],
    },
    geometry: () =>
      build(
        sphere(0.19),
        capsule(0.17, 0.36, { p: [0, -0.3, 0] }),
        cyl(0.14, 0.16, 0.36, { p: [0, -0.66, 0.02] }),
        sphere(0.2, { p: [0, -0.9, 0.08], s: [1, 0.42, 1.4] }),
      ),
  },
  {
    manifest: {
      id: 'digitigrade_leg',
      name: 'Digitigrade Leg',
      category: 'legs',
      description: 'Reverse-knee beast leg with clawed toes.',
      tags: ['beast', 'raptor', 'werewolf'],
      defaultMaterial: 'scales',
      sockets: [],
    },
    geometry: () =>
      build(
        ...tube([[0, 0, 0], [0, -0.2, 0.12], [0, -0.38, 0.16]], 0.15, 0.09),
        ...tube([[0, -0.38, 0.16], [0, -0.6, 0.0], [0, -0.78, -0.1]], 0.085, 0.06),
        ...tube([[0, -0.78, -0.1], [0, -0.88, 0.0], [0, -0.92, 0.1]], 0.06, 0.05),
        ...[-0.05, 0, 0.05].flatMap((dx) => tube([[dx, -0.92, 0.1], [dx * 1.6, -0.94, 0.2], [dx * 1.8, -0.96, 0.27]], 0.025, 0.006)),
      ),
  },
  {
    manifest: {
      id: 'spider_leg',
      name: 'Arachnid Leg',
      category: 'legs',
      description: 'Jointed leg that arches outward before planting.',
      tags: ['spider', 'insect'],
      defaultMaterial: 'chitin',
      sockets: [],
    },
    geometry: () =>
      build(
        ...tube([[0, 0, 0], [0.22, 0.14, 0.02], [0.42, 0.18, 0.02]], 0.07, 0.05),
        sphere(0.06, { p: [0.42, 0.18, 0.02] }),
        ...tube([[0.42, 0.18, 0.02], [0.58, -0.3, 0.04], [0.66, -0.95, 0.06]], 0.05, 0.012),
      ),
  },

  /* -------------------------------- wings ------------------------------ */
  {
    manifest: {
      id: 'bat_wing',
      name: 'Bat Wing',
      category: 'wings',
      description: 'Leathery membrane stretched between finger bones.',
      tags: ['dragon', 'demon', 'bat'],
      defaultMaterial: 'flesh',
      defaultColor: '#5b3a4a',
      sockets: [],
    },
    geometry: () =>
      build(
        ...tube([[0, 0, 0], [0.35, 0.3, 0], [0.7, 0.55, 0]], 0.045, 0.03),
        ...tube([[0.7, 0.55, 0], [1.05, 0.35, 0]], 0.025, 0.008),
        ...tube([[0.7, 0.55, 0], [0.95, 0.0, 0]], 0.022, 0.008),
        ...tube([[0.7, 0.55, 0], [0.62, -0.25, 0]], 0.02, 0.008),
        membrane(
          [
            [0.02, -0.02],
            [0.7, 0.55],
            [1.05, 0.35],
            [0.86, 0.22],
            [0.95, 0.0],
            [0.76, -0.04],
            [0.62, -0.25],
            [0.35, -0.12],
          ],
          0.012,
        ),
      ),
  },
  {
    manifest: {
      id: 'fin_wing',
      name: 'Sail Fin',
      category: 'wings',
      description: 'Ribbed aquatic fin — also works as a gliding sail.',
      tags: ['fish', 'aquatic', 'sail'],
      defaultMaterial: 'scales',
      defaultColor: '#2f6f7a',
      sockets: [],
    },
    geometry: () =>
      build(
        membrane(
          [
            [0, -0.05],
            [0.15, 0.25],
            [0.42, 0.45],
            [0.72, 0.42],
            [0.62, 0.22],
            [0.66, 0.02],
            [0.4, -0.06],
          ],
          0.014,
        ),
        ...[0.25, 0.45, 0.6].flatMap((t) => tube([[0, 0, 0], [0.72 * t + 0.1, 0.45 * t + 0.05, 0]], 0.018, 0.006)),
      ),
  },

  /* -------------------------------- tails ------------------------------ */
  {
    manifest: {
      id: 'whip_tail',
      name: 'Barbed Whip Tail',
      category: 'tail',
      description: 'Long tapering tail ending in a barb.',
      tags: ['dragon', 'devil'],
      defaultMaterial: 'scales',
      sockets: [],
    },
    geometry: () =>
      build(
        ...tube(
          [
            [0, 0, 0],
            [0, -0.15, -0.35],
            [0.1, -0.35, -0.7],
            [-0.05, -0.5, -1.05],
            [0, -0.55, -1.35],
          ],
          0.16,
          0.025,
        ),
        cone(0.07, 0.18, { p: [0, -0.55, -1.44], r: [-PI / 2, 0, 0], s: [1, 1, 0.4] }),
      ),
  },
  {
    manifest: {
      id: 'club_tail',
      name: 'Spiked Club Tail',
      category: 'tail',
      description: 'Heavy armoured tail ending in a spiked club.',
      tags: ['ankylosaur', 'armor'],
      defaultMaterial: 'bone',
      sockets: [],
    },
    geometry: () =>
      build(
        ...tube([[0, 0, 0], [0, -0.2, -0.35], [0, -0.38, -0.7], [0, -0.45, -0.9]], 0.18, 0.08),
        sphere(0.17, { p: [0, -0.47, -0.98], s: [1.3, 0.9, 1.1] }),
        ...[0, 1, 2, 3].map((i) => {
          const a = (i / 4) * PI * 2 + PI / 4;
          return cone(0.05, 0.16, {
            p: [Math.cos(a) * 0.22, -0.47 + Math.sin(a) * 0.15, -0.98],
            r: [0, 0, a - PI / 2],
          });
        }),
      ),
  },

  /* -------------------------------- spikes ----------------------------- */
  {
    manifest: {
      id: 'dorsal_ridge',
      name: 'Dorsal Ridge',
      category: 'spikes',
      description: 'Row of five back-swept spines.',
      tags: ['spine', 'dragon'],
      defaultMaterial: 'bone',
      mirrorable: false,
      sockets: [],
    },
    geometry: () =>
      build(
        ...[0, 1, 2, 3, 4].map((i) =>
          cone(0.07 - i * 0.008, 0.28 - i * 0.035, { p: [0, 0.1 - i * 0.12, -i * 0.05], r: [-0.9, 0, 0] }),
        ),
      ),
  },
  {
    manifest: {
      id: 'plate_row',
      name: 'Armour Plates',
      category: 'spikes',
      description: 'Staggered dorsal plates in the stegosaur style.',
      tags: ['stegosaur', 'plates'],
      defaultMaterial: 'scales',
      mirrorable: false,
      sockets: [],
    },
    geometry: () =>
      build(
        ...[0, 1, 2, 3].map((i) =>
          sphere(0.16 - i * 0.025, { p: [0, 0.12 - i * 0.14, -i * 0.04], r: [-0.6, 0, 0], s: [0.18, 1, 0.75] }),
        ),
      ),
  },

  /* ----------------------------- accessories --------------------------- */
  {
    manifest: {
      id: 'bone_collar',
      name: 'Bone Collar',
      category: 'accessories',
      description: 'Ring of bone studs worn around the neck.',
      tags: ['tribal', 'neck'],
      defaultMaterial: 'bone',
      mirrorable: false,
      sockets: [],
    },
    geometry: () =>
      build(
        torus(0.3, 0.045, PI * 2, { r: [PI / 2, 0, 0] }),
        ...Array.from({ length: 8 }, (_, i) => {
          const a = (i / 8) * PI * 2;
          return cone(0.035, 0.12, { p: [Math.cos(a) * 0.33, 0, Math.sin(a) * 0.33], r: [0, -a, -PI / 2] });
        }),
      ),
  },
  {
    manifest: {
      id: 'iron_crown',
      name: 'Iron Crown',
      category: 'accessories',
      description: 'Crude forged crown with seven points.',
      tags: ['king', 'metal'],
      defaultMaterial: 'metal',
      mirrorable: false,
      sockets: [],
    },
    geometry: () =>
      build(
        cyl(0.2, 0.21, 0.08, { p: [0, 0.04, 0] }),
        ...Array.from({ length: 7 }, (_, i) => {
          const a = (i / 7) * PI * 2;
          return cone(0.04, 0.14, { p: [Math.cos(a) * 0.2, 0.15, Math.sin(a) * 0.2] });
        }),
      ),
  },
  {
    manifest: {
      id: 'rune_amulet',
      name: 'Rune Amulet',
      category: 'accessories',
      description: 'Glowing gem set in a metal ring.',
      tags: ['magic', 'gem'],
      defaultMaterial: 'glow',
      defaultColor: '#46e0e6',
      mirrorable: false,
      sockets: [],
    },
    geometry: () =>
      build(torus(0.08, 0.018, PI * 2, { p: [0, 0, 0.02] }), sphere(0.06, { p: [0, 0, 0.03], s: [1, 1, 0.6] })),
  },
];

/* -------------------------------- write ------------------------------- */

async function main() {
  const assetsRoot = path.join(config.storageDir, 'assets');
  if (process.argv.includes('--clean')) {
    for (const def of DEFS) {
      await fs.rm(path.join(assetsRoot, def.manifest.category, def.manifest.id), { recursive: true, force: true });
    }
  }

  for (const def of DEFS) {
    const g = def.geometry();
    const bb = g.boundingBox!;
    const size = bb.getSize(new THREE.Vector3());
    const manifest = AssetManifestSchema.parse({
      ...def.manifest,
      model: 'model.glb',
      source: 'demo',
      author: 'MonsterForge (temporary demo asset)',
      license: 'Placeholder — replace before launch',
      version: '0.1.0',
      stats: {
        triangles: g.index!.count / 3,
        vertices: g.attributes.position.count,
        bounds: [round(size.x), round(size.y), round(size.z)],
      },
    });
    const dir = path.join(assetsRoot, manifest.category, manifest.id);
    await fs.mkdir(dir, { recursive: true });
    await fs.writeFile(path.join(dir, 'model.glb'), geometryToGlb(g, manifest.id));
    // Keep any preview image that was previously baked.
    try {
      const prev = JSON.parse(await fs.readFile(path.join(dir, 'asset.json'), 'utf8'));
      if (prev.preview) manifest.preview = prev.preview;
    } catch {
      /* first run */
    }
    await fs.writeFile(path.join(dir, 'asset.json'), JSON.stringify(manifest, null, 2));
    console.log(`  ✓ ${manifest.category.padEnd(12)} ${manifest.id.padEnd(18)} ${manifest.stats!.triangles} tris`);
  }
  console.log(`\nWrote ${DEFS.length} demo assets to ${assetsRoot}`);
  console.log('Restart the server or run `npm run assets:sync` to index them.');
}

const round = (n: number) => Math.round(n * 1000) / 1000;

await main();
