"""
MonsterForge — Blender asset exporter.

Exports every collection named ``MF_<id>`` in the open .blend file as a
MonsterForge asset:

    storage/assets/<category>/<id>/model.glb
    storage/assets/<category>/<id>/asset.json

Authoring conventions (Blender, Z-up, metres):
  * The creature faces **-Y**. Its left side is **+X**. (MonsterForge is Y-up,
    facing +Z; the glTF exporter's Y-up conversion maps one onto the other.)
  * The asset's origin is the point that sits on the parent socket.
  * Collection custom properties:
        mf_name, mf_category, mf_description, mf_tags ("a, b"),
        mf_material (flesh|scales|chitin|bone|metal|slime|obsidian|glow),
        mf_color ("#rrggbb", optional), mf_mirrorable (bool), mf_scale (float)
  * Sockets are Empties named ``SOCKET_<name>`` inside the collection, with
    custom props ``accepts`` ("arms" or "horns, accessories") and optional
    ``mirror`` (name of the paired socket, e.g. arm_l <-> arm_r).

Usage (headless):
    blender -b creatures.blend -P tools/blender/export_asset.py -- --out storage/assets [--only MF_ogre_head]

Then run ``npm run assets:sync`` (or restart the server) to index the files.
"""

import argparse
import json
import os
import sys

import bpy
from mathutils import Matrix

CATEGORIES = {"body", "head", "eyes", "mouth", "horns", "arms", "legs", "wings", "tail", "spikes", "accessories"}
MATERIALS = {"flesh", "scales", "chitin", "bone", "metal", "slime", "obsidian", "glow"}

# Blender (Z-up) -> glTF (Y-up): (x, y, z) -> (x, z, -y)
TO_YUP = Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, -1, 0, 0), (0, 0, 0, 1)))


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True, help="storage/assets directory")
    p.add_argument("--only", help="export a single collection")
    return p.parse_args(argv)


def r(v, n=4):
    return round(float(v), n)


def socket_defs(coll, origin_inv):
    sockets = []
    for obj in coll.all_objects:
        if obj.type != "EMPTY" or not obj.name.startswith("SOCKET_"):
            continue
        name = obj.name[len("SOCKET_"):].split(".")[0].lower()
        local = TO_YUP @ origin_inv @ obj.matrix_world @ TO_YUP.inverted()
        loc = local.to_translation()
        rot = local.to_euler("XYZ")
        accepts = [a.strip() for a in str(obj.get("accepts", "")).split(",") if a.strip()]
        bad = [a for a in accepts if a not in CATEGORIES]
        if not accepts or bad:
            raise ValueError(f"{obj.name}: 'accepts' must list categories from {sorted(CATEGORIES)}")
        s = {"name": name, "position": [r(loc.x), r(loc.y), r(loc.z)], "rotation": [r(rot.x), r(rot.y), r(rot.z)], "accepts": accepts}
        if obj.get("mirror"):
            s["mirror"] = str(obj["mirror"])
        sockets.append(s)
    return sorted(sockets, key=lambda s: s["name"])


def mesh_stats(meshes, origin_inv):
    deps = bpy.context.evaluated_depsgraph_get()
    tris = verts = 0
    lo = [float("inf")] * 3
    hi = [float("-inf")] * 3
    for obj in meshes:
        ev = obj.evaluated_get(deps)
        me = ev.to_mesh()
        me.calc_loop_triangles()
        tris += len(me.loop_triangles)
        verts += len(me.vertices)
        m = TO_YUP @ origin_inv @ obj.matrix_world
        for v in me.vertices:
            p = m @ v.co
            for i in range(3):
                lo[i] = min(lo[i], p[i])
                hi[i] = max(hi[i], p[i])
        ev.to_mesh_clear()
    return {"triangles": tris, "vertices": verts, "bounds": [r(hi[i] - lo[i], 3) for i in range(3)]}


def export_collection(coll, out_root):
    asset_id = coll.name[3:].lower()
    category = str(coll.get("mf_category", "")).lower()
    if category not in CATEGORIES:
        raise ValueError(f"{coll.name}: mf_category must be one of {sorted(CATEGORIES)}")
    material = str(coll.get("mf_material", "flesh")).lower()
    if material not in MATERIALS:
        raise ValueError(f"{coll.name}: mf_material must be one of {sorted(MATERIALS)}")

    meshes = [o for o in coll.all_objects if o.type == "MESH"]
    if not meshes:
        raise ValueError(f"{coll.name}: no mesh objects")

    # Asset origin = collection instance offset (set it to the attachment point).
    origin_inv = Matrix.Translation(coll.instance_offset).inverted()

    folder = os.path.join(out_root, category, asset_id)
    os.makedirs(folder, exist_ok=True)

    bpy.ops.object.select_all(action="DESELECT")
    for o in meshes:
        o.select_set(True)
    bpy.context.view_layer.objects.active = meshes[0]

    # Temporarily shift so the attachment point is the world origin.
    for o in meshes:
        o.matrix_world = origin_inv @ o.matrix_world
    try:
        bpy.ops.export_scene.gltf(
            filepath=os.path.join(folder, "model.glb"),
            export_format="GLB",
            use_selection=True,
            export_yup=True,
            export_apply=True,
            export_materials="NONE",
            export_normals=True,
            export_texcoords=True,
            export_draco_mesh_compression_enable=False,
        )
    finally:
        inv = origin_inv.inverted()
        for o in meshes:
            o.matrix_world = inv @ o.matrix_world

    manifest = {
        "id": asset_id,
        "name": str(coll.get("mf_name", asset_id.replace("_", " ").title())),
        "category": category,
        "description": str(coll.get("mf_description", "")),
        "tags": [t.strip().lower() for t in str(coll.get("mf_tags", "")).split(",") if t.strip()],
        "version": str(coll.get("mf_version", "1.0.0")),
        "model": "model.glb",
        "anchor": [0, 0, 0],
        "sockets": socket_defs(coll, origin_inv),
        "defaultScale": float(coll.get("mf_scale", 1.0)),
        "mirrorable": bool(coll.get("mf_mirrorable", category in {"eyes", "horns", "arms", "legs", "wings"})),
        "defaultMaterial": material,
        "stats": mesh_stats(meshes, origin_inv),
        "author": str(coll.get("mf_author", "MonsterForge")),
        "license": str(coll.get("mf_license", "MonsterForge Standard")),
        "source": "blender",
    }
    if coll.get("mf_color"):
        manifest["defaultColor"] = str(coll["mf_color"])

    # Keep a previously baked preview.
    old = os.path.join(folder, "asset.json")
    if os.path.exists(old):
        with open(old, encoding="utf-8") as f:
            prev = json.load(f).get("preview")
        if prev:
            manifest["preview"] = prev

    with open(old, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    return manifest


def main():
    args = parse_args()
    done, failed = [], []
    for coll in bpy.data.collections:
        if not coll.name.startswith("MF_") or (args.only and coll.name != args.only):
            continue
        try:
            m = export_collection(coll, os.path.abspath(args.out))
            done.append(m["id"])
            print(f"  ok   {m['category']:<12} {m['id']:<24} {m['stats']['triangles']} tris, {len(m['sockets'])} sockets")
        except Exception as exc:  # noqa: BLE001 — report every asset, keep going
            failed.append(coll.name)
            print(f"  FAIL {coll.name}: {exc}")
    print(f"\nExported {len(done)} assets, {len(failed)} failed.")
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
