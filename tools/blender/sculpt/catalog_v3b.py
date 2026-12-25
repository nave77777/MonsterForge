"""v0.3 catalog, part 2: horns, spikes, ears, noses, fins, oddities and a few limbs (129 parts)."""
import catalog_v3a
from catalog_v3a import *  # noqa: F401,F403
from kit import lerp, rivets
from limbs import organic_limb
from organs import *  # noqa: F401,F403
from organs import PI, math, np

A = []  # picked up by catalog.py
H = []  # the eyes and mouths are already registered by catalog_v3a


def reg(cat, prefers=(), **base):
    def make(name, desc, material, color, tags="", **kw):
        return part(cat, name, desc, material, color, tags, **{"out": A, "prefers": prefers, **base, **kw})
    return make


hornp = reg("HORN", size=0.4)
spike = reg("SPIKE", prefers=("spine",), mirror=False, size=0.4)
earp = reg("EAR", prefers=("ear_l", "ear_r"), size=0.3)
nose = reg("NOSE", prefers=("nose",), mirror=False, size=0.3)
fin = reg("FIN", prefers=("spine", "crown"), mirror=False, size=0.5)
odd = reg("SPECIAL", prefers=("spine",), mirror=False, size=0.5)


def taper(a, b, n):
    return [float(x) for x in np.linspace(a, b, n)]


def T(p):
    return tuple(map(float, p))


def zone(shape, color, m=0.0015):
    """A shape that is painted all over."""
    return shape, [(grow(shape, m), color)]


# ================================================================ HORNS (24)


@hornp("Ram Spiral Horn", "Heavy ridged horn coiled one and a half turns beside the head.", "bone", "#8a7355", "ram sheep spiral", surf="bone")
def _(s):
    pts, rad = [], []
    for t in np.linspace(0, 1, 30):
        a = PI * 0.95 - t * 3.0 * PI
        r = 0.135 * (1 - 0.62 * t)
        pts.append((0.02 + 0.13 * t, 0.11 + r * math.cos(a), 0.05 + r * math.sin(a) + 0.02))
        rad.append(0.056 * (1 - t) ** 0.7 + 0.012)
    h = union(*[blend(0.004, round_cone(pts[i], pts[i + 1], rad[i], rad[i + 1]), sphere(pts[i], rad[i] * 1.08)) for i in range(29)])
    return blend(0.012, h, pad(0.06, 0.05), round_cone((0, 0, 0), pts[0], 0.055, 0.056)), []


@hornp("Kudu Corkscrew", "Tall horn twisting upward in open corkscrew turns.", "bone", "#5a4636", "antelope corkscrew twist", size=0.6)
def _(s):
    pts = [((0.055 * math.cos(t * 13) - 0.055) * (1 - t * 0.4) + 0.12 * t, 0.055 * math.sin(t * 13) * (1 - t * 0.4), 0.55 * t) for t in np.linspace(0, 1, 34)]
    h = tube(pts, taper(0.045, 0.012, 34))
    keel = tube([(x + 0.026 * (1 - i / 34) * math.cos(i * 0.6), y + 0.026 * (1 - i / 34) * math.sin(i * 0.6), z) for i, (x, y, z) in enumerate(pts)], taper(0.022, 0.009, 34))
    return blend(0.008, h, keel, pad(0.06, 0.04)), []


@hornp("Moose Paddle Antler", "Broad palm of bone fringed with blunt tines.", "bone", "#8a6a48", "moose antler paddle", surf="bone", size=0.7)
def _(s):
    palm = transform(polygon_slab(smooth_outline([(0.1, 0.12), (0.26, 0.12), (0.4, 0.2), (0.42, 0.34), (0.32, 0.42), (0.2, 0.36), (0.12, 0.24)], 4), 0.034, 0.014), rot=(0.15, 0, 0))
    tines = [round_cone((x, 0, z), (x2, -0.02, z2), 0.024, 0.013) for x, z, x2, z2 in ((0.39, 0.2, 0.5, 0.18), (0.41, 0.27, 0.54, 0.3), (0.4, 0.34, 0.51, 0.43), (0.34, 0.4, 0.4, 0.53), (0.26, 0.4, 0.26, 0.53), (0.18, 0.33, 0.13, 0.45))]
    return blend(0.018, tube([(0, 0, 0), (0.05, 0, 0.09), (0.15, 0.0, 0.17)], [0.04, 0.034, 0.034]), palm, *tines, pad(0.055, 0.035)), []


@hornp("Longhorn", "Sweeping sideways horn with a dark polished tip.", "bone", "#d9ccb0", "bull cow wide", size=0.7)
def _(s):
    pts = bezier((0, 0, 0), (0.22, 0, 0.0), (0.42, -0.04, 0.1), (0.46, -0.06, 0.36), n=14)
    h = tube(pts, taper(0.058, 0.012, 14))
    return join(0.01, (h, [(sphere(pts[-1], 0.17), "#2a211c")]), pad(0.07, 0.05), torus((0.02, 0, 0), 0.05, 0.016, (0, PI / 2, 0)))


@hornp("Ibex Scimitar", "Backswept sabre horn studded with a ladder of knuckles.", "bone", "#6a5844", "goat ibex curved", size=0.6)
def _(s):
    pts = bezier((0, 0, 0), (0, -0.03, 0.3), (0.03, 0.16, 0.52), (0.06, 0.46, 0.42), n=18)
    r = taper(0.05, 0.013, 18)
    return blend(0.006, tube(pts, r), pad(0.06, 0.04), *[ellipsoid(T(v3(pts[i]) + v3((0, -0.016, 0.018))), (r[i] * 1.15, r[i] * 0.75, r[i] * 0.75)) for i in range(1, 15)]), []


@hornp("Rhino Beetle Horn", "Glossy upswept horn splitting into a forked tip.", "chitin", "#3a1a14", "beetle insect fork", mirror=False, prefers=("crown", "brow"))
def _(s):
    main = tube(bezier((0, 0, 0), (0, -0.12, 0.08), (0, -0.2, 0.2), (0, -0.14, 0.36), n=10), taper(0.055, 0.026, 10))
    prong = mirror_x(tube([(0, -0.145, 0.34), (0.045, -0.12, 0.41), (0.085, -0.07, 0.45)], [0.026, 0.02, 0.01]))
    prong2 = mirror_x(tube([(0, -0.16, 0.2), (0.05, -0.2, 0.23)], [0.024, 0.009]))
    return blend(0.012, main, prong, prong2, pad(0.09, 0.05)), []


@hornp("Three-Horn Brow Set", "Two long lances and a stubby middle horn on one bony shield.", "bone", "#a39070", "triceratops dinosaur three", mirror=False, prefers=("crown", "brow"), surf="bone", size=0.6)
def _(s):
    side = mirror_x(tube(bezier((0.08, 0, 0.0), (0.1, -0.05, 0.14), (0.13, -0.18, 0.24), (0.12, -0.32, 0.3), n=9), taper(0.045, 0.011, 9)))
    return blend(0.02, side, tube([(0, -0.05, 0), (0, -0.09, 0.08), (0, -0.1, 0.14)], [0.045, 0.032, 0.012]), ellipsoid((0, 0, 0), (0.15, 0.1, 0.045))), []


@hornp("Gilded Horn", "Sweeping dark horn bound in gold rings, with a gold tip and a red gem.", "bone", "#3a3038", "gold royal jewel ring", surf="bone")
def _(s):
    p = bezier((0, 0, 0), (-0.02, 0, 0.15), (0.05, 0.02, 0.3), (0.22, 0.05, 0.33), n=15)
    r = [0.056 * (1 - i / 14) ** 0.8 + 0.008 for i in range(15)]
    h = blend(0.01, tube(p, r), pad(0.07, 0.04))
    tip = tube(p[10:], [q + 0.004 for q in r[10:]])
    rings = [tube([p[i], p[i + 1]], [r[i] + 0.009, r[i + 1] + 0.009]) for i in (2, 5, 8)]
    gem = ellipsoid((p[2][0], -r[2] - 0.006, (p[2][2] + p[3][2]) / 2), (0.017, 0.013, 0.021))
    return join(0.0, h, zone(tip, GOLD), *[zone(q, GOLD) for q in rings], zone(gem, "#d01f35"))


@hornp("Melting Candle Horn", "Dripping wax horn with a live flame at the tip.", "slime", "#e8dcc0", "candle wax fire")
def _(s):
    drips = [tube([(x, y, z), (x * 1.12, y * 1.12, z - 0.05), (x * 1.2, y * 1.2, z - L)], [0.013, 0.013, 0.018]) for (x, y, _), z, L in zip(ring(9, 0.042), (0.2, 0.17, 0.21, 0.15, 0.2, 0.18, 0.21, 0.16, 0.19), (0.12, 0.08, 0.16, 0.07, 0.11, 0.14, 0.09, 0.1, 0.15))]
    fl = tube(bezier((0, 0, 0.225), (0.0, 0, 0.25), (0.02, 0, 0.29), (-0.005, 0, 0.345), n=7), [0.012, 0.022, 0.026, 0.023, 0.017, 0.011, 0.007])
    return join(0.0, blend(0.012, cylinder((0, 0, -0.02), (0, 0, 0.21), 0.044, 0.014), pad(0.085, 0.04), *drips), zone(fl, FIRE))


@hornp("Coral Horn", "Branching reef coral with rounded knobby tips.", "bone", "#d9604a", "coral reef sea", surf="warty", size=0.5)
def _(s):
    rng = np.random.default_rng(s)
    out = [pad(0.06, 0.04)]

    def grow_branch(p, d, r, depth):
        L = 0.11 * (0.85 ** (3 - depth)) + 0.02
        e = v3(p) + v3(d) / np.linalg.norm(d) * L
        out.append(round_cone(T(p), T(e), r, r * 0.82))
        if depth:
            for sg in (-1, 1):
                grow_branch(e, v3(d) / np.linalg.norm(d) + v3((sg * 0.65, rng.uniform(-0.6, 0.6), 0.1)), r * 0.8, depth - 1)
        else:
            out.append(sphere(T(e), r * 1.15))
    grow_branch((0, 0, 0), (0.15, 0, 1), 0.036, 3)
    return blend(0.008, *out), []


@hornp("Living Branch Horn", "Bark-covered branch still sprouting green leaves.", "bone", "#5a4330", "tree wood leaf forest", surf="bark", size=0.6)
def _(s):
    b = [tube(bezier((0, 0, 0), (0.0, 0, 0.15), (0.1, 0.02, 0.25), (0.09, 0.05, 0.46), n=9), taper(0.045, 0.014, 9)), tube([(0.05, 0.01, 0.21), (-0.04, 0.0, 0.3), (-0.06, 0.03, 0.38)], [0.026, 0.018, 0.012]), tube([(0.09, 0.03, 0.32), (0.18, 0.02, 0.37), (0.21, 0.0, 0.44)], [0.02, 0.016, 0.011])]
    lv = [mv(zone(leaf([0.008, 0.03, 0.034, 0.02, 0.005], 0.1, 0.02, cup=4), "#5f9a3a"), p, r) for p, r in (((0.09, 0.05, 0.45), (0.4, 0.3, 0)), ((-0.06, 0.03, 0.37), (0.3, -0.8, 0.4)), ((0.21, 0, 0.43), (-0.3, 0.8, 0)), ((0.1, 0.03, 0.36), (1.0, 0, 0.4)), ((-0.03, 0, 0.29), (-0.9, -0.3, 0)))]
    return join(0.004, blend(0.014, pad(0.06, 0.04), *b), *lv)


@hornp("Lightning Horn", "Jagged bolt of frozen electricity.", "glow", "#7fd0ff", "lightning storm electric")
def _(s):
    z = [(-0.03, 0), (0.05, 0), (0.09, 0.13), (0.045, 0.125), (0.12, 0.27), (0.07, 0.26), (0.13, 0.45), (0.0, 0.215), (0.045, 0.225), (-0.03, 0.085), (0.012, 0.095)]
    return blend(0.006, polygon_slab(z, 0.05, 0.012), pad(0.06, 0.04)), []


@hornp("Crescent Moon Crest", "Tall upright crescent mounted on the brow.", "metal", "#d9c27a", "moon crescent", mirror=False, prefers=("crown", "brow"))
def _(s):
    c = carve(cylinder((0, -0.018, 0.21), (0, 0.018, 0.21), 0.18, 0.008), 0.002, cylinder((0, -0.1, 0.27), (0, 0.1, 0.27), 0.155))
    return join(0.004, c, blend(0.01, cylinder((0, 0, -0.02), (0, 0, 0.06), 0.032, 0.006), pad(0.06, 0.03)), zone(sphere((0, -0.02, 0.07), 0.024), "#6a4fc0"))


@hornp("Crown of Thorns", "Ring of nine small horns growing from one band of bone.", "bone", "#c9b896", "crown ring many", mirror=False, prefers=("crown",), size=0.5)
def _(s):
    hs = [tube(bezier((x, y, 0.01), (x * 1.15, y * 1.15, 0.07), (x * 1.35, y * 1.35, 0.1 * k), (x * 1.2, y * 1.2, 0.19 * k), n=6), taper(0.024, 0.0085, 6)) for (x, y, _), k in zip(ring(9, 0.13, phase=-PI / 2), (1.5, 1.0, 1.25, 0.9, 1.1, 1.1, 0.9, 1.25, 1.0))]
    return blend(0.01, torus((0, 0, 0.0), 0.13, 0.03), ellipsoid((0, 0, 0), (0.13, 0.13, 0.025)), *hs), []


@hornp("Jester Bell Horn", "Floppy cloth horn ending in a slotted brass bell.", "flesh", "#8a2a5a", "jester clown bell")
def _(s):
    pts = bezier((0, 0, 0), (0.02, 0, 0.22), (0.2, 0, 0.3), (0.24, 0, 0.1), n=12)
    h = displace(tube(pts, taper(0.062, 0.018, 12)), 0.003, ridge_pattern((0.4, 0, 1), 0.045, 1.5))
    bell = carve(sphere((0.243, 0, 0.055), 0.042), 0.002, box((0.243, 0, 0.02), (0.006, 0.05, 0.026)), sphere((0.243, 0, 0.026), 0.012))
    return join(0.0, blend(0.01, h, torus((0, 0, 0.0), 0.06, 0.02)), zone(union(bell, torus((0.243, 0, 0.06), 0.042, 0.006)), GOLD))


@hornp("Antenna Mast", "Ribbed metal aerial with cross dipoles and a red beacon.", "metal", "#7d838c", "robot antenna radio", size=0.5)
def _(s):
    rods = [cylinder((-w, 0, z), (w, 0, z), 0.0095) for w, z in ((0.1, 0.2), (0.075, 0.27), (0.05, 0.34))]
    coil = [torus((0, 0, 0.05 + i * 0.018), 0.03, 0.009) for i in range(5)]
    return join(0.0, union(cylinder((0, 0, -0.03), (0, 0, 0.03), 0.055, 0.006), cylinder((0, 0, 0), (0, 0, 0.42), 0.013), *rods, *coil), zone(sphere((0, 0, 0.43), 0.026), "#e0352a"))


@hornp("Rainbow Spiral Horn", "Slender twisted horn that runs through five candy colours.", "bone", "#f3e9ef", "unicorn rainbow spiral cute", cut=None)
def _(s):
    turns = [(0.036 * (1 - q) * math.cos(q * 9 * PI), 0.036 * (1 - q) * math.sin(q * 9 * PI), 0.03 + 0.34 * q) for q in np.linspace(0, 1, 60)]
    h = blend(0.006, round_cone((0, 0, 0), (0, 0, 0.37), 0.036, 0.008), tube(turns, [0.021 * (1 - q) + 0.006 for q in np.linspace(0, 1, 60)]))
    bands = [(box((0, 0, 0.075 + 0.07 * i), (0.12, 0.12, 0.035)), c) for i, c in enumerate(("#ef6f8f", "#f5a35c", "#f2d85e", "#6fcf97", "#6aa9ea"))]
    frill = [ellipsoid((x, y, 0.0), (0.024, 0.024, 0.018)) for x, y, _ in ring(9, 0.052)]
    return join(0.003, (h, bands), blend(0.006, pad(0.055, 0.03), *frill))


@hornp("Headbutt Dome", "Massive bone dome ringed by blunt studs.", "bone", "#9a8a6c", "dinosaur dome skull", mirror=False, prefers=("crown",), surf="bone", size=0.5)
def _(s):
    return blend(0.012, ellipsoid((0, 0, 0.0), (0.14, 0.16, 0.15)), *[round_cone((x, y * 1.12, 0.0), (x * 1.22, y * 1.36, 0.035 + 0.01 * (i % 2)), 0.028, 0.015) for i, (x, y, _) in enumerate(ring(14, 0.135))]), []


@hornp("Toadstool Horn", "A pair of spotted toadstools growing where a horn should be.", "flesh", "#c23a2e", "mushroom forest fungus")
def _(s):
    out = []
    for (x, y, h, r, tilt) in ((0, 0, 0.2, 0.085, 0.12), (0.07, -0.03, 0.1, 0.05, 0.5)):
        st = tube([(x * 0.5, y * 0.5, -0.02), (x * 0.9, y, h * 0.5), (x, y, h)], [r * 0.36, r * 0.27, r * 0.24])
        cap = clip_plane(ellipsoid((0, 0, 0), (r, r, r * 0.8)), (0, 0, -r * 0.08), (0, 0, 1), k=0.008)
        dots = [sphere((r * 0.94 * math.sin(b) * math.cos(a), r * 0.94 * math.sin(b) * math.sin(a), r * 0.76 * math.cos(b)), r * 0.15) for a, b in ((0, 0.1), (0.3, 0.75), (1.6, 0.7), (2.9, 0.8), (4.2, 0.65), (5.3, 0.85))]
        out += [zone(st, "#e9dfc8"), mv(join(0.0, cap, *[zone(d, "#f4eee0") for d in dots]), (x, y, h), (0, tilt, 0))]
    return join(0.0, zone(pad(0.06, 0.035), "#e9dfc8"), *out)


@hornp("Watching Horn", "Curved horn with an eye embedded halfway up.", "bone", "#5a4a5a", "eye horror mutant", surf="bone")
def _(s):
    h = tube(bezier((0, 0, 0), (0.0, -0.02, 0.16), (0.03, 0.05, 0.28), (0.07, 0.17, 0.36), n=10), [0.06, 0.062, 0.066, 0.062, 0.05, 0.041, 0.033, 0.026, 0.019, 0.011])
    e = mv(join(0.002, ball(0.036, "#d8c22e", "slit", 0.75, 0.4), lids(0.036, 0.6, 0.6, 0.2)), (0.008, -0.044, 0.105), (PI / 2 - 0.1, 0, 0))
    return join(0.006, h, pad(0.07, 0.04), e)


@hornp("Skeletal Hand Horn", "Bony fingers reaching out of the skull.", "bone", "#ddd2b8", "skeleton hand undead", surf="bone")
def _(s):
    out = [pad(0.055, 0.035), *[tube([(x, 0, 0), (x * 1.4, 0, 0.12)], [0.019, 0.017]) for x in (-0.018, 0.018)], ellipsoid((0, 0, 0.145), (0.046, 0.022, 0.04))]
    for i, (x, L) in enumerate(((-0.05, 0.75), (-0.024, 1.0), (0.005, 1.1), (0.033, 0.95))):
        p = [(x * 0.8, 0, 0.16), (x * 1.3, -0.012, 0.16 + 0.07 * L), (x * 1.6, -0.035, 0.16 + 0.12 * L), (x * 1.7, -0.07, 0.16 + 0.15 * L)]
        out += [tube(p, [0.013, 0.011, 0.01, 0.0085]), *[sphere(q, 0.016) for q in p[:3]]]
    out += [tube([(0.04, 0, 0.13), (0.085, -0.02, 0.17), (0.095, -0.05, 0.21)], [0.014, 0.012, 0.009]), sphere((0.085, -0.02, 0.17), 0.016)]
    return blend(0.005, *out), []


@hornp("Drill Horn", "Spiral-fluted boring bit on a bolted collar.", "metal", "#8d939c", "drill robot machine")
def _(s):
    core = round_cone((0, 0, 0.03), (0, 0, 0.33), 0.05, 0.012)
    fl = [tube([(math.cos(t * 16 + ph) * 0.058 * (1 - t * 0.86), math.sin(t * 16 + ph) * 0.058 * (1 - t * 0.86), 0.03 + 0.29 * t) for t in np.linspace(0, 1, 36)], taper(0.017, 0.007, 36)) for ph in (0, PI)]
    col = union(cylinder((0, 0, -0.03), (0, 0, 0.035), 0.078, 0.006), rivets([(x, y, 0.036) for x, y, _ in ring(6, 0.067)], 0.011))
    return join(0.0, union(core, *fl), zone(col, "#3d4148"))


@hornp("Hourglass Fluted Horn", "Lyre-shaped horn that pinches in, then flares out again.", "obsidian", "#2a2530", "lyre demon", size=0.5)
def _(s):
    pts = bezier((0, 0, 0), (0.24, 0.02, 0.12), (-0.08, 0.04, 0.3), (0.14, 0.02, 0.46), n=18)
    h = tube(pts, taper(0.05, 0.011, 18))
    rg = [transform(torus((0, 0, 0), r, 0.008), pts[i], aim(T(v3(pts[i + 1]) - v3(pts[i - 1])))) for i, r in ((3, 0.047), (5, 0.042), (7, 0.037))]
    return blend(0.004, h, pad(0.065, 0.04), *rg), []


@hornp("Hanging Lantern Horn", "Hooked horn carrying a little caged lantern.", "bone", "#4a4038", "lantern light cave")
def _(s):
    pts = bezier((0, 0, 0), (0, 0.02, 0.24), (0.05, -0.04, 0.4), (0.2, -0.02, 0.3), n=12)
    c = (0.2, -0.02, 0.17)
    cage = [cylinder((c[0], c[1], c[2] + sg * 0.048), (c[0], c[1], c[2] + sg * 0.06), 0.042, 0.004) for sg in (-1, 1)] + [cylinder((c[0] + x, c[1] + y, c[2] - 0.05), (c[0] + x, c[1] + y, c[2] + 0.05), 0.0075) for x, y, _ in ring(4, 0.034, phase=0.6)]
    link = tube([(0.2, -0.02, 0.3), (0.2, -0.02, 0.225)], [0.01, 0.01])
    return join(0.0, blend(0.01, tube(pts, taper(0.05, 0.013, 12)), pad(0.062, 0.04)), zone(union(*cage, link), "#3a3631"), zone(sphere(c, 0.03), "#ffc65a"), zone(cylinder((c[0], c[1], c[2] - 0.05), (c[0], c[1], c[2] + 0.05), 0.009), "#ffc65a"))


# =============================================================== SPIKES (20)


@spike("Porcupine Quill Fan", "Dense burst of long banded quills.", "bone", "#d9ceb4", "porcupine quill", size=0.6)
def _(s):
    rng = np.random.default_rng(s)
    out = [pad(0.09, 0.05, 0.12)]
    for i in range(34):
        x, y = rng.uniform(-0.06, 0.06), rng.uniform(-0.09, 0.09)
        d = v3((x * 7, y * 5 + 0.45, 1))
        e = v3((x, y, 0)) + d / np.linalg.norm(d) * rng.uniform(0.24, 0.4)
        q = round_cone((x, y, 0.0), T(e), 0.0105, 0.0075)
        out.append((q, [(intersect(grow(q, 0.002), sphere(T(e), 0.09)), "#2a211c")]))
    return join(0.0, *out)


@spike("Kite Plate Row", "Staggered double row of upright kite-shaped plates.", "scales", "#8a5a3a", "stegosaurus plates dinosaur", size=0.7, surf="skin")
def _(s):
    out = [ellipsoid((0, 0, 0), (0.07, 0.36, 0.04))]
    for i, y in enumerate(np.linspace(-0.28, 0.28, 6)):
        k = 1 - abs(y) * 1.4
        o = [(-0.05, 0), (0.05, 0), (0.09, 0.1), (0.02, 0.24), (-0.08, 0.1)]
        out.append(transform(sail([(a * k * 1.1, b * k) for a, b in o], 0.026), (0.028 * (1 if i % 2 else -1), float(y), 0.0), (0, 0.22 * (1 if i % 2 else -1), 0)))
    return blend(0.012, *out), []


@spike("Bramble Vine", "Woody creeper wrapped over itself and armed with hooked thorns.", "bone", "#5a6a3a", "vine thorn plant", size=0.6)
def _(s):
    pts = [(0.07 * math.sin(t * 9), -0.3 + 0.6 * t, 0.035 + 0.045 * abs(math.sin(t * 9 + 0.7))) for t in np.linspace(0, 1, 26)]
    p2 = [(-x, y, 0.1 - z) for x, y, z in pts]
    th = []
    for i in range(1, 25, 2):
        x, y, z = pts[i]
        th.append(zone(tube([(x, y, z), (x * 1.5, y + 0.015, z + 0.055), (x * 1.6, y + 0.05, z + 0.075)], [0.018, 0.012, 0.007]), "#8a3a2e"))
    return join(0.004, tube(pts, [0.024] * 26), tube(p2, [0.019] * 26), *th)


@spike("Sea Urchin", "Round test bristling with needles in every direction.", "obsidian", "#3a2348", "urchin sea ball", mirror=True, prefers=(), size=0.5)
def _(s):
    out = [sphere((0, 0, 0.07), 0.085)]
    g = PI * (3 - math.sqrt(5))
    for i in range(52):
        z = 1 - i / 52 * 1.45
        q = math.sqrt(max(1 - z * z, 0))
        d = v3((q * math.cos(i * g), q * math.sin(i * g), z))
        out.append(round_cone(T(v3((0, 0, 0.07)) + d * 0.07), T(v3((0, 0, 0.07)) + d * (0.19 + 0.05 * (i % 3 == 0))), 0.013, 0.0068))
    return blend(0.004, *out), []


@spike("Hammered Nails", "Bent iron nails driven in at careless angles.", "metal", "#7a6a5e", "nail iron punk", mirror=True, prefers=(), size=0.5)
def _(s):
    rng = np.random.default_rng(s)
    out = [zone(pad(0.11, 0.035), "#8a5a50", 0.001)]
    for x, y in ((-0.06, -0.05), (0.0, -0.07), (0.065, -0.03), (-0.075, 0.03), (0.01, 0.01), (0.06, 0.055), (-0.02, 0.075)):
        a, b = (x, y, 0), (x * 1.7 + rng.uniform(-0.03, 0.03), y * 1.7 + rng.uniform(-0.03, 0.03), rng.uniform(0.13, 0.2))
        u = (v3(b) - v3(a)) / np.linalg.norm(v3(b) - v3(a))
        out += [cylinder(a, b, 0.0105), cylinder(T(v3(b) - u * 0.004), T(v3(b) + u * 0.01), 0.025, 0.003)]
    return join(0.0, *out)


@spike("Embedded Blades", "Broken sword tips and an arrow still stuck from old battles.", "metal", "#a0a6ae", "sword battle scar", size=0.6)
def _(s):
    out = [zone(ellipsoid((0, 0, 0), (0.11, 0.2, 0.035)), "#7a4a44", 0.001)]
    for (x, y, h, w, r) in ((-0.04, -0.11, 0.26, 0.028, (0.35, -0.2, 0.3)), (0.05, 0.02, 0.33, 0.034, (-0.25, 0.25, -0.5)), (-0.03, 0.12, 0.2, 0.024, (-0.4, -0.3, 0.9))):
        q = polygon_slab([(-w, -0.03), (w, -0.03), (w * 0.95, h * 0.8), (w * 0.2, h), (-w * 0.4, h * 0.86), (-w, h * 0.9)], 0.02, 0.004)
        out.append(transform(carve(q, 0.002, box((0, 0.012, h * 0.4), (0.005, 0.005, h * 0.36)), box((0, -0.012, h * 0.4), (0.005, 0.005, h * 0.36))), (x, y, 0), r))
    ar = join(0.0, zone(cylinder((0, 0, -0.02), (0, 0, 0.3), 0.0085), "#7a5a3a"), *[zone(transform(polygon_slab([(0, 0.2), (0.03, 0.23), (0.03, 0.31), (0, 0.29)], 0.012), rot=(0, 0, a)), "#b03a32") for a in (0, 2.1, 4.2)])
    return join(0.0, *out, mv(ar, (0.05, -0.07, 0), (0.5, 0.45, 0)))


@spike("Exposed Vertebrae", "Spine of bare bone breaking through the skin.", "bone", "#dcd0b4", "bone spine undead", surf="bone", size=0.7)
def _(s):
    out = []
    for y in np.linspace(-0.27, 0.27, 6):
        k = 1 - abs(y) * 0.8
        out += [ellipsoid((0, float(y), 0.01), (0.05 * k, 0.04, 0.045 * k)), tube([(0, float(y), 0.03), (0, float(y) + 0.02, 0.11 * k), (0, float(y) + 0.05, 0.19 * k)], [0.023, 0.017, 0.013]), mirror_x(tube([(0.02, float(y), 0.02), (0.09 * k, float(y) + 0.015, 0.03)], [0.02, 0.012]))]
    return blend(0.012, *out, tube([(0, -0.29, 0), (0, 0.29, 0)], [0.026, 0.026])), []


@spike("Grapnel Hooks", "Three great barbed hooks on a hinged iron plate.", "metal", "#5f646c", "hook barb iron", size=0.5)
def _(s):
    out = [box((0, 0, 0), (0.1, 0.13, 0.025), round_r=0.01), rivets([(x, y, 0.026) for x in (-0.078, 0.078) for y in (-0.105, 0.105)], 0.013)]
    for y in (-0.08, 0, 0.08):
        p = bezier((0, y, 0.0), (0, y - 0.04, 0.18), (0, y + 0.12, 0.27), (0, y + 0.12, 0.13), n=11)
        out += [tube(p, [0.018] * 8 + [0.016, 0.013, 0.008]), round_cone(p[-2], (0, p[-2][1] - 0.035, p[-2][2] + 0.035), 0.012, 0.007), cylinder((-0.03, y, 0.03), (0.03, y, 0.03), 0.018, 0.003)]
    return union(*out), []


@spike("Cactus Growth", "Ribbed cactus arms with flower buds and clustered needles.", "flesh", "#5a8a4a", "cactus desert plant", size=0.5)
def _(s):
    def col(a, b, r):
        d = aim(T(v3(b) - v3(a)))
        L = float(np.linalg.norm(v3(b) - v3(a)))
        c = carve(round_cone((0, 0, 0), (0, 0, L), r, r * 0.85), 0.006, *[round_cone((x, y, 0), (x * 0.85, y * 0.85, L), 0.009, 0.007) for x, y, _ in ring(9, r * 1.1)])
        nd = [round_cone((x * 0.9, y * 0.9, z), (x * 1.5, y * 1.5, z + 0.012), 0.0075, 0.0058) for z in np.arange(0.03, L, 0.045) for x, y, _ in ring(9, r, phase=PI / 9)]
        return mv(join(0.0, c, *[zone(q, "#efe6c4", 0.0008) for q in nd]), a, d)
    fl = [mv(zone(leaf([0.006, 0.018, 0.016, 0.004], 0.05, 0.016, cup=8), "#e0528a"), (0, 0, 0.225), (0.6, 0, a)) for a in np.linspace(0, 2 * PI, 6, endpoint=False)]
    return join(0.0, pad(0.08, 0.035), col((0, 0, 0), (0, 0, 0.19), 0.055), col((0.045, 0, 0.09), (0.115, 0, 0.12), 0.03), col((0.115, 0, 0.115), (0.12, 0, 0.21), 0.032), *fl)


@spike("Stalagmite Ridge", "Dripstone pillars grown in layers over centuries.", "bone", "#8a8478", "stone cave rock", surf="stone", amp=0.5, size=0.6)
def _(s):
    out = [ellipsoid((0, 0, 0), (0.1, 0.27, 0.045))]
    for x, y, h, r in ((0, -0.17, 0.2, 0.05), (0.03, -0.05, 0.34, 0.06), (-0.035, 0.05, 0.24, 0.05), (0.02, 0.14, 0.17, 0.045), (-0.03, -0.12, 0.12, 0.035), (-0.01, 0.21, 0.1, 0.035)):
        n = int(h / 0.035)
        out += [ellipsoid((x, y, i * 0.035), (r * (1 - i / n) ** 0.7 + 0.012, r * (1 - i / n) ** 0.7 + 0.012, 0.03)) for i in range(n + 1)]
    return blend(0.01, *out), []


@spike("Buzzsaw Fin", "Half a circular saw blade spinning out of a slotted housing.", "metal", "#b4b9c0", "saw blade robot", size=0.5)
def _(s):
    t = []
    for i in range(24):
        a = 2 * PI * i / 24
        t += [(0.2 * math.cos(a), 0.2 * math.sin(a)), (0.245 * math.cos(a + 0.03), 0.245 * math.sin(a + 0.03)), (0.2 * math.cos(a + 0.16), 0.2 * math.sin(a + 0.16))]
    bl = transform(sail(t, 0.022), (0, 0, 0.05))
    bl = carve(bl, 0.001, *[cylinder((-0.05, 0.12 * math.cos(a), 0.05 + 0.12 * math.sin(a)), (0.05, 0.12 * math.cos(a), 0.05 + 0.12 * math.sin(a)), 0.02) for a in (0.5, 1.57, 2.64)])
    hs = union(mirror_x(box((0.045, 0, 0), (0.024, 0.2, 0.045), round_r=0.01)), cylinder((-0.07, 0, 0.05), (0.07, 0, 0.05), 0.04, 0.006))
    return join(0.0, bl, zone(hs, "#b8862e"))


@spike("Barbed Wire Coil", "Loose loops of barbed wire.", "metal", "#8a8d90", "wire barbed punk", size=0.6)
def _(s):
    pts = [(0.1 * math.cos(t * 5 * 2 * PI), -0.25 + 0.5 * t, 0.075 + 0.1 * math.sin(t * 5 * 2 * PI)) for t in np.linspace(0, 1, 90)]
    out = [tube(pts, [0.0095] * 90), box((0, 0, 0.0), (0.035, 0.27, 0.022), round_r=0.008)]
    for i in range(3, 88, 6):
        p, d = v3(pts[i]), v3(pts[i]) - v3((0, pts[i][1], 0.075))
        d = d / np.linalg.norm(d)
        out += [sphere(pts[i], 0.0155), round_cone(T(p), T(p + d * 0.045 + v3((0, 0.02, 0))), 0.008, 0.006), round_cone(T(p), T(p + d * 0.02 - v3((0, 0.042, 0))), 0.008, 0.006)]
    return union(*out), []


@spike("Icicle Mane", "Frosted ridge with icicles swept back by the wind.", "slime", "#a8d8ea", "ice frost winter", size=0.6)
def _(s):
    rng = np.random.default_rng(s)
    ic = []
    for i in range(17):
        x, y = rng.uniform(-0.06, 0.06), -0.24 + 0.03 * i
        L = rng.uniform(0.12, 0.26)
        e = (x * 2.2, y + L * 0.75, L * 0.8)
        ic += [round_cone((x, y, 0.01), e, 0.028, 0.0075), sphere(lerp((x, y, 0.01), e, 0.35), 0.026), sphere(lerp((x, y, 0.01), e, 0.6), 0.018)]
    return join(0.004, zone(blend(0.02, *[ellipsoid((0.03 * math.sin(i * 2), -0.24 + 0.09 * i, 0.0), (0.085, 0.07, 0.04)) for i in range(6)]), "#eef6fa"), blend(0.006, *ic))


@spike("Knife Ridge", "One continuous serrated keel, sharp as a bread knife.", "chitin", "#3a4048", "serrated keel ridge", size=0.7)
def _(s):
    o = [(-0.36, 0)]
    for i in range(9):
        y, h = -0.33 + 0.075 * i, 0.15 * math.sin(PI * (i + 0.8) / 9.6) + 0.03
        o += [(y, h * 0.55), (y + 0.07, h)]
    o += [(0.36, 0)]
    return blend(0.014, sail(o, 0.026), ellipsoid((0, 0, 0), (0.055, 0.36, 0.04)), tube([(0, -0.3, 0.03), (0, 0, 0.06), (0, 0.3, 0.03)], [0.018, 0.026, 0.018])), []


@spike("Quartz Geode", "Cracked rock shell with violet crystals crowding out.", "obsidian", "#8a4fc0", "crystal geode gem", mirror=True, prefers=(), size=0.5)
def _(s):
    rng = np.random.default_rng(s)
    rock = carve(surface(ellipsoid((0, 0, 0.02), (0.15, 0.13, 0.1)), "stone", 0.35, s), 0.004, ellipsoid((0, 0, 0.11), (0.115, 0.095, 0.075)))
    cr = []
    for i in range(20):
        a, r = i * 2.4, 0.1 * math.sqrt(i / 20)
        p = (r * math.cos(a), r * math.sin(a) * 0.85, 0.02)
        d = v3((p[0] * 5 + rng.uniform(-0.2, 0.2), p[1] * 5 + rng.uniform(-0.2, 0.2), 1))
        L, w = rng.uniform(0.08, 0.16), rng.uniform(0.015, 0.024)
        hexa = intersect(intersect(box((0, 0, L / 2), (w, 0.05, L)), box((0, 0, L / 2), (w, 0.05, L), (0, 0, PI / 3))), intersect(box((0, 0, L / 2), (w, 0.05, L), (0, 0, -PI / 3)), round_cone((0, 0, -0.02), (0, 0, L), w * 1.8, 0.007)))
        cr.append(transform(hexa, p, aim(T(d))))
    return join(0.0, zone(rock, "#6a665e", 0.001), *cr)


@spike("Tusk Fence", "Paired inward-curving tusks forming a cage along the back.", "bone", "#e0d4b8", "tusk cage ivory", size=0.7)
def _(s):
    out = [ellipsoid((0, 0, 0), (0.1, 0.29, 0.035))]
    for y, k in zip(np.linspace(-0.23, 0.23, 5), (0.75, 1, 1.1, 1, 0.75)):
        y = float(y)
        out.append(mirror_x(tube(bezier((0.075, y, 0), (0.17 * k, y, 0.1 * k), (0.13 * k, y + 0.02, 0.25 * k), (0.02, y + 0.03, 0.27 * k), n=9), taper(0.025, 0.009, 9))))
    return blend(0.01, *out), []


@spike("Studded Dome", "Riveted leather boss crowned by a single great cone.", "metal", "#6a6e76", "stud punk armor", mirror=True, prefers=())
def _(s):
    lea = ellipsoid((0, 0, 0), (0.13, 0.13, 0.055))
    return join(0.0, zone(lea, "#4a3024", 0.001), union(cylinder((0, 0, 0.02), (0, 0, 0.062), 0.062, 0.005), round_cone((0, 0, 0.055), (0, 0, 0.23), 0.048, 0.01), torus((0, 0, 0.09), 0.044, 0.008), *[round_cone((x, y, 0.02), (x * 1.16, y * 1.16, 0.062), 0.017, 0.01) for x, y, _ in ring(10, 0.097)]))


@spike("Hedgehog Hump", "Rounded hump covered in neat short prickles.", "flesh", "#6a5038", "hedgehog cute prickle", size=0.6)
def _(s):
    c, r = v3((0, 0, 0.0)), v3((0.13, 0.17, 0.11))
    out = [ellipsoid(T(c), T(r))]
    g = PI * (3 - math.sqrt(5))
    for i in range(130):
        z = 1 - i / 130 * 0.95
        q = math.sqrt(max(1 - z * z, 0))
        d = v3((q * math.cos(i * g), q * math.sin(i * g), z))
        p = d * r
        out.append(round_cone(T(p * 0.95), T(p + (d + v3((0, 0.7, 0))) * 0.042), 0.0095, 0.006))
    return blend(0.003, *out), []


@spike("Totem Stakes", "Carved wooden stakes lashed together with rope and feathers.", "bone", "#7a5a3c", "wood tribal stake", surf="bark", size=0.5)
def _(s):
    st, notch = [], []
    for x, y, h, dx in ((-0.07, 0, 0.26, -0.06), (0, 0.01, 0.35, 0.0), (0.07, 0, 0.24, 0.07)):
        st += [cylinder((x, y, -0.02), (x + dx * 0.7, y, h * 0.75), 0.034, 0.004), round_cone((x + dx * 0.7, y, h * 0.75), (x + dx, y, h), 0.033, 0.008)]
        notch += [box((x + dx * z, y - 0.034, h * z * 0.78), (0.024, 0.01, 0.006)) for z in (0.6, 0.72, 0.84)]
    rope = union(*[tube([(-0.125, -0.02, z), (0, -0.045, z + 0.004), (0.125, -0.02, z), (0.12, 0.035, z), (0, 0.05, z), (-0.12, 0.035, z), (-0.125, -0.02, z)], [0.011] * 7) for z in (0.055, 0.075, 0.095)])
    fe = [mv(zone(leaf([0.005, 0.017, 0.018, 0.006], 0.11, 0.016), c), (x, -0.05, 0.075), (PI + 0.35, 0, 0)) for x, c in ((-0.05, "#c23a2e"), (0.0, "#e8e0cc"), (0.05, "#2f6a9a"))]
    return join(0.0, blend(0.01, carve(union(*st), 0.003, *notch), ellipsoid((0, 0, 0), (0.12, 0.05, 0.03))), zone(rope, "#c9b48a"), *fe)


@spike("Whip Bristles", "Limp sensory bristles, each ending in a glowing bead.", "slime", "#4a5a7a", "bristle glow soft", size=0.6)
def _(s):
    out = [ellipsoid((0, 0, 0), (0.08, 0.2, 0.04))]
    for i in range(13):
        x, y = 0.045 * math.sin(i * 2.4), -0.17 + 0.028 * i
        L = 0.24 + 0.07 * math.sin(i * 1.7)
        p = bezier((x, y, 0), (x * 1.5, y, L), (x * 4, y + 0.1, L * 1.2), (x * 5, y + 0.2, L * 0.7), n=9)
        out += [tube(p, taper(0.013, 0.007, 9)), zone(sphere(p[-1], 0.018), "#8af0d0")]
    return join(0.003, *out)


# ================================================================= EARS (16)


def blade_ear(widths, L, inner="#c98a86", t=0.028, cup=5.0, lean=0.0, skew=0.0, tilt=0.75, k=0.8, extra=(), base=0.045):
    """Ear shell with a coloured inner side facing forwards."""
    lf = leaf(widths, L, t, cup, lean, skew)
    inn = transform(leaf([w * k for w in widths], L * 0.88, t, cup, lean, skew * 0.8), (0, -t * 0.55, L * 0.05))
    shape = carve(lf, 0.006, inn)
    e = ear(shape, tilt)
    paint = [(ear(grow(inn, 0.004), tilt), inner)]
    return join(0.012, (e, paint), pad(base, 0.035), *extra)


@earp("Elf Ear", "Long tapering point with a curled inner fold.", "flesh", "#a87a62", "elf goblin pointed")
def _(s):
    return blade_ear([0.035, 0.062, 0.05, 0.028, 0.006], 0.3, skew=0.4, extra=[ear(tube([(0.03, -0.015, 0.02), (0.045, -0.02, 0.08), (0.03, -0.012, 0.18)], [0.013, 0.012, 0.008]))])


@earp("Bat Ear", "Huge membranous ear with fine cross ribs.", "flesh", "#5a4540", "bat ribbed large", size=0.5)
def _(s):
    ribs = [ear(tube([(-0.09 * k, -0.018 + 0.03, z), (0, -0.017, z + 0.015), (0.09 * k, -0.018 + 0.03, z)], [0.007] * 3)) for z, k in ((0.07, 0.9), (0.11, 1.0), (0.15, 0.95), (0.19, 0.8), (0.23, 0.6))]
    return blade_ear([0.04, 0.115, 0.12, 0.085, 0.045, 0.006], 0.34, "#9a6a62", 0.022, 3.5, extra=ribs, tilt=0.9)


@earp("Elephant Ear", "Vast hanging sheet with a frayed, folded rim.", "flesh", "#7a7470", "elephant large flap", surf="skin", size=0.6, cut=None)
def _(s):
    o = smooth_outline([(0, 0.1), (0.12, 0.2), (0.28, 0.17), (0.34, 0.02), (0.27, -0.16), (0.13, -0.33), (0.05, -0.2), (0, -0.09)], 5)
    s0 = polygon_slab(o, 0.03, 0.012)

    def f(P):
        Q = P.copy()
        Q[:, 1] = P[:, 1] - 0.03 * np.sin(P[:, 0] * 16) * np.clip(P[:, 0] * 5, 0, 1) - 0.016 * np.sin(P[:, 2] * 24) * np.clip(P[:, 0] * 4, 0, 1)
        return Q
    fl = transform(warp(s0, f, 0.05), rot=(PI / 2, 0, 0))  # x = out, y = down/up
    fl = transform(fl, rot=(0, -PI / 2, 0))
    fl = transform(fl, rot=(0, 0, 0))
    return above(blend(0.02, fl, ellipsoid((0, 0, 0), (0.035, 0.09, 0.035))), -0.03), []


@earp("Rabbit Ear", "Tall soft upright ear, slightly bent at the tip.", "flesh", "#b8a48e", "rabbit bunny cute", surf="fur")
def _(s):
    return blade_ear([0.03, 0.05, 0.056, 0.05, 0.034, 0.01], 0.4, "#e0a8a4", 0.03, 7.0, lean=0.35, tilt=1.15)


@earp("Lop Ear", "Heavy floppy ear that folds over and hangs down.", "flesh", "#8a6a50", "dog floppy hound", surf="fur", size=0.4, cut=None)
def _(s):
    parts = []
    path = bezier((0, 0.02, -0.01), (0, 0.09, 0.09), (0, -0.02, 0.15), (0, -0.24, 0.09), n=10)
    for i, (a, b) in enumerate(zip(path, path[1:])):
        w = (0.035, 0.045, 0.055, 0.062, 0.068, 0.07, 0.068, 0.058, 0.04)[i]
        d = v3(b) - v3(a)
        parts.append(ellipsoid(lerp(a, b, 0.5), (w, float(np.linalg.norm(d)) * 0.95, 0.02), (math.atan2(float(d[2]), float(d[1])), 0, 0)))
    return blend(0.02, *parts, pad(0.045, 0.03)), []


@earp("Lynx Ear", "Triangular cat ear with a long black tuft.", "flesh", "#a8845a", "cat lynx tuft", surf="fur")
def _(s):
    tuft = ear(union(*[tube([(x, 0, 0.17), (x * 0.6, 0.0, 0.23), (x * 0.2 + 0.01 * i, 0.01, 0.31 - 0.02 * i)], [0.013, 0.01, 0.006]) for i, x in enumerate((-0.012, 0.0, 0.012))]))
    hair = [ear(tube([(x, -0.01, 0.02), (x * 0.8, -0.035, 0.07), (x * 0.4, -0.03, 0.12)], [0.011, 0.009, 0.006])) for x in (-0.045, -0.02, 0.02, 0.045)]
    return join(0.004, blade_ear([0.075, 0.072, 0.052, 0.028, 0.008], 0.2, "#d8b09a", 0.03, 5.0), zone(tuft, "#1f1a18"), *[zone(h, "#efe4d0") for h in hair])


@earp("Torn Pig Ear", "Ragged ear with bites missing and an iron ring.", "flesh", "#8a6558", "pig torn ring", surf="skin")
def _(s):
    lf = leaf([0.045, 0.105, 0.115, 0.07, 0.008], 0.2, 0.022, 4.0, lean=1.6)
    lf = carve(lf, 0.004, sphere((0.11, 0.04, 0.12), 0.036), sphere((-0.115, 0.04, 0.11), 0.024), sphere((0.045, 0.06, 0.19), 0.022))
    rg = ear(torus((-0.075, 0.03, 0.045), 0.026, 0.0075, (0.5, 0.5, 0)))
    return join(0.0, blend(0.012, ear(lf), pad(0.055, 0.035)), zone(rg, "#5a5e66"))


@earp("Fin Ear", "Webbed ear stretched over three bony rays.", "slime", "#3f8a8a", "fish merfolk webbed", size=0.4)
def _(s):
    tips = [(-0.02, 0.27), (0.12, 0.23), (0.19, 0.1), (0.17, -0.02)]
    o = [(-0.03, 0)]
    for i, (x, z) in enumerate(tips):
        o.append((x, z))
        if i < 3:
            m = ((x + tips[i + 1][0]) * 0.4, (z + tips[i + 1][1]) * 0.4)
            o.append(m)
    o.append((0.03, -0.01))
    mem = polygon_slab(o, 0.018, 0.006)
    rays = [zone(ear(round_cone((0, 0, 0), (x * 1.04, 0, z * 1.04), 0.017, 0.008)), "#d0e4c8") for x, z in tips]
    return join(0.003, ear(mem), pad(0.05, 0.035), *rays)


@earp("Feather Tuft Ear", "Fan of layered feathers in place of an ear.", "flesh", "#6a5a8a", "owl bird feather", size=0.4)
def _(s):
    fe = []
    for i, a in enumerate(np.linspace(-0.7, 0.9, 7)):
        L = 0.25 - 0.09 * abs(a)
        q = carve(leaf([0.008, 0.026, 0.028, 0.02, 0.005], L, 0.018), 0.002, *[round_cone((0, sg * 0.012, 0.03), (0, sg * 0.012, L * 0.9), 0.0045, 0.0025) for sg in (-1, 1)])
        f = ear(transform(q, (0, 0.012 * (i % 2), 0), (0, float(a), 0)))
        fe.append(zone(f, "#d8b45a") if i % 3 == 0 else f)
    return join(0.003, *fe, pad(0.045, 0.035))


@earp("Bear Ear", "Small round teddy ear.", "flesh", "#6a4a32", "bear round cute", surf="fur")
def _(s):
    d = cylinder((0, 0.02, 0.055), (0, -0.025, 0.055), 0.075, 0.02)
    inn = ellipsoid((0, -0.03, 0.058), (0.05, 0.022, 0.05))
    return join(0.012, (ear(carve(d, 0.008, inn), 0.9), [(ear(grow(inn, 0.005), 0.9), "#c09a78")]), pad(0.055, 0.035))


@earp("Radar Dish Ear", "Mesh dish on a servo bracket, always listening.", "metal", "#8a9098", "robot dish mechanical")
def _(s):
    dish = clip_plane(shell(sphere((0, 0, 0), 0.13), 0.016), (0, 0, -0.07), (0, 0, -1))
    dish = transform(dish, (0, 0, 0.13))
    ribs = [tube([(0, 0, 0.0), (x * 0.6, y * 0.6, 0.02), (x, y, 0.062)], [0.009] * 3) for x, y, _ in ring(6, 0.108)]
    feed = join(0.0, union(*[round_cone((x, y, 0.05), (0, 0, 0.12), 0.0075, 0.0075) for x, y, _ in ring(3, 0.09)]), zone(sphere((0, 0, 0.12), 0.019), "#e0352a"))
    d = mv(join(0.0, dish, *ribs, feed), (-0.01, 0.0, 0.07), (-0.35, -0.6, 0))
    return join(0.0, d, zone(union(cylinder((0, 0, -0.03), (0, 0, 0.03), 0.045, 0.005), cylinder((-0.03, 0, 0.055), (0.03, 0, 0.055), 0.026, 0.004), cylinder((0, 0, 0), (-0.01, 0, 0.075), 0.02)), "#3d4148"))


@earp("Gramophone Ear", "Flared brass horn that funnels every whisper.", "metal", "#b8863a", "steampunk brass trumpet")
def _(s):
    pts = bezier((0, 0, -0.01), (0, 0, 0.13), (0, 0.1, 0.1), (-0.12, 0.16, 0.13), n=12)
    t = tube(pts, [0.024, 0.02, 0.019, 0.02, 0.022, 0.026, 0.031, 0.038, 0.047, 0.058, 0.072, 0.09])
    d = aim(T(v3(pts[-1]) - v3(pts[-2])))
    cut = transform(round_cone((0, 0, 0.08), (0, 0, -0.1), 0.095, 0.018), pts[-1], d)
    t = clip_plane(t, T(v3(pts[-1]) + (v3(pts[-1]) - v3(pts[-2])) * 0.6), T(v3(pts[-2]) - v3(pts[-1])))
    rim = transform(torus((0, 0, 0.012), 0.088, 0.01), pts[-1], d)
    return join(0.0, (union(carve(t, 0.002, cut), rim, cylinder((0, 0, -0.03), (0, 0, 0.015), 0.05, 0.005)), [(grow(cut, 0.002), "#5a2020")]))


@earp("Leaf Ear", "Veined leaf that turns towards the sun.", "flesh", "#6a9a3f", "leaf plant forest")
def _(s):
    side = [tube([(0, -0.012, z), (sg * 0.035, -0.008, z + 0.03), (sg * w, 0.004, z + 0.05)], [0.008, 0.0065, 0.005]) for z, w in ((0.05, 0.075), (0.1, 0.085), (0.15, 0.065)) for sg in (-1, 1)]
    vein = union(tube([(0, -0.01, 0), (0, -0.012, 0.13), (0, -0.01, 0.25)], [0.013, 0.01, 0.006]), *side)
    o = [0.012, 0.075, 0.105, 0.085, 0.045, 0.005]
    return join(0.003, ear(leaf(o, 0.27, 0.02, 2.0)), zone(ear(vein), "#c9dc8a"), pad(0.035, 0.03))


@earp("Goat Ear", "Narrow drooping ear held out sideways.", "flesh", "#9a8468", "goat sheep droop", surf="fur", cut=None)
def _(s):
    lf = transform(leaf([0.024, 0.05, 0.052, 0.038, 0.01], 0.26, 0.03, 8.0, lean=-0.9), (0, 0, 0), (0, 0, PI / 2 * 0.15))
    inn = transform(leaf([0.014, 0.036, 0.038, 0.026, 0.005], 0.22, 0.03, 8.0, lean=-0.9), (0, -0.018, 0.02), (0, 0, PI / 2 * 0.15))
    return above(join(0.012, (transform(carve(lf, 0.005, inn), rot=(0.25, 0, 0)), [(transform(grow(inn, 0.004), rot=(0.25, 0, 0)), "#d0a08e")]), pad(0.045, 0.035))[0], -0.03), [(transform(grow(inn, 0.004), rot=(0.25, 0, 0)), "#d0a08e")]


@earp("Conch Ear", "Pearly seashell that hums with the tide.", "bone", "#7fa9a6", "shell sea conch")
def _(s):
    pts, rad = [], []
    for t in np.linspace(0, 1, 26):
        a = t * 5.0 * PI
        r = 0.036 * (1 - t) + 0.002
        pts.append((r * math.cos(a), r * math.sin(a) + 0.02, 0.055 + 0.21 * t))
        rad.append(0.052 * (1 - t) + 0.006)
    sh = tube(pts, rad)
    mouthc = ellipsoid((-0.055, 0.0, 0.055), (0.04, 0.05, 0.035), (0, 0.3, 0.3))
    band = tube([(p[0] * 1.9, (p[1] - 0.02) * 1.9 + 0.02, p[2]) for p in pts[:20]], [q * 0.3 for q in rad[:20]])
    return join(0.004, (carve(sh, 0.008, mouthc), [(grow(mouthc, 0.004), "#3d5a66"), (band, "#efe6cf")]), pad(0.05, 0.03))


@earp("Frilled Gill Ear", "Feathery external gills, like an axolotl.", "slime", "#e08aa0", "axolotl gill cute", size=0.4)
def _(s):
    out = [pad(0.05, 0.035, 0.08)]
    for y0, d in ((0.045, (0, 0.75, 0.8)), (0.0, (0, 0.1, 1)), (-0.045, (0, -0.55, 0.8))):
        d = v3(d) / np.linalg.norm(d)
        a, b = v3((0, y0, 0)), v3((0, y0, 0)) + d * 0.23
        out.append(round_cone(T(a), T(b), 0.02, 0.01))
        for t in np.linspace(0.2, 0.97, 9):
            for sx in (-1, 1):
                p = a + (b - a) * t
                q = p + v3((sx * 0.05, 0, 0)) * (1 - t * 0.45) + d * 0.025
                out.append(zone(round_cone(T(p), T(q), 0.0095, 0.007), "#c02a50"))
    return join(0.003, *out)


# ================================================================ NOSES (10)


@nose("Pig Snout", "Flat round disc with two wet nostrils.", "flesh", "#d8958a", "pig boar cute", surf="skin")
def _(s):
    n = blend(0.02, cylinder((0, 0, -0.03), (0, 0, 0.075), 0.06, 0.012), cylinder((0, 0.004, 0.062), (0, 0.004, 0.09), 0.074, 0.013), pad(0.085, 0.035))
    c = mirror_x(ellipsoid((0.026, 0.004, 0.092), (0.013, 0.021, 0.026), (0, 0, -0.2)))
    w = [tube([(-0.05, 0.05 + 0.0 * z, z), (0, 0.068, z), (0.05, 0.05, z)], [0.006, 0.008, 0.006]) for z in (0.02, 0.042)]
    return join(0.003, (carve(blend(0.004, n, *w), 0.004, c), [(grow(c, 0.002), "#4a1f22")]))


@nose("Star Nose", "Ring of twenty-two pink feelers around two nostrils.", "slime", "#d86a7a", "mole star tentacle")
def _(s):
    out = [blend(0.01, pad(0.055, 0.04), ellipsoid((0, 0, 0.03), (0.042, 0.04, 0.035)))]
    for i, (x, y, _) in enumerate(ring(22, 0.036, phase=0.07)):
        k = 0.85 + 0.35 * (y < 0) + 0.12 * (i % 2)
        out.append(tube([(x * 0.8, y * 0.8, 0.045), (x * (1 + k), y * (1 + k), 0.062), (x * (1 + 1.75 * k), y * (1 + 1.75 * k), 0.052 + 0.012 * (i % 2))], [0.0085, 0.0085, 0.0075]))
    c = mirror_x(sphere((0.015, 0, 0.066), 0.0085))
    a, p = join(0.002, *out)
    return carve(a, 0.002, c), [(grow(c, 0.002), "#4a1420")]


@nose("Elephant Trunk", "Long wrinkled trunk with a curled grasping tip.", "flesh", "#857c76", "elephant trunk long", size=0.6, cut=None, prefers=("nose", "mouth"))
def _(s):
    pts = bezier((0, 0.0, -0.02), (0, 0.02, 0.18), (0, -0.28, 0.16), (0, -0.42, 0.12), n=16) + [(0, -0.47, 0.13), (0, -0.505, 0.17), (0, -0.5, 0.215)]
    rad = taper(0.072, 0.032, 19)
    t = blend(0.002, tube(pts, rad), *[transform(torus((0, 0, 0), rad[i] * 0.98, 0.0075), pts[i], aim(T(v3(pts[i + 1]) - v3(pts[i - 1])))) for i in range(1, 17)])
    c = mirror_x(sphere((0.011, -0.496, 0.25), 0.0095))
    lip = sphere((0, -0.475, 0.245), 0.014)
    return join(0.0, (carve(blend(0.01, t, pad(0.085, 0.03), lip), 0.002, c), [(grow(c, 0.002), "#3a2424")]))


@nose("Jester Ball Nose", "Shiny red ball held in a frilled gold collar.", "slime", "#d8262c", "clown jester ball funny", cut=None)
def _(s):
    frill = [ellipsoid((x, y, 0.012), (0.026, 0.026, 0.016)) for x, y, _ in ring(14, 0.078)]
    collar = blend(0.006, ellipsoid((0, 0, 0), (0.08, 0.08, 0.026)), *frill)
    return join(0.002, sphere((0, 0, 0.072), 0.07), zone(collar, "#e8b83a"))


@nose("Witch Nose", "Long hooked beak of a nose with hairy warts.", "flesh", "#7a9a5a", "witch goblin hook wart", surf="skin", cut=None)
def _(s):
    r = tube(bezier((0, 0.085, 0.0), (0, 0.05, 0.1), (0, -0.02, 0.17), (0, -0.09, 0.13), n=10), [0.026, 0.028, 0.03, 0.031, 0.031, 0.029, 0.026, 0.022, 0.017, 0.011])
    al = mirror_x(ellipsoid((0.032, -0.035, 0.035), (0.026, 0.03, 0.036)))
    fill = ellipsoid((0, 0.0, 0.04), (0.036, 0.07, 0.065))
    c = mirror_x(ellipsoid((0.026, -0.065, 0.04), (0.012, 0.014, 0.02)))
    w = [sphere((0.03, 0.02, 0.09), 0.015), sphere((-0.022, -0.01, 0.13), 0.011), sphere((-0.036, 0.03, 0.05), 0.01)]
    h = [tube([(0.03, 0.02, 0.1), (0.05, 0.028, 0.125), (0.056, 0.02, 0.145)], [0.0065, 0.006, 0.005])]
    return join(0.003, (above(carve(blend(0.014, r, al, fill), 0.005, c), -0.03), [(grow(c, 0.002), "#2a3018")]), *[zone(x, "#a86a4a") for x in w], *h)


@nose("Leaf-Nosed Crest", "Bat noseleaf of folded skin standing over the nostrils.", "flesh", "#8a5a4e", "bat leaf vampire")
def _(s):
    lf = transform(leaf([0.03, 0.045, 0.04, 0.024, 0.006], 0.17, 0.022, cup=-6.0, lean=0.8), (0, 0.02, 0.02), (-0.75, 0, 0))
    shoe = tube([(0.05 * math.cos(a), 0.05 * math.sin(a), 0.035) for a in np.linspace(-PI - 0.4, 0.4, 13)], [0.014] * 13)
    c = mirror_x(ellipsoid((0.017, -0.008, 0.045), (0.009, 0.012, 0.02)))
    rib = transform(tube([(0, -0.012, 0.0), (0, 0.0, 0.14)], [0.011, 0.006]), (0, 0.02, 0.02), (-0.75, 0, 0))
    return join(0.0, (carve(blend(0.008, lf, shoe, rib, pad(0.07, 0.035)), 0.003, c), [(grow(c, 0.002), "#2e1614")]))


@nose("Skull Nose Cavity", "Bare heart-shaped hole with splintered nasal bones.", "bone", "#ddd2b8", "skull undead bone", surf="bone")
def _(s):
    m = blend(0.015, pad(0.075, 0.035, 0.09), mirror_x(tube([(0.0, 0.075, 0.035), (0.022, 0.02, 0.055), (0.04, -0.035, 0.04), (0.015, -0.055, 0.035)], [0.016, 0.014, 0.014, 0.012])))
    c = mirror_x(blend(0.006, ellipsoid((0.016, -0.018, 0.045), (0.016, 0.03, 0.05), (0, 0, 0.25)), sphere((0.006, 0.022, 0.05), 0.009)))
    return join(0.0, (carve(m, 0.003, c), [(grow(c, 0.0025), DARK)]))


@nose("Hound Nose", "Wet leathery nose pad with comma-shaped nostrils on a short muzzle.", "flesh", "#8a6a50", "dog wolf wet", surf="fur")
def _(s):
    mz = blend(0.02, ellipsoid((0, -0.005, 0.02), (0.06, 0.055, 0.06)), mirror_x(ellipsoid((0.028, -0.03, 0.045), (0.036, 0.032, 0.038))))
    pd = blend(0.012, ellipsoid((0, 0.018, 0.078), (0.038, 0.026, 0.024)), ellipsoid((0, 0.0, 0.085), (0.02, 0.022, 0.016)))
    c = mirror_x(tube([(0.016, 0.014, 0.098), (0.029, 0.012, 0.088), (0.036, 0.022, 0.078)], [0.0085, 0.0075, 0.005]))
    cl = round_cone((0, 0.005, 0.102), (0, -0.05, 0.085), 0.004, 0.003)
    return join(0.003, mz, (carve(pd, 0.002, c, cl), [(grow(pd, 0.002), "#1d1817")]))


@nose("Sawfish Rostrum", "Flat blade of a snout edged with teeth.", "scales", "#7a7462", "sawfish saw long", size=0.6)
def _(s):
    bl = blend(0.02, transform(polygon_slab([(-0.05, -0.02), (0.05, -0.02), (0.036, 0.4), (0.018, 0.44), (-0.018, 0.44), (-0.036, 0.4)], 0.034, 0.012), (0, 0, 0)), ellipsoid((0, 0, 0), (0.075, 0.04, 0.05)))
    t = [zone(round_cone((sg * (0.046 - z * 0.03), 0, z), (sg * (0.092 - z * 0.05), 0, z + 0.012), 0.0125, 0.0065), TOOTH) for z in map(float, np.linspace(0.06, 0.4, 11)) for sg in (-1, 1)]
    return join(0.002, bl, *t)


@nose("Respirator Snout", "Twin-filter gas mask with corrugated hose.", "metal", "#4a4d48", "mask gas filter mechanical", cut=None)
def _(s):
    m = union(cylinder((0, 0, -0.03), (0, 0, 0.05), 0.062, 0.012), cylinder((0, 0, 0.05), (0, 0, 0.066), 0.046, 0.004))
    f = mirror_x(union(cylinder((0.045, -0.01, 0.03), (0.1, -0.02, 0.055), 0.04, 0.005), torus((0.1, -0.02, 0.055), 0.037, 0.007, (0, 1.14, 0))))
    holes = mirror_x(union(*[sphere((0.104 - 0.4 * z, -0.02 + y, 0.057 + z), 0.0065) for y, z in ((0, 0), (0.018, 0), (-0.018, 0), (0, 0.016), (0, -0.016))]))
    pts = bezier((0, -0.04, 0.03), (0, -0.1, 0.07), (0, -0.16, 0.06), (0, -0.22, 0.02), n=14)
    hose = union(tube(pts, [0.02] * 14), *[sphere(p, 0.0265) for p in pts[1::2]])
    v = [cylinder((-0.032, y, 0.069), (0.032, y, 0.069), 0.005) for y in (-0.018, 0, 0.018)]
    return join(0.0, (carve(union(m, f), 0.001, holes), [(grow(holes, 0.001), DARK)]), zone(union(*v), "#c9a03a"), zone(hose, "#24262a"))


# ================================================================= FINS (16)


def rays_fin(tips, r0=0.014, r1=0.0075, t=0.018, sag=0.82, wave=0.0, ray_color=None, base=0.3, y_pull=0.0):
    """Membrane stretched between spines. tips = [(y0, y1, z1), ...]"""
    o = [(tips[0][0], -0.01)]
    for i, (_, y, z) in enumerate(tips):
        o.append((y, z * 0.97))
        if i < len(tips) - 1:
            _, y2, z2 = tips[i + 1]
            o.append(((y + y2) / 2 + y_pull, (z + z2) / 2 * sag))
    o.append((tips[-1][0], -0.01))
    rs = [round_cone((0, a, 0), (0, y, z), r0, r1) for a, y, z in tips]
    m = sail(o, t, wave)
    return join(0.003, m, *([zone(q, ray_color) for q in rs] if ray_color else rs), ellipsoid((0, (tips[0][0] + tips[-1][0]) / 2, 0), (0.035, base, 0.03)))


@fin("Sailfish Sail", "Tall blue sail with a stepped front edge.", "slime", "#2f5f9a", "sailfish sail sea", size=0.7)
def _(s):
    ys = np.linspace(-0.32, 0.32, 13)
    return rays_fin([(float(y), float(y) + 0.09, 0.36 * math.sin(PI * (0.25 + 0.72 * i / 12)) ** 0.8 + 0.02) for i, y in enumerate(ys)], sag=0.94, wave=0.008, base=0.35)


@fin("Shark Dorsal Fin", "Solid swept-back triangle with a notched trailing edge.", "scales", "#6a7a86", "shark dorsal", surf="fine_scales", size=0.5)
def _(s):
    f = sail(smooth_outline([(-0.2, 0), (-0.08, 0.17), (0.08, 0.3), (0.14, 0.31), (0.1, 0.18), (0.12, 0.08), (0.2, 0.05), (0.14, -0.01)], 4), 0.045)
    return blend(0.03, f, ellipsoid((0, -0.02, 0), (0.05, 0.2, 0.04)), ellipsoid((0, -0.04, 0.06), (0.035, 0.12, 0.09))), []


@fin("Ember Spine Sail", "Fan-shaped dinosaur sail with scorched, burning edges.", "scales", "#7a4a2e", "dinosaur sail fire", size=0.8)
def _(s):
    ys = np.linspace(-0.3, 0.3, 9)
    a, p = rays_fin([(float(y) * 0.75, float(y) * 1.35, 0.42 * math.cos(y * 3.3) + 0.02) for y in ys], 0.021, 0.011, 0.026, 0.93)
    edge = Shape(lambda P: 0.3 - P[:, 2] - 2.2 * P[:, 1] ** 2 * -1.0 * 0.4 - 0.02 * np.sin(P[:, 1] * 60), a.lo, a.hi)
    return a, [(edge, "#ff7a2a")]


@fin("Lionfish Rays", "Free-standing banded spines, barely joined at the base.", "slime", "#c2502e", "lionfish venom banded", size=0.7)
def _(s):
    out = [ellipsoid((0, 0, 0), (0.035, 0.24, 0.035))]
    for i in range(10):
        y = -0.2 + 0.044 * i
        p = bezier((0, y, 0), (0, y, 0.15), (0.03 * math.sin(i * 2), y + 0.03, 0.27), (0.07 * math.sin(i * 2), y + 0.13, 0.36 - 0.012 * abs(i - 4) ** 1.3), n=9)
        q = tube(p, taper(0.015, 0.007, 9))
        out.append((q, [(intersect(grow(q, 0.0015), Shape(lambda P: np.sin(P[:, 2] * 85) * 0.02, q.lo, q.hi)), "#f2e6d0")]))
    out.append(sail([(-0.22, 0), (-0.2, 0.09), (0.0, 0.13), (0.22, 0.1), (0.24, 0)], 0.018))
    return join(0.004, *out)


@fin("Veil Fin", "Long flowing fighting-fish fin that ripples like silk.", "slime", "#7a2fa0", "betta silk flowing", size=0.7)
def _(s):
    o = [(-0.14, 0), (-0.12, 0.14), (0.0, 0.3), (0.06, 0.27), (0.14, 0.36), (0.19, 0.29), (0.29, 0.35), (0.32, 0.24), (0.42, 0.24), (0.39, 0.14), (0.45, 0.08), (0.3, 0.03), (0.12, 0)]
    f = sail(smooth_outline(o, 3), 0.018, 0.028, 24)
    r = [warp(tube([(0, y * 0.4, 0), (0, y * 0.9 + 0.02, z * 0.6), (0, y, z)], [0.012, 0.009, 0.006]), lambda P: P - np.stack([0.028 * np.sin(P[:, 1] * 24) * np.clip(P[:, 2] * 5, 0, 1), P[:, 0] * 0, P[:, 0] * 0], 1), 0.03) for y, z in ((-0.1, 0.13), (0.0, 0.28), (0.14, 0.34), (0.28, 0.33), (0.4, 0.23))]
    return join(0.003, f, *[zone(x, "#e0a0f0", 0.002) for x in r], ellipsoid((0, 0, 0), (0.035, 0.16, 0.03)))


@fin("Eel Ribbon", "Low continuous fin that undulates along the whole back.", "slime", "#3a6a4a", "eel ribbon low", size=0.8)
def _(s):
    y = np.linspace(-0.45, 0.45, 25)
    o = [(float(a), 0.1 * (1 - (a / 0.47) ** 4) + 0.012 * math.sin(a * 60)) for a in y] + [(0.45, -0.01), (-0.45, -0.01)]
    return join(0.004, sail(o, 0.024, 0.035, 20), ellipsoid((0, 0, 0), (0.05, 0.46, 0.03)))


@fin("Punk Mohawk", "Spiked strip of stiff dyed hair.", "flesh", "#d83a8a", "mohawk hair punk", prefers=("crown",), size=0.6)
def _(s):
    out = [zone(ellipsoid((0, 0, 0), (0.045, 0.23, 0.03)), "#4a3a34", 0.001)]
    rng = np.random.default_rng(s)
    for i in range(9):
        y = -0.19 + 0.047 * i
        h = 0.25 * math.cos((y + 0.02) * 4.2)
        for x in (-0.014, 0.014, 0.0):
            out.append(tube([(x, y, 0), (x * 1.6, y + rng.uniform(-0.012, 0.012), h * 0.55), (0, y + 0.02 + rng.uniform(-0.01, 0.01), h * rng.uniform(0.9, 1.05))], [0.025, 0.02, 0.0075]))
    return join(0.004, *out)


@fin("Cockatoo Crest", "Curling lemon feathers raised in alarm.", "flesh", "#f0d860", "parrot bird feather crest", prefers=("crown",), size=0.5)
def _(s):
    out = [pad(0.045, 0.035, 0.09)]
    for i in range(7):
        L = 0.17 + 0.032 * i
        a = -0.45 + 0.17 * i
        q = leaf([0.008, 0.015, 0.024, 0.026, 0.008], L, 0.02, lean=-1.7)
        out.append(transform(transform(q, rot=(-a, 0, 0)), (0, -0.05 + 0.017 * i, 0), (0, 0.14 * ((i % 3) - 1), 0)))
    return blend(0.004, *out), []


@fin("Cassowary Casque", "Tall keratin helmet, ridged and slightly bent.", "obsidian", "#6a5a4a", "cassowary bird helmet", prefers=("crown",), surf="bone", size=0.4)
def _(s):
    c = sail(smooth_outline([(-0.09, 0), (-0.1, 0.12), (-0.02, 0.24), (0.08, 0.23), (0.13, 0.1), (0.11, 0)], 5), 0.034, 0.006, 14)
    rim = [tube([(0, -0.1 + 0.02 * i, 0.05), (0, -0.075 + 0.02 * i, 0.15), (0, -0.01 + 0.022 * i, 0.235 - 0.006 * i)], [0.022, 0.02, 0.012]) for i in (0, 3, 6, 9)]
    skin = blend(0.02, ellipsoid((0, 0.01, 0.0), (0.066, 0.135, 0.045)), ellipsoid((0, -0.12, 0.01), (0.03, 0.04, 0.025)))
    return join(0.004, blend(0.008, c, *rim), zone(skin, "#2f6fc4"))


@fin("Rooster Comb", "Fleshy red comb with five fat points.", "flesh", "#c8282a", "rooster chicken comb", prefers=("crown",), surf="skin")
def _(s):
    base = [ellipsoid((0, y, 0.03), (0.022, 0.045, 0.04)) for y in (-0.09, -0.04, 0.01, 0.06, 0.11)]
    pt = [tube([(0, y, 0.04), (0, y + 0.012, 0.09 * k + 0.02), (0, y + 0.035, 0.145 * k + 0.02)], [0.027, 0.023, 0.014]) for y, k in ((-0.09, 0.6), (-0.045, 0.9), (0.005, 1.1), (0.055, 1.0), (0.105, 0.75))]
    return blend(0.012, *base, *pt, pad(0.035, 0.03, 0.13)), []


@fin("Neck Frill", "Wide ruff of skin on slender rods, thrown open to scare rivals.", "scales", "#c28a3a", "frilled lizard ruff", prefers=("nape", "collar"), size=0.8, res=200)
def _(s):
    n, o, rods = 15, [], []
    for i in range(n):
        a = -0.5 + (PI + 1.0) * i / (n - 1)
        o.append((0.33 * math.cos(a), 0.33 * math.sin(a)))
        rods.append(((0.05 * math.cos(a), 0.05 * math.sin(a)), (0.345 * math.cos(a), 0.345 * math.sin(a))))
        if i < n - 1:
            a2 = a + (PI + 1.0) / (n - 1) / 2
            o.append((0.295 * math.cos(a2), 0.295 * math.sin(a2)))
    cone = lambda P: P - np.stack([P[:, 0] * 0, P[:, 1] * 0, 0.45 * np.sqrt(P[:, 0] ** 2 + P[:, 1] ** 2)], 1)  # noqa: E731
    disc = warp(stamp(o + [(0, -0.03)], 0, 0.011), cone, 0.17)
    rr = [warp(round_cone((*a, 0), (*b, 0), 0.0135, 0.0085), cone, 0.17) for a, b in rods]
    return join(0.003, disc, *[zone(q, "#8a2a22", 0.001) for q in rr], pad(0.075, 0.04))


@fin("Resonator Crest", "Hollow tube crest sweeping far behind the head.", "scales", "#a05a3a", "hadrosaur dinosaur tube", prefers=("crown",), surf="skin", size=0.7)
def _(s):
    pts = bezier((0, -0.06, 0), (0, 0.0, 0.16), (0, 0.2, 0.27), (0, 0.46, 0.26), n=12)
    return join(0.02, (tube(pts, [0.05, 0.052, 0.052, 0.05, 0.047, 0.044, 0.042, 0.04, 0.038, 0.037, 0.036, 0.034]), [(Shape(lambda P: np.sin(P[:, 1] * 48) * 0.02 + 0.006, v3((-1, -1, 0.07)), v3((1, 1, 1))), "#e0c08a")]), ellipsoid((0, -0.03, 0), (0.06, 0.1, 0.045)), sail([(0.0, 0.02), (0.05, 0.14), (0.25, 0.2), (0.12, 0.02)], 0.026))


@fin("Sea Fan", "Lace of coral branches spread in one plane.", "bone", "#a03a6a", "coral gorgonian lace", size=0.6)
def _(s):
    out = [pad(0.05, 0.035)]
    rng = np.random.default_rng(s)

    def br(p, a, L, r, d):
        e = (0, p[1] + L * math.sin(a), p[2] + L * math.cos(a))
        out.append(round_cone(p, e, r, r * 0.8))
        if d:
            for da in ((-0.42, 0.42) if d % 2 else (-0.5, 0.05, 0.55)):
                br(e, a + da + rng.uniform(-0.08, 0.08), L * 0.8, max(r * 0.76, 0.0075), d - 1)
    br((0, 0, 0), 0.0, 0.1, 0.022, 5)
    return blend(0.004, *out[:170]), []


@fin("Tattered Phantom Fin", "Rotting membrane full of holes hanging off cracked spines.", "slime", "#6a8a86", "ghost undead torn", size=0.7)
def _(s):
    a, p = rays_fin([(float(y) * 0.8, float(y) + 0.1, h) for y, h in zip(np.linspace(-0.26, 0.26, 7), (0.17, 0.29, 0.25, 0.36, 0.3, 0.22, 0.14))], 0.017, 0.008, 0.018, 0.6)
    holes = [cylinder((-0.1, y, z), (0.1, y, z), r) for y, z, r in ((-0.12, 0.09, 0.022), (-0.03, 0.14, 0.028), (0.07, 0.08, 0.017), (0.13, 0.15, 0.024), (0.05, 0.19, 0.016), (0.24, 0.09, 0.017))]
    return carve(a, 0.003, *holes), p


@fin("Rudder Vane", "Riveted metal stabiliser with a hinged flap and warning light.", "metal", "#8a949e", "robot rudder aircraft", size=0.5)
def _(s):
    f = sail([(-0.18, 0), (-0.02, 0.3), (0.08, 0.3), (0.08, 0)], 0.034)
    flap = transform(sail([(0.0, 0.02), (0.0, 0.29), (0.09, 0.27), (0.11, 0.02)], 0.026), (0, 0.095, 0), (0, 0, 0.35))
    hin = [cylinder((0, 0.09, z), (0, 0.09, z + 0.04), 0.021, 0.003) for z in (0.03, 0.13, 0.23)]
    riv = mirror_x(rivets([(0.017, y, z) for y, z in ((-0.13, 0.03), (-0.09, 0.1), (-0.05, 0.18), (-0.01, 0.26), (0.055, 0.27), (0.055, 0.15), (0.055, 0.04))], 0.0085))
    return join(0.0, f, zone(flap, "#c8502a"), union(*hin), riv, box((0, -0.02, 0), (0.05, 0.19, 0.024), round_r=0.008), zone(sphere((0, 0.03, 0.31), 0.02), "#ff4a3a"))


@fin("Seahorse Coronet", "Knobbly little crown of bony plates with a curled fringe.", "bone", "#d8a05a", "seahorse crown sea", prefers=("crown",))
def _(s):
    b = [ellipsoid((0, 0, z), (r, r, 0.02)) for z, r in ((0.0, 0.07), (0.035, 0.05), (0.07, 0.056), (0.105, 0.05))]
    low = [round_cone((x * 0.8, y * 0.8, 0.03), (x * 1.9, y * 1.9, 0.075), 0.016, 0.007) for x, y, _ in ring(8, 0.05)]
    top = [tube([(x * 0.7, y * 0.7, 0.1), (x * 1.25, y * 1.25, 0.16), (x * 1.3, y * 1.3, 0.22), (x * 1.9, y * 1.9, 0.27)], [0.019, 0.015, 0.011, 0.007]) for x, y, _ in ring(6, 0.05, phase=PI / 2)]
    tips = [sphere((x * 1.9, y * 1.9, 0.272), 0.012) for x, y, _ in ring(6, 0.05, phase=PI / 2)]
    return join(0.004, blend(0.007, *b, *low, *top), *[zone(q, "#f4e3b0") for q in tips])


# ============================================================== SPECIAL (23)


@odd("Jellyfish Rider", "Translucent bell pulsing on the back, trailing frilled arms.", "slime", "#a878d8", "jellyfish sea glow", size=0.7)
def _(s):
    bell = carve(clip_plane(ellipsoid((0, 0, 0.2), (0.17, 0.17, 0.15)), (0, 0, 0.17), (0, 0, 1), k=0.01), 0.01, ellipsoid((0, 0, 0.16), (0.14, 0.14, 0.085)))
    rim = [sphere((x, y, 0.172), 0.021) for x, y, _ in ring(18, 0.163)]
    te = [tube(bezier((x, y, 0.18), (x * 1.25, y * 1.25, 0.1), (x * 0.9, y * 0.9 + 0.06, 0.08), (x * 1.35, y * 1.35 + 0.1, 0.012), n=8), taper(0.011, 0.0075, 8)) for x, y, _ in ring(9, 0.15)]
    st = blend(0.01, tube([(0, 0, 0), (0, 0, 0.27)], [0.04, 0.032]), pad(0.07, 0.03))
    return join(0.003, blend(0.006, bell, *rim), *te, zone(st, "#f0c0e0"))


@odd("Fungus Shelf Colony", "Stacked bracket fungi and thin glowing caps.", "flesh", "#b5763a", "mushroom fungus forest", surf="skin", size=0.6)
def _(s):
    sh = [(clip_plane(ellipsoid((x, y, z), (r, r * 0.9, 0.045)), (0, 0, z - 0.012), (0, 0, 1), k=0.006)) for x, y, z, r in ((0, -0.1, 0.03, 0.12), (0.03, 0.02, 0.09, 0.105), (-0.02, 0.1, 0.05, 0.1), (0.0, 0.05, 0.155, 0.07))]
    core = blend(0.02, ellipsoid((0, 0, 0), (0.09, 0.18, 0.06)), ellipsoid((0, 0.04, 0.07), (0.05, 0.06, 0.09)))
    caps = []
    for x, y, h in ((-0.09, -0.1, 0.17), (-0.07, -0.05, 0.24), (0.1, 0.1, 0.18), (0.085, 0.15, 0.13)):
        caps.append(zone(union(tube([(x * 0.7, y, 0), (x, y, h)], [0.0105, 0.0085]), round_cone((x, y, h - 0.005), (x, y, h + 0.022), 0.025, 0.01)), "#7ae0c0"))
    return join(0.002, blend(0.008, *sh, core), *caps)


@odd("Wasp Nest", "Papery nest with open comb cells and a guard hole.", "bone", "#c0a878", "hive wasp honeycomb insect", size=0.5)
def _(s):
    r = 0.15
    body = displace(ellipsoid((0, 0, 0.12), (0.15, 0.15, 0.17)), 0.006, ridge_pattern((0.15, 0.1, 1), 0.032, 2))
    cells = []
    for i in range(-3, 4):
        for j in range(-3, 4):
            x, z = (i + (j % 2) * 0.5) * 0.034, 0.12 + j * 0.0295
            if x * x + (z - 0.12) ** 2 < 0.0085:
                cells.append(cylinder((x, -0.09, z), (x, -0.2, z), 0.0128))
    face = clip_plane(body, (0, -0.105, 0), (0, 1, 0))
    c = union(*cells)
    grubs = zone(union(*[sphere((x, -0.092, z), 0.012) for x, z in ((0.0, 0.12), (0.068, 0.12), (-0.017, 0.0905))]), "#efe6c8")
    return join(0.0, (carve(face, 0.0015, c), [(grow(c, 0.0015), "#8a5a1e")]), grubs, pad(0.1, 0.035))


@odd("Barnacle Cluster", "Volcano-shaped barnacles crusted over old skin.", "bone", "#a8a494", "barnacle sea crust", mirror=True, prefers=(), surf="bone", size=0.4)
def _(s):
    out, holes = [ellipsoid((0, 0, 0), (0.13, 0.11, 0.03))], []
    for x, y, r, h in ((0, 0, 0.05, 0.085), (0.075, 0.02, 0.036, 0.06), (-0.07, 0.03, 0.04, 0.066), (0.02, -0.072, 0.034, 0.052), (-0.05, -0.05, 0.028, 0.042), (0.035, 0.073, 0.03, 0.05), (0.095, -0.045, 0.024, 0.035), (-0.03, 0.08, 0.022, 0.034)):
        q = round_cone((x, y, 0), (x * 1.1, y * 1.1, h), r, r * 0.55)
        out.append(carve(q, 0.003, *[round_cone((x + a, y + b, 0), (x * 1.1 + a * 0.55, y * 1.1 + b * 0.55, h + 0.01), 0.005, 0.004) for a, b, _ in ring(7, r * 1.02)]))
        holes.append(sphere((x * 1.12, y * 1.12, h + r * 0.42), r * 0.47))
    c = union(*holes)
    return carve(blend(0.004, *out), 0.003, c), [(grow(c, 0.002), "#3a2f38")]


@odd("Spider Egg Sac", "Silk-wrapped sac with hatchlings crawling out.", "bone", "#e4dfd0", "spider egg web", size=0.4)
def _(s):
    sac = ellipsoid((0, 0, 0.11), (0.12, 0.12, 0.13))
    silk = []
    rng = np.random.default_rng(s)
    for _i in range(9):
        q = rng.uniform(-1, 1, 3)
        silk.append(transform(torus((0, 0, 0), 0.121, 0.0065), (0, 0, 0.11), T(q * 1.5)))
    anchors = [tube([(x, y, 0.1), (x * 1.5, y * 1.5, 0.03), (x * 2.0, y * 2.0, -0.01)], [0.013, 0.008, 0.011]) for x, y, _ in ring(7, 0.09)]
    sp = []
    for d in ((0.5, -0.7, 0.75), (-0.75, -0.3, 0.7), (0.1, 0.3, 1.1)):
        d = v3(d) / np.linalg.norm(d)
        p = v3((0, 0, 0.11)) + d * v3((0.125, 0.125, 0.137))
        legs = [tube([(0, 0, 0.003), (sx * 0.024, y * 0.8, 0.018), (sx * 0.042, y * 1.4, -0.008)], [0.0062, 0.0055, 0.005]) for sx in (-1, 1) for y in (-0.024, -0.008, 0.008, 0.024)]
        sp.append(mv(zone(union(sphere((0, 0.012, 0.01), 0.017), sphere((0, -0.012, 0.007), 0.0115), *legs), "#241c1c"), T(p), aim(T(d))))
    return join(0.0, blend(0.005, sac, *silk, *anchors), *sp)


@odd("Shrine Candles", "Half-melted candles stuck to the back by their own wax.", "slime", "#e6d6b0", "candle ritual light", size=0.5)
def _(s):
    out, fl = [ellipsoid((0, 0, 0), (0.15, 0.2, 0.035))], []
    for i, (x, y, h, r) in enumerate(((0, -0.12, 0.1, 0.034), (0.06, -0.04, 0.17, 0.036), (-0.055, -0.02, 0.23, 0.04), (0.03, 0.07, 0.13, 0.032), (-0.05, 0.11, 0.09, 0.034), (0.08, 0.13, 0.07, 0.028))):
        out += [cylinder((x, y, 0), (x, y, h), r, 0.009), *[tube([(x + a, y + b, h - 0.01), (x + a * 1.15, y + b * 1.15, h * (0.75 - 0.15 * k))], [0.01, 0.0135]) for k, (a, b, _) in enumerate(ring(4, r * 0.95, phase=i))]]
        fl.append(zone(tube([(x, y, h), (x, y, h + 0.02), (x + 0.005, y, h + 0.04), (x, y, h + 0.068)], [0.008, 0.015, 0.013, 0.006]), FIRE))
    return join(0.0, blend(0.01, *out), *fl)


@odd("Bonsai Sapling", "Gnarled tree rooted in the creature's back.", "bone", "#5a4432", "tree bonsai plant forest", surf="bark", size=0.7)
def _(s):
    tr = tube(bezier((0, 0, 0), (0.09, 0, 0.12), (-0.1, 0.02, 0.2), (0.02, 0.0, 0.33), n=10), taper(0.052, 0.022, 10))
    b = [tube([(-0.02, 0.01, 0.2), (-0.12, 0.0, 0.26)], [0.026, 0.015]), tube([(0.0, 0, 0.27), (0.12, 0.02, 0.31)], [0.022, 0.014]), tube([(-0.01, 0, 0.23), (0.0, 0.11, 0.29)], [0.02, 0.013])]
    roots = [tube([(x * 0.4, y * 0.4, 0.04), (x, y, 0.025), (x * 1.9, y * 1.9, -0.01)], [0.03, 0.02, 0.013]) for x, y, _ in ring(7, 0.075)]
    fo = [displace(ellipsoid(c, r), 0.007, cell_pattern(0.026, s, 0.8)) for c, r in (((0.02, 0, 0.38), (0.11, 0.1, 0.055)), ((-0.15, 0, 0.29), (0.085, 0.075, 0.045)), ((0.15, 0.02, 0.33), (0.075, 0.07, 0.042)), ((0, 0.14, 0.31), (0.08, 0.07, 0.042)))]
    return join(0.002, blend(0.016, tr, *b, *roots), *[zone(f, "#4f8a3a", 0.003) for f in fo])


@odd("Exposed Heart", "Beating heart in a cage of its own ribs.", "flesh", "#a8464a", "heart organ horror", prefers=("chest",), size=0.4)
def _(s):
    h = blend(0.025, ellipsoid((0.02, 0.02, 0.055), (0.05, 0.05, 0.045)), ellipsoid((-0.025, 0.03, 0.055), (0.045, 0.045, 0.04)), ellipsoid((0.008, -0.045, 0.05), (0.04, 0.06, 0.036), (0, 0, 0.25)))
    v = [tube(bezier((0, 0.05, 0.05), (0, 0.11, 0.08), (0.06, 0.12, 0.07), (0.075, 0.11, 0.0), n=7), [0.019] * 7), tube([(-0.025, 0.055, 0.05), (-0.045, 0.1, 0.045), (-0.075, 0.12, 0)], [0.016, 0.014, 0.014])]
    vv = [tube([(0.02, 0.02, 0.1), (0.03, -0.03, 0.093), (0.01, -0.08, 0.075)], [0.0065, 0.006, 0.005]), tube([(-0.02, 0.02, 0.095), (-0.01, -0.03, 0.089), (-0.015, -0.07, 0.075)], [0.0065, 0.006, 0.005])]
    ribs = mirror_x(union(*[tube(bezier((0.115, y, 0), (0.14, y, 0.08), (0.08, y - 0.01, 0.13), (0.02, y - 0.02, 0.118), n=8), taper(0.017, 0.011, 8)) for y in (0.075, 0.015, -0.045)]))
    return join(0.0, ellipsoid((0, 0, 0), (0.13, 0.14, 0.03)), zone(blend(0.006, h, *v), "#b01f2a"), zone(union(*vv), "#4a2a6a"), zone(ribs, "#e2d8c0"))


@odd("Angler Lure", "Long springy rod with a glowing bait bulb.", "slime", "#3a4450", "anglerfish lure light", prefers=("crown", "brow"), size=0.6)
def _(s):
    pts = bezier((0, 0, 0), (0, 0.05, 0.3), (0, -0.2, 0.5), (0, -0.33, 0.28), n=16)
    r = tube(pts, taper(0.027, 0.011, 16))
    e = v3(pts[-1])
    fr = [tube([T(e), T(e + v3((x, y - 0.01, -0.02))), T(e + v3((x * 1.8, y * 1.8, -0.09)))], [0.0095, 0.008, 0.0055]) for x, y, _ in ring(6, 0.033)]
    return join(0.004, blend(0.01, r, pad(0.05, 0.035), *[round_cone(pts[i], T(v3(pts[i]) + v3((0, 0.03, 0.035))), 0.012, 0.006) for i in (2, 4, 6, 8)]), zone(ellipsoid(T(e + v3((0, 0, -0.02))), (0.036, 0.036, 0.042)), "#a0ffe0"), *fr)


@odd("Tombstone", "Leaning mossy headstone with a worn skull relief.", "bone", "#85878a", "grave undead stone", surf="stone", amp=0.25, size=0.5)
def _(s):
    st = transform(polygon_slab([(-0.1, -0.05), (0.1, -0.05), (0.1, 0.18)] + [(0.1 * math.cos(a), 0.18 + 0.1 * math.sin(a)) for a in np.linspace(0.2, PI - 0.2, 9)] + [(-0.1, 0.18)], 0.06, 0.012), rot=(0.08, 0.1, 0))
    sk = transform(blend(0.01, ellipsoid((0, -0.03, 0.19), (0.04, 0.018, 0.038)), box((0, -0.03, 0.153), (0.021, 0.014, 0.016), round_r=0.005)), rot=(0.08, 0.1, 0))
    ho = transform(union(mirror_x(sphere((0.016, -0.05, 0.187), 0.0125)), sphere((0, -0.049, 0.167), 0.006), *[box((0, -0.03, z), (0.055, 0.008, 0.005)) for z in (0.11, 0.09, 0.07)]), rot=(0.08, 0.1, 0))
    mound = ellipsoid((0, 0, 0), (0.15, 0.1, 0.045))
    moss = blend(0.01, *[ellipsoid((x, -0.02, z), (r, 0.03, r * 0.6)) for x, z, r in ((0.075, 0.24, 0.036), (0.1, 0.2, 0.024), (-0.09, 0.05, 0.035))])
    return join(0.0, carve(blend(0.002, st, sk), 0.003, ho), zone(mound, "#5a4634", 0.004), zone(moss, "#6a8a3a", 0.004))


@odd("Wind-up Key", "Big brass key that turns while the creature walks.", "metal", "#c09a3a", "toy clockwork key", size=0.4)
def _(s):
    k = union(cylinder((0, 0, -0.02), (0, 0, 0.17), 0.019, 0.002), torus((0, 0, 0.09), 0.021, 0.008), cylinder((0, 0, -0.03), (0, 0, 0.02), 0.05, 0.004))
    w = mirror_x(carve(ellipsoid((0.066, 0, 0.225), (0.075, 0.017, 0.068), (0, -0.35, 0)), 0.002, cylinder((0.075, -0.1, 0.23), (0.075, 0.1, 0.23), 0.032)))
    return join(0.004, k, w, rivets([(x, y, 0.02) for x, y, _ in ring(4, 0.037)], 0.008))


@odd("Beanie Propeller", "Striped cap topped with a spinning propeller.", "flesh", "#d83a34", "hat propeller funny", prefers=("crown",), size=0.4)
def _(s):
    c = ellipsoid((0, 0, 0), (0.12, 0.12, 0.09))
    seg = Shape(lambda P: np.sin(np.arctan2(P[:, 1], P[:, 0]) * 4) * 0.02, v3((-0.2, -0.2, 0.0)), v3((0.2, 0.2, 0.1)))
    bl = [transform(polygon_slab(smooth_outline([(0, -0.012), (0.09, -0.028), (0.15, -0.015), (0.15, 0.02), (0.08, 0.022), (0, 0.012)], 3), 0.02, 0.006), (0, 0, 0.145), (0.9, 0, a)) for a in (0.3, 0.3 + PI)]
    return join(0.0, (union(c, torus((0, 0, 0.0), 0.118, 0.013)), [(seg, "#f0c83a")]), zone(union(cylinder((0, 0, 0.08), (0, 0, 0.16), 0.0105), sphere((0, 0, 0.165), 0.019)), "#5a5e66"), *[zone(b, "#2f8ad0") for b in bl])


@odd("Twin Jet Thrusters", "Gimballed rocket nozzles with roaring exhaust.", "metal", "#6a7078", "jet rocket robot", size=0.6)
def _(s):
    out = [box((0, 0, 0.02), (0.1, 0.1, 0.045), round_r=0.014)]
    e = mirror_x(union(cylinder((0.085, -0.1, 0.09), (0.085, 0.09, 0.09), 0.056, 0.014), round_cone((0.085, 0.09, 0.09), (0.085, 0.16, 0.09), 0.036, 0.05), sphere((0.085, -0.1, 0.09), 0.05)))
    hol = mirror_x(round_cone((0.085, 0.215, 0.09), (0.085, 0.15, 0.09), 0.05, 0.036))
    fl = mirror_x(tube([(0.085, 0.14, 0.09), (0.085, 0.24, 0.09), (0.085, 0.33, 0.085), (0.085, 0.42, 0.08)], [0.03, 0.036, 0.024, 0.008]))
    bands = mirror_x(union(*[torus((0.085, y, 0.09), 0.056, 0.0075, (PI / 2, 0, 0)) for y in (-0.06, 0.0, 0.06)]))
    return join(0.0, carve(union(*out, e), 0.002, hol), zone(bands, "#d8902a"), zone(fl, FIRE))


@odd("Deck Cannon", "Short iron cannon on a wooden cradle.", "metal", "#3f4248", "cannon pirate weapon", size=0.6)
def _(s):
    b = blend(0.004, cylinder((0, 0.14, 0.11), (0, -0.2, 0.15), 0.055, 0.01), sphere((0, 0.145, 0.11), 0.055), sphere((0, 0.21, 0.1), 0.022), *[transform(torus((0, 0, 0), r, 0.011), p, (PI / 2 - 0.117, 0, 0)) for p, r in (((0, 0.07, 0.118), 0.056), ((0, -0.05, 0.132), 0.055), ((0, -0.19, 0.149), 0.056))])
    bore = cylinder((0, -0.12, 0.14), (0, -0.3, 0.162), 0.033)
    wood = union(mirror_x(polygon_slab([(-0.12, -0.02), (0.15, -0.02), (0.15, 0.05), (0.06, 0.1), (-0.05, 0.12), (-0.12, 0.05)], 0.03, 0.005)))
    wood = mirror_x(transform(polygon_slab([(-0.12, -0.02), (0.15, -0.02), (0.15, 0.05), (0.06, 0.1), (-0.05, 0.12), (-0.12, 0.05)], 0.03, 0.005), (0.072, 0, 0), (0, 0, PI / 2)))
    ax = [cylinder((-0.1, y, 0.02), (0.1, y, 0.02), 0.02) for y in (-0.07, 0.1)]
    wh = [cylinder((sx * 0.09, y, 0.025), (sx * 0.115, y, 0.025), 0.043, 0.005) for sx in (-1, 1) for y in (-0.07, 0.1)]
    return join(0.0, (carve(b, 0.002, bore), [(grow(bore, 0.002), DARK)]), zone(union(wood, *ax, *wh), "#7a5232"), box((0, 0.01, 0.0), (0.08, 0.12, 0.02)))


@odd("Bird Nest", "Twig nest with three speckled eggs.", "bone", "#8a6a48", "nest egg bird twig", prefers=("crown", "spine"), size=0.4)
def _(s):
    rng = np.random.default_rng(s)
    tw = []
    for i in range(46):
        a, r, z = rng.uniform(0, 2 * PI), rng.uniform(0.1, 0.13), rng.uniform(0.0, 0.075)
        c, t = v3((r * math.cos(a), r * math.sin(a), z)), v3((-math.sin(a), math.cos(a), rng.uniform(-0.3, 0.3)))
        q = v3((math.cos(a), math.sin(a), 0)) * 0.03
        tw.append(tube([T(c - t * 0.075 + q * -0.3), T(c), T(c + t * 0.08 + q * 0.4)], [0.0085, 0.009, 0.007]))
    bowl = carve(ellipsoid((0, 0, 0.0), (0.125, 0.125, 0.06)), 0.004, ellipsoid((0, 0, 0.065), (0.09, 0.09, 0.05)))
    eg = [zone(ellipsoid(c, (0.032, 0.032, 0.042), r), k) for c, r, k in (((0.034, 0, 0.055), (0.5, 0.4, 0), "#8ac0d0"), ((-0.03, 0.028, 0.055), (0.4, -0.5, 0), "#a8d0cc"), ((-0.015, -0.04, 0.052), (-0.6, 0.1, 0), "#7ab0c8"))]
    return join(0.0, blend(0.003, bowl, *tw), *eg)


@odd("Skull Heap", "Pile of trophy skulls of different beasts.", "bone", "#d8ccb0", "skull trophy bones", surf="bone", size=0.5)
def _(s):
    def sk(o, r, k, horns=False, beak=False):
        q = blend(0.012, ellipsoid((0, 0.01, 0.0), (0.052, 0.06, 0.05)), ellipsoid((0, -0.045, -0.02), (0.03, 0.04 + 0.03 * beak, 0.024)))
        ho = union(mirror_x(ellipsoid((0.022, -0.05, 0.004), (0.015, 0.02, 0.015))), ellipsoid((0, -0.082 - 0.03 * beak, -0.014), (0.008, 0.012, 0.008)))
        if horns:
            q = blend(0.005, q, mirror_x(tube([(0.035, 0.0, 0.03), (0.08, 0.01, 0.055), (0.085, 0.0, 0.1)], [0.017, 0.014, 0.008])))
        return mv((carve(q, 0.003, ho), [(grow(ho, 0.0015), "#1a1512")]), o, r, k)
    return join(0.0, ellipsoid((0, 0.02, 0), (0.15, 0.13, 0.04)), sk((-0.065, -0.05, 0.05), (0, 0, -0.35), 1.0), sk((0.07, -0.04, 0.055), (0.1, 0.1, 0.45), 1.05, beak=True), sk((0.0, 0.06, 0.055), (0, 0, 2.6), 1.1), sk((0.0, -0.005, 0.135), (-0.1, 0.05, 0.1), 1.15, horns=True))


@odd("Hourglass", "Bound hourglass counting something down.", "metal", "#a8813f", "time sand magic", size=0.4)
def _(s):
    fr = union(cylinder((0, 0, -0.02), (0, 0, 0.022), 0.085, 0.006), cylinder((0, 0, 0.25), (0, 0, 0.275), 0.085, 0.006), *[cylinder((x, y, 0), (x, y, 0.26), 0.0105) for x, y, _ in ring(4, 0.07, phase=PI / 4)], *[torus((x, y, 0.137), 0.012, 0.007) for x, y, _ in ring(4, 0.07, phase=PI / 4)])
    gl = blend(0.02, ellipsoid((0, 0, 0.078), (0.052, 0.052, 0.054)), ellipsoid((0, 0, 0.194), (0.052, 0.052, 0.054)), cylinder((0, 0, 0.1), (0, 0, 0.17), 0.013))
    sand = Shape(lambda P: np.where(P[:, 2] < 0.137, P[:, 2] - 0.075, P[:, 2] - 0.2) + np.sqrt(P[:, 0] ** 2 + P[:, 1] ** 2) * np.where(P[:, 2] < 0.137, 0.5, -0.3), v3((-0.056, -0.056, 0.02)), v3((0.056, 0.056, 0.252)))
    return join(0.0, fr, (gl, [(grow(gl, 0.0015), "#bfe0e4"), (intersect(grow(gl, 0.0015), sand), "#e0a03a")]))


@odd("Joey Pouch", "Soft belly pouch with a tiny passenger peeking out.", "flesh", "#6b4a30", "baby pouch cute kangaroo", prefers=("chest",), surf="fur", size=0.5)
def _(s):
    p = blend(0.02, ellipsoid((0, -0.03, 0.02), (0.13, 0.12, 0.075)), tube([(-0.105, 0.055, 0.02), (0, 0.04, 0.085), (0.105, 0.055, 0.02)], [0.02, 0.022, 0.02]))
    p = carve(p, 0.01, ellipsoid((0, 0.07, 0.04), (0.085, 0.03, 0.035)))
    hd = blend(0.012, ellipsoid((0, 0.095, 0.055), (0.052, 0.048, 0.05)), ellipsoid((0, 0.08, 0.1), (0.028, 0.022, 0.028)), ellipsoid((0, 0.05, 0.03), (0.04, 0.05, 0.035)), mirror_x(tube([(0.03, 0.13, 0.04), (0.05, 0.18, 0.035), (0.052, 0.215, 0.035)], [0.017, 0.018, 0.009])), mirror_x(ellipsoid((0.05, 0.052, 0.08), (0.016, 0.02, 0.014))))
    ey = mirror_x(sphere((0.027, 0.106, 0.093), 0.0115))
    return join(0.003, p, zone(hd, "#e0a860", 0.002), zone(ey, "#17100e"), zone(sphere((0, 0.086, 0.127), 0.0095), "#2a1a18"))


@odd("Hermit Cottage", "Tiny crooked house with a smoking chimney.", "bone", "#d0bfa0", "house home fairy", size=0.6)
def _(s):
    w = box((0, 0, 0.08), (0.085, 0.1, 0.09), round_r=0.006)
    roof = transform(polygon_slab([(-0.125, 0.15), (0, 0.28), (0.125, 0.15), (0.11, 0.135), (0, 0.24), (-0.11, 0.135)], 0.27, 0.004))
    fill = polygon_slab([(-0.085, 0.14), (0, 0.25), (0.085, 0.14)], 0.2)
    roof = displace(roof, 0.004, ridge_pattern((0, 0, 1), 0.028, 4))
    door = transform(polygon_slab(smooth_outline([(-0.026, 0.0), (0.026, 0.0), (0.027, 0.07), (0, 0.1), (-0.027, 0.07)], 3), 0.02), (0.0, -0.1, 0.0))
    win = union(box((0.088, 0.0, 0.1), (0.006, 0.026, 0.026)), box((-0.088, 0.0, 0.1), (0.006, 0.026, 0.026)), cylinder((0, -0.106, 0.18), (0, -0.09, 0.18), 0.017))
    ch = box((0.055, 0.05, 0.26), (0.021, 0.021, 0.055), (0, 0.1, 0))
    sm = blend(0.012, *[sphere((0.06 + 0.012 * i, 0.055 + 0.018 * i, 0.325 + 0.03 * i), 0.018 + 0.005 * i) for i in range(4)])
    return join(0.0, union(w, fill), zone(roof, "#9a3f30", 0.005), zone(door, "#5a3a22"), zone(win, "#ffd060"), zone(ch, "#7a6a62"), zone(sm, "#d8dcde"), zone(ellipsoid((0, 0, 0), (0.15, 0.16, 0.035)), "#5f8a3f"))


@odd("Horseshoe Magnet", "Oversized magnet with scrap stuck to its poles.", "metal", "#c8302c", "magnet robot scrap", size=0.5)
def _(s):
    pts = [(-0.085, 0, 0.27), (-0.085, 0, 0.16)] + [(0.085 * math.cos(a), 0, 0.12 + 0.085 * math.sin(a)) for a in np.linspace(PI, 2 * PI, 11)] + [(0.085, 0, 0.16), (0.085, 0, 0.27)]
    segs = tube(pts, [0.036] * len(pts))
    m = clip_plane(segs, (0, 0, 0.27), (0, 0, -1))
    tips = Shape(lambda P: 0.215 - P[:, 2], v3((-0.13, -0.05, 0.2)), v3((0.13, 0.05, 0.28)))
    sc = union(box((-0.09, 0.0, 0.285), (0.022, 0.012, 0.018), (0.4, 0.5, 0.2)), cylinder((-0.07, 0.02, 0.27), (-0.03, 0.03, 0.31), 0.0085), torus((0.09, 0.0, 0.297), 0.021, 0.009, (1.2, 0.4, 0)), box((0.065, 0.01, 0.28), (0.012, 0.012, 0.026), (0.3, -0.7, 0)))
    return join(0.0, (m, [(tips, "#d8dce0")]), zone(sc, "#8a6a4a"), zone(union(cylinder((0, 0, -0.03), (0, 0, 0.03), 0.06, 0.006)), "#3d4148"))


@odd("Lightning Coil", "Copper coil topped with a torus spitting arcs.", "metal", "#b8703a", "electric lightning robot", size=0.5)
def _(s):
    coil = displace(cylinder((0, 0, 0.03), (0, 0, 0.23), 0.038, 0.004), 0.0045, ridge_pattern((0, 0, 1), 0.0145, 1))
    top = union(torus((0, 0, 0.26), 0.066, 0.027), ellipsoid((0, 0, 0.26), (0.066, 0.066, 0.016)))
    rng = np.random.default_rng(s)
    arcs = []
    for a in (0.4, 2.2, 3.7, 5.2):
        p = [v3((0.09 * math.cos(a), 0.09 * math.sin(a), 0.265))]
        for _i in range(5):
            p.append(p[-1] + v3((0.024 * math.cos(a) + rng.uniform(-0.02, 0.02), 0.024 * math.sin(a) + rng.uniform(-0.02, 0.02), rng.uniform(-0.012, 0.035))))
        arcs.append(zone(tube([T(q) for q in p], taper(0.01, 0.0065, 6)), "#a8e0ff"))
    base = union(cylinder((0, 0, -0.03), (0, 0, 0.035), 0.085, 0.006), torus((0, 0, 0.05), 0.065, 0.009))
    return join(0.0, coil, zone(top, "#c8ccd2"), zone(base, "#3d4148"), *arcs)


@odd("Spore Stalks", "Parasitic stalks bursting through cracked skin.", "flesh", "#8a4a3a", "parasite fungus horror", surf="rot", size=0.6)
def _(s):
    out = [ellipsoid((0, 0, 0), (0.12, 0.15, 0.04))]
    st = []
    for i in range(8):
        a = i * 2.4
        x, y = 0.075 * math.cos(a) * (i / 8 + 0.3), 0.09 * math.sin(a) * (i / 8 + 0.3)
        L = 0.17 + 0.05 * ((i * 3) % 4)
        p = bezier((x, y, 0), (x * 1.4, y * 1.4, L * 0.5), (x * 2.4, y * 2.4, L * 0.7), (x * 2.3, y * 2.3, L), n=7)
        out.append(torus((x, y, 0.03), 0.021, 0.009))
        st.append(zone(tube(p, taper(0.013, 0.009, 7)), "#d8b88a"))
        st.append(zone(displace(ellipsoid(T(v3(p[-1]) + v3((0, 0, 0.015))), (0.019, 0.019, 0.033)), 0.003, cell_pattern(0.012, s + i)), "#e07a2a", 0.004))
    return join(0.002, blend(0.008, *out), *st)


@odd("Smoking Volcano", "Miniature crater with lava running down its flanks.", "bone", "#4a4040", "lava volcano fire", surf="stone", amp=0.4, size=0.5)
def _(s):
    c = round_cone((0, 0, -0.02), (0, 0, 0.17), 0.15, 0.06)
    hole = ellipsoid((0, 0, 0.23), (0.05, 0.05, 0.045))
    lv = []
    for a, L in ((0.4, 0.9), (1.9, 0.6), (3.3, 1.0), (4.7, 0.75), (5.6, 0.5)):
        p = []
        for t in np.linspace(0, L, 7):
            r = 0.047 + 0.1 * t + 0.012
            q = a + 0.18 * math.sin(t * 9)
            p.append((r * math.cos(q), r * math.sin(q), 0.215 - 0.19 * t))
        lv.append(tube(p, [0.016, 0.015, 0.014, 0.0135, 0.0135, 0.015, 0.019]))
    pool = ellipsoid((0, 0, 0.2), (0.047, 0.047, 0.012))
    return join(0.0, carve(c, 0.006, hole), zone(union(pool, *lv), "#ff6a1f"))


# ================================================================ TAILS (5)

tailp = reg("TAIL", prefers=("tail",), mirror=False, size=1.0, cut=None)
TAILC = ((0, 0, 0), (0, 0.4, -0.1), (0, 0.8, -0.3), (0, 1.0, 0.1))


@tailp("Lion Tuft Tail", "Slim whip tail with a dark bushy tuft.", "flesh", "#b88f55", "lion cat tuft", surf="fur")
def _(s):
    p = bezier(*TAILC, n=16)
    e, d = v3(p[-1]), v3(p[-1]) - v3(p[-2])
    d = d / np.linalg.norm(d)
    rng = np.random.default_rng(s)
    tf = blend(0.015, *[tube([T(e - d * 0.05), T(e + d * 0.05 + v3(rng.uniform(-0.06, 0.06, 3))), T(e + d * rng.uniform(0.17, 0.26) + v3(rng.uniform(-0.055, 0.055, 3)))], [0.03, 0.036, 0.011]) for _i in range(13)])
    return join(0.015, tube(p, taper(0.07, 0.028, 16)), zone(tf, "#4a2f1e", 0.004))


@tailp("Rattlesnake Tail", "Scaled tail raised high, ending in a stacked rattle.", "scales", "#9a8258", "snake rattle desert", surf="scales")
def _(s):
    p = bezier((0, 0, 0), (0, 0.5, -0.25), (0, 0.85, -0.05), (0, 0.72, 0.4), n=18)
    e, d = v3(p[-1]), v3(p[-1]) - v3(p[-2])
    d = d / np.linalg.norm(d)
    rt = union(*[transform(ellipsoid((0, 0, 0), (0.05 - 0.0035 * i, 0.034 - 0.0015 * i, 0.025)), T(e + d * (0.01 + 0.036 * i)), aim(T(d))) for i in range(9)])
    return join(0.004, tube(p, taper(0.115, 0.042, 18)), zone(rt, "#e0d0a0"))


@tailp("Peacock Fan", "Raised fan of long plumes, an eye on every feather.", "flesh", "#2a6a5a", "peacock bird feather fan", size=1.2, res=210)
def _(s):
    out = [blend(0.02, ellipsoid((0, 0.07, 0.02), (0.1, 0.13, 0.09)), ellipsoid((0, 0.0, 0), (0.08, 0.06, 0.08)))]
    for row, (n, L, y, z0) in enumerate(((11, 0.78, 0.14, 0.05), (10, 0.56, 0.1, 0.06))):
        for i in range(n):
            a = (i / (n - 1) - 0.5) * 2.5
            ex, ez = math.sin(a) * L, math.cos(a) * L + z0
            tilt = y + 0.18 * L
            fe = transform(polygon_slab(smooth_outline([(-0.012, 0.12), (0.012, 0.12), (0.035, L * 0.6), (0.072, L * 0.9), (0.04, L * 1.05), (0, L * 1.09), (-0.04, L * 1.05), (-0.072, L * 0.9), (-0.035, L * 0.6)], 3), 0.024, 0.006), (0, y, z0), (-0.22, a, 0))
            q = lambda zz, r: transform(ellipsoid((0, 0, zz), (r, 0.03, r * 1.2)), (0, y, z0), (-0.22, a, 0))  # noqa: E731
            shaft = transform(round_cone((0, 0, 0), (0, 0, L * 0.95), 0.017, 0.011), (0, y, z0), (-0.22, a, 0))
            out.append((union(fe, shaft), [(q(L * 0.92, 0.05), "#d8a83a"), (q(L * 0.92, 0.037), "#2fa0b8"), (q(L * 0.905, 0.021), "#241a5a")]))
    return join(0.0, *out)


@tailp("Fox Brush", "Thick fluffy brush with a white tip.", "flesh", "#c8662a", "fox fluffy cute", surf="fur", amp=1.6)
def _(s):
    p = bezier((0, 0, 0), (0, 0.35, -0.2), (0, 0.75, -0.12), (0, 0.95, 0.25), n=12)
    r = [0.05, 0.07, 0.1, 0.13, 0.15, 0.16, 0.16, 0.15, 0.13, 0.1, 0.06, 0.02]
    f = blend(0.03, *[round_cone(p[i], p[i + 1], r[i], r[i + 1]) for i in range(11)])
    tip = Shape(lambda P: 0.06 - P[:, 2] + 0.016 * np.sin(np.arctan2(P[:, 0], P[:, 1] - 0.9) * 9), v3((-0.3, 0.6, -0.05)), v3((0.3, 1.3, 0.5)))
    return f, [(tip, "#f2ead8")]


@tailp("Beaver Paddle", "Flat leathery paddle cross-hatched with scales.", "scales", "#4a3a30", "beaver paddle flat water")
def _(s):
    o = smooth_outline([(-0.06, 0.0), (-0.08, 0.2), (-0.19, 0.45), (-0.2, 0.7), (-0.1, 0.92), (0.1, 0.92), (0.2, 0.7), (0.19, 0.45), (0.08, 0.2), (0.06, 0.0)], 4)
    pd = transform(polygon_slab(o, 0.07, 0.03), rot=(-PI / 2, 0, 0))
    hatch = lambda P: np.maximum(-np.abs(np.sin((P[:, 0] + P[:, 1]) * 55)), -np.abs(np.sin((P[:, 0] - P[:, 1]) * 55))) * 0.0 + np.minimum(np.abs(np.sin((P[:, 0] + P[:, 1]) * 50)), np.abs(np.sin((P[:, 0] - P[:, 1]) * 50))) * 2 - 1  # noqa: E731
    return blend(0.04, displace(pd, 0.007, hatch, mask=lambda P: np.clip((P[:, 1] - 0.22) * 8, 0, 1)), tube([(0, 0, 0), (0, 0.2, 0)], [0.1, 0.06])), []


# ================================================================= ARMS (5)

armp = reg("ARM", size=0.9, cut=None)
ARM3 = [((0, 0, 0), 0.11), ((0, 0.05, -0.42), 0.08), ((0, -0.05, -0.78), 0.06)]


@armp("Branchwood Arm", "Twisted trunk of an arm with twig fingers and a hollow knot.", "bone", "#6a5038", "tree wood forest", surf="bark", amp=1.2)
def _(s):
    st = [tube([(0.045 * math.cos(a), 0.045 * math.sin(a), 0), (0.05 * math.cos(a + 1.3), 0.05 * math.sin(a + 1.3) + 0.05, -0.4), (0.03 * math.cos(a + 2.6), 0.03 * math.sin(a + 2.6) - 0.04, -0.78)], [0.062, 0.05, 0.036]) for a in (0, 2.1, 4.2)]
    fg = [tube([(x * 0.6, -0.04, -0.76), (x * 1.7, -0.07, -0.9), (x * 1.9 + 0.01, -0.12, -1.02), (x * 2.2, -0.17, -1.08)], [0.03, 0.021, 0.016, 0.0105]) for x in (-0.06, -0.02, 0.025, 0.06)]
    fg += [tube([(0.02, -0.07, -0.74), (0.11, -0.13, -0.82), (0.09, -0.18, -0.9)], [0.025, 0.018, 0.011]), tube([(0.05, 0.05, -0.36), (0.14, 0.09, -0.31), (0.17, 0.1, -0.22)], [0.028, 0.017, 0.01])]
    knot = ellipsoid((0.02, -0.06, -0.2), (0.032, 0.05, 0.045))
    lv = [mv(zone(leaf([0.008, 0.035, 0.036, 0.018, 0.004], 0.12, 0.02, cup=4), "#5f9a3a"), p, r) for p, r in (((0.17, 0.1, -0.23), (0.4, 0.5, 0)), ((0.15, 0.09, -0.3), (1.0, 0.9, 0)), ((0, 0.08, -0.02), (-0.7, 0, 0.4)))]
    return join(0.0, (carve(blend(0.02, *st, *fg, torus((0.02, -0.075, -0.2), 0.04, 0.014, (PI / 2, 0, 0))), 0.005, knot), [(grow(knot, 0.002), "#1f150e")]), *lv)


@armp("Cannon Arm", "Upper arm fused to a heavy ringed blaster barrel.", "metal", "#5a6068", "cannon robot blaster")
def _(s):
    up = union(sphere((0, 0, 0), 0.12), cylinder((0, 0.01, -0.05), (0, 0.04, -0.34), 0.07, 0.01), sphere((0, 0.04, -0.38), 0.085))
    bar = union(cylinder((0, 0.04, -0.42), (0, 0.0, -0.98), 0.115, 0.014), *[transform(torus((0, 0, 0), 0.113, 0.018), (0, 0.04 - 0.07 * t, -0.42 - 0.56 * t), (0.07, 0, 0)) for t in (0.08, 0.92)])
    bore = cylinder((0, 0.01, -0.86), (0, -0.01, -1.1), 0.08)
    cells = mirror_x(union(*[box((0.112, 0.03 - 0.02 * i, -0.56 - 0.1 * i), (0.014, 0.035, 0.03), round_r=0.006) for i in range(3)]))
    core = sphere((0, 0.01, -0.87), 0.05)
    return join(0.0, (carve(union(up, bar), 0.002, bore), [(grow(bore, 0.002), "#1a1d22")]), zone(union(cells, core), "#5ad0ff"))


@armp("Pirate Hook Arm", "Sleeved forearm capped with brass and a steel hook.", "flesh", "#a87860", "pirate hook", surf="skin")
def _(s):
    a, _i = organic_limb(dict(joints=ARM3), s)
    slv = displace(round_cone((0, 0.01, -0.05), (0, 0.05, -0.42), 0.125, 0.105), 0.006, wave_noise(3, 22, 2))
    cuff = transform(torus((0, 0, 0), 0.1, 0.025), (0, 0.05, -0.42), (0.1, 0, 0))
    cap = union(cylinder((0, -0.035, -0.72), (0, -0.055, -0.83), 0.075, 0.012), transform(torus((0, 0, 0), 0.074, 0.011), (0, -0.036, -0.73), (0.18, 0, 0)))
    hk = tube([(0, -0.055, -0.82), (0, -0.05, -0.92)] + [(0, -0.115 + 0.07 * math.cos(t), -0.94 + 0.075 * math.sin(t)) for t in np.linspace(0, -3.9, 13)], [0.024] * 10 + [0.021, 0.018, 0.015, 0.012, 0.008])
    return join(0.0, a, zone(union(slv, cuff), "#2f3a5a", 0.003), zone(cap, BRASS), zone(hk, "#c4cad2"))


@armp("Mole Digger Arm", "Short massive arm with a shovel hand of thick claws.", "flesh", "#4f453e", "mole digger claw", surf="fur")
def _(s):
    a = blend(0.04, ellipsoid((0, 0, -0.04), (0.14, 0.14, 0.17)), ellipsoid((0.05, 0, -0.26), (0.12, 0.11, 0.18)), ellipsoid((0.09, -0.02, -0.48), (0.17, 0.065, 0.15)))
    cl = [tube([(0.09 + x, -0.04, -0.55 + abs(x) * 0.35), (0.09 + x * 1.45, -0.06, -0.69 + abs(x) * 0.3), (0.09 + x * 1.55, -0.1, -0.82 + abs(x) * 0.4)], [0.037, 0.034, 0.012]) for x in (-0.13, -0.065, 0.0, 0.065, 0.13)]
    palm = ellipsoid((0.09, -0.075, -0.48), (0.12, 0.03, 0.1))
    return join(0.014, a, zone(palm, "#c8908a", 0.003), *[zone(c, "#e6dcc4", 0.002) for c in cl])


@armp("Penguin Flipper", "Stiff paddle flipper with a pale underside.", "flesh", "#2a3440", "penguin flipper cute sea")
def _(s):
    o = smooth_outline([(-0.09, 0.04), (0.08, 0.05), (0.14, -0.25), (0.12, -0.6), (0.02, -0.88), (-0.06, -0.8), (-0.12, -0.45)], 5)
    f = warp(polygon_slab(o, 0.075, 0.034), lambda P: np.stack([P[:, 0], P[:, 1] - 0.12 * P[:, 2] ** 2 + 0.0, P[:, 2]], 1), 0.12)
    f = transform(f, rot=(0, 0, PI / 2))
    side = Shape(lambda P: P[:, 0] + 0.12 * P[:, 2] ** 2 + 0.012, v3((-0.3, -0.12, -0.8)), v3((0.3, 0.11, -0.06)))
    return blend(0.03, f, sphere((0, 0, 0), 0.1)), [(side, "#e8e4da")]


# ================================================================= LEGS (5)

legp = reg("LEG", size=0.9, cut=None)


@legp("Frog Leg", "Folded springing leg with a long webbed foot.", "slime", "#5f8f3a", "frog jump webbed", surf="skin")
def _(s):
    th = blend(0.03, tube([(0, 0, 0), (0.1, -0.32, -0.2)], [0.125, 0.085]), tube([(0.1, -0.32, -0.2), (0.12, 0.2, -0.52)], [0.075, 0.05]), tube([(0.12, 0.2, -0.52), (0.12, 0.05, -0.86)], [0.05, 0.04]))
    toes = [(-0.02, -0.33), (0.07, -0.42), (0.17, -0.42), (0.26, -0.33)]
    t = [blend(0.01, tube([(0.12, 0.04, -0.86), (x, y, -0.885)], [0.034, 0.018]), sphere((x, y, -0.885), 0.03)) for x, y in toes]
    web = transform(stamp([(0.1, 0.04), (0.14, 0.04), (0.25, -0.3), (0.21, -0.29), (0.17, -0.38), (0.12, -0.32), (0.07, -0.38), (0.03, -0.28), (-0.01, -0.3)], 0, 0.011), (0, 0, -0.885))
    return join(0.006, blend(0.02, th, *t), zone(web, "#a8b84a", 0.001))


@legp("Elephant Leg", "Pillar of wrinkled hide on a round toenailed foot.", "flesh", "#7d756f", "elephant pillar heavy", surf="skin", amp=1.5)
def _(s):
    p = blend(0.03, tube([(0, 0, 0), (0, -0.03, -0.4), (0, 0, -0.78)], [0.185, 0.145, 0.135]), cylinder((0, -0.01, -0.76), (0, -0.01, -0.92), 0.165, 0.04))
    fo = [transform(torus((0, 0, 0), r, 0.011), (0, y, z), (0.12, 0, 0)) for y, z, r in ((-0.03, -0.38, 0.143), (-0.02, -0.45, 0.14), (-0.01, -0.62, 0.136), (0, -0.7, 0.135))]
    n = [zone(ellipsoid((0.16 * math.sin(a), -0.01 - 0.16 * math.cos(a), -0.88), (0.033, 0.024, 0.036), (0, 0, a)), "#e0d4bc") for a in (-0.95, -0.32, 0.32, 0.95)]
    return join(0.004, blend(0.01, p, *fo), *n)


@legp("Wooden Peg Leg", "Stump strapped into a turned wooden peg.", "flesh", "#a87860", "pirate peg wood", surf="skin")
def _(s):
    th = blend(0.03, tube([(0, 0, 0), (0, -0.05, -0.36)], [0.14, 0.1]), sphere((0, -0.05, -0.38), 0.1))
    peg = blend(0.006, round_cone((0, -0.05, -0.4), (0, -0.03, -0.88), 0.09, 0.036), cylinder((0, -0.05, -0.33), (0, -0.05, -0.43), 0.118, 0.012), *[torus((0, -0.04, z), r, 0.016) for z, r in ((-0.52, 0.074), (-0.56, 0.07), (-0.72, 0.05))], cylinder((0, -0.03, -0.86), (0, -0.03, -0.92), 0.05, 0.008))
    st = union(torus((0, -0.05, -0.36), 0.117, 0.013), mirror_x(tube([(0.115, -0.05, -0.37), (0.132, -0.03, -0.2), (0.128, 0.0, -0.1)], [0.016] * 3)), torus((0, -0.02, -0.14), 0.126, 0.014))
    bk = box((0, -0.156, -0.14), (0.024, 0.011, 0.02), round_r=0.004)
    return join(0.0, th, zone(peg, "#8a5f38"), zone(st, "#3a2418"), zone(bk, GOLD))


@legp("Spring Leg", "Coiled spring between a socket and a rubber stomper.", "metal", "#9aa0a8", "spring robot bounce")
def _(s):
    co = tube([(0.085 * math.cos(t * 6 * 2 * PI), 0.085 * math.sin(t * 6 * 2 * PI), -0.14 - 0.58 * t) for t in np.linspace(0, 1, 110)], [0.02] * 110)
    top = union(sphere((0, 0, 0), 0.12), cylinder((0, 0, -0.08), (0, 0, -0.16), 0.115, 0.01))
    rod = cylinder((0, 0, -0.1), (0, 0, -0.78), 0.032)
    ft = union(cylinder((0, 0, -0.71), (0, 0, -0.8), 0.12, 0.012))
    sole = cylinder((0, -0.02, -0.79), (0, -0.02, -0.91), 0.15, 0.03)
    return join(0.0, union(co, rod, ft), zone(top, "#c8502a"), zone(sole, "#23262a"))


@legp("Wheel Leg", "Sprung strut carrying a chunky treaded wheel.", "metal", "#6a7078", "wheel robot vehicle")
def _(s):
    st = union(sphere((0, 0, 0), 0.11), cylinder((0, 0, -0.04), (0.0, 0.0, -0.42), 0.05, 0.006), cylinder((0, 0, -0.25), (0, 0, -0.44), 0.07, 0.01))
    fk = mirror_x(union(tube([(0.02, 0, -0.42), (0.095, 0, -0.48)], [0.036, 0.034]), box((0.1, 0, -0.57), (0.017, 0.036, 0.12), round_r=0.008), cylinder((0.08, 0, -0.67), (0.13, 0, -0.67), 0.034, 0.005)))
    c = (0, 0, -0.67)
    ty = union(torus(c, 0.185, 0.066, (0, PI / 2, 0)), *[transform(box((0, 0, 0.247), (0.056, 0.019, 0.016), round_r=0.005), c, (a, 0, 0)) for a in np.linspace(0, 2 * PI, 18, endpoint=False)])
    hub = union(cylinder((-0.03, 0, -0.67), (0.03, 0, -0.67), 0.135, 0.006), cylinder((-0.09, 0, -0.67), (0.09, 0, -0.67), 0.022))
    hub = carve(hub, 0.002, *[cylinder((-0.1, 0.085 * math.cos(a), -0.67 + 0.085 * math.sin(a)), (0.1, 0.085 * math.cos(a), -0.67 + 0.085 * math.sin(a)), 0.024) for a in np.linspace(0, 2 * PI, 5, endpoint=False)])
    return join(0.0, st, fk, hub, zone(ty, "#1f2124"))


# ========================================================== ACCESSORIES (5)

accp = reg("ACCESSORY", prefers=("hand",), mirror=False, size=0.8, cut=None)


@accp("Storm Lantern", "Hand lantern with a wire cage and a warm flame.", "metal", "#4a4a48", "lantern light")
def _(s):
    h = tube([(0.09 * math.cos(a), 0, -0.1 + 0.11 * math.sin(a)) for a in np.linspace(0, PI, 11)], [0.011] * 11)
    c = union(cylinder((0, 0, -0.17), (0, 0, -0.115), 0.075, 0.012), round_cone((0, 0, -0.11), (0, 0, -0.07), 0.05, 0.03), cylinder((0, 0, -0.42), (0, 0, -0.36), 0.095, 0.01), mirror_x(tube([(0.09, 0, -0.1), (0.105, 0, -0.26), (0.09, 0, -0.39)], [0.012] * 3)), *[tube([(x * 0.85, y * 0.85, -0.165), (x * 1.12, y * 1.12, -0.27), (x, y, -0.37)], [0.0085] * 3) for x, y, _ in ring(6, 0.078, phase=0.5)])
    fl = tube([(0, 0, -0.37), (0, 0, -0.31), (0.008, 0, -0.27), (0, 0, -0.2)], [0.022, 0.034, 0.026, 0.01])
    return join(0.0, c, h, zone(fl, "#ffb83a"))


@accp("Reaper Scythe", "Crooked haft with a long crescent blade.", "metal", "#a8aeb6", "scythe reaper weapon", size=1.2, res=210)
def _(s):
    sh = tube([(0, 0, -0.55), (0.03, 0, -0.2), (-0.02, 0, 0.2), (0.0, 0, 0.62)], [0.022, 0.024, 0.023, 0.024])
    gr = [round_cone((0.01, 0, 0.12), (-0.09, 0, 0.14), 0.016, 0.014)]
    bl = polygon_slab(smooth_outline([(-0.03, 0.56), (0.04, 0.66), (0.24, 0.66), (0.44, 0.52), (0.55, 0.3), (0.42, 0.45), (0.24, 0.55), (0.06, 0.56)], 5), 0.026, 0.005)
    col = union(cylinder((0, 0, 0.54), (0, 0, 0.67), 0.036, 0.006), torus((0, 0, 0.54), 0.033, 0.01))
    wrap = union(*[torus((0.0, 0, z), 0.0235, 0.0075) for z in np.linspace(-0.05, 0.06, 7)])
    return join(0.0, bl, zone(union(sh, *gr), "#4a3626"), zone(wrap, "#7a2a26"), zone(col, "#3a3c42"))


@accp("Chained Flail", "Spiked iron ball on a swinging chain.", "metal", "#5f636a", "flail mace chain weapon", size=0.9)
def _(s):
    h = union(cylinder((0, 0, -0.2), (0, 0, 0.24), 0.024, 0.006))
    links = []
    p = bezier((0, 0, 0.25), (0, -0.03, 0.4), (0, -0.25, 0.42), (0, -0.3, 0.2), n=9)
    for i in range(8):
        a, b = p[i], p[i + 1]
        m, d = lerp(a, b, 0.5), v3(b) - v3(a)
        L = float(np.linalg.norm(d))
        rg = Shape(lambda P, L=L: np.sqrt((np.sqrt(np.maximum(np.abs(P[:, 2]) - L * 0.32, 0) ** 2 + P[:, 0] ** 2) - 0.018) ** 2 + P[:, 1] ** 2) - 0.0085, v3((-0.03, -0.01, -L * 0.8)), v3((0.03, 0.01, L * 0.8)))
        links.append(transform(transform(rg, rot=(0, 0, (i % 2) * PI / 2)), m, aim(T(d))))
    c = v3((0, -0.305, 0.09))
    g = PI * (3 - math.sqrt(5))
    sp = []
    for i in range(16):
        z = 1 - (i + 0.5) / 8
        q = math.sqrt(1 - z * z)
        d = v3((q * math.cos(i * g), q * math.sin(i * g), z))
        sp.append(round_cone(T(c + d * 0.075), T(c + d * 0.155), 0.026, 0.009))
    return join(0.0, union(sphere(T(c), 0.095), *sp, torus((0, -0.303, 0.19), 0.017, 0.009, (0, PI / 2, 0))), union(*links), zone(h, "#5a3a26"), union(cylinder((0, 0, 0.21), (0, 0, 0.255), 0.034, 0.006), sphere((0, 0, -0.21), 0.036)))


@accp("Sea King Trident", "Three barbed prongs on a coral-wrapped shaft.", "metal", "#c8a448", "trident sea spear weapon", size=1.3, res=210)
def _(s):
    sh = cylinder((0, 0, -0.6), (0, 0, 0.5), 0.022, 0.006)
    pr = [round_cone((0, 0, 0.5), (0, 0, 0.86), 0.021, 0.009), mirror_x(tube(bezier((0.0, 0, 0.5), (0.15, 0, 0.48), (0.13, 0, 0.62), (0.13, 0, 0.8), n=9), [0.024, 0.024, 0.023, 0.022, 0.021, 0.019, 0.017, 0.014, 0.009]))]
    ba = union(*[transform(polygon_slab([(-0.036, 0.0), (0.0, 0.1), (0.036, 0.0), (0, 0.022)], 0.022, 0.004), (x, 0, z)) for x, z in ((0, 0.78), (0.13, 0.72), (-0.13, 0.72))])
    co = tube([(0.03 * math.cos(t * 14), 0.03 * math.sin(t * 14), -0.35 + 0.8 * t) for t in np.linspace(0, 1, 50)], [0.012] * 50)
    nub = [round_cone((0.03 * math.cos(t * 14), 0.03 * math.sin(t * 14), -0.35 + 0.8 * t), (0.062 * math.cos(t * 14), 0.062 * math.sin(t * 14), -0.33 + 0.8 * t), 0.011, 0.0085) for t in np.linspace(0.05, 0.95, 12)]
    return join(0.0, union(sh, *pr, ba, sphere((0, 0, 0.5), 0.045), sphere((0, 0, -0.61), 0.034)), zone(union(co, *nub), "#c8504a"), zone(sphere((0, -0.035, 0.5), 0.026), "#3ab0d0"))


@accp("Grimoire", "Open spellbook with a watching eye on its page.", "flesh", "#5a2a3a", "book magic spell", size=0.6)
def _(s):
    cov = mirror_x(transform(box((0.125, 0, 0), (0.135, 0.175, 0.012), round_r=0.006), rot=(0, -0.22, 0)))
    pg = mirror_x(transform(displace(ellipsoid((0.112, 0, 0.018), (0.125, 0.4, 0.034)), 0.0, wave_noise(1, 5)), rot=(0, -0.22, 0)))
    pg = intersect(pg, box((0, 0, 0.05), (0.25, 0.16, 0.1)))
    rn = mirror_x(union(*[transform(box((0.115, y, 0.052), (0.075 - 0.02 * (i % 2), 0.006, 0.005)), rot=(0, -0.22, 0)) for i, y in enumerate(np.linspace(-0.11, 0.11, 6))]))
    e = mv(join(0.002, ball(0.036, "#c02a8a", "slit", 0.75, 0.45), lids(0.036, 0.6, 0.6, 0.15)), (0.11, 0.0, 0.078), (0, -0.2, 0))
    cor = mirror_x(union(*[transform(box((0.245, y, 0.003), (0.022, 0.022, 0.017), round_r=0.005), rot=(0, -0.22, 0)) for y in (-0.158, 0.158)]))
    sp = cylinder((0, -0.175, -0.006), (0, 0.175, -0.006), 0.021, 0.004)
    rb = tube([(0.0, -0.16, 0.03), (0.01, -0.22, 0.02), (0.005, -0.28, -0.03)], [0.0085, 0.0085, 0.0085])
    return join(0.0, union(cov, sp), zone(pg, "#e8dcba", 0.001), zone(rn, "#4a3a34", 0.001), e, zone(cor, GOLD), zone(rb, "#c0302a"))
