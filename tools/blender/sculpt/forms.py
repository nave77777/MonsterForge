"""
Shorthand for the v0.4 parts (500 of them): short names for the sculpting
primitives, a few extra forms (lathe, plates, hands) and one registration helper.
Conventions are the same as in organs.py / catalog_v3b.py.
"""
import catalog_v3a
from bodies import biped_sockets, quad_sockets  # noqa: F401
from kit import lerp, rivets, surface  # noqa: F401
from limbs import organic_limb  # noqa: F401
from organs import *  # noqa: F401,F403
from organs import (DARK, FIRE, GOLD, PI, STEEL, TOOTH, WHITE, BRASS, F, Shape, aim, ball, bezier, blend, box, carve,  # noqa: F401
                    clip_plane, cylinder, ellipsoid, eye_on_pad, grow, join, leaf, lids, math, mirror_x, mv, np, pad,
                    polygon_slab, ring, round_cone, sail, shell, smooth_outline, sphere, stamp, star, torus, transform,
                    tube, union, v3, warp)

X = []  # every v0.4 part, in catalogue order (order fixes the ids: only ever append)

E, S, C, K, BX, TB, TO, M, U, SO = ellipsoid, sphere, cylinder, round_cone, box, tube, torus, mirror_x, union, smooth_outline
J, V, RG, SL = join, carve, ring, polygon_slab
WOOD, LEATHER, IRON, INK, PAPER = "#7a5232", "#5a3a26", "#3f4248", "#17151a", "#ece2c8"
RED, BLUE, GREEN, PINK, SILVER, BONE = "#c8302c", "#2f6fc0", "#4f8f3f", "#e58aa0", "#b9c0c8", "#ddd2b8"
GLASS, CREAM, STRAW, GLOW = "#bfe0e4", "#f3ead4", "#d8b565", "#8affd0"
R = 0.06

catalog_v3a.START.update({"WING": 21, "ARMOR": 31, "HEAD": 41, "BODY": 31})
catalog_v3a.WEB.update({"WING": "wings", "ARMOR": "armor", "HEAD": "head", "BODY": "body"})


def reg(cat, **base):
    def make(name, desc, material, color, tags="", **kw):
        o = {**base, **kw}
        front, sock = o.pop("front", False), o.pop("sock", None)
        turned = o.pop("flip", False)  # upright things on the back: a biped's 'up' is -Y there
        tagged = f"{catalog_v3a.WEB[cat]} {tags}"

        def deco(fn):
            def safe(seed):
                r = fn(seed)
                r = r if isinstance(r, tuple) else (r, [])
                return MV(r, rot=(0, 0, PI)) if turned else r
            catalog_v3a.part(cat, name, desc, material, color, tagged, **{**o, "out": X})(safe)
            a = X[-1]
            a["front"] = front
            if front:
                a["mount"] = "front"
            if sock:
                inner = a["build"]

                def build():
                    shape, info = inner()
                    return shape, {**info, "sockets": sock}
                a["build"] = build
            return fn
        return deco
    return make


eye = reg("EYES")
mouth = reg("MOUTH", mirror=False, prefers=("mouth",), size=0.4)
nose = reg("NOSE", mirror=False, prefers=("nose",), size=0.3)
earp = reg("EAR", prefers=("ear_l", "ear_r"), size=0.3)
hornp = reg("HORN", size=0.4)
fin = reg("FIN", prefers=("spine", "crown"), mirror=False, size=0.5)
spike = reg("SPIKE", prefers=("spine",), mirror=False, size=0.5)
tailp = reg("TAIL", prefers=("tail",), mirror=False, size=1.0, cut=None)
armp = reg("ARM", size=0.9, cut=None)
legp = reg("LEG", size=0.9, cut=None)
wingp = reg("WING", size=1.0, cut=None, res=210)
odd = reg("SPECIAL", prefers=("spine",), mirror=False, size=0.5)
plate = reg("ARMOR", prefers=("chest",), mirror=False, size=0.5, front=True)
gear = reg("ARMOR", prefers=("crown",), mirror=False, size=0.5, cut=None)
held = reg("ACCESSORY", prefers=("hand",), mirror=False, size=0.8, cut=None)
hat = reg("ACCESSORY", prefers=("crown",), mirror=False, size=0.4, cut=None)
neckw = reg("ACCESSORY", prefers=("collar",), mirror=False, size=0.5, cut=None)
back = reg("ACCESSORY", prefers=("spine",), mirror=False, size=0.6)
headp = reg("HEAD", mirror=False, size=0.6, cut=None, res=210)
bodyp = reg("BODY", mirror=False, size=1.2, cut=None, res=230)


# ------------------------------------------------------------------ small tools


def TR(shape, off=(0, 0, 0), rot=(0, 0, 0), scale=1.0):
    """Like sdf.transform, but the scale may differ per axis."""
    if isinstance(scale, tuple):
        k = v3(scale)
        lo, hi = np.minimum(shape.lo * k, shape.hi * k), np.maximum(shape.lo * k, shape.hi * k)
        src, m = shape, float(min(scale))
        shape, scale = Shape(lambda P: src(P / k) * m, lo, hi), 1.0
    return transform(shape, off, rot, scale)


def MV(part, off=(0, 0, 0), rot=(0, 0, 0), s=1.0):
    return mv(part if isinstance(part, tuple) else (part, []), off, rot, s)


def T(p):
    return tuple(map(float, p))


def TP(a, b, n):
    return [float(x) for x in np.linspace(a, b, n)]


def Z(shape, color, m=0.0015):
    """Painted all over."""
    return shape, [(grow(shape, m), color)]


def B(k, *shapes):
    return blend(k, *shapes)


def cut(base, k, hole, color=DARK, m=0.002):
    """Carve a hole and paint its inside. `base` may already carry paint."""
    s, p = base if isinstance(base, tuple) else (base, [])
    return carve(s, k, hole), p + [(grow(hole, m), color)]


def tint(base, *zones):
    """Paint regions (shape, colour) of a shape without adding geometry."""
    s, p = base if isinstance(base, tuple) else (base, [])
    return s, p + list(zones)


def BZ(a, b, c, d, r0, r1, n=10):
    """Tapered tube along a Bezier curve."""
    return tube(bezier(a, b, c, d, n=n), TP(r0, r1, n))


def loop(pts, r):
    """Closed tube."""
    pts = list(pts)
    return tube(pts + pts[:1], [r] * (len(pts) + 1))


def fib(n, zmin=-1.0):
    """n directions spread evenly over a sphere, from the top down to height zmin."""
    g = PI * (3 - math.sqrt(5))
    out = []
    for i in range(n):
        z = 1 - (i + 0.5) / n * (1 - zmin)
        q = math.sqrt(max(1 - z * z, 0))
        out.append((q * math.cos(i * g), q * math.sin(i * g), z))
    return out


def poly2(points):
    """Signed distance to a closed 2D polygon."""
    pts = np.asarray(points, F)
    n = len(pts)

    def fn(x, z):
        d2, inside = np.full(len(x), np.inf, F), np.zeros(len(x), bool)
        for i in range(n):
            a, b = pts[i], pts[(i + 1) % n]
            e = b - a
            wx, wz = x - a[0], z - a[1]
            t = np.clip((wx * e[0] + wz * e[1]) / (e @ e + 1e-12), 0, 1)
            d2 = np.minimum(d2, (wx - e[0] * t) ** 2 + (wz - e[1] * t) ** 2)
            c1 = (z >= a[1]) != (z >= b[1])
            inside ^= c1 & (x < a[0] + (z - a[1]) * e[0] / (e[1] + 1e-12))
        return np.sqrt(d2) * np.where(inside, -1, 1)

    return fn


def lathe(profile, rnd=0.004):
    """Turn a closed (radius, z) outline around the Z axis: bells, bottles, hats, wheels."""
    f = poly2(profile)
    m = max(p[0] for p in profile)
    return Shape(lambda P: f(np.sqrt(P[:, 0] ** 2 + P[:, 1] ** 2), P[:, 2]) - rnd * 0.5,
                 v3((-m, -m, min(p[1] for p in profile))) - rnd, v3((m, m, max(p[1] for p in profile))) + rnd)


def vessel(outer, wall):
    """Hollow lathe from an outer (r, z) profile listed bottom to top."""
    return lathe([(0, outer[0][1])] + list(outer) + [(max(r - wall, 0.001), z) for r, z in outer[::-1][:-1]] + [(max(outer[0][0] - wall, 0.001), outer[0][1] + wall), (0, outer[0][1] + wall)])


def disc(c, r, h, rnd=0.004):
    return cylinder((c[0], c[1], c[2] - h), (c[0], c[1], c[2] + h), r, rnd)


def flat(poly, z=0.0, h=0.012, rnd=0.004):
    """Plate in the XY plane, z +- h."""
    return transform(polygon_slab([(x, y) for x, y in poly], h * 2, rnd), (0, 0, z), (-PI / 2, 0, 0))


def domed(poly, h=0.016, curve=1.0, z=0.05, rnd=0.006):
    """Plate in the XY plane that bulges towards +Z (breastplates, masks, shields)."""
    s = flat(poly, 0.0, h, rnd)

    def f(P):
        Q = P.copy()
        Q[:, 2] = P[:, 2] - z + curve * (P[:, 0] ** 2 + 0.6 * P[:, 1] ** 2)
        return Q
    m = max(abs(c) for p in poly for c in p)
    return warp(s, f, z + curve * 1.6 * m * m)


def ell(rx, ry, n=24, a0=0.0):
    return [(rx * math.cos(a0 + 2 * PI * i / n), ry * math.sin(a0 + 2 * PI * i / n)) for i in range(n)]


def helix(r0, r1, z0, z1, turns, n=40, ph=0.0):
    return [((r0 + (r1 - r0) * t) * math.cos(ph + turns * 2 * PI * t), (r0 + (r1 - r0) * t) * math.sin(ph + turns * 2 * PI * t), z0 + (z1 - z0) * t) for t in np.linspace(0, 1, n)]


def rings_on(pts, radii, idx, r):
    """Tori round a tube at the given point indices."""
    return union(*[transform(torus((0, 0, 0), radii[i], r), pts[i], aim(T(v3(pts[min(i + 1, len(pts) - 1)]) - v3(pts[max(i - 1, 0)])))) for i in idx])


def finger(p, d, L, r, curl=0.5, claw=None):
    """Three-jointed finger from p along d, curling towards -Y (or -Z when pointing forwards)."""
    d = v3(d) / np.linalg.norm(d)
    dn = v3((0, -1, 0)) if abs(d[1]) < 0.7 else v3((0, 0, -1))
    q, pts = v3(p), [T(p)]
    for i in range(3):
        d = d + dn * curl * 0.45
        d = d / np.linalg.norm(d)
        q = q + d * L * (0.42, 0.33, 0.25)[i]
        pts.append(T(q))
    f = blend(r * 0.4, tube(pts, [r, r * 0.92, r * 0.84, r * 0.72]), *[sphere(a, r * 1.05) for a in pts[1:3]])
    if claw:
        e = T(q + (d + dn * 0.3) * L * 0.28)
        return join(0.0, f, Z(round_cone(pts[-1], e, r * 0.6, max(r * 0.2, 0.006)), claw))
    return f


def chain(pts, r=0.02, t=0.0075):
    """Interlocked links along a polyline."""
    out = []
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        d = v3(b) - v3(a)
        L = float(np.linalg.norm(d)) * 0.62
        rg = Shape(lambda P, L=L: np.sqrt((np.sqrt(np.maximum(np.abs(P[:, 2]) - max(L - r, 0.001), 0) ** 2 + P[:, 0] ** 2) - r * 0.75) ** 2 + P[:, 1] ** 2) - t,
                   v3((-r - t, -t, -L - t * 2)), v3((r + t, t, L + t * 2)))
        out.append(transform(transform(rg, rot=(0, 0, (i % 2) * PI / 2)), lerp(a, b, 0.5), aim(T(d))))
    return union(*out)


def flame(p, h, r, lean=0.0):
    x, y, z = p
    return tube([(x, y, z), (x, y, z + h * 0.28), (x + lean * h * 0.4, y, z + h * 0.6), (x + lean * h, y, z + h)], [r * 0.6, r, r * 0.62, max(r * 0.18, 0.005)])


def skull(o=(0, 0, 0), rot=(0, 0, 0), s=1.0, color=BONE, jaw=True):
    """Small skull facing -Y, about 0.12 high."""
    q = blend(0.012, ellipsoid((0, 0.008, 0.02), (0.05, 0.056, 0.048)), box((0, -0.03, -0.024), (0.026, 0.02, 0.02), round_r=0.008), mirror_x(ellipsoid((0.034, -0.026, -0.002), (0.014, 0.014, 0.012))))
    h = union(mirror_x(ellipsoid((0.02, -0.048, 0.012), (0.0135, 0.016, 0.014))), ellipsoid((0, -0.054, -0.008), (0.006, 0.01, 0.009)))
    if jaw:
        h = union(h, *[box((x, -0.052, -0.033), (0.0022, 0.008, 0.01)) for x in (-0.013, 0, 0.013)])
    return mv((carve(q, 0.003, h), [(grow(q, 0.002), color), (grow(h, 0.001), "#1a1512")]), o, rot, s)


def scatter(seed, n, rx, ry, dmin=0.0):
    """Points in an ellipse, at least dmin apart."""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n * 60):
        x, y = rng.uniform(-1, 1, 2)
        if x * x + y * y < 1 and all((x * rx - a) ** 2 + (y * ry - b) ** 2 > dmin * dmin for a, b in out):
            out.append((float(x * rx), float(y * ry)))
        if len(out) == n:
            break
    return out


def bands(axis, spacing, color, lo, hi, duty=0.0):
    """Paint-only stripes across an axis inside a box."""
    a = v3(axis) / np.linalg.norm(axis)
    return Shape(lambda P: -(np.sin((P @ a) * 2 * PI / spacing) - duty) * 0.02, v3(lo), v3(hi)), color


def halfspace(p, n, lo, hi):
    """Paint-only region: everything on the side n points to."""
    p, n = v3(p), v3(n) / np.linalg.norm(n)
    return Shape(lambda P: (p - P) @ n, v3(lo), v3(hi))


ALLBOX = ((-1.5, -1.5, -1.5), (1.5, 1.5, 1.5))


def EB(iris, kind="round", ri=0.62, rp=0.3, r=R, sc=WHITE):
    return ball(r, iris, kind, ri, rp, sc)


def look(b, p, d=(0, 0, 1), roll=0.0):
    """Eyeball (part) moved to p and looking along d."""
    return mv(b, p, aim(d))


def lidded(iris, r=0.03, up=0.6, lo=0.7, kind="round", ri=0.7, rp=0.38):
    return join(0.002, ball(r, iris, kind, ri, rp), lids(r, up, lo, 0.16))
