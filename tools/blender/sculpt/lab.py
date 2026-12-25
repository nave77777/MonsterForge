"""
Review studio for sculpt quality gates: grey-primer clay, 3-point lighting,
fixed camera set (front / side / rear / three-quarter / close-up).
Everything lives in its own scene so other work in the session is untouched.
"""
import math
import os

import bpy
from mathutils import Vector

SCENE = "MF_SculptLab"


def scene():
    scn = bpy.data.scenes.get(SCENE) or bpy.data.scenes.new(SCENE)
    scn.render.engine = "BLENDER_EEVEE"
    scn.render.resolution_x = 1200
    scn.render.resolution_y = 1200
    scn.render.film_transparent = False
    scn.view_settings.view_transform = "AgX"
    scn.view_settings.look = "AgX - Medium High Contrast"
    if not scn.world:
        scn.world = bpy.data.worlds.new("MF_LabWorld")
    w = scn.world
    w.use_nodes = True
    bg = w.node_tree.nodes.get("Background")
    bg.inputs[0].default_value = (0.045, 0.047, 0.055, 1)
    bg.inputs[1].default_value = 1.0
    return scn


def clay():
    m = bpy.data.materials.get("MF_GreyPrimer") or bpy.data.materials.new("MF_GreyPrimer")
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (0.42, 0.42, 0.43, 1)
    b.inputs["Roughness"].default_value = 0.62
    return m


def _light(scn, name, kind, loc, energy, size, color=(1, 1, 1)):
    ob = bpy.data.objects.get(name)
    if not ob:
        ob = bpy.data.objects.new(name, bpy.data.lights.new(name, kind))
        scn.collection.objects.link(ob)
    ob.data.energy = energy
    ob.data.color = color
    if kind == "AREA":
        ob.data.size = size
    ob.location = loc
    ob.rotation_euler = (Vector((0, 0, 0.35)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return ob


def lights(scn):
    _light(scn, "MF_Key", "AREA", (1.2, -1.6, 1.5), 80, 1.0, (1.0, 0.96, 0.9))
    _light(scn, "MF_Fill", "AREA", (-1.6, -1.0, 0.7), 18, 1.6, (0.85, 0.9, 1.0))
    _light(scn, "MF_Rim", "AREA", (0.2, 1.8, 1.4), 70, 0.8, (0.9, 0.95, 1.0))


def camera(scn):
    cam = bpy.data.objects.get("MF_Cam")
    if not cam:
        cam = bpy.data.objects.new("MF_Cam", bpy.data.cameras.new("MF_Cam"))
        scn.collection.objects.link(cam)
    scn.camera = cam
    cam.data.lens = 85
    return cam


VIEWS = {
    "front": (0, -1),
    "three_quarter": (-50, -1),
    "side": (-90, -1),
    "rear": (180, -1),
    "close_up": (-30, -0.45),
}


def run_async(job, status_path):
    """Run a long job on Blender's main-thread timer so the MCP call returns at once.
    Writes {"state": "running"|"done"|"error", ...} to status_path."""
    import json
    import time
    import traceback

    def write(d):
        with open(status_path, "w", encoding="utf-8") as f:
            json.dump(d, f, indent=1)

    write({"state": "queued"})

    def tick():
        t = time.time()
        write({"state": "running"})
        try:
            out = job()
            write({"state": "done", "seconds": round(time.time() - t, 1), "result": out})
        except Exception:
            write({"state": "error", "trace": traceback.format_exc()})
        return None

    bpy.app.timers.register(tick, first_interval=0.1)


def build_mesh(name, shape, bounds, voxel, scn_name=SCENE):
    """Mesh an SDF shape into a smooth-shaded object in the lab scene."""
    import bmesh
    import sdf

    verts, faces = sdf.mesh_from_shape(shape, *bounds, voxel=voxel)
    scn = scene()
    old = bpy.data.objects.get(name)
    if old:
        bpy.data.objects.remove(old, do_unlink=True)
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts.tolist(), [], faces)
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    me.shade_smooth()
    me.materials.append(clay())
    ob = bpy.data.objects.new(name, me)
    scn.collection.objects.link(ob)
    return {"verts": len(verts), "faces": len(faces), "dims": [round(d, 3) for d in ob.dimensions]}


def render_views(obj, out_dir, target=(0, 0, 0.33), dist=2.6, elev=0.12, views=None):
    scn = scene()
    lights(scn)
    cam = camera(scn)
    os.makedirs(out_dir, exist_ok=True)
    paths = []
    t = Vector(target)
    for name, (az, dscale) in (views or VIEWS).items():
        a = math.radians(az)
        d = dist * abs(dscale)
        look = t + Vector((0.07, -0.25, 0.04)) if name == "close_up" else t
        cam.location = look + Vector((math.sin(a) * d, -math.cos(a) * d, elev * d + 0.05))
        cam.rotation_euler = (look - cam.location).to_track_quat("-Z", "Y").to_euler()
        scn.render.filepath = os.path.join(out_dir, f"{name}.png")
        bpy.ops.render.render(write_still=True, scene=scn.name)
        paths.append(scn.render.filepath)
    return paths
