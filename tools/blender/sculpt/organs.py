"""
Building blocks for the v0.3 parts (eyes, mouths, horns, ears, noses, fins...).

Convention for every part here: it stands on the surface at z = 0 and grows along
+Z; +Y is the part's "up" (towards the sky, or towards the tail on a spine).
A builder returns (shape, paints); paints are (region, "#hex") zones that keep
their own colour (pupils, teeth, tongues) while the rest is recoloured freely.
"""
import math

import numpy as np

from kit import MIN_TIP, claw, horn, keep_off, surface, v3  # noqa: F401
from sdf import (F, Shape, above, bezier, blend, box, carve, cell_pattern, clip_plane, cylinder, displace, ellipsoid,  # noqa: F401
                 intersect, mirror_x, polygon_slab, ridge_pattern, round_cone, shell, sphere, torus, transform, tube, union,
                 wave_noise)

PI = math.pi
TOOTH, GUM, DARK, WHITE, TONGUE = "#e9dfc4", "#8c3a3f", "#0b0a0d", "#efe9dc", "#b4454f"
GOLD, STEEL, BRASS, FIRE = "#d9a441", "#7d838c", "#a8813f", "#ff8a2a"


def ring(n, r, z=0.0, phase=0.0):
    return [(r * math.cos(a), r * math.sin(a), z) for a in (phase + 2 * PI * i / n for i in range(n))]


def mv(part, off=(0, 0, 0), rot=(0, 0, 0), s=1.0):
    shape, paints = part
    return transform(shape, off, rot, s), [(transform(q, off, rot, s), c) for q, c in paints]


def join(k, *parts):
    """Blend parts (or bare shapes) together and collect their paint zones."""
    shapes, paints = [], []
    for p in parts:
        if isinstance(p, tuple):
            shapes.append(p[0])
            paints += p[1]
        else:
            shapes.append(p)
    return (blend(k, *shapes) if k > 0 else union(*shapes)), paints


def painted(shape, color):
    return shape, [(shape, color)]


def grow(shape, m):
    """The same region, m larger: for paint zones that must reach the blended surface."""
    return Shape(lambda P: shape(P) - m, shape.lo - m, shape.hi + m)


def aim(d):
    """Euler that turns +Z onto direction d."""
    d = v3(d) / np.linalg.norm(d)
    return (-math.asin(max(-1.0, min(1.0, float(d[1])))), math.atan2(float(d[0]), float(d[2])), 0)


def stamp(poly, z, depth):
    """Flat polygon given in (x, y), extruded along z."""
    return transform(polygon_slab([(x, y) for x, y in poly], depth * 2), (0, 0, z), (-PI / 2, 0, 0))


def star(n, r1, r2, phase=PI / 2):
    return [((r1 if i % 2 == 0 else r2) * math.cos(phase + PI * i / n), (r1 if i % 2 == 0 else r2) * math.sin(phase + PI * i / n)) for i in range(2 * n)]


def smooth_outline(pts, n=5):
    """Closed Catmull-Rom curve through 2D points."""
    p = np.asarray(pts, float)
    out, m = [], len(p)
    for i in range(m):
        a, b, c, d = p[(i - 1) % m], p[i], p[(i + 1) % m], p[(i + 2) % m]
        for t in np.arange(n) / n:
            out.append(tuple(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)))
    return out


def warp(shape, fn, pad):
    """Bend space before evaluating a shape (cupped ears, wavy fins)."""
    return Shape(lambda P: shape(fn(P)) * 0.85, shape.lo - pad, shape.hi + pad)


def leaf(half_widths, length, t=0.024, cup=0.0, lean=0.0, skew=0.0):
    """Leaf / ear blade standing on +Z, flat side facing +-Y. half_widths run from base to tip."""
    n = len(half_widths)
    zs = [length * i / (n - 1) for i in range(n)]
    off = [skew * (z / length) ** 2 for z in zs]
    right = [(w + o, z) for w, z, o in zip(half_widths, zs, off)]
    left = [(-w + o, z) for w, z, o in zip(half_widths, zs, off)]
    s = polygon_slab(smooth_outline(right + left[::-1], 4), t, t * 0.35)

    def f(P):
        Q = P.copy()
        Q[:, 1] = P[:, 1] - cup * P[:, 0] ** 2 - lean * P[:, 2] ** 2
        return Q

    return warp(s, f, abs(cup) * max(half_widths) ** 2 + abs(lean) * length ** 2 + 0.005) if cup or lean else s


def ear(blade, tilt=0.75):
    """Turn a leaf so its open side faces forwards (-X) and it sweeps up (+Y)."""
    return transform(transform(blade, rot=(0, 0, PI / 2)), rot=(-tilt, 0, 0))


def sail(outline, t=0.024, wave=0.0, freq=18.0):
    """Fin standing on the spine: outline in (y, z)."""
    s = transform(polygon_slab(outline, t, t * 0.35), rot=(0, 0, PI / 2))
    if not wave:
        return s

    def f(P):
        Q = P.copy()
        Q[:, 0] = P[:, 0] - wave * np.sin(P[:, 1] * freq) * np.clip(P[:, 2] * 5, 0, 1)
        return Q

    return warp(s, f, wave)


def twist_z(shape, turns_per_unit):
    def f(P):
        a = -P[:, 2] * turns_per_unit * 2 * PI
        Q = P.copy()
        c, s = np.cos(a), np.sin(a)
        Q[:, 0], Q[:, 1] = P[:, 0] * c - P[:, 1] * s, P[:, 0] * s + P[:, 1] * c
        return Q

    m = float(max(abs(shape.lo[0]), abs(shape.hi[0]), abs(shape.lo[1]), abs(shape.hi[1]))) * 0.45
    return warp(shape, f, m)


def pad(r, h=0.03, ry=None):
    return ellipsoid((0, 0, 0), (r, ry or r, h))


# --------------------------------------------------------------------------- eyes


def pupil(kind, r, ri, rp):
    if kind == "slit":
        return ellipsoid((0, 0, r), (rp * 0.32, ri * 0.93, r * 0.6))
    if kind == "bar":
        return box((0, 0, r), (ri * 0.72, rp * 0.36, r * 0.5), round_r=rp * 0.2)
    if kind == "w":
        return tube([(-ri * 0.7, ri * 0.3, r * 0.85), (-ri * 0.38, -ri * 0.25, r * 0.95), (0, ri * 0.15, r), (ri * 0.38, -ri * 0.25, r * 0.95), (ri * 0.7, ri * 0.3, r * 0.85)], [rp * 0.3] * 5)
    if kind == "beads":
        return union(*[sphere((0, y * ri, r * 0.97), rp * 0.34) for y in (-0.66, -0.22, 0.22, 0.66)], ellipsoid((0, 0, r), (rp * 0.1, ri * 0.8, r * 0.4)))
    if kind == "star":
        return stamp(star(5, ri * 0.85, ri * 0.33), r, r * 0.6)
    if kind == "cross":
        return union(box((0, 0, r), (ri * 0.75, rp * 0.28, r * 0.5)), box((0, 0, r), (rp * 0.28, ri * 0.75, r * 0.5)))
    if kind == "keyhole":
        return union(sphere((0, ri * 0.2, r), rp * 0.75), stamp([(-rp * 0.3, 0), (rp * 0.3, 0), (rp * 0.55, -ri * 0.7), (-rp * 0.55, -ri * 0.7)], r, r * 0.6))
    if kind == "spiral":
        pts = [((0.1 + 0.8 * t) * ri * math.cos(t * 15), (0.1 + 0.8 * t) * ri * math.sin(t * 15), 0) for t in np.linspace(0, 1, 34)]
        pts = [(x, y, math.sqrt(max(r * r - x * x - y * y, 0))) for x, y, _ in pts]
        return tube(pts, [rp * 0.2] * len(pts))
    return sphere((0, 0, r), rp)


def ball(r, iris="#c98b2b", kind="round", ri=0.62, rp=0.3, sclera=WHITE, cornea=0.0):
    """Eyeball at the origin looking along +Z with a sculpted iris edge and a recessed pupil."""
    ri, rp = ri * r, rp * r
    b = sphere((0, 0, 0), r)
    if cornea:
        b = blend(r * 0.2, b, sphere((0, 0, r * (0.45 + cornea)), r * 0.6))
    a = ri * math.sqrt(1 - (ri / (2 * r)) ** 2)
    pu = pupil(kind, r, ri, rp)
    b = carve(b, 0.0015, torus((0, 0, r - ri * ri / (2 * r)), a, r * 0.03))
    b = carve(b, 0.002, intersect(pu, shell(sphere((0, 0, 0), r), r * 0.12)))
    paints = []
    skin = grow(b, r * 0.03)  # zones stop at the eyeball, so lids keep their own colour
    if sclera:
        paints.append((sphere((0, 0, 0), r * 1.03), sclera))
    if iris:
        paints.append((intersect(sphere((0, 0, r), ri), skin), iris))
    paints.append((intersect(pu, skin), DARK))
    return b, paints


def lids(r, up=0.5, lo=0.6, t=0.14, k=0.1, roll=0.0):
    """Upper and lower lids round a ball at the origin. up / lo = opening angle (smaller = more closed)."""
    R = r * (1 + t)
    u = clip_plane(sphere((0, 0, 0), R), (0, 0, 0), (0, math.cos(up), -math.sin(up)), k=r * k)
    l = clip_plane(sphere((0, 0, 0), R * 0.985), (0, 0, 0), (0, -math.cos(lo), -math.sin(lo)), k=r * k)
    s = union(u, l)
    return transform(s, rot=(0, 0, roll)) if roll else s


def lashes(r, n=7, length=0.05, up=0.5, side=1):
    out = []
    for i in range(n):
        a = (i / (n - 1) - 0.5) * 1.9
        x = math.sin(a) * r * 1.02
        y = side * math.cos(a) * r * math.sin(up) * 1.1
        z = math.cos(a) * r * math.cos(up) * 1.1
        out.append(tube([(x * 0.9, y * 0.9, z * 0.9), (x * 1.25, y + side * length * 0.4, z + length * 0.5), (x * 1.55, y + side * length, z + length * 0.6)], [0.009, 0.008, 0.0065]))
    return union(*out)


def eye_on_pad(b, lid=None, r=0.06, z=0.6, base=1.45, k=0.012, extra=()):
    """Assemble ball + lids + flesh pad so the part sits on a surface."""
    up = [mv(b, (0, 0, r * z))]
    flesh = [ellipsoid((0, 0, 0), (r * base, r * base * 0.95, r * 0.5))]
    if lid is not None:
        flesh.append(transform(lid, (0, 0, r * z)))
    return join(0.002, blend(k, *flesh, *extra), *up)


# --------------------------------------------------------------------------- teeth and mouths


def tooth(p, d, length, r, color=TOOTH, curl=0.0, side=(0, 0, 1)):
    d = v3(d) / np.linalg.norm(d)
    p = v3(p)
    m = p + d * length * 0.55 + v3(side) * curl * length * 0.3
    e = p + d * length + v3(side) * curl * length
    s = tube([tuple(map(float, p - d * length * 0.3)), tuple(map(float, p)), tuple(map(float, m)), tuple(map(float, e))], [r, r, r * 0.75, max(0.0055, r * 0.22)])
    return grow(s, 0.0), [(grow(s, 0.002), color)]


def lip_ring(rx, ry, r, z=0.0, n=20):
    pts = [(rx * math.cos(a), ry * math.sin(a), z) for a in np.linspace(0, 2 * PI, n + 1)]
    return tube(pts, [r] * (n + 1))


def maw(rx, ry, depth=0.05, lip=0.022, z=0.03, throat="#3a0f14"):
    """Open mouth: fleshy mound, rolled lips, dark throat."""
    mound = ellipsoid((0, 0, 0), (rx * 1.4, ry * 1.55 + 0.02, z + 0.02))
    body = blend(0.015, mound, lip_ring(rx, ry, lip, z))
    hole = ellipsoid((0, 0, z + 0.01), (rx * 0.92, ry * 0.92, depth))
    return carve(body, 0.006, hole), [(grow(hole, 0.0035), throat)]


def jaw_teeth(rx, ry, z, n, length, r, top=True, bottom=True, arc=1.15, fangs=(), jitter=0.12, seed=0, lean=0.35, color=TOOTH):
    rng = np.random.default_rng(seed)
    out = []
    for sgn, on in ((1, top), (-1, bottom)):
        if not on:
            continue
        for i in range(n):
            a = ((i + 0.5) / n - 0.5) * 2 * arc
            L = length * (1 + rng.uniform(-jitter, jitter)) * (1.8 if i in fangs else 1)
            p = (rx * 0.96 * math.sin(a), sgn * ry * 0.98 * math.cos(a), z)
            out.append(tooth(p, (-0.15 * math.sin(a), -sgn, lean), L, r * (1.25 if i in fangs else 1), color))
    return out
