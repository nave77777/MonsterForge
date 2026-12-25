"""
Body / torso builders. Origin = body centre of mass. Blender Z-up, faces -Y.
Each builder returns (shape, info) with editor sockets (editor space: Y-up, front +Z).
"""
import math

import numpy as np

from kit import *  # noqa: F401,F403
from sdf import (blend, box, capsule, carve, cell_pattern, clip_plane, cylinder, displace, ellipsoid, intersect,
                 mirror_x, polygon_slab, ridge_pattern, round_cone, shell, sphere, torus, transform, tube, union)

LIMB_SLOTS = ["spikes", "special", "armor", "accessories"]


def E(p):
    """Blender point -> editor point."""
    return [round(float(p[0]), 4), round(float(p[2]), 4), round(float(-p[1]), 4)]


def S(name, p, accepts, rot=(0, 0, 0), mirror=None):
    s = {"name": name, "position": E(p), "rotation": [float(r) for r in rot], "accepts": accepts}
    if mirror:
        s["mirror"] = mirror
    return s


def pair(base, p, accepts, rot=(0, 0, 0)):
    return [S(f"{base}_l", p, accepts, rot, f"{base}_r"),
            S(f"{base}_r", (-p[0], p[1], p[2]), accepts, (rot[0], -rot[1], -rot[2]), f"{base}_l")]


def biped_sockets(neck, arm, leg, tail, wing, spine, chest, collar, extra_arm=None):
    s = [S("neck", neck, ["head", "special"]), *pair("arm", arm, ["arms", "legs", "special"], (0, 0, 0.3)),
         *pair("leg", leg, ["legs"]), S("tail", tail, ["tail", "special"], (-0.25, 0, 0)),
         *pair("wing", wing, ["wings", "special"], (0, -0.35, 0.2)), S("spine", spine, LIMB_SLOTS),
         S("chest", chest, ["armor", "accessories", "special"]), S("collar", collar, ["accessories", "armor", "special"])]
    if extra_arm:
        s += pair("arm2", extra_arm, ["arms", "special"], (0, 0, 0.5))
    return s


def quad_sockets(neck, front, hind, tail, wing, spine, chest, collar, neck_rot=0.6):
    return [S("neck", neck, ["head", "special"], (neck_rot, 0, 0)), *pair("arm", front, ["legs", "arms"]),
            *pair("leg", hind, ["legs"]), S("tail", tail, ["tail", "special"], (-0.15, 0, 0)),
            *pair("wing", wing, ["wings", "special"], (0, -0.35, 0.2)), S("spine", spine, LIMB_SLOTS),
            S("chest", chest, ["armor", "accessories", "special"]), S("collar", collar, ["accessories", "armor", "special"])]


def _finish(shape, p, seed, size, protect=()):
    for s in p.get("add", []):
        shape = blend(p.get("add_k", 0.04), shape, s)
    for s in p.get("cut", []):
        shape = carve(shape, p.get("cut_k", 0.01), s)
    if p.get("spines"):
        sp = p["spines"]
        pts = [lerp(sp["from"], sp["to"], t) for t in np.linspace(0, 1, sp["n"])]
        sizes = [sp["size"] * (1 - 0.4 * abs(t - 0.4)) for t in np.linspace(0, 1, sp["n"])]
        shape = blend(0.02, shape, spike_row(pts, sp.get("normal", (0, 0, 1)), sizes, lean=sp.get("lean", (0, 0.5, 0))))
    if p.get("surface"):
        shape = surface(shape, p["surface"], size, seed, mask=keep_off(*protect) if protect else None,
                        amp_mul=p.get("amp", 1.0), flow=p.get("flow", (0, 1, -0.3)))
    for s in p.get("post_cut", []):
        shape = carve(shape, 0.004, s)
    return shape


# ---------------------------------------------------------------------------


def biped_torso(p, seed=0):
    w = p.get("w", 1.0)  # width factor
    d = p.get("d", 1.0)  # depth factor
    m = p.get("muscle", 1.0)
    rib = ellipsoid((0, 0, 0.2), (0.34 * w, 0.24 * d, 0.36))
    waist = ellipsoid((0, 0.01, -0.22), (0.26 * w * p.get("waist", 1.0), 0.19 * d, 0.22))
    pelvis = ellipsoid((0, 0.03, -0.44), (0.29 * w, 0.21 * d, 0.15))
    neck = round_cone((0, 0.02, 0.5), (0, 0.0, 0.66), 0.14 * w, 0.12 * w)
    body = blend(0.12, rib, waist, pelvis, neck)
    muscles = [mirror_x(ellipsoid((0.16 * w, -0.17 * d, 0.32), (0.15 * w * m, 0.08 * m, 0.11 * m), (0, 0, 0.15))),  # pecs
               mirror_x(ellipsoid((0.15 * w, 0.06, 0.53), (0.14 * w * m, 0.1, 0.07 * m), (0, 0.4, 0))),  # traps
               mirror_x(sphere((0.39 * w, 0.0, 0.42), 0.13 * m)),  # deltoids
               mirror_x(ellipsoid((0.27 * w, 0.1 * d, 0.12), (0.08 * m, 0.13, 0.2 * m), (0, 0, -0.2))),  # lats
               mirror_x(ellipsoid((0.17 * w, -0.1 * d, -0.3), (0.07, 0.1, 0.13), (0, 0, 0.3)))]  # obliques
    for i, z in enumerate((0.08, -0.06, -0.2)):
        muscles.append(mirror_x(ellipsoid((0.065 * w, -0.2 * d + i * 0.008, z), (0.06 * m, 0.04 * m, 0.055))))
    body = blend(0.05 * m, body, *muscles)
    cuts = [box((0, -0.24 * d, -0.06), (0.006, 0.05, 0.22), round_r=0.005),  # linea alba
            box((0, 0.2 * d, 0.1), (0.008, 0.06, 0.4), round_r=0.006)]  # spine furrow
    body = carve(body, 0.015, *cuts)
    if p.get("ribs"):
        ribs = [mirror_x(torus((0, 0.02, 0.05 + 0.09 * i), 0.31 * w - 0.01 * i, 0.012, (math.pi / 2, 0, 0))) for i in range(4)]
        body = carve(body, 0.01, *ribs)
    shape = _finish(body, p, seed, 1.2)
    sockets = biped_sockets(neck=(0, 0, 0.66), arm=(0.48 * w, 0, 0.42), leg=(0.17 * w, 0, -0.52), tail=(0, 0.2, -0.45),
                            wing=(0.22 * w, 0.22 * d, 0.38), spine=(0, 0.25 * d, 0.15), chest=(0, -0.28 * d, 0.22),
                            collar=(0, 0, 0.58), extra_arm=(0.36 * w, -0.05, 0.08) if p.get("extra_arms") else None)
    return shape, {"sockets": sockets, "attach": "Upright torso; neck, shoulders, hips, tail and back sockets"}


def quadruped_torso(p, seed=0):
    L = p.get("len", 1.0)
    h = p.get("h", 1.0)
    w = p.get("w", 1.0)
    L *= 1.15  # longer trunk: reads as a torso rather than a lump
    chest = ellipsoid((0, -0.32 * L, 0.0), (0.26 * w, 0.32 * L, 0.3 * h))
    keel = ellipsoid((0, -0.3 * L, -0.12 * h), (0.16 * w, 0.26 * L, 0.2 * h))
    belly = ellipsoid((0, 0.0, 0.0), (0.23 * w * p.get("belly", 1.0), 0.38 * L, 0.22 * h * p.get("belly", 1.0)))
    hips = ellipsoid((0, 0.38 * L, 0.05 * h), (0.24 * w, 0.24 * L, 0.24 * h))
    back = capsule((0, -0.45 * L, 0.18 * h), (0, 0.45 * L, 0.16 * h), 0.12 * w)  # flat top line
    neck = round_cone((0, -0.5 * L, 0.1 * h), (0, -0.62 * L, 0.2 * h), 0.17 * w, 0.13 * w)
    body = blend(0.16, chest, keel, belly, hips, back, neck)
    muscles = [mirror_x(ellipsoid((0.2 * w, -0.3 * L, 0.12 * h), (0.09, 0.16 * L, 0.14 * h), (0.3, 0, 0))),  # scapula
               mirror_x(ellipsoid((0.21 * w, 0.38 * L, 0.06 * h), (0.09, 0.18 * L, 0.16 * h))),  # haunch
               mirror_x(ellipsoid((0.2 * w, -0.38 * L, -0.18 * h), (0.09, 0.12, 0.12 * h)))]  # elbow mass
    body = blend(0.05, body, *muscles)
    if p.get("ribs", True):
        ribs = [mirror_x(round_cone((0.26 * w, -0.1 * L + 0.08 * i * L, 0.12 * h), (0.24 * w, -0.06 * L + 0.08 * i * L, -0.18 * h), 0.012, 0.01)) for i in range(4)]
        body = carve(body, 0.012, *ribs)
    if p.get("ridge", True):
        body = blend(0.03, body, tube([(0, -0.5 * L, 0.33 * h), (0, -0.2 * L, 0.32 * h), (0, 0.2 * L, 0.27 * h), (0, 0.55 * L, 0.18 * h)], [0.03] * 4))
    if p.get("hump"):
        body = blend(0.08, body, ellipsoid((0, -0.25 * L, 0.3 * h), (0.2 * w, 0.25 * L, 0.14 * h * p["hump"])))
    shape = _finish(body, p, seed, 1.3)
    sockets = quad_sockets(neck=(0, -0.66 * L, 0.36 * h), front=(0.22 * w, -0.34 * L, -0.25 * h), hind=(0.22 * w, 0.38 * L, -0.2 * h),
                           tail=(0, 0.6 * L, 0.06 * h), wing=(0.18 * w, -0.2 * L, 0.3 * h), spine=(0, 0.0, 0.32 * h),
                           chest=(0, -0.58 * L, -0.05 * h), collar=(0, -0.52 * L, 0.22 * h))
    return shape, {"sockets": sockets, "attach": "Horizontal quadruped trunk; neck front, legs below, tail behind"}


def insect_body(p, seed=0):
    n_ab = p.get("segments", 6)
    thorax = blend(0.03, ellipsoid((0, -0.25, 0.05), (0.2, 0.22, 0.17)), ellipsoid((0, -0.48, 0.08), (0.14, 0.1, 0.12)))
    ab = []
    ab_len = p.get("abdomen_len", 0.7)
    for i in range(n_ab):
        t = i / (n_ab - 1)
        c = (0, 0.12 + t * ab_len, 0.06 + p.get("ab_lift", 0.0) * t - 0.08 * math.sin(t * math.pi) * p.get("sag", 1))
        r = p.get("ab_r", 0.24) * (1 - 0.65 * t ** 1.4) * (1.0 + 0.15 * math.sin(t * math.pi))
        ab.append(ellipsoid(c, (r * p.get("ab_w", 1.0), ab_len / n_ab * 0.75, r * 0.8)))
    abdomen = blend(0.02, *ab)
    waist = round_cone((0, -0.06, 0.04), (0, 0.12, 0.06), 0.06, 0.08)
    body = blend(0.02, thorax, waist, abdomen)
    if p.get("pronotum"):
        body = blend(0.03, body, clip_plane(ellipsoid((0, -0.3, 0.1), (0.26, 0.28, 0.2)), (0, 0, 0.08), (0, 0, 1), k=0.02))
    shape = _finish(body, p, seed, 1.2)
    sockets = [S("neck", (0, -0.58, 0.1), ["head", "special"], (1.3, 0, 0)),
               *pair("arm", (0.17, -0.42, -0.04), ["arms", "legs"]), *pair("leg", (0.2, -0.22, -0.06), ["legs"]),
               *pair("leg2", (0.18, -0.06, -0.06), ["legs"]), S("tail", (0, 0.12 + ab_len + 0.05, 0.06), ["tail", "special"]),
               *pair("wing", (0.12, -0.2, 0.2), ["wings"], (0, -0.35, 0.2)), S("spine", (0, -0.25, 0.22), LIMB_SLOTS)]
    return shape, {"sockets": sockets, "attach": "Thorax carries head, three leg pairs and wings; abdomen behind"}


def arachnid_body(p, seed=0):
    ceph = ellipsoid((0, -0.25, 0.05), (0.26, 0.3, 0.14))
    ab = ellipsoid((0, 0.32, 0.15), tuple(x * p.get("ab_scale", 1.0) for x in (0.34, 0.4, 0.32)))
    pedicel = round_cone((0, 0.0, 0.06), (0, 0.06, 0.1), 0.07, 0.07)
    body = blend(0.02, ceph, pedicel, ab)
    body = blend(0.01, body, union(*[sphere((0, 0.72, 0.1 - 0.02 * i), 0.03 - 0.005 * i) for i in range(3)]))  # spinnerets
    if p.get("pattern", True):
        body = carve(body, 0.006, mirror_x(tube([(0.08, 0.1, 0.42), (0.14, 0.35, 0.44), (0.08, 0.6, 0.32)], [0.012, 0.014, 0.01])))
    shape = _finish(body, p, seed, 1.2)
    legs = []
    for i, y in enumerate((-0.42, -0.3, -0.16, -0.04)):
        nm = ("arm", "leg", "leg2", "leg3")[i]
        legs += pair(nm, (0.22, y, -0.02), ["legs", "arms"], (0, 0.4 - i * 0.25, 0))
    sockets = [S("neck", (0, -0.55, 0.05), ["head", "special"], (1.4, 0, 0)), *legs, S("spine", (0, 0.3, 0.45), LIMB_SLOTS),
               S("tail", (0, 0.72, 0.12), ["tail", "special"])]
    return shape, {"sockets": sockets, "attach": "Cephalothorax with four leg-socket pairs; abdomen behind"}


def serpent_body(p, seed=0):
    pts, radii = [], []
    n = 22
    turns = p.get("turns", 1.4)
    for i in range(n):
        t = i / (n - 1)
        a = t * turns * 2 * math.pi
        rr = 0.42 * (1 - 0.45 * t)
        pts.append((math.cos(a) * rr, math.sin(a) * rr, -0.25 + t * p.get("rise", 0.9)))
        radii.append(0.16 * (1 - 0.35 * t))
    body = tube(pts, radii)
    # Belly scutes along the inner coil + scales.
    body = displace(body, 0.006, ridge_pattern((0, 0, 1), 0.035, sharp=4), mask=lambda P: np.clip(-(P[:, 2] + 0.15) / 0.1, 0, 1))
    shape = _finish(body, p, seed, 1.2)
    top = pts[-1]
    sockets = [S("neck", top, ["head", "special"], (0.2, 0, 0)), S("spine", (0, 0, 0.3), LIMB_SLOTS),
               *pair("arm", (0.3, -0.1, 0.25), ["arms", "special"]), *pair("wing", (0.15, 0.2, 0.4), ["wings"], (0, -0.35, 0.2))]
    return shape, {"sockets": sockets, "attach": "Coiled body; neck socket at the raised end"}


def fish_body(p, seed=0):
    L = p.get("len", 1.3)
    hgt = p.get("h", 0.32)
    wid = p.get("w", 0.24)
    segs = []
    for i in range(10):
        t = i / 9
        r = math.sin(math.pi * (0.15 + 0.8 * t)) ** 0.8
        segs.append(ellipsoid((0, -L / 2 + t * L, 0), (wid * r + 0.03, L / 6, hgt * r + 0.03)))
    body = blend(0.22, *segs)
    fins = [polygon_slab([(0, 0), (0.05, 0.3), (0.3, 0.05)], 0.03, 0.01)]
    dorsal = transform(polygon_slab([(-0.0, 0), (0.25, 0.32 * p.get("fin", 1)), (0.45, 0.0)], 0.035, 0.012), (0, -0.15, hgt * 0.8), (0, 0, math.pi / 2))
    pect = mirror_x(transform(fins[0], (wid * 0.8, -L * 0.2, -hgt * 0.3), (0.2, 0.5, -0.3)))
    body = blend(0.03, body, dorsal, pect)
    if p.get("ventral", True):
        body = blend(0.03, body, mirror_x(transform(fins[0], (wid * 0.4, L * 0.15, -hgt * 0.7), (0.0, 1.2, -0.6))))
    body = carve(body, 0.006, *[mirror_x(box((wid * 0.95, -L * 0.36 + i * 0.035, 0.0), (0.03, 0.006, hgt * 0.5), (0.2, 0, 0))) for i in range(3)])
    body = carve(body, 0.004, mirror_x(tube([(wid * 0.95, -L * 0.3, 0.02), (wid, 0, 0.03), (wid * 0.6, L * 0.4, 0.02)], [0.006] * 3)))
    shape = _finish(body, p, seed, 1.3)
    sockets = [S("neck", (0, -L / 2 - 0.02, 0), ["head", "special"], (math.pi / 2, 0, 0)), S("tail", (0, L / 2, 0), ["tail", "special"], (0, 0, 0)),
               *pair("arm", (wid, -L * 0.15, -0.1), ["arms", "legs", "special"]), *pair("wing", (wid * 0.7, -0.1, hgt * 0.6), ["wings", "special"], (0, -0.35, 0.2)),
               S("spine", (0, 0.1, hgt), LIMB_SLOTS)]
    return shape, {"sockets": sockets, "attach": "Streamlined body; head socket front, tail socket back"}


def shell_body(p, seed=0):
    dome = clip_plane(ellipsoid((0, 0, 0.0), (0.5, 0.6, 0.38)), (0, 0, -0.06), (0, 0, 1), k=0.03)
    rim = torus((0, 0, -0.04), 0.52, 0.05, (0, 0, 0))
    rim = transform(rim, (0, 0, 0))
    plastron = ellipsoid((0, 0, -0.12), (0.42, 0.52, 0.1))
    body = blend(0.03, dome, plastron)
    body = blend(0.02, body, intersect(torus((0, 0, -0.05), 0.5, 0.06), ellipsoid((0, 0, -0.05), (0.6, 0.66, 0.1))))
    # Scute grooves: hexagonal plates carved into the dome.
    body = displace(body, 0.012, cell_pattern(0.2, seed, jitter=0.35), mask=lambda P: np.clip((P[:, 2] + 0.02) / 0.06, 0, 1))
    body = carve(body, 0.01, *[cylinder((x, y, -0.2), (x, y, 0.0), 0.12) for x, y in ((0.3, -0.4), (-0.3, -0.4), (0.3, 0.4), (-0.3, 0.4))])
    shape = _finish(body, p, seed, 1.2)
    sockets = quad_sockets(neck=(0, -0.58, -0.04), front=(0.3, -0.4, -0.12), hind=(0.3, 0.4, -0.12), tail=(0, 0.6, -0.06),
                           wing=(0.2, -0.1, 0.3), spine=(0, 0, 0.38), chest=(0, -0.5, -0.15), collar=(0, -0.5, 0.0), neck_rot=1.2)
    return shape, {"sockets": sockets, "attach": "Shell with four limb openings, neck front, tail back"}


def skeleton_torso(p, seed=0):
    spine = union(*[cylinder((0, 0.15, z), (0, 0.15, z + 0.045), 0.045, round_r=0.012) for z in np.arange(-0.5, 0.6, 0.07)])
    spine = blend(0.01, spine, union(*[round_cone((0, 0.16, z + 0.02), (0, 0.26, z - 0.02), 0.022, 0.012) for z in np.arange(-0.45, 0.55, 0.07)]))
    ribs = []
    for i in range(7):
        z = 0.42 - i * 0.075
        r = 0.3 - abs(i - 2.5) * 0.02
        pts = [(0.03, 0.15, z), (r * 0.9, 0.08, z - 0.02), (r, -0.08, z - 0.06), (r * 0.6, -0.2, z - 0.1), (0.08, -0.24, z - 0.1 - 0.01 * i)]
        ribs.append(mirror_x(tube(pts, [0.02, 0.018, 0.017, 0.016, 0.016])))
    sternum = box((0, -0.24, 0.15), (0.04, 0.02, 0.24), round_r=0.015)
    pelvis = blend(0.03, mirror_x(ellipsoid((0.17, 0.08, -0.5), (0.13, 0.05, 0.11), (0.3, 0.4, 0))), cylinder((0, 0.15, -0.55), (0, 0.15, -0.45), 0.06))
    clav = mirror_x(capsule((0.04, -0.18, 0.48), (0.3, 0.0, 0.5), 0.02))
    scap = mirror_x(ellipsoid((0.2, 0.2, 0.36), (0.1, 0.02, 0.13), (0, 0, 0.3)))
    body = blend(0.012, spine, union(*ribs), sternum, pelvis, clav, scap)
    shape = _finish(body, p, seed, 1.2)
    sockets = biped_sockets(neck=(0, 0.15, 0.6), arm=(0.36, 0.0, 0.48), leg=(0.2, 0.08, -0.55), tail=(0, 0.2, -0.55),
                            wing=(0.2, 0.25, 0.38), spine=(0, 0.28, 0.1), chest=(0, -0.26, 0.15), collar=(0, 0.05, 0.55))
    return shape, {"sockets": sockets, "attach": "Spine, ribcage and pelvis; humanoid sockets"}


def machine_torso(p, seed=0):
    core = box((0, 0, 0.15), (0.32, 0.22, 0.32), round_r=0.05)
    abdomen = cylinder((0, 0, -0.45), (0, 0, -0.1), 0.18, round_r=0.03)
    rings = union(*[torus((0, 0, z), 0.19, 0.022) for z in (-0.38, -0.3, -0.22)])
    hips = box((0, 0, -0.5), (0.3, 0.17, 0.08), round_r=0.03)
    plates = [mirror_x(box((0.18, -0.2, 0.25), (0.12, 0.04, 0.16), (0.1, 0.25, 0), round_r=0.02)),
              mirror_x(cylinder((0.38, 0, 0.38), (0.32, 0, 0.38), 0.12, round_r=0.02))]
    body = union(core, abdomen, rings, hips, *plates)
    reactor = cylinder((0, -0.23, 0.18), (0, -0.28, 0.18), 0.08, round_r=0.015)
    body = carve(body, 0.004, cylinder((0, -0.2, 0.18), (0, -0.32, 0.18), 0.09))
    body = union(body, reactor, torus((0, -0.24, 0.18), 0.095, 0.014, (math.pi / 2, 0, 0)))
    grooves = [box((0, -0.22, z), (0.3, 0.01, 0.004)) for z in (0.0, 0.4)] + [mirror_x(box((0.33, 0, z), (0.01, 0.2, 0.004))) for z in (-0.02, 0.32)]
    vents = [mirror_x(box((0.16, 0.22, 0.05 + i * 0.05), (0.08, 0.012, 0.012), round_r=0.004)) for i in range(4)]
    body = carve(body, 0.002, *grooves, *vents)
    pistons = [mirror_x(cylinder((0.12, 0.1, -0.1), (0.2, 0.06, -0.45), 0.025, round_r=0.008))]
    body = union(body, *pistons, rivets([(x, -0.225, z) for x in (-0.27, 0.27) for z in (-0.08, 0.38)], 0.014))
    if p.get("wear"):
        body = displace(body, 0.003, cell_pattern(0.06, seed, jitter=1.0))
    for s in p.get("add", []):
        body = union(body, s)
    sockets = biped_sockets(neck=(0, 0, 0.5), arm=(0.46, 0, 0.38), leg=(0.2, 0, -0.58), tail=(0, 0.18, -0.5),
                            wing=(0.22, 0.24, 0.35), spine=(0, 0.24, 0.15), chest=(0, -0.3, 0.18), collar=(0, 0, 0.47))
    return body, {"sockets": sockets, "attach": "Armoured chassis; humanoid sockets"}


def golem_torso(p, seed=0):
    rng = np.random.default_rng(seed)
    blocks = [box((0, 0, 0.2), (0.38, 0.26, 0.3), (0.04, -0.03, 0.05), round_r=0.05),
              box((0, 0.02, -0.25), (0.28, 0.22, 0.2), (-0.05, 0.06, -0.04), round_r=0.05),
              box((0, 0.03, -0.52), (0.32, 0.22, 0.1), (0.03, 0, 0.05), round_r=0.04),
              mirror_x(box((0.42, 0, 0.42), (0.16, 0.18, 0.13), (0.2, 0.1, 0.3), round_r=0.04))]
    for _ in range(10):
        c = (rng.uniform(-0.35, 0.35), rng.uniform(-0.2, 0.25), rng.uniform(-0.5, 0.5))
        blocks.append(box(c, tuple(rng.uniform(0.06, 0.12, 3)), tuple(rng.uniform(-0.5, 0.5, 3)), round_r=0.02))
    body = blend(0.02, *blocks)
    body = carve(body, 0.01, sphere((0, -0.28, 0.2), 0.09))
    body = union(body, sphere((0, -0.22, 0.2), 0.075))  # rune core
    cracks = [round_cone(tuple(rng.uniform(-0.3, 0.3, 3) * (1, 0.3, 1) + (0, -0.25, 0)), tuple(rng.uniform(-0.3, 0.3, 3) * (1, 0.3, 1) + (0, -0.25, 0)), 0.008, 0.004) for _ in range(8)]
    body = carve(body, 0.004, *cracks)
    body = surface(body, "stone", 1.2, seed)
    sockets = biped_sockets(neck=(0, 0, 0.52), arm=(0.56, 0, 0.42), leg=(0.2, 0, -0.6), tail=(0, 0.22, -0.5),
                            wing=(0.25, 0.26, 0.38), spine=(0, 0.28, 0.15), chest=(0, -0.3, 0.2), collar=(0, 0, 0.48))
    return body, {"sockets": sockets, "attach": "Stacked stone torso; humanoid sockets"}


def plant_body(p, seed=0):
    bulb = ellipsoid((0, 0, 0.05), (0.38, 0.38, 0.42))
    mouth_top = clip_plane(ellipsoid((0, -0.05, 0.38), (0.34, 0.3, 0.22)), (0, 0, 0.36), (0, 0.4, 1), k=0.02)
    body = blend(0.05, bulb, mouth_top)
    body = carve(body, 0.02, ellipsoid((0, -0.25, 0.3), (0.26, 0.2, 0.1), (0.4, 0, 0)))
    teeth = [round_cone((math.sin(a) * 0.25, -0.22 + math.cos(a) * 0.05, 0.32), (math.sin(a) * 0.24, -0.26, 0.24), 0.025, MIN_TIP)
             for a in np.linspace(-1.2, 1.2, 9)]
    body = blend(0.008, body, union(*teeth))
    leaves = []
    for i in range(6):
        a = i / 6 * 2 * math.pi
        leaf = polygon_slab([(0, 0), (0.12, 0.08), (0.42, 0.04), (0.55, 0.0), (0.42, -0.05), (0.12, -0.06)], 0.025, 0.01)
        leaves.append(transform(leaf, (math.cos(a) * 0.3, math.sin(a) * 0.3, -0.25), (0, -0.35, a)))
    roots = [tube([(math.cos(a) * 0.2, math.sin(a) * 0.2, -0.3), (math.cos(a) * 0.4, math.sin(a) * 0.4, -0.45), (math.cos(a) * 0.55, math.sin(a) * 0.5, -0.5)], [0.05, 0.035, 0.015])
             for a in np.linspace(0, 2 * math.pi, 5, endpoint=False)]
    body = blend(0.04, body, union(*leaves), union(*roots))
    body = displace(body, 0.006, ridge_pattern((0, 0, 1), 0.06, sharp=2), mask=lambda P: np.clip((0.3 - P[:, 2]) / 0.1, 0, 1) * np.clip((P[:, 2] + 0.2) / 0.1, 0, 1))
    body = surface(body, "skin", 1.2, seed)
    sockets = [S("neck", (0, 0, 0.45), ["head", "special"]), *pair("arm", (0.35, 0, 0.1), ["arms", "special"], (0, 0, 0.6)),
               S("spine", (0, 0.3, 0.2), LIMB_SLOTS), S("chest", (0, -0.35, 0.0), ["armor", "accessories", "special"])]
    return body, {"sockets": sockets, "attach": "Bulb body on roots; tendril/arm sockets on the sides"}


def blob_torso(p, seed=0):
    rng = np.random.default_rng(seed)
    lobes = [ellipsoid((0, 0, 0), (0.4, 0.35, 0.45))]
    for _ in range(9):
        lobes.append(sphere(tuple(rng.uniform(-0.3, 0.3, 3)), rng.uniform(0.12, 0.22)))
    body = blend(0.1, *lobes)
    protect = []
    for i in range(4):
        c = tuple(rng.uniform(-0.25, 0.25, 3) * (1, 0.2, 1) + (0, -0.36, 0))
        add, cut = eye(c, rng.uniform(0.03, 0.05), lid=0.3)
        body = carve(body, 0.01, cut)
        body = blend(0.006, body, add)
        protect.append(sphere(c, 0.06))
    body = carve(body, 0.01, ellipsoid((0, -0.38, -0.12), (0.14, 0.06, 0.04)))
    body = surface(body, "slime", 1.2, seed, mask=keep_off(*protect), amp_mul=1.8)
    sockets = biped_sockets(neck=(0, 0, 0.47), arm=(0.42, 0, 0.2), leg=(0.2, 0, -0.45), tail=(0, 0.3, -0.3),
                            wing=(0.2, 0.25, 0.3), spine=(0, 0.33, 0.1), chest=(0, -0.38, 0.1), collar=(0, 0, 0.42))
    return body, {"sockets": sockets, "attach": "Amorphous mass; sockets placed like a humanoid"}
