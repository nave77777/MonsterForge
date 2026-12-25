"""
Leg and arm builders. Origin = hip/shoulder joint; the limb hangs along -Z,
feet/hands point forward (-Y). Authored as the LEFT limb (+X side); the editor
mirrors it for the right side (metadata variant "R = mirror X").
"""
import math

import numpy as np

from kit import *  # noqa: F401,F403
from sdf import (blend, box, capsule, carve, cell_pattern, cylinder, displace, ellipsoid, intersect, mirror_x,
                 polygon_slab, ridge_pattern, round_cone, sphere, torus, transform, tube, union)


def _dir(a, b):
    d = v3(b) - v3(a)
    return d / (np.linalg.norm(d) + 1e-9)


# ---------------------------------------------------------------------------
# Extremities
# ---------------------------------------------------------------------------


def paw(c, s, toes=4, claw_len=0.6, splay=0.5):
    cx, cy, cz = c
    parts = [ellipsoid((cx, cy - 0.04 * s, cz - 0.02 * s), (0.08 * s, 0.1 * s, 0.045 * s))]
    for i in range(toes):
        a = (i / max(toes - 1, 1) - 0.5) * splay
        base = (cx + math.sin(a) * 0.06 * s, cy - 0.1 * s, cz - 0.03 * s)
        tip = (cx + math.sin(a) * 0.09 * s, cy - 0.17 * s, cz - 0.045 * s)
        parts.append(round_cone(base, tip, 0.032 * s, 0.026 * s))
        parts.append(claw(tip, (math.sin(a) * 0.3, -1, -0.5), 0.06 * s * claw_len, 0.014 * s, curl=1.0))
    return blend(0.012 * s, *parts)


def talon_foot(c, s, toes=3, back=True, claw_len=1.0):
    cx, cy, cz = c
    parts = [sphere(c, 0.05 * s)]
    for i in range(toes):
        a = (i / max(toes - 1, 1) - 0.5) * 0.9
        pts = [c, (cx + math.sin(a) * 0.09 * s, cy - math.cos(a) * 0.09 * s, cz - 0.03 * s),
               (cx + math.sin(a) * 0.18 * s, cy - math.cos(a) * 0.18 * s, cz - 0.045 * s)]
        parts.append(tube(pts, [0.035 * s, 0.028 * s, 0.022 * s]))
        parts += [sphere(pts[1], 0.032 * s)]
        parts.append(claw(pts[2], (math.sin(a) * 0.4, -math.cos(a), -0.6), 0.09 * s * claw_len, 0.02 * s, curl=1.3))
    if back:
        bt = (cx, cy + 0.09 * s, cz - 0.04 * s)
        parts += [round_cone(c, bt, 0.03 * s, 0.022 * s), claw(bt, (0, 1, -0.6), 0.06 * s * claw_len, 0.016 * s, curl=1.1)]
    return blend(0.01 * s, *parts)


def reptile_foot(c, s, toes=5):
    cx, cy, cz = c
    parts = [ellipsoid((cx, cy - 0.04 * s, cz - 0.02 * s), (0.08 * s, 0.09 * s, 0.035 * s))]
    for i in range(toes):
        a = (i / (toes - 1) - 0.5) * 1.6
        base = (cx + math.sin(a) * 0.06 * s, cy - 0.06 * s - math.cos(a) * 0.04 * s, cz - 0.03 * s)
        tip = (cx + math.sin(a) * 0.15 * s, cy - 0.06 * s - math.cos(a) * 0.12 * s, cz - 0.045 * s)
        parts.append(tube([base, tip], [0.022 * s, 0.016 * s]))
        parts.append(claw(tip, (math.sin(a), -math.cos(a), -0.5), 0.05 * s, 0.012 * s, curl=0.9))
    return blend(0.01 * s, *parts)


def hoof(c, s, cloven=True, dewclaws=True):
    cx, cy, cz = c
    h = round_cone((cx, cy, cz), (cx, cy - 0.02 * s, cz - 0.08 * s), 0.045 * s, 0.06 * s)
    h = intersect(h, box((cx, cy, cz - 0.04 * s), (0.1 * s, 0.1 * s, 0.045 * s)))
    if cloven:
        h = carve(h, 0.004 * s, box((cx, cy - 0.05 * s, cz - 0.05 * s), (0.006 * s, 0.05 * s, 0.05 * s)))
    parts = [h, sphere((cx, cy, cz + 0.02 * s), 0.045 * s)]
    if dewclaws:
        parts.append(mirror_x(round_cone((cx + 0.03 * s, cy + 0.04 * s, cz + 0.02 * s), (cx + 0.035 * s, cy + 0.06 * s, cz - 0.02 * s), 0.014 * s, 0.01 * s)) if cx == 0 else
                     round_cone((cx + 0.03 * s, cy + 0.04 * s, cz + 0.02 * s), (cx + 0.035 * s, cy + 0.06 * s, cz - 0.02 * s), 0.014 * s, 0.01 * s))
    return blend(0.008 * s, *parts)


def hand(c, s, fingers=4, thumb=True, claw_len=0.6, finger_len=1.0, spread=0.6, curl=0.5):
    cx, cy, cz = c
    palm = ellipsoid((cx, cy - 0.01 * s, cz - 0.06 * s), (0.07 * s, 0.035 * s, 0.07 * s))
    parts = [palm]
    for i in range(fingers):
        a = (i / max(fingers - 1, 1) - 0.5) * spread
        b = (cx + math.sin(a) * 0.06 * s, cy - 0.01 * s, cz - 0.12 * s)
        k1 = (b[0] + math.sin(a) * 0.03 * s, b[1] - 0.03 * s * curl, b[2] - 0.06 * s * finger_len)
        k2 = (k1[0] + math.sin(a) * 0.02 * s, k1[1] - 0.04 * s * curl, k1[2] - 0.045 * s * finger_len)
        parts.append(tube([b, k1, k2], [0.022 * s, 0.019 * s, 0.016 * s]))
        parts += [sphere(b, 0.024 * s), sphere(k1, 0.02 * s)]
        if claw_len:
            parts.append(claw(k2, (math.sin(a) * 0.3, -0.6 * curl - 0.2, -1), 0.05 * s * claw_len, 0.014 * s, curl=0.9))
    if thumb:
        t0 = (cx - 0.06 * s, cy - 0.03 * s, cz - 0.06 * s)
        t1 = (cx - 0.1 * s, cy - 0.07 * s, cz - 0.11 * s)
        parts.append(tube([t0, t1], [0.022 * s, 0.017 * s]))
        if claw_len:
            parts.append(claw(t1, (-0.4, -0.8, -0.6), 0.04 * s * claw_len, 0.013 * s, curl=0.8))
    return blend(0.01 * s, *parts)


def pincer(c, s, size=1.0, open_=0.35, spikes=True):
    cx, cy, cz = c
    k = s * size
    palm = ellipsoid((cx, cy - 0.04 * k, cz - 0.1 * k), (0.09 * k, 0.07 * k, 0.15 * k))
    fixed = blade_path(bezier((cx + 0.02 * k, cy - 0.05 * k, cz - 0.22 * k), (cx + 0.06 * k, cy - 0.08 * k, cz - 0.33 * k),
                              (cx + 0.03 * k, cy - 0.1 * k, cz - 0.42 * k), (cx - 0.01 * k, cy - 0.1 * k, cz - 0.46 * k), n=6),
                       [0.06 * k, 0.05 * k, 0.04 * k, 0.03 * k, 0.018 * k, 0.012], 0.045 * k)
    mv = blade_path(bezier((cx - 0.05 * k, cy - 0.04 * k, cz - 0.2 * k), (cx - 0.05 * k - open_ * 0.15 * k, cy - 0.08 * k, cz - 0.3 * k),
                           (cx - 0.04 * k - open_ * 0.12 * k, cy - 0.1 * k, cz - 0.4 * k), (cx - 0.01 * k, cy - 0.1 * k, cz - 0.44 * k), n=6),
                    [0.05 * k, 0.045 * k, 0.035 * k, 0.025 * k, 0.016 * k, 0.012], 0.04 * k)
    parts = [palm, fixed, mv]
    if spikes:
        for i in range(4):
            z = cz - (0.25 + 0.04 * i) * k
            parts.append(round_cone((cx - 0.0, cy - 0.08 * k, z), (cx - 0.025 * k, cy - 0.09 * k, z), 0.01 * k, MIN_TIP))
    return blend(0.012 * k, *parts)


def insect_tarsus(c, d, s, segments=4):
    pts = [c]
    p = v3(c)
    for i in range(segments):
        p = p + v3(d) * 0.05 * s
        pts.append(tuple(map(float, p)))
    t = blend(0.006 * s, tube(pts, [0.022 * s] * len(pts)), *[sphere(q, 0.026 * s) for q in pts[1:]])
    end = pts[-1]
    hooks = [claw(end, (0.4, -0.6, -0.6), 0.04 * s, 0.01 * s, curl=1.4), claw(end, (-0.4, -0.6, -0.6), 0.04 * s, 0.01 * s, curl=1.4)]
    return union(t, *hooks)


END_BUILDERS = {"paw": paw, "talon": talon_foot, "reptile": reptile_foot, "hoof": hoof, "hand": hand, "pincer": pincer}


# ---------------------------------------------------------------------------
# Limb families
# ---------------------------------------------------------------------------


def organic_limb(p, seed=0):
    """Joint chain with muscle bellies, joint knuckles and an anatomical extremity."""
    joints = p["joints"]  # [((x,y,z), r), ...] from root to wrist/ankle
    s = p.get("scale", 1.0)
    pts = [tuple(v * s for v in j[0]) for j in joints]
    rads = [j[1] * s for j in joints]
    limb = tube(pts, rads)
    knobs = [sphere(pt, r * 1.08) for pt, r in zip(pts[1:-1], rads[1:-1])]
    musc = []
    for i, (a, b) in enumerate(zip(pts[:-1], pts[1:])):
        if i < len(p.get("muscle", [1.25, 1.12])):
            k = p.get("muscle", [1.25, 1.12])[i]
            off = v3(p.get("muscle_off", (0, -0.25, 0))) * rads[i] * 0.5
            musc.append(muscle(tuple(v3(a) + off), tuple(v3(b) + off), rads[i] * 0.85, k))
            musc.append(muscle(tuple(v3(a) - off), tuple(v3(b) - off), rads[i] * 0.7, k * 0.9))
    limb = blend(0.03 * s, limb, *knobs, *musc)
    end = p.get("end")
    protect = []
    if end:
        kind = end.pop("kind") if "kind" in end else end["type"]
        args = {k: v for k, v in end.items() if k not in ("type", "kind")}
        # Hands are authored at foot scale; arms need them ~2x larger to read at miniature scale.
        e = END_BUILDERS[kind](pts[-1], s * p.get("end_scale", 1.0) * (2.0 if kind == "hand" else 1.0), **args)
        limb = blend(0.02 * s, limb, e)
        protect.append(e)
    for sp in p.get("spikes", []):
        limb = blend(0.01 * s, limb, horn(tuple(v * s for v in sp[0]), sp[1], sp[2] * s, sp[3] * s, curl=sp[4] if len(sp) > 4 else 0.3))
    for a in p.get("add", []):
        limb = blend(p.get("add_k", 0.02) * s, limb, a)
    for c in p.get("cut", []):
        limb = carve(limb, 0.008 * s, c)
    if p.get("surface"):
        limb = surface(limb, p["surface"], 0.9 * s, seed, mask=keep_off(*protect, falloff=0.01) if protect else None,
                       amp_mul=p.get("amp", 1.0), flow=p.get("flow", (0, 0, -1)))
    return limb, {"attach": "Hip/shoulder joint at origin; limb hangs down -Z", "mirrorable": True}


def insect_limb(p, seed=0):
    s = p.get("scale", 1.0)
    joints = [tuple(v * s for v in j) for j in p["joints"]]
    r = p.get("r", 0.035) * s
    segs = []
    for i, (a, b) in enumerate(zip(joints[:-1], joints[1:])):
        rr = r * (1 - 0.15 * i)
        mid = lerp(a, b, 0.4)
        segs.append(blend(0.01 * s, round_cone(a, mid, rr * 0.8, rr * p.get("swell", 1.25)), round_cone(mid, b, rr * p.get("swell", 1.25), rr * 0.75)))
        segs.append(sphere(b, rr * 0.85))
    limb = blend(0.006 * s, sphere(joints[0], r * 1.1), *segs)
    # Spines along the tibia.
    if p.get("spines", True) and len(joints) > 2:
        a, b = joints[-3], joints[-2]
        for t in np.linspace(0.2, 0.85, p.get("n_spines", 5)):
            q = lerp(a, b, t)
            limb = blend(0.004 * s, limb, round_cone(q, (q[0] + 0.02 * s, q[1] + 0.03 * s, q[2] - 0.01 * s), r * 0.25, MIN_TIP))
    tip_dir = tuple(_dir(joints[-2], joints[-1]))
    if p.get("end", "tarsus") == "tarsus":
        limb = blend(0.006 * s, limb, insect_tarsus(joints[-1], tip_dir, s * p.get("tarsus", 1.0)))
    elif p["end"] == "pincer":
        limb = blend(0.01 * s, limb, pincer(joints[-1], s, size=p.get("pincer", 1.0)))
    elif p["end"] == "blade":
        b = p["blade"]
        pts = [tuple(v * s for v in q) for q in b["pts"]]
        blade = blade_path(pts, [w * s for w in b["w"]], b["t"] * s)
        teeth = [round_cone(q, (q[0], q[1] - b.get("tooth", 0.025) * s, q[2] + 0.005 * s), 0.008 * s, MIN_TIP) for q in pts[1:-1]]
        limb = blend(0.008 * s, limb, blade, *teeth)
    elif p["end"] == "point":
        limb = blend(0.006 * s, limb, round_cone(joints[-1], tuple(v3(joints[-1]) + v3(tip_dir) * 0.1 * s), r * 0.7, MIN_TIP))
    for a in p.get("add", []):
        limb = blend(0.01 * s, limb, a)
    limb = displace(limb, 0.0025 * s, ridge_pattern((0, 0, 1), 0.05 * s, sharp=6)) if p.get("bands") else limb
    limb = surface(limb, p.get("surface", "chitin"), 0.9 * s, seed)
    return limb, {"attach": "Coxa joint at origin", "mirrorable": True}


def machine_limb(p, seed=0):
    s = p.get("scale", 1.0)
    joints = [tuple(v * s for v in j) for j in p["joints"]]
    w = p.get("w", 0.06) * s
    parts = []
    for i, (a, b) in enumerate(zip(joints[:-1], joints[1:])):
        mid = lerp(a, b, 0.5)
        d = _dir(a, b)
        L = float(np.linalg.norm(v3(b) - v3(a)))
        pitch = math.atan2(-d[1], -d[2]) if abs(d[2]) > 0.2 else 0.0
        parts.append(box(mid, (w * (1 - 0.1 * i), w * 0.8, L / 2 * 0.82), (pitch, 0, 0), round_r=w * 0.25))
        parts.append(cylinder((a[0] - w * 1.1, a[1], a[2]), (a[0] + w * 1.1, a[1], a[2]), w * 0.75, round_r=w * 0.15))
        if p.get("pistons", True):
            off = v3((0, w * 1.0, 0))
            parts.append(cylinder(tuple(v3(a) + off + v3(d) * L * 0.15), tuple(v3(a) + off + v3(d) * L * 0.85), w * 0.22, round_r=w * 0.05))
    end = joints[-1]
    foot = p.get("end", "mech_foot")
    if foot == "mech_foot":
        parts += [box((end[0], end[1] - 0.06 * s, end[2] - 0.03 * s), (w * 1.4, 0.13 * s, 0.03 * s), round_r=0.012 * s),
                  mirror_x(box((end[0] + w, end[1] - 0.17 * s, end[2] - 0.035 * s), (0.02 * s, 0.04 * s, 0.025 * s), round_r=0.008 * s))]
    elif foot == "claw":
        for a in (-0.5, 0.0, 0.5):
            parts.append(blade_path([end, (end[0] + math.sin(a) * 0.06 * s, end[1] - 0.05 * s, end[2] - 0.08 * s),
                                     (end[0] + math.sin(a) * 0.07 * s, end[1] - 0.1 * s, end[2] - 0.12 * s)], [0.02 * s, 0.015 * s, MIN_TIP], 0.012 * s))
    elif foot == "blade":
        parts.append(blade_path([end, (end[0], end[1] - 0.05 * s, end[2] - 0.25 * s), (end[0], end[1] - 0.02 * s, end[2] - 0.5 * s)],
                                [0.06 * s, 0.05 * s, MIN_TIP], 0.015 * s))
    elif foot == "hand":
        parts.append(hand(end, s * 0.9, fingers=3, thumb=True, claw_len=0, spread=0.7))
    shape = union(*parts) if not p.get("organic") else blend(0.01 * s, *parts)
    grooves = [box((j[0], j[1] - w * 0.8, j[2] - 0.08 * s), (w * 1.1, 0.004 * s, 0.003 * s)) for j in joints[:-1]]
    shape = carve(shape, 0.002 * s, *grooves)
    shape = union(shape, rivets([(j[0] + w * 1.12, j[1], j[2]) for j in joints[:-1]], w * 0.25))
    if p.get("wear"):
        shape = displace(shape, 0.0025 * s, cell_pattern(0.05 * s, seed, jitter=1.0))
    for a in p.get("add", []):
        shape = union(shape, a)
    return shape, {"attach": "Actuator joint at origin", "mirrorable": True}


def bone_limb(p, seed=0):
    s = p.get("scale", 1.0)
    joints = [tuple(v * s for v in j) for j in p["joints"]]
    r = p.get("r", 0.035) * s
    parts = []
    for i, (a, b) in enumerate(zip(joints[:-1], joints[1:])):
        rr = r * (1 - 0.12 * i)
        parts.append(round_cone(a, b, rr * 0.75, rr * 0.7))
        parts.append(ellipsoid(lerp(a, b, 0.06), (rr * 1.35, rr * 1.2, rr * 1.2)))
        parts.append(ellipsoid(lerp(a, b, 0.94), (rr * 1.3, rr * 1.15, rr * 1.15)))
    if p.get("pair_bones"):
        a, b = joints[1], joints[2]
        parts.append(round_cone((a[0] + r * 0.9, a[1], a[2] - 0.02 * s), (b[0] + r * 0.9, b[1], b[2] + 0.02 * s), r * 0.4, r * 0.45))
    end = joints[-1]
    if p.get("end") == "hand":
        parts.append(hand(end, s * 2.0, fingers=4, thumb=True, claw_len=0.3, finger_len=1.2))
    else:
        parts.append(reptile_foot(end, s, toes=4) if p.get("end") == "reptile" else paw(end, s, toes=4, claw_len=0.4))
    shape = blend(0.008 * s, *parts)
    shape = surface(shape, "bone", 0.8 * s, seed)
    cracks = [round_cone(lerp(joints[0], joints[1], 0.3), lerp(joints[0], joints[1], 0.55), 0.004 * s, 0.002 * s)]
    shape = carve(shape, 0.003 * s, *cracks)
    return shape, {"attach": "Joint head at origin", "mirrorable": True}


def stone_limb(p, seed=0):
    s = p.get("scale", 1.0)
    rng = np.random.default_rng(seed)
    joints = [tuple(v * s for v in j) for j in p["joints"]]
    parts = []
    for i, (a, b) in enumerate(zip(joints[:-1], joints[1:])):
        mid = lerp(a, b, 0.5)
        L = float(np.linalg.norm(v3(b) - v3(a)))
        r = p.get("r", 0.11) * s * (1 - 0.1 * i)
        parts.append(box(mid, (r, r * 0.9, L * 0.45), tuple(rng.uniform(-0.15, 0.15, 3)), round_r=r * 0.3))
        parts.append(sphere(b, r * 0.8))
    end = joints[-1]
    if p.get("end") == "fist":
        parts.append(box((end[0], end[1] - 0.02 * s, end[2] - 0.12 * s), (0.13 * s, 0.11 * s, 0.11 * s), tuple(rng.uniform(-0.2, 0.2, 3)), round_r=0.04 * s))
    else:
        parts.append(box((end[0], end[1] - 0.06 * s, end[2] - 0.06 * s), (0.13 * s, 0.17 * s, 0.06 * s), (0, 0, 0.05), round_r=0.03 * s))
    for _ in range(5):
        j = joints[rng.integers(0, len(joints))]
        parts.append(box(tuple(v3(j) + rng.uniform(-0.08, 0.08, 3) * s), tuple(rng.uniform(0.03, 0.06, 3) * s), tuple(rng.uniform(-0.6, 0.6, 3)), round_r=0.01 * s))
    shape = blend(0.015 * s, *parts)
    cracks = [round_cone(tuple(v3(joints[0]) + rng.uniform(-0.1, 0.1, 3) * s), tuple(v3(joints[-1]) * 0.5 + rng.uniform(-0.1, 0.1, 3) * s), 0.006 * s, 0.003 * s) for _ in range(4)]
    shape = carve(shape, 0.004 * s, *cracks)
    shape = surface(shape, "stone", 0.9 * s, seed)
    return shape, {"attach": "Joint at origin", "mirrorable": True}


def tentacle_limb(p, seed=0):
    s = p.get("scale", 1.0)
    pts = [tuple(v * s for v in q) for q in p["path"]]
    n = len(pts)
    radii = [max(p.get("r0", 0.1) * s * (1 - i / (n - 1)) ** 0.9, MIN_TIP * 1.3) for i in range(n)]
    t = tube(pts, radii)
    extra = []
    side = v3(p.get("sucker_side", (0, -1, 0)))
    for i in range(1, n - 1):
        for f in (0.33, 0.66):
            c = v3(lerp(pts[i], pts[i + 1], f)) + side * radii[i] * 0.85
            rr = radii[i] * 0.32
            extra.append(torus(tuple(map(float, c)), rr, rr * 0.35, (math.pi / 2, 0, 0)))
    if p.get("spikes"):
        for i in range(1, n - 1):
            c = v3(pts[i]) - side * radii[i] * 0.9
            extra.append(round_cone(tuple(map(float, c)), tuple(map(float, c - side * radii[i] * 1.2)), radii[i] * 0.3, MIN_TIP))
    shape = blend(0.006 * s, t, *extra) if extra else t
    shape = surface(shape, p.get("surface", "slime"), 0.9 * s, seed, amp_mul=1.2)
    return shape, {"attach": "Root at origin", "mirrorable": True}
