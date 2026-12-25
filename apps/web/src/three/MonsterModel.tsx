import { createContext, Suspense, useContext, useEffect, useMemo } from 'react';
import { useGLTF } from '@react-three/drei';
import type { ThreeEvent } from '@react-three/fiber';
import * as THREE from 'three';
import type { AssetRecord, PartInstance, PartMaterial, SocketDef, Vec3 } from '@monsterforge/shared';
import { isPainted, makePartMaterial, SELECT_COLOR } from './materials';

/**
 * Renders a MonsterDocument's parts as a scene graph. Shared by the editor
 * viewport, the home-page showcase and thumbnail rendering.
 *
 * Graph per part:  group(transform) → group(−anchor) → [mesh, sockets, children]
 * A mirror twin renders its source subtree inside a group scaled (−1, 1, 1).
 */

export interface MonsterModelProps {
  parts: PartInstance[];
  assets: Record<string, AssetRecord>;
  selected?: string | null;
  showSockets?: boolean;
  targetSocket?: { parentUid: string; socket: string } | null;
  onPick?: (uid: string, e: ThreeEvent<MouseEvent>) => void;
  onSocketPick?: (parentUid: string, socket: SocketDef) => void;
}

interface Ctx extends MonsterModelProps {
  byUid: Map<string, PartInstance>;
  byParent: Map<string, PartInstance[]>;
}

const ModelCtx = createContext<Ctx | null>(null);

export const PART_PREFIX = 'part:';

export function MonsterModel(props: MonsterModelProps) {
  const ctx = useMemo<Ctx>(() => {
    const byUid = new Map(props.parts.map((p) => [p.uid, p]));
    const byParent = new Map<string, PartInstance[]>();
    for (const p of props.parts) {
      const k = p.parentUid ?? '';
      byParent.set(k, [...(byParent.get(k) ?? []), p]);
    }
    return { ...props, byUid, byParent };
  }, [props]);

  return (
    <ModelCtx.Provider value={ctx}>
      <group name="monster-root" userData={{ monsterRoot: true }}>
        {(ctx.byParent.get('') ?? []).map((p) => (
          <PartNode key={p.uid} part={p} derived={false} />
        ))}
      </group>
    </ModelCtx.Provider>
  );
}

function PartNode({ part, derived }: { part: PartInstance; derived: boolean }) {
  const ctx = useContext(ModelCtx)!;
  if (!part.visible) return null;

  if (part.mirrorOf) {
    const src = ctx.byUid.get(part.mirrorOf);
    if (!src) return null;
    return (
      <group scale={[-1, 1, 1]} userData={{ partUid: src.uid }}>
        <PartNode part={src} derived />
      </group>
    );
  }

  const asset = ctx.assets[part.assetId];
  const children = ctx.byParent.get(part.uid) ?? [];
  const anchor = asset?.anchor ?? [0, 0, 0];
  const { position, rotation, scale } = part.transform;
  const isSelected = ctx.selected === part.uid;

  return (
    <group
      name={derived ? undefined : `${PART_PREFIX}${part.uid}`}
      position={position}
      rotation={rotation}
      scale={scale}
      userData={{ partUid: part.uid }}
    >
      <group position={[-anchor[0], -anchor[1], -anchor[2]]}>
        {asset ? (
          <Suspense fallback={<LoadingBlob />}>
            <PartMesh
              url={asset.modelUrl}
              material={part.material}
              highlight={isSelected}
              uid={part.uid}
              onPick={ctx.onPick}
            />
          </Suspense>
        ) : (
          <MissingAsset />
        )}
        {!derived && isSelected && ctx.showSockets && asset && (
          <SocketMarkers part={part} sockets={asset.sockets} />
        )}
        {children.map((c) => (
          <PartNode key={c.uid} part={c} derived={derived} />
        ))}
      </group>
    </group>
  );
}

function PartMesh({
  url,
  material,
  highlight,
  uid,
  onPick,
}: {
  url: string;
  material: PartMaterial;
  highlight: boolean;
  uid: string;
  onPick?: MonsterModelProps['onPick'];
}) {
  const gltf = useGLTF(url);
  const painted = useMemo(() => isPainted(gltf.scene), [gltf.scene]);
  const mat = useMemo(
    () => makePartMaterial(material, highlight, painted),
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [material.preset, material.color, material.roughness, material.metalness, highlight, painted],
  );
  useEffect(() => () => mat.dispose(), [mat]);

  const object = useMemo(() => {
    const clone = gltf.scene.clone(true);
    clone.traverse((o) => {
      const mesh = o as THREE.Mesh;
      if (mesh.isMesh) {
        mesh.material = mat;
        mesh.castShadow = true;
        mesh.receiveShadow = true;
        mesh.userData.exportable = true;
        mesh.userData.partUid = uid;
      }
    });
    return clone;
  }, [gltf.scene, mat, uid]);

  return (
    <primitive
      object={object}
      onClick={
        onPick
          ? (e: ThreeEvent<MouseEvent>) => {
              e.stopPropagation();
              onPick(uid, e);
            }
          : undefined
      }
    />
  );
}

const markerGeo = new THREE.SphereGeometry(0.035, 16, 12);
const ringGeo = new THREE.TorusGeometry(0.06, 0.008, 8, 32);

function SocketMarkers({ part, sockets }: { part: PartInstance; sockets: SocketDef[] }) {
  const ctx = useContext(ModelCtx)!;
  const occupied = new Set((ctx.byParent.get(part.uid) ?? []).map((c) => c.socket));
  return (
    <group>
      {sockets.map((s) => {
        const taken = occupied.has(s.name);
        const isTarget = ctx.targetSocket?.parentUid === part.uid && ctx.targetSocket.socket === s.name;
        const color = isTarget ? '#ff7a2f' : taken ? '#5b6069' : SELECT_COLOR;
        return (
          <group key={s.name} position={s.position as Vec3}>
            <mesh
              geometry={markerGeo}
              renderOrder={10}
              onClick={(e) => {
                e.stopPropagation();
                if (!taken) ctx.onSocketPick?.(part.uid, s);
              }}
              onPointerOver={(e) => {
                e.stopPropagation();
                document.body.style.cursor = taken ? 'not-allowed' : 'pointer';
              }}
              onPointerOut={() => {
                document.body.style.cursor = '';
              }}
            >
              <meshBasicMaterial color={color} depthTest={false} transparent opacity={taken ? 0.5 : 0.95} />
            </mesh>
            {!taken && (
              <mesh geometry={ringGeo} renderOrder={10}>
                <meshBasicMaterial color={color} depthTest={false} transparent opacity={0.6} />
              </mesh>
            )}
          </group>
        );
      })}
    </group>
  );
}

function LoadingBlob() {
  return (
    <mesh>
      <icosahedronGeometry args={[0.12, 1]} />
      <meshBasicMaterial color="#3a3d44" wireframe />
    </mesh>
  );
}

function MissingAsset() {
  return (
    <mesh>
      <boxGeometry args={[0.2, 0.2, 0.2]} />
      <meshBasicMaterial color="#ff4d4d" wireframe />
    </mesh>
  );
}
