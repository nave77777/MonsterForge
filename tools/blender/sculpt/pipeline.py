"""
MonsterForge asset production pipeline (runs inside Blender via MCP).

For each asset: SDF sculpt → OpenVDB mesh → print mesh (≤60k tris) + browser
mesh → validation (manifold, holes, shells, self-intersections, wall
thickness per print profile) → exports (.blend .glb .stl .png .json) →
publish to the website's asset storage.

All work happens in a dedicated scene that is removed afterwards; the user's
open scenes are never modified.
"""
import json
import math
import os
import shutil
import time
import traceback

import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

import sdf

MM_PER_UNIT = 25.0
SCENE = "MF_Production"

PRINT_PROFILES = {
    "resin_standard": {"min_feature_mm": 0.3, "min_wall_mm": 0.6},
    "fdm_0.4mm": {"min_feature_mm": 0.8, "min_wall_mm": 1.2},
}

CATEGORY_DIRS = {
    "HEAD": "Heads", "BODY": "Bodies", "LEG": "Legs", "ARM": "Arms", "WING": "Wings",
    "EYES": "Eyes", "MOUTH": "Mouths", "HORN": "Horns", "SPIKE": "Spikes", "EAR": "Ears", "NOSE": "Noses", "FIN": "Fins",
    "TAIL": "Tails", "SPECIAL": "Special", "ARMOR": "Armor", "ACCESSORY": "Accessories",
}

# MonsterForge material presets (mirrors packages/shared MATERIAL_PRESET_DEFS).
PRESETS = {
    "flesh": dict(roughness=0.62, metalness=0.0), "scales": dict(roughness=0.42, metalness=0.05),
    "chitin": dict(roughness=0.22, metalness=0.15), "bone": dict(roughness=0.78, metalness=0.0),
    "metal": dict(roughness=0.32, metalness=0.95), "slime": dict(roughness=0.08, metalness=0.0),
    "obsidian": dict(roughness=0.12, metalness=0.3), "glow": dict(roughness=0.4, metalness=0.0),
}


class Paths:
    def __init__(self, root):
        self.root = root
        self.lib = os.path.join(root, "MonsterForge")
        for d in ("Source", "Exports", "Previews", "Metadata", "Validation", "Reports"):
            os.makedirs(os.path.join(self.lib, d), exist_ok=True)
        for d in CATEGORY_DIRS.values():
            os.makedirs(os.path.join(self.lib, "Assets", d), exist_ok=True)
        self.storage = os.path.join(root, "storage", "assets")

    def f(self, kind, name):
        return os.path.join(self.lib, kind, name)


# ---------------------------------------------------------------------------
# Scene
# ---------------------------------------------------------------------------


def scene():
    scn = bpy.data.scenes.get(SCENE) or bpy.data.scenes.new(SCENE)
    scn.unit_settings.system = "METRIC"
    scn.render.engine = "BLENDER_EEVEE"
    scn.render.resolution_x = scn.render.resolution_y = 900
    try:
        scn.eevee.taa_render_samples = 24
    except Exception:
        pass
    scn.view_settings.view_transform = "AgX"
    if not scn.world:
        scn.world = bpy.data.worlds.new("MF_ProductionWorld")
    scn.world.use_nodes = True
    bg = scn.world.node_tree.nodes.get("Background")
    bg.inputs[0].default_value = (0.11, 0.115, 0.125, 1)
    bg.inputs[1].default_value = 0.6
    _lights(scn)
    return scn


def _light(scn, name, loc, energy, size, color):
    ob = bpy.data.objects.get(name)
    if not ob:
        ob = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA"))
        scn.collection.objects.link(ob)
    ob.data.energy, ob.data.size, ob.data.color = energy, size, color
    ob.location = loc
    ob.rotation_euler = (Vector((0, 0, 0)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return ob


def _lights(scn):
    _light(scn, "MFP_Key", (2.0, -2.6, 2.6), 260, 1.8, (1.0, 0.95, 0.88))
    _light(scn, "MFP_Fill", (-2.8, -1.6, 1.0), 70, 2.6, (0.85, 0.9, 1.0))
    _light(scn, "MFP_Rim", (0.4, 3.0, 2.2), 220, 1.5, (0.9, 0.95, 1.0))


def cleanup_scene():
    """Remove the production scene and everything it created."""
    scn = bpy.data.scenes.get(SCENE)
    if not scn:
        return
    for ob in list(scn.collection.objects):
        data = ob.data
        bpy.data.objects.remove(ob, do_unlink=True)
        for coll in (bpy.data.meshes, bpy.data.lights, bpy.data.cameras):
            try:
                if data and data.users == 0 and data.name in coll and coll[data.name] == data:
                    coll.remove(data)
            except ReferenceError:
                pass
    w = scn.world
    bpy.data.scenes.remove(scn)
    if w and w.users == 0:
        bpy.data.worlds.remove(w)
    for m in list(bpy.data.materials):
        if m.name.startswith("MF_") and m.users == 0:
            bpy.data.materials.remove(m)


# ---------------------------------------------------------------------------
# Mesh helpers
# ---------------------------------------------------------------------------


def mesh_from_arrays(name, verts, tris):
    """Build a Blender mesh from a triangle array (fast path, no operators)."""
    tris = np.asarray(tris, np.int32).reshape(-1, 3)
    me = bpy.data.meshes.new(name)
    me.vertices.add(len(verts))
    me.vertices.foreach_set("co", np.asarray(verts, np.float32).ravel())
    me.loops.add(len(tris) * 3)
    me.loops.foreach_set("vertex_index", tris.ravel())
    me.polygons.add(len(tris))
    me.polygons.foreach_set("loop_start", np.arange(0, len(tris) * 3, 3, dtype=np.int32))
    me.update(calc_edges=True)
    me.validate(clean_customdata=False)
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    me.shade_smooth()
    return me


def tri_count(me):
    return len(me.polygons)


def drop_fragments(verts, faces, min_frac=0.005):
    """Remove disconnected shells smaller than min_frac of the face count (meshing debris)."""
    faces = np.asarray(faces, np.int64).reshape(-1, 3)
    n = len(verts)
    parent = np.arange(n)

    def find(a):
        root = a
        while parent[root] != root:
            root = parent[root]
        while parent[a] != root:
            parent[a], a = root, parent[a]
        return root

    for a, b, c in faces:
        ra, rb, rc = find(a), find(b), find(c)
        if ra != rb:
            parent[ra] = rb
        if rc != rb:
            parent[rc] = rb
    roots = np.array([find(i) for i in range(n)])
    face_root = roots[faces[:, 0]]
    ids, counts = np.unique(face_root, return_counts=True)
    keep_roots = set(ids[counts >= max(min_frac * len(faces), 1)].tolist()) or {ids[counts.argmax()]}
    keep = np.isin(face_root, list(keep_roots))
    removed = {"shells": int(len(ids) - len(keep_roots)), "faces": int((~keep).sum())}
    faces = faces[keep]
    used = np.unique(faces)
    remap = np.full(n, -1, np.int64)
    remap[used] = np.arange(len(used))
    return np.asarray(verts)[used], remap[faces], removed


def mesh_under(grid, lo, voxel, target):
    """Adaptive VDB meshing; coarsen the grid if adaptivity alone can't reach the target."""
    for stride in (1, 2, 3, 4):
        g = grid[::stride, ::stride, ::stride] if stride > 1 else grid
        v, f, a = sdf.mesh_to_target(g, lo, voxel * stride, target)
        if len(f) <= target:
            return v, f, {"stride": stride, "adaptivity": a}
    return v, f, {"stride": stride, "adaptivity": a}


# ---------------------------------------------------------------------------
# Writers (pure Python, no operators: safe to run from timers)
# ---------------------------------------------------------------------------


def _arrays(me):
    me.calc_loop_triangles()
    co = np.empty(len(me.vertices) * 3, np.float32)
    me.vertices.foreach_get("co", co)
    nrm = np.empty(len(me.vertices) * 3, np.float32)
    me.vertices.foreach_get("normal", nrm)
    tri = np.empty(len(me.loop_triangles) * 3, np.int32)
    me.loop_triangles.foreach_get("vertices", tri)
    return co.reshape(-1, 3), nrm.reshape(-1, 3), tri.reshape(-1, 3)


def write_stl(me, path, scale=MM_PER_UNIT):
    co, _, tri = _arrays(me)
    p = co[tri] * scale
    n = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0])
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    rec = np.zeros(len(tri), dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    rec["n"], rec["v"] = n, p
    with open(path, "wb") as f:
        f.write(b"MonsterForge STL (mm)".ljust(80, b" "))
        f.write(np.uint32(len(tri)).tobytes())
        f.write(rec.tobytes())


def to_linear(color):
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]


def paint_vertices(co, paints, voxel):
    """Linear RGB + mix amount per vertex; later zones paint over earlier ones.
    Coverage falls off over one voxel, so zone borders are smooth, not stair-stepped."""
    rgb, alpha = np.zeros((len(co), 3), np.float32), np.zeros(len(co), np.float32)
    for shape, color in paints:
        d = shape(co)
        c = np.array(to_linear(color), np.float32)
        a = np.clip(0.5 - (d - 0.7 * voxel) / voxel, 0, 1)
        new = a + alpha * (1 - a)
        mixed = (c * a[:, None] + rgb * (alpha * (1 - a))[:, None]) / np.maximum(new, 1e-6)[:, None]
        rgb = np.where((new > 1e-6)[:, None], mixed, np.where((d < 5 * voxel)[:, None], c, rgb))
        alpha = new
    return np.concatenate([rgb, alpha[:, None]], 1).astype(np.float32)


def write_glb(me, path, mat_name, preset, color, kind=None, paint=None):
    import struct

    co, nrm, tri = _arrays(me)
    yup = lambda a: np.stack([a[:, 0], a[:, 2], -a[:, 1]], 1).astype(np.float32)  # noqa: E731
    pos, nor, idx = yup(co), yup(nrm), tri.astype(np.uint32).ravel()
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    material = {"name": mat_name, "pbrMetallicRoughness": {"baseColorFactor": lin + [1.0],
                "metallicFactor": PRESETS[preset]["metalness"], "roughnessFactor": PRESETS[preset]["roughness"]}}
    if preset == "glow":
        material["emissiveFactor"] = lin
    blobs = [pos.tobytes(), nor.tobytes(), idx.tobytes()]
    if paint is not None:
        blobs.append(np.round(np.clip(paint, 0, 1) * 255).astype(np.uint8).tobytes())
    views, off = [], 0
    for i, b in enumerate(blobs):
        views.append({"buffer": 0, "byteOffset": off, "byteLength": len(b), "target": 34963 if i == 2 else 34962})
        off += (len(b) + 3) & ~3
    binbuf = bytearray(off)
    for v, b in zip(views, blobs):
        binbuf[v["byteOffset"]:v["byteOffset"] + len(b)] = b
    doc = {
        "asset": {"version": "2.0", "generator": f"MonsterForge pipeline / Blender {bpy.app.version_string}"},
        "scene": 0, "scenes": [{"nodes": [0]}], "nodes": [{"name": mat_name[3:], "mesh": 0}],
        "meshes": [{"name": mat_name[3:], "primitives": [{"attributes": {"POSITION": 0, "NORMAL": 1}, "indices": 2, "material": 0}]}],
        "materials": [material],
        "accessors": [
            {"bufferView": 0, "componentType": 5126, "count": len(pos), "type": "VEC3", "min": pos.min(0).tolist(), "max": pos.max(0).tolist()},
            {"bufferView": 1, "componentType": 5126, "count": len(nor), "type": "VEC3"},
            {"bufferView": 2, "componentType": 5125, "count": len(idx), "type": "SCALAR"}],
        "bufferViews": views, "buffers": [{"byteLength": len(binbuf)}],
    }
    if paint is not None:
        doc["meshes"][0]["primitives"][0]["attributes"]["_PAINT"] = 3
        doc["accessors"].append({"bufferView": 3, "componentType": 5121, "normalized": True, "count": len(pos), "type": "VEC4"})
    js = json.dumps(doc).encode()
    js += b" " * ((4 - len(js) % 4) % 4)
    total = 12 + 8 + len(js) + 8 + len(binbuf)
    with open(path, "wb") as f:
        f.write(struct.pack("<III", 0x46546C67, 2, total))
        f.write(struct.pack("<II", len(js), 0x4E4F534A) + js)
        f.write(struct.pack("<II", len(binbuf), 0x004E4942) + bytes(binbuf))


def material(name, preset, color, kind=None, painted=False):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    rgb = tuple(int(color[i:i + 2], 16) / 255 for i in (1, 3, 5))
    lin = tuple(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb)
    b.inputs["Base Color"].default_value = (*lin, 1)
    b.inputs["Roughness"].default_value = PRESETS[preset]["roughness"]
    b.inputs["Metallic"].default_value = PRESETS[preset]["metalness"]
    if preset == "glow":
        b.inputs["Emission Color"].default_value = (*lin, 1)
        b.inputs["Emission Strength"].default_value = 2.0
    if painted:
        nt = m.node_tree
        attr = nt.nodes.new("ShaderNodeVertexColor")
        attr.layer_name = "Paint"
        for sock, base in (("Base Color", (*lin, 1)), *((("Emission Color", (*lin, 1)),) if preset == "glow" else ())):
            mix = nt.nodes.new("ShaderNodeMix")
            mix.data_type = "RGBA"
            mix.inputs[6].default_value = base
            nt.links.new(attr.outputs["Alpha"], mix.inputs[0])
            nt.links.new(attr.outputs["Color"], mix.inputs[7])
            nt.links.new(mix.outputs[2], b.inputs[sock])
    if kind == "crystal":
        b.inputs["Transmission Weight"].default_value = 0.6
        b.inputs["Roughness"].default_value = 0.08
    return m


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------


def validate(obj):
    me = obj.data
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.verts.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    boundary = sum(1 for e in bm.edges if e.is_boundary)
    non_manifold = sum(1 for e in bm.edges if not e.is_manifold and not e.is_boundary)
    degenerate = sum(1 for f in bm.faces if f.calc_area() < 1e-12)

    # Shells (connected components).
    n = len(bm.verts)
    parent = np.arange(n)

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for e in bm.edges:
        a, b = find(e.verts[0].index), find(e.verts[1].index)
        if a != b:
            parent[a] = b
    roots = {}
    for i in range(n):
        r = find(i)
        roots[r] = roots.get(r, 0) + 1
    shells = len(roots)
    small_shells = sum(1 for c in roots.values() if c < 0.002 * n)

    # Self-intersections (face pairs overlapping that share no vertex).
    tree = BVHTree.FromBMesh(bm)
    self_hits = 0
    for a, b in tree.overlap(tree):
        if a < b and not (set(v.index for v in bm.faces[a].verts) & set(v.index for v in bm.faces[b].verts)):
            self_hits += 1

    # Wall thickness: cast inward from sampled vertices.
    rng = np.random.default_rng(1)
    idx = rng.choice(n, size=min(2500, n), replace=False)
    thick = []
    for i in idx:
        v = bm.verts[int(i)]
        nrm = v.normal
        if nrm.length < 0.5:
            continue
        o = v.co - nrm * 1e-4
        hit, _, _, dist = tree.ray_cast(o, -nrm)
        if hit is not None:
            thick.append(dist * MM_PER_UNIT)
    thick = np.array(thick) if thick else np.array([99.0])
    bm.free()

    dims_mm = [round(d * MM_PER_UNIT, 2) for d in obj.dimensions]
    profiles = {}
    for name, prof in PRINT_PROFILES.items():
        frac = float((thick < prof["min_feature_mm"]).mean())
        profiles[name] = {
            "min_feature_mm": prof["min_feature_mm"],
            "thin_sample_fraction": round(frac, 4),
            "status": "pass" if frac < 0.01 else ("warning" if frac < 0.06 else "fail"),
        }

    warnings = []
    if boundary:
        warnings.append(f"{boundary} open boundary edges")
    if non_manifold:
        warnings.append(f"{non_manifold} non-manifold edges")
    if shells > 1:
        warnings.append(f"{shells} disconnected shells ({small_shells} tiny)")
    if self_hits:
        warnings.append(f"{self_hits} self-intersecting face pairs (from decimation)")
    if degenerate:
        warnings.append(f"{degenerate} degenerate faces")
    for name, pr in profiles.items():
        if pr["status"] != "pass":
            warnings.append(f"{name}: {pr['thin_sample_fraction'] * 100:.1f}% of sampled points thinner than {pr['min_feature_mm']} mm at reference scale")

    watertight = boundary == 0 and non_manifold == 0
    status = "printable" if watertight and shells == 1 and profiles["resin_standard"]["status"] != "fail" else "needs_review"
    repairs = []
    if shells > 1:
        repairs.append("Remove tiny shells or fuse with voxel remesh (tools/blender/validate_print.py).")
    if self_hits:
        repairs.append("Re-export print mesh with lower decimation or run validate_print.py (voxel remesh) before slicing.")
    if any(p["status"] != "pass" for p in profiles.values()):
        repairs.append("Print at a larger scale, or thicken thin tips for FDM (min 0.8 mm features).")
    return {
        "watertight": watertight,
        "open_boundary_edges": boundary,
        "non_manifold_edges": non_manifold,
        "degenerate_faces": degenerate,
        "shells": shells,
        "self_intersecting_pairs": self_hits,
        "min_sampled_thickness_mm": round(float(thick.min()), 3),
        "median_sampled_thickness_mm": round(float(np.median(thick)), 3),
        "profiles": profiles,
        "dimensions_mm": dims_mm,
        "printability_status": status,
        "warnings": warnings,
        "proposed_repairs": repairs,
    }


# ---------------------------------------------------------------------------
# Export + preview
# ---------------------------------------------------------------------------


def _override(scn, obj):
    vl = scn.view_layers[0]
    for o in scn.collection.objects:
        o.select_set(False, view_layer=vl)
    obj.select_set(True, view_layer=vl)
    vl.objects.active = obj
    win = bpy.context.window_manager.windows[0]
    return bpy.context.temp_override(window=win, scene=scn, view_layer=vl, active_object=obj, object=obj,
                                     selected_objects=[obj], selected_editable_objects=[obj])


def export_glb(scn, obj, path):
    with _override(scn, obj):
        bpy.ops.export_scene.gltf(filepath=path, export_format="GLB", use_selection=True, export_yup=True,
                                  export_apply=True, export_materials="EXPORT", export_normals=True,
                                  export_texcoords=False, export_cameras=False, export_lights=False)


def export_stl(scn, obj, path):
    with _override(scn, obj):
        bpy.ops.wm.stl_export(filepath=path, export_selected_objects=True, global_scale=MM_PER_UNIT,
                              ascii_format=False, apply_modifiers=True)


def render_preview(scn, obj, path, front=False):
    if front:  # parts that look along +Z are shown face-on, their +Y up
        obj.matrix_world = Matrix.Rotation(math.pi / 2, 4, "X")
    cam = bpy.data.objects.get("MFP_Cam")
    if not cam:
        cam = bpy.data.objects.new("MFP_Cam", bpy.data.cameras.new("MFP_Cam"))
        scn.collection.objects.link(cam)
    scn.camera = cam
    cam.data.lens = 70
    corners = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    lo = Vector([min(c[i] for c in corners) for i in range(3)])
    hi = Vector([max(c[i] for c in corners) for i in range(3)])
    center = (lo + hi) / 2
    radius = (hi - lo).length / 2
    fov = 2 * math.atan(18 / cam.data.lens)
    dist = radius / math.sin(fov / 2) * 1.02
    d = Vector((0.42, -0.85, 0.32) if front else (0.62, -0.75, 0.42)).normalized()
    cam.location = center + d * dist
    cam.rotation_euler = (center - cam.location).to_track_quat("-Z", "Y").to_euler()
    cam.data.clip_start, cam.data.clip_end = dist * 0.01, dist * 10
    # Scale lights with the subject.
    for name, base in (("MFP_Key", (2.0, -2.6, 2.6)), ("MFP_Fill", (-2.8, -1.6, 1.0)), ("MFP_Rim", (0.4, 3.0, 2.2))):
        lt = bpy.data.objects[name]
        k = max(radius, 0.05 if front or radius < 0.45 else 0.3) * 1.4
        lt.location = center + Vector(base) * k
        if radius < 0.45:  # small parts: same exposure as a mid-sized one
            lt.data.energy *= k * k
            lt.data.size *= k
        lt.rotation_euler = (center - lt.location).to_track_quat("-Z", "Y").to_euler()
    scn.render.filepath = path
    bpy.ops.render.render(write_still=True, scene=scn.name)
    if front:
        obj.matrix_world = Matrix.Identity(4)


# ---------------------------------------------------------------------------
# Produce one asset
# ---------------------------------------------------------------------------


_STATUS = {"path": None, "base": {}}


def _stage(name):
    """Record the current pipeline stage (diagnostics if a step hangs)."""
    if _STATUS["path"]:
        with open(_STATUS["path"], "w", encoding="utf-8") as f:
            json.dump({**_STATUS["base"], "stage": name, "t": round(time.time(), 1)}, f)


def produce(asset, root, web_target=16000, print_target=60000, publish=True):
    t0 = time.time()
    _stage("build")
    paths = Paths(root)
    scn = scene()
    aid = asset["id"]
    shape, info = asset["build"]()
    if info.get("sockets"):
        asset["sockets"] = info["sockets"]
    t_build = time.time()

    lo, hi = np.asarray(shape.lo, np.float32), np.asarray(shape.hi, np.float32)
    # Safety guard: a modular part should never exceed ~4 units (100 mm at reference scale).
    # Fail fast instead of allocating a gigantic grid (this once froze Blender).
    if float((hi - lo).max()) > 6.0:
        raise RuntimeError(f"Asset extent {float((hi - lo).max()):.1f} u exceeds the 6 u safety limit — design bug")
    # Coarse pass to find the true extent (primitive bounding boxes are loose).
    _stage("bounds")
    cv = float((hi - lo).max()) / 56
    cgrid, _, _ = sdf.sample_sparse(shape, lo - 2 * cv, hi + 2 * cv, cv, block=4)
    inside = np.argwhere(cgrid < cv * 0.5)
    if len(inside):
        lo = (lo - 2 * cv + inside.min(0) * cv - cv).astype(np.float32)
        hi = (lo + (inside.max(0) - inside.min(0) + 2) * cv + cv).astype(np.float32)
    del cgrid
    maxdim = float((hi - lo).max())
    voxel = float(min(max(maxdim / asset.get("res", 230), asset.get("min_voxel", 0.0022)), 0.008))
    margin = voxel * 4
    glo = lo - margin
    cells = float(np.prod(np.ceil((hi - lo + 2 * margin) / voxel) + 1))
    if cells > 80e6:
        raise RuntimeError(f"Grid of {cells / 1e6:.0f}M voxels exceeds the 80M safety limit (extent {maxdim:.2f} u)")
    _stage("sample")
    grid, active, blocks = sdf.sample_sparse(shape, glo, hi + margin, voxel)
    _stage("mesh")
    t_mesh = time.time()

    sv, sf = sdf.mesh_from_grid(grid, glo, voxel, 0.0)
    sculpt_tris = len(sf)
    if not sculpt_tris:
        raise RuntimeError("SDF produced an empty mesh")
    if sculpt_tris > print_target:
        sv, sf, print_lod = mesh_under(grid, glo, voxel, print_target)
    else:
        print_lod = {"stride": 1, "adaptivity": 0.0}
    paints = info.get("paint") or []
    if paints and sculpt_tris > 24000:
        # Painted zones need evenly sized triangles for clean edges: resample instead of decimating.
        vw = voxel * math.sqrt(sculpt_tris / 21000)
        g2, _, _ = sdf.sample_sparse(shape, lo - vw * 4, hi + vw * 4, vw)
        wv, wf = sdf.mesh_from_grid(g2, lo - vw * 4, vw, 0.0)
        web_lod = {"voxel": round(vw, 5), "adaptivity": 0.0}
        del g2
    else:
        vw = voxel
        wv, wf, web_lod = mesh_under(grid, glo, voxel, 24000 if paints else web_target)
    del grid
    sv, sf, dropped_print = drop_fragments(sv, sf)
    wv, wf, _ = drop_fragments(wv, wf)
    print_me = mesh_from_arrays(aid + "_print", sv, sf)
    web_me = mesh_from_arrays(aid + "_web", wv, wf)

    mat = material("MF_" + aid, asset["material"], asset["color"], asset.get("kind"), bool(paints))
    paint = None
    if paints:
        for me, tol in ((print_me, voxel), (web_me, vw)):
            co = np.empty(len(me.vertices) * 3, np.float32)
            me.vertices.foreach_get("co", co)
            paint = paint_vertices(co.reshape(-1, 3), paints, tol)
            layer = me.color_attributes.new("Paint", "FLOAT_COLOR", "POINT")
            layer.data.foreach_set("color", paint.ravel())
    print_obj = bpy.data.objects.new(aid, print_me)
    web_obj = bpy.data.objects.new(aid + "_browser", web_me)
    for o, me in ((print_obj, print_me), (web_obj, web_me)):
        me.materials.clear()
        me.materials.append(mat)
        scn.collection.objects.link(o)
    print_obj["mf_id"] = web_obj["mf_id"] = aid
    print_obj["mf_role"], web_obj["mf_role"] = "print", "browser"

    _stage("validate")
    report = validate(print_obj)
    report["repairs_applied"] = (
        [f"Removed {dropped_print['shells']} tiny meshing fragments ({dropped_print['faces']} faces, "
         f"each <0.5% of the mesh) left where sculpt detail was finer than the voxel size."]
        if dropped_print["shells"] else [])
    _stage("export")
    t_val = time.time()

    archive_previous(paths, aid)
    blend = paths.f("Source", aid + ".blend")
    glb = paths.f("Exports", aid + ".glb")
    stl = paths.f("Exports", aid + ".stl")
    png = paths.f("Previews", aid + ".png")
    meta_p = paths.f("Metadata", aid + ".json")
    val_p = paths.f("Validation", aid + ".json")

    write_glb(web_me, glb, mat.name, asset["material"], asset["color"], asset.get("kind"), paint)
    write_stl(print_me, stl)
    shown, hidden = (web_obj, print_obj) if paints else (print_obj, web_obj)
    hidden.hide_render = True
    _stage("render")
    render_preview(scn, shown, png, asset.get("web_category") in ("eyes", "mouth", "nose"))
    _stage("write")
    hidden.hide_render = False
    bpy.data.libraries.write(blend, {print_obj, web_obj}, path_remap="RELATIVE_ALL", compress=True)

    dims = report["dimensions_mm"]
    meta = {
        "id": aid,
        "name": asset["name"],
        "category": CATEGORY_DIRS[aid.split("_")[1]],
        "subcategory": asset.get("sub", ""),
        "description": asset["desc"],
        "style": "MonsterForge sculpted miniature (procedural volumetric sculpt)",
        "supported_printers": ["resin", "fdm"],
        "reference_scale": f"1 unit = {MM_PER_UNIT} mm (75 mm creature scale)",
        "dimensions_mm": {"x": dims[0], "y": dims[1], "z": dims[2]},
        "polygon_count": {"sculpt_source": sculpt_tris, "print": tri_count(print_me), "browser": tri_count(web_me)},
        "lod": {"sculpt_voxel_units": round(voxel, 5), "print": print_lod, "browser": web_lod,
                "method": "OpenVDB level-set meshing with adaptive decimation"},
        "material_names": [mat.name],
        "material_preset": asset["material"],
        "default_color": asset["color"],
        "origin": info.get("origin", "attachment point at (0,0,0)"),
        "pivot": info.get("pivot", "same as origin"),
        "orientation": "Blender Z-up, front -Y (GLB: Y-up, front +Z)",
        "recommended_attachment_area": asset.get("attach", info.get("attach", "")),
        "variants": asset.get("variants", []),
        "printability_status": report["printability_status"],
        "validation_warnings": report["warnings"],
        "source_file": f"Source/{aid}.blend",
        "browser_file": f"Exports/{aid}.glb",
        "print_file": f"Exports/{aid}.stl",
        "preview_file": f"Previews/{aid}.png",
        "validation_file": f"Validation/{aid}.json",
        "tags": asset.get("tags", []),
        "created_with": f"Blender {bpy.app.version_string} via Blender MCP",
    }
    with open(meta_p, "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2)
    with open(val_p, "w", encoding="utf-8") as f:
        json.dump({"id": aid, "checked_mesh": "print", **report}, f, indent=2)
    with open(os.path.join(paths.lib, "Assets", CATEGORY_DIRS[aid.split("_")[1]], aid + ".json"), "w", encoding="utf-8") as f:
        json.dump({"id": aid, "metadata": f"../../Metadata/{aid}.json"}, f)

    if publish:
        publish_web(paths, asset, meta, glb, png, web_me)

    for o in (print_obj, web_obj):
        bpy.data.objects.remove(o, do_unlink=True)
    for me in (print_me, web_me):
        bpy.data.meshes.remove(me)

    files = {k: os.path.exists(p) and os.path.getsize(p) > 0 for k, p in
             (("blend", blend), ("glb", glb), ("stl", stl), ("png", png), ("json", meta_p))}
    return {
        "id": aid, "status": report["printability_status"], "warnings": report["warnings"], "files": files,
        "tris": meta["polygon_count"], "dims_mm": dims, "voxel": round(voxel, 4),
        "seconds": {"build": round(t_build - t0, 1), "mesh": round(t_mesh - t_build, 1),
                    "validate": round(t_val - t_mesh, 1), "total": round(time.time() - t0, 1)},
    }


def archive_previous(paths, aid):
    """Never overwrite a completed asset: move its previous files to Archive/<id>/revN/."""
    old = [paths.f("Source", aid + ".blend"), paths.f("Exports", aid + ".glb"), paths.f("Exports", aid + ".stl"),
           paths.f("Previews", aid + ".png"), paths.f("Metadata", aid + ".json"), paths.f("Validation", aid + ".json")]
    if not os.path.exists(old[0]):
        return None
    base = os.path.join(paths.lib, "Archive", aid)
    n = 1
    while os.path.exists(os.path.join(base, f"rev{n}")):
        n += 1
    dest = os.path.join(base, f"rev{n}")
    os.makedirs(dest)
    for p in old:
        if os.path.exists(p):
            shutil.move(p, os.path.join(dest, os.path.basename(p)))
    return dest


def publish_web(paths, asset, meta, glb, png, web_me):
    """Copy the browser GLB + preview into the website's storage as an AssetManifest."""
    web_id = asset["id"].lower()
    cat = asset["web_category"]
    folder = os.path.join(paths.storage, cat, web_id)
    os.makedirs(folder, exist_ok=True)
    shutil.copyfile(glb, os.path.join(folder, "model.glb"))
    shutil.copyfile(png, os.path.join(folder, "preview.png"))
    corners = np.array([v.co[:] for v in web_me.vertices])
    size = corners.max(0) - corners.min(0)
    manifest = {
        "id": web_id,
        "name": asset["name"],
        "category": cat,
        "description": asset["desc"],
        "tags": asset.get("tags", []) + [asset["id"].lower()],
        "version": "1.0.0",
        "model": "model.glb",
        "preview": "preview.png",
        "anchor": [0, 0, 0],
        "sockets": asset.get("sockets", []),
        "defaultScale": 1,
        "mirrorable": asset.get("mirrorable", False),
        "mount": asset.get("mount", "up"),
        "prefers": asset.get("prefers", []),
        "defaultMaterial": asset["material"],
        "defaultColor": asset["color"],
        "stats": {"triangles": meta["polygon_count"]["browser"], "vertices": len(web_me.vertices),
                  "bounds": [round(float(size[0]), 3), round(float(size[2]), 3), round(float(size[1]), 3)]},
        "author": "MonsterForge contributors",
        "license": "CC-BY-4.0",
        "source": "blender",
    }
    with open(os.path.join(folder, "asset.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)


def run_batch_async(assets, root, label, status_path, on_done=None):
    """Produce assets one per timer tick so Blender's event loop (and MCP) stay responsive."""
    state = {"i": 0, "results": [], "t0": time.time()}

    def tick():
        i = state["i"]
        if i >= len(assets):
            _STATUS["path"] = None
            finish_batch(state["results"], root, label, status_path, state["t0"])
            if on_done:
                on_done()
            return None
        a = assets[i]
        _STATUS["path"] = status_path
        _STATUS["base"] = {"state": "running", "batch": label, "index": i, "of": len(assets), "current": a["id"],
                           "done": [r["id"] for r in state["results"]]}
        _stage("start")
        try:
            state["results"].append(produce(a, root))
        except Exception:
            state["results"].append({"id": a["id"], "status": "error", "error": traceback.format_exc()[-1500:]})
        state["i"] += 1
        return 0.3

    bpy.app.timers.register(tick, first_interval=0.2)


def finish_batch(results, root, label, status_path, t0):
    paths = Paths(root)
    cleanup_scene()
    report = {
        "batch": label,
        "seconds": round(time.time() - t0, 1),
        "completed": [r["id"] for r in results if r["status"] != "error"],
        "passed_validation": [r["id"] for r in results if r["status"] == "printable"],
        "needs_review": [{"id": r["id"], "warnings": r["warnings"]} for r in results if r["status"] == "needs_review"],
        "errors": [{"id": r["id"], "error": r["error"]} for r in results if r["status"] == "error"],
        "exports": {r["id"]: r.get("files") for r in results},
        "details": results,
    }
    with open(os.path.join(paths.lib, "Reports", f"batch_{label}.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    with open(status_path, "w", encoding="utf-8") as f:
        json.dump({"state": "done", "batch": label, "seconds": report["seconds"],
                   "completed": len(report["completed"]), "passed": len(report["passed_validation"]),
                   "errors": [e["id"] for e in report["errors"]]}, f)
    return report
