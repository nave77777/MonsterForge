"""
Wings, tails and generic appendage builders.

Wings: root at origin, span along +X (left wing), membrane in the XZ plane.
Tails: root at origin, extending backwards along +Y.
"""
import math

import numpy as np

from kit import *  # noqa: F401,F403
from sdf import (blend, box, carve, cell_pattern, clip_plane, cylinder, displace, ellipsoid, intersect, mirror_x,
                 polygon_slab, ridge_pattern, round_cone, shell, sphere, torus, transform, tube, union, wave_noise)

MEMBRANE_T = 0.022  # 0.55 mm at reference scale: thinnest surface we allow


# ---------------------------------------------------------------------------
# Wings
# ---------------------------------------------------------------------------


def membrane_wing(p, seed=0):
    s = p.get("span", 1.2)
    elbow = (0.3 * s, 0.03, 0.22 * s)
    wrist = (0.62 * s, 0.0, 0.4 * s)
    tips = p.get("tips", [(1.0, 0.25), (0.95, -0.05), (0.78, -0.3), (0.5, -0.4)])
    tips = [(x * s, 0.0, z * s) for x, z in tips]
    arm = tube([(0, 0, 0), elbow, wrist], [0.06 * s, 0.045 * s, 0.035 * s])
    fingers = [tube([wrist, lerp(wrist, t, 0.5), t], [0.024 * s, 0.018 * s, 0.013]) for t in tips]
    joints = [sphere(elbow, 0.05 * s), sphere(wrist, 0.042 * s)]
    thumb = claw(wrist, (0.2, -0.3, 1), 0.08 * s, 0.018 * s, curl=1.0)
    # Membrane outline: root -> along leading edge -> finger tips with scalloped gaps -> back to body.
    outline = [(0.0, -0.06 * s), (0.0, 0.05 * s), (elbow[0], elbow[2] + 0.02 * s), (wrist[0], wrist[2] + 0.02 * s)]
    scallop = p.get("scallop", 0.35)
    prev = None
    for t in tips:
        if prev is not None:
            mid = lerp(prev, t, 0.5)
            inward = v3(wrist) + (v3(mid) - v3(wrist)) * (1 - scallop)
            outline.append((float(inward[0]), float(inward[2])))
        outline.append((t[0], t[2]))
        prev = t
    outline.append((0.25 * s, -0.25 * s))
    outline.append((0.08 * s, -0.15 * s))
    membrane = polygon_slab(outline, p.get("thickness", MEMBRANE_T), 0.006)
    wing = blend(0.02 * s, arm, *joints, union(*fingers), thumb)
    wing = blend(0.012, wing, membrane)
    holes = []
    rng = np.random.default_rng(seed)
    for _ in range(p.get("tears", 0)):
        c = v3(lerp(wrist, tips[rng.integers(1, len(tips))], rng.uniform(0.35, 0.8)))
        c[2] -= rng.uniform(0.02, 0.12) * s
        holes.append(ellipsoid(tuple(map(float, c)), (rng.uniform(0.03, 0.07) * s, 0.06, rng.uniform(0.02, 0.05) * s), (0, rng.uniform(-1, 1), 0)))
    if holes:
        wing = carve(wing, 0.006, *holes)
    for sp in p.get("spikes", []):
        wing = blend(0.01, wing, horn(lerp((0, 0, 0), wrist, sp[0]) if sp[0] <= 1 else wrist, sp[1], sp[2] * s, sp[3] * s, curl=0.4))
    for a in p.get("add", []):
        wing = blend(0.015, wing, a)
    # Membrane wrinkles radiating from the wrist.
    wing = displace(wing, 0.003, lambda P: np.sin(np.arctan2(P[:, 2] - wrist[2], P[:, 0] - wrist[0]) * 30) * 0.5)
    wing = surface(wing, p.get("surface", "skin"), s * 0.6, seed, amp_mul=0.8)
    return wing, {"attach": "Wing root at origin (shoulder/back)", "mirrorable": True}


def _feather(length, width, tilt_deg, at, thickness=0.024, seed=0):
    L, w = length, width
    vane = polygon_slab([(0, 0.0), (w * 0.6, -L * 0.15), (w * 0.5, -L * 0.75), (0, -L), (-w * 0.45, -L * 0.7), (-w * 0.5, -L * 0.15)], thickness, 0.008)
    shaft = tube([(0, 0, 0.01), (0, 0, -L * 0.95)], [0.012, 0.012])
    f = union(vane, transform(shaft, (0, -thickness * 0.3, 0)))
    return transform(f, at, (0, math.radians(tilt_deg), 0))


def feather_wing(p, seed=0):
    s = p.get("span", 1.2)
    elbow = (0.32 * s, 0.02, 0.18 * s)
    wrist = (0.65 * s, 0.0, 0.28 * s)
    hand_tip = (0.85 * s, 0.0, 0.3 * s)
    arm = tube([(0, 0, 0), elbow, wrist, hand_tip], [0.065 * s, 0.05 * s, 0.04 * s, 0.03 * s])
    rows = []
    fl = p.get("feather_len", 1.0)
    th = p.get("feather_t", 0.024)
    # Primaries fan from the hand, secondaries hang off the forearm, coverts overlap on top.
    for i in range(7):
        t = i / 6
        at = lerp(wrist, hand_tip, t)
        rows.append(_feather((0.42 + 0.12 * t) * s * fl, 0.07 * s, -(10 + 55 * t), at, th))
    for i in range(7):
        at = lerp(elbow, wrist, i / 6)
        rows.append(_feather(0.38 * s * fl, 0.075 * s, -(5 + 4 * i), (at[0], at[1] + 0.008, at[2]), th))
    for i in range(6):
        at = lerp((0.05 * s, 0, 0.06 * s), elbow, i / 5)
        rows.append(_feather(0.3 * s * fl, 0.075 * s, 0, (at[0], at[1] + 0.012, at[2]), th))
    for i in range(10):
        at = lerp((0.05 * s, 0, 0.1 * s), hand_tip, i / 9)
        rows.append(_feather(0.16 * s * fl, 0.06 * s, -10 - 30 * i / 9, (at[0], at[1] - 0.012, at[2] + 0.01), th))
    wing = blend(0.006, arm, union(*rows))
    for a in p.get("add", []):
        wing = blend(0.01, wing, a)
    kind = p.get("surface", "feathers")
    wing = surface(wing, kind, s * 0.5, seed, amp_mul=0.6, flow=(0.3, 0, -1))
    return wing, {"attach": "Wing root at origin", "mirrorable": True}


def insect_wing(p, seed=0):
    s = p.get("span", 1.0)
    lobes = p.get("lobes", [dict(c=(0.5, 0.0, 0.05), r=(0.5, 0.14), rot=8)])
    parts, veins = [], []
    for lb in lobes:
        cx, _, cz = lb["c"]
        rx, rz = lb["r"]
        n = 24
        pts = [(cx * s + math.cos(a) * rx * s, cz * s + math.sin(a) * rz * s) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
        ang = math.radians(lb.get("rot", 0))
        pts = [(x * math.cos(ang) - z * math.sin(ang), x * math.sin(ang) + z * math.cos(ang)) for x, z in pts]
        parts.append(polygon_slab(pts, p.get("thickness", 0.018), 0.005))
        tip = (pts[0][0], 0.0, pts[0][1])
        for k in range(p.get("veins", 5)):
            a = (k / max(p.get("veins", 5) - 1, 1) - 0.5) * 1.2
            end = (cx * s + math.cos(a) * rx * s * 0.95, 0.0, cz * s + math.sin(a) * rz * s * 0.9)
            end = (end[0] * math.cos(ang) - end[2] * math.sin(ang), 0.0, end[0] * math.sin(ang) + end[2] * math.cos(ang))
            veins.append(tube([(0, 0, 0), lerp((0, 0, 0), end, 0.5), end], [0.016, 0.013, 0.012]))
        # Cross veins (cells).
        for k in range(p.get("cross", 6)):
            t = (k + 1) / (p.get("cross", 6) + 1)
            a1, a2 = -0.5, 0.5
            q1 = (cx * s * 2 * t, 0.0, math.sin(a1) * rz * s * t)
            q2 = (cx * s * 2 * t, 0.0, math.sin(a2) * rz * s * t)
            q1 = (q1[0] * math.cos(ang) - q1[2] * math.sin(ang), 0.0, q1[0] * math.sin(ang) + q1[2] * math.cos(ang))
            q2 = (q2[0] * math.cos(ang) - q2[2] * math.sin(ang), 0.0, q2[0] * math.sin(ang) + q2[2] * math.cos(ang))
            veins.append(tube([q1, q2], [0.012, 0.012]))
        _ = tip
    wing = blend(0.006, union(*parts), union(*veins), sphere((0, 0, 0), 0.04))
    for c in p.get("cut", []):
        wing = carve(wing, 0.004, c)
    for a in p.get("add", []):
        wing = blend(0.01, wing, a)
    return wing, {"attach": "Wing hinge at origin", "mirrorable": True}


def elytra_wing(p, seed=0):
    s = p.get("span", 0.9)
    outer = ellipsoid((0.2 * s, 0.35 * s, 0.0), (0.24 * s, 0.5 * s, 0.22 * s))
    sh = clip_plane(shell(outer, 0.03), (0, 0, -0.02), (0, 0, 1), k=0.01)
    sh = clip_plane(sh, (0.0, 0, 0), (1, 0, 0), k=0.005)
    sh = displace(sh, 0.004, ridge_pattern((1, 0, 0), 0.05, sharp=3))
    hind, _ = insect_wing(dict(span=0.8, lobes=[dict(c=(0.5, 0.0, 0.0), r=(0.5, 0.16), rot=-25)], veins=4, cross=4))
    wing = blend(0.01, sh, hind)
    wing = surface(wing, "chitin", s, seed)
    return wing, {"attach": "Hinge at origin (elytron + hindwing)", "mirrorable": True}


def bone_wing(p, seed=0):
    s = p.get("span", 1.2)
    elbow = (0.3 * s, 0.03, 0.22 * s)
    wrist = (0.62 * s, 0.0, 0.4 * s)
    tips = [(1.0 * s, 0, 0.25 * s), (0.95 * s, 0, -0.05 * s), (0.78 * s, 0, -0.3 * s), (0.5 * s, 0, -0.4 * s)]
    parts = [tube([(0, 0, 0), elbow, wrist], [0.05 * s, 0.04 * s, 0.032 * s]), sphere(elbow, 0.055 * s), sphere(wrist, 0.045 * s)]
    for t in tips:
        parts.append(tube([wrist, lerp(wrist, t, 0.5), t], [0.024 * s, 0.02 * s, 0.014]))
        parts.append(sphere(lerp(wrist, t, 0.5), 0.026 * s))
    for i, t in enumerate(tips):
        parts.append(horn(t, tuple(v3(t) - v3(wrist)), 0.08 * s, 0.018 * s, curl=0.6, rings=False))
    if p.get("membrane_rags"):
        parts.append(polygon_slab([(wrist[0], wrist[2]), (tips[1][0], tips[1][2]), (0.75 * s, 0.1 * s)], MEMBRANE_T, 0.006))
    wing = blend(0.012 * s, *parts)
    wing = surface(wing, "bone", s * 0.6, seed)
    return wing, {"attach": "Wing root at origin", "mirrorable": True}


def crystal_cluster(base, direction, n, length, r, seed=0, spread=0.5):
    rng = np.random.default_rng(seed)
    d = v3(direction) / np.linalg.norm(direction)
    out = []
    for i in range(n):
        dd = d + rng.uniform(-spread, spread, 3)
        dd /= np.linalg.norm(dd)
        L = length * rng.uniform(0.5, 1.0)
        rr = r * rng.uniform(0.6, 1.0)
        a = v3(base) + rng.uniform(-r, r, 3)
        b = a + dd * L
        # Hexagonal-ish prism with a pointed termination: intersect a box with a cone-tipped round cone.
        mid = a + dd * L * 0.75
        prism = round_cone(tuple(map(float, a)), tuple(map(float, mid)), rr, rr * 0.95)
        tip = round_cone(tuple(map(float, mid)), tuple(map(float, b)), rr * 0.95, MIN_TIP)
        facets = box(tuple(map(float, (a + b) / 2)), (rr * 0.9, rr * 0.9, L), (rng.uniform(0, 3), rng.uniform(0, 3), 0))
        out.append(intersect(union(prism, tip), facets) if p_facets(rng) else union(prism, tip))
    return union(*out)


def p_facets(rng):
    return rng.uniform() < 0.0  # facet boxes disabled: orientation-dependent; prisms read well alone


def crystal_wing(p, seed=0):
    s = p.get("span", 1.1)
    wrist = (0.55 * s, 0.0, 0.35 * s)
    arm = tube([(0, 0, 0), (0.3 * s, 0.02, 0.2 * s), wrist], [0.05 * s, 0.04 * s, 0.03 * s])
    shards = []
    for i, ang in enumerate(np.linspace(0.6, -1.2, 7)):
        shards.append(crystal_cluster(lerp((0.15 * s, 0, 0.1 * s), wrist, i / 6), (math.cos(ang), 0, math.sin(ang)), 2, 0.45 * s, 0.045 * s, seed + i, spread=0.15))
    wing = blend(0.01, arm, union(*shards))
    return wing, {"attach": "Wing root at origin", "mirrorable": True}


def plated_wing(p, seed=0):
    """Mechanical / robot / stone wing: hinged plates along a spar."""
    s = p.get("span", 1.2)
    spar = [(0, 0, 0), (0.35 * s, 0.0, 0.25 * s), (0.7 * s, 0.0, 0.35 * s), (0.95 * s, 0, 0.3 * s)]
    parts = [tube(spar, [0.05 * s, 0.045 * s, 0.035 * s, 0.025 * s])]
    parts += [cylinder((q[0], -0.05 * s, q[2]), (q[0], 0.05 * s, q[2]), 0.04 * s, round_r=0.01 * s) for q in spar[1:3]]
    n = p.get("plates", 6)
    for i in range(n):
        t = i / (n - 1)
        at = lerp(spar[0], spar[-1], 0.15 + 0.85 * t)
        L = (0.55 - 0.25 * abs(t - 0.4)) * s
        ang = -(10 + 60 * t)
        plate = box((0, 0, -L / 2), (0.06 * s, 0.014, L / 2), round_r=0.008)
        plate = carve(plate, 0.002, box((0, -0.015, -L / 2), (0.004, 0.01, L / 2 * 0.85)))
        parts.append(transform(plate, (at[0], (i % 2) * 0.02, at[2]), (0, math.radians(ang), 0)))
    if p.get("thrusters"):
        parts += [cylinder((0.3 * s, 0.03, 0.0), (0.3 * s, 0.25 * s, -0.02), 0.06 * s, round_r=0.01 * s),
                  torus((0.3 * s, 0.25 * s, -0.02), 0.055 * s, 0.012 * s, (math.pi / 2, 0, 0))]
    wing = union(*parts)
    if p.get("surface") == "stone":
        wing = surface(blend(0.02, *parts), "stone", s * 0.6, seed)
    elif p.get("wear"):
        wing = displace(wing, 0.0025, cell_pattern(0.05, seed, jitter=1.0))
    return wing, {"attach": "Wing hinge at origin", "mirrorable": True}


def fin_wing(p, seed=0):
    s = p.get("span", 1.0)
    outline = [(0, -0.05), (0.15, 0.2), (0.5, 0.42), (0.9, 0.45), (0.75, 0.2), (0.8, -0.02), (0.45, -0.12)]
    outline = [(x * s, z * s) for x, z in outline]
    fin = polygon_slab(outline, 0.026, 0.008)
    rays = [tube([(0, 0, 0), (outline[k][0] * 0.95, 0, outline[k][1] * 0.95)], [0.022, 0.014]) for k in (1, 2, 3, 4, 5)]
    wing = blend(0.008, fin, union(*rays), sphere((0, 0, 0), 0.05))
    wing = surface(wing, "fine_scales", s * 0.6, seed, amp_mul=0.6)
    return wing, {"attach": "Fin root at origin", "mirrorable": True}


# ---------------------------------------------------------------------------
# Tails
# ---------------------------------------------------------------------------


def tail(p, seed=0):
    L = p.get("len", 1.2)
    c = p.get("curve", [(0, 0, 0), (0, 0.35, -0.08), (0, 0.75, -0.12), (0.05, 1.0, -0.02)])
    pts = bezier(*[tuple(v * L if i else v for i, v in enumerate(q)) if False else (q[0] * L, q[1] * L, q[2] * L) for q in c], n=12)
    r0, r1 = p.get("r0", 0.14), p.get("r1", 0.03)
    radii = [r0 + (r1 - r0) * (i / 11) ** p.get("taper", 0.9) for i in range(12)]
    body = tube(pts, radii)
    parts = []
    tipd = v3(pts[-1]) - v3(pts[-2])
    tipd /= np.linalg.norm(tipd)
    tip = pts[-1]
    kind = p.get("tip")
    side = np.cross(tipd, v3((0, 0, 1)))
    if kind == "spade":
        parts.append(transform(polygon_slab([(0, -0.04), (0.11, 0.06), (0.0, 0.2), (-0.11, 0.06)], 0.035, 0.008), tip, (-math.pi / 2, 0, 0)))
    elif kind == "blade":
        parts.append(blade_path([tip, tuple(v3(tip) + tipd * 0.15 + v3((0, 0, 0.04))), tuple(v3(tip) + tipd * 0.32 + v3((0, 0, 0.1)))], [0.07, 0.05, MIN_TIP], 0.02))
    elif kind == "hammer":
        parts.append(cylinder(tuple(v3(tip) - side * 0.18), tuple(v3(tip) + side * 0.18), 0.09, round_r=0.03))
        parts.append(mirror_x(round_cone(tuple(v3(tip) + side * 0.18), tuple(v3(tip) + side * 0.26), 0.07, 0.04)) if False else
                     union(*[cylinder(tuple(v3(tip) + sg * side * 0.17), tuple(v3(tip) + sg * side * 0.22), 0.1, round_r=0.03) for sg in (-1, 1)]))
    elif kind == "club":
        parts.append(ellipsoid(tip, (0.17, 0.14, 0.12)))
        for a in np.linspace(0, 2 * math.pi, 6, endpoint=False):
            dvec = np.cos(a) * side + np.sin(a) * v3((0, 0, 1))
            parts.append(horn(tuple(v3(tip) + dvec * 0.12), tuple(dvec), 0.08, 0.035, curl=0.0, rings=False))
    elif kind == "stinger":
        bulb = ellipsoid(tip, (0.07, 0.09, 0.07))
        sting = claw(tuple(v3(tip) + tipd * 0.06), tuple(tipd * 0.4 + v3((0, 0, -1))), 0.16, 0.035, curl=1.4)
        parts += [bulb, sting]
    elif kind == "fish":
        parts.append(transform(polygon_slab([(-0.04, 0), (0.28, 0.32), (0.12, 0.04), (0.12, -0.04), (0.28, -0.32)], 0.03, 0.008), tip, (0, 0, math.pi / 2)))
    elif kind == "shark":
        parts.append(transform(polygon_slab([(-0.04, 0), (0.34, 0.42), (0.14, 0.05), (0.1, -0.04), (0.22, -0.22)], 0.032, 0.008), tip, (0, 0, math.pi / 2)))
    elif kind == "whale":
        parts.append(transform(polygon_slab([(0, -0.04), (0.42, 0.25), (0.35, 0.05), (0.0, 0.1), (-0.35, 0.05), (-0.42, 0.25)], 0.04, 0.012), tip, (-math.pi / 2, 0, 0)))
    elif kind == "crystal":
        parts.append(crystal_cluster(tip, tuple(tipd), 5, 0.3, 0.05, seed, spread=0.6))
    elif kind == "point":
        parts.append(round_cone(tip, tuple(v3(tip) + tipd * 0.12), radii[-1], MIN_TIP))
    if p.get("spikes"):
        sp = p["spikes"]
        idx = range(sp.get("start", 2), 11, sp.get("every", 2))
        for i in idx:
            q = v3(pts[i]) + v3((0, 0, radii[i] * 0.85))
            parts.append(horn(tuple(map(float, q)), (0, 0.6, 1), sp.get("size", 0.08) * (1 - i / 14), radii[i] * 0.4, curl=-0.4, rings=False))
            if sp.get("sides"):
                for sg in (-1, 1):
                    q2 = v3(pts[i]) + v3((sg * radii[i] * 0.85, 0, 0))
                    parts.append(horn(tuple(map(float, q2)), (sg, 0.6, 0.2), sp.get("size", 0.08) * 0.8 * (1 - i / 14), radii[i] * 0.3, curl=0.0, rings=False))
    if p.get("plates"):
        for i in range(1, 11):
            q = v3(pts[i]) + v3((0, 0, radii[i] * 0.6))
            parts.append(ellipsoid(tuple(map(float, q)), (radii[i] * 1.05, radii[i] * 0.55, radii[i] * 0.45), (0.25, 0, 0)))
    for a in p.get("add", []):
        parts.append(a)
    shape = blend(p.get("k", 0.015), body, *parts) if parts else body
    if p.get("rings"):
        shape = displace(shape, 0.006, ridge_pattern((0, 1, 0), p["rings"], sharp=5))
    if p.get("surface"):
        shape = surface(shape, p["surface"], L * 0.6, seed, amp_mul=p.get("amp", 1.0), flow=(0, 1, 0))
    return shape, {"attach": "Tail root at origin, extends backwards (+Y Blender / -Z editor)"}


def segmented_tail(p, seed=0):
    """Scorpion metasoma / insect / mechanical / bone tails: discrete segments along a curve."""
    L = p.get("len", 1.1)
    c = [(q[0] * L, q[1] * L, q[2] * L) for q in p.get("curve", [(0, 0, 0), (0, 0.4, 0.15), (0, 0.6, 0.7), (0, 0.25, 0.95)])]
    pts = bezier(*c, n=p.get("n", 8) + 1)
    r0 = p.get("r0", 0.1)
    parts = []
    kind = p.get("style", "chitin")
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        r = r0 * (1 - 0.45 * i / len(pts))
        if kind == "mech":
            parts.append(cylinder(lerp(a, b, 0.08), lerp(a, b, 0.92), r, round_r=r * 0.25))
            parts.append(torus(lerp(a, b, 0.0), r * 0.75, r * 0.2, (_tilt(a, b)[0] - math.pi / 2, 0, 0)))
        elif kind == "bone":
            parts.append(round_cone(lerp(a, b, 0.1), lerp(a, b, 0.9), r * 0.55, r * 0.5))
            parts.append(ellipsoid(lerp(a, b, 0.5), (r * 0.9, r * 0.6, r * 0.6)))
            parts.append(round_cone(lerp(a, b, 0.5), tuple(v3(lerp(a, b, 0.5)) + v3((0, 0, r * 1.4))), r * 0.25, MIN_TIP))
            parts.append(mirror_x(round_cone(lerp(a, b, 0.5), tuple(v3(lerp(a, b, 0.5)) + v3((r * 1.3, 0, 0))), r * 0.22, r * 0.12)))
        else:
            parts.append(ellipsoid(lerp(a, b, 0.5), (r, float(np.linalg.norm(v3(b) - v3(a))) * 0.62, r * 0.9), _tilt(a, b)))
    tip = pts[-1]
    d = v3(pts[-1]) - v3(pts[-2])
    d /= np.linalg.norm(d)
    if p.get("tip") == "stinger":
        parts.append(ellipsoid(tuple(v3(tip) + d * 0.05), (0.07, 0.08, 0.07)))
        parts.append(claw(tuple(v3(tip) + d * 0.1), tuple(d + v3((0, -1.2, -0.3))), 0.15, 0.03, curl=1.2))
    elif p.get("tip") == "blade":
        parts.append(blade_path([tip, tuple(v3(tip) + d * 0.18), tuple(v3(tip) + d * 0.35)], [0.06, 0.045, MIN_TIP], 0.018))
    elif p.get("tip") == "ovipositor":
        parts.append(tube([tip, tuple(v3(tip) + d * 0.15), tuple(v3(tip) + d * 0.3 + v3((0, 0, -0.05)))], [0.03, 0.02, MIN_TIP]))
    shape = blend(p.get("k", 0.008), *parts) if kind != "mech" else union(*parts)
    if kind == "mech" and p.get("cable", True):
        shape = union(shape, tube([(q[0], q[1], q[2] - r0 * 0.9) for q in pts], [0.02] * len(pts)))
    if p.get("surface"):
        shape = surface(shape, p["surface"], L * 0.6, seed)
    elif kind == "mech" and p.get("wear"):
        shape = displace(shape, 0.0025, cell_pattern(0.05, seed, jitter=1.0))
    return shape, {"attach": "Tail root at origin"}


def _tilt(a, b):
    d = v3(b) - v3(a)
    pitch = math.atan2(d[2], d[1])
    return (pitch - math.pi / 2, 0, 0) if False else (pitch, 0, 0)
