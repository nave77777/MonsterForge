"""
Builders for special appendages, armour and accessories / weapons.
Origin = attachment base (centre of the contact face). Blender Z-up.
"""
import math

import numpy as np

from kit import *  # noqa: F401,F403
from appendages import crystal_cluster
from sdf import (above, blend, box, carve, cell_pattern, clip_plane, cylinder, displace, ellipsoid, intersect,
                 mirror_x, polygon_slab, ridge_pattern, round_cone, shell, sphere, torus, transform, tube, union, wave_noise)


def base_pad(r=0.12, h=0.04, kind="flesh"):
    """Low contact pad so appendages sit on a body surface."""
    return ellipsoid((0, 0, h * 0.3), (r, r, h))


def finish(shape, kind, size, seed, **kw):
    return surface(shape, kind, size, seed, **kw) if kind else shape


# ---------------------------------------------------------------------------
# Armour plates
# ---------------------------------------------------------------------------


def armor_plate(p, seed=0):
    """Curved plate cut from an ellipsoidal shell, with rim, rivets, grooves, spikes and damage."""
    R = p.get("curve", (0.5, 0.35, 0.5))  # curvature radii of the shell
    w, h = p.get("size", (0.3, 0.35))
    t = p.get("t", 0.035)
    centre = (0, R[1], 0)
    sh = shell(ellipsoid(centre, R), t)
    region = box((0, 0, 0), (w, R[1] * 0.6, h), round_r=min(w, h) * p.get("round", 0.35))
    plate = intersect(sh, region)
    plate = clip_plane(plate, (0, R[1] * 0.4, 0), (0, -1, 0))  # keep the outer (front) cap only
    rim = p.get("rim", 0.0)
    if rim:
        edge = intersect(shell(ellipsoid(centre, R), t + rim * 2), box((0, 0, 0), (w, R[1] * 0.6, h), round_r=min(w, h) * p.get("round", 0.35)))
        inner = box((0, 0, 0), (w - rim * 2.5, R[1], h - rim * 2.5), round_r=max(min(w, h) * p.get("round", 0.35) - rim * 2, 0.002))
        edge = carve(clip_plane(edge, (0, R[1] * 0.4, 0), (0, -1, 0)), 0.002, inner)
        plate = union(plate, edge)
    for cut in p.get("grooves", []):
        plate = carve(plate, 0.003, cut)
    adds = []
    if p.get("rivets"):
        n = p["rivets"]
        for i in range(n):
            a = 2 * math.pi * i / n
            x, z = math.cos(a) * w * 0.8, math.sin(a) * h * 0.8
            y = R[1] - R[1] * math.sqrt(max(1 - (x / R[0]) ** 2 - (z / R[2]) ** 2, 0)) - t * 0.6
            adds.append(sphere((x, y, z), p.get("rivet_r", 0.014)))
    for sp in p.get("spikes", []):
        x, z, size = sp[:3]
        y = R[1] - R[1] * math.sqrt(max(1 - (x / R[0]) ** 2 - (z / R[2]) ** 2, 0)) - t * 0.5
        adds.append(horn((x, y, z), (x * 0.6, -1, z * 0.6), size, size * 0.28, curl=sp[3] if len(sp) > 3 else 0.2, rings=False))
    for a in p.get("add", []):
        adds.append(a)
    if adds:
        plate = blend(p.get("add_k", 0.006), plate, *adds)
    for c in p.get("cut", []):
        plate = carve(plate, 0.004, c)
    pat = p.get("pattern")
    if pat == "scales":
        plate = displace(plate, 0.006, cell_pattern(0.04, seed))
    elif pat == "rust":
        plate = displace(plate, 0.004, mix_patterns((1, cell_pattern(0.03, seed, jitter=1.0)), (0.6, wave_noise(seed, 60))))
    elif pat == "grooves":
        plate = displace(plate, 0.004, ridge_pattern((0, 0, 1), 0.035, sharp=5))
    elif pat:
        plate = surface(plate, pat, 0.6, seed, amp_mul=p.get("amp", 1.0))
    if p.get("cracks"):
        rng = np.random.default_rng(seed)
        cr = [round_cone((rng.uniform(-w, w) * 0.7, -0.05, rng.uniform(-h, h) * 0.7), (rng.uniform(-w, w) * 0.7, -0.05, rng.uniform(-h, h) * 0.7), 0.007, 0.004)
              for _ in range(p["cracks"])]
        plate = carve(plate, 0.003, *[transform(c, (0, 0, 0)) for c in cr])
    return plate, {"attach": "Inner (concave) face at origin; place over body surface"}


def lames(n, w, h, curve, t=0.03, overlap=0.6, spikes=False):
    """Layered overlapping plates (pauldrons, gorgets, tail armour)."""
    parts = []
    for i in range(n):
        plate, _ = armor_plate(dict(curve=curve, size=(w * (1 - 0.08 * i), h), t=t, rim=0.008))
        parts.append(transform(plate, (0, -0.012 * i, -i * h * 2 * (1 - overlap))))
    out = union(*parts)
    if spikes:
        out = blend(0.006, out, horn((0, -curve[1] * 0.02 - 0.03, 0.0), (0, -1, 0.6), 0.14, 0.04, curl=0.3, rings=False))
    return out


def bracer(p, seed=0):
    """Cylindrical armour segment (vambrace / greave / tail ring)."""
    L, r = p.get("len", 0.35), p.get("r", 0.11)
    t = p.get("t", 0.03)
    outer = cylinder((0, 0, -L / 2), (0, 0, L / 2), r + t / 2, round_r=0.01)
    inner = cylinder((0, 0, -L), (0, 0, L), r - t / 2)
    b = carve(outer, 0.004, inner)
    for z in p.get("bands", [-L * 0.4, L * 0.4]):
        b = union(b, torus((0, 0, z), r + t * 0.6, t * 0.45))
    for sp in p.get("spikes", []):
        a, z, size = sp
        base = (math.cos(a) * (r + t * 0.5), math.sin(a) * (r + t * 0.5), z)
        b = blend(0.005, b, horn(base, (math.cos(a), math.sin(a), 0.2), size, size * 0.28, curl=0.2, rings=False))
    if p.get("rivets"):
        b = union(b, rivets([(math.cos(a) * (r + t * 0.5), math.sin(a) * (r + t * 0.5), z) for a in np.linspace(0, 2 * math.pi, p["rivets"], endpoint=False) for z in (-L * 0.25, L * 0.25)], 0.012))
    if p.get("pattern"):
        b = surface(b, p["pattern"], 0.5, seed) if p["pattern"] not in ("rust", "scales") else displace(b, 0.004, cell_pattern(0.035, seed, jitter=1.0 if p["pattern"] == "rust" else 0.8))
    return b, {"attach": "Wraps a limb; axis along Z, inner radius %.2f u" % r}


# ---------------------------------------------------------------------------
# Weapons and props
# ---------------------------------------------------------------------------


def grip(a, b, r, wraps=8):
    g = cylinder(a, b, r, round_r=r * 0.3)
    return displace(g, r * 0.12, ridge_pattern(tuple(v3(b) - v3(a)), float(np.linalg.norm(v3(b) - v3(a))) / wraps, sharp=3))


def sword(p, seed=0):
    L = p.get("len", 1.0)
    w = p.get("w", 0.07)
    t = p.get("t", 0.026)
    outline = p.get("outline", [(-w, 0.0), (w, 0.0), (w * 0.9, L * 0.8), (0, L), (-w * 0.9, L * 0.8)])
    blade = transform(polygon_slab(outline, t, 0.006), (0, 0, 0.12), (0, 0, 0))
    blade = carve(blade, 0.003, box((0, 0, 0.12 + L * 0.4), (w * 0.12, t, L * 0.32), round_r=0.004))  # fuller
    guard = box((0, 0, 0.11), (p.get("guard", 0.16), 0.03, 0.025), round_r=0.012)
    hilt = grip((0, 0, -0.12), (0, 0, 0.09), 0.025)
    pommel = sphere((0, 0, -0.14), 0.04)
    parts = [blade, guard, hilt, pommel] + p.get("add", [])
    s = union(*parts)
    if p.get("serrate"):
        s = carve(s, 0.002, *[box((sg * w, 0, 0.2 + i * 0.08), (0.02, t, 0.02), (0, 0.8, 0)) for i in range(int(L / 0.09)) for sg in (-1, 1)])
    if p.get("pattern"):
        s = surface(s, p["pattern"], 0.6, seed, amp_mul=0.6)
    return s, {"attach": "Grip centre near origin; blade along +Z"}


def polearm(p, seed=0):
    L = p.get("len", 1.4)
    shaft = grip((0, 0, -L * 0.45), (0, 0, L * 0.55), 0.024, wraps=30)
    head = p["head"]
    parts = [shaft, head, torus((0, 0, L * 0.5), 0.03, 0.01), torus((0, 0, -L * 0.44), 0.03, 0.01)] + p.get("add", [])
    s = union(*parts)
    if p.get("pattern"):
        s = surface(s, p["pattern"], 0.6, seed, amp_mul=0.5)
    return s, {"attach": "Hand grip at origin; shaft along Z"}


def chain_links(n, r=0.06, wire=0.016, fuse=True):
    """Chain of alternating links. Links touch slightly so the print is one shell."""
    links = []
    for i in range(n):
        z = i * r * 1.6
        rot = (math.pi / 2, 0, 0) if i % 2 == 0 else (math.pi / 2, math.pi / 2, 0)
        links.append(transform(torus((0, 0, 0), r, wire), (0, 0, z), rot))
    return blend(wire * 0.4, *links) if fuse else union(*links)


def skull_relief(c, s=1.0):
    cx, cy, cz = c
    cran = ellipsoid((cx, cy, cz + 0.02 * s), (0.08 * s, 0.07 * s, 0.075 * s))
    jaw = ellipsoid((cx, cy - 0.01 * s, cz - 0.05 * s), (0.055 * s, 0.05 * s, 0.03 * s))
    sk = blend(0.015 * s, cran, jaw)
    sk = carve(sk, 0.008 * s, mirror_x(sphere((cx + 0.03 * s, cy - 0.06 * s, cz + 0.01 * s), 0.024 * s)) if cx == 0 else sphere((cx, cy, cz), 0.0001),
               ellipsoid((cx, cy - 0.065 * s, cz - 0.02 * s), (0.01 * s, 0.02 * s, 0.015 * s)))
    teeth = [box((cx + (i - 2) * 0.014 * s, cy - 0.055 * s, cz - 0.045 * s), (0.005 * s, 0.006 * s, 0.01 * s), round_r=0.002 * s) for i in range(5)]
    return blend(0.003, sk, *teeth)


def tank(a, b, r, valves=True, bands=2):
    t = cylinder(a, b, r, round_r=r * 0.9)
    parts = [t]
    for i in range(bands):
        parts.append(torus(lerp(a, b, (i + 1) / (bands + 1)), r * 1.03, r * 0.08, _axis_rot(a, b)))
    if valves:
        top = v3(b) + (v3(b) - v3(a)) / (np.linalg.norm(v3(b) - v3(a))) * r * 0.6
        parts += [cylinder(tuple(map(float, top)), tuple(map(float, top + (v3(b) - v3(a)) / np.linalg.norm(v3(b) - v3(a)) * r * 0.5)), r * 0.25),
                  torus(tuple(map(float, top + (v3(b) - v3(a)) / np.linalg.norm(v3(b) - v3(a)) * r * 0.5)), r * 0.3, r * 0.07, _axis_rot(a, b))]
    return union(*parts)


def _axis_rot(a, b):
    """Euler (XYZ) that turns local +Z onto the direction a→b (for rings around an axis)."""
    d = v3(b) - v3(a)
    d /= np.linalg.norm(d)
    alpha = -math.asin(max(-1.0, min(1.0, float(d[1]))))
    beta = math.atan2(float(d[0]), float(d[2]))
    return (alpha, beta, 0)


def pipe(points, r, flanges=True):
    t = tube(points, [r] * len(points))
    parts = [t]
    if flanges:
        for q in (points[0], points[-1]):
            parts.append(sphere(q, r * 1.25))
    return union(*parts)


def spiral_shell(turns=2.6, r0=0.012, size=0.22, seed=0):
    """Logarithmic spiral shell whose outer whorl reaches `size` (growth derived from turns)."""
    pts, radii = [], []
    n = 40
    a_max = turns * 2 * math.pi
    growth = math.log(size / 0.02) / a_max  # R grows from 0.02 to `size`
    for i in range(n):
        t = i / (n - 1)
        a = t * a_max
        R = 0.02 * math.exp(growth * a)
        pts.append((R * math.cos(a), t * 0.12, R * math.sin(a) + size + 0.02))
        radii.append(max(r0 * math.exp(growth * a) * 0.55, MIN_TIP))
    sh = tube(pts, radii)
    sh = displace(sh, 0.004, ridge_pattern((1, 0, 1), 0.03, sharp=3))
    return sh
