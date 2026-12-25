import { Euler, Matrix4, Quaternion, Vector3 } from 'three';
import type { PartInstance, SocketDef, Transform, Vec3 } from '@monsterforge/shared';

export const IDENTITY: Transform = { position: [0, 0, 0], rotation: [0, 0, 0], scale: [1, 1, 1] };

/** Reflect a local transform across its parent's YZ plane (X → −X). */
export function mirrorTransform(t: Transform): Transform {
  return {
    position: [-t.position[0], t.position[1], t.position[2]],
    rotation: [t.rotation[0], -t.rotation[1], -t.rotation[2]],
    scale: [-t.scale[0], t.scale[1], t.scale[2]],
  };
}

export function socketTransform(socket: SocketDef): Transform {
  return { position: [...socket.position] as Vec3, rotation: [...socket.rotation] as Vec3, scale: [1, 1, 1] };
}

const eulerOf = (q: Quaternion): Vec3 => {
  const e = new Euler().setFromQuaternion(q, 'XYZ');
  return [e.x, e.y, e.z];
};

/**
 * Rotation that stands a part (+Y = outwards) on a surface with the given normal.
 * `upright` also keeps the part's own top (−Z) pointing at the sky, for eyes,
 * mouths, noses and ears; otherwise the shortest rotation from +Y is used.
 */
export function surfaceRotation(normal: Vec3, upright: boolean): Vec3 {
  const n = new Vector3(...normal).normalize();
  if (!upright) return eulerOf(new Quaternion().setFromUnitVectors(new Vector3(0, 1, 0), n));
  const z = new Vector3(0, -1, 0.35).normalize();
  z.addScaledVector(n, -z.dot(n)).normalize();
  const x = new Vector3().crossVectors(n, z);
  return eulerOf(new Quaternion().setFromRotationMatrix(new Matrix4().makeBasis(x, n, z)));
}

/** Turn a part that faces +Z (mount: 'front') so that it faces along the socket normal. */
export function faceOutwards(rotation: Vec3): Vec3 {
  const q = new Quaternion().setFromEuler(new Euler(...rotation, 'XYZ'));
  return eulerOf(q.multiply(new Quaternion().setFromAxisAngle(new Vector3(1, 0, 0), -Math.PI / 2)));
}

/** Offset inside the tangent plane of a rotated socket. */
export function tangentOffset(rotation: Vec3, dx: number, dz: number): Vec3 {
  const v = new Vector3(dx, 0, dz).applyEuler(new Euler(...rotation, 'XYZ'));
  return [v.x, v.y, v.z];
}

export const uid = () =>
  (crypto.randomUUID?.() ?? `${Date.now().toString(36)}-${Math.random().toString(36).slice(2)}`).slice(0, 12);

/** All descendants of a part (depth-first), excluding the part itself. */
export function descendants(parts: PartInstance[], rootUid: string): PartInstance[] {
  const out: PartInstance[] = [];
  const walk = (id: string) => {
    for (const p of parts) {
      if (p.parentUid === id) {
        out.push(p);
        walk(p.uid);
      }
    }
  };
  walk(rootUid);
  return out;
}

export const RAD2DEG = 180 / Math.PI;
export const DEG2RAD = Math.PI / 180;
