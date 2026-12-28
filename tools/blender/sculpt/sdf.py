"""
Volumetric sculpting kit for MonsterForge (runs inside Blender's Python).

Creatures are authored as one signed-distance field: anatomical masses are
smooth-blended (no intersecting shells), creases are carved with smooth
subtraction, and the field is meshed with OpenVDB into a single watertight,
manifold surface — the same result a voxel-remesh sculpt workflow produces,
but reproducible and editable as code.

Conventions: Blender Z-up, metres, creature faces -Y, its left side is +X.
"""
import math
import os
from concurrent.futures import ThreadPoolExecutor

import numpy as np

F = np.float32


def _v(a):
    return np.asarray(a, dtype=F)


def euler_matrix(e):
    x, y, z = e
    cx, sx, cy, sy, cz, sz = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
    rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]], F)
    ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]], F)
    rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]], F)
    return rz @ ry @ rx


# Culling margin. Must exceed every blend/carve radius used: outside a shape's
# box + CULL its true distance is > CULL, so smooth-min ignores it exactly and
# we can return FAR. (Returning an under-estimate here creates fake surfaces,
# because smin subtracts a fillet term.)
CULL = 0.09
FAR = 10.0


class Shape:
    """A distance function with a bounding box used for culling."""

    def __init__(self, fn, lo, hi):
        self.fn = fn
        self.lo = _v(lo)
        self.hi = _v(hi)

    def __call__(self, P, pad=None):  # pad kept for call-site compatibility
        q = np.maximum(self.lo - CULL - P, P - self.hi - CULL)
        near = q.max(1) <= 0
        out = np.full(len(P), FAR, F)
        if near.any():
            out[near] = self.fn(P[near])
        return out


def _box(c, r):
    c = _v(c)
    return c - r, c + r


def sphere(c, r):
    c = _v(c)
    return Shape(lambda P: np.sqrt(((P - c) ** 2).sum(1)) - r, *_box(c, r))


def ellipsoid(c, r, rot=(0, 0, 0)):
    c, r = _v(c), _v(r)
    R = euler_matrix(rot)

    def fn(P):
        q = (P - c) @ R
        k0 = np.sqrt(((q / r) ** 2).sum(1))
        k1 = np.sqrt(((q / (r * r)) ** 2).sum(1)) + 1e-9
        return k0 * (k0 - 1) / k1

    m = float(r.max())
    return Shape(fn, *_box(c, m))


def round_cone(a, b, r1, r2):
    """Tapered capsule from a (radius r1) to b (radius r2)."""
    a, b = _v(a), _v(b)
    ba = b - a
    l2 = float(ba @ ba)
    rr = r1 - r2
    a2 = l2 - rr * rr
    il2 = 1.0 / l2

    def fn(P):
        pa = P - a
        y = pa @ ba
        z = y - l2
        x2 = ((pa * l2 - np.outer(y, ba)) ** 2).sum(1)
        y2 = y * y * l2
        z2 = z * z * l2
        k = math.copysign(1, rr) * rr * rr * x2
        d = (np.sqrt(np.maximum(x2 * a2 * il2, 0)) + y * rr) * il2 - r1
        c1 = np.sign(z) * a2 * z2 > k
        c2 = np.sign(y) * a2 * y2 < k
        d = np.where(c2, np.sqrt(x2 + y2) * il2 - r1, d)
        d = np.where(c1, np.sqrt(x2 + z2) * il2 - r2, d)
        return d

    m = max(r1, r2)
    return Shape(fn, np.minimum(a, b) - m, np.maximum(a, b) + m)


def capsule(a, b, r):
    return round_cone(a, b, r, r * 0.9999)


def tube(points, radii):
    """Tapered tube through a polyline (union of round cones)."""
    segs = [round_cone(points[i], points[i + 1], radii[i], radii[i + 1]) for i in range(len(points) - 1)]
    return union(*segs)


def _bbox(shapes, pad=0.0):
    lo = np.min([s.lo for s in shapes], 0) - pad
    hi = np.max([s.hi for s in shapes], 0) + pad
    return lo, hi


def _near(shapes, P):
    """The shapes whose culling box reaches this batch of points; the others would only return FAR."""
    if len(shapes) < 3 or not len(P):
        return shapes
    lo, hi = P.min(0) - CULL, P.max(0) + CULL
    return [s for s in shapes if (s.lo <= hi).all() and (s.hi >= lo).all()]


def union(*shapes):
    def fn(P):
        live = _near(shapes, P)
        if not live:
            return np.full(len(P), FAR, F)
        d = live[0](P)
        for s in live[1:]:
            d = np.minimum(d, s(P))
        return d

    return Shape(fn, *_bbox(shapes))


def smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h - k * h * (1 - h)


def blend(k, *shapes):
    """Smooth union: masses flow into each other with a fillet of size ~k."""

    def fn(P):
        live = _near(shapes, P)
        if not live:
            return np.full(len(P), FAR, F)
        d = live[0](P, k)
        for s in live[1:]:
            d = smin(d, s(P, k), k)
        return d

    return Shape(fn, *_bbox(shapes, k))


def carve(base, k, *cutters):
    """Smooth subtraction: grooves, sockets, creases."""

    def fn(P):
        d = base(P, k)
        for c in cutters:
            d = -smin(-d, c(P, k), k)
        return d

    return Shape(fn, base.lo, base.hi)


def clip_plane(base, point, normal, k=0.0):
    """Keep the side of `base` the normal points to (lids, cut edges)."""
    p0 = _v(point)
    n = _v(normal) / np.linalg.norm(normal)

    def fn(P):
        d = base(P)
        plane = (p0 - P) @ n  # negative on the kept side
        return np.maximum(d, plane) if k <= 0 else -smin(-d, -plane, k)

    return Shape(fn, base.lo, base.hi)


def above(base, z):
    """Keep only the part above a horizontal plane (flat attachment face)."""
    return Shape(lambda P: np.maximum(base(P), z - P[:, 2]), base.lo, base.hi)


def mirror_x(shape):
    """Author the left (+X) side once; the right side is its exact mirror."""

    def fn(P):
        Q = P.copy()
        Q[:, 0] = np.abs(Q[:, 0])
        return shape(Q)

    lo, hi = shape.lo.copy(), shape.hi.copy()
    m = max(abs(lo[0]), abs(hi[0]))
    lo[0], hi[0] = -m, m
    return Shape(fn, lo, hi)


def displace(base, amp, fn_noise, mask=None):
    """Surface detail: offsets the surface by amp * noise (optionally masked)."""

    def fn(P):
        d = base(P, amp * 4)
        n = fn_noise(P)
        if mask is not None:
            n = n * mask(P)
        return d - amp * n

    return Shape(fn, base.lo - amp, base.hi + amp)


def wave_noise(seed, freq, octaves=3, waves=10):
    """Smooth band-limited noise in [-1, 1] from summed plane waves."""
    rng = np.random.default_rng(seed)
    layers = []
    for o in range(octaves):
        dirs = rng.normal(size=(waves, 3)).astype(F)
        dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
        phase = rng.uniform(0, 2 * math.pi, waves).astype(F)
        layers.append((dirs * freq * (2.03 ** o), phase, 0.5 ** o))
    norm = sum(l[2] for l in layers) * math.sqrt(waves / 2)

    def fn(P):
        acc = np.zeros(len(P), F)
        for dirs, phase, w in layers:
            acc += w * np.sin(P @ dirs.T + phase).sum(1)
        return acc / norm

    return fn


def project_to_surface(shape, pts, iters=12, eps=1e-4):
    """Move points onto the zero level set along the numerical gradient."""
    pts = _v(pts).copy()
    for _ in range(iters):
        d = shape(pts)
        g = np.stack(
            [(shape(pts + _v(o)) - shape(pts - _v(o))) / (2 * eps) for o in ((eps, 0, 0), (0, eps, 0), (0, 0, eps))], 1
        )
        g /= np.linalg.norm(g, axis=1, keepdims=True) + 1e-9
        pts -= g * d[:, None]
    return pts, g


# --------------------------------------------------------------------------
# Hard-surface primitives
# --------------------------------------------------------------------------


def box(c, half, rot=(0, 0, 0), round_r=0.0):
    """(Rounded) box. `half` = half extents (before rounding)."""
    c, h = _v(c), _v(half)
    R = euler_matrix(rot)

    def fn(P):
        q = np.abs((P - c) @ R) - (h - round_r)
        outside = np.sqrt((np.maximum(q, 0) ** 2).sum(1))
        inside = np.minimum(q.max(1), 0)
        return outside + inside - round_r

    m = float(np.linalg.norm(h))
    return Shape(fn, c - m, c + m)


def cylinder(a, b, r, round_r=0.0):
    """Capped cylinder between points a and b."""
    a, b = _v(a), _v(b)
    ba = b - a
    L = float(np.linalg.norm(ba))
    u = ba / L

    def fn(P):
        pa = P - a
        y = pa @ u
        rad = np.sqrt(np.maximum((pa * pa).sum(1) - y * y, 0))
        dx = rad - (r - round_r)
        dy = np.abs(y - L / 2) - (L / 2 - round_r)
        out = np.sqrt(np.maximum(dx, 0) ** 2 + np.maximum(dy, 0) ** 2)
        return out + np.minimum(np.maximum(dx, dy), 0) - round_r

    m = r + 1e-3
    return Shape(fn, np.minimum(a, b) - m, np.maximum(a, b) + m)


def torus(c, R, r, rot=(0, 0, 0)):
    """Torus in the local XY plane."""
    c = _v(c)
    M = euler_matrix(rot)

    def fn(P):
        q = (P - c) @ M
        xy = np.sqrt(q[:, 0] ** 2 + q[:, 1] ** 2) - R
        return np.sqrt(xy * xy + q[:, 2] ** 2) - r

    m = R + r
    return Shape(fn, c - m, c + m)


def shell(base, thickness):
    """Hollow skin of a shape (armour plates, membranes, shells)."""
    return Shape(lambda P: np.abs(base(P)) - thickness / 2, base.lo - thickness, base.hi + thickness)


def intersect(a, b, k=0.0):
    def fn(P):
        da, db = a(P), b(P)
        return np.maximum(da, db) if k <= 0 else -smin(-da, -db, k)

    return Shape(fn, np.maximum(a.lo, b.lo), np.minimum(a.hi, b.hi))


def transform(shape, offset=(0, 0, 0), rot=(0, 0, 0), scale=1.0):
    """Place a shape: rotate (XYZ euler), uniformly scale, then translate."""
    o = _v(offset)
    R = euler_matrix(rot)

    def fn(P):
        return shape((P - o) @ R / scale) * scale

    corners = np.array([[x, y, z] for x in (shape.lo[0], shape.hi[0]) for y in (shape.lo[1], shape.hi[1]) for z in (shape.lo[2], shape.hi[2])], F)
    w = corners * scale @ R.T + o
    return Shape(fn, w.min(0), w.max(0))


def polygon_slab(points2d, thickness, round_r=0.0):
    """Extruded 2D polygon in the local XZ plane (y = thickness axis) — wing membranes, blades."""
    pts = np.asarray(points2d, F)
    n = len(pts)

    def fn(P):
        x, z = P[:, 0], P[:, 2]
        d2 = np.full(len(P), np.inf, F)
        inside = np.zeros(len(P), bool)
        for i in range(n):
            a, b = pts[i], pts[(i + 1) % n]
            e = b - a
            wx, wz = x - a[0], z - a[1]
            t = np.clip((wx * e[0] + wz * e[1]) / (e @ e), 0, 1)
            dx, dz = wx - e[0] * t, wz - e[1] * t
            d2 = np.minimum(d2, dx * dx + dz * dz)
            c1 = (z >= a[1]) != (z >= b[1])
            xint = a[0] + (z - a[1]) * e[0] / (e[1] + 1e-12)
            inside ^= c1 & (x < xint)
        d2d = np.sqrt(d2) * np.where(inside, -1, 1)
        dy = np.abs(P[:, 1]) - (thickness / 2 - round_r)
        dd = d2d + round_r
        out = np.sqrt(np.maximum(dd, 0) ** 2 + np.maximum(dy, 0) ** 2)
        return out + np.minimum(np.maximum(dd, dy), 0) - round_r

    lo = np.array([pts[:, 0].min(), -thickness, pts[:, 1].min()], F)
    hi = np.array([pts[:, 0].max(), thickness, pts[:, 1].max()], F)
    return Shape(fn, lo, hi)


def bezier(p0, p1, p2, p3, n=8):
    p0, p1, p2, p3 = map(_v, (p0, p1, p2, p3))
    t = np.linspace(0, 1, n, dtype=F)[:, None]
    pts = (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t * t * p2 + t ** 3 * p3
    return [tuple(map(float, p)) for p in pts]


# --------------------------------------------------------------------------
# Surface detail patterns (all return values roughly in [-1, 1])
# --------------------------------------------------------------------------


def _hash3(c, seed):
    h = np.sin(c @ np.array([127.1, 311.7, 74.7], F) + seed * 17.13) * 43758.5453
    return h - np.floor(h)


def cell_pattern(size, seed=0, jitter=0.8):
    """Scales / plates: raised cells separated by grooves (Worley F2-F1)."""
    offs = np.array([[i, j, k] for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1)], F)

    def fn(P):
        q = P / size
        base = np.floor(q)
        f1 = np.full(len(P), 9.0, F)
        f2 = np.full(len(P), 9.0, F)
        for o in offs:
            cell = base + o
            jit = np.stack([_hash3(cell, seed + s) for s in (0, 1, 2)], 1) * jitter + (1 - jitter) / 2
            d = np.sqrt(((cell + jit - q) ** 2).sum(1))
            f2 = np.where(d < f1, f1, np.minimum(f2, d))
            f1 = np.minimum(f1, d)
        edge = f2 - f1
        dome = 1 - np.clip(f1 / 0.75, 0, 1) ** 2
        return np.clip(edge / 0.3, 0, 1) * 1.2 - 0.6 + dome * 0.4

    return fn


def strand_pattern(direction, freq, seed=0, stretch=0.12):
    """Fur / hair / fibres: grooves elongated along `direction`."""
    d = _v(direction) / np.linalg.norm(direction)
    base = wave_noise(seed, freq, octaves=2, waves=12)

    def fn(P):
        along = (P @ d)[:, None] * d
        return base(P - along + along * stretch)

    return fn


def ridge_pattern(axis, spacing, sharp=3.0):
    """Regular rings / growth lines / segment bands along an axis."""
    a = _v(axis) / np.linalg.norm(axis)

    def fn(P):
        s = np.cos((P @ a) * 2 * math.pi / spacing)
        return np.sign(s) * np.abs(s) ** (1 / sharp)

    return fn


def mix_patterns(*weighted):
    def fn(P):
        return sum(w * f(P) for w, f in weighted)

    return fn


def sample_sparse(shape, lo, hi, voxel, block=8):
    """Narrow-band sampling: only blocks near the surface get full resolution."""
    lo, hi = _v(lo), _v(hi)
    n = np.ceil((hi - lo) / voxel).astype(int) + 1
    band = 3.0 * voxel
    nb = np.ceil((n - 1) / block).astype(int)
    bi = np.stack(np.meshgrid(*[np.arange(k) for k in nb], indexing="ij"), -1).reshape(-1, 3)
    centers = lo + (bi * block + block / 2) * voxel
    dc = shape(centers.astype(F))
    reach = math.sqrt(3) * block * voxel / 2 * 1.6 + band
    active = np.abs(dc) < reach
    grid = np.empty(tuple(n), F)
    # Fill inactive blocks with the clamped sign; active ones get overwritten below.
    sign = np.where(dc < 0, -band, band).astype(F)
    for (i, j, k), s in zip(bi[~active], sign[~active]):
        grid[i * block:(i + 1) * block + 1, j * block:(j + 1) * block + 1, k * block:(k + 1) * block + 1] = s
    off = np.stack(np.meshgrid(*[np.arange(block + 1)] * 3, indexing="ij"), -1).reshape(-1, 3)
    act = bi[active]
    # Neighbouring blocks go in the same chunk, so shapes made of many small pieces can skip most of them.
    c = act // 4
    act = act[np.lexsort((c[:, 2], c[:, 1], c[:, 0]))]
    chunk = max(1, 24_000 // len(off))

    def fill(s):
        idx = (act[s:s + chunk, None, :] * block + off[None]).reshape(-1, 3)
        idx = np.minimum(idx, n - 1)
        return idx, np.clip(shape((lo + idx * voxel).astype(F)), -band, band)

    # numpy releases the GIL, so half the cores evaluate chunks; only this thread writes.
    with ThreadPoolExecutor(max(1, (os.cpu_count() or 2) // 2)) as pool:
        for idx, d in pool.map(fill, range(0, len(act), chunk)):
            grid[idx[:, 0], idx[:, 1], idx[:, 2]] = d
    return grid, int(active.sum()), len(bi)


def sample(shape, lo, hi, voxel):
    lo, hi = _v(lo), _v(hi)
    n = np.ceil((hi - lo) / voxel).astype(int) + 1
    xs = lo[0] + np.arange(n[0], dtype=F) * voxel
    ys = lo[1] + np.arange(n[1], dtype=F) * voxel
    zs = lo[2] + np.arange(n[2], dtype=F) * voxel
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    XY = np.stack([X.ravel(), Y.ravel()], 1)
    grid = np.empty((n[0], n[1], n[2]), F)
    for k, z in enumerate(zs):
        P = np.concatenate([XY, np.full((len(XY), 1), z, F)], 1)
        grid[:, :, k] = shape(P).reshape(n[0], n[1])
    return grid


def mesh_from_grid(grid, lo, voxel, adaptivity=0.0):
    """Mesh a sampled distance grid with OpenVDB (adaptivity > 0 = adaptive decimation)."""
    import openvdb

    band = 3.0 * voxel
    g = openvdb.FloatGrid(band)
    g.copyFromArray(np.ascontiguousarray(np.clip(grid, -band, band)), (0, 0, 0), 0.0)
    pts, tris, quads = g.convertToPolygons(0.0, adaptivity)
    verts = _v(lo) + np.asarray(pts, F) * voxel
    tris, quads = np.asarray(tris, np.int64).reshape(-1, 3), np.asarray(quads, np.int64).reshape(-1, 4)
    # Split quads into triangles.
    faces = np.concatenate([tris, quads[:, [0, 1, 2]], quads[:, [0, 2, 3]]]) if len(quads) else tris
    return verts, faces


def mesh_to_target(grid, lo, voxel, target_tris):
    """Pick the smallest adaptivity that brings the mesh under target_tris."""
    best = None
    for a in (0.0, 0.005, 0.01, 0.02, 0.035, 0.05, 0.08, 0.12, 0.2, 0.35, 0.6, 1.0):
        v, f = mesh_from_grid(grid, lo, voxel, a)
        best = (v, f, a)
        if len(f) <= target_tris:
            break
    return best


def mesh_from_shape(shape, lo, hi, voxel, adaptivity=0.0):
    """Mesh the zero level set with OpenVDB. Returns (verts, faces)."""
    import openvdb

    grid, _, _ = sample_sparse(shape, lo, hi, voxel)
    band = 3.0 * voxel
    g = openvdb.FloatGrid(band)
    g.copyFromArray(grid, (0, 0, 0), 0.0)
    pts, tris, quads = g.convertToPolygons(0.0, adaptivity)
    verts = _v(lo) + np.asarray(pts, F) * voxel
    faces = [list(map(int, t)) for t in np.asarray(tris)] + [list(map(int, q)) for q in np.asarray(quads)]
    return verts, faces
