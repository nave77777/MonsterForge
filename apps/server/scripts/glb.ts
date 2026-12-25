import type * as THREE from 'three';

/**
 * Minimal binary glTF 2.0 writer for a single indexed mesh (POSITION + NORMAL).
 * Used only to emit temporary demonstration assets; production assets come
 * from Blender's glTF exporter (tools/blender/export_asset.py).
 */
export function geometryToGlb(geometry: THREE.BufferGeometry, name: string): Buffer {
  const pos = geometry.getAttribute('position');
  const nor = geometry.getAttribute('normal');
  const index = geometry.getIndex();
  if (!index) throw new Error('geometryToGlb expects indexed geometry');

  const positions = Float32Array.from(pos.array as ArrayLike<number>);
  const normals = Float32Array.from(nor.array as ArrayLike<number>);
  const indices = Uint32Array.from(index.array as ArrayLike<number>);

  const min = [Infinity, Infinity, Infinity];
  const max = [-Infinity, -Infinity, -Infinity];
  for (let i = 0; i < positions.length; i += 3) {
    for (let a = 0; a < 3; a++) {
      min[a] = Math.min(min[a], positions[i + a]);
      max[a] = Math.max(max[a], positions[i + a]);
    }
  }

  const pad4 = (n: number) => (n + 3) & ~3;
  const views = [positions, normals, indices].map((arr) => Buffer.from(arr.buffer, arr.byteOffset, arr.byteLength));
  let offset = 0;
  const bufferViews = views.map((buf, i) => {
    const view = {
      buffer: 0,
      byteOffset: offset,
      byteLength: buf.byteLength,
      target: i === 2 ? 34963 : 34962,
    };
    offset = pad4(offset + buf.byteLength);
    return view;
  });
  const bin = Buffer.alloc(offset);
  views.forEach((buf, i) => buf.copy(bin, bufferViews[i].byteOffset));

  const json = {
    asset: { version: '2.0', generator: 'MonsterForge demo asset generator' },
    scene: 0,
    scenes: [{ nodes: [0] }],
    nodes: [{ name, mesh: 0 }],
    meshes: [{ name, primitives: [{ attributes: { POSITION: 0, NORMAL: 1 }, indices: 2, material: 0 }] }],
    materials: [
      {
        name: 'mf_base',
        pbrMetallicRoughness: { baseColorFactor: [0.75, 0.72, 0.7, 1], metallicFactor: 0, roughnessFactor: 0.6 },
      },
    ],
    accessors: [
      { bufferView: 0, componentType: 5126, count: positions.length / 3, type: 'VEC3', min, max },
      { bufferView: 1, componentType: 5126, count: normals.length / 3, type: 'VEC3' },
      { bufferView: 2, componentType: 5125, count: indices.length, type: 'SCALAR' },
    ],
    bufferViews,
    buffers: [{ byteLength: bin.byteLength }],
  };

  let jsonBuf = Buffer.from(JSON.stringify(json), 'utf8');
  const jsonPadded = Buffer.alloc(pad4(jsonBuf.length), 0x20);
  jsonBuf.copy(jsonPadded);
  jsonBuf = jsonPadded;

  const header = Buffer.alloc(12);
  const total = 12 + 8 + jsonBuf.length + 8 + bin.length;
  header.writeUInt32LE(0x46546c67, 0); // 'glTF'
  header.writeUInt32LE(2, 4);
  header.writeUInt32LE(total, 8);

  const chunk = (type: number, data: Buffer) => {
    const h = Buffer.alloc(8);
    h.writeUInt32LE(data.length, 0);
    h.writeUInt32LE(type, 4);
    return Buffer.concat([h, data]);
  };
  return Buffer.concat([header, chunk(0x4e4f534a, jsonBuf), chunk(0x004e4942, bin)]);
}
