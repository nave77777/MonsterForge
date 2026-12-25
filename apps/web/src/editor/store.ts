import { create } from 'zustand';
import {
  PrintSettingsSchema,
  type AssetRecord,
  type MonsterDocument,
  type PartInstance,
  type PartMaterial,
  type PrintSettings,
  type Transform,
} from '@monsterforge/shared';
import { useCatalog } from './catalog';
import { isOccupied, placePart, socketsOf, type SocketTarget, type SurfaceTarget } from './assemble';
import { descendants, faceOutwards, mirrorTransform, socketTransform, uid } from './transforms';

export type GizmoMode = 'translate' | 'rotate' | 'scale';
export type { SocketTarget };

interface EditorState {
  projectId: string | null;
  name: string;
  description: string;
  parts: PartInstance[];
  print: PrintSettings;

  selected: string | null;
  gizmo: GizmoMode;
  snap: boolean;
  mirrorMode: boolean;
  showSockets: boolean;
  targetSocket: SocketTarget | null;

  past: PartInstance[][];
  future: PartInstance[][];
  dirty: boolean;

  load: (p: { id: string | null; name: string; description?: string; document?: MonsterDocument }) => void;
  markSaved: (id: string) => void;
  toDocument: () => MonsterDocument;

  checkpoint: () => void;
  undo: () => void;
  redo: () => void;

  addPart: (asset: AssetRecord, target?: SocketTarget | null, surface?: SurfaceTarget | null) => string;
  setTransform: (uid: string, t: Transform, opts?: { commit?: boolean }) => void;
  setMaterial: (uid: string, m: Partial<PartMaterial>) => void;
  rename: (uid: string, name: string) => void;
  toggleVisible: (uid: string) => void;
  remove: (uid: string) => void;
  duplicate: (uid: string) => void;
  addMirror: (uid: string) => void;
  unlinkMirror: (twinUid: string) => void;
  resetToSocket: (uid: string) => void;

  select: (uid: string | null) => void;
  setGizmo: (g: GizmoMode) => void;
  setSnap: (v: boolean) => void;
  setMirrorMode: (v: boolean) => void;
  setShowSockets: (v: boolean) => void;
  setTargetSocket: (t: SocketTarget | null) => void;
  setName: (name: string) => void;
  setPrint: (p: Partial<PrintSettings>) => void;
}

const HISTORY_LIMIT = 120;
const catalog = () => useCatalog.getState().byId;

export const useEditor = create<EditorState>((set, get) => {
  /** Apply a mutation to parts, recording an undo step. */
  const commit = (fn: (parts: PartInstance[]) => PartInstance[], extra: Partial<EditorState> = {}) => {
    const { parts, past } = get();
    set({
      parts: fn(parts),
      past: [...past.slice(-HISTORY_LIMIT + 1), parts],
      future: [],
      dirty: true,
      ...extra,
    });
  };

  return {
    projectId: null,
    name: 'Untitled monster',
    description: '',
    parts: [],
    print: PrintSettingsSchema.parse({}),
    selected: null,
    gizmo: 'translate',
    snap: false,
    mirrorMode: true,
    showSockets: true,
    targetSocket: null,
    past: [],
    future: [],
    dirty: false,

    load: ({ id, name, description = '', document }) =>
      set({
        projectId: id,
        name,
        description,
        parts: document?.parts ?? [],
        print: PrintSettingsSchema.parse(document?.print ?? {}),
        selected: null,
        targetSocket: null,
        past: [],
        future: [],
        dirty: false,
      }),
    markSaved: (id) => set({ projectId: id, dirty: false }),
    toDocument: () => ({ schemaVersion: 1, parts: get().parts, print: get().print }),

    checkpoint: () => {
      const { parts, past } = get();
      set({ past: [...past.slice(-HISTORY_LIMIT + 1), parts], future: [], dirty: true });
    },
    undo: () => {
      const { past, future, parts, selected } = get();
      if (!past.length) return;
      const prev = past[past.length - 1];
      set({
        parts: prev,
        past: past.slice(0, -1),
        future: [parts, ...future],
        dirty: true,
        selected: prev.some((p) => p.uid === selected) ? selected : null,
      });
    },
    redo: () => {
      const { past, future, parts, selected } = get();
      if (!future.length) return;
      const next = future[0];
      set({
        parts: next,
        past: [...past, parts],
        future: future.slice(1),
        dirty: true,
        selected: next.some((p) => p.uid === selected) ? selected : null,
      });
    },

    addPart: (asset, target, surface) => {
      const { parts, selected, mirrorMode, targetSocket } = get();
      const { added, primary } = placePart(parts, catalog(), asset, {
        target: target ?? targetSocket,
        surface,
        preferred: selected,
        mirror: mirrorMode,
      });
      commit((ps) => [...ps, ...added], { selected: primary.uid, targetSocket: null });
      return primary.uid;
    },

    setTransform: (id, t, opts) => {
      if (opts?.commit) commit((ps) => ps.map((p) => (p.uid === id ? { ...p, transform: t } : p)));
      else set({ parts: get().parts.map((p) => (p.uid === id ? { ...p, transform: t } : p)), dirty: true });
    },
    setMaterial: (id, m) =>
      commit((ps) =>
        ps.map((p) => (p.uid === id || p.mirrorOf === id ? { ...p, material: { ...p.material, ...m } } : p)),
      ),
    rename: (id, name) => commit((ps) => ps.map((p) => (p.uid === id ? { ...p, name: name.slice(0, 80) } : p))),
    toggleVisible: (id) => commit((ps) => ps.map((p) => (p.uid === id ? { ...p, visible: !p.visible } : p))),

    remove: (id) => {
      const { parts, selected } = get();
      const doomed = new Set([id, ...descendants(parts, id).map((p) => p.uid)]);
      let grew = true;
      while (grew) {
        grew = false;
        for (const p of parts) {
          if (!doomed.has(p.uid) && ((p.mirrorOf && doomed.has(p.mirrorOf)) || (p.parentUid && doomed.has(p.parentUid)))) {
            doomed.add(p.uid);
            grew = true;
          }
        }
      }
      commit((ps) => ps.filter((p) => !doomed.has(p.uid)), {
        selected: selected && doomed.has(selected) ? null : selected,
      });
    },

    duplicate: (id) => {
      const { parts } = get();
      const src = parts.find((p) => p.uid === id);
      if (!src || src.mirrorOf) return;
      const subtree = [src, ...descendants(parts, id)];
      const map = new Map(subtree.map((p) => [p.uid, uid()]));
      const copies: PartInstance[] = subtree.map((p) => ({
        ...p,
        uid: map.get(p.uid)!,
        parentUid: p.uid === id ? p.parentUid : map.get(p.parentUid!)!,
        socket: p.uid === id ? null : p.socket,
        mirrorOf: p.mirrorOf ? (map.get(p.mirrorOf) ?? null) : null,
      }));
      const root = copies[0];
      const [x, y, z] = root.transform.position;
      root.transform = { ...root.transform, position: [x + 0.25, y, z + 0.1] };
      root.name = `${src.name} copy`;
      commit((ps) => [...ps, ...copies], { selected: root.uid });
    },

    addMirror: (id) => {
      const { parts } = get();
      const src = parts.find((p) => p.uid === id);
      if (!src || src.mirrorOf || !src.parentUid) return;
      if (parts.some((p) => p.mirrorOf === id)) return;
      const parent = parts.find((p) => p.uid === src.parentUid);
      const sock = parent && src.socket ? socketsOf(parent, catalog()).find((s) => s.name === src.socket) : undefined;
      const twinSocket = sock?.mirror && !isOccupied(parts, parent!.uid, sock.mirror) ? sock.mirror : null;
      commit((ps) => [
        ...ps,
        {
          ...src,
          uid: uid(),
          name: `${src.name} (mirror)`,
          socket: twinSocket,
          mirrorOf: src.uid,
          transform: mirrorTransform(src.transform),
        },
      ]);
    },

    unlinkMirror: (twinId) => {
      const { parts } = get();
      const twin = parts.find((p) => p.uid === twinId);
      const src = twin && parts.find((p) => p.uid === twin.mirrorOf);
      if (!twin || !src) return;
      // Bake the reflection: the twin takes the mirrored source transform and the
      // source's subtree is copied with every local transform conjugated by it.
      const subtree = descendants(parts, src.uid).filter((p) => !p.mirrorOf);
      const map = new Map(subtree.map((p) => [p.uid, uid()]));
      map.set(src.uid, twin.uid);
      const copies = subtree.map((p) => ({
        ...p,
        uid: map.get(p.uid)!,
        parentUid: map.get(p.parentUid!)!,
        transform: mirrorTransform(p.transform),
      }));
      commit((ps) => [
        ...ps.map((p) =>
          p.uid === twinId
            ? {
                ...p,
                mirrorOf: null,
                name: p.name.replace(' (mirror)', ''),
                transform: mirrorTransform(src.transform),
                material: src.material,
              }
            : p,
        ),
        ...copies,
      ]);
    },

    resetToSocket: (id) => {
      const { parts } = get();
      const p = parts.find((x) => x.uid === id);
      const asset = p && catalog()[p.assetId];
      if (!p || !asset) return;
      const parent = p.parentUid ? parts.find((x) => x.uid === p.parentUid) : null;
      const sock = parent && p.socket ? socketsOf(parent, catalog()).find((s) => s.name === p.socket) : null;
      if (!parent && asset.category !== 'body') {
        // A loose part (older projects): put it back on the creature.
        const inside = new Set([id, ...descendants(parts, id).map((d) => d.uid)]);
        const { primary } = placePart(parts.filter((x) => !inside.has(x.uid)), catalog(), asset, {});
        const { parentUid, socket, transform } = primary;
        commit((ps) => ps.map((x) => (x.uid === id ? { ...x, parentUid, socket, transform } : x)));
        return;
      }
      const base: Transform = sock ? socketTransform(sock) : { ...p.transform, rotation: [0, 0, 0] };
      if (sock?.upright && asset.mount === 'front') base.rotation = faceOutwards(base.rotation);
      const k = asset.defaultScale;
      get().setTransform(id, { position: base.position, rotation: base.rotation, scale: [k, k, k] }, { commit: true });
    },

    select: (id) => {
      const p = id ? get().parts.find((x) => x.uid === id) : null;
      set({ selected: p ? (p.mirrorOf ?? p.uid) : null });
    },
    setGizmo: (gizmo) => set({ gizmo }),
    setSnap: (snap) => set({ snap }),
    setMirrorMode: (mirrorMode) => set({ mirrorMode }),
    setShowSockets: (showSockets) => set({ showSockets }),
    setTargetSocket: (targetSocket) => set({ targetSocket }),
    setName: (name) => set({ name: name.slice(0, 80), dirty: true }),
    setPrint: (p) => set({ print: { ...get().print, ...p }, dirty: true }),
  };
});
