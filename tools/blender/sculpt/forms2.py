"""
Helpers for the v0.5 parts (catalog_v4h ... catalog_v4p). They find the real surface of a
shape, so eyes, teeth, horns and ears sit on it instead of at guessed coordinates.
"""
from catalog_v4c import along, dish, rowbase, scaled  # noqa: F401
from catalog_v4d import ARM3, ends, feather, membrane  # noqa: F401
from catalog_v4f import BP, bend, dome, vest  # noqa: F401
from catalog_v4g import neck  # noqa: F401
from forms import *  # noqa: F401,F403
from forms import B, PI, math, np

LAST = {}  # eye hollow of the head built last: read by the tool that writes head-eyes.json


def sh(p):
    return p[0] if isinstance(p, tuple) else p


def ray(b, o, d, L=2.4, n=1200):
    """First point of b hit from o along d (or the nearest approach)."""
    s, d = sh(b), v3(d) / np.linalg.norm(d)
    P = (v3(o) + np.linspace(0, L, n)[:, None] * d).astype(np.float32)
    v = s(P)
    q = np.argwhere(v < 0)
    return T(P[int(q[0, 0]) if len(q) else int(np.argmin(v))])


def fy(b, x, z, dy=0.0):
    p = ray(b, (x, -1.2, z), (0, 1, 0))
    return (x, p[1] + dy, z)


def sx(b, y, z, dx=0.0):
    p = ray(b, (1.2, y, z), (-1, 0, 0))
    return (p[0] + dx, y, z)


def tz(b, x, y, dz=0.0):
    p = ray(b, (x, y, 1.4), (0, 0, -1))
    return (x, y, p[2] + dz)


def nrm(b, p, e=0.004):
    s = sh(b)
    g = np.array([float(s((v3(p) + v3(o) * e)[None].astype(np.float32))[0] - s((v3(p) - v3(o) * e)[None].astype(np.float32))[0]) for o in ((1, 0, 0), (0, 1, 0), (0, 0, 1))])
    return T(g / (np.linalg.norm(g) + 1e-9))


def put(b, part, p, d=None, sink=0.006):
    """Stand a part (growing along +Z) on b at surface point p, along d or the surface normal."""
    d = v3(d if d is not None else nrm(b, p))
    d = d / np.linalg.norm(d)
    return MV(part, T(v3(p) - d * sink), aim(T(d)))


def MP(part):
    """Mirror a painted part."""
    s, p = part if isinstance(part, tuple) else (part, [])
    return M(s), [(M(q), c) for q, c in p]


def EY(b, x, z, r=0.03, c="#2a2022"):
    """Pair of eye hollows on the front of a head."""
    return _hollow(b, fy(b, x, z), r, c)


def EYS(b, y, z, r=0.026, c="#2a2022"):
    """Pair of eye hollows on the sides of a head."""
    return _hollow(b, sx(b, y, z), r, c)


def _hollow(b, p, r, c):
    q = T(v3(p) - v3(nrm(b, p)) * r * 0.15)
    LAST["eye"] = (q, r)
    return cut(b, 0.005, M(S(q, r)), c)


def nost(b, x, z, r=0.009, c="#1c1214"):
    return cut(b, 0.003, M(S(fy(b, x, z), r)), c)


def grin(b, w, z, smile=0.03, r=0.007, c="#2a1014", n=11):
    """Mouth line drawn on the front surface."""
    return cut(b, 0.003, TB([fy(b, x, z + smile * (x / w) ** 2) for x in np.linspace(-w, w, n)], [r] * n), c)


def maw_(b, w, z, h, d=0.07, c="#4a1018", y=0.0):
    """Open mouth cavity in the front surface."""
    p = fy(b, 0, z)
    return cut(b, 0.006, E((0, p[1] + y, z), (w, d, h)), c)


def chomp(b, w, z, n, L, r, dz=-1, c=TOOTH, smile=0.0, big=(), lean=-0.12):
    """Row of teeth following the front surface of the uncut head b."""
    out = []
    for i, x in enumerate(np.linspace(-w, w, n)):
        k = 1.9 if i in big or n - 1 - i in big else 1.0
        p = fy(b, float(x), z + smile * (x / w) ** 2, r * 0.8)
        out.append(tooth(p, (0, lean, dz), L * k, r * (1.25 if k > 1 else 1), c)[0])
    return Z(U(*out), c)


def lug(L, w, inner, tip=0.25, mid=0.5, t=0.024, k=0.7, bow=1.2):
    """Ear standing on z = 0, open towards -Y."""
    return dish(SO([(-w * 0.55, 0), (-w, L * mid), (-w * tip, L * 0.92), (0, L), (w * tip, L * 0.92), (w, L * mid), (w * 0.55, 0)], 3), inner, t, k, bend=bow)


def ears(b, part, x, z, d, y=None, sink=0.012):
    """Mirrored pair on the head: on the top at (x, y) when y is given, else on the front at (x, z)."""
    p = tz(b, x, y) if y is not None else fy(b, x, z)
    e = v3(d) / np.linalg.norm(d)
    return MP(MV(part, T(v3(p) - e * sink), aim(T(e))))


def cone(p, d, L, r, tip=0.007, bend_=(0, 0, 0)):
    """Horn / thorn from p along d, its tip pushed by bend_."""
    p, d = v3(p), v3(d) / np.linalg.norm(d)
    return TB([T(p - d * r * 0.5), T(p + d * L * 0.5 + v3(bend_) * 0.25), T(p + d * L + v3(bend_))], [r, r * 0.62, tip])


def tufts(b, dirs, c0, reach, L, r, flow=(0, 0, 0), tip=0.006, seed=1, jit=0.25):
    """Shaggy locks all over b: each ray leaves c0 along a direction, the lock grows out and droops along flow."""
    rng, out = np.random.default_rng(seed), []
    for d in dirs:
        p = v3(ray(b, T(v3(c0) + v3(d) * reach), T(-v3(d)), reach))
        n = v3(d)
        f = v3(flow) + v3(rng.uniform(-jit, jit, 3))
        out.append(TB([T(p - n * r * 0.4), T(p + n * L * 0.35 + f * L * 0.4), T(p + n * L * 0.42 + f * L)], [r, r * 0.85, tip]))
    return U(*out)


def limb(joints, mus=(1.25, 1.12), end=None, s=1, **kw):
    """organic_limb from [(point, radius), ...]."""
    d = dict(joints=list(joints), muscle=list(mus), **kw)
    if end:
        d["end"] = dict(end)
    return organic_limb(d, s)[0]


def suckers(pts, radii, side, k=0.5, every=1, start=0):
    """Two rows of ring suckers along a tentacle, on the side facing `side`."""
    ring_, hole = [], []
    n = len(pts)
    for i in range(start, n - 1, every):
        t = v3(pts[min(i + 1, n - 1)]) - v3(pts[max(i - 1, 0)])
        t = t / np.linalg.norm(t)
        f = v3(side) - t * float(t @ v3(side))
        f = f / (np.linalg.norm(f) + 1e-9)
        w = np.cross(t, f)
        for sg in (-1, 1):
            d = f * 0.85 + w * sg * 0.55
            d = d / np.linalg.norm(d)
            r = max(radii[i] * k, 0.009)
            c = v3(pts[i]) + d * radii[i] * 0.95
            ring_.append(TR(TO((0, 0, 0), r * 0.72, r * 0.34), T(c), aim(T(d))))
            hole.append(S(T(c), r * 0.5))
    return U(*ring_), U(*hole)


def coat(b, color, m=0.002):
    s, p = b if isinstance(b, tuple) else (b, [])
    return s, [(grow(s, m), color)] + p


def curve(*p, n=16):
    """Bezier through four control points."""
    return bezier(*p, n=n)


def gearw(r, t, n=12, c=(0, 0, 0), d=(0, 0, 1), hub=0.35):
    """Toothed wheel around axis d."""
    o = [((r if (i // 2) % 2 else r * 0.82) * math.cos(2 * PI * i / (4 * n)), (r if (i // 2) % 2 else r * 0.82) * math.sin(2 * PI * i / (4 * n))) for i in range(4 * n)]
    return TR(V(U(flat(o, 0, t, 0.004), disc((0, 0, 0), r * hub, t * 1.6, 0.004)), 0.002, disc((0, 0, 0), r * hub * 0.4, t * 3)), c, aim(d))
