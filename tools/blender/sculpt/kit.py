"""
MonsterForge creature kit: anatomical building blocks shared by all part builders.

Units: MonsterForge editor units (1 u = 25 mm at the reference 75 mm print scale).
Axes: Blender Z-up, creature faces -Y, its left side is +X.
"""
import math

import numpy as np

from sdf import (
    Shape,
    blend,
    bezier,
    box,
    capsule,
    carve,
    cell_pattern,
    clip_plane,
    cylinder,
    displace,
    ellipsoid,
    mirror_x,
    mix_patterns,
    ridge_pattern,
    round_cone,
    sphere,
    strand_pattern,
    torus,
    tube,
    union,
    wave_noise,
)

MM_PER_UNIT = 25.0
# Smallest radius we let a tip taper to (0.3 mm at reference scale): resin-safe.
MIN_TIP = 0.012


def v3(a):
    return np.asarray(a, np.float32)


def lerp(a, b, t):
    return tuple(float(x) for x in (v3(a) * (1 - t) + v3(b) * t))


# ---------------------------------------------------------------------------
# Surfaces
# ---------------------------------------------------------------------------

SURFACE_AMP = {
    # Fraction of the part's size; tuned to the approved ogre-head test (~0.25%).
    "scales": 0.0035,
    "fine_scales": 0.0022,
    "plates": 0.0045,
    "fur": 0.0032,
    "feathers": 0.003,
    "skin": 0.0024,
    "warty": 0.003,
    "chitin": 0.0012,
    "bone": 0.002,
    "stone": 0.006,
    "bark": 0.0045,
    "slime": 0.003,
    "rot": 0.0035,
}


def surface(shape, kind, size, seed=0, mask=None, amp_mul=1.0, flow=(0, 1, -0.3)):
    """Sculpted surface finish scaled to the part's size (amplitude in geometry, not texture)."""
    if kind in (None, "none", "metal", "crystal", "smooth"):
        return shape
    amp = SURFACE_AMP[kind] * size * amp_mul
    if kind == "scales":
        pat = mix_patterns((1.0, cell_pattern(size * 0.045, seed)), (0.25, wave_noise(seed, 30 / size)))
    elif kind == "fine_scales":
        pat = mix_patterns((1.0, cell_pattern(size * 0.025, seed)), (0.3, wave_noise(seed, 40 / size)))
    elif kind == "plates":
        pat = cell_pattern(size * 0.09, seed, jitter=0.6)
    elif kind == "fur":
        pat = mix_patterns((1.0, strand_pattern(flow, 2 * math.pi / (size * 0.018), seed)), (0.4, wave_noise(seed, 14 / size)))
    elif kind == "feathers":
        pat = mix_patterns((1.0, cell_pattern(size * 0.05, seed, jitter=0.5)), (0.5, strand_pattern(flow, 2 * math.pi / (size * 0.012), seed)))
    elif kind == "skin":
        pat = wave_noise(seed, 45 / size, octaves=3)
    elif kind == "warty":
        pat = mix_patterns((1.0, wave_noise(seed, 40 / size, octaves=3)), (0.7, cell_pattern(size * 0.04, seed, jitter=1.0)))
    elif kind == "chitin":
        pat = mix_patterns((1.0, wave_noise(seed, 25 / size, octaves=2)), (0.4, cell_pattern(size * 0.12, seed)))
    elif kind == "bone":
        pat = mix_patterns((1.0, wave_noise(seed, 50 / size, octaves=3)), (0.5, strand_pattern(flow, 2 * math.pi / (size * 0.03), seed)))
    elif kind == "stone":
        pat = mix_patterns((1.0, cell_pattern(size * 0.14, seed, jitter=0.9)), (0.4, wave_noise(seed, 35 / size, octaves=3)))
    elif kind == "bark":
        pat = mix_patterns((1.0, strand_pattern(flow, 2 * math.pi / (size * 0.03), seed, stretch=0.06)), (0.3, wave_noise(seed, 20 / size)))
    elif kind == "slime":
        pat = wave_noise(seed, 12 / size, octaves=2)
    elif kind == "rot":
        pat = mix_patterns((1.0, wave_noise(seed, 30 / size, octaves=3)), (0.8, cell_pattern(size * 0.06, seed + 3, jitter=1.0)))
    else:
        raise ValueError(kind)
    return displace(shape, amp, pat, mask=mask)


def keep_off(*shapes, falloff=0.02):
    """Mask that fades surface detail near given shapes (eyes, teeth, claws)."""
    u = union(*shapes)
    return lambda P: np.clip(u(P) / falloff, 0, 1)


# ---------------------------------------------------------------------------
# Generic organic forms
# ---------------------------------------------------------------------------


def ellip_chain(p0, p1, r0, r1, n=4, k=0.03):
    """Mass that changes cross-section along its length (snouts, jaws, limbs).
    r0/r1 = (rx, rz) half-widths at each end; length radius is set from spacing."""
    shapes = []
    L = float(np.linalg.norm(v3(p1) - v3(p0)))
    d = (v3(p1) - v3(p0)) / L
    for i in range(n):
        t = i / (n - 1)
        c = lerp(p0, p1, t)
        rx = r0[0] + (r1[0] - r0[0]) * t
        rz = r0[1] + (r1[1] - r0[1]) * t
        ry = max(L / (n - 1) * 0.9, max(rx, rz) * 0.8)
        # Orient the ellipsoid's Y axis along the chain direction (pitch only).
        pitch = math.atan2(d[2], -d[1])
        shapes.append(ellipsoid(c, (rx, ry, rz), (pitch, 0, 0)))
    return blend(k, *shapes)


def muscle(a, b, r, bulge=1.3):
    """Belly-shaped muscle between two points."""
    mid = lerp(a, b, 0.5)
    return blend(r * 0.6, round_cone(a, mid, r * 0.6, r * bulge), round_cone(mid, b, r * bulge, r * 0.55))


def horn(base, direction, length, r0, curl=0.0, twist=0.0, segments=7, rings=True, side_sweep=0.0):
    """Tapered horn growing from `base`, bending by `curl` (radians over length) with growth rings."""
    d = v3(direction) / np.linalg.norm(direction)
    up = v3((0, 0, 1)) if abs(d[2]) < 0.9 else v3((0, 1, 0))
    side = np.cross(d, up)
    side /= np.linalg.norm(side)
    bend_axis = np.cross(side, d)
    pts, radii = [], []
    p = v3(base)
    cur = d.copy()
    step = length / segments
    for i in range(segments + 1):
        pts.append(tuple(map(float, p)))
        radii.append(max(r0 * (1 - i / segments) ** 0.85, MIN_TIP))
        ang = curl / segments
        cur = cur * math.cos(ang) + bend_axis * math.sin(ang) + side * side_sweep / segments
        cur /= np.linalg.norm(cur)
        bend_axis = np.cross(side, cur) if twist == 0 else bend_axis * math.cos(twist) + side * math.sin(twist)
        p = p + cur * step
    h = tube(pts, radii)
    if rings:
        h = displace(h, r0 * 0.025, ridge_pattern(d, r0 * 0.32, sharp=2.0))
    return h


def claw(base, direction, length, r0, curl=0.9):
    return horn(base, direction, length, r0, curl=curl, segments=5, rings=False)


def eye(c, r, lid=0.5, socket=True, k=0.008):
    """Eyeball with upper/lower lids. Returns (additive shape, socket cutter or None)."""
    ex, ey, ez = c
    ball = sphere(c, r)
    upper = clip_plane(sphere((ex, ey + r * 0.08, ez), r * 1.1), (ex, ey, ez + r * (0.6 - lid)), (0, -0.25, 1), k=r * 0.12)
    lower = clip_plane(sphere((ex, ey + r * 0.08, ez), r * 1.06), (ex, ey, ez - r * 0.6), (0, -0.2, -1), k=r * 0.12)
    add = blend(k, ball, upper, lower)
    cut = sphere((ex, ey + r * 0.25, ez + r * 0.05), r * 1.3) if socket else None
    return add, cut


def teeth_row(start, end, count, size, direction=(0, 0, -1), curve_out=0.0, fang_at=(), jitter=0.15, seed=0):
    """A row of conical teeth along a jaw edge."""
    rng = np.random.default_rng(seed)
    d = v3(direction) / np.linalg.norm(direction)
    teeth = []
    for i in range(count):
        t = i / max(count - 1, 1)
        p = v3(lerp(start, end, t))
        s = size * (1 + rng.uniform(-jitter, jitter))
        if i in fang_at:
            s *= 1.9
        tip = p + d * s * 2.2 + v3((curve_out * s, -0.3 * s, 0))
        teeth.append(round_cone(tuple(p), tuple(map(float, tip)), s * 0.55, MIN_TIP))
    return union(*teeth)


def nostril_cut(c, r):
    return ellipsoid(c, (r, r * 0.8, r * 0.7), (0.6, 0, 0))


def blade_path(points, widths, thickness):
    """Flattened tapering blade along a path (mandibles, talons seen from above, fins)."""
    parts = []
    for i in range(len(points) - 1):
        a, b = v3(points[i]), v3(points[i + 1])
        d = b - a
        L = float(np.linalg.norm(d)) + 1e-9
        yaw = math.atan2(-d[0], d[1])
        pitch = math.atan2(d[2], math.hypot(d[0], d[1]))
        w = max((widths[i] + widths[i + 1]) / 2, MIN_TIP)
        t = max(thickness * (1 - 0.6 * i / len(points)), MIN_TIP)
        parts.append(ellipsoid(tuple(map(float, (a + b) / 2)), (w, L * 0.75, t), (pitch, 0, yaw)))
    return blend(min(widths) * 0.8 + 0.004, *parts)


def spike_row(points, normal, sizes, lean=(0, 0.5, 0)):
    """Spikes standing on points along `normal`, leaning by `lean`."""
    n = v3(normal) / np.linalg.norm(normal)
    out = []
    for p, s in zip(points, sizes):
        tip = v3(p) + (n + v3(lean)) * s * 2.2
        out.append(round_cone(tuple(p), tuple(map(float, tip)), s * 0.45, MIN_TIP))
    return union(*out)


def segment_bands(shape, axis, spacing, depth):
    """Segment grooves (insect abdomens, tails, mechanical rings)."""
    return displace(shape, depth, ridge_pattern(axis, spacing, sharp=6))


def rivets(points, r):
    return union(*[sphere(p, r) for p in points])


def panel_grooves(shape, cutters, k=0.002):
    return carve(shape, k, *cutters)


__all__ = [n for n in dir() if not n.startswith("_")]
