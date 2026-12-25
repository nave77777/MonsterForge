import * as THREE from 'three';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import { STLExporter } from 'three/examples/jsm/exporters/STLExporter.js';
import { OBJExporter } from 'three/examples/jsm/exporters/OBJExporter.js';
import { GLTFExporter } from 'three/examples/jsm/exporters/GLTFExporter.js';
import type { PrintSettings } from '@monsterforge/shared';

/**
 * Geometry pipeline for exports.
 *
 *  1. collect   – every exportable mesh under the monster root, baked to world space
 *                 (mirror twins have negative determinants → triangle winding is flipped)
 *  2. merge     – one BufferGeometry, position-only for print formats
 *  3. orient    – Y-up scene → Z-up print space, scaled to the target height in mm
 *  4. base      – optional round display base, overlapping the feet
 *  5. validate  – weld by position, count open / non-manifold edges and shells
 */

interface Baked {
  geometry: THREE.BufferGeometry;
  material: THREE.Material;
}

function bake(root: THREE.Object3D): Baked[] {
  root.updateWorldMatrix(true, true);
  const out: Baked[] = [];
  root.traverse((o) => {
    const mesh = o as THREE.Mesh;
    if (!mesh.isMesh || !mesh.userData.exportable) return;
    let visible = true;
    for (let p: THREE.Object3D | null = mesh; p; p = p.parent) if (!p.visible) visible = false;
    if (!visible) return;

    const g = mesh.geometry.clone();
    g.applyMatrix4(mesh.matrixWorld);
    if (mesh.matrixWorld.determinant() < 0) flipWinding(g);
    let material = mesh.material as THREE.Material;
    if (g.hasAttribute('_paint')) {
      material = bakePaint(g, material as THREE.MeshPhysicalMaterial);
      g.deleteAttribute('_paint');
    }
    out.push({ geometry: g, material });
  });
  return out;
}

/** Turn painted zones (eyes, teeth…) into ordinary vertex colours that every program reads. */
function bakePaint(g: THREE.BufferGeometry, src: THREE.MeshPhysicalMaterial) {
  const paint = g.getAttribute('_paint');
  const out = new Float32Array(paint.count * 3);
  const c = src.color;
  for (let i = 0; i < paint.count; i++) {
    const a = paint.getW(i);
    out[i * 3] = c.r + (paint.getX(i) - c.r) * a;
    out[i * 3 + 1] = c.g + (paint.getY(i) - c.g) * a;
    out[i * 3 + 2] = c.b + (paint.getZ(i) - c.b) * a;
  }
  g.setAttribute('color', new THREE.BufferAttribute(out, 3));
  return new THREE.MeshStandardMaterial({
    color: '#ffffff',
    vertexColors: true,
    roughness: src.roughness,
    metalness: src.metalness,
  });
}

function flipWinding(g: THREE.BufferGeometry) {
  if (g.index) {
    const idx = g.index.array as Uint32Array | Uint16Array;
    for (let i = 0; i < idx.length; i += 3) {
      const t = idx[i + 1];
      idx[i + 1] = idx[i + 2];
      idx[i + 2] = t;
    }
    g.index.needsUpdate = true;
  } else {
    for (const attr of Object.values(g.attributes) as THREE.BufferAttribute[]) {
      const n = attr.itemSize;
      const a = attr.array as Float32Array;
      for (let i = 0; i < attr.count; i += 3) {
        for (let k = 0; k < n; k++) {
          const t = a[(i + 1) * n + k];
          a[(i + 1) * n + k] = a[(i + 2) * n + k];
          a[(i + 2) * n + k] = t;
        }
      }
      attr.needsUpdate = true;
    }
  }
}

/** Position-only, always non-indexed copy (uniform layout for merging). */
const positionOnly = (g: THREE.BufferGeometry) => {
  const n = new THREE.BufferGeometry();
  n.setAttribute('position', g.getAttribute('position'));
  const idx = g.getIndex();
  if (idx) n.setIndex(Array.from(idx.array as ArrayLike<number>));
  return n.index ? n.toNonIndexed() : n;
};

export interface PrintReport {
  triangles: number;
  vertices: number;
  sizeMm: [number, number, number];
  shells: number;
  openEdges: number;
  nonManifoldEdges: number;
  partsMerged: number;
  scale: number;
  issues: { level: 'ok' | 'info' | 'warn' | 'error'; message: string }[];
}

export interface PrintMesh {
  geometry: THREE.BufferGeometry;
  report: PrintReport;
}

/** Merge the creature into a single print-space mesh (millimetres, Z-up) and validate it. */
export function buildPrintMesh(root: THREE.Object3D, settings: PrintSettings): PrintMesh {
  const baked = bake(root);
  if (!baked.length) throw new Error('Nothing to export — add some parts first.');

  const merged = mergeGeometries(
    baked.map((b) => positionOnly(b.geometry)),
    false,
  );
  if (!merged) throw new Error('Mesh merge failed');

  // Y-up (scene) → Z-up (print).
  merged.rotateX(Math.PI / 2);
  merged.computeBoundingBox();
  let bb = merged.boundingBox!;
  const height = bb.max.z - bb.min.z;
  const scale = settings.heightMm / height;
  merged.scale(scale, scale, scale);
  merged.computeBoundingBox();
  bb = merged.boundingBox!;
  const cx = (bb.min.x + bb.max.x) / 2;
  const cy = (bb.min.y + bb.max.y) / 2;
  const baseH = settings.base ? 3 : 0;
  merged.translate(-cx, -cy, -bb.min.z + baseH);

  let finalGeom = merged;
  if (settings.base) {
    const base = new THREE.CylinderGeometry(settings.baseDiameterMm / 2, settings.baseDiameterMm / 2 + 0.6, baseH + 0.4, 64);
    base.rotateX(Math.PI / 2);
    base.translate(0, 0, (baseH + 0.4) / 2);
    finalGeom = mergeGeometries([merged, positionOnly(base)], false)!;
  }
  finalGeom.computeVertexNormals();
  finalGeom.computeBoundingBox();

  const report = analyse(finalGeom, baked.length, scale, settings);
  return { geometry: finalGeom, report };
}

function analyse(g: THREE.BufferGeometry, partsMerged: number, scale: number, settings: PrintSettings): PrintReport {
  const pos = g.getAttribute('position');
  const idx = g.getIndex();
  const triCount = idx ? idx.count / 3 : pos.count / 3;

  // Weld vertices by quantised position (1 µm grid).
  const keyOf = new Map<string, number>();
  const weld = new Int32Array(pos.count);
  for (let i = 0; i < pos.count; i++) {
    const k = `${Math.round(pos.getX(i) * 1000)},${Math.round(pos.getY(i) * 1000)},${Math.round(pos.getZ(i) * 1000)}`;
    let w = keyOf.get(k);
    if (w === undefined) {
      w = keyOf.size;
      keyOf.set(k, w);
    }
    weld[i] = w;
  }

  const parent = new Int32Array(keyOf.size).map((_, i) => i);
  const find = (a: number): number => {
    while (parent[a] !== a) {
      parent[a] = parent[parent[a]];
      a = parent[a];
    }
    return a;
  };
  const union = (a: number, b: number) => {
    const ra = find(a);
    const rb = find(b);
    if (ra !== rb) parent[ra] = rb;
  };

  const edges = new Map<number, number>();
  const N = keyOf.size;
  const edgeKey = (a: number, b: number) => (a < b ? a * N + b : b * N + a);
  let degenerate = 0;
  for (let t = 0; t < triCount; t++) {
    const a = weld[idx ? idx.getX(t * 3) : t * 3];
    const b = weld[idx ? idx.getX(t * 3 + 1) : t * 3 + 1];
    const c = weld[idx ? idx.getX(t * 3 + 2) : t * 3 + 2];
    if (a === b || b === c || a === c) {
      degenerate++;
      continue;
    }
    for (const [u, v] of [
      [a, b],
      [b, c],
      [c, a],
    ]) {
      const k = edgeKey(u, v);
      edges.set(k, (edges.get(k) ?? 0) + 1);
      union(u, v);
    }
  }
  let open = 0;
  let nonManifold = 0;
  for (const n of edges.values()) {
    if (n === 1) open++;
    else if (n > 2) nonManifold++;
  }
  const roots = new Set<number>();
  for (let i = 0; i < N; i++) roots.add(find(i));

  const bb = g.boundingBox!;
  const size: [number, number, number] = [bb.max.x - bb.min.x, bb.max.y - bb.min.y, bb.max.z - bb.min.z].map(
    (v) => Math.round(v * 10) / 10,
  ) as [number, number, number];

  const issues: PrintReport['issues'] = [];
  if (open === 0 && nonManifold === 0) issues.push({ level: 'ok', message: 'Every shell is closed (watertight).' });
  if (open > 0)
    issues.push({
      level: 'warn',
      message: `${open.toLocaleString()} open edges — some shells are not closed. Slicers usually repair small gaps; run the Blender print pipeline for a guaranteed watertight union.`,
    });
  if (nonManifold > 0)
    issues.push({ level: 'warn', message: `${nonManifold.toLocaleString()} non-manifold edges (more than two faces share an edge).` });
  if (roots.size > 1)
    issues.push({
      level: 'info',
      message: `${roots.size} overlapping shells. Most slicers union overlapping shells automatically; Blender pipeline performs a boolean union.`,
    });
  if (degenerate > 0) issues.push({ level: 'info', message: `${degenerate} degenerate triangles will be ignored by slicers.` });
  if (settings.heightMm < 28) issues.push({ level: 'warn', message: 'Under 28 mm, thin horns, claws and tails may be too fragile to print.' });
  if (!settings.base) issues.push({ level: 'info', message: 'No base — make sure the feet give a stable footprint.' });
  if (triCount > 1_500_000) issues.push({ level: 'warn', message: 'Very dense mesh; some slicers will be slow.' });

  return {
    triangles: triCount,
    vertices: N,
    sizeMm: size,
    shells: roots.size,
    openEdges: open,
    nonManifoldEdges: nonManifold,
    partsMerged,
    scale,
    issues,
  };
}

/* ------------------------------ writers ------------------------------- */

export function toSTL(geometry: THREE.BufferGeometry): Blob {
  const mesh = new THREE.Mesh(geometry);
  const data = new STLExporter().parse(mesh, { binary: true }) as DataView;
  return new Blob([data.buffer as ArrayBuffer], { type: 'model/stl' });
}

/** A self-contained group of world-space meshes with their materials, for GLB/OBJ. */
function exportGroup(root: THREE.Object3D) {
  const group = new THREE.Group();
  group.name = 'MonsterForge';
  baked(root).forEach((b, i) => {
    const mesh = new THREE.Mesh(b.geometry, b.material);
    mesh.name = `part_${i}`;
    group.add(mesh);
  });
  return group;
}
const baked = bake;

export function toOBJ(root: THREE.Object3D): Blob {
  return new Blob([new OBJExporter().parse(exportGroup(root))], { type: 'text/plain' });
}

export async function toGLB(root: THREE.Object3D): Promise<Blob> {
  const result = await new GLTFExporter().parseAsync(exportGroup(root), { binary: true });
  return new Blob([result as ArrayBuffer], { type: 'model/gltf-binary' });
}

export function download(blob: Blob, filename: string) {
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 2000);
}

export const slug = (s: string) =>
  s
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-|-$/g, '')
    .slice(0, 48) || 'monster';
