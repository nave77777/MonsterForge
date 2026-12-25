"""v0.3 catalog, part 1: 45 eyes and 26 mouths. Every entry has its own structure."""
from organs import *  # noqa: F401,F403
from organs import PI, np, math
from kit import lerp

H = []  # picked up by catalog.py
_n = {}
START = {"SPECIAL": 36, "TAIL": 21, "ARM": 21, "LEG": 26, "ACCESSORY": 31}
WEB = {"EYES": "eyes", "MOUTH": "mouth", "HORN": "horns", "SPIKE": "spikes", "EAR": "ears", "NOSE": "nose", "FIN": "fins",
       "SPECIAL": "special", "TAIL": "tail", "ARM": "arms", "LEG": "legs", "ACCESSORY": "accessories"}


def part(cat, name, desc, material, color, tags="", mirror=True, surf=None, size=0.3, prefers=(), cut=-0.03, amp=1.0, out=H, res=180):
    """Decorator: register a builder function."""

    def deco(fn):
        n = _n[cat] = _n.get(cat, START.get(cat, 1) - 1) + 1

        def build(seed=2000 + sum(map(ord, cat)) * 7 + n):
            shape, paints = fn(seed)
            if surf:
                mask = keep_off(*[q for q, _ in paints]) if paints else None
                shape = surface(shape, surf, size, seed, mask=mask, amp_mul=amp)
            if cut is not None:
                shape = above(shape, cut)
            return shape, {"attach": "Base at origin, grows along +Z", "paint": paints}

        out.append(dict(id=f"MF_{cat}_{n:03d}", name=name, desc=desc, sub=WEB[cat], material=material, color=color,
                        web_category=WEB[cat], tags=tags.split(), mirrorable=mirror, prefers=list(prefers),
                        min_voxel=0.0018, res=res, build=build))
        return fn

    return deco


def eye(name, desc, material, color, tags="", **kw):
    return part("EYES", name, desc, material, color, "eye " + tags, **kw)


def mouth(name, desc, material, color, tags="", **kw):
    kw.setdefault("mirror", False)
    return part("MOUTH", name, desc, material, color, "mouth " + tags, prefers=("mouth",), **kw)


R = 0.06

# ================================================================= EYES (45)


@eye("Dragon Slit Eye", "Amber slit-pupil eye under a jutting, horned scale brow.", "scales", "#56683a", "dragon reptile slit", surf="fine_scales")
def _(s):
    brow = [horn((x, 0.055, 0.045), (x * 4, 0.7, 0.8), 0.05 - abs(x) * 0.3, 0.016, rings=False) for x in (-0.05, -0.017, 0.017, 0.05)]
    return eye_on_pad(ball(R, "#e39a1f", "slit", 0.8, 0.4, "#c9c08a"), lids(R, 0.42, 0.5, 0.2), extra=[tube([(-0.075, 0.03, 0.03), (0, 0.062, 0.065), (0.075, 0.035, 0.03)], [0.016, 0.022, 0.014]), *brow])


@eye("Cat Eye", "Almond lids with drawn-out corners around a green slit eye.", "flesh", "#6b5a4a", "cat feline slit")
def _(s):
    corners = [tube([(0.04, 0.005, 0.045), (0.085, 0.025, 0.02), (0.115, 0.045, 0.0)], [0.016, 0.012, 0.008]), tube([(-0.045, -0.008, 0.04), (-0.085, -0.03, 0.005)], [0.014, 0.008])]
    return eye_on_pad(ball(R, "#7cc142", "slit", 0.88, 0.45), lids(R, 0.5, 0.42, 0.13, roll=0.18), extra=corners)


@eye("Goat Eye", "Unsettling yellow eye with a horizontal bar pupil.", "flesh", "#8a7e6a", "goat demon bar")
def _(s):
    return eye_on_pad(ball(R, "#d8b23a", "bar", 0.85, 0.42, "#cdb98a"), lids(R, 0.62, 0.72, 0.12))


@eye("Gecko Globe Eye", "Lidless wet globe with a pupil pinched into a chain of pinholes.", "scales", "#a9b46a", "gecko lizard lidless", surf="fine_scales")
def _(s):
    return join(0.003, blend(0.008, pad(0.085, 0.03), torus((0, 0, 0.028), 0.062, 0.013)), mv(ball(0.066, "#b98a4a", "beads", 0.95, 0.42, "#8c6a3a"), (0, 0, 0.045)))


@eye("Cuttlefish Eye", "Soft hooded eye with the W-shaped pupil of a cuttlefish.", "slime", "#7a4a5a", "cephalopod sea w")
def _(s):
    hood = tube([(-0.075, 0.0, 0.03), (-0.04, 0.045, 0.06), (0, 0.055, 0.068), (0.04, 0.045, 0.06), (0.075, 0.0, 0.03)], [0.014, 0.022, 0.025, 0.022, 0.014])
    return eye_on_pad(ball(R, "#c9b98a", "w", 0.9, 0.5, "#d9cfae"), lids(R, 0.75, 0.6, 0.1), extra=[hood])


@eye("Frog Turret Eye", "Golden eye bulging from a tall round turret with a half-raised third eyelid.", "slime", "#5f8a3f", "frog amphibian turret", surf="warty")
def _(s):
    tower = round_cone((0, 0, -0.01), (0, 0, 0.055), 0.085, 0.066)
    film = clip_plane(sphere((0, 0, 0.075), 0.0625), (0, -0.018, 0.075), (0, -1, 0.1))
    return join(0.003, blend(0.01, tower, transform(lids(R, 0.8, 0.75, 0.12), (0, 0, 0.075))), mv(ball(R, "#d9a62e", "bar", 0.95, 0.55, "#d9a62e"), (0, 0, 0.075)), painted(film, "#9fb48a"))


@eye("Chameleon Turret", "Swivelling cone of ringed skin that leaves only a pinhole for the eye.", "scales", "#5f9a4a", "chameleon lizard turret", surf="fine_scales")
def _(s):
    cone = displace(round_cone((0, 0, 0), (0, 0, 0.075), 0.088, 0.04), 0.004, ridge_pattern((0, 0, 1), 0.02, 2))
    cone = carve(cone, 0.004, cylinder((0, 0, 0.09), (0, 0, 0.15), 0.018))
    return join(0.002, cone, mv(ball(0.026, "#d27a2c", "round", 1.0, 0.7, "#d27a2c"), (0, 0, 0.082)))


@eye("Owl Disc Eye", "Huge orange eye set in a radiating disc of stiff feathers.", "flesh", "#8a6a48", "owl bird feather", size=0.4)
def _(s):
    fe = []
    for i in range(20):
        a = 2 * PI * i / 20
        c, q = math.cos(a), math.sin(a)
        fe.append(ellipsoid((c * 0.092, q * 0.092, 0.014 + 0.006 * (i % 2)), (0.042, 0.017, 0.012), (0, -0.25, a)))
    return join(0.003, blend(0.004, pad(0.1, 0.025), *fe, torus((0, 0, 0.03), 0.06, 0.012)), mv(ball(0.06, "#ef7f1a", "round", 0.98, 0.55, "#ef7f1a"), (0, 0, 0.03)))


@eye("Lashed Eye", "Round eye with full upper and lower lashes.", "flesh", "#b5655a", "lashes round")
def _(s):
    return eye_on_pad(ball(R, "#4f8fd0", "round", 0.62, 0.32), lids(R, 0.7, 0.75, 0.12), extra=[transform(lashes(R, 9, 0.05, 0.7), (0, 0, R * 0.6)), transform(lashes(R, 5, 0.025, 0.75, -1), (0, 0, R * 0.6))], k=0.006)


@eye("Weary Eye", "Half-shut eye sagging over three heavy bags.", "flesh", "#8d7466", "tired old")
def _(s):
    bags = [tube([(-0.055 + i * 0.006, -0.045 - i * 0.02, 0.035 - i * 0.008), (0, -0.066 - i * 0.022, 0.042 - i * 0.009), (0.055 - i * 0.006, -0.045 - i * 0.02, 0.035 - i * 0.008)], [0.009, 0.014, 0.009]) for i in range(3)]
    return eye_on_pad(ball(R, "#6f7f86", "round", 0.6, 0.3, "#d8ccb4"), lids(R, 0.02, 0.5, 0.16), extra=bags, k=0.007, base=1.6)


@eye("Bloodshot Eye", "Wide, lidless stare crossed by raised blood vessels.", "flesh", "#a2584e", "veins horror")
def _(s):
    rng = np.random.default_rng(s)
    veins = []
    for i in range(13):
        a = 2 * PI * i / 13 + rng.uniform(-0.1, 0.1)
        pts = []
        for t in np.linspace(1.5, 0.75, 5):
            aa = a + rng.uniform(-0.12, 0.12)
            pts.append((R * math.sin(t) * math.cos(aa), R * math.sin(t) * math.sin(aa), R * math.cos(t) + 0.04))
        v = tube(pts, [0.0055, 0.005, 0.0045, 0.004, 0.0035])
        veins.append((v, [(grow(v, 0.002), "#a3202a")]))
    return join(0.0015, blend(0.01, pad(0.085, 0.03), torus((0, 0, 0.02), 0.064, 0.016)), mv(ball(R, "#7a9a8a", "round", 0.5, 0.2), (0, 0, 0.04)), *veins)


@eye("Cyclops Eye", "One massive central eye beneath a slab of brow muscle.", "flesh", "#9a6a52", "cyclops giant large", mirror=False, prefers=("brow",), size=0.5, surf="skin")
def _(s):
    r = 0.12
    brow = blend(0.03, tube([(-0.15, 0.06, 0.04), (0, 0.125, 0.11), (0.15, 0.06, 0.04)], [0.03, 0.05, 0.03]), ellipsoid((0, 0.09, 0.08), (0.09, 0.04, 0.05)))
    fold = tube([(-0.12, -0.07, 0.04), (0, -0.135, 0.06), (0.12, -0.07, 0.04)], [0.016, 0.022, 0.016])
    return eye_on_pad(ball(r, "#7a4a22", "round", 0.6, 0.28), lids(r, 0.55, 0.65, 0.12), r=r, z=0.45, extra=[brow, fold], k=0.02)


@eye("Fly Compound Eye", "Bulging dome tiled with hundreds of hexagonal lenses.", "chitin", "#8a2f2a", "insect compound fly")
def _(s):
    r = 0.085
    dome = ellipsoid((0, 0, 0.02), (r, r * 1.2, r * 0.95))
    pts = []
    g = PI * (3 - math.sqrt(5))
    for i in range(170):
        z = 1 - i / 170 * 1.05
        q = math.sqrt(max(1 - z * z, 0))
        pts.append((q * math.cos(i * g), q * math.sin(i * g), z))
    P0 = np.asarray(pts, np.float32)

    def facets(P):
        d = (P - np.array([0, 0, 0.02], np.float32)) / np.array([r, r * 1.2, r * 0.95], np.float32)
        d = d / (np.linalg.norm(d, axis=1, keepdims=True) + 1e-9)
        return np.clip((d @ P0.T).max(1) * 60 - 59.3, -1, 1)

    return join(0.004, displace(dome, 0.0035, facets), torus((0, 0, 0.0), 0.088, 0.014))


@eye("Dragonfly Goggles", "Two wraparound compound domes that meet on the midline, with three tiny ocelli.", "chitin", "#2f7a6a", "insect compound pair", mirror=False, prefers=("brow",), size=0.5)
def _(s):
    d = mirror_x(displace(ellipsoid((0.075, 0.01, 0.03), (0.085, 0.1, 0.085), (0, 0.35, 0.3)), 0.0025, cell_pattern(0.013, s, 0.15)))
    oc = [painted(sphere((x, 0.09, 0.075 - abs(x)), 0.014), "#e3b13a") for x in (-0.025, 0, 0.025)]
    d = (d, [(ellipsoid((0, -0.1, 0.03), (0.25, 0.085, 0.2)), "#c3d65a"), (ellipsoid((0, -0.018, 0.03), (0.25, 0.012, 0.2)), "#143a3a")])
    return join(0.004, d, ellipsoid((0, 0, 0), (0.11, 0.09, 0.03)), ellipsoid((0, 0.075, 0.04), (0.045, 0.03, 0.035)), *oc)


@eye("Spider Eye Array", "Two headlamp eyes flanked by six bead eyes on a bristly plate.", "chitin", "#4a3a30", "spider cluster eight", mirror=False, prefers=("brow",), size=0.4)
def _(s):
    eyes = [((0.036, 0.0, 0.035), 0.036), ((0.09, 0.012, 0.022), 0.022), ((0.055, 0.06, 0.025), 0.017), ((0.098, 0.058, 0.012), 0.014)]
    out = []
    for (x, y, z), r in eyes:
        for sg in (-1, 1):
            b = sphere((sg * x, y, z), r)
            out.append((b, [(sphere((sg * x, y, z), r * 1.03), "#15100f"), (sphere((sg * x * 1.02 - 0.006, y + r * 0.45, z + r * 0.8), r * 0.3), "#8fa4b8")]))
    hair = [round_cone((x, 0.085, 0.01), (x * 1.3, 0.135, 0.035), 0.007, 0.005) for x in np.linspace(-0.09, 0.09, 9)]
    return join(0.003, blend(0.01, ellipsoid((0, 0.025, 0), (0.14, 0.09, 0.03)), *hair), *out)


@eye("Trilobite Eye", "Crescent tower of stacked calcite lenses, straight out of the Cambrian.", "chitin", "#6a5a45", "fossil trilobite ancient")
def _(s):
    lenses = []
    for row in range(5):
        for i in range(9):
            a = -1.3 + 2.6 * i / 8 + (row % 2) * 0.16
            rr = 0.075 - row * 0.006
            lenses.append(sphere((rr * math.sin(a), rr * math.cos(a) - 0.03, 0.015 + row * 0.019), 0.0105))
    core = clip_plane(round_cone((0, -0.03, -0.01), (0, -0.03, 0.09), 0.074, 0.05), (0, -0.045, 0), (0, 1, 0.15), k=0.01)
    L = union(*lenses)
    return join(0.002, blend(0.01, core, ellipsoid((0, -0.01, 0), (0.1, 0.08, 0.025)), ellipsoid((0, -0.01, 0.1), (0.05, 0.04, 0.02))), (L, [(grow(L, 0.0015), "#2b3f45")]))


@eye("Snail Eyestalk", "Soft tapering stalk tipped with a small alert eye.", "slime", "#9a8a6a", "stalk snail", surf="skin", size=0.4)
def _(s):
    pts = bezier((0, 0, -0.02), (0, 0.02, 0.12), (0.02, 0.1, 0.18), (0.05, 0.12, 0.3), n=9)
    st = displace(tube(pts, [0.05, 0.036, 0.03, 0.026, 0.023, 0.021, 0.02, 0.021, 0.024]), 0.0025, ridge_pattern((0, 0.3, 1), 0.017, 2))
    return join(0.006, st, pad(0.075, 0.025), mv(ball(0.036, "#3a2a22", "round", 0.75, 0.4), (0.053, 0.123, 0.318), (-0.1, 0.35, 0)))


@eye("Stalk Bouquet", "Three eyestalks of different heights craning in different directions.", "slime", "#7a5a8a", "stalk cluster three", mirror=False, size=0.5, surf="skin")
def _(s):
    out = [pad(0.1, 0.04)]
    for (dx, dy, L, r, c, k) in ((-0.13, 0.03, 0.2, 0.04, "#d8742a", "slit"), (0.02, 0.09, 0.34, 0.052, "#4fb39a", "round"), (0.15, -0.04, 0.25, 0.034, "#c9c23a", "bar")):
        end = (dx, dy, L)
        out.append(tube(bezier((dx * 0.25, dy * 0.25, 0), (dx * 0.2, dy * 0.2, L * 0.6), (dx * 0.6, dy * 0.6, L * 0.8), end, n=8), [0.04, 0.03, 0.026, 0.023, 0.021, 0.021, 0.022, 0.026]))
        d = (dx * 1.6, dy - 0.05, L * 0.8)
        o = v3(end) + v3(d) / np.linalg.norm(d) * r * 0.55
        out.append(mv(join(0.003, ball(r, c, k, 0.7, 0.36), lids(r, 0.7, 0.8, 0.12)), tuple(map(float, o)), aim(d)))
    return join(0.008, *out)


@eye("Crab Peg Eye", "Jointed armoured peg carrying an upright oval eye.", "chitin", "#b5532e", "crab stalk crustacean")
def _(s):
    peg = blend(0.006, cylinder((0, 0, -0.02), (0, 0.015, 0.07), 0.03, 0.008), torus((0, 0, 0.02), 0.034, 0.012), sphere((0, 0.016, 0.085), 0.034), ellipsoid((0, 0.01, 0), (0.06, 0.05, 0.02)))
    egg = ellipsoid((0, 0.03, 0.135), (0.034, 0.036, 0.055), (-0.15, 0, 0))
    return join(0.004, peg, (egg, [(grow(egg, 0.002), "#17120f"), (ellipsoid((-0.024, 0.055, 0.155), (0.008, 0.014, 0.018)), "#a8b4c0")]))


@eye("Hammerhead Eye Bar", "Flattened lateral wing of the skull with an eye at its very end.", "scales", "#5d6f7c", "shark hammerhead lateral", surf="fine_scales", size=0.5, amp=0.5)
def _(s):
    bar = blend(0.03, ellipsoid((0, 0, 0.0), (0.12, 0.05, 0.06)), ellipsoid((-0.01, 0, 0.12), (0.095, 0.034, 0.12)), ellipsoid((-0.015, 0, 0.22), (0.1, 0.04, 0.05)))
    e = mv(ball(0.032, "#c9b45a", "slit", 0.85, 0.5), (-0.01, 0, 0.252))
    return join(0.003, bar, e, transform(torus((0, 0, 0), 0.034, 0.008), (-0.01, 0, 0.262)))


@eye("Deep Squid Eye", "Dinner-plate eye with an enormous pupil and a collar of soft folds.", "slime", "#a3483f", "squid deepsea large", size=0.4)
def _(s):
    folds = [torus((0, 0, 0.012 + 0.012 * i), 0.108 - 0.014 * i, 0.012) for i in range(3)]
    return join(0.003, blend(0.004, pad(0.1, 0.025), *folds), mv((lambda b: b)(ball(0.085, "#b8c4c8", "round", 1.05, 0.75, "#cfd6d3")), (0, 0, 0.0)))


@eye("Sunken Abyss Eye", "Clouded blind eye at the bottom of a deep wrinkled pit.", "flesh", "#4a4550", "anglerfish blind deepsea", surf="warty")
def _(s):
    rim = blend(0.012, pad(0.11, 0.045), torus((0, 0, 0.045), 0.066, 0.026))
    rim = carve(rim, 0.01, sphere((0, 0, 0.06), 0.052))
    rays = [round_cone((x * 0.95, y * 0.95, 0.055), (x * 1.75, y * 1.75, 0.015), 0.011, 0.007) for x, y, _ in ring(11, 0.066)]
    return join(0.002, blend(0.006, rim, *rays), mv(ball(0.045, "#9fb0b4", "round", 0.7, 0.28, "#c4cccb"), (0, 0, 0.018)))


@eye("Scallop Eye Row", "Rippled mantle edge lined with seven tiny jewel-blue eyes.", "slime", "#c98a6a", "scallop row many", mirror=False, size=0.5)
def _(s):
    pts = [(x, 0.03 * math.cos(x * 9), 0.018 + 0.012 * math.cos(x * 42)) for x in np.linspace(-0.2, 0.2, 21)]
    out = [tube(pts, [0.03] * 21), *[round_cone((x, -0.02, 0.01), (x * 1.05, -0.065, 0.03), 0.009, 0.006) for x in np.linspace(-0.18, 0.18, 13)]]
    for x in np.linspace(-0.17, 0.17, 7):
        out.append(mv(ball(0.018, "#2f8fd8", "round", 0.95, 0.5, "#a8d8ea"), (float(x), 0.03 * math.cos(x * 9) + 0.004, 0.047)))
    return join(0.004, *out)


@eye("Dangling Eye", "Popped from its socket and hanging by the optic nerve.", "flesh", "#7a8a62", "zombie horror undead", surf="rot")
def _(s):
    sock = carve(blend(0.01, pad(0.085, 0.03), torus((0, 0, 0.022), 0.052, 0.022)), 0.006, sphere((0, 0, 0.04), 0.04))
    nerve = tube(bezier((0, 0, 0.0), (0.01, 0.01, 0.12), (0.03, -0.09, 0.12), (0.025, -0.13, 0.075), n=9), [0.016, 0.015, 0.013, 0.012, 0.012, 0.012, 0.013, 0.014, 0.017])
    return join(0.004, (sock, [(sphere((0, 0, 0.04), 0.043), "#2a0c0e")]), painted(nerve, "#a8323a"), mv(ball(0.05, "#8fb0a0", "round", 0.6, 0.25), (0.02, -0.165, 0.05), (0.75, 0.15, 0)))


@eye("Hollow Socket", "Cracked bone rim around a black pit where an ember still glows.", "bone", "#d8cdb2", "skull undead empty", surf="bone")
def _(s):
    rim = blend(0.012, pad(0.1, 0.03, 0.09), lip_ring(0.066, 0.056, 0.022, 0.028))
    hole = ellipsoid((0, 0, 0.035), (0.056, 0.047, 0.05))
    rim = carve(rim, 0.004, hole, *[round_cone((x, y, 0.05), (x * 1.6, y * 1.7, 0.03), 0.005, 0.003) for x, y in ((0.055, 0.05), (-0.07, 0.02), (0.02, -0.07))])
    em = sphere((0, 0, 0.0), 0.02)
    return join(0.0, (rim, [(grow(hole, 0.003), DARK)]), (em, [(sphere((0, 0, 0.0), 0.022), "#ff6a1f")]))


@eye("Stitched Eye", "Lids sewn shut with thick crossed thread.", "flesh", "#a88a74", "stitched horror closed")
def _(s):
    lid = carve(ellipsoid((0, 0, 0.012), (0.085, 0.066, 0.05)), 0.004, tube([(-0.075, 0.004, 0.035), (0, -0.012, 0.064), (0.075, 0.004, 0.035)], [0.005] * 3))
    st = []
    for i, x in enumerate(np.linspace(-0.055, 0.055, 5)):
        z = 0.062 - 5.5 * x * x
        q = tube([(x - 0.012, 0.022, z - 0.008), (x, -0.006, z + 0.006), (x + 0.012, -0.032, z - 0.01)], [0.0055] * 3)
        q2 = tube([(x + 0.012, 0.022, z - 0.008), (x, -0.006, z + 0.006), (x - 0.012, -0.032, z - 0.01)], [0.0055] * 3)
        st.append(painted(grow(union(q, q2), 0.0005), "#2a2420"))
    return join(0.002, blend(0.01, lid, pad(0.1, 0.02, 0.08)), *st)


@eye("Sleeping Eye", "Peacefully closed lid with a crescent of long lashes.", "flesh", "#c08a7a", "closed sleep cute")
def _(s):
    lid = blend(0.012, ellipsoid((0, 0, 0.01), (0.078, 0.062, 0.055)), pad(0.095, 0.022, 0.078))
    lid = carve(lid, 0.003, tube([(-0.07, 0.0, 0.035), (0, -0.028, 0.058), (0.07, 0.0, 0.035)], [0.0045] * 3))
    la = [tube([(x, -0.026 + 5 * x * x, 0.055 - 5 * x * x), (x * 1.25, -0.055 + 5 * x * x, 0.056 - 5 * x * x), (x * 1.5, -0.078 + 6 * x * x, 0.066 - 5 * x * x)], [0.008, 0.007, 0.0055]) for x in np.linspace(-0.058, 0.058, 7)]
    L = union(*la)
    return join(0.003, lid, (L, [(grow(L, 0.001), "#2a1c1a")]))


@eye("Button Eye", "Four-hole coat button sewn on with crossed yarn.", "metal", "#2f3a52", "doll toy button")
def _(s):
    disc = cylinder((0, 0, 0.0), (0, 0, 0.028), 0.075, 0.008)
    disc = union(carve(disc, 0.004, cylinder((0, 0, 0.018), (0, 0, 0.06), 0.052)), torus((0, 0, 0.026), 0.066, 0.01))
    holes = [(x, y) for x in (-0.018, 0.018) for y in (-0.018, 0.018)]
    disc = carve(disc, 0.002, *[cylinder((x, y, 0.005), (x, y, 0.06), 0.009) for x, y in holes])
    yarn = union(*[tube([(-0.018, sg * -0.018, 0.01), (0, 0, 0.034), (0.018, sg * 0.018, 0.01)], [0.0065] * 3) for sg in (-1, 1)])
    return join(0.0, disc, cylinder((0, 0, -0.03), (0, 0, 0.005), 0.045), painted(grow(yarn, 0.0005), "#d8c9a0"))


@eye("Camera Lens Eye", "Stepped lens barrel with focus knurling and shutter blades.", "metal", "#4a4d54", "robot lens mechanical")
def _(s):
    barrel = union(cylinder((0, 0, -0.03), (0, 0, 0.03), 0.08, 0.004), cylinder((0, 0, 0.02), (0, 0, 0.075), 0.066, 0.004), cylinder((0, 0, 0.07), (0, 0, 0.1), 0.072, 0.004))
    knurl = [box((x, y, 0.05), (0.005, 0.005, 0.018), (0, 0, a)) for (x, y, _), a in zip(ring(26, 0.067), np.linspace(0, 2 * PI, 26, endpoint=False))]
    barrel = carve(union(barrel, *knurl), 0.001, cylinder((0, 0, 0.055), (0, 0, 0.2), 0.054))
    glass = sphere((0, 0, 0.02), 0.052)
    blades = [transform(stamp([(0.012, -0.03), (0.05, -0.012), (0.044, 0.03), (0.016, 0.022)], 0, 0.004), (0, 0, 0.062), (0, 0.25, a)) for a in np.linspace(0, 2 * PI, 6, endpoint=False)]
    B = union(*blades)
    return join(0.0, barrel, (glass, [(sphere((0, 0, 0.02), 0.054), "#0d1420"), (sphere((-0.014, 0.018, 0.068), 0.01), "#9fd0ff")]), (B, [(grow(B, 0.0015), "#23262c")]))


@eye("Triple Scope", "Rotating turret with three lenses of different magnification.", "metal", "#8a7a55", "steampunk scope mechanical", size=0.4)
def _(s):
    base = union(cylinder((0, 0, -0.03), (0, 0, 0.035), 0.095, 0.006), torus((0, 0, 0.035), 0.09, 0.008), sphere((0, 0, 0.035), 0.022))
    out = [base]
    for i, (r, h, c) in enumerate(((0.042, 0.1, "#d0402f"), (0.032, 0.14, "#3fa0d0"), (0.024, 0.075, "#6fc04a"))):
        a = PI / 2 + i * 2 * PI / 3
        x, y = 0.05 * math.cos(a), 0.05 * math.sin(a)
        t = union(cylinder((x, y, 0.02), (x, y, h), r, 0.004), torus((x, y, h), r, 0.007), torus((x, y, h * 0.6), r, 0.005))
        out.append(carve(t, 0.001, cylinder((x, y, h - 0.012), (x, y, h + 0.1), r * 0.8)))
        out.append(painted(ellipsoid((x, y, h - 0.012), (r * 0.82, r * 0.82, r * 0.35)), c))
    return join(0.0, *out)


@eye("Scanner Visor", "Wraparound visor with a single glowing slit.", "metal", "#3a3d45", "robot visor mechanical", mirror=False, prefers=("brow",), size=0.5)
def _(s):
    arc = [(0.17 * math.sin(a), 0.0, 0.17 * math.cos(a) - 0.12) for a in np.linspace(-1.2, 1.2, 13)]
    band = union(*[transform(box((0, 0, 0), (0.024, 0.05, 0.02), round_r=0.008), p, (0, a, 0)) for p, a in zip(arc, np.linspace(-1.2, 1.2, 13))])
    slit = tube([(x * 1.13, 0.004, (z + 0.12) * 1.13 - 0.12) for x, _, z in arc[1:-1]], [0.012] * 11)
    band = carve(band, 0.002, slit)
    ends = [cylinder((sg * 0.165, 0, -0.06), (sg * 0.19, 0, -0.055), 0.04, 0.006) for sg in (-1, 1)]
    rod = tube([(x * 1.06, 0.004, (z + 0.12) * 1.06 - 0.12) for x, _, z in arc[1:-1]], [0.0085] * 11)
    return join(0.002, band, *ends, (rod, [(grow(rod, 0.004), "#ff3b2a")]))


@eye("Gem Eye", "Faceted gemstone held in a clawed metal bezel.", "metal", "#c9a24a", "gem crystal magic")
def _(s):
    gem = intersect(sphere((0, 0, 0.03), 0.07), box((0, 0, 0.03), (0.058, 0.058, 0.052)))
    for rot in ((0, 0, PI / 4), (0.7, 0, 0), (-0.7, 0, 0), (0, 0.7, 0), (0, -0.7, 0)):
        gem = intersect(gem, box((0, 0, 0.03), (0.056, 0.056, 0.054), rot))
    prongs = [tube([(x, y, 0.0), (x * 1.12, y * 1.12, 0.045), (x * 0.72, y * 0.72, 0.075)], [0.012, 0.01, 0.008]) for x, y, _ in ring(6, 0.062)]
    return join(0.0, union(cylinder((0, 0, -0.03), (0, 0, 0.018), 0.07, 0.005), torus((0, 0, 0.016), 0.066, 0.01), *prongs), painted(gem, "#a1203f"))


@eye("Flame Eye", "Burning iris wreathed in tongues of fire.", "glow", "#d8400c", "fire demon magic")
def _(s):
    fl = []
    for i, (x, y, _) in enumerate(ring(11, 0.055, phase=0.2)):
        L = 0.05 + 0.03 * ((i * 5) % 3) + (0.04 if y > 0.02 else 0)
        fl.append(tube(bezier((x, y, 0.02), (x * 1.5, y * 1.5 + 0.01, 0.045), (x * 1.5, y * 1.6 + L * 0.5, 0.045), (x * 1.9, y * 1.5 + L, 0.06), n=6), [0.02, 0.019, 0.016, 0.012, 0.009, 0.006]))
    return join(0.005, pad(0.075, 0.03), *fl, mv(ball(0.055, None, "slit", 0.95, 0.5, None), (0, 0, 0.025)))


@eye("Hypnotic Eye", "A pupil that winds inward in an endless spiral.", "flesh", "#5a4a7a", "spiral magic void")
def _(s):
    return eye_on_pad(ball(0.07, "#b9a4e8", "spiral", 1.15, 0.42, "#efe9ff"), lids(0.07, 0.95, 0.95, 0.12), r=0.07)


@eye("Star Eye", "Dream-bright eye with a five-pointed star pupil.", "flesh", "#3f5a8a", "star magic cute")
def _(s):
    sp = [painted(sphere((x, y, z), 0.008), "#ffe9a0") for x, y, z in ((0.076, 0.04, 0.02), (-0.073, 0.046, 0.018), (0.078, -0.035, 0.018))]
    return join(0.002, eye_on_pad(ball(0.062, "#f2c53a", "star", 0.95, 0.5), lids(0.062, 0.85, 0.85, 0.12), r=0.062, base=1.6), *sp)


@eye("Twin Pupil Eye", "One stretched eyeball holding two separate irises.", "flesh", "#8a5a62", "mutant double")
def _(s):
    r = 0.056
    b = ellipsoid((0, 0, 0), (0.098, r, r))
    irises = []
    for x in (-0.044, 0.044):
        irises += [(sphere((x, 0, r * 0.93), 0.032), "#5f9a5a"), (sphere((x, 0, r * 0.93), 0.014), DARK)]
        b = carve(b, 0.0015, torus((x, 0, r * 0.86), 0.031, 0.002))
    lid = union(clip_plane(ellipsoid((0, 0, 0), (0.112, 0.068, 0.066)), (0, 0, 0), (0, math.cos(0.5), -math.sin(0.5)), k=0.006),
                clip_plane(ellipsoid((0, 0, 0), (0.112, 0.066, 0.065)), (0, 0, 0), (0, -math.cos(0.6), -math.sin(0.6)), k=0.006))
    return join(0.002, blend(0.012, pad(0.13, 0.03, 0.08), transform(lid, (0, 0, 0.035))), mv((b, [(ellipsoid((0, 0, 0), (0.101, r * 1.03, r * 1.03)), WHITE), *irises]), (0, 0, 0.035)))


@eye("Biting Eye", "The lids are lips, and the lashes are teeth.", "flesh", "#7a2f3a", "teeth horror mutant")
def _(s):
    r = 0.062
    t = []
    for sg, n in ((1, 7), (-1, 6)):
        for i in range(n):
            a = ((i + 0.5) / n - 0.5) * 2.1
            t.append(tooth((r * 1.02 * math.sin(a), sg * r * 0.78 * math.cos(a), 0.035 + r * 0.72 * math.cos(a)), (-0.3 * math.sin(a), -sg * 0.9, 0.55), 0.034, 0.0085))
    return join(0.003, eye_on_pad(ball(r, "#d9c23a", "round", 0.6, 0.25, "#e8dcc0"), lids(r, 0.75, 0.75, 0.24, 0.16), r=r), *t)


@eye("Anemone Eye", "Eye nested in a crown of writhing feelers.", "slime", "#c0547a", "tentacle sea anemone", size=0.4)
def _(s):
    te = []
    for i, (x, y, _) in enumerate(ring(13, 0.07)):
        k = 1 + 0.25 * ((i * 7) % 4)
        te.append(tube(bezier((x, y, 0), (x * 1.5, y * 1.5, 0.05), (x * 1.6 + 0.02 * (i % 2), y * 1.6, 0.07 * k), (x * 2.1, y * 2.1 + 0.02 * ((i % 3) - 1), 0.08 * k), n=6), [0.017, 0.015, 0.013, 0.012, 0.011, 0.013]))
    return join(0.006, pad(0.09, 0.035), *te, mv(ball(0.055, "#4ac0b0", "round", 0.75, 0.4), (0, 0, 0.035)))


@eye("Blossom Eye", "Petals peel back to reveal the eye at the heart of the flower.", "flesh", "#d8729a", "flower plant fairy", size=0.4)
def _(s):
    pet = []
    for row, (n, L, tilt, ph) in enumerate(((6, 0.13, 1.25, 0), (6, 0.1, 0.85, PI / 6))):
        for i in range(n):
            pet.append(transform(transform(leaf([0.014, 0.04, 0.05, 0.036, 0.01], L, 0.02, cup=6), (0, -0.028, 0.0), (tilt, 0, 0)), (0, 0, 0.012 + row * 0.01), (0, 0, ph + 2 * PI * i / n)))
    return join(0.005, pad(0.06, 0.035), *pet, mv(ball(0.045, "#f2c53a", "round", 0.85, 0.42, "#fff1c9"), (0, 0, 0.045)))


@eye("Spawn Cluster", "Jelly clump of eggs, each with its own watching pupil.", "slime", "#8ab09a", "frogspawn eggs many", mirror=False, size=0.4)
def _(s):
    rng = np.random.default_rng(s)
    out = [pad(0.12, 0.03)]
    for i, (x, y, r) in enumerate(((0, 0, 0.052), (0.082, 0.02, 0.042), (-0.075, 0.035, 0.045), (0.03, 0.085, 0.036), (-0.03, -0.078, 0.04), (0.06, -0.066, 0.034), (-0.1, -0.045, 0.03), (-0.045, 0.1, 0.027), (0.115, -0.035, 0.025))):
        d = (x * 4 + rng.uniform(-0.2, 0.2), y * 4 + rng.uniform(-0.2, 0.2), 1)
        out.append(mv((sphere((0, 0, 0), r), [(sphere((0, 0, r), r * 0.62), "#1c2420"), (sphere((-r * 0.25, r * 0.3, r * 0.95), r * 0.16), "#e8f4ea")]), (x, y, 0.03 + 0.02 * (r > 0.04)), aim(d)))
    return join(0.006, *out)


@eye("Third Eye", "Vertical lids part down the forehead over a violet eye.", "flesh", "#b08a72", "mystic vertical forehead", mirror=False, prefers=("brow",))
def _(s):
    rays = [round_cone((x * 1.1, y * 1.45, 0.012), (x * 1.55, y * 1.9, 0.006), 0.008, 0.005) for x, y, _ in ring(10, 0.07)]
    return eye_on_pad(ball(R, "#8a4fd0", "round", 0.65, 0.3), lids(R, 0.52, 0.52, 0.14, roll=PI / 2), extra=[ellipsoid((0, 0, 0.0), (0.06, 0.11, 0.03)), *rays], k=0.008)


@eye("Stone Idol Eye", "Carved almond relief from a forgotten temple.", "bone", "#8f8a7c", "stone idol statue", surf="stone", amp=0.35)
def _(s):
    slab = box((0, 0, 0), (0.12, 0.085, 0.032), round_r=0.01)
    alm = [(0.1 * math.cos(a), 0.05 * math.sin(a) * abs(math.sin(a)) ** 0.4) for a in np.linspace(0, 2 * PI, 24, endpoint=False)]
    rim = tube([(x, y, 0.036) for x, y in alm + alm[:1]], [0.009] * 25)
    pu = union(torus((0, 0, 0.034), 0.03, 0.008), sphere((0, 0, 0.03), 0.017))
    tail = tube([(0.05, -0.035, 0.035), (0.065, -0.06, 0.035), (0.095, -0.066, 0.034)], [0.008] * 3)
    return join(0.003, slab, rim, pu, tail)


@eye("Shutter Eye", "Overlapping chitin plates iris open around a red eye.", "chitin", "#3a3348", "insect armor shutter")
def _(s):
    pl = []
    for i in range(7):
        a = 2 * PI * i / 7
        q = intersect(shell(sphere((0, 0, 0), 0.078), 0.014), transform(box((0.055, 0.03, 0.03), (0.04, 0.034, 0.08), (0, 0, 0.45), 0.004), rot=(0, 0, a)))
        pl.append(carve(q, 0.002, sphere((0, 0, 0.09), 0.047)))
    return join(0.002, blend(0.004, transform(union(*pl), (0, 0, 0.03)), pad(0.088, 0.03)), mv(ball(0.062, "#c22b22", "slit", 0.9, 0.5, "#c22b22"), (0, 0, 0.03)))


@eye("Clutched Eye", "Three talons grip a loose eyeball like a trophy.", "bone", "#4a4038", "claw trophy talon", size=0.4)
def _(s):
    cl = [tube(bezier((x * 0.5, y * 0.5, 0), (x * 1.55, y * 1.55, 0.045), (x * 1.35, y * 1.35, 0.115), (x * 0.45, y * 0.45, 0.15), n=8), [0.026, 0.024, 0.022, 0.021, 0.018, 0.015, 0.011, 0.007]) for x, y, _ in ring(3, 0.062, phase=PI / 2)]
    kn = [sphere((x * 1.3, y * 1.3, 0.055), 0.023) for x, y, _ in ring(3, 0.062, phase=PI / 2)]
    return join(0.003, blend(0.01, pad(0.065, 0.035), *cl, *kn), mv(ball(0.062, "#4fb37a", "slit", 0.68, 0.4), (0, 0, 0.082), (0.25, 0, 0)))


@eye("Wheel of Eyes", "Slender halo ringed with eight eyes that watch every direction.", "metal", "#d8b45a", "halo many mystic", mirror=False, size=0.6)
def _(s):
    out = [torus((0, 0, 0.12), 0.16, 0.016), torus((0, 0, 0.12), 0.115, 0.009), pad(0.05, 0.03), *[tube([(0, 0, 0), (x * 0.5, y * 0.5, 0.06), (x, y, 0.12)], [0.016, 0.012, 0.01]) for x, y, _ in ring(4, 0.16, phase=PI / 4)],
           *[round_cone((x, y, 0.12), (x * 0.7, y * 0.7, 0.12), 0.007, 0.007) for x, y, _ in ring(8, 0.16, phase=PI / 8)]]
    for x, y, _ in ring(8, 0.165):
        out.append(mv(ball(0.03, "#3f8ad0", "round", 0.68, 0.34), (x, y, 0.125), aim((x, y, 0.13))))
    return join(0.002, *out)


# =============================================================== MOUTHS (26)


@mouth("Lamprey Disc", "Round sucker packed with four spiralling rings of hooks.", "slime", "#7a6a5a", "lamprey sucker", size=0.4)
def _(s):
    m, p = maw(0.11, 0.11, 0.055, 0.026, 0.04)
    t = []
    for j, (n, r, z, L) in enumerate(((16, 0.098, 0.04, 0.03), (12, 0.074, 0.02, 0.026), (8, 0.05, 0.004, 0.022))):
        for x, y, _ in ring(n, r, phase=j * 0.2):
            t.append(tooth((x, y, z), (-x * 5, -y * 5, 0.9), L, 0.0085, "#d9a23a"))
    return join(0.003, (m, p), *t)


@mouth("Snarling Maw", "Curled lips, bared fangs and a wrinkled upper lip.", "flesh", "#7a4a42", "fangs snarl beast", size=0.4)
def _(s):
    m, p = maw(0.13, 0.062, 0.05, 0.022, 0.035)
    wr = [tube([(x, 0.075, 0.035), (x * 1.1, 0.105, 0.03), (x * 1.3, 0.13, 0.01)], [0.012, 0.011, 0.007]) for x in (-0.075, -0.04, 0.04, 0.075)]
    return join(0.004, (blend(0.01, m, *wr), p), *jaw_teeth(0.12, 0.06, 0.033, 8, 0.03, 0.0095, fangs=(1, 6), seed=s))


@mouth("Too-Human Grin", "A broad smile with far too many flat square teeth.", "flesh", "#c29a86", "smile creepy teeth", size=0.4)
def _(s):
    curve = lambda x: 5.2 * x * x - 0.05  # noqa: E731
    lips = [tube([(x, curve(x) + sg * 0.042 * math.cos(x * 9.5), 0.036) for x in np.linspace(-0.155, 0.155, 13)], [0.013] + [0.018] * 11 + [0.013]) for sg in (1, -1)]
    teeth = []
    for sg in (1, -1):
        for x in np.linspace(-0.12, 0.12, 11):
            h = 0.02 * math.cos(x * 9) + 0.001
            q = box((float(x), curve(x) + sg * h * 0.95, 0.032), (0.0092, max(h, 0.006), 0.017), (0, 0, math.atan(10.4 * x)), 0.004)
            teeth.append((q, [(grow(q, 0.0015), TOOTH)]))
    back = tube([(x, curve(x), 0.012) for x in np.linspace(-0.105, 0.105, 9)], [0.026] * 9)
    return join(0.002, blend(0.012, ellipsoid((0, -0.01, 0), (0.18, 0.09, 0.03)), *lips), (back, [(grow(back, 0.001), "#3a1216")]), *teeth)


@mouth("Shark Maw", "Gaping crescent with two staggered rows of triangular saw teeth.", "scales", "#6d7f8a", "shark saw teeth", size=0.5)
def _(s):
    m, p = maw(0.17, 0.1, 0.075, 0.022, 0.045)
    t = []
    for row, (k, z, n) in enumerate(((0.97, 0.045, 12), (0.82, 0.025, 11))):
        for sg in (1, -1):
            for i in range(n):
                a = ((i + 0.5) / n - 0.5) * 2.5
                x, y = 0.165 * k * math.sin(a), sg * 0.097 * k * math.cos(a)
                q = transform(polygon_slab([(-0.014, -0.012), (0.014, -0.012), (0.003, 0.034), (-0.001, 0.036)], 0.011, 0.002), (x, y, z), (0.35 * sg, 0, (PI if sg > 0 else 0) - sg * -a * 0.8), 1.0)
                q = transform(polygon_slab([(-0.014, -0.012), (0.014, -0.012), (0.0, 0.036)], 0.011, 0.002), rot=(PI / 2 if sg > 0 else -PI / 2, 0, 0))
                q = transform(q, (x, y, z), (0, 0, -a if sg > 0 else a))
                t.append((q, [(grow(q, 0.0015), WHITE)]))
    return join(0.003, (m, p), *t)


@mouth("Duck Bill", "Broad flat bill with a comb edge and little nostrils.", "bone", "#e0992f", "duck platypus bill", size=0.4)
def _(s):
    up = blend(0.03, ellipsoid((0, 0.02, 0.02), (0.07, 0.05, 0.05)), ellipsoid((0, 0.012, 0.12), (0.085, 0.02, 0.09), (0.12, 0, 0)), ellipsoid((0, 0.022, 0.2), (0.075, 0.016, 0.04), (-0.15, 0, 0)))
    lo = blend(0.03, ellipsoid((0, -0.03, 0.02), (0.06, 0.03, 0.04)), ellipsoid((0, -0.038, 0.11), (0.07, 0.013, 0.085), (-0.12, 0, 0)))
    up = carve(up, 0.004, *[ellipsoid((x, 0.04, 0.085), (0.009, 0.02, 0.018)) for x in (-0.03, 0.03)])
    comb = union(*[mirror_x(cylinder((0.062, 0.004, z), (0.062, -0.018, z), 0.005)) for z in np.linspace(0.05, 0.16, 8)])
    return join(0.005, up, lo, comb)


@mouth("Parrot Beak", "Deep hooked nutcracker beak with a dark tongue.", "obsidian", "#2f2d33", "bird parrot hook")
def _(s):
    pts = bezier((0, 0.035, 0.0), (0, 0.075, 0.09), (0, 0.03, 0.17), (0, -0.075, 0.15), n=9)
    up = tube(pts, [0.062, 0.062, 0.058, 0.052, 0.045, 0.036, 0.026, 0.017, 0.009])
    up = carve(up, 0.008, ellipsoid((0, -0.045, 0.06), (0.045, 0.035, 0.07)))
    lo = tube(bezier((0, -0.04, 0), (0, -0.075, 0.04), (0, -0.07, 0.08), (0, -0.045, 0.1), n=6), [0.048, 0.045, 0.04, 0.033, 0.024, 0.014])
    cere = ellipsoid((0, 0.05, 0.02), (0.06, 0.045, 0.03))
    return join(0.006, up, lo, (cere, [(grow(cere, 0.003), "#c9b48a")]), painted(ellipsoid((0, -0.028, 0.065), (0.02, 0.014, 0.035)), "#6a4a52"))


@mouth("Heron Spear", "Long dagger beak with a parted tip and side grooves.", "bone", "#d9b04a", "bird heron long", size=0.5)
def _(s):
    up = round_cone((0, 0.02, 0.0), (0, 0.022, 0.42), 0.042, 0.009)
    lo = round_cone((0, -0.024, 0.0), (0, -0.05, 0.38), 0.034, 0.008)
    up = carve(up, 0.003, mirror_x(round_cone((0.042, 0.022, 0.02), (0.018, 0.024, 0.26), 0.006, 0.003)))
    return join(0.006, up, lo, pad(0.06, 0.03))


@mouth("Kraken Beak", "Black shearing beak pushing out through puckered lips.", "slime", "#8a4a5a", "squid kraken beak", size=0.4)
def _(s):
    folds = [round_cone((x * 0.55, y * 0.55, 0.05), (x * 1.3, y * 1.3, 0.008), 0.017, 0.012) for x, y, _ in ring(14, 0.09)]
    up = tube(bezier((0, 0.03, 0.0), (0, 0.045, 0.07), (0, 0.02, 0.12), (0, -0.03, 0.115), n=7), [0.036, 0.036, 0.032, 0.027, 0.021, 0.014, 0.007])
    lo = tube(bezier((0, -0.032, 0.0), (0, -0.05, 0.05), (0, -0.045, 0.08), (0, -0.015, 0.09), n=6), [0.034, 0.033, 0.028, 0.022, 0.015, 0.008])
    B = union(up, lo)
    return join(0.003, blend(0.008, pad(0.11, 0.03), torus((0, 0, 0.035), 0.055, 0.022), *folds), (B, [(grow(B, 0.0015), "#1d1512")]))


@mouth("Coiled Proboscis", "Butterfly tongue wound up like a watch spring.", "chitin", "#4a3a2a", "butterfly insect coil", size=0.4)
def _(s):
    pts = [(0, 0.0, 0.0), (0, 0.035, 0.06), (0, 0.045, 0.11)]
    for t in np.linspace(0, 1, 34):
        a = PI * 0.5 - t * 4.4 * PI
        r = 0.075 * (1 - 0.78 * t)
        pts.append((0, 0.045 - 0.075 + r * math.sin(a), 0.115 + r * math.cos(a) + 0.0))
    co = tube(pts, [0.024, 0.02, 0.017] + list(np.linspace(0.0155, 0.0085, 34)))
    pal = mirror_x(tube(bezier((0.03, 0, 0), (0.075, 0.02, 0.05), (0.075, 0.05, 0.09), (0.05, 0.085, 0.12), n=6), [0.02, 0.021, 0.019, 0.016, 0.012, 0.008]))
    return join(0.004, co, pal, pad(0.055, 0.03))


@mouth("Mosquito Needle", "Hair-fine stylet in a split sheath, flanked by feathered palps.", "chitin", "#5a4a42", "mosquito insect needle", size=0.5)
def _(s):
    n = tube([(0, 0, 0), (0, -0.02, 0.2), (0, -0.06, 0.42)], [0.016, 0.0125, 0.008])
    sh = mirror_x(tube(bezier((0.012, -0.005, 0.03), (0.04, -0.02, 0.1), (0.055, -0.07, 0.16), (0.03, -0.09, 0.24), n=6), [0.014, 0.013, 0.012, 0.011, 0.01, 0.008]))
    pal = tube([(0.03, 0.01, 0), (0.075, 0.03, 0.1), (0.1, 0.045, 0.2)], [0.014, 0.011, 0.008])
    hair = [round_cone(lerp((0.045, 0.017, 0.035), (0.098, 0.044, 0.19), t), tuple(np.array(lerp((0.045, 0.017, 0.035), (0.098, 0.044, 0.19), t)) + np.array([sx * 0.03, 0.02, 0.03])), 0.0075, 0.0055) for t in np.linspace(0, 1, 6) for sx in (-1, 1)]
    return join(0.003, ellipsoid((0, 0, 0), (0.055, 0.045, 0.045)), n, sh, mirror_x(blend(0.003, pal, *hair)))


@mouth("Stag Beetle Jaws", "Antler-like mandibles with inner prongs, wide open.", "obsidian", "#3a1f16", "beetle insect mandible", size=0.6)
def _(s):
    pts = bezier((0.035, 0, 0.0), (0.15, 0.01, 0.06), (0.17, 0.02, 0.2), (0.05, 0.03, 0.3), n=10)
    j = tube(pts, [0.036, 0.034, 0.031, 0.029, 0.026, 0.024, 0.021, 0.018, 0.014, 0.008])
    pr = [round_cone(pts[4], (pts[4][0] - 0.06, pts[4][1], pts[4][2] + 0.03), 0.02, 0.008), round_cone(pts[7], (pts[7][0] - 0.02, pts[7][1], pts[7][2] + 0.055), 0.015, 0.007), round_cone(pts[5], (pts[5][0] - 0.028, pts[5][1], pts[5][2] + 0.015), 0.015, 0.008)]
    return join(0.008, mirror_x(blend(0.006, j, *pr)), ellipsoid((0, 0, 0), (0.075, 0.055, 0.045)))


@mouth("Tarantula Fangs", "Furry chelicerae ending in long curved venom fangs.", "flesh", "#4a3528", "spider fangs venom", surf="fur", size=0.4)
def _(s):
    ch = mirror_x(blend(0.02, ellipsoid((0.042, 0.02, 0.04), (0.04, 0.05, 0.075)), ellipsoid((0.045, -0.005, 0.1), (0.032, 0.036, 0.035))))
    f = tube(bezier((0.046, -0.01, 0.12), (0.055, -0.04, 0.17), (0.045, -0.11, 0.16), (0.03, -0.14, 0.11), n=8), [0.019, 0.018, 0.017, 0.015, 0.013, 0.011, 0.009, 0.006])
    f = mirror_x(f)
    drop = sphere((0.03, -0.145, 0.1), 0.0115)
    return join(0.003, ch, pad(0.08, 0.03), (f, [(grow(f, 0.0015), "#150d0c")]), painted(drop, "#8fd03a"), painted(sphere((-0.03, -0.145, 0.1), 0.0115), "#8fd03a"))


@mouth("Petal Maw", "Four fanged petals split open around a deep throat.", "flesh", "#a2424a", "petal split alien", size=0.6)
def _(s):
    out = [pad(0.09, 0.04)]
    for i in range(4):
        a = PI / 4 + i * PI / 2
        lf = leaf([0.045, 0.075, 0.07, 0.045, 0.012], 0.2, 0.032, cup=-3.0, lean=1.6)
        inner = transform(leaf([0.03, 0.058, 0.053, 0.033, 0.008], 0.18, 0.02, cup=-3.0, lean=1.6), (0, -0.011, 0.008))
        t = [tooth((sx * w, 1.6 * z * z - 3 * w * w, z), (sx, -0.5, 0.35), 0.045, 0.0115) for z, w in ((0.06, 0.066), (0.105, 0.062), (0.15, 0.04)) for sx in (-1, 1)]
        petal = join(0.004, lf, (inner, [(grow(inner, 0.002), "#5a1420")]), *t)
        out.append(mv(mv(petal, (0, 0.045, 0.0), (-0.5, 0, 0)), rot=(0, 0, a)))
    return join(0.01, *out)


@mouth("Lolling Tongue", "Slack mouth with a very long tongue that curls at the tip.", "flesh", "#a85a5a", "tongue long", size=0.5)
def _(s):
    m, p = maw(0.09, 0.05, 0.05, 0.022, 0.035)
    pts = bezier((0, 0.0, 0.0), (0, 0.02, 0.16), (0.03, -0.2, 0.17), (0.05, -0.3, 0.1), n=12) + [(0.055, -0.34, 0.1), (0.055, -0.36, 0.13), (0.05, -0.345, 0.158), (0.045, -0.318, 0.158)]
    tg = blend(0.018, *[ellipsoid(tuple(np.array(a) * 0.5 + np.array(b) * 0.5), (0.042 * (1 - i / 22), 0.024, 0.024)) for i, (a, b) in enumerate(zip(pts, pts[1:]))], tube(pts, list(np.linspace(0.026, 0.013, len(pts)))))
    t = jaw_teeth(0.085, 0.05, 0.034, 6, 0.018, 0.0085, bottom=False, seed=s)
    return join(0.008, (m, p), (tg, [(grow(tg, 0.004), TONGUE)]), *t)


@mouth("Forked Tongue", "Tight scaly lips and a flicking two-pronged tongue.", "scales", "#5a7a3a", "snake serpent tongue", surf="fine_scales", size=0.4)
def _(s):
    lips = mirror_x(blend(0.012, tube([(0, 0.02, 0.04), (0.05, 0.018, 0.034), (0.09, 0.004, 0.01)], [0.022, 0.02, 0.015]), tube([(0, -0.02, 0.036), (0.05, -0.018, 0.03), (0.09, 0.0, 0.01)], [0.02, 0.018, 0.014])))
    tg = union(tube([(0, 0, 0.02), (0, 0.012, 0.11), (0, -0.006, 0.2)], [0.0135, 0.0125, 0.0115]), mirror_x(tube([(0, -0.006, 0.2), (0.022, 0.0, 0.26), (0.048, 0.03, 0.31)], [0.0115, 0.0095, 0.007])))
    return join(0.003, blend(0.01, lips, pad(0.1, 0.025, 0.05)), (tg, [(grow(tg, 0.002), "#2a1a2a")]))


@mouth("Baleen Curtain", "Wide filter-feeder mouth hung with bristly baleen plates.", "scales", "#46586a", "whale filter baleen", size=0.6)
def _(s):
    m, p = maw(0.18, 0.08, 0.06, 0.028, 0.045)
    b = []
    for i, x in enumerate(np.linspace(-0.145, 0.145, 19)):
        h = 0.078 * math.sqrt(1 - (x / 0.18) ** 2)
        q = box((float(x), 0.004, 0.04), (0.0052, h, 0.018), round_r=0.002)
        b.append((q, [(grow(q, 0.001), "#c9b78a")]))
    return join(0.002, (m, p), *b)


@mouth("Elder Tusks", "Pair of sweeping ivory tusks with cracked bases and gold bands.", "bone", "#e6dbc0", "tusk ivory mammoth", size=0.8, res=250)
def _(s):
    pts = bezier((0.07, -0.01, 0.0), (0.1, -0.12, 0.2), (0.2, 0.0, 0.42), (0.11, 0.17, 0.46), n=12)
    tk = mirror_x(tube(pts, list(np.linspace(0.042, 0.011, 12))))
    d = v3(pts[3]) - v3(pts[2])
    band = mirror_x(transform(cylinder((0, 0, -0.018), (0, 0, 0.018), 0.043, 0.005), pts[2], aim(tuple(map(float, d)))))
    gum = mirror_x(ellipsoid((0.07, -0.005, 0.0), (0.066, 0.062, 0.04)))
    return join(0.006, tk, (gum, [(grow(gum, 0.003), GUM)]), pad(0.09, 0.025, 0.05), (band, [(grow(band, 0.002), GOLD)]))


@mouth("Walrus Muzzle", "Puffy whisker pads over two straight hanging tusks.", "flesh", "#8a6a55", "walrus whiskers tusk", surf="skin", size=0.5)
def _(s):
    pads = mirror_x(blend(0.02, ellipsoid((0.052, 0.0, 0.035), (0.065, 0.055, 0.055))))
    hair = mirror_x(union(*[tube([(x, y, 0.07), (x * 1.35, y * 1.2 - 0.02, 0.11), (x * 1.6, y * 1.3 - 0.055, 0.125)], [0.0075, 0.0065, 0.0055]) for x in (0.035, 0.06, 0.085) for y in (0.02, -0.005, -0.03)]))
    tk = mirror_x(tube([(0.045, -0.03, 0.03), (0.05, -0.11, 0.055), (0.046, -0.25, 0.05)], [0.022, 0.019, 0.009]))
    return join(0.004, pads, hair, pad(0.1, 0.03, 0.06), (tk, [(grow(tk, 0.002), TOOTH)]))


@mouth("Bulldog Underbite", "Jutting lower jaw with two fangs that overlap the upper lip.", "flesh", "#6a7a4a", "orc underbite jaw", surf="skin", size=0.5)
def _(s):
    jaw = blend(0.03, tube([(-0.12, 0.01, 0.0), (-0.085, -0.03, 0.09), (0, -0.045, 0.125), (0.085, -0.03, 0.09), (0.12, 0.01, 0.0)], [0.04, 0.046, 0.05, 0.046, 0.04]), ellipsoid((0, -0.06, 0.08), (0.05, 0.045, 0.045)))
    up = tube([(-0.1, 0.055, 0.0), (0, 0.05, 0.07), (0.1, 0.055, 0.0)], [0.03, 0.034, 0.03])
    t = [tooth((x, 0.0, 0.122 - abs(x) * 0.35), (x * 1.0, 1, 0.12), 0.085, 0.0165) for x in (-0.058, 0.058)] + [tooth((x, -0.004, 0.135 - abs(x) * 0.25), (0, 1, 0.1), 0.032, 0.0105) for x in (-0.03, -0.01, 0.01, 0.03)]
    return join(0.005, jaw, up, ellipsoid((0, 0, 0), (0.12, 0.06, 0.05)), *t)


@mouth("Vertical Maw", "A sideways mouth that splits the body from top to bottom.", "flesh", "#8a3f4a", "vertical horror belly", size=0.6)
def _(s):
    m, p = maw(0.066, 0.18, 0.06, 0.024, 0.04)
    t = [tooth((sx * 0.055 * math.cos(math.asin(y / 0.185)), y, 0.04), (-sx, 0.0, 0.3), 0.052 * math.cos(y * 6), 0.0115) for sx, ys in ((1, np.linspace(-0.14, 0.14, 8)), (-1, np.linspace(-0.12, 0.12, 7))) for y in map(float, ys)]
    return join(0.004, (m, p), *t)


@mouth("Stitched Mouth", "Jagged seam pulled tight with leather cord.", "flesh", "#b09a80", "stitched ragdoll scarecrow", size=0.4)
def _(s):
    zig = [(x, 0.012 * (1 if i % 2 else -1), 0.034 - 0.6 * x * x) for i, x in enumerate(np.linspace(-0.13, 0.13, 9))]
    m = carve(blend(0.01, ellipsoid((0, 0, 0), (0.17, 0.065, 0.036)), tube(zig, [0.016] * 9)), 0.003, tube([(x, y, z + 0.018) for x, y, z in zig], [0.0055] * 9))
    st = union(*[tube([(x, 0.045, 0.02), (x, 0.0, 0.055 - 0.6 * x * x), (x, -0.045, 0.02)], [0.0065, 0.0075, 0.0065]) for x in np.linspace(-0.115, 0.115, 7)])
    return join(0.002, m, (st, [(grow(st, 0.0015), "#4a2f1e")]))


@mouth("Zipper Mouth", "Heavy metal zipper, half undone.", "metal", "#8d939c", "zipper robot doll", size=0.4)
def _(s):
    cloth = ellipsoid((0, 0, 0), (0.17, 0.05, 0.026))
    top, bot = [], []
    for i, x in enumerate(np.linspace(-0.15, 0.15, 19)):
        gap = max(0.0, x) * 0.24
        top.append(box((float(x), 0.013 + gap, 0.026), (0.0055, 0.015, 0.009), round_r=0.003))
        bot.append(box((float(x) + 0.008, -0.013 - gap, 0.026), (0.0055, 0.015, 0.009), round_r=0.003))
    slider = union(box((0.0, 0, 0.034), (0.02, 0.026, 0.012), round_r=0.006), torus((-0.035, 0, 0.042), 0.018, 0.006))
    hole = ellipsoid((0.11, 0, 0.022), (0.055, 0.024, 0.02))
    return join(0.0, (carve(cloth, 0.003, hole), [(grow(cloth, 0.002), "#3a2f38"), (grow(hole, 0.003), DARK)]), *top, *bot, slider)


@mouth("Bone Jaw", "Fleshless human-like jaw, teeth clenched.", "bone", "#d8cdb2", "skeleton skull undead", surf="bone", size=0.4)
def _(s):
    out = []
    for sg, k in ((1, 1.0), (-1, 0.95)):
        arc = [(0.095 * k * math.sin(a), sg * 0.034, 0.1 * math.cos(a) - 0.01) for a in np.linspace(-1.5, 1.5, 11)]
        out.append(tube(arc, [0.02] * 11))
        for a in np.linspace(-1.15, 1.15, 10):
            q = transform(box((0, 0, 0), (0.0092, 0.018, 0.0085), round_r=0.004), (0.098 * k * math.sin(a), sg * 0.0145, 0.104 * k * math.cos(a) - 0.01), (0, float(a), 0))
            out.append((q, [(grow(q, 0.001), WHITE)]))
    ram = mirror_x(tube([(0.095, -0.03, 0.0), (0.105, 0.02, -0.01), (0.1, 0.075, -0.012)], [0.02, 0.018, 0.016]))
    chin = ellipsoid((0, -0.058, 0.085), (0.034, 0.02, 0.022))
    return join(0.003, *out, ram, chin, ellipsoid((0, 0, 0), (0.095, 0.05, 0.03)))


@mouth("Speaker Grille", "Riveted grille with a throat-mic dial, for machines that talk.", "metal", "#565b63", "robot speaker grille", size=0.4)
def _(s):
    fr = carve(box((0, 0, 0.0), (0.15, 0.07, 0.036), round_r=0.016), 0.002, box((0, 0, 0.04), (0.125, 0.048, 0.026), round_r=0.01))
    bars = [transform(box((0, 0, 0), (0.123, 0.0055, 0.012), round_r=0.003), (0, float(y), 0.022), (0.5, 0, 0)) for y in np.linspace(-0.036, 0.036, 5)]
    riv = [sphere((sx * 0.138, sy * 0.058, 0.034), 0.0085) for sx in (-1, 1) for sy in (-1, 1)]
    dial = cylinder((0.1, 0, 0.02), (0.1, 0, 0.05), 0.022, 0.004)
    bk = box((0, 0, 0.012), (0.123, 0.046, 0.004))
    return join(0.0, fr, *bars, *riv, painted(dial, "#c23a2a"), (bk, [(grow(bk, 0.001), DARK)]))


@mouth("Tentacle Beard", "Lipless slit veiled by a dozen suckered feelers.", "slime", "#4f7a72", "octopus tentacle beard", size=0.7)
def _(s):
    m, p = maw(0.08, 0.026, 0.035, 0.018, 0.035)
    te = []
    for i in range(12):
        a = -2.9 + 2.6 * i / 11
        x, y = 0.095 * math.cos(a), 0.045 * math.sin(a) - 0.01
        L = 0.17 + 0.09 * ((i * 5) % 4) / 3
        q = bezier((x, y, 0.01), (x * 1.3, y - 0.02, 0.07), (x * 1.5, y - L * 0.6, 0.075), (x * 1.5 + 0.03 * ((i % 3) - 1), y - L, 0.05 + 0.03 * (i % 2)), n=8)
        te.append(tube(q, [0.022, 0.0205, 0.019, 0.017, 0.015, 0.013, 0.0105, 0.008]))
        te += [sphere((c[0], c[1], c[2] + 0.014), 0.0075) for c in q[2:6]]
    return join(0.005, (m, p), *te)


@mouth("Snap Trap", "Hinged leaf trap edged with interlocking spines.", "flesh", "#6f9a3f", "plant flytrap leaf", size=0.6)
def _(s):
    out = [round_cone((0, 0, -0.02), (0, 0, 0.06), 0.03, 0.024)]
    for sg in (1, -1):
        lobe = leaf([0.02, 0.105, 0.125, 0.1, 0.02], 0.2, 0.028, cup=-1.5 * 1, lean=0.8)
        red = transform(leaf([0.01, 0.085, 0.104, 0.08, 0.01], 0.18, 0.018, cup=-1.5, lean=0.8), (0, -0.009, 0.01))
        sp = [tooth((sx * w, 0.8 * z * z - 1.5 * w * w, z), (sx * 0.5, -0.5, 0.8 if z > 0.12 else 0.3), 0.05, 0.0085, "#d9e09a") for z, w in ((0.05, 0.105), (0.085, 0.122), (0.12, 0.122), (0.155, 0.1), (0.185, 0.065)) for sx in (-1, 1)] + [tooth((0, 0.8 * 0.04, 0.2), (0, -0.4, 1), 0.05, 0.0085, "#d9e09a")]
        out.append(mv(mv(join(0.003, lobe, (red, [(grow(red, 0.002), "#b8323f")]), *sp), rot=(-0.62, 0, 0)), (0, 0, 0.05), (0, 0, 0 if sg > 0 else PI)))
    return join(0.008, *out)
