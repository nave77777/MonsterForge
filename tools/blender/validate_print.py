"""
MonsterForge — watertight print pipeline (Blender, headless).

Takes an STL exported from the Forge (overlapping part shells), fuses it into a
single watertight solid with a voxel remesh, decimates back to a sensible
density, checks manifoldness and writes a clean STL plus a JSON report.

Usage:
    blender -b -P tools/blender/validate_print.py -- --in monster.stl --out monster-solid.stl [--detail 0.12]

--detail is the voxel size in millimetres (smaller = finer, slower). 0.08–0.15
suits 28–75 mm miniatures on resin printers.
"""

import argparse
import json
import sys

import bmesh
import bpy


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--in", dest="src", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--detail", type=float, default=0.12)
    p.add_argument("--max-tris", type=int, default=600_000)
    return p.parse_args(argv)


def analyse(obj):
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    open_edges = sum(1 for e in bm.edges if e.is_boundary)
    non_manifold = sum(1 for e in bm.edges if not e.is_manifold)
    shells = 0
    seen = set()
    for f in bm.faces:
        if f.index in seen:
            continue
        shells += 1
        stack = [f]
        while stack:
            cur = stack.pop()
            if cur.index in seen:
                continue
            seen.add(cur.index)
            for e in cur.edges:
                stack.extend(lf for lf in e.link_faces if lf.index not in seen)
    bm.faces.ensure_lookup_table()
    tris = sum(len(f.verts) - 2 for f in bm.faces)
    dims = list(obj.dimensions)
    bm.free()
    return {
        "triangles": tris,
        "shells": shells,
        "openEdges": open_edges,
        "nonManifoldEdges": non_manifold,
        "sizeMm": [round(d, 2) for d in dims],
        "watertight": open_edges == 0 and non_manifold == 0,
    }


def main():
    a = parse_args()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.wm.stl_import(filepath=a.src)
    obj = bpy.context.selected_objects[0]
    bpy.context.view_layer.objects.active = obj
    before = analyse(obj)

    rm = obj.modifiers.new("fuse", "REMESH")
    rm.mode = "VOXEL"
    rm.voxel_size = a.detail
    rm.use_smooth_shade = False
    bpy.ops.object.modifier_apply(modifier=rm.name)

    tris = sum(len(p.vertices) - 2 for p in obj.data.polygons)
    if tris > a.max_tris:
        dec = obj.modifiers.new("reduce", "DECIMATE")
        dec.ratio = a.max_tris / tris
        bpy.ops.object.modifier_apply(modifier=dec.name)

    after = analyse(obj)
    bpy.ops.wm.stl_export(filepath=a.out, export_selected_objects=True, ascii_format=False)

    report = {"input": before, "output": after, "voxelSizeMm": a.detail}
    with open(a.out.rsplit(".", 1)[0] + ".report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(json.dumps(report, indent=2))
    sys.exit(0 if after["watertight"] else 2)


if __name__ == "__main__":
    main()
