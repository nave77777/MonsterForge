import {
  materialFromPreset,
  type AssetRecord,
  type PartCategory,
  type PartInstance,
  type SocketDef,
  type Transform,
  type Vec3,
} from '@monsterforge/shared';
import { faceOutwards, mirrorTransform, socketTransform, surfaceRotation, tangentOffset, uid } from './transforms';

export const ROOT_HEIGHT = 1.55;

export interface SocketTarget {
  parentUid: string;
  socket: string;
}

type Catalog = Record<string, AssetRecord>;

export const socketsOf = (p: PartInstance, catalog: Catalog): SocketDef[] => catalog[p.assetId]?.sockets ?? [];

export function isOccupied(parts: PartInstance[], parentUid: string, socket: string) {
  return parts.some((p) => p.parentUid === parentUid && p.socket === socket);
}

/**
 * Best free socket for `asset`. The part's own preferences win, then left/right
 * sockets for paired parts and centre sockets for single ones, then sockets made
 * for this category; ties go to `preferred` (the selected part) and to the left.
 */
export function findFreeSocket(
  parts: PartInstance[],
  catalog: Catalog,
  asset: AssetRecord,
  preferred?: string | null,
): { parent: PartInstance; socket: SocketDef } | null {
  const ordered = [...parts.filter((p) => p.uid === preferred), ...parts.filter((p) => p.uid !== preferred)].filter(
    (p) => !p.mirrorOf,
  );
  const paired = ['arms', 'legs', 'wings'].includes(asset.category) || asset.mirrorable;
  let best: { parent: PartInstance; socket: SocketDef; score: number } | null = null;
  for (const parent of ordered) {
    for (const s of socketsOf(parent, catalog)) {
      if (!s.accepts.includes(asset.category) || isOccupied(parts, parent.uid, s.name)) continue;
      let score = 0;
      if (asset.prefers?.includes(s.name)) score += 20;
      if (paired === !!s.mirror) score += 4;
      if (s.accepts[0] === asset.category) score += 3;
      if (s.name.endsWith('_r')) score -= 0.5;
      // Keep the neck and tail root free for a head and a tail.
      if ((s.name === 'neck' && asset.category !== 'head') || (s.name === 'tail' && asset.category !== 'tail')) score -= 6;
      if (!best || score > best.score) best = { parent, socket: s, score };
    }
  }
  return best;
}

/** First free socket with this exact name anywhere on the creature. */
export function findNamedSocket(parts: PartInstance[], catalog: Catalog, name: string): SocketTarget | null {
  for (const p of parts) {
    if (p.mirrorOf) continue;
    if (socketsOf(p, catalog).some((s) => s.name === name) && !isOccupied(parts, p.uid, name)) {
      return { parentUid: p.uid, socket: name };
    }
  }
  return null;
}

function newInstance(asset: AssetRecord, t: Transform, parentUid: string | null, socket: string | null): PartInstance {
  const k = asset.defaultScale;
  return {
    uid: uid(),
    assetId: asset.id,
    name: asset.name,
    parentUid,
    socket,
    mirrorOf: null,
    transform: { ...t, scale: [t.scale[0] * k, t.scale[1] * k, t.scale[2] * k] },
    material: materialFromPreset(asset.defaultMaterial, asset.defaultColor),
    visible: true,
  };
}

/** Categories that should stay the right way up wherever they are attached. */
const UPRIGHT: PartCategory[] = ['eyes', 'mouth', 'nose', 'ears', 'head', 'armor', 'accessories'];

/** A point on a part's surface, in the same local space as its sockets. */
export interface SurfaceTarget {
  parentUid: string;
  position: Vec3;
  normal: Vec3;
}

/** Free spot on the workbench closest to the middle (only extra bodies stand on their own). */
function freeSpot(parts: PartInstance[]): [number, number] {
  const taken = parts.filter((p) => !p.parentUid).map((p) => p.transform.position);
  const cells: [number, number][] = [];
  for (let x = -6; x <= 6; x++) for (let z = -6; z <= 6; z++) cells.push([x * 1.6, z * 1.6]);
  cells.sort((a, b) => Math.hypot(...a) - Math.hypot(...b));
  return cells.find(([x, z]) => !taken.some((t) => Math.hypot(t[0] - x, t[2] - z) < 1.2)) ?? [0, 0];
}

/** Where the nth extra part goes around an already used point: a small ring that never grows. */
function ringOffset(asset: AssetRecord, n: number, rotation: Vec3): Vec3 {
  if (n === 0) return [0, 0, 0];
  const b = asset.stats?.bounds ?? [0.2, 0.2, 0.2];
  const r = Math.min(0.32, Math.max(0.08, Math.max(b[0], b[2]) * 0.55));
  const a = (n - 1) * 2.4;
  return tangentOffset(rotation, Math.cos(a) * r, Math.sin(a) * r);
}

/**
 * Pure placement logic. In order of preference a part goes to:
 *  1. the exact surface point it was dropped on,
 *  2. the requested socket, or the first compatible free one,
 *  3. right beside the part already sitting on a compatible socket,
 *  4. the surface of the selected part, or of the body.
 * Only bodies ever stand alone, so parts can never drift away from the creature.
 * With `mirror`, off-centre parts also receive a live mirror twin.
 */
export function placePart(
  parts: PartInstance[],
  catalog: Catalog,
  asset: AssetRecord,
  opts: { target?: SocketTarget | null; surface?: SurfaceTarget | null; preferred?: string | null; mirror?: boolean } = {},
): { added: PartInstance[]; primary: PartInstance } {
  const attach = (parent: PartInstance, socket: string | null, t: Transform, twin: string | null | false) => {
    const inst = newInstance(asset, t, parent.uid, socket);
    const added = [inst];
    if (opts.mirror && asset.mirrorable && twin !== false) {
      added.push({
        ...inst,
        uid: uid(),
        name: `${asset.name} (mirror)`,
        socket: twin,
        mirrorOf: inst.uid,
        transform: mirrorTransform(inst.transform),
      });
    }
    return { added, primary: inst };
  };
  const onSocket = (s: SocketDef): Transform => {
    const t = socketTransform(s);
    return s.upright && asset.mount === 'front' ? { ...t, rotation: faceOutwards(t.rotation) } : t;
  };

  if (opts.surface) {
    const { parentUid, position, normal } = opts.surface;
    const parent = parts.find((p) => p.uid === parentUid);
    if (parent) {
      const upright = UPRIGHT.includes(asset.category);
      const r = surfaceRotation(normal, upright);
      const rotation = upright && asset.mount === 'front' ? faceOutwards(r) : r;
      return attach(parent, null, { position, rotation, scale: [1, 1, 1] }, Math.abs(position[0]) > 0.04 ? null : false);
    }
  }

  let parent: PartInstance | null = null;
  let socket: SocketDef | null = null;
  if (opts.target) {
    parent = parts.find((p) => p.uid === opts.target!.parentUid) ?? null;
    const s = parent ? socketsOf(parent, catalog).find((x) => x.name === opts.target!.socket) : undefined;
    if (s && s.accepts.includes(asset.category) && !isOccupied(parts, parent!.uid, s.name)) socket = s;
  }
  if (!socket) {
    const found = findFreeSocket(parts, catalog, asset, opts.preferred);
    if (found) ({ parent, socket } = found);
  }
  if (parent && socket) {
    const free = !!socket.mirror && !isOccupied(parts, parent.uid, socket.mirror);
    return attach(parent, socket.name, onSocket(socket), free ? socket.mirror! : false);
  }

  if (asset.category !== 'body') {
    const real = parts.filter((p) => !p.mirrorOf);
    const isBody = (p: PartInstance) => catalog[p.assetId]?.category === 'body';
    const ordered = [...real.filter((p) => p.uid === opts.preferred), ...real.filter(isBody), ...real];

    // Every compatible socket is taken: sit next to whatever is there.
    for (const p of ordered) {
      const s = socketsOf(p, catalog).find((x) => x.accepts[0] === asset.category) ??
        socketsOf(p, catalog).find((x) => x.accepts.includes(asset.category));
      if (!s) continue;
      const n = parts.filter((c) => c.parentUid === p.uid && c.socket === s.name).length;
      const t = onSocket(s);
      const o = ringOffset(asset, n, s.rotation);
      t.position = [t.position[0] + o[0], t.position[1] + o[1], t.position[2] + o[2]];
      return attach(p, s.name, t, s.mirror ?? false);
    }
    // Nothing accepts this category: stay on the selected part or the body.
    const host = ordered[0];
    if (host) {
      const s = socketsOf(host, catalog).find((x) => x.name === 'spine') ?? socketsOf(host, catalog)[0];
      const n = parts.filter((c) => c.parentUid === host.uid && !c.socket).length;
      const rotation = s?.rotation ?? [0, 0, 0];
      const base = s?.position ?? asset.anchor;
      const o = ringOffset(asset, n, rotation as Vec3);
      const position: Vec3 = [base[0] + o[0], base[1] + o[1], base[2] + o[2]];
      return attach(host, null, { position, rotation: [...rotation] as Vec3, scale: [1, 1, 1] }, false);
    }
  }

  const [x, z] = freeSpot(parts);
  const y = asset.category === 'body' ? ROOT_HEIGHT : 1;
  const inst = newInstance(asset, { position: [x, y, z], rotation: [0, 0, 0], scale: [1, 1, 1] }, null, null);
  return { added: [inst], primary: inst };
}
