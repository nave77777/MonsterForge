import { useEffect, useRef, useState, type DragEvent } from 'react';
import { Canvas, useFrame, useThree } from '@react-three/fiber';
import { GizmoHelper, GizmoViewport, OrbitControls, TransformControls } from '@react-three/drei';
import * as THREE from 'three';
import type { Vec3 } from '@monsterforge/shared';
import { MonsterModel, PART_PREFIX } from '../three/MonsterModel';
import { StudioLights, WorkshopFloor } from '../three/StudioStage';
import { useCatalog } from './catalog';
import { useEditor } from './store';
import { isOccupied, socketsOf } from './assemble';

/** Imperative handle to the live scene, for export, capture and drop-raycasts. */
export const viewport: {
  scene: THREE.Scene | null;
  camera: THREE.Camera | null;
  gl: THREE.WebGLRenderer | null;
} = { scene: null, camera: null, gl: null };

export function monsterRoot() {
  return viewport.scene?.getObjectByName('monster-root') ?? null;
}

const nextFrames = () => new Promise<void>((r) => requestAnimationFrame(() => requestAnimationFrame(() => r())));

/** Capture a square PNG of the viewport without gizmos or socket markers. */
export async function captureThumbnail(size = 512): Promise<string | null> {
  const { gl, scene, camera } = viewport;
  if (!gl || !scene || !camera) return null;
  const state = useEditor.getState();
  const prevSelected = state.selected;
  useEditor.setState({ selected: null });
  await nextFrames();
  gl.render(scene, camera);
  const src = gl.domElement;
  const side = Math.min(src.width, src.height);
  const out = document.createElement('canvas');
  out.width = out.height = size;
  out.getContext('2d')!.drawImage(src, (src.width - side) / 2, (src.height - side) / 2, side, side, 0, 0, size, size);
  useEditor.setState({ selected: prevSelected });
  return out.toDataURL('image/png');
}

function Bridge() {
  const { scene, camera, gl } = useThree();
  useEffect(() => {
    viewport.scene = scene;
    viewport.camera = camera;
    viewport.gl = gl;
    if (import.meta.env.DEV) (window as unknown as { __mfViewport: typeof viewport }).__mfViewport = viewport;
    return () => {
      viewport.scene = viewport.camera = viewport.gl = null;
    };
  }, [scene, camera, gl]);
  return null;
}

function Gizmo() {
  const scene = useThree((s) => s.scene);
  const selected = useEditor((s) => s.selected);
  const parts = useEditor((s) => s.parts);
  const mode = useEditor((s) => s.gizmo);
  const snap = useEditor((s) => s.snap);
  const [obj, setObj] = useState<THREE.Object3D | null>(null);

  useEffect(() => {
    setObj(selected ? (scene.getObjectByName(`${PART_PREFIX}${selected}`) ?? null) : null);
  }, [selected, parts, scene]);

  // Parts can be remounted (undo, re-parenting, asset reload); never keep the gizmo
  // attached to a detached object — re-acquire the live one instead.
  useFrame(() => {
    if (!obj) return;
    let o: THREE.Object3D | null = obj;
    while (o && o !== scene) o = o.parent;
    if (!o) setObj(selected ? (scene.getObjectByName(`${PART_PREFIX}${selected}`) ?? null) : null);
  });

  if (!obj || !selected) return null;
  return (
    <TransformControls
      object={obj}
      mode={mode}
      size={0.75}
      translationSnap={snap ? 0.05 : null}
      rotationSnap={snap ? THREE.MathUtils.degToRad(15) : null}
      scaleSnap={snap ? 0.1 : null}
      onMouseDown={() => useEditor.getState().checkpoint()}
      onObjectChange={() => {
        useEditor.getState().setTransform(selected, {
          position: obj.position.toArray() as Vec3,
          rotation: [obj.rotation.x, obj.rotation.y, obj.rotation.z],
          scale: obj.scale.toArray() as Vec3,
        });
      }}
    />
  );
}

function Scene() {
  const parts = useEditor((s) => s.parts);
  const selected = useEditor((s) => s.selected);
  const showSockets = useEditor((s) => s.showSockets);
  const targetSocket = useEditor((s) => s.targetSocket);
  const assets = useCatalog((s) => s.byId);

  return (
    <MonsterModel
      parts={parts}
      assets={assets}
      selected={selected}
      showSockets={showSockets}
      targetSocket={targetSocket}
      onPick={(uid, e) => {
        if (e.delta > 4) return; // it was an orbit drag
        useEditor.getState().select(uid);
      }}
      onSocketPick={(parentUid, socket) => {
        const cur = useEditor.getState().targetSocket;
        const same = cur?.parentUid === parentUid && cur.socket === socket.name;
        useEditor.getState().setTargetSocket(same ? null : { parentUid, socket: socket.name });
      }}
    />
  );
}

export function Viewport() {
  const down = useRef<{ x: number; y: number } | null>(null);
  const [dropHint, setDropHint] = useState(false);

  const onDrop = (e: DragEvent<HTMLDivElement>) => {
    e.preventDefault();
    setDropHint(false);
    const assetId = e.dataTransfer.getData('application/x-monsterforge-asset');
    const asset = useCatalog.getState().byId[assetId];
    if (!asset) return;
    const { scene, camera } = viewport;
    const root = monsterRoot();
    const editor = useEditor.getState();
    if (!scene || !camera || !root) {
      editor.addPart(asset);
      return;
    }
    const rect = e.currentTarget.getBoundingClientRect();
    const ndc = new THREE.Vector2(((e.clientX - rect.left) / rect.width) * 2 - 1, -((e.clientY - rect.top) / rect.height) * 2 + 1);
    const ray = new THREE.Raycaster();
    ray.setFromCamera(ndc, camera);
    const hit = ray.intersectObject(root, true).find((h) => h.object.userData.exportable);
    if (!hit) {
      editor.addPart(asset);
      return;
    }
    // A free compatible socket close to the drop point wins; otherwise the part
    // is planted exactly where it was dropped, standing on the surface.
    const partUid = hit.object.userData.partUid as string;
    const part = editor.parts.find((p) => p.uid === partUid);
    const node = scene.getObjectByName(`${PART_PREFIX}${partUid}`);
    if (!part || !node) {
      editor.addPart(asset);
      return;
    }
    const anchor = useCatalog.getState().byId[part.assetId]?.anchor ?? [0, 0, 0];
    let best: { socket: string; d: number } | null = null;
    for (const s of socketsOf(part, useCatalog.getState().byId)) {
      if (!s.accepts.includes(asset.category) || isOccupied(editor.parts, part.uid, s.name)) continue;
      const world = node.localToWorld(
        new THREE.Vector3(s.position[0] - anchor[0], s.position[1] - anchor[1], s.position[2] - anchor[2]),
      );
      const d = world.distanceTo(hit.point);
      if (!best || d < best.d) best = { socket: s.name, d };
    }
    if (best && best.d < 0.28) {
      editor.addPart(asset, { parentUid: part.uid, socket: best.socket });
      return;
    }
    const local = node.worldToLocal(hit.point.clone());
    const world = hit.face
      ? hit.face.normal.clone().transformDirection(hit.object.matrixWorld)
      : new THREE.Vector3(0, 1, 0);
    // Direction into the part's space through a second point (safe for scaled and mirrored parents).
    const normal = node.worldToLocal(hit.point.clone().addScaledVector(world, 0.01)).sub(local).normalize();
    editor.addPart(asset, null, {
      parentUid: part.uid,
      position: [local.x + anchor[0], local.y + anchor[1], local.z + anchor[2]],
      normal: normal.toArray() as Vec3,
    });
  };

  return (
    <div
      className={`viewport${dropHint ? ' viewport--drop' : ''}`}
      onDragOver={(e) => {
        if (e.dataTransfer.types.includes('application/x-monsterforge-asset')) {
          e.preventDefault();
          e.dataTransfer.dropEffect = 'copy';
          setDropHint(true);
        }
      }}
      onDragLeave={() => setDropHint(false)}
      onDrop={onDrop}
      onPointerDown={(e) => (down.current = { x: e.clientX, y: e.clientY })}
    >
      <Canvas
        shadows
        dpr={[1, 2]}
        camera={{ position: [3.4, 2.6, 4.6], fov: 38, near: 0.05, far: 100 }}
        gl={{ preserveDrawingBuffer: true, antialias: true }}
        onPointerMissed={(e) => {
          const d = down.current;
          if (d && Math.hypot(e.clientX - d.x, e.clientY - d.y) > 4) return;
          useEditor.getState().select(null);
          useEditor.getState().setTargetSocket(null);
        }}
      >
        <color attach="background" args={['#141518']} />
        <fog attach="fog" args={['#141518', 9, 22]} />
        <Bridge />
        <StudioLights />
        <Scene />
        <Gizmo />
        <WorkshopFloor />
        <OrbitControls makeDefault target={[0, 1.15, 0]} minDistance={0.8} maxDistance={16} maxPolarAngle={Math.PI * 0.53} />
        <GizmoHelper alignment="bottom-right" margin={[64, 64]}>
          <GizmoViewport axisColors={['#ff6b5b', '#7ddc6a', '#5aa9ff']} labelColor="#111" />
        </GizmoHelper>
      </Canvas>
    </div>
  );
}
