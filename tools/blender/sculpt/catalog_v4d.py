"""v0.4 catalog, part d: tails, arms, legs and wings."""
from forms import *  # noqa: F401,F403
from forms import B, PI, math, np


def ends(p):
    """Last point and unit direction of a polyline."""
    d = v3(p[-1]) - v3(p[-2])
    return v3(p[-1]), d / np.linalg.norm(d)


ARM3 = [((0, 0, 0), 0.11), ((0, 0.05, -0.42), 0.08), ((0, -0.05, -0.78), 0.06)]
TAILQ = ((0, 0, 0), (0, 0.4, -0.12), (0, 0.8, -0.2), (0, 1.0, 0.12))


def feather(p, ang, L, w, t=0.02, tip=0.0, y=0.0):
    """Flat feather in the XZ plane from p, leaning ang from +Z towards +X."""
    o = SO([(-w * 0.3, 0.0), (w * 0.3, 0.0), (w * 0.95, L * 0.45), (w * (0.8 + tip), L * 0.85), (0, L), (-w * 0.75, L * 0.82), (-w * 0.9, L * 0.4)], 3)
    return TR(SL(o, t, 0.006), (p[0], y, p[1]), (0, ang, 0))


def membrane(tips, root, t=0.02, sag=0.16, r0=0.03, r1=0.011):
    """Webbed sheet between finger tips (x, z) fanned from root; returns (sheet, bones)."""
    pts = [root]
    for a, b in zip(tips, tips[1:]):
        pts.append(a)
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        pts.append((m[0] + (root[0] - m[0]) * sag, m[1] + (root[1] - m[1]) * sag))
    pts.append(tips[-1])
    bones = [TB([(root[0], 0, root[1]), ((root[0] + x) / 2, -0.02, (root[1] + z) / 2), (x, 0, z)], [r0, (r0 + r1) / 2, r1]) for x, z in tips]
    return SL(pts, t, 0.004), U(*bones)


# ================================================================ TAILS


@tailp("Monkey Curl", "Slim grasping tail rolled into a perfect spiral.", "flesh", "#7a5234", "monkey curl climb", surf="fur")
def _(s):
    q = bezier((0, 0, 0), (0, 0.3, -0.12), (0, 0.55, -0.2), (0, 0.72, 0.0), n=10) + [(0.0, 0.58 + r * math.cos(a), 0.05 + r * math.sin(a)) for r, a in ((0.17 - 0.125 * t, -0.1 + 9.5 * t) for t in np.linspace(0.05, 1, 28))]
    return TB(q, TP(0.07, 0.03, len(q)))


@tailp("Pig Corkscrew", "Pink springy twist that never straightens.", "flesh", "#f0a0a0", "pig curly cute farm", size=0.5, surf="skin")
def _(s):
    q = [(0, 0, 0)] + [(0.085 * math.sin(a), 0.05 + 0.032 * a, 0.085 * (1 - math.cos(a))) for a in np.linspace(0.2, 13, 42)]
    return TB(q, TP(0.042, 0.014, 43))


@tailp("Horse Switch", "Long flowing hair falls from a short dock.", "flesh", "#3a2820", "horse hair flowing pony", size=1.1)
def _(s):
    rng = np.random.default_rng(s)
    h = []
    for i in range(34):
        x, z = rng.uniform(-0.05, 0.05), rng.uniform(-0.03, 0.04)
        w = rng.uniform(-0.09, 0.09)
        h.append(TB(bezier((x, 0.1, z + 0.03), (x * 1.6, 0.38, 0.14 + z), (x * 2.4 + w * 0.6, 0.5 + z, -0.3), (x * 1.6 + w, 0.36 + rng.uniform(-0.1, 0.12), -0.72 - rng.uniform(0, 0.16)), n=9), [0.024, 0.03, 0.031, 0.031, 0.03, 0.028, 0.024, 0.019, 0.011]))
    return J(0.0, B(0.006, *h), Z(TB([(0, 0, 0), (0, 0.1, 0.03), (0, 0.2, 0.07)], [0.075, 0.07, 0.055]), "#8a5a3a"))


@tailp("Skunk Plume", "Raised fan of fur with twin white stripes.", "flesh", "#1c1a1c", "skunk stripe smelly", surf="fur", amp=1.7)
def _(s):
    p = bezier((0, 0, 0), (0, 0.3, 0.02), (0, 0.5, 0.35), (0, 0.32, 0.85), n=12)
    f = B(0.04, *[E(q, (r, r * 0.62, 0.1)) for q, r in zip(p, (0.06, 0.075, 0.1, 0.13, 0.16, 0.19, 0.21, 0.22, 0.215, 0.19, 0.14, 0.08))])
    st = M(TB([(0.02, 0.02, 0.05), (0.035, 0.3, 0.2), (0.075, 0.5, 0.4), (0.1, 0.5, 0.65), (0.05, 0.42, 0.95)], [0.035, 0.05, 0.075, 0.09, 0.05]))
    return f, [(st, "#f4f2ec")]


@tailp("Squirrel Question Mark", "Huge shaggy plume curling back over itself.", "flesh", "#a8582a", "squirrel bushy cute")
def _(s):
    rng = np.random.default_rng(s)
    q = bezier((0, 0, 0), (0, 0.3, -0.1), (0, 0.52, 0.3), (0, 0.3, 0.66), n=11) + [(0, 0.32, 0.86), (0, 0.48, 0.96), (0, 0.62, 0.88)]
    r = [0.045, 0.055, 0.065, 0.08, 0.09, 0.095, 0.1, 0.1, 0.1, 0.1, 0.095, 0.085, 0.065, 0.04]
    dk, lt = [], []
    for i in range(1, 14):
        d = v3(q[min(i + 1, 13)]) - v3(q[i - 1])
        d = d / np.linalg.norm(d)
        u = np.cross(d, v3((1, 0, 0)))
        for k in range(11):
            a = 2 * PI * (k + 0.5 * (i % 2)) / 11 + rng.uniform(-0.12, 0.12)
            n = v3((1, 0, 0)) * math.cos(a) * 0.75 + u * math.sin(a)
            p, L = v3(q[i]), r[i] * rng.uniform(1.9, 2.4)
            f = TB([T(p + n * r[i] * 0.4), T(p + n * r[i] * 1.1 + d * L * 0.3), T(p + n * r[i] * 1.5 + d * L * 0.85)], [r[i] * 0.42, r[i] * 0.34, 0.009])
            (lt if math.sin(a) < -0.55 else dk).append(f)
    return J(0.0, U(TB(q, r), *dk), Z(U(*lt), "#f0d0a0"))


@tailp("Bunny Puff", "Round ball of white fluff.", "flesh", "#f4f0ea", "rabbit cotton cute", size=0.4, surf="fur", amp=1.4)
def _(s):
    return B(0.02, S((0, 0.12, 0.03), 0.12), *[S((0.09 * x, 0.12 + 0.09 * y, 0.03 + 0.09 * z), 0.05) for x, y, z in fib(26)])


@tailp("Ringed Raccoon Tail", "Plump fur in seven alternating bands.", "flesh", "#8a8680", "raccoon lemur ring stripe", surf="fur", amp=1.3)
def _(s):
    p = bezier(*TAILQ, n=15)
    r = [0.065, 0.08, 0.1, 0.115, 0.125, 0.13, 0.135, 0.135, 0.135, 0.13, 0.125, 0.115, 0.1, 0.08, 0.045]
    return B(0.02, *[K(a, b, u, w) for a, b, u, w in zip(p, p[1:], r, r[1:])]), [(TR(disc((0, 0, 0), 0.2, 0.036), p[i], aim(T(v3(p[min(i + 1, 14)]) - v3(p[i - 1])))), "#1f1c1c") for i in (2, 4, 6, 8, 10, 12, 14)]


@tailp("Swallow Fork", "Two long blue streamers cross in flight.", "flesh", "#1c3a6a", "swallow bird fork feather", size=1.1)
def _(s):
    f = []
    for sg in (-1, 1):
        for i, (a, L, w) in enumerate(((0.08, 0.42, 0.06), (0.16, 0.5, 0.055), (0.24, 0.62, 0.05), (0.31, 1.0, 0.045))):
            q = feather((0, 0), sg * a, L, w, 0.022, y=0)
            f.append(TR(q, (0, 0.06, 0.012 * i), (-PI / 2 - 0.05, 0, 0)))
    wh = [(S((sg * 0.12, 0.42, 0.0), 0.05), "#f4f0e8") for sg in (-1, 1)]
    return J(0.0, tint(B(0.008, U(*f), E((0, 0.05, 0), (0.09, 0.14, 0.055))), *wh))


@tailp("Rooster Sickles", "Arched cascade of glossy green-black plumes.", "flesh", "#1f4a34", "rooster cock feather farm")
def _(s):
    f, h = [E((0, 0.05, 0.02), (0.09, 0.13, 0.09))], []
    for i, (x, h_, L) in enumerate(((0, 0.75, 0.75), (0.05, 0.66, 0.7), (-0.05, 0.66, 0.68), (0.09, 0.52, 0.62), (-0.09, 0.52, 0.6), (0.03, 0.42, 0.45), (-0.03, 0.4, 0.42), (0.11, 0.32, 0.45), (-0.11, 0.32, 0.45))):
        q = bezier((x * 0.5, 0.05, 0.03), (x, 0.12, h_), (x * 1.6, L * 0.75, h_ * 1.25), (x * 2.0, L, h_ * 0.35), n=12)
        f.append(TR(TB([(a[0] / 0.42, a[1], a[2]) for a in q], [0.034 * math.sin(PI * (k + 1.5) / 14) ** 0.7 + 0.008 for k in range(12)]), scale=(0.42, 1.0, 1.0)))
    sd = [E((sg * 0.07, 0.1 + 0.02 * j, 0.03 - 0.02 * j), (0.02, 0.1, 0.03), (-0.5, 0, 0)) for sg in (-1, 1) for j in range(3)]
    return J(0.0, U(*f), Z(U(*sd), "#c8541e"))


@tailp("Lyre Plumes", "Two curved harp arms with a veil of filigree.", "flesh", "#8a5a34", "lyrebird bird elegant fan", size=1.2, res=210)
def _(s):
    ar = M(TB(bezier((0.02, 0.05, 0), (0.5, 0.1, 0.35), (0.12, 0.2, 0.75), (0.42, 0.25, 1.0), n=16), [0.022] + [0.036] * 12 + [0.04, 0.045, 0.02]))
    st = (U(*[BX((0, 0.1, z), (0.6, 0.4, 0.02)) for z in np.linspace(0.12, 0.95, 9)]), "#e0b880")
    fl = [TB(bezier((0, 0.05, 0), (x * 0.25, 0.12, 0.4), (x * 0.7, 0.18, 0.65), (x, 0.24, 0.82 - abs(x) * 0.3), n=8), TP(0.014, 0.0085, 8)) for x in np.linspace(-0.26, 0.26, 11)]
    bb = [TB([T(v3((x * k * 0.75, 0.16, 0.7 * k + 0.05))), T(v3((x * k * 0.75 + sg * 0.035, 0.17, 0.7 * k + 0.1)))], [0.0085, 0.0075]) for x in np.linspace(-0.26, 0.26, 11)[::2] for k in () for sg in (-1, 1)]
    return J(0.0, tint(ar, st), Z(U(*fl, *bb), "#efe6d2"), E((0, 0.04, 0.0), (0.08, 0.1, 0.07)))


@tailp("Stingray Whip", "Flat wing-like base trailing a barbed lash.", "slime", "#4a5a66", "ray stingray poison sea", size=1.2, res=210)
def _(s):
    p = bezier((0, 0.05, 0), (0, 0.5, 0.02), (0, 0.85, 0.12), (0, 1.2, -0.05), n=16)
    b = warp(flat(SO([(0, -0.03), (0.13, 0.04), (0.22, 0.18), (0.1, 0.3), (0, 0.4), (-0.1, 0.3), (-0.22, 0.18), (-0.13, 0.04)], 4), 0, 0.022, 0.014), lambda P: np.stack([P[:, 0], P[:, 1], P[:, 2] - 1.6 * P[:, 0] ** 2], 1), 0.09)
    br = [K(p[7], T(v3(p[7]) + v3((0, 0.17, 0.09))), 0.018, 0.0075)] + [K(T(v3(p[7]) + v3((0, 0.17 * k, 0.09 * k))), T(v3(p[7]) + v3((0, 0.17 * k - 0.03, 0.09 * k + 0.024))), 0.0095, 0.0065) for k in (0.35, 0.6, 0.82)]
    sp = [(E((x, y, 0.03 + 1.6 * x * x), (0.022, 0.022, 0.03)), "#a8d0e0") for x, y in ((0.07, 0.1), (-0.07, 0.1), (0.13, 0.17), (-0.13, 0.17), (0.05, 0.22), (-0.05, 0.22))]
    return J(0.0, tint(B(0.03, b, TB(p, TP(0.05, 0.011, 16)), E((0, 0, 0), (0.07, 0.08, 0.05))), *sp), Z(U(*br), "#ece2c8"))


@tailp("Lobster Fan Tail", "Armoured segments curling into five paddles.", "chitin", "#b03020", "lobster crab sea armour", surf="chitin")
def _(s):
    p = bezier((0, 0, 0), (0, 0.3, 0.1), (0, 0.62, 0.05), (0, 0.72, -0.25), n=8)
    sg = [TR(E((0, 0, 0), (0.15 - 0.01 * i, 0.1 - 0.006 * i, 0.075)), q, aim(T(v3(p[min(i + 1, 7)]) - v3(p[max(i - 1, 0)])))) for i, q in enumerate(p)]
    e, d = ends(p)
    pd = [TR(E((0, 0, 0.13), (0.06, 0.018, 0.14)), T(e), T(v3(aim(T(d))) + v3((0, 0, 0)))) if a == 0 else TR(TR(E((0, 0, 0.13), (0.058, 0.018, 0.13)), rot=(0, a, 0)), T(e), aim(T(d))) for a in (0, 0.6, -0.6, 1.15, -1.15)]
    fr = [TR(TR(TB([(0, -0.02, 0.05), (0, -0.026, 0.24)], [0.011, 0.0085]), rot=(0, a, 0)), T(e), aim(T(d))) for a in (0, 0.6, -0.6, 1.15, -1.15)]
    lg = M(U(*[TB([(0.1, q[1], q[2] - 0.05), (0.17, q[1] + 0.02, q[2] - 0.13)], [0.02, 0.011]) for q in p[1:6]]))
    return J(0.004, B(0.004, *sg, *pd, lg), Z(U(*fr), "#f08a5a"))


@tailp("Earwig Pincers", "Jointed plates ending in crossed callipers.", "chitin", "#5a2a14", "earwig insect pincer")
def _(s):
    sg = [E((0, 0.05 + 0.1 * i, -0.004 * i * i), (0.115 - 0.004 * i, 0.075, 0.075 - 0.002 * i)) for i in range(6)]
    pn = M(B(0.008, TB(bezier((0.05, 0.6, -0.1), (0.2, 0.68, -0.1), (0.22, 0.92, -0.08), (-0.03, 1.02, -0.06), n=11), TP(0.04, 0.012, 11)), *[K((0.125, 0.72 + 0.05 * i, -0.095), (0.085, 0.72 + 0.05 * i, -0.095), 0.015, 0.008) for i in range(3)]))
    return J(0.002, B(0.004, *sg), Z(pn, "#c8782a"))


@tailp("Mayfly Bristles", "Three hair-fine banded filaments.", "chitin", "#c8b88a", "mayfly insect thin delicate", size=1.2, res=210)
def _(s):
    b = [E((0, 0.03 + 0.075 * i, 0.0), (0.06 - 0.008 * i, 0.055, 0.055 - 0.008 * i)) for i in range(4)]
    f = [TB(bezier((0, 0.25, 0), (x * 0.2, 0.55, 0.1), (x * 0.7, 0.85, 0.16), (x, 1.15, z), n=14), TP(0.017, 0.0085, 14)) for x, z in ((0, 0.3), (0.3, 0.12), (-0.3, 0.12))]
    bd = [(BX((0, y, 0.1), (0.5, 0.018, 0.5)), "#4a3420") for y in np.linspace(0.32, 1.1, 10)]
    return tint(B(0.006, *b, *f), *bd)


@tailp("Firefly Lantern", "Segmented abdomen glowing yellow-green.", "chitin", "#2a2420", "firefly glow insect light", size=0.8)
def _(s):
    p = bezier((0, 0, 0), (0, 0.25, 0.02), (0, 0.5, -0.05), (0, 0.62, -0.28), n=8)
    r = (0.09, 0.115, 0.135, 0.145, 0.145, 0.135, 0.11, 0.07)
    sg = [TR(E((0, 0, 0), (a, a * 0.85, 0.06)), q, aim(T(v3(p[min(i + 1, 7)]) - v3(p[max(i - 1, 0)])))) for i, (q, a) in enumerate(zip(p, r))]
    return J(0.0, B(0.005, *sg[:4]), Z(B(0.005, *sg[4:]), "#d8f03a"), M(E((0.06, 0.16, 0.13), (0.075, 0.24, 0.014), (-0.1, 0.45, -0.2))))


@tailp("Silk Spinneret", "Spider abdomen drawing out a coil of thread.", "chitin", "#3a3040", "spider silk web thread", size=0.9)
def _(s):
    b = B(0.02, E((0, 0.24, 0.02), (0.17, 0.24, 0.16)), TB([(0, 0, 0), (0, 0.1, 0)], [0.05, 0.05]), *[K((x, 0.42, -0.03), (x * 1.3, 0.53, -0.06), 0.03, 0.014) for x in (-0.05, 0, 0.05)])
    mk = [(flat([(0, 0.12), (0.06, 0.2), (0.02, 0.24), (0.07, 0.36), (0, 0.32), (-0.07, 0.36), (-0.02, 0.24), (-0.06, 0.2)], 0.16, 0.08), "#e8483a")]
    q = [(0, 0.52, -0.06), (0, 0.6, -0.02)] + [(0.07 * math.sin(a), 0.62 + 0.022 * a, -0.02 + 0.07 * math.cos(a) - 0.07) for a in np.linspace(0, 16, 60)]
    return J(0.0, tint(b, *mk), Z(TB(q, [0.0105] * len(q)), "#f0f0f4"))


@tailp("Snake-Headed Tail", "The tail bites back.", "scales", "#5a7a34", "snake chimera living bite", surf="scales")
def _(s):
    p = bezier((0, 0, 0), (0, 0.45, -0.3), (0, 0.95, 0.0), (0, 0.62, 0.42), n=17)
    e, d = ends(p)
    hd = MV(J(0.002, V(B(0.02, E((0, 0, 0.05), (0.075, 0.055, 0.095)), E((0, 0.0, 0.0), (0.05, 0.05, 0.05))), 0.004, BX((0, -0.016, 0.13), (0.1, 0.009, 0.07))), *[Z(S((sg * 0.055, 0.032, 0.05), 0.019), "#f8d030") for sg in (-1, 1)], *[Z(S((sg * 0.068, 0.036, 0.055), 0.0085), INK) for sg in (-1, 1)], *[tooth((sg * 0.03, -0.008, 0.125), (0, -1, 0.1), 0.05, 0.0095, WHITE) for sg in (-1, 1)], Z(TB([(0, -0.02, 0.09), (0, -0.03, 0.2), (0.02, -0.03, 0.24)], [0.0095, 0.0085, 0.007]), "#d0284a")), T(e), aim(T(d)))
    return J(0.006, TB(p, TP(0.11, 0.055, 17)), hd)


@tailp("Grabbing Hand Tail", "Long furry whip with a clever little hand.", "flesh", "#7a5a7a", "hand grab weird prehensile", surf="fur")
def _(s):
    p = bezier((0, 0, 0), (0, 0.45, -0.3), (0, 0.8, 0.05), (0, 0.72, 0.42), n=15)
    q = E((0, 0.71, 0.47), (0.055, 0.03, 0.055))
    f = [finger((x, 0.705, 0.505), (x * 7, 0.0, 1), L, 0.0185, 0.35, "#2a1a2a") for x, L in ((-0.04, 0.15), (-0.013, 0.175), (0.014, 0.175), (0.04, 0.15))] + [finger((0.045, 0.7, 0.45), (1.1, -0.2, 0.45), 0.12, 0.019, 0.3, "#2a1a2a")]
    return J(0.01, B(0.02, TB(p, TP(0.075, 0.034, 15)), q), *f)


@tailp("Devil Spade", "Smooth red whip with a sharp heart-shaped tip.", "flesh", "#b0201c", "devil demon spade", surf="skin")
def _(s):
    p = bezier((0, 0, 0), (0, 0.55, -0.45), (0, 0.95, 0.15), (0, 0.7, 0.72), n=18)
    e, d = ends(p)
    sp = TR(SL([(0, 0.24), (0.05, 0.12), (0.115, 0.03), (0.09, -0.035), (0.025, 0.02), (-0.025, 0.02), (-0.09, -0.035), (-0.115, 0.03), (-0.05, 0.12)], 0.04, 0.012), T(e), aim(T(d)), 1.6)
    return J(0.01, TB(p, TP(0.07, 0.022, 18)), Z(sp, "#4a0c10"))


@tailp("Comet Trail", "Ribbons of starlight fan out behind a glowing core.", "glow", "#4a8af0", "comet star space magic")
def _(s):
    cs = {"#4a8af0": [], "#8ad0ff": [], "#b08aff": []}
    for i, a in enumerate(np.linspace(0, 2 * PI, 10)[:-1]):
        x, z = math.cos(a), math.sin(a)
        e = 0.85 + 0.2 * ((i * 5) % 3) / 2
        cs[list(cs)[i % 3]].append(TB(bezier((0.03 * x, 0.1, 0.03 * z), (0.12 * x, 0.35, 0.1 * z), (0.12 * x - 0.08 * z, 0.6, 0.1 * z + 0.08 * x), (0.32 * x, e, 0.26 * z + 0.05), n=11), [0.03, 0.034, 0.035, 0.033, 0.031, 0.028, 0.025, 0.021, 0.017, 0.013, 0.009]))
    st = TR(U(SL(star(5, 0.17, 0.075), 0.07, 0.018)), (0, 0.08, 0.0), (0.0, 0, 0))
    pl = [TR(SL(star(4, 0.05, 0.016), 0.022, 0.004), p, (0.2, 0.3 * i, 0.5)) for i, p in enumerate(((0.22, 0.73, 0.02), (-0.2, 0.72, 0.1), (0.02, 0.78, 0.24), (0.05, 0.75, -0.17), (0.0, 0.95, 0.05)))]
    ln = [TB([p, (p[0] * 0.55, 0.42, p[2] * 0.55), (0, 0.1, 0)], [0.0085, 0.0075, 0.0085]) for p in ((0.22, 0.73, 0.02), (-0.2, 0.72, 0.1), (0.02, 0.78, 0.24), (0.05, 0.75, -0.17), (0.0, 0.95, 0.05))]
    return J(0.0, *[Z(U(*v), c) for c, v in cs.items()], Z(U(st, S((0, 0.05, 0), 0.085), *pl, *ln), "#ffe88a"))


@tailp("Kite String Bows", "Paper bows tied along a fluttering string.", "flesh", "#f0f0ea", "kite bow ribbon cute", size=1.1, res=210)
def _(s):
    p = [(0.06 * math.sin(t * 9), 1.05 * t, 0.12 * math.sin(t * 6)) for t in np.linspace(0, 1, 24)]
    bw = []
    for i, c in zip((4, 9, 14, 19), ("#e8384a", "#f8c030", "#3a9ae0", "#4ab85a")):
        q = U(*[TR(E((0.075, 0, 0), (0.07, 0.022, 0.05)), rot=(0, sg * 0.15 + (PI if sg < 0 else 0), 0)) for sg in (-1, 1)], S((0, 0, 0), 0.028), *[TB([(0, 0, 0), (sg * 0.035, 0.02, -0.07), (sg * 0.055, 0.03, -0.12)], [0.013, 0.017, 0.016]) for sg in (-1, 1)])
        bw.append(Z(TR(q, p[i], (0.2, 0.3 * (-1) ** i, 0.4 * (-1) ** i)), c))
    kt = TR(U(flat([(0, 0.17), (0.115, 0.03), (0, -0.14), (-0.115, 0.03)], 0, 0.012, 0.003)), T(v3(p[-1]) + v3((0, 0.1, 0.02))), (0.3, 0, 0.1))
    cr = TR(U(BX((0, 0.015, 0.014), (0.0095, 0.15, 0.007)), BX((0, 0.03, 0.014), (0.108, 0.0095, 0.007))), T(v3(p[-1]) + v3((0, 0.1, 0.02))), (0.3, 0, 0.1))
    return J(0.0, Z(U(TB(p, [0.0115] * 24), S((0, 0, 0), 0.036)), "#e8e0c8"), *bw, Z(kt, "#8a4ad0"), Z(cr, "#f8e8a0"))


@tailp("Witch's Broom", "Bound twigs sweep the floor clean.", "bone", "#c89a4a", "broom witch magic twigs", size=1.1)
def _(s):
    rng = np.random.default_rng(s)
    h = TB([(0, 0, 0), (0.01, 0.3, -0.03), (0, 0.6, -0.02)], [0.036, 0.032, 0.036])
    tw = [TB([(x * 0.3, 0.55, -0.02 + z * 0.3), (x, 0.75, -0.02 + z), (x * 1.25, 1.05 + rng.uniform(-0.06, 0.07), -0.05 + z * 1.2)], [0.017, 0.019, 0.009]) for x, z in scatter(s, 42, 0.125, 0.125, 0.018)]
    bd = [TR(TO((0, 0, 0), r, 0.0115), (0, y, -0.02), (PI / 2, 0, 0)) for y, r in ((0.585, 0.056), (0.61, 0.064), (0.7, 0.108))]
    return J(0.0, U(*tw), Z(h, "#6a4428"), Z(U(*bd), "#a82a2a"))


@tailp("Wrecking Ball Chain", "Heavy links drag a dented iron ball.", "metal", "#4a4c52", "chain ball iron heavy")
def _(s):
    p = bezier((0, 0, 0), (0, 0.3, 0.02), (0, 0.55, -0.1), (0, 0.72, -0.28), n=9)
    b = V(S((0, 0.8, -0.42), 0.17), 0.006, *[S((0.17 * x, 0.8 + 0.17 * y, -0.42 + 0.17 * z), 0.045) for x, y, z in ((0.8, 0.4, 0.3), (-0.6, -0.5, 0.5), (0.2, 0.9, -0.2))])
    return J(0.0, Z(U(chain(p, 0.042, 0.0165), S((0, 0, 0), 0.055)), "#9aa0a8"), U(b, TR(TO((0, 0, 0), 0.036, 0.016), (0, 0.735, -0.285), (0, PI / 2, 0))))


@tailp("Unplugged Cord", "Rubber flex ending in a three-pin plug.", "obsidian", "#2a2a2e", "plug electric cord robot")
def _(s):
    p = [(0.09 * math.sin(t * 8), 0.8 * t, 0.12 * math.sin(t * 5) - 0.05 * t) for t in np.linspace(0, 1, 26)]
    e, d = ends(p)
    pl = MV(J(0.0, U(K((0, 0, 0), (0, 0, 0.05), 0.036, 0.055), BX((0, 0, 0.085), (0.075, 0.055, 0.04), round_r=0.022)), Z(U(*[BX((x, y, 0.16), (0.012, 0.007 if y < 0 else 0.014, 0.05), round_r=0.003) for x, y in ((-0.036, -0.012), (0.036, -0.012), (0, 0.027))]), BRASS)), T(e), aim(T(d)))
    rl = [TR(TO((0, 0, 0), 0.036, 0.0085), T(e - d * 0.022 * i), aim(T(d))) for i in range(5)]
    return J(0.0, U(TB(p, [0.03] * 26), S((0, 0, 0), 0.06), *rl), pl)


@tailp("Ship's Screw", "Brass propeller churning at the end of a shaft.", "metal", "#5a6270", "propeller ship submarine")
def _(s):
    sh = U(TB([(0, 0, 0), (0, 0.25, -0.02), (0, 0.6, -0.02)], [0.085, 0.055, 0.045]), *[TR(TO((0, 0, 0), 0.06, 0.014), (0, y, -0.02), (PI / 2, 0, 0)) for y in (0.25, 0.5)], SL([(0, 0.05), (0.02, 0.18), (-0.02, 0.18)], 0.02))
    hb = U(E((0, 0.66, -0.02), (0.07, 0.11, 0.07)), *[TR(TR(E((0, 0, 0.17), (0.085, 0.017, 0.14)), rot=(0, 0, 0.6)), (0, 0.66, -0.02), (0, a, 0)) for a in np.linspace(0, 2 * PI, 5)[:-1]])
    fn = [TR(BX((0, 0, 0), (0.012, 0.09, 0.09), round_r=0.005), (sg * 0.0, 0.12, sg * 0.09)) for sg in (-1, 1)]
    return J(0.0, U(sh, *fn), Z(hb, "#c8963a"))


@tailp("Flowering Vine", "Leafy creeper blossoming at every bend.", "flesh", "#5a8a3a", "vine flower plant garden")
def _(s):
    p = [(0.07 * math.sin(t * 9), t, -0.18 * math.sin(t * 3.4) + 0.25 * t * t) for t in np.linspace(0, 1, 24)]
    lv = [MV(Z(leaf([0.01, 0.045, 0.048, 0.03, 0.005], 0.13, 0.02, cup=3), "#6aa84a"), p[i], (0.3, (1.2 if k % 2 else -1.2), 0.2 * k)) for k, i in enumerate((3, 6, 10, 14, 18, 21))]
    fl = []
    for i, c in ((5, "#f07ab0"), (12, "#f8f0f8"), (19, "#f07ab0"), (23, "#c84af0")):
        a = v3(p[i]) + v3((0, 0, 0.05))
        fl += [Z(U(*[E(T(a + v3((x, y, 0.004))), (0.036, 0.024, 0.0125), (0, -0.35, math.atan2(y, x))) for x, y, _ in RG(5, 0.04)]), c), Z(S(T(a + v3((0, 0, 0.008))), 0.02), "#f8c82a")]
    td = TB([p[9]] + [T(v3(p[9]) + v3((0.05 + 0.03 * math.cos(a), 0.01 * a, 0.05 + 0.03 * math.sin(a)))) for a in np.linspace(0, 9, 18)], [0.0095] * 19)
    return J(0.0, U(TB(p, TP(0.05, 0.016, 24)), td), *lv, *fl)


@tailp("Pangolin Plates", "Broad overlapping scales, sharp as roof tiles.", "scales", "#8a6a42", "pangolin scales armour", size=1.0)
def _(s):
    p = bezier((0, 0, 0), (0, 0.4, -0.05), (0, 0.8, -0.25), (0, 1.02, -0.02), n=13)
    out = [TB(p, [0.1, 0.12, 0.125, 0.125, 0.12, 0.11, 0.1, 0.09, 0.08, 0.068, 0.056, 0.042, 0.025])]
    for i in range(12):
        r = (0.12, 0.13, 0.135, 0.13, 0.12, 0.11, 0.1, 0.09, 0.08, 0.066, 0.052, 0.036)[i]
        d = v3(p[i + 1]) - v3(p[i])
        rt = aim(T(d))
        for a in np.linspace(0, 2 * PI, 8)[:-1] + (i % 2) * PI / 7:
            q = TR(SL(SO([(-0.05, -0.02), (0.05, -0.02), (0.052, 0.045), (0, 0.115), (-0.052, 0.045)], 2), 0.021, 0.006), (0, r * 0.93, 0.0), (0.2, 0, 0), max(r / 0.135, 0.42))
            out.append(TR(TR(q, rot=(0, 0, a)), p[i], rt))
    return U(*out)


@tailp("Bottle Rocket", "Fireworks strapped on with the fuse lit.", "flesh", "#c82a2a", "firework rocket party explosive")
def _(s):
    st = TB([(0, 0, 0), (0, 0.4, -0.05), (0, 0.72, -0.02)], [0.06, 0.036, 0.024])
    rk = []
    for x, z, c, sg in ((0.075, 0.03, "#2a5ad0", 0.15), (-0.075, 0.03, "#c82a2a", -0.15), (0, -0.09, "#f0b82a", 0.0)):
        q = J(0.0, tint(Z(C((0, 0, 0), (0, 0, 0.3), 0.055, 0.005), c), (TB(helix(0.055, 0.055, 0, 0.3, 2, 26), [0.022] * 26), "#f8f4e8")), Z(K((0, 0, 0.3), (0, 0, 0.42), 0.055, 0.009), "#f8f4e8"), Z(TB([(0, 0, 0.0), (0, 0.02, -0.07)], [0.012, 0.0105]), INK))
        rk.append(MV(q, (x, 0.48, z), (-PI / 2, 0, -sg)))
    sp = [K((0, 0.42, -0.02), T(v3((0, 0.42, -0.02)) + v3((x, -0.06, z)) * 1.0), 0.014, 0.0075) for x, z in ()]
    tp = [TR(TO((0, 0, 0), 0.115, 0.013), (0, y, -0.01), (PI / 2, 0, 0)) for y in (0.55, 0.7)]
    fs = [flame((x, 0.4, z - 0.04), 0.1, 0.022) for x, z in ((0.075, 0.03), (-0.075, 0.03))]
    return J(0.0, Z(U(st), WOOD), *rk, Z(U(*tp), "#8a8f98"), Z(U(*fs), FIRE))


@tailp("Slinky Coil", "Loose metal spring that walks down stairs.", "metal", "#a8b0ba", "spring coil toy metal", size=1.1, res=220)
def _(s):
    n = 230
    q = []
    for t in np.linspace(0, 1, n):
        a = t * 15 * 2 * PI
        c = v3((0, 0.98 * t, 0.42 * math.sin(PI * t) - 0.05))
        d = v3((0, 0.98, 0.42 * PI * math.cos(PI * t)))
        d = d / np.linalg.norm(d)
        u = np.cross(d, v3((1, 0, 0)))
        q.append(T(c + (v3((1, 0, 0)) * math.cos(a) + u * math.sin(a)) * 0.115))
    return U(TB(q, [0.0145] * n), TB([(0, 0, 0), (0.06, 0.0, -0.03), q[0]], [0.05, 0.03, 0.0145]))


@tailp("Patchwork Sock Tail", "Stuffed sock puppet tail with a wagging tongue.", "flesh", "#7ab0c8", "sock puppet patch toy cute")
def _(s):
    p = bezier((0, 0, 0), (0, 0.4, -0.25), (0, 0.8, -0.2), (0, 0.85, 0.22), n=14)
    b = displace(B(0.03, TB(p, TP(0.075, 0.095, 14)), E((0, 0.83, 0.28), (0.1, 0.13, 0.095))), 0.0035, ridge_pattern((0, 1, 0.3), 0.025, 1))
    st = [(TR(disc((0, 0, 0), 0.2, 0.034), p[i], aim(T(v3(p[i + 1]) - v3(p[i - 1])))), c) for i, c in ((2, "#e85a4a"), (5, "#f8d84a"), (8, "#e85a4a"), (11, "#f8d84a"))]
    ey = [Z(U(C((sg * 0.05, 0.8, 0.36), (sg * 0.055, 0.8, 0.385), 0.034, 0.006)), c) for sg, c in ((-1, "#f4f4f0"), (1, "#2a2a30"))]
    mt = E((0, 0.95, 0.255), (0.08, 0.06, 0.018))
    tg = TB([(0, 0.93, 0.25), (0, 0.99, 0.235), (0, 1.02, 0.17)], [0.022, 0.026, 0.024])
    return J(0.0, cut(tint(b, *st), 0.004, mt, "#7a1f2a"), *ey, Z(tg, "#f07a8a"))


# ================================================================= ARMS


@armp("Sloth Hook Arm", "Very long shaggy arm with three curved hooks.", "flesh", "#8a7a5e", "sloth slow claw climb", surf="fur", amp=1.4, size=1.1)
def _(s):
    a = B(0.03, TB([(0, 0, 0), (0.03, 0.06, -0.45), (0, -0.05, -0.88)], [0.1, 0.085, 0.07]), E((0, -0.07, -0.92), (0.065, 0.05, 0.07)))
    c = [Z(BZ((x, -0.08, -0.95), (x * 1.2, -0.09, -1.1), (x * 1.2, -0.2, -1.18), (x * 1.1, -0.27, -1.06), 0.022, 0.009, 9), "#e0d4b8") for x in (-0.042, 0, 0.042)]
    return J(0.004, a, *c)


@armp("Tiny Tyrant Arm", "Comically small two-clawed arm.", "scales", "#6a7a3a", "dinosaur tiny funny", surf="scales", size=0.5)
def _(s):
    a = B(0.02, TB([(0, 0, 0), (0.03, 0.05, -0.17), (0.02, -0.1, -0.27)], [0.075, 0.05, 0.036]), E((0.02, -0.12, -0.29), (0.034, 0.036, 0.03)))
    return J(0.004, a, *[finger((0.02 + x, -0.14, -0.3), (x * 8, -0.8, -0.6), 0.11, 0.0165, 0.25, "#e8dcc0") for x in (-0.018, 0.018)])


@armp("Boxing Glove Arm", "Wrapped wrist and one enormous red glove.", "flesh", "#a8785a", "boxing glove fight punch", surf="skin")
def _(s):
    a, _i = organic_limb(dict(joints=ARM3, muscle=[1.4, 1.2]), s)
    g = B(0.03, E((0, -0.09, -0.92), (0.125, 0.15, 0.13)), E((0, -0.06, -1.0), (0.105, 0.12, 0.09)))
    th = B(0.01, E((-0.11, -0.13, -0.88), (0.045, 0.085, 0.055), (0, 0, 0.2)))
    cf = U(C((0, -0.045, -0.7), (0, -0.05, -0.81), 0.088, 0.012))
    lc = [TB([(sg * 0.02, -0.135, -0.72 - 0.026 * i), (-sg * 0.02, -0.137, -0.733 - 0.026 * i)], [0.0068, 0.0068]) for i in range(3) for sg in (-1, 1)]
    return J(0.0, a, Z(U(V(g, 0.006, TO((0, -0.1, -0.93), 0.16, 0.006, (PI / 2 - 0.3, 0, 0))), th), "#c8201e"), Z(cf, "#f0ece4"), Z(U(*lc), "#f8f8f4"))


@armp("Chainsaw Arm", "Forearm replaced by a roaring orange chainsaw.", "bone", "#e0641a", "chainsaw tool machine horror", size=1.2, res=210)
def _(s):
    up = U(S((0, 0, 0), 0.115), C((0, 0, -0.05), (0, 0.02, -0.34), 0.065, 0.01), S((0, 0.02, -0.36), 0.085))
    bd = U(BX((0, 0.0, -0.5), (0.085, 0.13, 0.12), round_r=0.03), TB([(0, 0.1, -0.42), (0, 0.2, -0.46), (0, 0.2, -0.58), (0, 0.1, -0.6)], [0.02] * 4))
    o = [(0.065 * math.cos(a) * -1, -0.6) for a in ()]
    br = TR(SL([(-0.06, -0.58), (0.06, -0.58), (0.062, -1.06), (0.045, -1.11), (0, -1.13), (-0.045, -1.11), (-0.062, -1.06)], 0.026, 0.005), rot=(0, 0, PI / 2))
    pt = [(0.066, z) for z in np.linspace(-0.62, -1.06, 11)] + [(0.05, -1.12), (0.0, -1.145), (-0.05, -1.12)] + [(-0.066, z) for z in np.linspace(-1.06, -0.62, 11)]
    ch = [BX((0, y, z), (0.018, 0.018, 0.018), round_r=0.004) for y, z in pt] + [K((0, y, z), (0, y * 1.36, z - (0.03 if abs(y) < 0.052 else 0.0)), 0.012, 0.0075) for y, z in pt]
    ex = C((0.085, 0.04, -0.46), (0.13, 0.04, -0.46), 0.022, 0.004)
    return J(0.0, Z(up, "#4a4e56"), bd, Z(br, "#e8eef2"), Z(U(*ch, ex), "#2c2c30"), Z(U(*[BX((0.086, -0.05, -0.46 - 0.025 * i), (0.004, 0.04, 0.007)) for i in range(4)]), INK))


@armp("Drill Arm", "Hydraulic arm spinning a spiral cone.", "metal", "#6a7078", "drill mining robot machine", size=1.1)
def _(s):
    up = U(S((0, 0, 0), 0.12), C((0, 0, -0.05), (0, 0.03, -0.38), 0.05, 0.008), M(C((0.075, 0, -0.06), (0.06, 0.03, -0.38), 0.022, 0.004)), S((0, 0.03, -0.4), 0.085), C((0, 0.03, -0.42), (0, 0.0, -0.62), 0.11, 0.014))
    dr = K((0, 0, -0.64), (0, -0.03, -1.06), 0.12, 0.013)
    th = TB([(x, y - 0.075 * ((-z - 0.64) / 0.42) * 0.4, z) for x, y, z in helix(0.122, 0.015, -0.65, -1.05, 4.5, 80)], TP(0.024, 0.011, 80))
    st = [(Shape(lambda P: np.abs(((P[:, 2] + P[:, 0]) * 9) % 1 - 0.5) * 0.11 - 0.0275, v3((-0.12, -0.1, -0.54)), v3((0.12, 0.16, -0.48))), INK)]
    return J(0.0, tint(up, (C((0, 0.03, -0.47), (0, 0.02, -0.56), 0.13), "#e8b020"), *st), Z(U(dr, th), "#b8bec6"))


@armp("Toy Grabber Arm", "Telescoping lattice with a three-prong claw.", "metal", "#d83a4a", "grabber claw arcade toy", size=1.1)
def _(s):
    sc = []
    n = 5
    for i in range(n):
        z0, z1 = -0.1 - 0.14 * i, -0.24 - 0.14 * i
        for sg in (-1, 1):
            sc.append(TR(BX((0, 0, 0), (0.0115, 0.0195, 0.098), round_r=0.004), (sg * 0.013, 0, (z0 + z1) / 2), (sg * 0.78, 0, 0)))
        sc += [C((-0.036, y, z), (0.036, y, z), 0.0135, 0.003) for y, z in ((0, (z0 + z1) / 2), (0.07, z0), (-0.07, z0))]
    hb = U(C((0, 0, -0.78), (0, 0, -0.86), 0.06, 0.01), S((0, 0, 0), 0.11), C((0, 0, -0.02), (0, 0, -0.12), 0.085, 0.01))
    cl = [TB([(x * 0.5, y * 0.5, -0.85), (x * 1.7, y * 1.7, -0.95), (x * 1.5, y * 1.5, -1.05), (x * 0.45, y * 0.45, -1.1)], [0.022, 0.0215, 0.019, 0.013]) for x, y, _ in RG(3, 0.075, phase=PI / 2)]
    return J(0.0, Z(U(*sc), "#c8ccd2"), hb, Z(U(*cl), "#f0c030"))


@armp("Excavator Arm", "Yellow boom with pistons and a toothed bucket.", "metal", "#e8a81a", "digger construction vehicle", size=1.1)
def _(s):
    b = U(S((0, 0, 0), 0.12), TR(SL([(-0.075, 0.03), (0.075, 0.03), (0.1, -0.2), (0.05, -0.44), (-0.03, -0.44), (-0.06, -0.2)], 0.1, 0.012), rot=(0, 0, PI / 2)), TR(SL([(-0.055, -0.38), (0.045, -0.38), (0.0, -0.78), (-0.07, -0.78)], 0.08, 0.012), rot=(0, 0, PI / 2)), C((-0.07, 0.0, -0.41), (0.07, 0.0, -0.41), 0.036, 0.005))
    ps = U(C((0, 0.13, -0.1), (0, 0.11, -0.34), 0.026, 0.004), C((0, 0.11, -0.3), (0, 0.05, -0.5), 0.0155), C((-0.05, 0.13, -0.1), (0.05, 0.13, -0.1), 0.02))
    bk = V(TR(SL(SO([(0.05, -0.74), (0.08, -0.9), (0.0, -1.04), (-0.16, -1.02), (-0.2, -0.92), (-0.08, -0.78)], 2), 0.26, 0.008), rot=(0, 0, PI / 2)), 0.004, BX((0, 0, 0), (0.105, 0.09, 0.09)) if False else TR(BX((0, 0, 0), (0.105, 0.1, 0.09), round_r=0.03), (0, -0.115, -0.89), (0.35, 0, 0)))
    tt = [K((x, -0.17, -1.0), (x, -0.25, -1.0), 0.021, 0.01) for x in (-0.1, -0.035, 0.035, 0.1)]
    return J(0.0, b, Z(ps, "#c8ccd2"), Z(U(bk, *tt), "#4a4c50"))


@armp("Magnet Arm", "Giant horseshoe magnet humming with pull.", "metal", "#5a6068", "magnet metal science", size=1.0)
def _(s):
    up = U(S((0, 0, 0), 0.11), TB([(0, 0, -0.04), (0, 0.05, -0.36)], [0.055, 0.05]), S((0, 0.05, -0.38), 0.075), TB([(0, 0.05, -0.38), (0, 0, -0.68)], [0.05, 0.045]), C((0, 0, -0.62), (0, 0, -0.7), 0.065, 0.01))
    q = [(0.13 * -math.cos(a), 0, -0.84 + 0.13 * math.sin(a)) for a in np.linspace(0, PI, 13)]
    hs = TB([(-0.13, 0, -1.02)] + q + [(0.13, 0, -1.02)], [0.05] * 15)
    tp = [(BX((0, 0, -1.03), (0.3, 0.1, 0.075)), "#e8ecf0")]
    zp = [TB([(x, -0.0, -1.075), (x + 0.02, 0, -1.11), (x - 0.02, 0, -1.13), (x, 0, -1.17)], [0.0105, 0.0095, 0.0085, 0.007]) for x in (-0.13, 0.13)]
    return J(0.0, up, tint(Z(hs, "#d02a2a"), *tp), Z(U(*zp), "#8ae0ff"))


@armp("Marionette Arm", "Jointed wooden puppet arm still on its strings.", "bone", "#c89a68", "puppet wood string doll")
def _(s):
    b = U(S((0, 0, 0), 0.09), TB([(0, 0, -0.07), (0, 0, -0.2), (0, 0.01, -0.36)], [0.036, 0.06, 0.036]), S((0, 0.01, -0.42), 0.05), TB([(0, 0.01, -0.46), (0, 0.0, -0.56), (0, -0.03, -0.72)], [0.033, 0.053, 0.03]), S((0, -0.035, -0.765), 0.036))
    hd = B(0.012, E((0, -0.045, -0.85), (0.05, 0.03, 0.062)), *[TB([(x, -0.05, -0.89), (x * 1.3, -0.06, -0.99)], [0.0155, 0.0125]) for x in (-0.036, -0.012, 0.012, 0.036)], TB([(0.04, -0.05, -0.83), (0.085, -0.075, -0.9)], [0.0155, 0.0125]))
    pn = U(*[C((-0.055, y, z), (0.055, y, z), 0.0115, 0.002) for y, z in ((0.01, -0.42), (-0.035, -0.765))])
    st = [TB([(0, 0.05, -0.42), (0.0, 0.17, -0.1), (0, 0.18, 0.2)], [0.0068] * 3), TB([(0, -0.02, -0.84), (0.0, 0.1, -0.4), (0, 0.19, 0.2)], [0.0068] * 3)]
    cr = U(BX((0, 0.18, 0.21), (0.016, 0.13, 0.0125), round_r=0.004), BX((0, 0.18, 0.21), (0.1, 0.016, 0.0125), round_r=0.004))
    return J(0.0, U(b, hd), Z(pn, IRON), Z(U(*st), "#f0ece0"), Z(cr, "#6a3a20"))


@armp("Plunger Arm", "Pipe-fitter's arm with a big rubber cup.", "metal", "#b0b8c0", "plunger pipe funny bathroom", size=1.0)
def _(s):
    pi = U(TB([(0, 0, 0), (0, 0, -0.28), (0, 0.06, -0.36), (0, 0.06, -0.48), (0, 0, -0.56), (0, 0, -0.62)], [0.052] * 6), S((0, 0, 0), 0.105), *[TR(TO((0, 0, 0), 0.056, 0.018), p, r) for p, r in (((0, 0, -0.14), (0, 0, 0)), ((0, 0, -0.28), (0, 0, 0)), ((0, 0.06, -0.42), (0, 0, 0)), ((0, 0, -0.58), (0, 0, 0)))], C((0.05, 0, -0.2), (0.1, 0, -0.2), 0.016), TO((0.11, 0, -0.2), 0.045, 0.012, (0, PI / 2, 0)))
    wd = C((0, 0, -0.6), (0, 0, -0.86), 0.03, 0.005)
    cp = V(lathe([(0, -0.82), (0.045, -0.82), (0.06, -0.88), (0.13, -0.93), (0.15, -1.03), (0.13, -1.06), (0, -1.06)]), 0.004, E((0, 0, -1.08), (0.115, 0.115, 0.12)))
    return J(0.0, pi, Z(wd, WOOD), Z(cp, "#b0342a"))


@armp("Candle Wax Arm", "Dripping wax limb with flames for fingertips.", "slime", "#efe0c0", "candle wax fire melting")
def _(s):
    rng = np.random.default_rng(s)
    dr = [TB([(0.085 * math.cos(a), 0.085 * math.sin(a) + 0.02, z), (0.1 * math.cos(a), 0.1 * math.sin(a) + 0.03, z - L)], [0.02, 0.026]) for a, z, L in ((rng.uniform(0, 6.28), rng.uniform(-0.5, -0.05), rng.uniform(0.08, 0.16)) for _ in range(15))]
    a = B(0.02, TB([(0, 0, 0), (0, 0.05, -0.42), (0, -0.03, -0.72)], [0.105, 0.078, 0.06]), E((0, -0.05, -0.79), (0.07, 0.05, 0.07)), *dr)
    q = [((x, -0.06, -0.82), (x * 1.6, -0.16, -0.9), (x * 1.8, -0.24, -0.84)) for x in (-0.055, -0.018, 0.02, 0.055)] + [((0.06, -0.05, -0.77), (0.13, -0.11, -0.79), (0.15, -0.17, -0.73))]
    fg = [TB(p, [0.024, 0.021, 0.019]) for p in q]
    return J(0.0, B(0.012, a, *fg), Z(U(*[TB([p[2], T(v3(p[2]) + v3((0, -0.004, 0.026)))], [0.0068, 0.006]) for p in q]), INK), Z(U(*[flame(T(v3(p[2]) + v3((0, -0.004, 0.03))), 0.09, 0.019) for p in q]), FIRE))


@armp("Crystal Shard Arm", "Floating gem segments bound by light.", "glow", "#6ad0d8", "crystal gem magic ice")
def _(s):
    def gem(r, h, up=0.35):
        hx = [(1, 0), (0.5, 0.87), (-0.5, 0.87), (-1, 0), (-0.5, -0.87), (0.5, -0.87)]
        n = [v3((x, y, 0)) for x, y in hx]
        return Shape(lambda P: np.maximum.reduce([(P @ q + np.where(P[:, 2] > 0, P[:, 2] * r / (h * up), -P[:, 2] * r / (h * (1 - up))) - r) * 0.62 for q in n]), v3((-r * 1.2, -r * 1.2, -h)), v3((r * 1.2, r * 1.2, h)))
    g = U(TR(gem(0.12, 0.17, 0.6), (0, 0, 0)), TR(gem(0.095, 0.24), (0, 0.02, -0.27)), TR(gem(0.085, 0.24), (0, 0.0, -0.61)), *[TR(gem(0.028, L, 0.3), (x, -0.06 - 0.02 * k, -0.93), (0.35, x * -3, 0)) for k, (x, L) in enumerate(((-0.07, 0.13), (-0.025, 0.16), (0.022, 0.16), (0.068, 0.13)))], TR(gem(0.026, 0.1, 0.3), (0.1, -0.06, -0.85), (0.4, -0.7, 0)))
    co = U(TB([(0, 0, 0), (0, 0.02, -0.3), (0, 0, -0.62), (0, -0.05, -0.87)], [0.03, 0.026, 0.026, 0.026]), *[TO((0, y, z), r, 0.0105) for y, z, r in ((0.01, -0.14, 0.06), (0.012, -0.44, 0.055), (-0.03, -0.82, 0.05))], TB([(-0.07, -0.06, -0.86), (0, -0.05, -0.85), (0.09, -0.06, -0.8)], [0.021, 0.026, 0.021]))
    return J(0.0, g, Z(co, "#e8ffff"))


@armp("Slime Drip Arm", "Translucent goo with swallowed junk inside.", "slime", "#7ac83a", "slime goo ooze gross", size=1.0)
def _(s):
    a = B(0.045, TB([(0, 0, 0), (0.02, 0.04, -0.4), (0, -0.04, -0.75)], [0.12, 0.085, 0.09]), E((0, -0.07, -0.88), (0.1, 0.07, 0.1)), *[TB([(x, y, z), (x * 1.1, y * 1.1, z - L * 0.6), (x * 1.1, y * 1.1, z - L)], [0.034, 0.0165, 0.027]) for x, y, z, L in ((0.06, 0.04, -0.3, 0.22), (-0.055, 0.03, -0.45, 0.2), (0.05, 0.0, -0.62, 0.2), (-0.09, -0.09, -0.9, 0.18), (-0.03, -0.12, -0.94, 0.22), (0.035, -0.12, -0.94, 0.2), (0.09, -0.08, -0.88, 0.2))])
    bn = MV(Z(U(C((-0.055, 0, 0), (0.055, 0, 0), 0.0125), *[S((sg * 0.06, y, 0), 0.0165) for sg in (-1, 1) for y in (-0.0125, 0.0125)]), BONE), (0.03, -0.075, -0.35), (0, 0.7, 0.2))
    co = Z(TR(disc((0, 0, 0), 0.034, 0.008), (-0.03, -0.095, -0.66), (1.3, 0.3, 0)), GOLD)
    bu = [Z(S(p, r), "#c8f08a") for p, r in (((0.05, -0.08, -0.1), 0.026), ((-0.07, -0.05, -0.2), 0.02), ((0.06, -0.13, -0.86), 0.022))]
    return J(0.0, a, bn, co, *bu)


@armp("Cactus Arm", "Ribbed green limb with spines and a flower.", "flesh", "#4a8a4a", "cactus desert plant spiny")
def _(s):
    rb = lambda P: np.cos(np.arctan2(P[:, 0], P[:, 1]) * 9)  # noqa: E731
    a = displace(TB([(0, 0, 0), (0, 0.02, -0.4), (0, 0.0, -0.75)], [0.11, 0.1, 0.095]), 0.011, rb)
    lb = B(0.02, *[TB(q, r) for q, r in (([(0, -0.02, -0.75), (-0.02, -0.1, -0.86), (-0.03, -0.14, -0.96)], [0.07, 0.055, 0.045]), ([(0.03, 0, -0.72), (0.12, -0.04, -0.8), (0.13, -0.06, -0.92)], [0.05, 0.042, 0.036]), ([(0.05, 0, -0.3), (0.16, 0.0, -0.32), (0.18, 0, -0.2)], [0.045, 0.04, 0.034]))])
    sp = []
    for z in np.linspace(-0.08, -0.7, 9):
        for k in range(9):
            t = k * 2 * PI / 9
            r = 0.111 - 0.018 * (-z / 0.75)
            if k % 2 == int(z * 13) % 2:
                sp.append(K((r * math.sin(t), r * math.cos(t) + 0.01, z), ((r + 0.045) * math.sin(t), (r + 0.045) * math.cos(t) + 0.01, z + 0.012), 0.0085, 0.006))
    fl = [E((0.18 + x, y, -0.15), (0.034, 0.019, 0.012), (0, -0.6, math.atan2(y, x))) for x, y, _ in RG(7, 0.026)]
    return J(0.0, B(0.02, a, lb), Z(U(*sp), "#f0e8c8"), Z(U(*fl), "#f04a9a"), Z(S((0.18, 0, -0.148), 0.0165), "#f8d83a"))


@armp("Flytrap Arm", "Creeping stem with a snapping jaw for a hand.", "flesh", "#6a9a3a", "flytrap plant carnivorous bite", size=1.0)
def _(s):
    p = bezier((0, 0, 0), (0.05, 0.14, -0.3), (-0.05, 0.08, -0.6), (0, -0.03, -0.78), n=12)
    jw, tt = [], []
    for sg in (-1, 1):
        q = TR(V(E((0, 0, -0.13), (0.125, 0.05, 0.14)), 0.004, E((0, -sg * 0.03, -0.13), (0.11, 0.05, 0.12))), (0, -0.04, -0.77), (-sg * 0.5 - 0.1, 0, 0))
        i_ = TR(E((0, -sg * 0.03, -0.13), (0.112, 0.052, 0.122)), (0, -0.04, -0.77), (-sg * 0.5 - 0.1, 0, 0))
        jw.append((q, [(i_, "#d83a5a")]))
        tt += [TR(TB([(0.12 * math.cos(a), 0, -0.13 + 0.135 * math.sin(a)), (0.155 * math.cos(a), -sg * 0.03, -0.13 + 0.175 * math.sin(a)), (0.165 * math.cos(a), -sg * 0.08, -0.13 + 0.19 * math.sin(a))], [0.0125, 0.0105, 0.0075]), (0, -0.04, -0.77), (-sg * 0.5 - 0.1, 0, 0)) for a in np.linspace(PI * 1.02, PI * 1.98, 9)]
    lv = [MV(Z(leaf([0.01, 0.05, 0.055, 0.03, 0.005], 0.17, 0.021, cup=3), "#4a8a34"), p[i], r) for i, r in ((3, (0.2, 1.2, 0)), (6, (0.2, -1.3, 0)), (0, (-0.9, 0.2, 0)))]
    return J(0.003, TB(p, TP(0.075, 0.042, 12)), *jw, *lv, Z(U(*tt), "#c8d86a"))


@armp("Loose Chain Arm", "Nothing but iron links and a shackle hand.", "metal", "#7a8088", "chain iron ghost prison")
def _(s):
    c = chain([(0.012 * math.sin(i), 0.05 * math.sin(i * 0.4), -0.1 - 0.088 * i) for i in range(9)], 0.05, 0.0195)
    sh = U(S((0, 0, 0), 0.1), TR(TO((0, 0, 0), 0.06, 0.022), (0, 0, -0.1), (PI / 2, 0, 0)))
    m = U(TR(TO((0, 0, 0), 0.105, 0.028), (0, 0.0, -0.94), (PI / 2, 0, 0)), BX((0.115, 0.0, -0.94), (0.03, 0.036, 0.036), round_r=0.006), BX((0, 0, -0.83), (0.036, 0.034, 0.024), round_r=0.006))
    ky = V(BX((0.115, -0.036, -0.94), (0.02, 0.006, 0.026)), 0.001, C((0.115, -0.06, -0.935), (0.115, 0, -0.935), 0.0095))
    return J(0.0, U(c, sh), Z(m, "#4a4238"), Z(ky, BRASS))


@armp("Mummy Arm", "Stiff arm swathed in trailing bandages.", "bone", "#d0c09a", "mummy bandage undead tomb")
def _(s):
    a, _i = organic_limb(dict(joints=ARM3), s)
    w = [TR(TO((0, 0, 0), r, 0.021), (0, y, z), (0.22 * (-1) ** i, 0.18 * math.sin(i * 1.7), 0)) for i, (y, z, r) in enumerate((0.05 * (min(t, 0.54) / 0.54) - max(t - 0.54, 0) * 0.22, -0.78 * t, 0.115 - 0.055 * t) for t in np.linspace(0.0, 0.98, 22))]
    hd = B(0.012, E((0, -0.06, -0.84), (0.055, 0.036, 0.065)))
    fg = [finger((x, -0.065, -0.89), (x * 4, -0.2, -1), 0.15, 0.0165, 0.3, "#3a3024") for x in (-0.04, -0.013, 0.014, 0.04)] + [finger((0.05, -0.06, -0.83), (0.9, -0.3, -0.8), 0.12, 0.0165, 0.25, "#3a3024")]
    tr_ = [TB([(0.05, 0.04, -0.42), (0.12, 0.1, -0.52), (0.1, 0.12, -0.68), (0.14, 0.13, -0.8)], [0.013, 0.016, 0.015, 0.0105]), TB([(-0.04, -0.03, -0.72), (-0.11, 0.02, -0.82), (-0.1, 0.03, -0.96)], [0.012, 0.015, 0.0105])]
    return J(0.006, B(0.003, a, *w, hd, *tr_), *fg)


@armp("Knight's Gauntlet Arm", "Plated steel from shoulder to fingertip.", "metal", "#a8b0ba", "knight armour steel medieval")
def _(s):
    pa = [clip_plane(E((0.01, 0, 0.03 - 0.045 * i), (0.135 - 0.008 * i, 0.13 - 0.008 * i, 0.09)), (0, 0, -0.02 - 0.045 * i), (0, 0, 1), 0.004) for i in range(3)]
    up = U(TB([(0, 0, -0.05), (0, 0.04, -0.38)], [0.08, 0.072]), TB([(0, 0.05, -0.46), (0, -0.03, -0.72)], [0.078, 0.058]))
    el = B(0.006, E((0, 0.06, -0.42), (0.085, 0.085, 0.07)), TR(SL([(-0.05, -0.05), (0.09, -0.03), (0.09, 0.03), (-0.05, 0.05)], 0.0) if False else E((0, 0, 0), (0.012, 0.075, 0.06)), (0.09, 0.05, -0.42)))
    cf = lathe([(0.05, -0.76), (0.066, -0.76), (0.105, -0.6), (0.092, -0.6)], 0.006)
    hd = [B(0.004, E((0, -0.045, -0.82), (0.062, 0.042, 0.06)))] + [E((x, -0.05 - 0.03 * j * 1.0, -0.88 - 0.036 * j + 0.006 * j * j), (0.0205, 0.026, 0.026)) for x in (-0.048, -0.016, 0.016, 0.048) for j in range(4)] + [E((0.07 + 0.012 * j, -0.06 - 0.025 * j, -0.82 - 0.03 * j), (0.02, 0.024, 0.026)) for j in range(3)]
    tr_ = U(TO((0, 0, -0.112), 0.108, 0.008), TO((0, -0.0, -0.6), 0.1, 0.0085), rivets([(x, y - 0.0, -0.68) for x, y, _ in RG(8, 0.085)], 0.0115))
    return J(0.0, U(*pa, up, el, TR(cf, (0, -0.0, 0)), *hd), Z(tr_, GOLD))


@armp("Serpent Arm", "The shoulder ends in a rearing cobra.", "scales", "#8a6a2a", "snake cobra hood poison", surf="scales", size=1.1)
def _(s):
    p = bezier((0, 0, 0), (0, 0.16, -0.35), (0, 0.12, -0.75), (0, -0.12, -0.82), n=14)
    hd = B(0.02, E((0, -0.17, -0.85), (0.055, 0.08, 0.04)), E((0, -0.07, -0.8), (0.14, 0.09, 0.05), (0.35, 0, 0)))
    ey = [Z(S((sg * 0.04, -0.2, -0.828), 0.0165), "#f03a2a") for sg in (-1, 1)]
    mk = [(E((sg * 0.075, -0.07, -0.75), (0.028, 0.036, 0.03)), "#f0e0b0") for sg in (-1, 1)]
    fg = [tooth((sg * 0.022, -0.235, -0.865), (0, -0.2, -1), 0.055, 0.0095, WHITE) for sg in (-1, 1)]
    tg = U(TB([(0, -0.24, -0.855), (0, -0.33, -0.87)], [0.0085, 0.0078]), *[TB([(0, -0.33, -0.87), (sg * 0.024, -0.38, -0.865)], [0.0078, 0.0068]) for sg in (-1, 1)])
    return J(0.0, tint(B(0.03, TB(p, TP(0.1, 0.06, 14)), hd), *mk), *ey, *fg, Z(tg, "#c8203a"))


@armp("Feathered Raptor Arm", "Banded plumes along a hooked three-claw arm.", "flesh", "#5a6a8a", "raptor dinosaur feather bird", size=1.0)
def _(s):
    p = [(0, 0, 0), (0, 0.1, -0.36), (0, -0.05, -0.66)]
    a = B(0.02, TB(p, [0.095, 0.065, 0.042]), E((0, -0.07, -0.7), (0.036, 0.036, 0.05)))
    f = [TR(E((0, 0, -L * 0.5), (0.0125, 0.03, L * 0.52)), (0, y, z), (0.75 - 0.06 * i, 0, 0)) for i, (y, z, L) in enumerate(((0.06, -0.2, 0.2), (0.09, -0.28, 0.26), (0.1, -0.36, 0.32), (0.075, -0.43, 0.36), (0.045, -0.5, 0.36), (0.015, -0.57, 0.33), (-0.02, -0.63, 0.28)))]
    st = [(Shape(lambda P, r=r: np.abs(np.hypot(P[:, 1] + 0.05, P[:, 2] + 0.3) - r) - 0.017, v3((-0.05, 0.02, -1.0)), v3((0.05, 0.6, -0.2))), "#f0e6d0") for r in (0.3, 0.38)]
    c = [finger((x, -0.08, -0.73), (x * 10, -0.5, -0.9), 0.17, 0.0165, 0.35, "#1c1a1c") for x in (-0.024, 0, 0.024)]
    return J(0.0, tint(U(*f), *st), Z(a, "#c89a4a"), *c)


@armp("Scissor Hand Arm", "Long bony wrist sprouting shear blades.", "bone", "#e4ecf4", "scissors blades gothic", size=1.1)
def _(s):
    a = B(0.012, TB([(0, 0, 0), (0, 0.05, -0.4), (0, -0.03, -0.72)], [0.095, 0.062, 0.05]), E((0, -0.05, -0.77), (0.062, 0.04, 0.055)))
    st = U(*[TR(TO((0, 0, 0), r, 0.012), (0, y, z), (0.1, 0, 0)) for y, z, r in ((0.01, -0.12, 0.092), (0.03, -0.26, 0.08), (0.03, -0.5, 0.062), (0.0, -0.62, 0.058))], *[BX((0, y - 0.088, z), (0.02, 0.01, 0.016), round_r=0.003) for y, z in ((0.01, -0.12), (0.03, -0.26))])
    bl = [TR(SL([(-0.016, 0.02), (0.016, 0.02), (0.02, -0.08), (0.004, -L), (-0.012, -L * 0.6)], 0.0165, 0.004), (x, -0.06, -0.79), (0.12, -x * 3.4, 0)) for x, L in ((-0.075, 0.2), (-0.035, 0.29), (0.005, 0.32), (0.045, 0.28), (0.085, 0.19))]
    pv = U(*[S((x, -0.062, -0.795), 0.0165) for x in (-0.075, -0.035, 0.005, 0.045, 0.085)])
    return J(0.0, Z(a, "#1f1c22"), Z(st, "#5a3a26"), U(*bl), Z(pv, BRASS))


@armp("Rope Arm", "Thick twisted rope frayed into fingers.", "flesh", "#c0a070", "rope sailor knot scarecrow")
def _(s):
    st = [TB([(0.045 * math.cos(ph + t * 13), 0.045 * math.sin(ph + t * 13) + 0.05 * math.sin(t * 3), -0.78 * t) for t in np.linspace(0, 1, 40)], [0.05] * 40) for ph in (0, 2.09, 4.19)]
    kn = B(0.01, TR(TO((0, 0, 0), 0.065, 0.036), (0, 0.03, -0.42), (0.5, 0.3, 0)), TR(TO((0, 0, 0), 0.06, 0.034), (0, 0.03, -0.42), (-0.6, 0.6, 0)))
    bd = [TO((0, 0.0, -0.76 - 0.024 * i), 0.066, 0.0165) for i in range(3)]
    fr = [TB(bezier((x * 0.35, y * 0.35, -0.78), (x * 0.8, y * 0.8, -0.86), (x * 1.6, y * 1.6 - 0.02, -0.94), (x * 1.3, y * 1.3 - 0.06, -1.04), n=7), [0.0145] * 5 + [0.012, 0.0085]) for x, y, _ in RG(9, 0.075)] + [TB([(0, 0, -0.78), (0.01, -0.02, -1.04)], [0.0165, 0.0085])]
    return J(0.0, U(*st, *fr, E((0, 0, 0.0), (0.095, 0.095, 0.075))), Z(U(*bd), "#7a2a24"), kn)


@armp("Shield Bearer Arm", "Forearm grown into a round bronze shield.", "flesh", "#9a6a4a", "shield guard warrior bronze", surf="skin", size=1.0)
def _(s):
    a, _i = organic_limb(dict(joints=ARM3, muscle=[1.4, 1.25]), s)
    a = B(0.014, a, E((0, -0.06, -0.83), (0.055, 0.05, 0.055)), *[E((x, -0.1, -0.855), (0.0185, 0.034, 0.03)) for x in (-0.036, -0.0, 0.036)])
    sh = MV(J(0.0, Z(U(V(E((0, 0, -0.07), (0.27, 0.27, 0.13)), 0.003, BX((0, 0, -0.17), (0.4, 0.4, 0.17))), TO((0, 0, 0.004), 0.257, 0.021)), "#a8783a"), Z(U(E((0, 0, 0.06), (0.07, 0.07, 0.036)), rivets([(x, y, 0.02) for x, y, _ in RG(12, 0.222)], 0.0155), *[TB([(x * 0.3, y * 0.3, 0.06), (x * 0.85, y * 0.85, 0.028)], [0.0135, 0.0095]) for x, y, _ in RG(8, 0.2)]), GOLD)), (0.075, 0.01, -0.58), (0, PI / 2, 0))
    return J(0.0, a, sh)


@armp("Coral Reef Arm", "Living reef limb with anemones and a clam grip.", "bone", "#e0826a", "coral reef clam sea", surf="warty", size=1.0)
def _(s):
    br = [TB([(0, 0.02, z), (x * 0.6, y * 0.6, z + 0.02), (x, y, z + 0.1)], [0.036, 0.026, 0.019]) for x, y, z in ((0.15, 0.03, -0.18), (-0.13, 0.05, -0.32), (0.12, 0.08, -0.5), (-0.1, 0.06, -0.62))]
    a = B(0.018, TB([(0, 0, 0), (0.02, 0.05, -0.4), (0, -0.02, -0.76)], [0.105, 0.078, 0.062]), *br)
    cl = [TR(displace(E((0, 0, -0.1), (0.125, 0.034, 0.12)), 0.011, lambda P: np.sin(np.arctan2(P[:, 0], -P[:, 2] + 0.02) * 15)), (0, -0.04, -0.77), (sg * 0.36, 0, 0)) for sg in (-1, 1)]
    pl = S((0, -0.05, -0.87), 0.036)
    an = U(*[TB([(0.02 + dx * 0.4, -0.08 + dy * 0.4, -0.1), (0.03 + dx, -0.14 + dy * 0.5, -0.08 + dy), (0.03 + dx * 1.3, -0.17, -0.07 + dy * 1.6)], [0.011, 0.0105, 0.0095]) for dx, dy, _ in RG(9, 0.036)])
    return J(0.0, a, Z(U(*cl), "#8a6ac0"), Z(pl, "#fdf6f0"), Z(an, "#5ae0b0"))


@armp("Umbrella Cane Arm", "Folded umbrella hanging from a jacket sleeve.", "flesh", "#3a3a48", "umbrella gentleman suit", size=1.1)
def _(s):
    sl = displace(B(0.015, TB([(0, 0, 0), (0, 0.05, -0.4), (0, 0.0, -0.62)], [0.12, 0.098, 0.092])), 0.006, wave_noise(4, 20, 2))
    cf = C((0, 0.0, -0.6), (0, -0.01, -0.67), 0.075, 0.008)
    um = displace(TB([(0, -0.01, -0.66), (0, -0.02, -0.76), (0, -0.04, -1.08)], [0.03, 0.062, 0.0165]), 0.008, lambda P: np.cos(np.arctan2(P[:, 0], P[:, 1] + 0.02) * 6 + P[:, 2] * 16))
    fe = K((0, -0.04, -1.08), (0, -0.05, -1.19), 0.014, 0.0085)
    bt = [S((-0.0, -0.095 + 0.0, -0.45 - 0.045 * i), 0.0145) for i in range(3)]
    st = TR(TO((0, 0, 0), 0.049, 0.0095), (0, -0.03, -0.88), (0.05, 0, 0))
    return J(0.0, sl, Z(cf, "#f4f2ee"), Z(um, "#8a1a2a"), Z(U(fe, *bt), GOLD), Z(st, INK))


@armp("Hovering Wrist Ring Arm", "Detached hand orbits inside glowing rings.", "metal", "#e8ecf0", "hologram robot float future", size=1.0)
def _(s):
    up = U(S((0, 0, 0), 0.115), K((0, 0, -0.06), (0, 0.02, -0.4), 0.085, 0.06), TO((0, 0.02, -0.4), 0.05, 0.02))
    fa = U(K((0, 0.02, -0.46), (0, -0.02, -0.68), 0.066, 0.052))
    rg = U(TR(TO((0, 0, 0), 0.11, 0.0125), (0, 0.02, -0.435), (0.25, 0, 0)), TR(TO((0, 0, 0), 0.1, 0.0115), (0, -0.03, -0.745), (-0.25, 0.15, 0)), *[TB([p, q], [0.0115, 0.0115]) for p, q in (((0, 0.02, -0.38), (0, 0.02, -0.5)), ((0, -0.02, -0.66), (0, -0.05, -0.84)), ((-0.11, 0.02, -0.435), (0.11, 0.02, -0.435)), ((-0.1, -0.03, -0.745), (0.1, -0.03, -0.745)))])
    hd = U(BX((0, -0.05, -0.855), (0.062, 0.03, 0.05), round_r=0.016), *[U(BX((x, -0.055, -0.94), (0.0135, 0.017, 0.026), round_r=0.006), BX((x, -0.068, -1.0), (0.0125, 0.0155, 0.026), (0.3, 0, 0), 0.006)) for x in (-0.045, -0.015, 0.015, 0.045)], BX((0.085, -0.06, -0.87), (0.015, 0.016, 0.034), (0, -0.5, 0), 0.006))
    kn = U(*[S((x, -0.056, -0.972), 0.0135) for x in (-0.045, -0.015, 0.015, 0.045)])
    return J(0.0, up, fa, hd, Z(U(rg, kn), "#3ad8ff"))


@armp("Paint Roller Arm", "Decorator's arm rolling wet turquoise.", "metal", "#c8ccd2", "paint roller tool colour", size=1.0)
def _(s):
    sl = displace(TB([(0, 0, 0), (0, 0.04, -0.3)], [0.12, 0.095]), 0.007, wave_noise(9, 22, 2))
    fr = TB([(0, 0.04, -0.55), (0, 0.03, -0.72), (0.17, 0.02, -0.78), (0.17, -0.0, -0.95), (0.13, 0, -0.95)], [0.0155] * 5)
    hn = B(0.006, TB([(0, 0.04, -0.28), (0, 0.045, -0.42), (0, 0.04, -0.58)], [0.036, 0.045, 0.03]), TO((0, 0.045, -0.36), 0.036, 0.012))
    rl = displace(C((-0.145, 0, -0.95), (0.13, 0, -0.95), 0.085, 0.012), 0.005, wave_noise(s, 70, 2))
    dr = [TB([(x, -0.03, -1.02), (x, -0.035, -1.05 - L), (x, -0.035, -1.065 - L)], [0.014, 0.0115, 0.0165]) for x, L in ((-0.09, 0.05), (-0.01, 0.02), (0.07, 0.07))]
    sp = [(S(p, r), "#2ac0b0") for p, r in (((0.07, -0.07, -0.12), 0.034), ((-0.05, -0.09, -0.2), 0.026), ((0.03, -0.1, -0.26), 0.018))]
    return J(0.0, tint(Z(sl, "#f0ece0"), *sp), Z(hn, "#e8a020"), fr, Z(U(rl, *dr), "#2ac0b0"))


# ================================================================= LEGS


@legp("Flamingo Stilt", "One impossibly thin pink leg, knee backwards.", "flesh", "#f08a98", "flamingo bird thin pink")
def _(s):
    lg = B(0.012, E((0, 0, 0.0), (0.09, 0.1, 0.13)), TB([(0, 0, -0.08), (0, 0.06, -0.44), (0, 0.0, -0.88)], [0.036, 0.022, 0.021]), S((0, 0.06, -0.44), 0.036))
    to = [TB([(0, 0, -0.88), (x, y, -0.905)], [0.021, 0.0125]) for x, y in ((-0.12, -0.17), (0, -0.22), (0.12, -0.17), (0.0, 0.07))]
    wb = flat([(0, 0.0), (-0.115, -0.16), (-0.05, -0.15), (0, -0.2), (0.05, -0.15), (0.115, -0.16)], -0.907, 0.0095, 0.002)
    return tint(B(0.005, lg, *to, wb), (S((0, 0.06, -0.44), 0.045), "#c84a5a"), (halfspace((0, 0, -0.86), (0, 0, -1), (-0.2, -0.3, -1), (0.2, 0.2, -0.8)), "#c84a5a"))


@legp("Ostrich Sprinter", "Bulging thigh and a two-toed racing foot.", "flesh", "#c8a08a", "ostrich bird run fast", surf="skin")
def _(s):
    fe = B(0.03, E((0, -0.02, -0.06), (0.15, 0.17, 0.2)), *[E((x, y, -0.16), (0.06, 0.06, 0.09)) for x, y in ((0.08, -0.08), (-0.08, -0.08), (0.08, 0.08), (-0.08, 0.08))])
    lg = B(0.02, TB([(0, -0.02, -0.2), (0, 0.11, -0.5), (0, 0.0, -0.85)], [0.085, 0.042, 0.038]), TB([(0, 0, -0.85), (0.01, -0.12, -0.88), (0.015, -0.26, -0.885)], [0.045, 0.042, 0.034]), TB([(0.02, 0, -0.86), (0.1, -0.1, -0.89)], [0.036, 0.026]))
    cl = [K((0.015, -0.27, -0.885), (0.016, -0.35, -0.905), 0.028, 0.0095), K((0.1, -0.1, -0.89), (0.125, -0.14, -0.905), 0.02, 0.0085)]
    return J(0.004, lg, Z(displace(fe, 0.012, wave_noise(s, 30, 2, 9)), "#2a2628"), Z(U(*cl), "#4a3a34"))


@legp("Duck Paddle", "Short orange leg on a wide triangular web.", "slime", "#f0921e", "duck web swim cute", size=0.7)
def _(s):
    lg = TB([(0, 0, -0.05), (0, 0.03, -0.45), (0, 0.0, -0.84)], [0.07, 0.042, 0.04])
    ft = flat(SO([(0, 0.06), (0.05, -0.04), (0.17, -0.3), (0.09, -0.27), (0, -0.35), (-0.09, -0.27), (-0.17, -0.3), (-0.05, -0.04)], 3), -0.885, 0.018, 0.01)
    to = [TB([(0, 0, -0.86), (x, y, -0.875)], [0.036, 0.019]) for x, y in ((-0.155, -0.28), (0, -0.33), (0.155, -0.28))]
    th = displace(B(0.02, E((0, 0, -0.03), (0.13, 0.13, 0.15))), 0.01, wave_noise(s, 26, 2, 8))
    return J(0.004, B(0.012, lg, ft, *to), Z(th, "#f8f4ea"))


@legp("Gecko Grip", "Splayed pads that stick to any ceiling.", "scales", "#6ab04a", "gecko lizard sticky climb", surf="fine_scales")
def _(s):
    lg = B(0.03, TB([(0, 0, 0), (0.12, -0.12, -0.38), (0.05, 0.02, -0.8)], [0.12, 0.08, 0.055]), E((0.05, -0.02, -0.86), (0.07, 0.07, 0.036)))
    to, pd = [], []
    for a in np.linspace(-1.9, 1.9, 5):
        x, y = 0.05 + 0.22 * math.sin(a), -0.02 - 0.22 * math.cos(a)
        to.append(TB([(0.05, -0.02, -0.87), (x, y, -0.885)], [0.034, 0.026]))
        pd.append(E((x, y, -0.888), (0.045, 0.055, 0.0225), (0, 0, a)))
    sp = [(S(p, 0.036), "#f07a2a") for p in ((0.06, -0.14, -0.12), (0.19, -0.12, -0.32), (0.07, -0.2, -0.3), (0.13, -0.05, -0.55), (-0.02, -0.11, -0.05), (0.14, 0.03, -0.18))]
    return J(0.008, tint(B(0.012, lg, *to), *sp), Z(U(*pd), "#e8e0b0"))


@legp("Snail Foot", "One muscular rippling sole that glides on slime.", "slime", "#a08a62", "snail slug slime glide", surf="skin")
def _(s):
    b = B(0.05, TB([(0, 0, 0), (0, 0.03, -0.4), (0, 0.02, -0.72)], [0.13, 0.12, 0.15]), E((0, -0.03, -0.84), (0.16, 0.33, 0.075)))
    fr = [E((0.158 * math.cos(a), -0.03 + 0.33 * math.sin(a), -0.875), (0.036, 0.036, 0.026)) for a in np.linspace(0, 2 * PI, 23)[:-1]]
    sl = flat(SO([(0.2, 0.0), (0.19, -0.3), (0.0, -0.4), (-0.19, -0.3), (-0.2, 0.0), (-0.16, 0.3), (0, 0.42), (0.16, 0.3)], 4), -0.91, 0.012, 0.006)
    return J(0.0, B(0.012, b, *fr), Z(sl, "#c8e08a"))


@legp("Caterpillar Prolegs", "Stack of plump segments on gripping stubs.", "flesh", "#8ac83a", "caterpillar bug plump cute", surf="skin")
def _(s):
    sg = [E((0, 0.03 * math.sin(i * 1.1), -0.02 - 0.145 * i), (0.145 - 0.006 * i, 0.145 - 0.006 * i, 0.095)) for i in range(6)]
    st = [K((0.09 * x, 0.02 + 0.09 * y, -0.8), (0.13 * x, 0.02 + 0.13 * y, -0.885), 0.052, 0.04) for x, y, _ in RG(5, 1.0, phase=PI / 2)]
    sp = [Z(S((0.13 * math.sin(a), 0.03 * math.sin(i * 1.1) - 0.13 * math.cos(a), -0.02 - 0.145 * i), 0.028), "#f8d83a") for i in range(5) for a in (-0.8, 0.8)]
    hr = [K((0.13 * sg_, 0.0, -0.02 - 0.145 * i), (0.22 * sg_, 0.0, 0.01 - 0.145 * i), 0.0105, 0.0072) for i in range(5) for sg_ in (-1, 1)]
    return J(0.0, B(0.008, *sg, *st), *sp, Z(U(*hr), INK))


@legp("Rooster Spur", "Scaly yellow shank with a wicked back spur.", "scales", "#e0b03a", "rooster chicken spur farm")
def _(s):
    p = TB([(0, 0.02, -0.25), (0, 0.06, -0.5), (0, 0.0, -0.86)], [0.06, 0.042, 0.04])
    sc = [TR(E((0, 0, 0), (0.044, 0.02, 0.028)), (0, y - 0.03, z), (0.3, 0, 0)) for y, z in ((0.06 - 0.16 * max(t - 0.45, 0), -0.36 - 0.48 * t) for t in np.linspace(0, 1, 12))]
    to = [TB([(0, 0, -0.86), (x * 0.6, y * 0.6, -0.86), (x, y, -0.89)], [0.036, 0.034, 0.022]) for x, y in ((-0.14, -0.19), (0, -0.25), (0.14, -0.19), (0, 0.15))]
    cl = [K((x, y, -0.89), (x * 1.25, y * 1.25, -0.905), 0.02, 0.0085) for x, y in ((-0.14, -0.19), (0, -0.25), (0.14, -0.19), (0, 0.15))] + [BZ((0, 0.05, -0.66), (0, 0.12, -0.67), (0, 0.17, -0.64), (0, 0.19, -0.56), 0.028, 0.0085, 7)]
    th = B(0.02, E((0, 0.0, -0.05), (0.15, 0.16, 0.19)), *[TR(E((0, 0, -0.06), (0.036, 0.0165, 0.09)), (0.11 * math.cos(a), 0.01 + 0.12 * math.sin(a), -0.16), (0.12 * math.sin(a), -0.12 * math.cos(a), 0)) for a in np.linspace(0, 2 * PI, 10)[:-1]])
    return J(0.0, B(0.006, p, *sc, *to), Z(U(*cl), "#4a3a2a"), Z(th, "#a83a1e"))


@legp("Octopus Leg", "Tapering tentacle curled under with cup rows.", "slime", "#8a3a6a", "octopus tentacle sucker sea")
def _(s):
    p = bezier((0, 0, 0), (0.04, -0.14, -0.4), (0.0, 0.16, -0.85), (0, -0.16, -0.84), n=16) + [(0, -0.26, -0.79), (0, -0.31, -0.7), (0, -0.27, -0.62), (0, -0.2, -0.64)]
    r = TP(0.13, 0.055, 16) + [0.046, 0.036, 0.026, 0.0165]
    c = []
    for i in range(3, 18):
        d = v3(p[i + 1]) - v3(p[i - 1])
        n = np.cross(d / np.linalg.norm(d), v3((1, 0, 0)))
        for sg in (-1, 1):
            c.append(TR(B(0.004, TO((0, 0, 0), r[i] * 0.3, r[i] * 0.13), E((0, 0, -0.004), (r[i] * 0.3, r[i] * 0.3, 0.01))), T(v3(p[i]) - n * r[i] * 0.86 * -1 + v3((sg * r[i] * 0.42, 0, 0))), aim(T(n))))
    return J(0.0, TB(p, r), Z(U(*c), "#f0c0c8"))


@legp("Knight's Sabaton", "Plate greave with a pointed laminated boot.", "metal", "#a0a8b2", "knight armour boot steel")
def _(s):
    th = U(TB([(0, 0, 0), (0, -0.03, -0.38)], [0.13, 0.095]), TO((0, 0, -0.06), 0.133, 0.014), TB([(0, -0.02, -0.46), (0, 0.02, -0.62), (0, 0.0, -0.84)], [0.085, 0.09, 0.062]))
    kn = B(0.006, E((0, -0.06, -0.42), (0.1, 0.09, 0.09)), K((0, -0.13, -0.42), (0, -0.19, -0.42), 0.036, 0.0105), M(E((0.1, -0.02, -0.42), (0.014, 0.065, 0.07))))
    rd = TB([(0, -0.1, -0.5), (0, -0.075, -0.65), (0, -0.065, -0.82)], [0.014, 0.0165, 0.012])
    ft = [E((0, -0.03 - 0.055 * i, -0.865 + 0.004 * i), (0.082 - 0.008 * i, 0.055, 0.052 - 0.004 * i)) for i in range(5)] + [K((0, -0.27, -0.875), (0, -0.42, -0.885), 0.045, 0.0105), E((0, 0.04, -0.865), (0.065, 0.05, 0.05))]
    return J(0.0, U(th, kn, rd, *ft), Z(U(rivets([(sg * 0.1, -0.05, z) for sg in (-1, 1) for z in (-0.37, -0.47)], 0.014), TO((0, 0.0, -0.82), 0.066, 0.0105)), GOLD), Z(BX((0, -0.12, -0.912), (0.06, 0.17, 0.012), round_r=0.008), INK))


@legp("Roller Skate Leg", "Striped sock laced into a retro quad skate.", "flesh", "#d8987a", "skate roller retro fun", surf="skin")
def _(s):
    a, _i = organic_limb(dict(joints=[((0, 0, 0), 0.12), ((0, -0.03, -0.38), 0.085), ((0, 0.02, -0.68), 0.062)]), s)
    sk = TB([(0, -0.01, -0.45), (0, 0.02, -0.68)], [0.092, 0.075])
    bt = B(0.02, TB([(0, 0.02, -0.6), (0, 0.02, -0.76)], [0.085, 0.08]), E((0, -0.06, -0.755), (0.08, 0.16, 0.055)))
    pl = U(BX((0, -0.045, -0.818), (0.062, 0.165, 0.0135), round_r=0.005), K((0, -0.2, -0.8), (0, -0.23, -0.845), 0.03, 0.034))
    wh = U(*[C((x - 0.024, y, -0.872), (x + 0.024, y, -0.872), 0.044, 0.01) for x in (-0.062, 0.062) for y in (-0.13, 0.06)])
    ax = U(*[C((-0.085, y, -0.872), (0.085, y, -0.872), 0.0145) for y in (-0.13, 0.06)], *[BX((0, y, -0.848), (0.028, 0.026, 0.026)) for y in (-0.13, 0.06)])
    lc = U(*[TB([(-0.036, -0.075 - 0.022 * i, -0.67 - 0.016 * i - 0.012 * max(i - 1, 0)), (0.036, -0.075 - 0.022 * i, -0.67 - 0.016 * i - 0.012 * max(i - 1, 0))], [0.0085, 0.0085]) for i in range(4)])
    return J(0.0, a, tint(Z(sk, "#f8f4ee"), *[(BX((0, 0, z), (0.2, 0.2, 0.0135)), "#e0304a") for z in (-0.49, -0.545)]), Z(bt, "#f8f4ee"), Z(U(pl, ax), "#a8aeb6"), Z(wh, "#f0641e"), Z(lc, "#e0304a"))


@legp("Cowboy Boot Leg", "Stitched leather boot with a spinning spur.", "flesh", "#4a5a7a", "cowboy boot western spur")
def _(s):
    jn = displace(TB([(0, 0, 0), (0, -0.03, -0.42)], [0.135, 0.105]), 0.006, wave_noise(s, 18, 2))
    bt = B(0.018, V(TB([(0, -0.01, -0.42), (0, 0.02, -0.62), (0, 0.02, -0.8)], [0.13, 0.095, 0.078]), 0.004, BX((0, 0, -0.33), (0.2, 0.2, 0.06)), M(E((0.14, 0, -0.38), (0.05, 0.05, 0.06)))), E((0, -0.08, -0.84), (0.082, 0.15, 0.055)), K((0, -0.18, -0.85), (0, -0.28, -0.862), 0.055, 0.03))
    hl = U(TB([(0, 0.055, -0.86), (0, 0.045, -0.905)], [0.055, 0.042]), flat(SO([(0, 0.09), (0.07, 0.03), (0.09, -0.11), (0.03, -0.31), (-0.03, -0.31), (-0.09, -0.11), (-0.07, 0.03)], 3), -0.895, 0.011, 0.005))
    st = [TB([(x, -0.0 - math.sqrt(max(0.0115 - x * x, 0.002)) * k, z) for x, z in ((-0.06, -0.5), (-0.03, -0.56), (0, -0.5), (0.03, -0.56), (0.06, -0.5))], [0.0072] * 5) for k in (1.18,)]
    sp = U(TR(TO((0, 0, 0), 0.085, 0.011), (0, 0.02, -0.79)), C((0, 0.09, -0.79), (0, 0.16, -0.79), 0.0115), TR(SL(star(8, 0.045, 0.024), 0.014, 0.003), (0, 0.18, -0.79), (0, 0, PI / 2)))
    return J(0.0, jn, Z(bt, "#8a4a22"), Z(hl, "#2a1a12"), Z(U(*st), "#f0d8a0"), Z(sp, "#d8dce0"))


@legp("Clown Shoe Leg", "Baggy spotted trousers over a gigantic shoe.", "flesh", "#f8d03a", "clown circus funny big", size=1.0)
def _(s):
    tr_ = displace(B(0.02, TB([(0, 0, 0), (0, 0.0, -0.35), (0, 0.02, -0.68)], [0.13, 0.15, 0.16])), 0.007, wave_noise(s, 14, 2))
    sp = [(S((0.155 * math.sin(a), 0.01 - 0.155 * math.cos(a), z), 0.045), c) for a, z, c in ((0, -0.2, "#e83a4a"), (0.9, -0.38, "#3a8ae0"), (-0.9, -0.36, "#3ab05a"), (0.2, -0.56, "#3a8ae0"), (1.8, -0.18, "#3ab05a"), (-1.7, -0.6, "#e83a4a"), (2.9, -0.4, "#e83a4a"), (-2.6, -0.2, "#3a8ae0"))]
    sk = TB([(0, 0.02, -0.66), (0, 0.02, -0.82)], [0.07, 0.07])
    sh = B(0.02, E((0, 0.0, -0.83), (0.105, 0.12, 0.075)), E((0, -0.13, -0.85), (0.1, 0.17, 0.058)), E((0, -0.32, -0.825), (0.15, 0.14, 0.085)))
    so = flat(SO([(0, 0.12), (0.1, 0.06), (0.105, -0.12), (0.16, -0.3), (0.1, -0.45), (0, -0.475), (-0.1, -0.45), (-0.16, -0.3), (-0.105, -0.12), (-0.1, 0.06)], 3), -0.902, 0.018, 0.008)
    bw = U(*[E((sg * 0.045, -0.12, -0.775), (0.045, 0.021, 0.026), (0, sg * 0.35, 0)) for sg in (-1, 1)], S((0, -0.125, -0.775), 0.02))
    return J(0.0, tint(tr_, *sp), Z(TO((0, 0.02, -0.67), 0.15, 0.024), "#f8f4ee"), tint(Z(sk, "#f8f4ee"), *[(BX((0, 0, z), (0.1, 0.1, 0.0125)), "#e83a4a") for z in (-0.72, -0.77)]), Z(sh, "#d82a30"), Z(U(so, bw), "#f8f8f4"))


@legp("Bunny Slipper Leg", "Pyjama leg and a slipper with floppy ears.", "flesh", "#8ab0e0", "slipper bunny pyjama cozy", size=0.9)
def _(s):
    py = displace(TB([(0, 0, 0), (0, -0.01, -0.36), (0, 0.02, -0.76)], [0.135, 0.115, 0.115]), 0.006, wave_noise(s, 15, 2))
    st = [(Shape(lambda P: -np.sin(np.arctan2(P[:, 0], P[:, 1]) * 9) * 0.02 - 0.009, v3((-0.2, -0.2, -0.8)), v3((0.2, 0.2, 0.2))), "#f0f4fa")]
    sl = displace(B(0.02, E((0, -0.04, -0.845), (0.115, 0.17, 0.075)), S((0, -0.17, -0.83), 0.095)), 0.006, wave_noise(s + 1, 55, 2, 10))
    er = B(0.006, M(TB([(0.045, -0.13, -0.75), (0.085, -0.08, -0.64), (0.13, -0.09, -0.62), (0.165, -0.13, -0.7)], [0.036, 0.042, 0.042, 0.028])))
    ey = Z(M(S((0.045, -0.243, -0.8), 0.0165)), INK)
    ns = Z(E((0, -0.268, -0.83), (0.021, 0.014, 0.0145)), "#f07a90")
    tt = Z(M(BX((0.0105, -0.258, -0.866), (0.0088, 0.008, 0.016), round_r=0.003)), "#ffffff")
    return J(0.0, tint(py, *st), Z(U(sl, er), "#f8f0f0"), ey, ns, tt, Z(E((0, -0.05, -0.908), (0.1, 0.16, 0.0125)), "#e0a8b0"))


@legp("Tank Tread Leg", "Armoured strut on a clanking caterpillar track.", "metal", "#5a6a4a", "tank tread vehicle robot", size=1.0)
def _(s):
    st = U(S((0, 0, 0), 0.12), C((0, 0, -0.05), (0, 0, -0.55), 0.06, 0.008), BX((0, 0, -0.3), (0.085, 0.075, 0.12), round_r=0.012), M(BX((0.1, 0, -0.68), (0.0145, 0.13, 0.05), round_r=0.006)), BX((0, 0, -0.57), (0.11, 0.075, 0.036), round_r=0.01))
    o = [(0.24, -0.7), (0.19, -0.63), (-0.19, -0.63), (-0.24, -0.7), (-0.15, -0.885), (0.15, -0.885)]
    lp = SO(o, 4)
    tr_ = V(TR(SL(lp, 0.15, 0.01), rot=(0, 0, PI / 2)), 0.002, TR(SL([(x * 0.84, -0.76 + (z + 0.76) * 0.72) for x, z in lp], 0.3), rot=(0, 0, PI / 2)))
    n = 24
    d = np.concatenate([[0], np.cumsum([math.dist(a, b) for a, b in zip(lp, lp[1:] + lp[:1])])])
    q = lp + lp[:1]
    cl = []
    for t in np.linspace(0, d[-1], n + 1)[:-1]:
        i = max(int(np.searchsorted(d, t, "right")) - 1, 0)
        a, b = q[i], q[min(i + 1, len(q) - 1)]
        u = (t - d[i]) / max(d[i + 1] - d[i], 1e-6)
        cl.append(TR(BX((0, 0, 0), (0.08, 0.0145, 0.014), round_r=0.004), (0, a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u), (math.atan2(b[1] - a[1], b[0] - a[0]), 0, 0)))
    wh = U(*[C((-0.066, y, z), (0.066, y, z), r, 0.006) for y, z, r in ((-0.165, -0.705, 0.052), (0.165, -0.705, 0.052), (-0.105, -0.81, 0.045), (0, -0.81, 0.045), (0.105, -0.81, 0.045))])
    return J(0.0, st, Z(U(tr_, *cl), "#2a2c2e"), Z(wh, "#8a9078"))


@legp("Hover Thruster Leg", "Footless leg riding a cone of blue flame.", "metal", "#e8ecf0", "hover jet rocket future")
def _(s):
    lg = U(S((0, 0, 0), 0.12), K((0, 0, -0.06), (0, -0.02, -0.36), 0.095, 0.065), S((0, -0.02, -0.4), 0.075), TB([(0, -0.02, -0.42), (0, 0, -0.55)], [0.065, 0.1]))
    nz = V(lathe([(0, -0.53), (0.09, -0.53), (0.105, -0.6), (0.08, -0.65), (0.125, -0.74), (0, -0.74)]), 0.003, lathe([(0, -0.66), (0.06, -0.66), (0.11, -0.76), (0, -0.76)]))
    fn = [TR(SL([(0.09, -0.5), (0.17, -0.62), (0.17, -0.72), (0.1, -0.64)], 0.02, 0.005), rot=(0, 0, a)) for a in (PI / 6, PI * 5 / 6, PI * 1.5)]
    fl = B(0.012, K((0, 0, -0.68), (0, 0, -0.91), 0.085, 0.0145), *[K((x, y, -0.7), (x * 1.1, y * 1.1, -0.85), 0.034, 0.0105) for x, y, _ in RG(6, 0.056)])
    rg = U(TO((0, -0.02, -0.36), 0.075, 0.0125), TO((0, 0, -0.6), 0.105, 0.0095))
    return J(0.0, lg, Z(U(nz, *fn), "#4a5260"), Z(fl, "#4ac0ff"), Z(rg, "#3a7ad0"))


@legp("Claw-and-Ball Table Leg", "Carved cabriole leg from haunted furniture.", "bone", "#6a3a1e", "furniture wood antique haunted", surf="bark", amp=0.25)
def _(s):
    lg = B(0.02, BX((0, 0, 0), (0.1, 0.1, 0.075), round_r=0.02), TB(bezier((0, -0.02, -0.05), (0, -0.26, -0.22), (0, 0.13, -0.55), (0, -0.03, -0.8), n=13), [0.1, 0.105, 0.105, 0.1, 0.09, 0.078, 0.066, 0.056, 0.049, 0.045, 0.045, 0.05, 0.055]))
    sc = M(TB([(0.03, -0.155, -0.14), (0.075, -0.13, -0.1), (0.08, -0.11, -0.17), (0.045, -0.13, -0.19), (0.05, -0.14, -0.15)], [0.013, 0.0135, 0.0125, 0.0115, 0.0095]))
    ac = TR(B(0.004, *[E((x, 0, -0.03 * abs(x) * 10), (0.02, 0.014, 0.065 - abs(x)), (0, x * 8, 0)) for x in (-0.04, -0.02, 0, 0.02, 0.04)]), (0, -0.155, -0.245), (-0.35, 0, 0))
    bl = S((0, -0.06, -0.855), 0.068)
    cl = [TB([(x * 0.4, y * 0.4 - 0.05, -0.785), (x * 1.02, y * 1.02 - 0.06, -0.82), (x * 1.02, y * 1.02 - 0.06, -0.885)], [0.028, 0.024, 0.0115]) for x, y, _ in RG(4, 0.075, phase=PI / 4)]
    return J(0.0, B(0.006, lg, *cl), Z(U(sc, ac), "#c89a4a"), Z(bl, "#a8763a"))


@legp("Marble Column Leg", "Fluted temple pillar cracked at the ankle.", "bone", "#e8e4da", "column marble temple ancient")
def _(s):
    sh = displace(K((0, 0, -0.1), (0, 0, -0.78), 0.1, 0.12), 0.011, lambda P: np.abs(np.cos(np.arctan2(P[:, 0], P[:, 1]) * 7)) * 2 - 1)
    cp = U(BX((0, 0, 0.0), (0.145, 0.145, 0.028), round_r=0.006), C((0, 0, -0.09), (0, 0, -0.02), 0.115, 0.012), *[TR(TO((0, 0, 0), r, 0.0145), (sg * 0.125, sy * 0.13, -0.07), (PI / 2, 0, 0)) for sg in (-1, 1) for sy in (-1, 1) for r in (0.04, 0.0165)])
    bs = U(TO((0, 0, -0.79), 0.115, 0.03), TO((0, 0, -0.835), 0.13, 0.026), BX((0, 0, -0.885), (0.165, 0.165, 0.028), round_r=0.006))
    ck = U(*[TB(p, [0.0085, 0.0095, 0.007]) for p in ([(0.03, -0.125, -0.7), (-0.01, -0.13, -0.6), (0.025, -0.12, -0.48)], [(-0.01, -0.13, -0.6), (-0.06, -0.11, -0.55), (-0.075, -0.09, -0.46)], [(0.115, 0.02, -0.75), (0.12, -0.02, -0.64), (0.115, 0.0, -0.52)])])
    iv = [Z(TB([(0.12 * math.cos(t * 9), 0.125 * math.sin(t * 9), -0.86 + 0.62 * t) for t in np.linspace(0, 1, 34)], [0.011] * 34), "#4a7a34")] + [Z(U(*[E((0.14 * math.cos(t * 9), 0.145 * math.sin(t * 9), -0.86 + 0.62 * t + 0.02), (0.03, 0.03, 0.024)) for t in np.linspace(0.05, 1, 13)]), "#5a9a3e")]
    return J(0.0, cut(U(sh, cp, bs), 0.002, ck, "#8a8478"), *iv)


@legp("Rooted Tree Leg", "Trunk spreading into a skirt of gnarled roots.", "bone", "#5a4330", "tree root wood forest", surf="bark", amp=1.2)
def _(s):
    tk = [TB([(0.05 * math.cos(a), 0.05 * math.sin(a), 0), (0.05 * math.cos(a + 1.2), 0.05 * math.sin(a + 1.2), -0.4), (0.045 * math.cos(a + 2.2), 0.045 * math.sin(a + 2.2), -0.72)], [0.09, 0.07, 0.065]) for a in (0, 2.1, 4.2)]
    rt = [TB(bezier((0.03 * x, 0.03 * y, -0.62), (0.1 * x, 0.1 * y, -0.78), (0.17 * x, 0.17 * y, -0.84), (0.29 * x + 0.03 * y, 0.29 * y - 0.03 * x, -0.895), n=8), TP(0.052, 0.014, 8)) for x, y, _ in RG(8, 1.0)]
    ms = [Z(E((x, y, z), (0.05, 0.034, 0.028)), "#6a9a3a") for x, y, z in ((0.06, -0.1, -0.2), (-0.09, -0.06, -0.52), (0.11, 0.02, -0.74))]
    mu = [Z(U(TB([(x, y, z), (x * 1.3, y * 1.3, z + 0.045)], [0.0125, 0.0115])), "#f0e6d0") for x, y, z in ((-0.1, -0.05, -0.36), (-0.105, -0.0, -0.42))] + [Z(clip_plane(E((x, y, z), (0.036, 0.036, 0.028)), (0, 0, z - 0.006), (0, 0, 1)), "#d83a2a") for x, y, z in ((-0.13, -0.065, -0.315), (-0.137, 0.0, -0.375))]
    return J(0.0, B(0.022, *tk, *rt), *ms, *mu)


@legp("Ball and Chain Leg", "Striped prison leg shackled to an iron ball.", "flesh", "#f0ece4", "prison chain ball escape", size=1.0)
def _(s):
    tr_ = displace(TB([(0, 0, 0), (0, -0.02, -0.4), (0, 0.02, -0.7)], [0.13, 0.11, 0.105]), 0.005, wave_noise(s, 16, 2))
    st = [(BX((0, 0, z), (0.3, 0.3, 0.03)), "#26262a") for z in np.linspace(0.1, -0.62, 7)]
    ft = B(0.02, TB([(0, 0.02, -0.68), (0, 0.02, -0.84)], [0.055, 0.052]), E((0, -0.06, -0.87), (0.062, 0.13, 0.036)), *[S((x, -0.185 + abs(x + 0.02) * 0.4, -0.88), 0.0215) for x in (-0.045, -0.015, 0.015, 0.043)])
    sh = U(TO((0, 0.02, -0.76), 0.068, 0.0215), BX((0.0, 0.1, -0.76), (0.026, 0.02, 0.024), round_r=0.005))
    ch = chain([(0, 0.12, -0.77), (0.03, 0.17, -0.82), (0.08, 0.2, -0.875), (0.14, 0.2, -0.885), (0.19, 0.17, -0.87)], 0.0235, 0.0095)
    bl = S((0.27, 0.13, -0.81), 0.1)
    return J(0.0, tint(tr_, *st), Z(ft, "#c89a80"), Z(U(sh, ch), "#8a9098"), Z(bl, "#2a2c30"))


@legp("Geta Sandal Leg", "Bare calf on tall wooden platform sandals.", "flesh", "#c08a6a", "sandal wood traditional", surf="skin")
def _(s):
    a, _i = organic_limb(dict(joints=[((0, 0, 0), 0.125), ((0, -0.04, -0.36), 0.085), ((0, 0.03, -0.68), 0.052)], muscle=[1.3, 1.35]), s)
    ft = B(0.02, a, E((0, -0.06, -0.735), (0.062, 0.14, 0.036)), S((0, 0.05, -0.725), 0.045), *[S((x, -0.195 + abs(x + 0.03) * 0.5, -0.745), 0.021) for x in (-0.042, -0.014, 0.014, 0.04)])
    sd = U(BX((0, -0.055, -0.785), (0.08, 0.185, 0.016), round_r=0.008), *[BX((0, y, -0.855), (0.075, 0.02, 0.058), round_r=0.004) for y in (-0.13, 0.035)])
    st = U(TB([(-0.012, -0.17, -0.77), (0.0, -0.13, -0.695), (0.066, -0.03, -0.71), (0.072, 0.02, -0.775)], [0.0125, 0.0155, 0.0155, 0.0125]), TB([(-0.012, -0.17, -0.77), (0.0, -0.13, -0.695), (-0.066, -0.03, -0.71), (-0.072, 0.02, -0.775)], [0.0125, 0.0155, 0.0155, 0.0125]))
    sh = displace(B(0.01, TB([(0, 0, 0.02), (0, -0.03, -0.3)], [0.175, 0.19])), 0.008, wave_noise(s, 16, 2))
    return J(0.0, ft, Z(sd, "#8a5a30"), Z(st, "#c82a2a"), Z(sh, "#2a3a6a"))


@legp("Jester Shoe Leg", "Two-tone tights curl into a belled toe.", "flesh", "#c82a4a", "jester bell carnival", size=0.9)
def _(s):
    lg = B(0.02, TB([(0, 0, 0), (0, -0.03, -0.4), (0, 0.02, -0.8)], [0.125, 0.09, 0.062]), E((0, -0.04, -0.86), (0.07, 0.13, 0.048)), TB(bezier((0, -0.13, -0.87), (0, -0.33, -0.9), (0, -0.42, -0.76), (0, -0.3, -0.7), n=10), TP(0.05, 0.0135, 10)))
    hf = (halfspace((0, 0, 0), (1, 0, 0), (0, -0.5, -1), (0.2, 0.2, 0.2)), "#2a9a6a")
    cf = [K((0.06 * x, 0.02 + 0.06 * y, -0.72), (0.12 * x, 0.02 + 0.12 * y, -0.78), 0.03, 0.0095) for x, y, _ in RG(7, 1.0)]
    bl = V(S((0, -0.285, -0.68), 0.034), 0.002, BX((0, -0.285, -0.708), (0.04, 0.005, 0.014)))
    bs = [S((0.125 * x, 0.02 + 0.125 * y, -0.788), 0.0155) for x, y, _ in RG(7, 1.0)]
    return J(0.0, tint(lg, hf), Z(U(*cf), "#f0c83a"), Z(U(bl, *bs), GOLD))


@legp("Suction Cup Leg", "Three stacked plungers climb smooth walls.", "slime", "#3a9ab0", "suction rubber climb robot")
def _(s):
    rd = U(TB([(0, 0, 0), (0, 0, -0.8)], [0.05, 0.045]), S((0, 0, 0), 0.115))
    cp = [lathe([(0, z), (0.05, z), (0.075, z - 0.05), (r, z - 0.1), (r - 0.01, z - 0.115), (0.06, z - 0.075), (0, z - 0.07)]) for z, r in ((-0.2, 0.135), (-0.42, 0.155), (-0.79, 0.2))]
    sp = TB(helix(0.066, 0.066, -0.54, -0.8, 4, 50), [0.0155] * 50)
    return J(0.0, Z(U(rd, sp), "#c8ccd2"), Z(U(*cp), "#3a9ab0"))


@legp("Rocking Runner Leg", "Turned spindle on a curved rocking-chair foot.", "bone", "#9a6a3a", "rocking chair wood cozy", size=1.0)
def _(s):
    sp = TR(lathe([(0, 0.06), (0.1, 0.06), (0.11, 0.0), (0.075, -0.05), (0.05, -0.08), (0.075, -0.13), (0.05, -0.18), (0.06, -0.3), (0.085, -0.42), (0.06, -0.52), (0.045, -0.56), (0.07, -0.6), (0.045, -0.64), (0.05, -0.76), (0.06, -0.85), (0, -0.85)], 0.008), (0, 0, 0))
    rn = TB([(0, 0.46 * math.sin(a), 0.15 - 1.03 * math.cos(a * 0.9)) for a in np.linspace(-0.95, 0.95, 19)], [0.026] + [0.036] * 17 + [0.026])
    cu = U(TO((0, -0.39, -0.47 + 0.0), 0.0, 0.0) if False else S((0, -0.375, -0.53), 0.045), S((0, 0.375, -0.53), 0.045))
    fl = [Z(U(*[E((0.07 * math.sin(a) + 0, -0.07 * math.cos(a), -0.42 + dz), (0.012, 0.012, 0.022)) for a, dz in ((0, 0), (0.35, 0.02), (-0.35, 0.02), (0.35, -0.02), (-0.35, -0.02))]), "#f0d8a0")]
    return J(0.0, B(0.006, sp, rn, cu), *fl)


@legp("Hand Foot Leg", "Walks on a wide knuckled hand.", "flesh", "#7a6a8a", "hand ape weird surreal", surf="skin")
def _(s):
    a, _i = organic_limb(dict(joints=[((0, 0, 0), 0.125), ((0, -0.09, -0.4), 0.085), ((0, 0.05, -0.76), 0.058)]), s)
    pm = E((0, 0.0, -0.82), (0.09, 0.09, 0.045))
    f = []
    for x, L in ((-0.075, 0.9), (-0.027, 1.05), (0.022, 1.05), (0.07, 0.92)):
        q = [(x, -0.06, -0.815), (x * 1.5, -0.15 * L, -0.78), (x * 1.8, -0.24 * L, -0.865), (x * 1.9, -0.3 * L, -0.888)]
        f.append(J(0.0, B(0.008, TB(q, [0.036, 0.034, 0.03, 0.024]), S(q[1], 0.037)), Z(E(T(v3(q[3]) + v3((0, -0.012, 0.012))), (0.0165, 0.021, 0.0115)), "#e8dcd0")))
    th = J(0.0, TB([(0.07, 0.0, -0.83), (0.17, -0.04, -0.84), (0.22, -0.11, -0.888)], [0.036, 0.032, 0.025]), Z(E((0.226, -0.122, -0.877), (0.0165, 0.02, 0.011)), "#e8dcd0"))
    return J(0.012, B(0.025, a, pm), *f, th)


# ================================================================= WINGS


@wingp("Barred Owl Wing", "Broad silent wing with soft speckled bars.", "flesh", "#a8845a", "owl bird feather night", size=1.2)
def _(s):
    ar = TB([(0, 0, 0), (0.3, -0.01, 0.2), (0.62, 0, 0.18)], [0.075, 0.06, 0.036])
    pr = [feather((0.08 + 0.075 * i, 0.1 + 0.012 * i), PI - 0.15 - 0.06 * i, 0.46 + 0.012 * i, 0.062, 0.021, y=0.008 * (i % 2)) for i in range(7)] + [feather((0.6, 0.18), a, 0.56 - 0.02 * k, 0.062, 0.021, y=0.008 * (k % 2)) for k, a in enumerate((2.45, 2.2, 1.95, 1.7, 1.45))]
    cv = [feather((0.05 + 0.085 * i, 0.17), PI - 0.2 - 0.08 * i, 0.2, 0.055, 0.024, y=-0.021) for i in range(8)]
    st = [(Shape(lambda P: np.sin(np.hypot(P[:, 0] - 0.1, P[:, 2] - 0.25) * 62) * 0.02 + 0.006, v3((-0.1, -0.02, -0.6)), v3((1.3, 0.1, 0.5))), "#4a3420")]
    return J(0.0, tint(U(*pr), *st), Z(B(0.012, U(*cv), ar), "#d8bc8e"))


@wingp("Flying Fish Fin Wing", "Ray-ribbed sea wing with water beads.", "slime", "#3a7ab0", "fish sea fin glide", size=1.1)
def _(s):
    tips = [(0.45, 0.36), (0.8, 0.34), (1.02, 0.2), (1.0, 0.0), (0.82, -0.18), (0.55, -0.26), (0.28, -0.24)]
    m, b = membrane(tips, (0.02, 0.02), 0.018, 0.07, 0.024, 0.0095)
    f2 = [TB([(0.02, 0, 0.02), ((x + xx) / 4 + 0.02, 0, (z + zz) / 4 + 0.02), ((x + xx) / 2 * 0.95, 0, (z + zz) / 2 * 0.95)], [0.014, 0.0105, 0.0085]) for (x, z), (xx, zz) in zip(tips, tips[1:])]
    sp = [(S((x, 0, z), 0.045), "#c8ecf8") for x, z in ((0.5, 0.2), (0.7, 0.1), (0.8, 0.25), (0.55, -0.05), (0.4, -0.13), (0.85, 0.02))]
    return J(0.0, tint(m, *sp), Z(U(b, *f2, S((0, 0, 0.02), 0.045)), "#1c3a5a"))


@wingp("Manta Ray Wing", "Thick smooth sea wing, white beneath.", "slime", "#22303e", "manta ray sea glide", size=1.1)
def _(s):
    o = SO([(-0.02, 0.2), (0.35, 0.24), (0.75, 0.2), (1.12, -0.02), (0.72, -0.05), (0.35, -0.2), (-0.02, -0.26)], 5)
    w = Shape(lambda P: 0, v3((0, 0, 0)), v3((0, 0, 0)))
    f = poly2(o)
    w = Shape(lambda P: np.maximum(np.abs(P[:, 1] + 0.12 * P[:, 0] ** 2) - 0.012 - 0.045 * np.clip(-f(P[:, 0], P[:, 2]) * 6, 0, 1) * np.clip(1.15 - P[:, 0], 0, 1), f(P[:, 0], P[:, 2])) * 0.7, v3((-0.05, -0.25, -0.3)), v3((1.15, 0.08, 0.27)))
    ub = halfspace((0, 0.012, 0), (0, 1, 0), (-0.1, -0.05, -0.3), (0.6, 0.1, 0.3))
    ub = Shape(lambda P: 0.014 - (P[:, 1] + 0.12 * P[:, 0] ** 2), v3((-0.05, -0.25, -0.3)), v3((1.15, 0.12, 0.27)))
    gl = [TB([(0.1, -0.045, 0.06 - 0.05 * i), (0.22, -0.06, 0.05 - 0.05 * i)], [0.0095, 0.0085]) for i in range(5)]
    return J(0.0, cut(w, 0.003, U(*gl), "#0c1016"), Z(E((0, 0, -0.02), (0.05, 0.06, 0.17)), "#22303e")) if False else (V(U(w, E((0, 0, -0.02), (0.045, 0.055, 0.18))), 0.003, *gl), [(ub, "#eef2f4")])


@wingp("Emperor Moth Wing", "Dusty velvet wings with staring eyespots.", "flesh", "#a86a4a", "moth insect eyespot night", size=1.1, surf="fur", amp=0.4)
def _(s):
    u = SO([(0.0, 0.05), (0.25, 0.32), (0.65, 0.52), (0.98, 0.5), (0.86, 0.22), (0.45, 0.02)], 5)
    lo = SO([(0.0, 0.06), (0.4, 0.05), (0.66, -0.1), (0.64, -0.36), (0.36, -0.46), (0.12, -0.24)], 5)
    a = U(SL(u, 0.026, 0.008), TR(SL(lo, 0.024, 0.008), (0, 0.012, 0)))
    pt = []
    for x, z, r in ((0.6, 0.3, 0.1), (0.42, -0.2, 0.115)):
        pt += [(C((x, -0.1, z), (x, 0.1, z), r), "#f0dca8"), (C((x, -0.1, z), (x, 0.1, z), r * 0.78), "#1c1a22"), (C((x, -0.1, z), (x, 0.1, z), r * 0.5), "#3a8ac8"), (C((x - r * 0.12, -0.1, z + r * 0.16), (x - r * 0.12, 0.1, z + r * 0.16), r * 0.2), "#ffffff")]
    ed = [(Shape(lambda P, f=poly2(o), d=d: np.abs(f(P[:, 0], P[:, 2]) + d) - 0.014, v3((0.1, -0.05, -0.5)), v3((1.05, 0.05, 0.6))), "#5a2a24") for o, d in ((u, 0.05), (lo, 0.045))]
    b = TB([(0, 0, 0.05), (0.25, -0.012, 0.3), (0.65, -0.012, 0.51), (0.95, 0, 0.5)], [0.036, 0.022, 0.018, 0.011])
    return tint(U(a, b, S((0, 0, 0.05), 0.045)), *ed, *pt)


@wingp("Ladybird Wing Case", "Domed red shell hinged over a gauzy wing.", "chitin", "#c8221c", "ladybug beetle shell cute", size=0.9)
def _(s):
    sh = V(clip_plane(E((0.3, 0, 0.12), (0.34, 0.15, 0.24), (0, -0.45, 0)), (0, 0.01, 0), (0, -1, 0)), 0.004, E((0.3, 0.02, 0.12), (0.31, 0.13, 0.215), (0, -0.45, 0)))
    dt = [(S(p, r), INK) for p, r in (((0.18, -0.13, 0.13), 0.062), ((0.42, -0.12, 0.27), 0.062), ((0.4, -0.13, 0.08), 0.05), ((0.24, -0.1, 0.27), 0.04), ((0.57, -0.05, 0.22), 0.04))]
    o = SO([(0.02, 0.02), (0.3, 0.1), (0.72, 0.06), (0.86, -0.08), (0.7, -0.22), (0.35, -0.2), (0.1, -0.08)], 5)
    g = TR(SL(o, 0.018, 0.005), (0, 0.045, 0))
    v = [TB([(0.03, 0.036, 0.01), ((x + 0.03) / 2, 0.034, z / 2 + 0.03), (x, 0.036, z)], [0.0125, 0.01, 0.0085]) for x, z in ((0.76, 0.02), (0.8, -0.1), (0.66, -0.2), (0.4, -0.19))]
    return J(0.0, (sh, [(grow(sh, 0.002), "#c8221c"), *dt]), Z(g, "#d8c89a"), Z(U(*v, S((0, 0.02, 0.01), 0.05)), "#3a2a20"))


@wingp("Maple Seed Wing", "Papery samara blade that spins as it falls.", "flesh", "#c8a05a", "seed maple nature spin", size=1.0)
def _(s):
    o = SO([(0.05, 0.06), (0.3, 0.14), (0.7, 0.18), (1.0, 0.08), (0.96, -0.12), (0.6, -0.2), (0.25, -0.1), (0.06, -0.05)], 5)
    v = [TB([(0.08, -0.008, 0.06), (0.25 + 0.05 * i, -0.012, 0.11 - 0.008 * i), (0.4 + 0.09 * i, -0.01, -0.13 + 0.025 * max(i - 3, 0))], [0.013, 0.0105, 0.0078]) for i in range(7)]
    rb = TB([(0.02, 0, 0.05), (0.3, -0.005, 0.14), (0.7, -0.005, 0.175), (0.98, 0, 0.08)], [0.036, 0.028, 0.02, 0.0115])
    sd = B(0.02, E((0.04, 0, 0.02), (0.11, 0.06, 0.08), (0, -0.3, 0)), S((0, 0, 0), 0.05))
    return J(0.0, SL(o, 0.02, 0.006), Z(U(rb, *v), "#9a6a30"), Z(sd, "#6a8a3a"))


@wingp("Jungle Leaf Wing", "Split tropical leaf with natural holes.", "flesh", "#2f7a3a", "leaf plant jungle green", size=1.1)
def _(s):
    p = [(0.0, 0.03)]
    top, bot = [], []
    for i in range(6):
        x = 0.16 + 0.15 * i
        h = 0.34 * math.sin(PI * (0.2 + 0.72 * i / 6))
        top += [(x - 0.03, 0.06), (x - 0.02 + 0.07, h), (x + 0.085 + 0.05, h * 0.86)]
        bot += [(x - 0.03, -0.03), (x - 0.02 + 0.07, -h), (x + 0.085 + 0.05, -h * 0.86)]
    o = p + top + [(1.12, 0.01)] + bot[::-1]
    hl = [E((x, 0, z), (0.036, 0.1, 0.016), (0, -0.9 * np.sign(z), 0)) for x, z in ((0.3, 0.1), (0.3, -0.08), (0.46, 0.12), (0.46, -0.1), (0.62, 0.11), (0.62, -0.09))]
    v = [TB([(0, 0, 0.0), (0.5, -0.012, 0.015), (1.1, 0, 0.01)], [0.036, 0.022, 0.0095])] + [TB([(0.16 + 0.15 * i, -0.012, 0.01), (0.24 + 0.15 * i, -0.01, sg * 0.3 * math.sin(PI * (0.2 + 0.72 * i / 6)))], [0.0125, 0.0075]) for i in range(6) for sg in (-1, 1)]
    return J(0.0, V(SL(o, 0.02, 0.006), 0.003, *hl), Z(U(*v), "#a8c86a"))


@wingp("Orchid Petal Wing", "Soft magenta petals freckled with gold.", "flesh", "#d85ab0", "flower petal orchid pretty", size=1.0)
def _(s):
    pt = []
    for a, L, w, y in ((0.95, 0.72, 0.2, 0.01), (1.62, 0.85, 0.19, -0.004), (2.3, 0.6, 0.17, 0.014)):
        o = SO([(0, 0), (w * 0.5, L * 0.25), (w, L * 0.62), (w * 0.6, L * 0.95), (0, L), (-w * 0.6, L * 0.95), (-w, L * 0.62), (-w * 0.5, L * 0.25)], 4)
        q = warp(SL(o, 0.024, 0.008), lambda P, L=L: np.stack([P[:, 0], P[:, 1] - 0.022 * np.sin(P[:, 0] * 30) * np.clip(P[:, 2] / L, 0, 1), P[:, 2]], 1), 0.03)
        v = [TB([(0, -0.012, 0.05), (x * 0.6, -0.016, L * 0.5), (x, -0.01, L * 0.85)], [0.0125, 0.0105, 0.0075]) for x in (-w * 0.5, 0, w * 0.5)]
        dt = [(S((x, -0.01, z), 0.017), "#f8d04a") for x, z in scatter(int(a * 9), 11, w * 0.5, L * 0.13, 0.036)]
        dt = [(TR(s_, (0, 0, L * 0.36)), c) for s_, c in dt]
        pt.append(MV(J(0.0, tint(Z(q, "#d85ab0"), (E((0, 0, 0), (w * 0.8, 0.1, L * 0.34)), "#f8e8f4"), *dt), Z(U(*v), "#a02a7a")), (0, y, 0), (0, a, 0)))
    return J(0.0, *pt, Z(B(0.01, S((0, 0, 0), 0.055), K((0, -0.03, 0), (0.05, -0.1, -0.03), 0.036, 0.018)), "#f8d04a"))


@wingp("Spider Silk Wing", "Dew-beaded web stretched over black bone.", "chitin", "#1f1c22", "web spider silk gothic", size=1.1)
def _(s):
    r = (0.03, 0.0)
    tips = [(0.3, 0.5), (0.75, 0.5), (1.08, 0.26), (0.98, -0.1), (0.62, -0.36), (0.22, -0.42)]
    bn = [TB([(r[0], 0, r[1]), ((x + r[0]) / 2, -0.03, z / 2 + 0.03), (x, 0, z)], [0.03, 0.02, 0.0105]) for x, z in tips]
    wb, dw = [], []
    for k in (0.3, 0.48, 0.66, 0.84):
        for (x, z), (xx, zz) in zip(tips, tips[1:]):
            a, b = v3((r[0] + (x - r[0]) * k, -0.02 * (1 - k), z * k + 0.02 * (1 - k))), v3((r[0] + (xx - r[0]) * k, -0.02 * (1 - k), zz * k + 0.02 * (1 - k)))
            m = (a + b) / 2 * 0.93 + v3((r[0], 0, 0)) * 0.07
            wb.append(TB([T(a), T(m), T(b)], [0.0082] * 3))
            dw.append(S(T(m), 0.0165))
    return J(0.0, U(*bn, S((0, 0, 0), 0.045)), Z(U(*wb), "#e8ecf2"), Z(U(*dw), "#a8e0f8"))


@wingp("Junk Sail Wing", "Battened crimson sailcloth with rope rigging.", "flesh", "#a8322a", "sail ship boat cloth", size=1.1)
def _(s):
    o = [(0.04, -0.25), (0.02, 0.2), (0.3, 0.46), (0.85, 0.6), (1.05, 0.3), (0.98, 0.02), (0.8, -0.18), (0.45, -0.3)]
    c = warp(SL(o, 0.022, 0.006), lambda P: np.stack([P[:, 0], P[:, 1] - 0.022 * np.cos(np.arctan2(P[:, 2] + 0.02, P[:, 0]) * 20), P[:, 2]], 1), 0.026)
    bt = [TB([(0.03, -0.02, -0.02 + 0.06 * i - 0.1), (x, -0.02, z)], [0.0165, 0.0125]) for i, (x, z) in enumerate(((0.5, -0.29), (0.82, -0.17), (1.0, 0.03), (1.06, 0.3), (0.95, 0.46), (0.85, 0.6)))]
    ms = TB([(0, 0, -0.28), (0, 0, 0.0), (0.02, 0, 0.24)], [0.026, 0.036, 0.022])
    rp = TB([(1.06, 0, 0.3), (1.1, 0, 0.1), (1.0, 0, 0.03), (0.98, 0, -0.1), (0.82, 0, -0.17), (0.7, 0, -0.28), (0.5, 0, -0.29)], [0.0095] * 7)
    pc = [(BX((0.62, 0, 0.12), (0.07, 0.1, 0.055), (0, 0.3, 0)), "#e0b07a")]
    return J(0.0, tint(c, *pc), Z(U(*bt, ms), WOOD), Z(rp, "#e8dcb8"))


@wingp("Paper Plane Wing", "Crisp folded paper with ruled blue lines.", "flesh", "#f8f8f4", "paper plane school origami", size=1.0)
def _(s):
    def tri(a, b, c, t=0.012):
        a, b, c = v3(a), v3(b), v3(c)
        n = np.cross(b - a, c - a)
        n = n / np.linalg.norm(n)
        es = []
        for p, q, o in ((a, b, c), (b, c, a), (c, a, b)):
            m = np.cross(q - p, n)
            m = m / np.linalg.norm(m)
            es.append((p, m if (o - p) @ m < 0 else -m))
        return Shape(lambda P: np.maximum.reduce([np.abs((P - a) @ n) - t] + [(P - p) @ m for p, m in es]), np.minimum(np.minimum(a, b), c) - t, np.maximum(np.maximum(a, b), c) + t)
    w = U(tri((0, 0.0, 0.42), (0, 0, -0.32), (1.0, -0.06, -0.3)), tri((0, 0, 0.42), (0.0, 0.02, -0.32), (0.05, 0.2, -0.32)), tri((0, -0.018, 0.42), (0.35, -0.045, 0.12), (0.1, -0.05, -0.2)))
    ln = [(BX((0.4, 0, z), (0.7, 0.3, 0.0065)), "#7aa8e0") for z in np.linspace(-0.27, 0.36, 13)] + [(TR(BX((0, 0, 0), (0.0075, 0.3, 0.6)), (0.13, 0, 0)), "#e87a7a")]
    return tint(U(w, E((0.0, 0, 0), (0.024, 0.036, 0.12))), *ln)


@wingp("Ornithopter Wing", "Inventor's canvas wing of struts and pulleys.", "bone", "#b08a5a", "inventor wood canvas renaissance", size=1.2)
def _(s):
    tips = [(0.95, 0.42), (1.12, 0.12), (0.95, -0.14), (0.68, -0.28), (0.38, -0.34), (0.1, -0.3)]
    sp = TB([(0, 0, 0), (0.38, 0, 0.3), (0.95, 0, 0.42)], [0.036, 0.028, 0.018])
    rt = [(0.92, 0.4), (0.78, 0.38), (0.6, 0.35), (0.42, 0.31), (0.24, 0.2), (0.06, 0.05)]
    rb = [TB([(x, 0, z), ((x + a) / 2, -0.03, (z + b) / 2), (a, 0, b)], [0.018, 0.0145, 0.0105]) for (x, z), (a, b) in zip(rt, tips)]
    cv = SL([(0, 0.0), (0.38, 0.3), (0.95, 0.42)] + [q for i, t in enumerate(tips[1:]) for q in ([t] if i == len(tips) - 2 else [t, ((t[0] + tips[i + 2][0]) / 2 * 0.96, (t[1] + tips[i + 2][1]) / 2 + 0.03)])], 0.018, 0.004)
    ro = [TB([(0.08, -0.09, 0.08), (x, -0.02, z)], [0.0085, 0.0085]) for x, z in ((0.42, 0.31), (0.62, 0.1), (0.72, 0.36))]
    pu = U(TR(TO((0, 0, 0), 0.036, 0.0145), (0.08, -0.09, 0.08), (PI / 2, 0, 0)), C((0.08, -0.1, 0.08), (0.08, 0.0, 0.07), 0.0125), S((0, 0, 0), 0.055))
    return J(0.0, Z(cv, "#ead9b4"), U(sp, *rb), Z(U(*ro), "#6a4a2a"), Z(pu, BRASS))


@wingp("Biplane Wing", "Doubled doped-canvas wings braced with wire.", "metal", "#c8342a", "biplane aeroplane pilot retro", size=1.1)
def _(s):
    w = [U(BX((0.52, 0.0, z), (0.5, 0.034, 0.14), round_r=0.03), C((1.0, 0, z - 0.075), (1.0, 0, z + 0.075), 0.034) if False else E((1.0, 0, z), (0.1, 0.034, 0.14))) for z in (0,)]
    def slab(z0):
        return TR(E((0, 0, 0), (0.55, 0.15, 0.022)), (0.52, 0.0, z0))
    pl = [Shape(lambda P, z0=z0: np.maximum(np.maximum(np.sqrt((P[:, 1] / 0.17) ** 2 + ((P[:, 2] - z0) / 0.03) ** 2) - 1, 0) * 0.03 + (np.sqrt((P[:, 1] / 0.17) ** 2 + ((P[:, 2] - z0) / 0.03) ** 2) - 1) * 0.02, np.abs(P[:, 0] - 0.52) - 0.52) * 0.9, v3((-0.02, -0.18, z0 - 0.035)), v3((1.05, 0.18, z0 + 0.035))) for z0 in (0.16, -0.16)]
    st = [C((x, y, -0.16), (x, y, 0.16), 0.0135) for x in (0.4, 0.85) for y in (-0.09, 0.09)]
    wr = [C((a, y, za), (b, y, -za), 0.0078) for a, b in ((0.4, 0.85),) for za in (-0.155, 0.155) for y in (-0.09, 0.09)]
    rd = [(TO((0.66, 0, 0), 0.0, 0.0), RED)] if False else [(C((0.68, 0, 0.1), (0.68, 0, 0.3), 0.11), "#f4f0e6"), (C((0.68, 0, 0.1), (0.68, 0, 0.3), 0.055), "#2a4a9a")]
    rt = U(BX((0.02, 0, 0), (0.034, 0.12, 0.19), round_r=0.02))
    return J(0.0, tint(Z(U(*pl), "#c8342a"), *rd), Z(U(*st), WOOD), Z(U(*wr), SILVER), Z(rt, "#c8342a"))


@wingp("Rotor Blade Wing", "Spinning helicopter hub on a stub pylon.", "metal", "#4a5058", "helicopter rotor machine fly", size=1.1)
def _(s):
    py = U(TB([(0, 0, 0), (0.3, 0, 0.06), (0.52, 0, 0.1)], [0.065, 0.05, 0.05]), C((0.52, 0, 0.05), (0.52, 0, 0.26), 0.034, 0.005), C((0.52, 0, 0.0), (0.52, 0, 0.12), 0.07, 0.014))
    hb = U(C((0.52, 0, 0.21), (0.52, 0, 0.28), 0.06, 0.01), S((0.52, 0, 0.29), 0.036))
    bl = [TR(U(BX((0.31, 0, 0), (0.24, 0.045, 0.011), (0.16, 0, 0), 0.008), C((0.03, 0, 0), (0.1, 0, 0), 0.0165)), (0.52, 0, 0.245), (0, 0, a)) for a in (0.35, 0.35 + PI / 2, 0.35 + PI, 0.35 + 1.5 * PI)]
    tp = [(Shape(lambda P: 0.455 - np.hypot(P[:, 0] - 0.52, P[:, 1]), v3((-0.1, -0.6, 0.18)), v3((1.15, 0.6, 0.32))), "#f0c020")]
    return J(0.0, py, tint(Z(U(*bl), "#2a2c30"), *tp), Z(hb, "#c84a2a"), Z(U(S((0.52, 0, -0.0), 0.026)), "#ff3a3a"))


@wingp("Hang Glider Wing", "Rainbow nylon pulled tight over tubes.", "flesh", "#f04a3a", "glider sport rainbow fly", size=1.1)
def _(s):
    o = [(0.0, 0.42), (0.55, 0.28), (1.1, 0.0), (0.98, -0.02), (0.78, -0.1), (0.52, -0.14), (0.26, -0.24), (0.0, -0.28)]
    c = SL(o, 0.02, 0.005)
    st = [(Shape(lambda P, a=a, b=b: np.maximum(a - (P[:, 0] * 0.95 + (0.42 - P[:, 2]) * 0.35), (P[:, 0] * 0.95 + (0.42 - P[:, 2]) * 0.35) - b), v3((-0.05, -0.05, -0.3)), v3((1.15, 0.05, 0.5))), col) for a, b, col in ((0.0, 0.2, "#f04a3a"), (0.2, 0.36, "#f89a2a"), (0.36, 0.52, "#f8e04a"), (0.52, 0.68, "#4ac05a"), (0.68, 0.86, "#3a8ae0"), (0.86, 1.4, "#7a4ad0"))]
    tb_ = U(TB([(0, 0, 0.43), (0.55, 0, 0.29), (1.11, 0, 0.0)], [0.018, 0.0165, 0.0115]), C((0, 0, 0.43), (0, 0, -0.29), 0.0175), C((0, -0.012, 0.03), (0.84, -0.012, 0.13), 0.0135), *[TB([(0, 0, z), (x, 0, zz)], [0.0085, 0.0085]) for z, x, zz in ((-0.05, 0.78, -0.1), (-0.15, 0.52, -0.14), (-0.22, 0.26, -0.24))])
    bar = TB([(0.02, 0, 0.05), (0.12, -0.2, -0.05), (0.0, -0.2, -0.05)], [0.0105] * 3)
    return J(0.0, tint(c, *st), Z(U(tb_, bar), "#d0d6dc"))


@wingp("Stained Glass Wing", "Leaded panes glow like a chapel window.", "metal", "#26262a", "glass colour chapel gothic", size=1.1)
def _(s):
    o = SO([(0.0, 0.0), (0.2, 0.34), (0.62, 0.52), (1.02, 0.44), (1.05, 0.16), (0.78, -0.12), (0.5, -0.34), (0.2, -0.24)], 4)
    rng = np.random.default_rng(8)
    f = poly2(o)
    sd = np.array([p for p in ((rng.uniform(0, 1.05), rng.uniform(-0.35, 0.52)) for _ in range(400)) if f(np.array([p[0]], np.float32), np.array([p[1]], np.float32))[0] < -0.03])
    keep = []
    for p in sd:
        if all(np.hypot(*(p - q)) > 0.17 for q in keep):
            keep.append(p)
    keep = np.array(keep, np.float32)

    def dd(P):
        return np.hypot(P[:, 0][:, None] - keep[:, 0], P[:, 2][:, None] - keep[:, 1])

    def lead(P):
        d = np.sort(dd(P), 1)
        return np.maximum(np.maximum(0.011 - 0, (d[:, 1] - d[:, 0]) * 0.5 - 0.0), 0) - 0.0115
    ld = Shape(lambda P: np.maximum(np.maximum((np.sort(dd(P), 1)[:, 1] - np.sort(dd(P), 1)[:, 0]) * 0.5 - 0.0115, np.abs(P[:, 1]) - 0.0185), f(P[:, 0], P[:, 2])), v3((-0.05, -0.03, -0.4)), v3((1.1, 0.03, 0.6)))
    rim = loop([(x, 0, z) for x, z in o], 0.0185)
    gl = SL(o, 0.018, 0.003)
    cs = ("#d8342a", "#2a6ad0", "#f0b82a", "#3aa85a", "#8a4ac8", "#3ab8c8", "#e8762a")
    cp = [(Shape(lambda P, k=k: np.where(np.argmin(dd(P), 1) % 7 == k, -1.0, 1.0), v3((-0.05, -0.012, -0.4)), v3((1.1, 0.012, 0.6))), c) for k, c in enumerate(cs)]
    return J(0.0, tint(gl, *cp), Z(U(ld, rim, S((0, 0, 0), 0.05)), "#26262a"))


@wingp("Wildfire Wing", "Roaring sheet of flame shaped like feathers.", "glow", "#f0521a", "fire flame phoenix hot", size=1.1)
def _(s):
    f = [BZ((0.05 + 0.1 * i, 0.008 * (-1) ** i, 0.1 + 0.03 * i), (0.12 + 0.13 * i, 0, 0.12), (0.2 + 0.16 * i, 0, -0.2), (0.12 + 0.165 * i + 0.05 * (i % 2), 0.0, -0.42 + 0.075 * i), 0.055, 0.0115, 9) for i in range(6)] + [BZ((0.55, 0, 0.26), (0.8, 0, 0.36), (0.95, 0, 0.3), (x, 0, z), 0.052, 0.0115, 9) for x, z in ((1.15, 0.42), (1.18, 0.2), (1.08, 0.02))]
    ar = TB([(0, 0, 0), (0.28, 0, 0.24), (0.62, 0, 0.27)], [0.07, 0.075, 0.055])
    i_ = [BZ((0.05 + 0.1 * i, -0.045, 0.12 + 0.03 * i), (0.12 + 0.12 * i, -0.05, 0.12), (0.18 + 0.14 * i, -0.036, -0.05), (0.13 + 0.15 * i, -0.02, -0.18 + 0.05 * i), 0.03, 0.0105, 8) for i in range(6)]
    return J(0.0, Z(B(0.02, ar, *f), "#f0521a"), Z(B(0.012, *i_, TB([(0.05, -0.05, 0.06), (0.3, -0.055, 0.25), (0.75, -0.036, 0.3)], [0.03, 0.036, 0.0145])), "#ffd23a"))


@wingp("Icicle Wing", "Frozen branch fringed with hanging icicles.", "glow", "#b0e0f4", "ice frost winter cold", size=1.1)
def _(s):
    p = bezier((0, 0, 0), (0.2, 0, 0.42), (0.7, 0, 0.5), (1.1, 0, 0.32), n=24)
    rng = np.random.default_rng(s)
    ic = []
    for i in range(1, 24):
        L = (0.2 + 0.4 * math.sin(PI * i / 25)) * rng.uniform(0.55, 1.0)
        ic.append(TB([p[i], T(v3(p[i]) + v3((0.01, 0.0, -L * 0.5))), T(v3(p[i]) + v3((0.02, 0.0, -L)))], [0.03, 0.0215, 0.0078]))
    sn = B(0.016, *[E(T(v3(q) + v3((0, 0, 0.022))), (0.045, 0.036, 0.021)) for q in p[2:-1:2]])
    sh = [K(p[i], T(v3(p[i]) + v3((0.04, 0, 0.12))), 0.02, 0.0078) for i in (6, 11, 16, 20)]
    return J(0.0, B(0.008, TB(p, TP(0.05, 0.02, 24)), *ic, *sh), Z(sn, "#ffffff"))


@wingp("Storm Cloud Wing", "Billowing thunderhead crackling with bolts.", "slime", "#6a7484", "cloud storm lightning weather", size=1.1)
def _(s):
    c = B(0.03, *[S(p, r) for p, r in (((0.06, 0, 0.0), 0.085), ((0.2, 0, 0.12), 0.14), ((0.4, 0.02, 0.24), 0.17), ((0.62, 0, 0.27), 0.17), ((0.84, 0.01, 0.2), 0.14), ((1.0, 0, 0.1), 0.095), ((0.3, -0.03, 0.02), 0.12), ((0.52, -0.02, 0.09), 0.14), ((0.74, -0.03, 0.08), 0.12), ((0.48, -0.09, 0.22), 0.1), ((0.7, -0.08, 0.2), 0.09))])
    bl = [TB(q, [0.021, 0.018, 0.0165, 0.0085]) for q in ([(0.3, 0, -0.06), (0.24, 0, -0.2), (0.33, 0, -0.22), (0.25, 0, -0.42)], [(0.56, 0, -0.02), (0.5, 0, -0.2), (0.61, 0, -0.23), (0.52, 0, -0.48)], [(0.82, 0, 0.0), (0.78, 0, -0.13), (0.87, 0, -0.16), (0.8, 0, -0.34)])]
    tp = (Shape(lambda P: 0.23 - P[:, 2] + 0.02 * np.sin(P[:, 0] * 22), v3((-0.1, -0.25, 0.15)), v3((1.2, 0.25, 0.5))), "#b8c0cc")
    return J(0.0, tint(c, tp), Z(U(*bl), "#ffe83a"))


@wingp("Open Book Wing", "Fluttering pages fan out from a leather spine.", "flesh", "#6a2a2a", "book pages paper library", size=1.0)
def _(s):
    pg, tx = [], []
    for i, a in enumerate(np.linspace(0.35, 2.55, 8)):
        L = 0.8 - 0.05 * abs(i - 3)
        o = [(-0.012, 0.03), (-0.13, L * 0.5), (-0.15, L), (0.15, L), (0.13, L * 0.5), (0.012, 0.03)]
        q = warp(SL(o, 0.0165, 0.003), lambda P, L=L: np.stack([P[:, 0], P[:, 1] - 0.03 * np.sin(P[:, 2] / L * 4 + P[:, 0] * 6), P[:, 2]], 1), 0.04)
        ln = [warp(BX((0.0, 0, L * k), (0.09, 0.0125, 0.0068)), lambda P, L=L: np.stack([P[:, 0], P[:, 1] - 0.03 * np.sin(P[:, 2] / L * 4 + P[:, 0] * 6), P[:, 2]], 1), 0.04) for k in np.linspace(0.55, 0.92, 6)]
        pg.append(TR(q, (0, 0.016 * (i - 3.5), 0), (0, a, 0)))
        tx.append(TR(U(*ln), (0, 0.016 * (i - 3.5), 0), (0, a, 0)))
    cv = [TR(BX((0, 0, 0.36), (0.13, 0.0125, 0.36), round_r=0.006), (0, 0.016 * k, 0), (0, a, 0)) for a, k in ((0.1, -4.6), (2.85, 4.6))]
    return J(0.0, Z(U(*pg), PAPER), Z(U(*tx), "#4a3a30"), U(*cv, E((0, 0, 0), (0.05, 0.09, 0.07))), Z(U(TR(TO((0, 0, 0), 0.05, 0.0125), (0, 0, 0), (PI / 2, 0, 0))), GOLD))


@wingp("Sword Feather Wing", "Every feather is a hammered steel blade.", "metal", "#a8b2be", "sword blade steel angel", size=1.2)
def _(s):
    def bl(p, a, L, w, y):
        return TR(U(SL([(-w, 0.05), (-w, L * 0.82), (0, L), (w, L * 0.82), (w, 0.05)], 0.02, 0.003), SL([(-0.008, 0.05), (0, L * 0.9), (0.008, 0.05)], 0.032, 0.003)), (p[0], y, p[1]), (0, a, 0))
    b = [bl((0.06 + 0.085 * i, 0.1 + 0.022 * i), PI - 0.12 - 0.07 * i, 0.42 + 0.02 * i, 0.034, 0.012 * (i % 2)) for i in range(7)] + [bl((0.62, 0.25), a, L, 0.034, 0.012 * (k % 2)) for k, (a, L) in enumerate(((2.45, 0.6), (2.18, 0.64), (1.92, 0.64), (1.66, 0.6), (1.4, 0.52)))]
    ar = U(TB([(0, 0, 0), (0.3, 0, 0.24), (0.64, 0, 0.26)], [0.055, 0.045, 0.036]), *[S(p, r) for p, r in (((0, 0, 0), 0.062), ((0.3, 0, 0.24), 0.056), ((0.64, 0, 0.26), 0.05))])
    gd = [TR(BX((0, 0, 0.055), (0.045, 0.021, 0.0125), round_r=0.005), (0.06 + 0.085 * i, 0, 0.1 + 0.022 * i), (0, PI - 0.12 - 0.07 * i, 0)) for i in range(7)]
    return J(0.0, U(*b), Z(ar, "#4a4654"), Z(U(*gd), GOLD))


@wingp("Patchwork Quilt Wing", "Stuffed, mismatched and lovingly stitched.", "flesh", "#e0b8a0", "quilt fabric stitched cozy", size=1.0)
def _(s):
    o = SO([(0.0, 0.05), (0.2, 0.36), (0.6, 0.48), (0.95, 0.36), (0.92, 0.05), (0.62, -0.15), (0.32, -0.3), (0.05, -0.16)], 5)
    f = poly2(o)
    g = 0.185
    cell = lambda P: (np.floor((P[:, 0] + 0.02) / g).astype(int), np.floor((P[:, 2] + 0.33) / g).astype(int))  # noqa: E731
    sm = lambda P: np.minimum(np.abs(((P[:, 0] + 0.02) / g + 0.5) % 1 - 0.5), np.abs(((P[:, 2] + 0.33) / g + 0.5) % 1 - 0.5)) * g  # noqa: E731
    w = Shape(lambda P: np.maximum(np.abs(P[:, 1]) - 0.016 - 0.03 * np.clip(np.minimum(sm(P), -f(P[:, 0], P[:, 2])) / 0.05, 0, 1) ** 0.6, f(P[:, 0], P[:, 2])) * 0.55, v3((-0.05, -0.055, -0.35)), v3((1.0, 0.055, 0.52)))
    cs = ("#c84a4a", "#4a7ab0", "#e8c05a", "#6a9a5a", "#b07ab0", "#f0e4d0")
    cp = [(Shape(lambda P, k=k: np.where((cell(P)[0] * 2 + cell(P)[1] * 3 + (cell(P)[0] * cell(P)[1])) % 6 == k, -1.0, 1.0), v3((-0.05, -0.08, -0.35)), v3((1.0, 0.08, 0.52))), c) for k, c in enumerate(cs)]
    st = []
    for i in range(1, 6):
        x = i * g - 0.02
        for z in np.arange(-0.28, 0.48, 0.045):
            if f(np.array([x], np.float32), np.array([z], np.float32))[0] < -0.03:
                st.append(BX((x, -0.02, z), (0.018, 0.0085, 0.0062), round_r=0.003))
    bt = [Z(C((x, -0.055, z), (x, -0.03, z), 0.036, 0.006), c) for x, z, c in ((0.44, 0.13, "#2a2a30"), (0.8, 0.22, "#f8f4e8"))]
    return J(0.0, tint(U(w, S((0, 0, 0.03), 0.045)), *cp), Z(U(*st), "#3a2a2a"), *bt)


@wingp("Seraph Eye Wing", "White plumes opening on many blue eyes.", "flesh", "#f4f0e8", "angel eyes holy feather", size=1.2)
def _(s):
    pr = [feather((0.06 + 0.085 * i, 0.1 + 0.02 * i), PI - 0.2 - 0.09 * i, 0.46 + 0.025 * i, 0.065, 0.022, y=0.01 * (i % 2)) for i in range(7)] + [feather((0.6, 0.24), a, 0.62 - 0.015 * k, 0.065, 0.022, y=0.01 * (k % 2)) for k, a in enumerate((2.3, 2.0, 1.72, 1.45, 1.18))]
    ar = B(0.02, TB([(0, 0, 0), (0.28, 0, 0.23), (0.62, 0, 0.25)], [0.065, 0.075, 0.055]), *[feather((0.05 + 0.09 * i, 0.14 + 0.018 * i), PI - 0.3 - 0.1 * i, 0.19, 0.055, 0.03, y=-0.016) for i in range(7)])
    ey = [MV(J(0.002, ball(r, "#3a8ae0", "round", 0.7, 0.36), lids(r, 0.55, 0.6, 0.18)), p, (PI / 2, 0, q)) for p, r, q in (((0.14, -0.05, 0.1), 0.036, 0), ((0.33, -0.06, 0.24), 0.045, 0), ((0.56, -0.045, 0.25), 0.036, 0), ((0.28, -0.012, -0.05), 0.03, 0), ((0.52, -0.012, -0.02), 0.033, 0), ((0.8, -0.012, 0.12), 0.03, 0), ((0.86, -0.012, 0.36), 0.028, 0))]
    return J(0.0, U(*pr), ar, *ey)


@wingp("Balloon Bunch Wing", "Party balloons tied on in place of feathers.", "slime", "#e83a4a", "balloon party float cute", size=1.1, cut=None)
def _(s):
    out, st = [], []
    for x, z, r, c in ((0.24, 0.3, 0.12, "#e83a4a"), (0.47, 0.42, 0.13, "#f8c82a"), (0.74, 0.4, 0.13, "#3a9ae8"), (0.98, 0.24, 0.12, "#4ac05a"), (0.4, 0.13, 0.11, "#a84ad8"), (0.66, 0.15, 0.12, "#f07ab8"), (0.9, -0.0, 0.1, "#f8862a")):
        d = v3((x, 0, z)) / np.linalg.norm((x, 0, z))
        q = MV(J(0.0, Z(U(B(0.02, S((0, 0, 0), r), S((0, 0, -r * 0.62), r * 0.55)), K((0, 0, -r * 1.12), (0, 0, -r * 1.28), 0.0125, 0.024)), c), Z(E((-r * 0.4, -r * 0.72, r * 0.45), (r * 0.16, r * 0.1, r * 0.24)), "#ffffff")), (x, 0.03 * math.sin(x * 20), z), (0, math.atan2(d[0], d[2]) * 0.8, 0))
        out.append(q)
        st.append(TB([(0, 0, 0), T(d * 0.12 + v3((0.02, 0, -0.03))), T(v3((x, 0.03 * math.sin(x * 20), z)) - d * r * 1.15)], [0.0105, 0.0085, 0.0082]))
    return J(0.0, *out, Z(U(*st, S((0, 0, 0), 0.036)), "#f8f4e8"))


@wingp("Reaching Hand Wing", "Membrane slung between giant thin fingers.", "flesh", "#5a4a62", "hand creepy membrane nightmare", surf="skin", amp=0.5, size=1.2)
def _(s):
    k = (0.3, 0.12)
    tips = [(0.62, 0.62), (0.98, 0.5), (1.16, 0.2), (1.08, -0.12), (0.72, -0.4)]
    m, _b = membrane(tips + [(0.3, -0.36)], k, 0.02, 0.3)
    f, nl = [], []
    for x, z in tips:
        a, b = v3((k[0], 0, k[1])), v3((x, 0, z))
        q = [T(a), T(a + (b - a) * 0.4 + v3((0, -0.05, 0.02))), T(a + (b - a) * 0.72 + v3((0, -0.036, 0.01))), T(b)]
        f.append(B(0.008, TB(q, [0.034, 0.026, 0.0215, 0.0155]), S(q[1], 0.031), S(q[2], 0.026)))
        nl.append(K(T(b), T(b + (b - a) / np.linalg.norm(b - a) * 0.09), 0.0155, 0.0075))
    pm = B(0.02, TB([(0, 0, 0), (0.17, -0.01, 0.05), (0.3, 0, 0.12)], [0.062, 0.045, 0.055]), E((0.34, 0, 0.13), (0.085, 0.036, 0.085)))
    return J(0.004, tint(m), B(0.012, pm, *f), Z(U(*nl), "#1c161e"))
