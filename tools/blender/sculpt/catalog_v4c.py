"""v0.4 catalog, part c: ears, horns, fins and spikes. Everything grows from z = 0 upwards."""
from forms import *  # noqa: F401,F403
from forms import B, PI, math, np


def scaled(poly, k, c=None):
    c = c or (sum(p[0] for p in poly) / len(poly), sum(p[1] for p in poly) / len(poly))
    return [(c[0] + (x - c[0]) * k, c[1] + (z - c[1]) * k) for x, z in poly]


def dish(poly, inner, t=0.026, k=0.72, depth=0.6, c=None, bend=1.2, rnd=0.008):
    """Upright ear plate facing -Y with a painted hollow, wrapped slightly backwards."""
    h = TR(SL(scaled(poly, k, c), t, 0.006), (0, -t * depth, 0))
    s, p = cut(SL(poly, t, rnd), 0.006, h, inner, 0.003)
    f = lambda P: np.stack([P[:, 0], P[:, 1] - bend * P[:, 0] ** 2, P[:, 2]], 1)  # noqa: E731
    m = bend * max(abs(x) for x, _ in poly) ** 2 + 0.01
    return warp(s, f, m), [(warp(q, f, m), c_) for q, c_ in p]


def rowbase(L, r=0.04, h=0.03):
    return E((0, 0, 0), (r, L, h))


def along(n, L):
    return [float(y) for y in np.linspace(-L, L, n)]


# ================================================================ EARS


@earp("Mouse Disc Ear", "Paper-thin round ear, far too big for its head.", "flesh", "#9a8a86", "mouse rat cute round")
def _(s):
    return J(0.008, dish([(0.02 + 0.115 * math.cos(a), 0.135 + 0.115 * math.sin(a)) for a in np.linspace(0, 2 * PI, 28)[:-1]], "#f0b0b0", 0.02, 0.84), pad(0.045, 0.035))


@earp("Fennec Ear", "Giant desert ear lined with long pale hairs.", "flesh", "#d8b07a", "fox desert big", surf="fur")
def _(s):
    p = SO([(-0.06, 0.0), (-0.09, 0.12), (-0.035, 0.25), (0.05, 0.36), (0.085, 0.24), (0.09, 0.1), (0.06, 0.0)], 4)
    h = [TB([(-0.05 + 0.012 * i, -0.012, 0.03 + 0.03 * i), (0.0, -0.036, 0.09 + 0.03 * i), (0.035, -0.03, 0.15 + 0.025 * i)], [0.009, 0.008, 0.005]) for i in range(5)]
    return J(0.006, dish(p, "#f0c8b0", 0.03, 0.74), Z(U(*h), "#f8eede"), pad(0.06, 0.04))


@earp("Donkey Ear", "Tall folded tube of an ear with a dark tip.", "flesh", "#8a8078", "donkey mule long", surf="fur", size=0.4)
def _(s):
    b = B(0.012, *[E((0.02 + 0.10 * t * t, 0, 0.02 + 0.36 * t), (0.026 + 0.045 * math.sin(PI * min(t * 0.85 + 0.1, 1)), 0.03, 0.05)) for t in np.linspace(0, 1, 9)])
    h = U(*[E((0.012 + 0.10 * t * t, -0.034, 0.06 + 0.29 * t), (0.012 + 0.03 * math.sin(PI * t), 0.026, 0.045)) for t in np.linspace(0, 1, 9)])
    a, p = cut(b, 0.006, h, "#e8d8c8")
    return J(0.0, (a, p + [(halfspace((0, 0, 0.36), (0, 0, 1), (-0.1, -0.1, 0.3), (0.25, 0.1, 0.5)), "#2a2422")]))


@earp("Cropped Guard Ear", "Sharp knife-edged ear, notched from old fights.", "flesh", "#2c2826", "dog guard doberman sharp")
def _(s):
    p = [(-0.045, 0.0), (-0.05, 0.1), (0.015, 0.29), (0.03, 0.2), (0.012, 0.18), (0.042, 0.16), (0.055, 0.08), (0.028, 0.068), (0.055, 0.045), (0.045, 0.0)]
    return J(0.006, dish(p, "#a8685a", 0.032, 0.6, c=(0.0, 0.1), rnd=0.005), pad(0.055, 0.04))


@earp("Cauliflower Ear", "Lumpy wrestler's ear, swollen shut.", "flesh", "#c89078", "wrestler swollen lumpy", surf="skin")
def _(s):
    lp = [S((0.035 + 0.05 * math.cos(a) + r_ * 0.2, 0.0, 0.085 + 0.065 * math.sin(a)), 0.024 + r_) for a, r_ in ((0.2, 0.004), (0.9, 0.009), (1.6, 0.006), (2.3, 0.01), (3.1, 0.003), (4.0, 0.006), (4.9, 0.01), (5.6, 0.002))]
    m = [S((0.03, -0.018, 0.1), 0.021), S((0.05, -0.02, 0.07), 0.019), S((0.022, -0.016, 0.065), 0.015)]
    return cut(B(0.01, *lp, *m, E((0.03, 0.01, 0.08), (0.055, 0.022, 0.07)), pad(0.045, 0.04)), 0.003, S((0.012, -0.036, 0.092), 0.0095), "#6a2a2a")


@earp("Pierced Goblin Ear", "Leathery blade of an ear hung with five gold hoops.", "flesh", "#6a8a3a", "goblin earring gold", surf="skin", size=0.4)
def _(s):
    p = SO([(-0.02, 0.0), (-0.03, 0.09), (0.08, 0.15), (0.32, 0.2), (0.2, 0.1), (0.1, 0.035), (0.04, 0.0)], 4)
    q = [(0.09, 0.045), (0.13, 0.062), (0.17, 0.085), (0.21, 0.11), (0.25, 0.14)]
    h = [TR(TO((0, 0, 0), 0.0185, 0.0052), (x, -0.004, z - 0.012), (PI / 2, 0, 0.9)) for x, z in q]
    return J(0.0, dish(p, "#a8b86a", 0.026, 0.62, bend=0.35), Z(U(*h), GOLD), pad(0.045, 0.035))


@earp("Frog Eardrum", "Taut round drum of skin rimmed with warts.", "slime", "#5a8a3a", "frog toad drum flat", surf="warty")
def _(s):
    d = B(0.008, pad(0.105, 0.04), TO((0, 0, 0.03), 0.072, 0.0165))
    return J(0.002, d, Z(E((0, 0, 0.026), (0.066, 0.066, 0.014)), "#c8b06a"), Z(U(TO((0, 0, 0.036), 0.036, 0.0045), E((0, 0, 0.036), (0.014, 0.014, 0.01))), "#8a6a3a"))


@earp("Axolotl Gill Stalks", "Three feathery pink gills waving behind the cheek.", "slime", "#f0b8c0", "axolotl gills water cute", size=0.45)
def _(s):
    st, fr = [], []
    for dz, L in ((0.95, 0.2), (0.45, 0.25), (-0.05, 0.21)):
        q = bezier((0, 0, 0.03), (0.07, 0, 0.04 + dz * 0.06), (L * 0.75, 0.0, 0.05 + dz * 0.15), (L, 0.0, 0.05 + dz * 0.25), n=9)
        st.append(TB(q, TP(0.021, 0.009, 9)))
        for i in range(2, 9):
            for sg in (-1, 1):
                a = v3(q[i])
                fr.append(TB([T(a), T(a + v3((0.012, -0.012, sg * 0.028))), T(a + v3((0.03, -0.018, sg * 0.042)))], [0.0075, 0.0065, 0.0045]))
    return J(0.0, U(B(0.012, *st, pad(0.05, 0.05))), Z(U(*fr), "#e0405a"))


@earp("Moth Plume Ear", "Comb-toothed feeler that hears by smell.", "flesh", "#c8a878", "moth antenna plume insect", size=0.45)
def _(s):
    q = bezier((0, 0, 0), (0.02, 0, 0.12), (0.08, 0, 0.24), (0.2, 0, 0.3), n=14)
    cb = []
    for i in range(1, 14):
        a = v3(q[i])
        L = 0.055 * math.sin(PI * (i / 14) ** 0.8) + 0.012
        for sg in (-1, 1):
            cb.append(TB([T(a), T(a + v3((sg * L * 0.75, -L * 0.35, L * 0.65)))], [0.006, 0.0045]))
    return J(0.0, B(0.006, TB(q, TP(0.015, 0.007, 14)), pad(0.04, 0.035)), Z(U(*cb), "#8a5a34"))


@earp("Butterfly Wing Ear", "Two jewel-coloured wing panes edged in black.", "flesh", "#1c1a20", "butterfly wing colour pretty", size=0.4)
def _(s):
    u = SO([(0.0, 0.05), (0.02, 0.18), (0.1, 0.3), (0.2, 0.3), (0.19, 0.2), (0.09, 0.09)], 4)
    lo = SO([(0.0, 0.04), (0.09, 0.08), (0.17, 0.06), (0.16, -0.01), (0.12, -0.045), (0.08, -0.03)], 4)
    pn = [(SL(scaled(u, 0.74, (0.1, 0.2)), 0.1), "#2a8ae0"), (SL(scaled(lo, 0.68, (0.1, 0.03)), 0.1), "#f09a2a"), (C((0.165, -0.1, 0.27), (0.165, 0.1, 0.27), 0.012), "#ffffff"), (C((0.135, -0.1, 0.02), (0.135, 0.1, 0.02), 0.01), "#ffffff")]
    v = [TB([(0.01, -0.008, 0.06), (x, -0.009, z)], [0.007, 0.0045]) for x, z in ((0.09, 0.26), (0.15, 0.25), (0.12, 0.045))]
    return J(0.0, tint(B(0.006, SL(u, 0.018, 0.006), SL(lo, 0.018, 0.006), TR(pad(0.04, 0.03), (0, 0, 0.03))), *pn), Z(U(*v), "#1c1a20"))


@earp("Skeletal Wing Ear", "Bare bat fingers with the membrane rotted away.", "bone", "#ddd2b8", "bone skeleton undead", surf="bone", size=0.4)
def _(s):
    k = (0.02, 0, 0.09)
    f = [TB([k, (k[0] + dx * 0.5, 0.012, k[2] + dz * 0.55), (k[0] + dx, -0.01, k[2] + dz)], [0.0125, 0.0095, 0.0055]) for dx, dz in ((-0.05, 0.2), (0.04, 0.24), (0.13, 0.2), (0.2, 0.11), (0.21, 0.0))]
    kn = [S((k[0] + dx * 0.5, 0.012, k[2] + dz * 0.55), 0.0135) for dx, dz in ((-0.05, 0.2), (0.04, 0.24), (0.13, 0.2), (0.2, 0.11), (0.21, 0.0))]
    rag = SL([(0.02, 0.09), (0.07, 0.2), (0.075, 0.16), (0.09, 0.19), (0.095, 0.155)], 0.011, 0.002)
    return J(0.0, B(0.006, *f, *kn, S(k, 0.021), TB([(0, 0, 0), k], [0.022, 0.017]), pad(0.045, 0.035)), Z(rag, "#6a3a3a"))


@earp("Cabbage Ear", "Overlapping curly leaves cup the sound.", "flesh", "#8ab85a", "cabbage vegetable leaf funny")
def _(s):
    out = []
    for i, (sc, y, c) in enumerate(((1.0, 0.018, "#5a8a3a"), (0.78, 0.0, "#8ab85a"), (0.55, -0.02, "#c8dc9a"))):
        p = [(0.045 + sc * 0.11 * (1 + 0.09 * math.sin(9 * a)) * math.cos(a), 0.12 + sc * 0.125 * (1 + 0.09 * math.sin(9 * a)) * math.sin(a)) for a in np.linspace(0, 2 * PI, 46)[:-1]]
        q = warp(SL(p, 0.013, 0.005), lambda P, y=y: np.stack([P[:, 0], P[:, 1] - y - 0.009 * np.sin(np.arctan2(P[:, 2] - 0.12, P[:, 0] - 0.045) * 9) * np.hypot(P[:, 0] - 0.045, P[:, 2] - 0.12) / 0.12 + 1.2 * (P[:, 0] - 0.045) ** 2, P[:, 2]], 1), 0.04)
        rb = [TB([(0.03, y - 0.008, 0.03), (0.045 + dx * sc, y - 0.007, 0.12 + dz * sc)], [0.0085, 0.005]) for dx, dz in ((0, 0.09), (0.055, 0.05), (-0.05, 0.05))]
        out.append(Z(U(q, *rb), c))
    return J(0.0, *out, Z(B(0.01, pad(0.05, 0.045), E((0.035, 0, 0.05), (0.03, 0.036, 0.04))), "#e0e8c0"))


@earp("Ear of Corn", "A literal ear: golden kernels in a peeling husk.", "flesh", "#f0c83a", "corn vegetable pun funny", size=0.4)
def _(s):
    c = B(0.01, *[S((0.02 + 0.02 * t, 0, 0.05 + 0.24 * t), 0.046 - 0.024 * t ** 2) for t in np.linspace(0, 1, 8)])
    kr = []
    for j in range(11):
        t = j / 11
        r, z = 0.044 - 0.024 * t ** 2, 0.07 + 0.22 * t
        kr += [S((0.02 + 0.02 * t + r * math.cos(a), r * math.sin(a), z), 0.0115) for a in np.linspace(0, 2 * PI, 10)[:-1] + (j % 2) * 0.35]
    hs = [MV(leaf([0.03, 0.045, 0.04, 0.025, 0.004], L, 0.016, cup=5), (0.018, 0, 0.0), (ax, ay, 0)) for L, ax, ay in ((0.27, 0.35, 0), (0.22, 0, 0.5), (0.24, -0.2, -0.45))]
    return J(0.0, Z(U(c, *kr), "#f0c83a"), Z(U(*[h[0] if isinstance(h, tuple) else h for h in hs], pad(0.045, 0.045)), "#7aa04a"))


@earp("Fiddlehead Ear", "Young fern frond coiled into a spiral.", "flesh", "#5a8a3a", "fern spiral plant forest")
def _(s):
    q = [(0, 0, 0), (0.0, 0, 0.09)] + [(0.07 + r * math.cos(a), 0, 0.17 + r * math.sin(a)) for r, a in ((0.075 - 0.062 * t, PI - 4.2 * PI * t * 0.8) for t in np.linspace(0, 1, 26))]
    n = len(q)
    lf = []
    for i in range(2, n - 7):
        a, d = v3(q[i]), v3(q[i]) - v3((0.07, 0, 0.17))
        d = d / np.linalg.norm(d)
        lf.append(K(T(a), T(a + d * (0.034 - 0.0008 * i)), 0.0085, 0.005))
    return J(0.0, B(0.006, TB(q, TP(0.018, 0.009, n)), pad(0.04, 0.03)), Z(U(*lf), "#8ac04a"))


@earp("Starfish Ear", "A stubborn starfish has clamped on and stayed.", "bone", "#e8763a", "starfish sea beach", surf="warty")
def _(s):
    arms = [TB([(0.05, 0, 0.12), (0.05 + 0.07 * math.cos(a), 0.006, 0.12 + 0.07 * math.sin(a)), (0.05 + 0.13 * math.cos(a + 0.12), -0.014, 0.12 + 0.13 * math.sin(a + 0.12))], [0.036, 0.026, 0.0105]) for a in [PI / 2 + 0.15 + 2 * PI * i / 5 for i in range(5)]]
    dt = [S((0.05 + r * math.cos(a), -0.03 + r * 0.09, 0.12 + r * math.sin(a)), 0.0065) for a in [PI / 2 + 0.17 + 2 * PI * i / 5 for i in range(5)] for r in (0.03, 0.058, 0.085)]
    return J(0.0, B(0.014, *arms, TB([(0, 0, 0), (0.03, 0.01, 0.08)], [0.03, 0.03])), Z(U(*dt), "#f8dca0"))


@earp("Scallop Ear", "Fan-ribbed seashell with a pearl in the hinge.", "bone", "#f0c8b8", "shell scallop pearl sea")
def _(s):
    o = (0.03, 0.03)
    ang = np.linspace(-0.45, PI - 0.1, 9)
    p = [o] + [(o[0] + (0.18 + (0.011 if i % 2 else 0)) * math.cos(a), o[1] + (0.18 + (0.011 if i % 2 else 0)) * math.sin(a)) for i, a in enumerate(np.linspace(-0.45, PI - 0.1, 17))]
    rb = [TB([(o[0], -0.004, o[1]), (o[0] + 0.1 * math.cos(a), -0.02, o[1] + 0.1 * math.sin(a)), (o[0] + 0.182 * math.cos(a), 0.0, o[1] + 0.182 * math.sin(a))], [0.006, 0.0125, 0.014]) for a in ang]
    st = [(TO((o[0], 0, o[1]), r, 0.009, (PI / 2, 0, 0)), "#d87a6a") for r in (0.08, 0.125, 0.165)]
    return J(0.0, tint(B(0.007, SL(p, 0.02, 0.006), *rb, pad(0.045, 0.04)), *[(grow(q, 0.012), c) for q, c in st]), Z(S((0.045, -0.032, 0.055), 0.021), "#fbf6f0"))


@earp("Teacup Ear", "Porcelain cup glued on, tea still inside.", "bone", "#f4efe6", "teacup tea porcelain funny")
def _(s):
    c = V(TR(lathe([(0, 0.0), (0.035, 0.0), (0.03, 0.012), (0.062, 0.05), (0.074, 0.11), (0.0, 0.11)]), (0.03, 0, 0.04), (0, 0.6, 0)), 0.002, TR(lathe([(0, 0.03), (0.04, 0.034), (0.062, 0.07), (0.066, 0.13), (0.0, 0.13)]), (0.03, 0, 0.04), (0, 0.6, 0)))
    te = TR(disc((0, 0, 0.078), 0.063, 0.006), (0.03, 0, 0.04), (0, 0.6, 0))
    hd = TR(TB([(-0.055, 0, 0.09), (-0.1, 0, 0.095), (-0.105, 0, 0.05), (-0.05, 0, 0.035)], [0.01, 0.0095, 0.0095, 0.009]), (0.03, 0, 0.04), (0, 0.6, 0))
    rm = TR(TO((0, 0, 0.11), 0.071, 0.005), (0.03, 0, 0.04), (0, 0.6, 0))
    return J(0.0, U(c, hd, pad(0.05, 0.045), TB([(0, 0, 0), (0.03, 0, 0.05)], [0.026, 0.028])), Z(te, "#8a4a1a"), Z(rm, "#3a6ac0"))


@earp("Headphone Ear", "Padded studio can that never comes off.", "metal", "#2c2e34", "headphones music tech")
def _(s):
    c = U(disc((0, 0, 0.045), 0.085, 0.022, 0.01), K((0, 0, 0.06), (0, 0, 0.085), 0.06, 0.036))
    q = TO((0, 0, 0.018), 0.066, 0.024)
    ar = TB([(0, 0.0, 0.08), (0, 0.075, 0.085), (0, 0.125, 0.05), (0, 0.15, 0.0)], [0.0115, 0.0125, 0.0125, 0.011])
    return J(0.0, Z(c, "#d8402c"), Z(q, "#18181a"), Z(U(ar, TO((0, 0, 0.074), 0.047, 0.005)), "#c0c6cc"), Z(S((0, 0, 0.105), 0.0155), "#3ad0f0"))


@earp("Cowbell Ear", "Dented brass bell clanks at every nod.", "metal", "#b8903a", "bell cow brass farm", cut=None, size=0.4)
def _(s):
    b = V(TR(lathe([(0, 0.0), (0.03, 0.0), (0.045, -0.02), (0.075, -0.14), (0.0, -0.14)]), (0.11, 0, 0.12), (0, 0, 0), (1, 0.72, 1)), 0.002, TR(lathe([(0, -0.03), (0.034, -0.03), (0.062, -0.16), (0, -0.16)]), (0.11, 0, 0.12), (0, 0, 0), (1, 0.7, 1)))
    a = TB([(0, 0, 0), (0.05, 0, 0.1), (0.1, 0, 0.145), (0.112, 0, 0.118)], [0.02, 0.0145, 0.0115, 0.0105])
    cl = U(TB([(0.11, 0, 0.1), (0.115, 0, -0.01)], [0.0055, 0.0055]), S((0.116, 0, -0.026), 0.018))
    return J(0.0, b, Z(B(0.006, a, pad(0.045, 0.035)), "#7a5232"), Z(cl, IRON), Z(TR(TO((0, 0, -0.137), 0.072, 0.0075), (0.11, 0, 0.12), (0, 0, 0), (1, 0.72, 1)), "#8a6420"))


@earp("Dog-Eared Book", "Open storybook with a folded page corner.", "bone", "#7a2a2a", "book reading pun paper", size=0.35)
def _(s):
    cv = [TR(BX((sg * 0.068, 0.0, 0.11), (0.07, 0.0065, 0.098), round_r=0.003), rot=(0, 0, sg * 0.4)) for sg in (-1, 1)]
    pg = [TR(V(BX((sg * 0.064, -0.018, 0.11), (0.063, 0.0135, 0.089), round_r=0.002), 0.001, *([TR(BX((0, 0, 0), (0.04, 0.05, 0.04)), (0.142, -0.02, 0.215), (0, PI / 4, 0))] if sg > 0 else [])), rot=(0, 0, sg * 0.4)) for sg in (-1, 1)]
    ln = [TR(BX((sg * 0.066, -0.032, z), (0.045 if j % 3 else 0.03, 0.0028, 0.0035)), rot=(0, 0, sg * 0.4)) for sg in (-1, 1) for j, z in enumerate(np.linspace(0.05, 0.16, 7))]
    tab = TR(SL([(0.085, 0.198), (0.126, 0.157), (0.09, 0.16)], 0.012, 0.002), (0, -0.033, 0), (0, 0, 0.4))
    return J(0.0, U(*cv, C((0, 0.004, 0.012), (0, 0.004, 0.208), 0.0125, 0.003), pad(0.045, 0.03)), Z(U(*pg), PAPER), Z(U(*ln), "#4a4038"), Z(tab, "#c8b890"))


@earp("Folding Fan Ear", "Painted paper fan snaps open to listen.", "flesh", "#e8dcc0", "fan paper dance elegant", size=0.4)
def _(s):
    o = (0.02, 0.03)
    A = np.linspace(-0.5, PI * 0.78, 23)
    z = [(o[0] + r * math.cos(a), o[1] + r * math.sin(a)) for r, aa in ((0.23, A), (0.095, A[::-1])) for a in aa]
    f = warp(SL(z, 0.013, 0.003), lambda P: np.stack([P[:, 0], P[:, 1] - 0.0085 * np.sin(np.arctan2(P[:, 2] - o[1], P[:, 0] - o[0]) * 18), P[:, 2]], 1), 0.012)
    st = [TB([(o[0], 0, o[1]), (o[0] + 0.225 * math.cos(a), 0.0, o[1] + 0.225 * math.sin(a))], [0.007, 0.0065]) for a in A[::2]]
    sun = C((o[0] + 0.06, -0.1, o[1] + 0.15), (o[0] + 0.06, 0.1, o[1] + 0.15), 0.036)
    rim = (Shape(lambda P: 0.213 - np.hypot(P[:, 0] - o[0], P[:, 2] - o[1]), v3((-0.3, -0.1, -0.2)), v3((0.3, 0.1, 0.3))), "#1c2a5a")
    return J(0.0, Z(U(*st, pad(0.045, 0.035)), "#5a2a1a"), tint(Z(f, "#e8dcc0"), (sun, RED), rim), Z(C((o[0], -0.018, o[1]), (o[0], 0.018, o[1]), 0.0135, 0.003), GOLD))


@earp("Desk Fan Ear", "Caged electric fan keeps the brain cool.", "metal", "#5aa0a8", "fan electric retro machine")
def _(s):
    c = 0.075
    cg = U(TO((0, 0, c), 0.1, 0.0075), TO((0, 0, c + 0.036), 0.055, 0.005), *[TB([(x, y, c), (x * 0.86, y * 0.86, c + 0.025), (x * 0.3, y * 0.3, c + 0.042)], [0.005] * 3) for x, y, _ in RG(12, 0.1)], disc((0, 0, c + 0.043), 0.032, 0.006), *[TB([(x, y, c), (x * 0.5, y * 0.5, c - 0.036), (0, 0, c - 0.04)], [0.0052] * 3) for x, y, _ in RG(6, 0.1)])
    bl = U(*[TR(E((0.05, 0, 0), (0.04, 0.026, 0.0065), (0.5, 0, 0)), (0, 0, c), (0, 0, a)) for a in (0.2, 0.2 + PI / 2, 0.2 + PI, 0.2 + 1.5 * PI)], C((0, 0, c - 0.04), (0, 0, c + 0.04), 0.012))
    return J(0.0, Z(cg, "#c8ccd0"), Z(bl, "#e8743a"), U(K((0, 0, 0), (0, 0, c - 0.036), 0.036, 0.026), pad(0.05, 0.03)))


@earp("Harp Ear", "Golden frame strung with singing wires.", "metal", "#d0a040", "harp music gold elegant", size=0.4)
def _(s):
    fr = TB([(0.0, 0, 0.0), (0.0, 0, 0.24), (0.035, 0, 0.28), (0.08, 0, 0.245), (0.13, 0, 0.255), (0.18, 0, 0.23), (0.16, 0, 0.14), (0.08, 0, 0.04), (0.0, 0, 0.0)], [0.016, 0.013, 0.013, 0.0115, 0.0115, 0.013, 0.015, 0.016, 0.016])
    st = [C((x, 0, 0.02 + x * 0.95), (x, 0, 0.255), 0.0043) for x in np.linspace(0.028, 0.145, 7)]
    cu = TB([(0.18, 0, 0.23), (0.205, 0, 0.25), (0.19, 0, 0.275), (0.168, 0, 0.262)], [0.012, 0.01, 0.009, 0.0085])
    return J(0.0, B(0.005, fr, cu, pad(0.045, 0.035)), Z(U(*st), "#f8f4e8"))


@earp("Loudspeaker Ear", "Boxy hi-fi with a woofer that thumps back.", "bone", "#5a3a26", "speaker music retro box", size=0.35)
def _(s):
    b = BX((0.03, 0, 0.13), (0.075, 0.05, 0.125), round_r=0.008)
    h = U(TR(lathe([(0, -0.03), (0.022, -0.03), (0.052, 0.012), (0.052, 0.05), (0, 0.05)]), (0.03, -0.04, 0.095), (PI / 2, 0, 0)), TR(lathe([(0, -0.015), (0.01, -0.015), (0.026, 0.012), (0.026, 0.05), (0, 0.05)]), (0.03, -0.042, 0.2), (PI / 2, 0, 0)))
    rg = U(TO((0.03, -0.05, 0.095), 0.056, 0.0075, (PI / 2, 0, 0)), TO((0.03, -0.05, 0.2), 0.029, 0.006, (PI / 2, 0, 0)))
    dm = U(S((0.03, -0.022, 0.095), 0.02), S((0.03, -0.033, 0.2), 0.0105))
    return J(0.0, cut(b, 0.001, h, "#1c1c1e"), Z(rg, "#a8aeb4"), Z(dm, "#8a8f96"), Z(pad(0.05, 0.03), IRON))


@earp("Cymbal Ear", "Two brass cymbals crash with every surprise.", "metal", "#d8b048", "cymbal drum music loud", size=0.4)
def _(s):
    cy = lambda z, t: TR(displace(lathe([(0, 0.02), (0.026, 0.017), (0.036, 0.004), (0.12, -0.008), (0.12, -0.0005), (0.038, 0.014), (0.026, 0.029), (0, 0.032)]), 0.001, lambda P: np.sin(np.hypot(P[:, 0], P[:, 1]) * 520)), (0, 0, z), t)  # noqa: E731
    return J(0.0, Z(U(cy(0.115, (0.12, 0.1, 0)), TR(cy(0, (0, 0, 0)), (0, 0, 0.075), (PI - 0.1, 0.08, 0))), "#d8b048"), Z(U(C((0, 0, 0), (0, 0, 0.17), 0.009, 0.002), pad(0.045, 0.035), S((0, 0, 0.17), 0.015), disc((0, 0, 0.095), 0.02, 0.012)), "#3a3a3e"))


@earp("Umbrella Ear", "Little parasol pops open when it rains.", "flesh", "#c83a5a", "umbrella rain cute funny", size=0.45, cut=None)
def _(s):
    n = 8
    pt = [(x, y) for i in range(n) for x, y in ((0.145 * math.cos(2 * PI * i / n), 0.145 * math.sin(2 * PI * i / n)), (0.126 * math.cos(2 * PI * (i + 0.5) / n), 0.126 * math.sin(2 * PI * (i + 0.5) / n)))]
    cn = warp(flat(pt, 0, 0.0065, 0.003), lambda P: np.stack([P[:, 0], P[:, 1], P[:, 2] + 3.6 * (P[:, 0] ** 2 + P[:, 1] ** 2)], 1), 0.09)
    wd = Shape(lambda P: np.where(np.floor((np.arctan2(P[:, 1], P[:, 0]) + 2 * PI) / (2 * PI / n)) % 2 == 0, -1.0, 1.0), v3((-0.16, -0.16, -0.1)), v3((0.16, 0.16, 0.03)))
    a = J(0.0, tint(Z(cn, "#c83a5a"), (wd, "#f8ecd8")), Z(U(C((0, 0, -0.2), (0, 0, 0.022), 0.0075, 0.002), S((0, 0, 0.026), 0.009)), "#4a3020"))
    return J(0.0, MV(a, (0.07, 0, 0.2), (0, 0.38, 0)), pad(0.045, 0.035))


@earp("Crystal Shard Ear", "Fan of clear blue crystals grown to a point.", "glow", "#7ad0f0", "crystal gem ice magic", size=0.4)
def _(s):
    c = []
    for a, L, r in ((-0.35, 0.16, 0.018), (0.0, 0.25, 0.026), (0.32, 0.3, 0.03), (0.68, 0.21, 0.023), (1.05, 0.13, 0.018)):
        hx = [(r * math.cos(q), r * 0.62 * math.sin(q)) for q in np.linspace(0, 2 * PI, 7)[:-1]]
        body = flat(hx, L * 0.4, L * 0.42, 0.001)
        tip = TR(K((0, 0, L * 0.78), (0, 0, L), r * 0.72, 0.005), scale=(1, 1, 1))
        c.append(TR(U(body, tip), (0.01, 0, 0.0), (0, a, 0)))
    return J(0.0, U(*c), Z(pad(0.055, 0.04), "#3a5a7a"))


@earp("Flame Ear", "Living fire licks backwards from the temple.", "glow", "#ff8a1a", "fire flame hot", size=0.4)
def _(s):
    f = [BZ((0, 0, 0.0), (x1, y, h * 0.4), (x2, y, h * 0.6), (x3, y * 0.5, h), 0.034, 0.006, 9) for x1, x2, x3, h, y in ((0.0, 0.03, 0.02, 0.24, 0.0), (0.06, 0.04, 0.13, 0.3, 0.012), (0.09, 0.1, 0.19, 0.2, -0.01), (0.09, 0.14, 0.21, 0.1, 0.0))]
    inn = [BZ((0.01, -0.02, 0.0), (0.03, -0.026, 0.06), (0.04, -0.026, 0.09), (x3, -0.018, h), 0.024, 0.006, 8) for x3, h in ((0.05, 0.16), (0.1, 0.13))]
    return J(0.0, Z(B(0.012, *f, pad(0.05, 0.04)), "#f05a14"), Z(B(0.008, *inn), "#ffd84a"))


@earp("Crescent Moon Ear", "Pale moon hung with a single star charm.", "metal", "#e8dca8", "moon star night magic")
def _(s):
    m = V(C((0.06, -0.016, 0.15), (0.06, 0.016, 0.15), 0.105, 0.006), 0.003, C((0.105, -0.05, 0.175), (0.105, 0.05, 0.175), 0.088))
    cr = [S((x, -0.026, z), r) for x, z, r in ((-0.01, 0.12, 0.016), (0.0, 0.175, 0.0125), (0.04, 0.072, 0.013))]
    st = TR(SL(star(5, 0.03, 0.013), 0.013, 0.003), (0.075, -0.003, 0.17))
    ch = TB([(0.04, 0, 0.244), (0.07, 0, 0.19)], [0.0048, 0.0048])
    return J(0.0, cut(m, 0.003, U(*cr), "#c8b878", 0.001), Z(U(st, ch), "#ffd84a"), B(0.006, pad(0.045, 0.035), TB([(0, 0, 0), (0.02, 0, 0.06)], [0.024, 0.02])))


@earp("Cobweb Ear", "A spider has rebuilt the missing membrane.", "bone", "#5a5048", "web spider spooky", size=0.4)
def _(s):
    p = [(0.0, 0.02), (-0.03, 0.17), (0.06, 0.3), (0.16, 0.22), (0.17, 0.08)]
    fr = TB([(x, 0, z) for x, z in p + p[:1]], [0.0135, 0.012, 0.009, 0.0105, 0.012, 0.0135])
    c = (0.065, 0.15)
    md = [(x, z) for i in range(5) for x, z in (p[i], ((p[i][0] + p[(i + 1) % 5][0]) / 2, (p[i][1] + p[(i + 1) % 5][1]) / 2))]
    sp = [TB([(c[0], 0, c[1]), (x, 0, z)], [0.0044, 0.0044]) for x, z in md]
    rg = [TB([(c[0] + (x - c[0]) * k, 0, c[1] + (z - c[1]) * k) for x, z in md + md[:1]], [0.0042] * 11) for k in (0.28, 0.52, 0.77)]
    sd = U(S((0.11, -0.01, 0.195), 0.014), S((0.105, -0.012, 0.178), 0.0088), *[TB([(0.11, -0.008, 0.19), (0.11 + sg * 0.022, -0.02, 0.19 + d), (0.11 + sg * 0.032, -0.002, 0.19 + d * 1.8)], [0.0045] * 3) for sg in (-1, 1) for d in (-0.012, 0.0, 0.012)])
    return J(0.0, B(0.006, fr, pad(0.045, 0.035)), Z(U(*sp, *rg), "#e8e8ec"), Z(sd, "#2a1a1e"))


@earp("Plush Toy Ear", "Stuffed felt ear with big stitches and a button.", "flesh", "#d89a6a", "teddy toy stitched cute", surf="fur")
def _(s):
    b = B(0.012, E((0.04, 0, 0.1), (0.09, 0.034, 0.095)), pad(0.05, 0.04))
    inn = E((0.04, -0.026, 0.1), (0.06, 0.02, 0.064))
    st = [TR(BX((0, 0, 0), (0.0105, 0.005, 0.004), round_r=0.002), (0.04 + 0.066 * math.cos(a), -0.029, 0.1 + 0.07 * math.sin(a)), (0, -a, 0)) for a in np.linspace(0, 2 * PI, 15)[:-1]]
    bt = V(C((0.055, -0.056, 0.105), (0.055, -0.042, 0.105), 0.022, 0.004), 0.001, *[C((0.055 + dx, -0.08, 0.105 + dz), (0.055 + dx, -0.02, 0.105 + dz), 0.0036) for dx in (-0.007, 0.007) for dz in (-0.007, 0.007)])
    return J(0.0, b, Z(inn, "#f0d8b8"), Z(U(*st), "#5a2a1a"), Z(bt, "#3a7ac0"))


@earp("Pennant Ear", "Racing flags flutter from a bent pole.", "flesh", "#f0f0ea", "flag race pennant", size=0.4)
def _(s):
    po = TB([(0, 0, 0), (0.0, 0, 0.18), (0.03, 0, 0.34)], [0.0125, 0.0105, 0.009])
    fl = []
    for z0, L, c in ((0.29, 0.2, "#e03a2a"), (0.2, 0.17, "#f0c83a"), (0.115, 0.14, "#3a7ad0")):
        x0 = 0.004 + max(z0 - 0.18, 0) * 0.19
        f = warp(SL([(x0, z0 + 0.034), (x0, z0 - 0.034), (x0 + L, z0 - 0.02)], 0.0115, 0.002), lambda P, x0=x0: np.stack([P[:, 0], P[:, 1] - 0.016 * np.sin((P[:, 0] - x0) * 38), P[:, 2]], 1), 0.02)
        fl.append(Z(f, c))
    return J(0.0, Z(U(po, S((0.031, 0, 0.345), 0.0145), pad(0.045, 0.035)), "#8a6a3a"), *fl)


@earp("Pretzel Ear", "Salted golden twist, baked fresh.", "flesh", "#a8602a", "pretzel food bakery funny")
def _(s):
    q = [(0.05 + x, y, 0.1 + z) for x, y, z in ((0.02, 0.0, -0.01), (-0.035, 0.012, 0.045), (-0.085, 0, 0.07), (-0.095, 0, 0.0), (-0.05, 0, -0.06), (0, 0, -0.072), (0.05, 0, -0.06), (0.095, 0, 0.0), (0.085, 0, 0.07), (0.035, -0.012, 0.045), (-0.02, 0.0, -0.01))]
    q = [(x, y, z) for x, y, z in q]
    e = [TB([q[0], (0.09, -0.006, 0.042)], [0.0175, 0.0165]), TB([q[-1], (0.01, 0.006, 0.042)], [0.0175, 0.0165])]
    b = B(0.005, TB(q, [0.018, 0.018, 0.018, 0.0185, 0.02, 0.021, 0.02, 0.0185, 0.018, 0.018, 0.018]), *e, TB([(0.0, 0, 0.0), (0.04, 0, 0.03)], [0.026, 0.02]))
    sl = [BX((x, -0.019, z), (0.0058, 0.0045, 0.005), (0.3 * i, 0.5 * i, 0)) for i, (x, z) in enumerate(((-0.035, 0.17), (-0.044, 0.1), (0.0, 0.043), (0.05, 0.029), (0.1, 0.045), (0.144, 0.1), (0.136, 0.165), (0.05, 0.12), (0.02, 0.14), (0.082, 0.145)))]
    return J(0.0, b, Z(U(*sl), "#ffffff"))


@earp("Ice Cream Ear", "Double scoop melting out of a waffle cone.", "flesh", "#d8a058", "icecream sweet food summer", size=0.4)
def _(s):
    d = v3((0.55, 0, 0.84))
    c = displace(K((0, 0, 0.0), T(d * 0.15), 0.017, 0.056), 0.0032, lambda P: np.maximum(np.sin((P[:, 2] * 1.2 + P[:, 1] + P[:, 0] * 0.6) * 260), np.sin((P[:, 2] * 1.2 - P[:, 1] + P[:, 0] * 0.6) * 260)))
    s1 = displace(S(T(d * 0.19), 0.068), 0.003, wave_noise(s, 60, 2, 8))
    s2 = displace(S(T(d * 0.275 + v3((0.0, -0.008, 0.012))), 0.054), 0.003, wave_noise(s + 1, 60, 2, 8))
    dr = [TB([T(d * 0.165 + v3((x, y, 0))), T(d * 0.12 + v3((x * 1.1, y * 1.1, -0.01)))], [0.014, 0.0095]) for x, y in ((0.045, -0.03), (-0.03, -0.045), (0.0, 0.055))]
    ch = S(T(d * 0.34), 0.02)
    return J(0.0, U(c, pad(0.04, 0.03)), Z(B(0.006, s1, *dr), "#f8d0dc"), Z(s2, "#6a4028"), Z(ch, "#d01a2a"))


@earp("Zipped Hood Ear", "Spare ear stored under a brass zip.", "flesh", "#4a5a7a", "zipper pocket punk")
def _(s):
    p = SO([(-0.04, 0.0), (-0.055, 0.12), (0.02, 0.24), (0.09, 0.14), (0.065, 0.0)], 4)
    b = SL(p, 0.044, 0.018)
    q = [(0.018 + 0.012 * math.sin(z * 14), z) for z in np.linspace(0.04, 0.21, 13)]
    op = SL([(q[8][0], q[8][1])] + [(x + 0.03 * math.sin((z - q[8][1]) * 34), z) for x, z in q[9:]] + [(0.018, 0.235)] + [(x - 0.03 * math.sin((z - q[8][1]) * 34), z) for x, z in q[:8:-1]], 0.05)
    th = [BX((x + (0.0065 if i % 2 else -0.0065), -0.024, z), (0.0072, 0.006, 0.0045)) for i, (x, z) in enumerate([(0.018 + 0.012 * math.sin(z * 14), z) for z in np.linspace(0.04, 0.15, 13)])]
    pl = U(BX((0.03, -0.031, 0.155), (0.011, 0.006, 0.012), round_r=0.003), TB([(0.03, -0.038, 0.15), (0.035, -0.042, 0.11)], [0.0055, 0.0085]))
    return J(0.0, cut(B(0.008, b, pad(0.05, 0.035)), 0.002, TR(op, (0, -0.03, 0)), "#e08a7a"), Z(U(*th, pl), GOLD))


# ================================================================ HORNS


@hornp("Pronghorn Fork", "Black two-pronged antelope horn with a hooked tip.", "bone", "#2c2622", "antelope fork prairie", surf="bone")
def _(s):
    m = BZ((0, 0, 0), (0.01, 0, 0.14), (0.06, 0, 0.28), (-0.01, 0.0, 0.36), 0.036, 0.008, 11)
    f = BZ((0.01, -0.005, 0.15), (0.01, -0.05, 0.17), (0.015, -0.085, 0.19), (0.015, -0.1, 0.235), 0.026, 0.008, 7)
    return B(0.014, m, f, pad(0.05, 0.03))


@hornp("Musk Ox Boss", "Heavy helmet plate sweeping down and up again.", "bone", "#a89878", "ox arctic heavy", surf="bone", cut=None)
def _(s):
    return B(0.02, E((0.02, 0, 0.02), (0.075, 0.09, 0.05)), BZ((0.04, 0, 0.03), (0.17, 0, 0.05), (0.17, 0, -0.17), (0.28, -0.03, -0.02), 0.052, 0.009, 13))


@hornp("Giraffe Ossicone", "Stubby velvet peg with a tufted black knob.", "flesh", "#c89a5a", "giraffe cute stub", surf="fur")
def _(s):
    b = B(0.014, TB([(0, 0, 0), (0.008, 0, 0.1), (0.014, 0, 0.17)], [0.034, 0.026, 0.026]), S((0.016, 0, 0.185), 0.036), pad(0.05, 0.03))
    h = [K((0.016 + x * 0.026, y * 0.026, 0.19 + z * 0.026), (0.016 + x * 0.047, y * 0.047, 0.195 + z * 0.05), 0.0095, 0.005) for x, y, z in fib(22, -0.1)]
    return J(0.0, b, Z(U(*h), "#241c18"))


@hornp("Stag Beetle Mandible", "Toothed pincer arching towards its twin.", "chitin", "#4a1c14", "beetle insect pincer")
def _(s):
    q = bezier((0, 0, 0), (0.16, 0, 0.08), (0.18, 0, 0.3), (0.0, 0, 0.36), n=14)
    t = [K(q[i], T(v3(q[i]) + v3(d)), 0.019, 0.006) for i, d in ((4, (-0.05, 0, 0.045)), (8, (-0.075, 0, 0.0)), (10, (-0.045, 0, -0.03)))]
    return B(0.01, TB(q, TP(0.04, 0.009, 14)), *t, pad(0.055, 0.035))


@hornp("Snapped Horn Stump", "Broken halfway, splintered and bound with twine.", "bone", "#8a7a62", "broken old battle", surf="bone")
def _(s):
    b = TB([(0, 0, 0), (0.02, 0, 0.1), (0.045, 0, 0.17)], [0.056, 0.05, 0.043])
    sp = [K((0.045 + x, y, 0.16), (0.058 + x * 1.15, y * 1.1, 0.19 + h), 0.018, 0.0055) for (x, y, _), h in zip(RG(7, 0.026), (0.06, 0.02, 0.045, 0.01, 0.075, 0.03, 0.015))]
    tw = [TR(TO((0, 0, 0), 0.052, 0.008), (0.012 + 0.004 * i, 0, 0.07 + 0.014 * i), (0.05 * (-1) ** i, 0.2, 0)) for i in range(4)]
    return J(0.0, (B(0.006, b, *sp), [(E((0.05, 0, 0.215), (0.036, 0.036, 0.036)), "#e8dcc0")]), Z(U(*tw), "#b8935a"), pad(0.065, 0.03))


@hornp("Chained Horn", "Iron links wrap a horn that must stay asleep.", "obsidian", "#3a2030", "chain curse sealed")
def _(s):
    q = bezier((0, 0, 0), (0.02, 0, 0.15), (0.1, 0, 0.24), (0.06, 0, 0.38), n=14)
    r = TP(0.05, 0.01, 14)
    w = []
    for t in np.linspace(0.06, 0.72, 25):
        i = t * 13
        k = int(i)
        c = lerp(q[k], q[k + 1], i - k)
        rr = r[k] + 0.008
        w.append(T(v3(c) + v3((math.cos(t * 24) * rr, math.sin(t * 24) * rr, 0))))
    pl = BX((0.03, -0.068, 0.12), (0.022, 0.011, 0.02), round_r=0.005)
    return J(0.0, B(0.006, TB(q, r), pad(0.06, 0.03)), Z(U(chain(w, 0.0155, 0.0058), pl, TB([(0.018, -0.068, 0.135), (0.018, -0.068, 0.158), (0.042, -0.068, 0.158), (0.042, -0.068, 0.135)], [0.0055] * 4)), "#8a8f96"))


@hornp("Rune Obelisk Horn", "Squared stone pillar with glowing carved runes.", "bone", "#5a5e66", "rune stone magic obelisk", surf="stone", amp=0.3)
def _(s):
    def ob(P):
        w = 0.042 - 0.05 * np.clip(P[:, 2], 0, 0.4)
        return np.maximum(np.maximum(np.abs(P[:, 0]), np.abs(P[:, 1])) - w, np.abs(P[:, 2] - 0.14) - 0.16)
    b = Shape(lambda P: ob(P) * 0.95, v3((-0.05, -0.05, -0.02)), v3((0.05, 0.05, 0.3)))
    tp = Shape(lambda P: np.maximum(np.maximum(np.abs(P[:, 0]), np.abs(P[:, 1])) * 0.85 + (P[:, 2] - 0.355) * 0.5, 0.29 - P[:, 2]), v3((-0.04, -0.04, 0.28)), v3((0.04, 0.04, 0.36)))
    gl = []
    for z, st in ((0.07, ((-1, -1, -1, 1), (-1, 1, 1, 0), (1, 0, -1, 0))), (0.13, ((0, -1, 0, 1), (0, 1, 1, 0.2), (0, 0.2, -1, -0.5))), (0.19, ((-1, -1, 1, 1), (-1, 1, 1, -1))), (0.25, ((0, -1, 0, 1), (-1, 0, 0, 1), (1, 0, 0, 1)))):
        for x0, z0, x1, z1 in st:
            y = -(0.042 - 0.05 * z)
            gl.append(TB([(x0 * 0.013, y, z + z0 * 0.019), (x1 * 0.013, y, z + z1 * 0.019)], [0.0045, 0.0045]))
    return J(0.0, U(b, tp), Z(U(*gl), GLOW), Z(pad(0.07, 0.035), "#5a5e66"))


@hornp("Pagoda Horn", "Five curled temple roofs stacked to a spire.", "bone", "#a82a24", "pagoda temple tower roof")
def _(s):
    rf, wl = [], []
    for i in range(4):
        z, r = 0.055 + 0.07 * i, 0.075 - 0.013 * i
        rf.append(lathe([(0, z + 0.03), (r * 0.35, z + 0.022), (r * 0.7, z + 0.002), (r, z + 0.004), (r, z - 0.005), (r * 0.65, z - 0.01), (0, z - 0.006)]))
        rf += [K((x * 0.92, y * 0.92, z), (x * 1.16, y * 1.16, z + 0.02), 0.008, 0.005) for x, y, _ in RG(6, r)]
        wl.append(C((0, 0, z - 0.06), (0, 0, z + 0.02), r * 0.56, 0.002))
    return J(0.0, Z(U(*wl, pad(0.06, 0.03)), "#e8d8b0"), Z(U(*rf), "#a82a24"), Z(U(K((0, 0, 0.28), (0, 0, 0.38), 0.014, 0.005), *[TO((0, 0, z), 0.0135, 0.005) for z in (0.31, 0.328)]), GOLD))


@hornp("Castle Turret Horn", "Crenellated tower with a tiny lit window.", "bone", "#8a8a86", "castle tower chess stone", surf="stone", amp=0.35)
def _(s):
    t = V(U(C((0, 0, 0), (0, 0, 0.22), 0.05, 0.003), K((0, 0, 0.18), (0, 0, 0.235), 0.05, 0.062), C((0, 0, 0.235), (0, 0, 0.275), 0.064, 0.002)), 0.001, C((0, 0, 0.25), (0, 0, 0.4), 0.048), *[BX((x, y, 0.285), (0.012, 0.012, 0.02), (0, 0, math.atan2(y, x))) for x, y, _ in RG(6, 0.057)])
    w = U(BX((0, -0.05, 0.13), (0.0095, 0.014, 0.018)), C((0, -0.07, 0.148), (0, -0.035, 0.148), 0.0095))
    fl = U(C((0, 0, 0.24), (0, 0, 0.385), 0.0055), SL([(0, 0.38), (0.06, 0.362), (0, 0.342)], 0.0105, 0.002))
    return J(0.0, cut(U(t, pad(0.065, 0.03)), 0.001, w, "#ffd84a"), Z(fl, RED))


@hornp("Trident Horn", "Three barbed prongs forged from one shaft.", "metal", "#7a828c", "trident weapon steel")
def _(s):
    p = [TB([(0, 0, 0.0), (0, 0, 0.17), (0, 0, 0.33)], [0.024, 0.018, 0.012])] + [TB([(0, 0, 0.13), (sg * 0.07, 0, 0.17), (sg * 0.08, 0, 0.3)], [0.017, 0.0165, 0.0115]) for sg in (-1, 1)]
    hd = [SL([(x, z + 0.06), (x + 0.026, z), (x + 0.009, z + 0.008), (x - 0.009, z + 0.008), (x - 0.026, z)], 0.017, 0.003) for x, z in ((0, 0.33), (-0.08, 0.285), (0.08, 0.285))]
    return J(0.0, B(0.006, *p), U(*hd), Z(U(TO((0, 0, 0.13), 0.022, 0.008), TO((0, 0, 0.09), 0.023, 0.006)), GOLD), Z(pad(0.05, 0.03), "#4a4e56"))


@hornp("Battle-Axe Horn", "A crescent axe head grows out of the skull.", "metal", "#8a9098", "axe blade weapon")
def _(s):
    h = SL(SO([(0.01, 0.2), (0.06, 0.215), (0.11, 0.29), (0.16, 0.2), (0.16, 0.12), (0.11, 0.03), (0.06, 0.115), (0.01, 0.13)], 3), 0.02, 0.003)
    ed = (Shape(lambda P: 0.125 - P[:, 0], v3((0.1, -0.05, 0)), v3((0.2, 0.05, 0.32))), "#e0e6ec")
    sp = K((-0.01, 0, 0.165), (-0.08, 0, 0.18), 0.02, 0.006)
    hf = TB([(0, 0, 0), (0, 0, 0.16), (0, 0, 0.29)], [0.028, 0.019, 0.012])
    return J(0.0, tint(U(h, sp), ed), Z(B(0.006, hf, pad(0.05, 0.03)), "#4a3428"), Z(U(TO((0, 0, 0.125), 0.021, 0.0075), TO((0, 0, 0.21), 0.019, 0.007)), GOLD))


@hornp("Pencil Horn", "Freshly sharpened yellow pencil, eraser first.", "bone", "#f0b820", "pencil school draw funny")
def _(s):
    hx = [(0.036 * math.cos(a), 0.036 * math.sin(a)) for a in np.linspace(0, 2 * PI, 7)[:-1]]
    b = flat(hx, 0.145, 0.115, 0.001)
    cn = K((0, 0, 0.262), (0, 0, 0.345), 0.0315, 0.0095)
    return J(0.0, Z(b, "#f0b820"), (cn, [(grow(cn, 0.002), "#e8c898"), (S((0, 0, 0.355), 0.0305), "#2a2a2e")]), Z(C((0, 0, 0.0), (0, 0, 0.045), 0.04, 0.003), "#b0b8c0"), Z(pad(0.055, 0.024), "#e87a8a"))


@hornp("Paintbrush Horn", "Loaded bristles drip fresh blue paint.", "bone", "#8a4a22", "paint art brush colour")
def _(s):
    h = B(0.01, TB([(0, 0, 0), (0, 0, 0.08), (0, 0, 0.18)], [0.017, 0.026, 0.019]), pad(0.045, 0.026))
    fe = C((0, 0, 0.165), (0, 0, 0.225), 0.0235, 0.003)
    br = displace(TB([(0, 0, 0.21), (0, 0, 0.26), (0.01, 0, 0.31), (0.035, 0, 0.365)], [0.023, 0.032, 0.026, 0.007]), 0.003, strand_pattern((0, 0, 1), 0.008, s) if False else lambda P: np.sin(np.arctan2(P[:, 1], P[:, 0]) * 14))
    pt = (halfspace((0, 0, 0.268), (0.1, 0, 1), (-0.05, -0.05, 0.2), (0.08, 0.05, 0.4)), "#2a6ae0")
    dr = U(TB([(0.024, -0.016, 0.28), (0.03, -0.02, 0.24), (0.031, -0.021, 0.225)], [0.0075, 0.0065, 0.0095]), TB([(-0.022, -0.02, 0.28), (-0.026, -0.024, 0.255)], [0.007, 0.0085]))
    return J(0.0, h, Z(fe, SILVER), tint(Z(br, "#c8a878"), pt), Z(dr, "#2a6ae0"))


@hornp("Party Hat Horn", "Striped paper cone with a pompom on top.", "flesh", "#3ab0d8", "party birthday fun")
def _(s):
    c = lathe([(0, -0.02), (0.068, -0.02), (0.07, 0.0), (0.006, 0.27), (0, 0.27)])
    st = Shape(lambda P: -np.sin((P[:, 2] * 1.0 + np.arctan2(P[:, 1], P[:, 0]) * 0.05 / PI) * 2 * PI / 0.1) - 0.1, v3((-0.08, -0.08, -0.02)), v3((0.08, 0.08, 0.28)))
    pm = U(*[K((x * 0.008, y * 0.008, 0.28 + z * 0.008), (x * 0.036, y * 0.036, 0.285 + z * 0.036), 0.0095, 0.0055) for x, y, z in fib(26)])
    fr = U(*[S((x, y, 0.004), 0.013) for x, y, _ in RG(16, 0.07)])
    return J(0.0, tint(Z(c, "#3ab0d8"), (st, "#f8e04a")), Z(pm, "#f05a8a"), Z(fr, "#f05a8a"))


@hornp("Traffic Cone Horn", "Municipal orange with reflective bands.", "flesh", "#f0641e", "traffic road cone funny")
def _(s):
    c = lathe([(0, 0), (0.058, 0.0), (0.02, 0.27), (0, 0.27)], 0.006)
    b = [(BX((0, 0, z), (0.1, 0.1, 0.024)), "#f4f4f0") for z in (0.105, 0.19)]
    return J(0.0, tint(Z(U(c, BX((0, 0, 0.0), (0.078, 0.078, 0.014), round_r=0.008)), "#f0641e"), *b))


@hornp("Candy Cane Horn", "Peppermint hook with red and green swirls.", "slime", "#f8f4f0", "candy sweet winter", cut=None)
def _(s):
    q = [(0, 0, -0.01), (0, 0, 0.1), (0, 0, 0.21), (0.012, 0, 0.27), (0.055, 0, 0.305), (0.1, 0, 0.275), (0.11, 0, 0.22)]
    n = 40
    d = np.concatenate([[0], np.cumsum([np.linalg.norm(v3(b) - v3(a)) for a, b in zip(q, q[1:])])])
    pt = [tuple(float(np.interp(t, d, [p[k] for p in q])) for k in range(3)) for t in np.linspace(0, d[-1], n)]
    st = []
    for ph, c in ((0, "#d82030"), (PI, "#2a9a4a")):
        w = []
        for i, p in enumerate(pt):
            t = v3(pt[min(i + 1, n - 1)]) - v3(pt[max(i - 1, 0)])
            t = t / np.linalg.norm(t)
            nn = np.cross(t, v3((0, 1, 0)))
            a = ph + i * 0.62
            w.append(T(v3(p) + (nn * math.cos(a) + v3((0, 1, 0)) * math.sin(a)) * 0.0215))
        st.append((TB(w, [0.0145] * n), c))
    return J(0.0, tint(Z(TB(pt, [0.025] * n), "#f8f4f0"), *st), Z(pad(0.045, 0.026), "#d82030"))


@hornp("Banana Horn", "Half-peeled banana in perfect horn shape.", "flesh", "#f4d03a", "banana fruit food funny")
def _(s):
    q = bezier((0, 0, 0), (0.06, 0, 0.1), (0.08, 0, 0.22), (0.03, 0, 0.34), n=12)
    fr = TB(q, TP(0.034, 0.013, 12))
    sk = clip_plane(TB(q, [r + 0.009 for r in TP(0.035, 0.02, 12)]), (0, 0, 0.165), (0, 0, -1), 0.003)
    pl = [BZ((q[5][0] + math.cos(a) * 0.028, math.sin(a) * 0.028, 0.15), (q[5][0] + math.cos(a) * 0.05, math.sin(a) * 0.05, 0.2), (q[5][0] + math.cos(a) * 0.1, math.sin(a) * 0.1, 0.17), (q[5][0] + math.cos(a) * 0.105, math.sin(a) * 0.105, 0.07), 0.017, 0.0065, 9) for a in (0.3, 1.9, 3.5, 5.1)]
    return J(0.0, Z(fr, "#f8f0d0"), Z(B(0.004, sk, *pl, pad(0.045, 0.026)), "#f4d03a"), Z(S(q[-1], 0.0145), "#5a4020"))


@hornp("Chilli Horn", "Glossy red-hot pepper with a green cap.", "slime", "#d01c14", "chili pepper hot food")
def _(s):
    q = bezier((0, 0, 0.02), (0.02, 0, 0.14), (0.13, 0, 0.2), (0.12, 0, 0.35), n=13)
    cap = [K((0, 0, 0.03), (x, y, 0.075), 0.019, 0.007) for x, y, _ in RG(6, 0.045)]
    return J(0.0, Z(TB(q, [0.044, 0.046, 0.045, 0.042, 0.038, 0.034, 0.03, 0.026, 0.022, 0.018, 0.014, 0.01, 0.006]), "#d01c14"), Z(B(0.008, pad(0.055, 0.045), *cap), "#4a7a2a"))


@hornp("Pineapple Horn", "Diamond-scaled fruit crowned with stiff leaves.", "flesh", "#d8982a", "pineapple fruit tropical")
def _(s):
    b = displace(E((0, 0, 0.095), (0.062, 0.062, 0.105)), 0.007, lambda P: np.abs(np.sin((P[:, 2] * 1.0) * 90 + np.arctan2(P[:, 1], P[:, 0]) * 4)) + np.abs(np.sin(P[:, 2] * 90 - np.arctan2(P[:, 1], P[:, 0]) * 4)) - 1)
    lv = [TB([(x * 0.012, y * 0.012, 0.18), (x * (0.03 + 0.01 * k), y * (0.03 + 0.01 * k), 0.235 + 0.02 * (2 - k)), (x * (0.045 + 0.028 * k), y * (0.045 + 0.028 * k), 0.31 - 0.022 * k)], [0.015, 0.0125, 0.0048]) for k, n in ((0, 3), (1, 6), (2, 8)) for x, y, _ in RG(n, 1.0, phase=k * 0.5)]
    return J(0.0, b, Z(U(*lv), "#3a7a3a"), pad(0.045, 0.026))


@hornp("Neck Bolt Horn", "Hex bolt with threads and a spinning nut.", "metal", "#8a9098", "bolt screw machine laboratory")
def _(s):
    sh = displace(C((0, 0, -0.01), (0, 0, 0.2), 0.03, 0.002), 0.005, ridge_pattern((0, 0, 1), 0.017, 1.5))
    hx = lambda r: [(r * math.cos(a), r * math.sin(a)) for a in np.linspace(0, 2 * PI, 7)[:-1]]  # noqa: E731
    hd = U(flat(hx(0.066), 0.215, 0.026, 0.005), E((0, 0, 0.24), (0.046, 0.046, 0.012)))
    return J(0.0, sh, Z(hd, "#b0b6bc"), Z(TR(flat(hx(0.058), 0.0, 0.018, 0.004), (0, 0, 0.085), (0.0, 0, 0.35)), "#a8783a"), pad(0.06, 0.026))


@hornp("Fishbone Horn", "Picked-clean fish skeleton balanced on its tail.", "bone", "#e8e0cc", "fish bone skeleton funny", surf="bone")
def _(s):
    sp = TB([(0, 0, 0.03), (0.012, 0, 0.15), (0, 0, 0.27)], [0.0095, 0.0105, 0.012])
    rb = [TB([(0.006, 0, z), (0.006 + sg * L * 0.7, 0, z - 0.012), (0.006 + sg * L, 0, z - 0.04)], [0.0075, 0.0065, 0.0045]) for z, L in ((0.09, 0.045), (0.12, 0.06), (0.15, 0.072), (0.18, 0.078), (0.21, 0.07), (0.24, 0.055)) for sg in (-1, 1)]
    hd = V(SL(SO([(-0.05, 0.27), (-0.035, 0.32), (0.0, 0.375), (0.035, 0.32), (0.05, 0.27), (0, 0.255)], 3), 0.034, 0.01), 0.002, C((0.016, -0.05, 0.305), (0.016, 0.05, 0.305), 0.0125), SL([(0, 0.4), (0.03, 0.335), (0.0, 0.338)], 0.08))
    tl = SL([(0, 0.045), (0.05, 0.0), (0.02, 0.008), (0, -0.005), (-0.02, 0.008), (-0.05, 0.0)], 0.018, 0.004)
    return B(0.004, U(sp, *rb, hd), tl, pad(0.045, 0.024))


@hornp("Snake Horn", "A living viper coils up and strikes from the tip.", "scales", "#4a8a4a", "snake viper living", surf="fine_scales", cut=None)
def _(s):
    q = helix(0.05, 0.03, 0.02, 0.24, 2.2, 30) + [(0.02, 0.02, 0.29), (0.01, 0.0, 0.335), (0.012, -0.04, 0.345)]
    b = TB(q, TP(0.013, 0.022, 26) + [0.022, 0.021, 0.02, 0.018, 0.017, 0.016, 0.018])
    h = B(0.008, E((0.012, -0.06, 0.345), (0.027, 0.04, 0.018)))
    ey = [S((0.012 + sg * 0.02, -0.066, 0.355), 0.0075) for sg in (-1, 1)]
    tg = U(TB([(0.012, -0.095, 0.342), (0.012, -0.125, 0.345)], [0.0052, 0.005]), *[TB([(0.012, -0.124, 0.345), (0.012 + sg * 0.012, -0.145, 0.35)], [0.005, 0.0043]) for sg in (-1, 1)])
    return J(0.004, B(0.006, b, h, pad(0.075, 0.03)), Z(U(*ey), "#f8d020"), Z(tg, "#d02a3a"))


@hornp("Claw-Held Orb", "Curved talons grip a glowing crystal ball.", "obsidian", "#2c2430", "orb magic claw crystal")
def _(s):
    st = TB([(0, 0, 0), (0.0, 0, 0.09), (0, 0, 0.17)], [0.036, 0.02, 0.026])
    cl = [BZ((x * 0.3, y * 0.3, 0.16), (x * 1.5, y * 1.5, 0.18), (x * 1.55, y * 1.55, 0.29), (x * 0.75, y * 0.75, 0.325), 0.0155, 0.006, 9) for x, y, _ in RG(4, 0.052, phase=0.4)]
    return J(0.0, B(0.006, st, *cl, pad(0.05, 0.03)), Z(S((0, 0, 0.245), 0.058), "#8a4af0"), Z(TO((0, 0, 0.09), 0.024, 0.008), GOLD))


@hornp("Torch Horn", "Iron basket of burning coals on a wrapped pole.", "metal", "#4a4a50", "torch fire light dungeon")
def _(s):
    p = K((0, 0, 0), (0, 0, 0.18), 0.02, 0.026)
    wr = U(*[TR(TO((0, 0, 0), 0.0245, 0.0065), (0, 0, z), (0.15, 0, 0)) for z in np.linspace(0.05, 0.12, 6)])
    bk = U(TO((0, 0, 0.24), 0.055, 0.0075), TO((0, 0, 0.18), 0.03, 0.008), *[TB([(x * 0.55, y * 0.55, 0.175), (x, y, 0.21), (x * 1.04, y * 1.04, 0.255)], [0.0075, 0.007, 0.0065]) for x, y, _ in RG(6, 0.053)])
    fl = [flame((x, y, 0.2), h, 0.03, l) for x, y, h, l in ((0, 0, 0.19, 0.1), (0.022, 0.01, 0.13, 0.25), (-0.022, -0.008, 0.14, -0.25))]
    return J(0.0, Z(U(p, pad(0.045, 0.026)), "#6a4428"), Z(wr, "#a8906a"), bk, Z(B(0.01, *fl), FIRE))


@hornp("Whirlwind Horn", "Tiny tornado with leaves and a fence post inside.", "glow", "#a8b8c0", "tornado wind storm")
def _(s):
    rg = U(*[TO((0.012 * math.sin(i * 1.3), 0.01 * math.cos(i * 1.7), 0.02 + 0.028 * i), 0.016 + 0.0066 * i, 0.0135) for i in range(12)])
    lf = [E((0.09 * math.cos(a), 0.09 * math.sin(a), z), (0.018, 0.009, 0.0062), (a, a * 2, 0)) for a, z in ((0.4, 0.29), (2.3, 0.26), (4.2, 0.31))]
    br = [TB([(0.05 * math.cos(a), 0.05 * math.sin(a), z), (0.09 * math.cos(a), 0.09 * math.sin(a), z)], [0.0055, 0.0055]) for a, z in ((0.4, 0.29), (2.3, 0.26), (4.2, 0.31))]
    ps = BX((-0.03, -0.075, 0.2), (0.011, 0.007, 0.05), (0.3, 0.6, 0.2), 0.002)
    return J(0.0, B(0.006, rg, pad(0.045, 0.026)), Z(U(*lf), "#7aa03a"), U(*br), Z(ps, WOOD))


@hornp("Telescope Horn", "Brass spyglass extends towards the stars.", "metal", "#b8903a", "telescope stars pirate")
def _(s):
    d = v3((0.35, 0, 0.94)) / np.linalg.norm((0.35, 0, 0.94))
    p = lambda t: T(d * t)  # noqa: E731
    t = U(C(p(0.0), p(0.12), 0.028, 0.002), C(p(0.1), p(0.22), 0.0355, 0.002), C(p(0.2), p(0.35), 0.043, 0.003))
    bd = U(*[TR(TO((0, 0, 0), r, 0.006), p(q), aim(T(d))) for q, r in ((0.1, 0.031), (0.2, 0.038), (0.342, 0.044), (0.215, 0.044))])
    le = (E(p(0.352), (0.036, 0.036, 0.012), aim(T(d))), "#5a8ad8")
    return J(0.0, tint(Z(t, "#6a3a24"), (C(p(0.0), p(0.2), 0.034), "#b8903a")), Z(bd, GOLD), Z(le[0], le[1]), Z(pad(0.045, 0.026), GOLD))


@hornp("Bamboo Horn", "Jointed green cane with fresh sprouting leaves.", "flesh", "#6aa04a", "bamboo plant forest")
def _(s):
    q = [(0.0, 0, 0), (0.008, 0, 0.08), (0.02, 0, 0.16), (0.036, 0, 0.235), (0.055, 0, 0.3), (0.075, 0, 0.35)]
    b = U(*[C(a, c, 0.03 - 0.0035 * i, 0.003) for i, (a, c) in enumerate(zip(q, q[1:]))], *[TR(TO((0, 0, 0), 0.0285 - 0.0035 * i, 0.0065), a, aim((0.15, 0, 1))) for i, a in enumerate(q[1:-1])])
    lv = [MV(Z(leaf([0.004, 0.0155, 0.013, 0.004], L, 0.0115, cup=3), "#8ac04a"), a, r) for a, L, r in ((q[2], 0.13, (0.2, 0.95, 0)), (q[3], 0.12, (0.1, -0.9, 0.3)), (q[3], 0.1, (0.9, 0.3, 0)), (q[4], 0.11, (-0.7, 0.8, 0)))]
    return J(0.0, b, *lv, pad(0.045, 0.026))


@hornp("Pine Tree Horn", "Snow-dusted evergreen with a star on top.", "flesh", "#2f6a3a", "tree pine snow winter")
def _(s):
    t = []
    for i in range(4):
        z, r = 0.075 + 0.062 * i, 0.08 - 0.015 * i
        t.append(displace(lathe([(0, z + 0.085), (0.008, z + 0.08), (r, z), (r * 0.8, z - 0.008), (0, z + 0.012)]), 0.006, lambda P: np.sin(np.arctan2(P[:, 1], P[:, 0]) * 9)))
    sn = [(TO((0, 0, 0.078 + 0.062 * i), 0.079 - 0.015 * i, 0.0125), "#f4f8fc") for i in range(4)]
    st = TR(SL(star(5, 0.028, 0.012), 0.013, 0.003), (0, 0, 0.37))
    return J(0.0, tint(Z(U(*t), "#2f6a3a"), *sn), Z(U(C((0, 0, 0), (0, 0, 0.1), 0.018), pad(0.05, 0.024)), "#6a4428"), Z(U(st, C((0, 0, 0.32), (0, 0, 0.36), 0.006)), "#ffd84a"))


@hornp("Yarn Ball Horn", "Wound wool skewered by two knitting needles.", "flesh", "#d85a8a", "yarn knitting cat cozy")
def _(s):
    b = S((0, 0, 0.1), 0.072)
    w = []
    for k, rt in enumerate(((0, 0, 0), (1.1, 0, 0), (0.4, 1.2, 0), (0, -0.9, 0.4))):
        for o in np.linspace(-0.045, 0.045, 5):
            w.append(TR(TO((0, 0, o), math.sqrt(0.0735 ** 2 - o * o), 0.0058), (0, 0, 0.1), rt))
    nd = U(*[U(K(T(v3((0, 0, 0.1)) - v3(d) * 0.12), T(v3((0, 0, 0.1)) + v3(d) * 0.21), 0.0055, 0.0075), S(T(v3((0, 0, 0.1)) + v3(d) * 0.215), 0.0145)) for d in ((0.5, 0.1, 0.86), (-0.45, 0.1, 0.88))])
    tl = TB([(0.06, -0.03, 0.06), (0.1, -0.04, 0.03), (0.12, -0.01, 0.012), (0.15, -0.03, 0.01)], [0.0062] * 4)
    return J(0.0, B(0.003, b, *w, pad(0.045, 0.036)), Z(nd, "#e8d0a0"), tl)


@hornp("Tesla Prong Horn", "Copper coil topped by a sparking sphere.", "metal", "#b8683a", "electric spark coil laboratory")
def _(s):
    c = U(C((0, 0, 0), (0, 0, 0.22), 0.02), TB(helix(0.032, 0.024, 0.03, 0.2, 9, 90), [0.0068] * 90))
    b = S((0, 0, 0.255), 0.04)
    sp = [TB([(0.036 * x, 0.036 * y, 0.255 + 0.036 * z), (0.062 * x + 0.012, 0.062 * y, 0.26 + 0.062 * z), (0.075 * x - 0.01, 0.075 * y + 0.01, 0.25 + 0.085 * z), (0.11 * x, 0.11 * y, 0.255 + 0.11 * z)], [0.0068, 0.006, 0.0058, 0.0045]) for x, y, z in ((1, 0, 0.3), (-0.8, 0.3, 0.6), (0.1, -0.7, 0.7), (0.3, 0.6, 0.8))]
    return J(0.0, c, Z(U(b, TO((0, 0, 0.212), 0.026, 0.009)), SILVER), Z(U(*sp), "#a8f0ff"), Z(pad(0.055, 0.03), "#3a3a40"))


@hornp("Rose Stem Horn", "Thorny stem lifting a full crimson bloom.", "flesh", "#3a6a34", "rose flower thorn love")
def _(s):
    q = bezier((0, 0, 0), (0.03, 0, 0.1), (-0.02, 0, 0.18), (0.02, 0, 0.27), n=11)
    th = [K(q[i], T(v3(q[i]) + v3(d)), 0.0125, 0.0048) for i, d in ((2, (0.036, 0, 0.012)), (4, (-0.036, 0.01, 0.012)), (6, (0.03, -0.015, 0.012)), (7, (-0.03, 0.0, 0.014)))]
    c = v3((0.02, 0, 0.3))
    pt = []
    for k, (n, r, h) in enumerate(((3, 0.017, 0.038), (5, 0.034, 0.03), (6, 0.052, 0.02))):
        for x, y, _ in RG(n, 1.0, phase=k * 0.7):
            pt.append(TR(E((0, 0, 0), (0.0068, 0.03 + 0.003 * k, 0.03)), T(c + v3((x * r, y * r, h - 0.02))), (0, 0.18 + 0.28 * k, math.atan2(y, x))))
    lf = MV(Z(leaf([0.006, 0.026, 0.026, 0.005], 0.085, 0.0115, cup=4), "#4a8a3a"), q[5], (0.1, 1.0, 0))
    return J(0.0, B(0.005, TB(q, TP(0.018, 0.0115, 11)), *th, pad(0.045, 0.03), E((0.02, 0, 0.275), (0.028, 0.028, 0.02))), Z(U(*pt, E(T(c), (0.024, 0.024, 0.03))), "#b8142a"), lf)


@hornp("Waffle-Bone Lattice Horn", "Hollow honeycomb of bone, light as air.", "bone", "#e0d6bc", "bone lattice hollow strange")
def _(s):
    o = K((0, 0, 0), (0.05, 0, 0.32), 0.06, 0.012)
    h = [S((0.05 * t + math.cos(a) * (0.062 - 0.048 * t), math.sin(a) * (0.062 - 0.048 * t), 0.32 * t), 0.0205 - 0.0135 * t) for j, t in enumerate(np.linspace(0.1, 0.88, 8)) for a in np.linspace(0, 2 * PI, 7)[:-1] + (j % 2) * PI / 6]
    return cut(B(0.008, o, pad(0.07, 0.03)), 0.004, U(*h, K((0.005, 0, 0.03), (0.045, 0, 0.28), 0.042, 0.0045)), "#8a3a34", 0.001)


@hornp("Abacus Horn", "Counting frame of coloured beads on a curve.", "bone", "#7a4a2a", "abacus beads counting school")
def _(s):
    q = [(0, 0), (0.0, 0.33), (0.13, 0.36), (0.13, 0.03)]
    fr = U(TB([(0, 0, 0), (0, 0, 0.32)], [0.0135, 0.0115]), TB([(0.14, 0, 0.05), (0.14, 0, 0.32)], [0.0115, 0.0115]), TB([(0, 0, 0.32), (0.14, 0, 0.32)], [0.0125, 0.0125]), TB([(0, 0, 0.0), (0.06, 0, 0.02), (0.14, 0, 0.05)], [0.018, 0.0135, 0.0115]), pad(0.05, 0.026))
    wr = [C((0, 0, z), (0.14, 0, z), 0.0045) for z in (0.1, 0.16, 0.22, 0.275)]
    rng = np.random.default_rng(s)
    bd = {}
    for z, c in zip((0.1, 0.16, 0.22, 0.275), ("#d83a3a", "#f0c030", "#3a9ad8", "#4ab05a")):
        k = int(rng.integers(1, 4))
        bd[c] = U(*[E((0.025 + 0.0175 * i + (0.022 if i >= k else 0), 0, z), (0.0088, 0.018, 0.018)) for i in range(5)])
    return J(0.0, fr, Z(U(*wr), SILVER), *[Z(v, c) for c, v in bd.items()])


@hornp("Coiled Phone Horn", "Vintage handset still off the hook.", "obsidian", "#8a1a1e", "telephone retro call funny", cut=None)
def _(s):
    q = [(0.02, 0, 0.12), (0.055, 0, 0.18), (0.06, 0, 0.25), (0.02, 0, 0.32)]
    h = B(0.012, TB(q, [0.019, 0.017, 0.017, 0.019]), K((0.012, 0, 0.115), (-0.028, 0, 0.095), 0.024, 0.036), K((0.012, 0, 0.325), (-0.028, 0, 0.345), 0.024, 0.036))
    hl = U(*[S((-0.052 + dz * 0.4 * sg, y, zc + dz), 0.0055) for zc, sg in ((0.083, 1), (0.357, -1)) for y, dz in ((0, 0), (0.012, 0), (-0.012, 0), (0, 0.012), (0, -0.012))])
    cd = TB([(0.02 + 0.0 * i + 0.017 * math.cos(i * 0.95) + 0.02 * math.sin(i * 0.05), 0.017 * math.sin(i * 0.95), 0.012 + 0.0016 * i) for i in range(64)], [0.0056] * 64)
    return J(0.0, cut(h, 0.001, hl, "#1a0a0a"), Z(U(cd, pad(0.045, 0.026)), "#2a2226"))


# ================================================================ FINS


@fin("Orca Dorsal", "Towering black fin with a pale saddle and a nick.", "slime", "#16181c", "orca whale sea tall")
def _(s):
    p = SO([(-0.16, 0.0), (-0.06, 0.16), (0.05, 0.42), (0.1, 0.4), (0.1, 0.2), (0.14, 0.0)], 4)
    b = V(sail(p, 0.045), 0.003, C((-0.1, 0.12, 0.24), (0.1, 0.12, 0.24), 0.02))
    return J(0.02, tint(B(0.02, b, rowbase(0.17, 0.05, 0.05)), (E((0, 0.05, 0.02), (0.1, 0.12, 0.05)), "#c8ccd0")))


@fin("Basilisk Twin Sail", "Two ribbed sails, one behind the other, lizard-green.", "scales", "#3a9a5a", "lizard basilisk sail")
def _(s):
    out = []
    for y0, L, h, n in ((-0.14, 0.11, 0.24, 6), (0.13, 0.13, 0.18, 7)):
        ys = np.linspace(-L, L, n)
        tp = [(y0 + y * 1.1 + 0.03, h * math.sqrt(max(1 - (y / L * 0.85) ** 2, 0.05))) for y in ys]
        out.append(sail([(y0 - L, 0.0)] + tp + [(y0 + L, 0.0)], 0.013))
        out += [TB([(0, y0 + y, 0.0), (0, a, z + 0.012)], [0.0115, 0.0055]) for y, (a, z) in zip(ys, tp)]
    return B(0.006, *out, rowbase(0.28, 0.035, 0.03))


@fin("Horned Frill Shield", "Bony neck shield edged with little horns.", "scales", "#a8784a", "dinosaur frill shield", mirror=False, size=0.6, surf="scales")
def _(s):
    p = [(0.27 * math.cos(a) * (1 + 0.05 * math.sin(a)), 0.03 + 0.27 * math.sin(a)) for a in np.linspace(0, PI, 21)]
    sh = warp(SL(p, 0.032, 0.012), lambda P: np.stack([P[:, 0], P[:, 1] - 1.4 * P[:, 0] ** 2 - 0.45 * P[:, 2], P[:, 2]], 1), 0.25)
    f = lambda x, z: (x, 1.4 * x * x * 1 + 0.45 * z, z)  # noqa: E731
    hn = [K(f(x * 0.98, z * 0.98), T(v3(f(x, z)) + v3((x, 0.03, z)) / 0.27 * 0.06), 0.022, 0.007) for x, z in p[1:-1:2]]
    ey = [(E(f(sg * 0.12, 0.17), (0.055, 0.06, 0.055)), "#d8502a") for sg in (-1, 1)] + [(E(f(sg * 0.12, 0.17), (0.028, 0.06, 0.028)), "#f0d060") for sg in (-1, 1)]
    return J(0.006, tint(B(0.01, sh, E((0, 0.03, 0.02), (0.13, 0.05, 0.05))), *ey), Z(U(*hn), "#e8dcc0"))


@fin("Handsaw Fin", "Rusted carpenter's saw planted teeth-up.", "metal", "#8a8078", "saw tool rust metal")
def _(s):
    n = 15
    ys = np.linspace(-0.27, 0.27, n * 2 + 1)
    p = [(-0.27, 0.0)] + [(float(y), 0.2 - 0.1 * (y + 0.27) / 0.54 + (0.03 if i % 2 else 0)) for i, y in enumerate(ys)] + [(0.27, 0.0)]
    b = sail(p, 0.0135)
    rs = [(E((0, y, z), (0.04, r, r * 0.6)), "#a8582a") for y, z, r in ((-0.15, 0.06, 0.06), (0.1, 0.04, 0.08), (0.2, 0.08, 0.04))]
    h = V(E((0, -0.27, 0.12), (0.022, 0.055, 0.12)), 0.003, E((0, -0.27, 0.12), (0.05, 0.022, 0.06)))
    return J(0.0, tint(b, *rs), Z(U(h, rowbase(0.28, 0.026, 0.028)), "#6a4024"), Z(U(*[C((-0.025, -0.235, z), (0.025, -0.235, z), 0.01, 0.002) for z in (0.05, 0.19)]), BRASS))


@fin("Galleon Sail", "Tiny ship's mast with billowing striped canvas.", "flesh", "#f0e6d0", "ship pirate sail sea", size=0.6)
def _(s):
    def bl(y0, w, z0, h, c):
        q = V(E((0, y0, z0), (0.075, w, h)), 0.002, E((-0.022, y0, z0), (0.075, w * 1.02, h * 1.02)))
        return tint(Z(q, "#f0e6d0"), *[(BX((0, y0 + d * w, z0), (0.2, w * 0.13, h * 1.2)), c) for d in (-0.6, 0, 0.6)])
    m = U(C((0, 0, 0), (0, 0, 0.44), 0.0125, 0.002), *[C((0, -w, z), (0, w, z), 0.008, 0.002) for w, z in ((0.17, 0.27), (0.17, 0.07), (0.12, 0.4))], C((0, 0.22, 0), (0, 0.22, 0.26), 0.01, 0.002), C((0, 0.12, 0.23), (0, 0.32, 0.23), 0.007), C((0, 0.12, 0.09), (0, 0.32, 0.09), 0.007))
    f = SL([(0, 0.44), (0.085, 0.42), (0, 0.4)], 0.011, 0.002)
    return J(0.0, Z(U(m, rowbase(0.3, 0.05, 0.035)), WOOD), bl(0, 0.16, 0.17, 0.1, RED), bl(0, 0.115, 0.335, 0.066, RED), bl(0.22, 0.095, 0.16, 0.072, RED), Z(TR(f, rot=(0, 0, PI / 2)), INK))


@fin("Legion Crest", "Stiff red horsehair brush on a bronze holder.", "flesh", "#b81c1c", "helmet crest warrior ancient")
def _(s):
    A = np.linspace(-0.25, PI + 0.25, 30)
    h = [TB([(0, 0.19 * -math.cos(a), 0.03 + 0.1 * math.sin(a)), ((-1) ** i * 0.006, 0.31 * -math.cos(a), 0.05 + 0.24 * math.sin(a))], [0.0175, 0.013]) for i, a in enumerate(A)]
    b = TB([(0, 0.18 * -math.cos(a), 0.03 + 0.09 * math.sin(a)) for a in A], [0.018] * 30)
    fl = E((0, 0, 0.03), (0.022, 0.18, 0.09))
    return J(0.0, Z(U(*h), "#b81c1c"), Z(U(b, fl, rowbase(0.16, 0.04, 0.03), rivets([(sg * 0.02, y, 0.07) for sg in (-1, 1) for y in (-0.09, 0, 0.09)], 0.011)), "#b08a3a"))


@fin("Wedge Comb", "Tortoiseshell hair comb stuck in upside down.", "chitin", "#8a4a1e", "comb hair funny")
def _(s):
    t = [TB([(0, y, 0.11), (0, y * 1.06, 0.29 - abs(y) * 0.12)], [0.0095, 0.006]) for y in np.linspace(-0.22, 0.22, 17)]
    b = sail(SO([(-0.24, 0.12), (-0.25, 0.03), (-0.1, -0.02), (0.1, -0.02), (0.25, 0.03), (0.24, 0.12)], 3), 0.03)
    sp = [(E((x, y, z), (0.03, r, r)), "#d89a4a") for x, y, z, r in ((0, -0.17, 0.07, 0.035), (0, -0.05, 0.05, 0.045), (0, 0.09, 0.08, 0.036), (0, 0.19, 0.06, 0.03))]
    return tint(U(*t, b), *sp)


@fin("Cathedral Tracery", "Gothic stone windows glowing in blue and ruby.", "bone", "#9a968c", "gothic window cathedral stone")
def _(s):
    def arch(y0, w, h):
        return [(y0 - w, 0.0), (y0 - w, h * 0.55), (y0 - w * 0.6, h * 0.82), (y0, h), (y0 + w * 0.6, h * 0.82), (y0 + w, h * 0.55), (y0 + w, 0.0)]
    b, h = [], []
    for y0, w, H in ((0, 0.1, 0.4), (-0.17, 0.075, 0.27), (0.17, 0.075, 0.27)):
        b.append(sail(arch(y0, w, H), 0.036))
        h.append(sail([(y0 + (y - y0) * 0.74, 0.03 + z * 0.8) for y, z in arch(y0, w, H)], 0.09))
    gl = [Z(sail([(y0 + (y - y0) * 0.8, 0.02 + z * 0.84) for y, z in arch(y0, w, H)], 0.012), c) for (y0, w, H), c in zip(((0, 0.1, 0.4), (-0.17, 0.075, 0.27), (0.17, 0.075, 0.27)), ("#2a5ad0", "#c02a3a", "#c02a3a"))]
    mu = U(*[C((0, y0, 0.02), (0, y0, H * 0.75), 0.0075) for y0, H in ((0, 0.4), (-0.17, 0.27), (0.17, 0.27))], TO((0, 0, 0.27), 0.036, 0.0075, (0, PI / 2, 0)), *[C((0, y0 - w, z), (0, y0 + w, z), 0.006) for y0, w, z in ((0, 0.08, 0.16), (-0.17, 0.06, 0.12), (0.17, 0.06, 0.12))])
    fi = U(*[K((0, y, z), (0, y, z + 0.05), 0.0125, 0.005) for y, z in ((0, 0.4), (-0.17, 0.27), (0.17, 0.27), (-0.255, 0.13), (0.255, 0.13), (-0.09, 0.2), (0.09, 0.2))])
    return J(0.0, V(U(*b), 0.002, *h), *gl, U(mu, fi, rowbase(0.27, 0.05, 0.03)))


@fin("Breaking Wave Crest", "Frozen ocean swell curling into white foam.", "slime", "#2a7ab8", "wave water ocean", size=0.6)
def _(s):
    out, fo = [], []
    for i, y in enumerate(np.linspace(-0.24, 0.24, 9)):
        h = 0.24 * math.cos(y * 4.6) + 0.06
        q = bezier((-0.05, y, 0), (-0.09, y, h * 1.05), (0.03, y, h * 1.45), (0.085, y, h * 0.66), n=10)
        out.append(TB(q, TP(0.04, 0.0165, 10)))
        fo += [S(q[-1], 0.0225), S(T(v3(q[-2]) + v3((0.006, 0.012, 0.008))), 0.0165)]
    return J(0.004, tint(Z(B(0.02, *out, E((0, 0, 0), (0.09, 0.28, 0.03))), "#2a7ab8"), (Shape(lambda P: 0.75 * 0.2 - P[:, 2] + 0.5 * P[:, 0], v3((-0.2, -0.3, 0.1)), v3((0.2, 0.3, 0.45))), "#5ab8e0")), Z(U(*fo), "#f4fafc"))


@fin("Solar Panel Array", "Tilted blue cells soak up the sun.", "metal", "#b0b6bc", "solar panel tech space", size=0.6)
def _(s):
    fr, ce = [rowbase(0.24, 0.045, 0.03)], []
    for y in (-0.15, 0.0, 0.15):
        T_ = lambda q, y=y: TR(q, (0, y, 0.16), (0.0, 0.75, 0))  # noqa: E731
        fr += [T_(BX((0, 0, 0), (0.13, 0.066, 0.0085), round_r=0.003)), C((0, y, 0), (0, y, 0.16), 0.0115)]
        ce += [T_(BX((x, yy, 0.0085), (0.027, 0.028, 0.004), round_r=0.001)) for x in (-0.092, -0.031, 0.031, 0.092) for yy in (-0.031, 0.031)]
    return J(0.0, U(*fr), Z(U(*ce), "#1c3a8a"))


@fin("Chrome Tailfin", "Swept classic-car fin with twin rocket lamps.", "metal", "#3ab0b0", "car retro chrome rocket", size=0.6)
def _(s):
    b = sail(SO([(-0.28, 0.0), (-0.1, 0.055), (0.12, 0.13), (0.3, 0.27), (0.27, 0.14), (0.25, 0.0)], 4), 0.05)
    ch = TB([(0.0, -0.27, 0.022), (0, -0.1, 0.07), (0, 0.12, 0.145), (0, 0.3, 0.275)], [0.0095, 0.0125, 0.0135, 0.012])
    lm = U(*[K((0, 0.2, z), (0, 0.3, z), 0.03, 0.022) for z in (0.15, 0.085)])
    lt = [Z(K((0, 0.295, z), (0, 0.335, z), 0.0215, 0.0065), "#e8202a") for z in (0.15, 0.085)]
    st = M(TB([(0.025, -0.2, 0.025), (0.031, 0.0, 0.05), (0.03, 0.2, 0.05)], [0.006, 0.0075, 0.007]))
    return J(0.0, B(0.01, b, rowbase(0.27, 0.05, 0.025)), Z(U(ch, lm, st), "#d8dde2"), *lt)


@fin("Kelp Forest Crest", "Swaying ribbons of kelp with floating bladders.", "slime", "#6a7a2a", "kelp seaweed ocean plant", size=0.6)
def _(s):
    out, bl = [rowbase(0.26, 0.05, 0.035)], []
    for i, y in enumerate(np.linspace(-0.22, 0.22, 7)):
        h = 0.3 + 0.08 * math.sin(i * 2.1)
        x = 0.02 * (-1) ** i
        q = [(x + 0.02 * math.sin(t * 7 + i), y + 0.05 * t + 0.022 * math.sin(t * 9 + i * 2), h * t) for t in np.linspace(0, 1, 10)]
        out.append(TB(q, TP(0.011, 0.006, 10)))
        for k in range(2, 10):
            sg = (-1) ** k
            a = v3(q[k])
            out.append(E(T(a + v3((0.002, sg * 0.024, 0.014))), (0.0065, 0.028, 0.0125), (sg * 0.55, 0, 0)))
        bl += [S(T(v3(q[k]) + v3((0, 0.0, 0.0))), 0.0135) for k in (3, 6)]
    return J(0.0, U(*out), Z(U(*bl), "#c8b04a"))


@fin("Nudibranch Plumes", "Sea-slug tufts in shocking blue and orange.", "slime", "#2a4ad0", "slug sea colour bright")
def _(s):
    pl, tp = [], []
    rng = np.random.default_rng(s)
    for i, (x, y) in enumerate(scatter(s, 34, 0.075, 0.26, 0.032)):
        h = 0.11 + rng.uniform(0, 0.06) + 0.06 * (1 - (y / 0.26) ** 2)
        q = bezier((x, y, 0), (x * 1.3, y, h * 0.4), (x * 2.2, y + 0.02, h * 0.7), (x * 2.0, y + 0.03, h), n=6)
        pl.append(TB(q, [0.011, 0.0135, 0.0145, 0.0135, 0.0115, 0.008]))
        tp.append((S(q[-1], 0.026), "#ff8a1a"))
    return J(0.0, tint(Z(B(0.004, U(*pl), rowbase(0.28, 0.09, 0.04)), "#2a4ad0"), *tp))


@fin("Skyline Crest", "Row of tiny towers with lights in the windows.", "metal", "#3a4250", "city building night", size=0.6)
def _(s):
    rng = np.random.default_rng(s)
    b, w = [rowbase(0.28, 0.055, 0.03)], []
    y = -0.25
    for h in (0.12, 0.2, 0.16, 0.34, 0.24, 0.29, 0.15, 0.1):
        d = 0.027 + rng.uniform(0, 0.006)
        b.append(BX((0, y + d, h / 2), (0.036, d - 0.002, h / 2), round_r=0.002))
        w += [BX((0, y + d + yy, z), (0.0385, 0.0062, 0.0075)) for z in np.arange(0.05, h - 0.012, 0.03) for yy in (-0.0125, 0.0125) if rng.uniform() > 0.3]
        if h > 0.28:
            b.append(K((0, y + d, h), (0, y + d, h + 0.075), 0.011, 0.0045))
        y += 2 * d
    return J(0.0, U(*b), Z(U(*w), "#ffd86a"))


@fin("Mountain Range Crest", "Miniature peaks capped with snow and pines.", "bone", "#6a665e", "mountain snow landscape", surf="stone", amp=0.5, size=0.6)
def _(s):
    m = [((0, -0.18, 0), 0.19, 0.1), ((0.01, -0.06, 0), 0.3, 0.12), ((0, 0.08, 0), 0.24, 0.115), ((-0.01, 0.2, 0), 0.16, 0.09)]
    b = B(0.012, *[displace(K((x, y, -0.01), (x, y + 0.01, h), r * 0.75, 0.008), 0.014, wave_noise(s + i, 30, 2, 8)) for i, ((x, y, _), h, r) in enumerate(m)])
    sn = [(S((x, y + 0.01, h + 0.01), 0.085 - 0.01 * i), "#f6fafc") for i, ((x, y, _), h, r) in enumerate(m) if h > 0.18]
    tr = U(*[K((x, y, 0.02), (x * 1.08, y, 0.085), 0.0175, 0.005) for x, y in ((0.085, -0.12), (0.095, -0.03), (0.09, 0.03), (0.08, 0.13), (-0.085, 0.0), (-0.09, 0.1), (-0.08, -0.17), (-0.095, -0.07))])
    return J(0.0, tint(b, *sn), Z(tr, "#2a5a34"))


@fin("Rainbow Arch", "Five glossy bands bridge two puffy clouds.", "slime", "#f8fafc", "rainbow cloud cute happy", size=0.6)
def _(s):
    bn = [Z(TB([(0, r * -math.cos(a), 0.03 + r * math.sin(a)) for a in np.linspace(0, PI, 25)], [0.0155] * 25), c) for r, c in ((0.24, "#e83a3a"), (0.215, "#f8963a"), (0.19, "#f8e04a"), (0.165, "#4ac05a"), (0.14, "#3a8ae8"))]
    cl = B(0.016, *[S((x, sg * 0.19 + y, z), r) for sg in (-1, 1) for x, y, z, r in ((0, -0.06, 0.03, 0.045), (0.0, 0.0, 0.05, 0.055), (0, 0.06, 0.03, 0.042), (0.03, 0.02, 0.025, 0.04), (-0.03, -0.02, 0.025, 0.04))], rowbase(0.24, 0.035, 0.025))
    return J(0.0, *bn, Z(cl, "#f8fafc"))


@fin("Accordion Bellows Fin", "Pleated red bellows that wheeze as it moves.", "flesh", "#a81c2a", "accordion music squeeze")
def _(s):
    n = 11
    pl = []
    for i, a in enumerate(np.linspace(-1.15, 1.15, n)):
        pl.append(TR(BX((0, 0, 0.17), (0.05 if i % 2 else 0.036, 0.0072, 0.115 if i % 2 else 0.1), round_r=0.004), (0, 0, 0), (-a, 0, 0)))
    e = [TR(BX((0, 0, 0.17), (0.056, 0.014, 0.125), round_r=0.006), rot=(-a, 0, 0)) for a in (-1.3, 1.3)]
    kb = [TR(BX((x, sg * 0.018, 0.1 + 0.026 * j), (0.011, 0.007, 0.0095), round_r=0.003), rot=(-sg * 1.3, 0, 0)) for sg in (-1, 1) for x in (-0.022, 0.022) for j in range(6)]
    c = TR(clip_plane(C((-0.036, 0, 0), (0.036, 0, 0), 0.09, 0.003), (0, 0, 0), (0, 0, 1)), (0, 0, -0.01))
    core = [TR(BX((0, 0, 0.16), (0.03, 0.03, 0.095)), rot=(-a, 0, 0)) for a in np.linspace(-1.1, 1.1, 9)]
    return J(0.0, Z(U(*pl), "#a81c2a"), Z(U(*core), "#3a0c12"), U(*e), Z(U(*kb), "#f4f0e4"), c)


@fin("Butterfly Crest", "A giant blue butterfly rests along the spine.", "flesh", "#2a6ad8", "butterfly insect pretty", size=0.6)
def _(s):
    u = SO([(0.0, 0.02), (0.05, 0.15), (0.19, 0.26), (0.24, 0.18), (0.18, 0.06)], 4)
    lo = SO([(0.0, 0.02), (-0.13, 0.05), (-0.22, 0.14), (-0.2, 0.22), (-0.09, 0.2), (0.0, 0.1)], 4)
    w = []
    for sg in (-1, 1):
        for p in (u, lo):
            q = TR(sail([(-y, z) for y, z in p], 0.0115), (sg * 0.006, 0, 0.03), (0, sg * 0.42, 0))
            ed = TR(sail([(-y, z) for y, z in scaled(p, 0.72)], 0.06), (sg * 0.006, 0, 0.03), (0, sg * 0.42, 0))
            w.append((q, [(grow(q, 0.002), "#101420"), (ed, "#2a7af0")]))
    b = B(0.006, E((0, 0.03, 0.03), (0.016, 0.13, 0.018)), S((0, -0.11, 0.035), 0.02), M(TB([(0.006, -0.12, 0.045), (0.03, -0.17, 0.09), (0.045, -0.2, 0.1)], [0.0055, 0.0048, 0.0062])))
    return J(0.0, *w, Z(b, "#1c1a24"), Z(rowbase(0.12, 0.026, 0.024), "#1c1a24"))


@fin("Domino Fall", "Dominoes caught forever in mid-topple.", "bone", "#f4f0e4", "domino game toy")
def _(s):
    t, d = [], []
    for i, y in enumerate(np.linspace(-0.22, 0.2, 8)):
        a = min(max(1.0 - i * 0.15, 0), 1.0)
        M_ = lambda q, y=y, a=a: TR(TR(q, (0, 0.0, 0.1)), (0, y, 0.005), (a * 0.95, 0, 0))  # noqa: E731
        t.append(M_(BX((0, 0, 0), (0.05, 0.0125, 0.098), round_r=0.005)))
        d.append(M_(U(BX((0, -0.0125, 0), (0.042, 0.0028, 0.003)), *[S((x, -0.0125, z), 0.0082) for x, z in ([(-0.02, 0.07), (0.02, 0.03)] if i % 2 else [(0, 0.05)]) + ([(-0.02, -0.03), (0.02, -0.07), (0, -0.05)] if i % 3 else [(0, -0.05)])])))
    return J(0.0, Z(U(*t), "#f4f0e4"), Z(U(*d), INK), Z(rowbase(0.28, 0.07, 0.025), "#5a3a26"))


@fin("Bookshelf Crest", "Spell books lined up between two bookends.", "bone", "#6a4024", "books library wizard")
def _(s):
    rng = np.random.default_rng(s)
    cs = ("#8a2a2a", "#2a5a8a", "#3a7a4a", "#8a6a2a", "#5a3a7a", "#2a2a3a")
    g, gd, pg = {}, [], []
    y = -0.2
    i = 0
    while y < 0.17:
        w, h = rng.uniform(0.013, 0.023), rng.uniform(0.17, 0.25)
        tl = -0.2 if i == 8 else 0
        T_ = lambda q, y=y, w=w, tl=tl: TR(q, (0, y + w, 0.01), (tl, 0, 0))  # noqa: E731
        g.setdefault(cs[i % 6], []).append(T_(BX((0, 0, h / 2), (0.065, w - 0.0012, h / 2), round_r=0.004)))
        pg.append(T_(BX((0.0, 0, h - 0.004), (0.056, max(w - 0.006, 0.006), 0.006))))
        gd += [T_(BX((sx * 0.0655, 0, h * k), (0.0028, w - 0.002, 0.004))) for k in (0.2, 0.8) for sx in (-1, 1)]
        y += 2 * w + 0.001
        i += 1
    be = [BX((0, yy, 0.06), (0.05, 0.012, 0.075), round_r=0.006) for yy in (-0.216, y + 0.015)]
    return J(0.0, *[Z(U(*v), c) for c, v in g.items()], Z(U(*gd), GOLD), Z(U(*pg), PAPER), Z(U(*be, BX((0, 0, 0.0), (0.075, 0.25, 0.016), round_r=0.005)), IRON))


@fin("Antler Row Crest", "Branching velvet tines rise straight from the back.", "bone", "#a88a64", "antler deer branch", surf="bone", size=0.6)
def _(s):
    out = [rowbase(0.26, 0.04, 0.035)]
    for i, y in enumerate((-0.18, -0.06, 0.06, 0.18)):
        h = 0.26 - 0.03 * abs(i - 1)
        sg = 1 if i % 2 else -1
        q = bezier((0, y, 0), (sg * 0.05, y, h * 0.4), (sg * 0.1, y + 0.02, h * 0.7), (sg * 0.06, y + 0.05, h), n=8)
        out += [TB(q, TP(0.021, 0.007, 8))] + [K(q[k], T(v3(q[k]) + v3((sg * dx, dy, dz))), 0.0125, 0.006) for k, dx, dy, dz in ((2, 0.05, -0.02, 0.05), (4, 0.055, 0.02, 0.045), (4, -0.05, -0.01, 0.05), (6, -0.03, -0.03, 0.045))]
    return B(0.008, *out)


@fin("Prayer Flag Line", "Bright cloth squares strung between two poles.", "flesh", "#6a4a30", "flags string festival wind", size=0.6)
def _(s):
    q = [(0, y, 0.27 - 0.07 * math.cos(y * 6.2)) for y in np.linspace(-0.25, 0.25, 11)]
    fl = [Z(warp(sail([(y - 0.036, z + 0.004), (y + 0.036, z + 0.004), (y + 0.036, z - 0.09), (y - 0.036, z - 0.09)], 0.011), lambda P, i=i: np.stack([P[:, 0] - 0.012 * np.sin(P[:, 2] * 40 + i), P[:, 1], P[:, 2]], 1), 0.014), c) for i, (y, z, c) in enumerate(zip(np.linspace(-0.176, 0.176, 5), [0.27 - 0.07 * math.cos(y * 6.2) for y in np.linspace(-0.176, 0.176, 5)], ("#2a6ad0", "#f4f4f0", "#d83030", "#3a9a4a", "#f0c030")))]
    po = U(*[K((0, y, 0), (0, y, 0.33), 0.0155, 0.01) for y in (-0.25, 0.25)], *[S((0, y, 0.335), 0.017) for y in (-0.25, 0.25)], TB(q, [0.0052] * 11), rowbase(0.27, 0.035, 0.026))
    return J(0.0, po, *fl)


@fin("Feather Quiver Crest", "Fan of striped pheasant plumes in a beaded band.", "flesh", "#a8683a", "feather bird plume", size=0.6)
def _(s):
    f, q_ = [], []
    for i, a in enumerate(np.linspace(-1.05, 1.05, 9)):
        L = 0.38 - 0.08 * abs(a)
        p = TR(E((0, 0, L * 0.62), (0.0085, 0.03, L * 0.4)), (0, a * 0.12, 0.0), (-a * 0.75, 0, 0))
        f.append(p)
        q_.append(TR(K((0, 0, 0), (0, 0, L), 0.0085, 0.0045), (0, a * 0.12, 0.0), (-a * 0.75, 0, 0)))
    st = [(Shape(lambda P, r=r: np.abs(np.hypot(P[:, 1], P[:, 2]) - r) - 0.012, v3((-0.05, -0.4, 0)), v3((0.05, 0.4, 0.45))), "#2a1a14") for r in (0.17, 0.23, 0.29)]
    tp = (Shape(lambda P: 0.335 - np.hypot(P[:, 1], P[:, 2]), v3((-0.05, -0.4, 0)), v3((0.05, 0.4, 0.45))), "#e8d8a8")
    bd = U(*[S((sg * 0.024, y, 0.035), 0.0115) for sg in (-1, 1) for y in np.linspace(-0.16, 0.16, 13)])
    return J(0.0, tint(Z(U(*f), "#b87a42"), *st, tp), Z(U(*q_), "#f0e4c8"), Z(BX((0, 0, 0.025), (0.024, 0.185, 0.032), round_r=0.01), LEATHER), Z(bd, "#3ab0a8"))


@fin("Glass Shard Row", "Jagged green bottle glass set in cement.", "glow", "#6ac09a", "glass broken sharp wall")
def _(s):
    rng = np.random.default_rng(s)
    g = []
    for y in np.linspace(-0.23, 0.23, 9):
        h, w, sk = rng.uniform(0.12, 0.25), rng.uniform(0.024, 0.04), rng.uniform(-0.03, 0.03)
        g.append(TR(sail([(-w, 0.0), (-w * 0.9, h * 0.45), (sk, h), (w * 0.5, h * 0.62), (w, h * 0.7), (w, 0.0)], 0.0125), (rng.uniform(-0.014, 0.014), y, 0), (rng.uniform(-0.15, 0.15), rng.uniform(-0.22, 0.22), rng.uniform(-0.5, 0.5))))
    return J(0.0, U(*g), Z(displace(BX((0, 0, 0.01), (0.05, 0.27, 0.03), round_r=0.014), 0.005, wave_noise(s, 40, 3, 8)), "#8a8882"))


@fin("Paper Dragon Spine", "Festival paper scallops with golden fringe.", "flesh", "#d8281e", "festival paper dragon parade", size=0.6)
def _(s):
    sc = []
    for i, y in enumerate(np.linspace(-0.22, 0.22, 6)):
        h = 0.2 - 0.02 * abs(i - 2.5)
        p = [(y + 0.062 * math.cos(a), h * 0.55 + h * 0.45 * math.sin(a)) for a in np.linspace(-0.2, PI + 0.2, 13)]
        q = sail([(y - 0.05, 0.0)] + p[::-1] + [(y + 0.05, 0.0)], 0.013)
        ri = TB([(0, a, b) for a, b in p], [0.0085] * 13)
        sc.append(J(0.0, tint(Z(q, ("#d8281e", "#2a8a5a")[i % 2]), (E((0, y, h * 0.55), (0.03, 0.028, 0.03)), "#f8d84a")), Z(ri, "#f0b820")))
    fr = U(*[TB([(sg * 0.02, y, 0.03), (sg * 0.05, y + 0.004, 0.01), (sg * 0.062, y + 0.006, -0.0)], [0.0075, 0.0068, 0.0055]) for sg in (-1, 1) for y in np.linspace(-0.26, 0.26, 19)])
    return J(0.0, *sc, Z(U(fr, rowbase(0.28, 0.035, 0.036)), "#f0b820"))


@fin("Crystal Sail", "Translucent violet blade with inner fractures.", "glow", "#9a6af0", "crystal sail gem magic", size=0.6)
def _(s):
    f = [sail(p, t) for p, t in (([(-0.2, 0.0), (-0.12, 0.2), (0.05, 0.41), (0.06, 0.2), (0.02, 0.0)], 0.024), ([(-0.05, 0.0), (0.03, 0.23), (0.17, 0.3), (0.15, 0.1), (0.13, 0.0)], 0.034), ([(0.08, 0.0), (0.16, 0.14), (0.26, 0.17), (0.24, 0.0)], 0.026), ([(-0.27, 0.0), (-0.22, 0.13), (-0.15, 0.17), (-0.12, 0.0)], 0.03))]
    fr = [TB(p, [0.0052] * len(p)) for sx in (-0.014, 0.014) for p in ([(sx, -0.13, 0.05), (sx, -0.05, 0.15), (sx, -0.03, 0.24), (sx, 0.03, 0.34)], [(sx * 1.3, 0.05, 0.08), (sx * 1.3, 0.09, 0.17), (sx * 1.3, 0.14, 0.24)], [(sx, -0.05, 0.15), (sx, 0.0, 0.17)])]
    return J(0.0, U(*f), Z(U(*fr), "#e0d0ff"), Z(rowbase(0.27, 0.045, 0.03), "#4a3a6a"))


@fin("Zebra Mane Brush", "Upright bristled mane in crisp stripes.", "flesh", "#f0ece4", "zebra mane stripe hair")
def _(s):
    m = displace(TR(sail(SO([(-0.27, 0.0), (-0.25, 0.13), (-0.1, 0.2), (0.1, 0.19), (0.25, 0.11), (0.27, 0.0)], 4), 0.045), (0, 0, 0)), 0.007, lambda P: np.sin(P[:, 1] * 420) * np.clip(P[:, 2] * 12, 0, 1))
    st = [(BX((0, y, 0.1), (0.1, 0.017, 0.2)), "#1a1816") for y in np.linspace(-0.23, 0.23, 7)]
    return tint(B(0.01, m, rowbase(0.27, 0.05, 0.035)), *st)


@fin("Lily Pad Row", "Round pads and a pink lotus on slender stems.", "flesh", "#4a8a4a", "lily lotus pond water", size=0.6)
def _(s):
    st, pd = [rowbase(0.24, 0.05, 0.035)], []
    for y, h, r, tl in ((-0.19, 0.16, 0.07, 0.2), (-0.05, 0.24, 0.08, -0.15), (0.2, 0.19, 0.075, -0.25)):
        st.append(TB([(0, y, 0), (0.012, y, h * 0.5), (0, y, h)], [0.011, 0.009, 0.0085]))
        pd.append(TR(V(disc((0, 0, 0), r, 0.0085, 0.004), 0.002, flat([(0, 0), (r * 1.3, r * 0.5), (r * 1.3, -r * 0.1)], 0, 0.05)), (0, y, h), (tl, 0.15, y * 9)))
    st.append(TB([(0, 0.08, 0), (0, 0.075, 0.28)], [0.011, 0.009]))
    lo = U(*[TR(E((0, 0, 0.03), (0.0075, 0.0185, 0.034)), (0, 0.075, 0.28), (0, 0.35 + 0.42 * k, a)) for k, n in ((0, 5), (1, 8)) for a in np.linspace(0, 2 * PI, n + 1)[:-1] + k * 0.3])
    return J(0.0, U(*st, *pd), Z(lo, "#f08ab8"), Z(S((0, 0.075, 0.3), 0.018), "#f8d84a"))


@fin("Circuit Board Fin", "Green board with gold traces and winking chips.", "metal", "#1a5a34", "circuit computer robot chip")
def _(s):
    b = sail([(-0.25, 0.0), (-0.25, 0.18), (-0.18, 0.25), (0.1, 0.25), (0.14, 0.21), (0.25, 0.21), (0.25, 0.0)], 0.018)
    ch = U(*[BX((0, y, z), (0.021, w, h), round_r=0.002) for y, z, w, h in ((-0.12, 0.15, 0.045, 0.045), (0.06, 0.1, 0.055, 0.026), (0.19, 0.15, 0.028, 0.026), (-0.17, 0.05, 0.034, 0.018))])
    tr = U(*[TB(p, [0.0043] * len(p)) for sx in (-0.0095, 0.0095) for p in ([(sx, -0.075, 0.17), (sx, 0.02, 0.17), (sx, 0.05, 0.2), (sx, 0.12, 0.2)], [(sx, -0.075, 0.14), (sx, -0.02, 0.14), (sx, 0.0, 0.11)], [(sx, 0.115, 0.1), (sx, 0.19, 0.1), (sx, 0.19, 0.13)], [(sx, -0.12, 0.105), (sx, -0.12, 0.07), (sx, -0.135, 0.055)], [(sx, 0.06, 0.075), (sx, 0.06, 0.02)], [(sx, -0.05, 0.03), (sx, -0.05, 0.08), (sx, 0.0, 0.09)])])
    ld = [Z(U(*[S((sx, y, z), 0.0095) for sx in (-0.011, 0.011) for y, z in q]), c) for c, q in (("#ff3a3a", ((0.13, 0.2), (0.22, 0.05))), ("#4aff6a", ((-0.21, 0.2), (0.0, 0.05))))]
    return J(0.0, Z(b, "#1a5a34"), Z(ch, "#1c1c20"), Z(tr, "#f0c040"), *ld, Z(U(*[BX((0, y, 0.0), (0.014, 0.009, 0.02)) for y in np.linspace(-0.22, 0.22, 13)], rowbase(0.24, 0.03, 0.015)), "#d8b040"))


@fin("Ribcage Rail", "Curved rib pairs meet over an empty hollow.", "bone", "#ddd2b8", "ribs skeleton arch", surf="bone", size=0.6)
def _(s):
    rb = [M(BZ((0.05, y, 0.0), (0.15, y + 0.01, 0.1 * k), (0.12, y + 0.02, 0.3 * k), (0.012, y + 0.045, 0.27 * k), 0.018, 0.008, 10)) for y, k in zip(np.linspace(-0.2, 0.18, 6), (0.7, 0.88, 1.0, 1.0, 0.88, 0.7))]
    return B(0.006, *rb, *[E((0, y, 0.0), (0.062, 0.03, 0.03)) for y in np.linspace(-0.22, 0.2, 7)], rowbase(0.24, 0.05, 0.022))


# ================================================================ SPIKES


@spike("Arrow-Riddled Back", "Six arrows from a battle long won.", "bone", "#7a5232", "arrow battle warrior", cut=None)
def _(s):
    sh, hd, fl = [], [], []
    for i, (x, y) in enumerate(((0.03, -0.17), (-0.045, -0.1), (0.05, -0.02), (-0.02, 0.05), (0.04, 0.13), (-0.04, 0.18))):
        d = v3((x * 3.5 + 0.1 * (-1) ** i, (y - 0.02) * 0.9, 1.0))
        d = d / np.linalg.norm(d)
        a, L = v3((x, y, 0)), 0.27 + 0.03 * (i % 3)
        sh.append(C(T(a), T(a + d * L), 0.0068))
        rt = aim(T(d))
        fl.append(TR(U(*[TR(SL([(0.0, -0.045), (0.024, -0.03), (0.024, 0.02), (0.0, 0.008)], 0.0095, 0.002), rot=(0, 0, q)) for q in (0.3, 0.3 + 2 * PI / 3, 0.3 + 4 * PI / 3)]), T(a + d * (L - 0.012)), rt))
    w = [(E((x, y, 0.03), (0.026, 0.026, 0.014)), "#7a1c1c") for x, y in ((0.03, -0.17), (-0.045, -0.1), (0.05, -0.02), (-0.02, 0.05), (0.04, 0.13), (-0.04, 0.18))]
    return J(0.0, tint(Z(E((0, 0, 0), (0.1, 0.25, 0.036)), "#8a6a52"), *w), U(*sh), Z(U(*fl[::2]), "#d83a2a"), Z(U(*fl[1::2]), "#f0ece0"))


@spike("Shark Tooth Rows", "Replacement teeth waiting in three neat lines.", "bone", "#f0ece0", "shark teeth jaw rows")
def _(s):
    t = [TR(sail([(-0.024, 0.0), (-0.01, 0.045), (0.004, 0.085), (0.012, 0.04), (0.024, 0.0)], 0.0145), (x, y + (0.0 if j % 2 else 0.028), 0.018), (0, x * 5, 0)) for j, x in enumerate((-0.066, 0.0, 0.066)) for y in np.linspace(-0.2, 0.17, 8)]
    return J(0.003, Z(U(*t), "#f4f0e6"), Z(B(0.012, E((0, 0, 0), (0.11, 0.25, 0.036)), *[TB([(x, -0.2, 0.018), (x, 0.2, 0.018)], [0.016, 0.016]) for x in (-0.066, 0, 0.066)]), "#c8707a"))


@spike("Silver Cutlery Spikes", "Forks and knives stand ready for dinner.", "metal", "#c8ccd2", "fork knife kitchen funny", cut=None)
def _(s):
    def fork(y, a):
        return TR(U(C((0, 0, 0), (0, 0, 0.17), 0.0085), B(0.005, SL([(-0.022, 0.185), (-0.012, 0.165), (0.012, 0.165), (0.022, 0.185)], 0.012, 0.003)), *[C((x, 0, 0.18), (x, 0, 0.255), 0.0046, 0.002) for x in (-0.0195, -0.0065, 0.0065, 0.0195)]), (0, y, 0), (a, 0, PI / 2))
    def knife(y, a):
        return TR(U(K((0, 0, 0), (0, 0, 0.11), 0.0115, 0.0095), SL(SO([(-0.012, 0.1), (-0.012, 0.27), (0.008, 0.28), (0.017, 0.2), (0.013, 0.1)], 2), 0.0105, 0.002)), (0, y, 0), (a, 0, PI / 2))
    q = [fork(-0.2, 0.1), knife(-0.12, -0.08), fork(-0.04, 0.0), knife(0.04, 0.08), fork(0.12, -0.1), knife(0.2, 0.05)]
    return J(0.0, U(*q), Z(E((0, 0, 0), (0.06, 0.25, 0.034)), "#8a2a34"))


@spike("Agave Rosette", "Thick blue leaves tipped with black needles.", "flesh", "#6a9a8a", "agave cactus desert plant")
def _(s):
    lv, tp = [], []
    for k, (n, el, L) in enumerate(((9, 0.35, 0.21), (7, 0.75, 0.22), (5, 1.1, 0.2), (3, 1.4, 0.17))):
        for a in np.linspace(0, 2 * PI, n + 1)[:-1] + k * 0.4:
            d = v3((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el)))
            q = [T(d * L * 0.08), T(d * L * 0.45 + v3((0, 0, -0.008))), T(d * L * 0.8), T(d * L + v3((0, 0, 0.012)))]
            lv.append(TB(q, [0.021, 0.026, 0.017, 0.0065]))
            tp.append(K(q[-1], T(v3(q[-1]) + d * 0.026), 0.0075, 0.0045))
    return J(0.0, B(0.005, U(*lv), pad(0.07, 0.04)), Z(U(*tp), INK))


@spike("Thistle Heads", "Prickly purple flowers on spiny stems.", "flesh", "#5a7a4a", "thistle flower prickly")
def _(s):
    st, sp, fl = [rowbase(0.2, 0.05, 0.034)], [], []
    for y, h, x in ((-0.16, 0.15, 0.02), (-0.03, 0.22, -0.02), (0.12, 0.18, 0.025)):
        st.append(TB([(x * 0.3, y, 0), (x, y, h)], [0.013, 0.0105]))
        c = v3((x, y, h + 0.02))
        st.append(E(T(c), (0.036, 0.036, 0.034)))
        sp += [K(T(c + v3(d) * 0.028), T(c + v3(d) * 0.056), 0.008, 0.0044) for d in fib(26, -0.75) if d[2] < 0.55]
        fl += [K(T(c + v3((0, 0, 0.018))), T(c + v3((dx * 0.036, dy * 0.036, 0.07))), 0.0105, 0.0055) for dx, dy, _ in RG(9, 1.0)] + [K(T(c), T(c + v3((0, 0, 0.08))), 0.014, 0.006)]
        sp += [K((x * 0.7, y, h * k), (x * 0.7 + 0.034 * sg, y + 0.01, h * k + 0.012), 0.0085, 0.0044) for k in (0.35, 0.65) for sg in (-1, 1)]
    return J(0.0, U(*st), Z(U(*sp), "#8aa05a"), Z(U(*fl), "#a03ac8"))


@spike("Pine Cone Armour", "Overlapping woody scales, each with a barb.", "bone", "#7a5232", "pinecone forest wood")
def _(s):
    sc = []
    for j, y in enumerate(np.linspace(-0.2, 0.2, 10)):
        r = 0.095 * math.sqrt(max(1 - (y / 0.27) ** 2, 0.1))
        for a in np.linspace(0.15, PI - 0.15, 6) + (0.25 if j % 2 else 0):
            if a < PI - 0.05:
                d = v3((math.cos(a), 0, math.sin(a)))
                c = v3((0, y, 0)) + d * r
                sc.append(B(0.004, E(T(c), (0.02, 0.026, 0.02)), K(T(c), T(c + d * 0.032 + v3((0, 0.02, 0))), 0.0125, 0.0048)))
    return J(0.0, U(E((0, 0, 0), (0.09, 0.25, 0.09)), *sc))


@spike("Punji Bamboo", "Slant-cut bamboo stakes lashed with rope.", "flesh", "#c8b06a", "bamboo stake trap jungle")
def _(s):
    b, i_ = [], []
    for i, y in enumerate(np.linspace(-0.21, 0.21, 7)):
        a = 0.35 * (-1) ** i
        r, L = 0.0205, 0.2 + 0.035 * (i % 3)
        t = V(clip_plane(C((0, 0, -0.02), (0, 0, L + 0.03), r, 0.001), (0, 0, L - 0.01), (0, -0.88, -0.47), 0.0), 0.001, C((0, 0, L - 0.09), (0, 0, L + 0.1), r * 0.58))
        rg = TO((0, 0, L * 0.45), r, 0.0058)
        b.append(TR(U(t, rg), (0, y, 0), (0, a, 0)))
        i_.append((TR(C((0, 0, L - 0.09), (0, 0, L + 0.1), r * 0.7), (0, y, 0), (0, a, 0)), "#f0e4bc"))
    rp = TB([(0.03 * math.sin(k * 1.4), y, 0.05 + 0.016 * math.cos(k * 1.4)) for k, y in enumerate(np.linspace(-0.24, 0.24, 30))], [0.0085] * 30)
    return J(0.0, tint(U(*b), *i_), Z(U(rp), "#8a6a42"), Z(rowbase(0.25, 0.05, 0.036), "#6a5a34"))


@spike("Sting Row", "Five venom bulbs with curved barbs and a bead each.", "chitin", "#8a4a1e", "scorpion poison sting")
def _(s):
    b, st, dr = [], [], []
    for y, k in zip(np.linspace(-0.2, 0.2, 5), (0.8, 0.95, 1.1, 0.95, 0.8)):
        c = v3((0, y, 0.06 * k))
        b.append(B(0.008, E(T(c), (0.038 * k, 0.036 * k, 0.05 * k)), TB([(0, y, 0), T(c)], [0.034, 0.022])))
        q = bezier(T(c + v3((0, 0, 0.035 * k))), T(c + v3((0, 0.05 * k, 0.09 * k))), T(c + v3((0, 0.02 * k, 0.15 * k))), T(c + v3((0, -0.045 * k, 0.145 * k))), n=8)
        st.append(TB(q, TP(0.02 * k, 0.0055, 8)))
        dr.append(E(T(v3(q[-1]) + v3((0, -0.004, -0.007))), (0.008, 0.008, 0.011)))
    return J(0.002, B(0.008, *b, rowbase(0.25, 0.05, 0.035)), Z(U(*st), "#2a1410"), Z(U(*dr), "#a8f03a"))


@spike("Grasping Claws", "Small hands reach out along the spine.", "flesh", "#6a5a7a", "hands claws horror grab")
def _(s):
    out = [rowbase(0.24, 0.055, 0.036)]
    for i, y in enumerate((-0.17, 0.0, 0.17)):
        h = 0.13 + 0.03 * (i == 1)
        x = 0.02 * (-1) ** i
        out.append(B(0.01, TB([(0, y, 0), (x, y, h)], [0.025, 0.018]), E((x, y, h + 0.02), (0.028, 0.017, 0.028))))
        out += [finger((x + dx, y, h + 0.036), (dx * 14, 0.15, 1), 0.085, 0.0088, 0.42, "#1a1418") for dx in (-0.02, -0.007, 0.007, 0.02)]
        out.append(finger((x + 0.022, y, h + 0.008), (1.2, -0.1, 0.5), 0.065, 0.0092, 0.35, "#1a1418"))
    return J(0.006, *out)


@spike("Pyramid Stud Field", "Neat grid of punk rock studs on leather.", "metal", "#1c1a1c", "punk studs leather rock")
def _(s):
    st = [Shape(lambda P, x=x, y=y, k=k: (np.maximum(np.abs(P[:, 0] - x), np.abs(P[:, 1] - y)) + (P[:, 2] - 0.02 - 0.05 * k) * 0.42) * 0.8, v3((x - 0.026, y - 0.026, 0.01)), v3((x + 0.026, y + 0.026, 0.02 + 0.05 * k))) for x in (-0.056, 0, 0.056) for y, k in zip(np.linspace(-0.2, 0.2, 8), (1,) * 8)]
    ln = [clip_plane(q, (0, 0, 0.022), (0, 0, 1)) for q in st]
    sm = [K((x, y, 0.022), (x, y, 0.13), 0.0165, 0.0055) for x in (0,) for y in ()]
    return J(0.0, Z(U(*ln), "#c8ccd2"), BX((0, 0, 0.008), (0.092, 0.24, 0.018), round_r=0.01), Z(U(*[BX((sg * 0.084, y, 0.025), (0.003, 0.0085, 0.004)) for sg in (-1, 1) for y in np.linspace(-0.215, 0.215, 15)]), "#d8c8a0"))


@spike("Lava Vent Row", "Cracked chimneys ooze molten rock.", "bone", "#2c2624", "lava volcano hot rock", surf="stone", amp=0.4)
def _(s):
    v, lv = [], []
    for i, (y, h) in enumerate(zip(np.linspace(-0.19, 0.19, 5), (0.1, 0.16, 0.21, 0.15, 0.09))):
        x = 0.015 * (-1) ** i
        v.append(V(K((x, y, 0), (x, y, h), 0.052, 0.024), 0.003, C((x, y, h - 0.015), (x, y, h + 0.1), 0.0165)))
        lv.append(E((x, y, h - 0.002), (0.018, 0.018, 0.014)))
        lv += [TB([(x + dx * 0.016, y + dy * 0.016, h + 0.006), (x + dx * 0.032, y + dy * 0.032, h * 0.7), (x + dx * 0.047, y + dy * 0.047, h * 0.3)], [0.0085, 0.0085, 0.011]) for dx, dy in (((1, 0), (-0.6, 0.8)) if i % 2 else ((-1, 0), (0.6, 0.8), (0.3, -0.95)))]
    return J(0.0, B(0.01, *v, rowbase(0.25, 0.06, 0.036)), Z(U(*lv), "#ff6a14"))


@spike("Crayon Spikes", "Colourful wax sticks sharpened for war.", "flesh", "#e8e0d0", "crayon colour school fun")
def _(s):
    out = []
    for i, (y, c) in enumerate(zip(np.linspace(-0.21, 0.21, 8), ("#e03030", "#f08a20", "#f8d830", "#3ab04a", "#2a8ae0", "#5a3ac0", "#e05aa8", "#6a4020"))):
        a, L = 0.28 * (-1) ** i, 0.15 + 0.04 * ((i * 3) % 4) / 3
        q = U(C((0, 0, 0), (0, 0, L), 0.021, 0.002), K((0, 0, L), (0, 0, L + 0.052), 0.0165, 0.0075))
        w = [(C((0, 0, z), (0, 0, z + 0.009), 0.03), INK) for z in (0.055, L - 0.02)]
        out.append(MV(tint(Z(q, c), *w), (0, y, 0), (0, a, 0)))
    return J(0.0, *out, Z(rowbase(0.25, 0.05, 0.036), "#c8b898"))


@spike("Drill Bit Battery", "Spiral steel bits spinning at the ready.", "metal", "#9aa0a8", "drill tool machine steel")
def _(s):
    d, c = [], []
    for y, L, r in ((-0.19, 0.17, 0.02), (-0.1, 0.22, 0.024), (0.0, 0.27, 0.028), (0.105, 0.22, 0.024), (0.195, 0.17, 0.02)):
        co = K((0, y, 0.05), (0, y, 0.05 + L), r * 0.6, 0.0065)
        fl = [TB([(x, y + yy, z) for x, yy, z in helix(r * 0.72, 0.004, 0.06, 0.045 + L, 3.2, 34, ph)], TP(0.0095, 0.0052, 34)) for ph in (0, PI)]
        d += [co, *fl]
        c.append(U(C((0, y, 0), (0, y, 0.065), r * 1.35, 0.004), *[C((dx * r * 1.3, y + dy * r * 1.3, 0.036), (dx * r * 1.62, y + dy * r * 1.62, 0.036), 0.0075) for dx, dy, _ in RG(3, 1.0)]))
    return J(0.0, U(*d), Z(U(*c, BX((0, 0, 0.0), (0.055, 0.25, 0.024), round_r=0.008)), "#d8a02a"))


@spike("Chess Army", "King, queen and pawns stand guard on the spine.", "bone", "#f0e6cc", "chess game king strategy")
def _(s):
    def pc(kind):
        pr = {"p": [(0, 0), (0.026, 0), (0.026, 0.012), (0.012, 0.026), (0.01, 0.07), (0.018, 0.076), (0, 0.078)], "k": [(0, 0), (0.032, 0), (0.032, 0.014), (0.015, 0.034), (0.0125, 0.12), (0.025, 0.13), (0.02, 0.145), (0.027, 0.185), (0, 0.19)], "r": [(0, 0), (0.03, 0), (0.03, 0.014), (0.0165, 0.03), (0.0165, 0.1), (0.026, 0.11), (0.026, 0.14), (0, 0.14)]}[kind]
        b = lathe(pr)
        if kind == "p":
            return U(b, S((0, 0, 0.094), 0.019))
        if kind == "k":
            return U(b, BX((0, 0, 0.212), (0.0055, 0.0055, 0.026), round_r=0.002), BX((0, 0, 0.216), (0.0055, 0.018, 0.0055), round_r=0.002))
        return V(b, 0.001, C((0, 0, 0.128), (0, 0, 0.2), 0.016), *[BX((x, y, 0.138), (0.006, 0.006, 0.01), (0, 0, math.atan2(y, x))) for x, y, _ in RG(4, 0.022)])
    w, k = [], []
    for i, (y, t) in enumerate(((-0.21, "r"), (-0.14, "p"), (-0.07, "k"), (0.0, "p"), (0.07, "k"), (0.14, "p"), (0.21, "r"))):
        (k if i % 2 else w).append(TR(pc(t), (0, y, 0.014)))
    bd = BX((0, 0, 0.0), (0.045, 0.255, 0.018), round_r=0.005)
    ck = [(BX((0.0225 * sg, y + (0.036 if sg > 0 else 0), 0.0), (0.0225, 0.018, 0.05)), "#3a2418") for sg in (-1, 1) for y in np.linspace(-0.252, 0.18, 7)]
    return J(0.0, Z(U(*w), "#f4ecd8"), Z(U(*k), "#2a201c"), tint(Z(bd, "#e0cca0"), *ck))


@spike("Anchor Chain Ridge", "Rusty anchors hooked nose-down along the back.", "metal", "#5a5a62", "anchor ship sea iron")
def _(s):
    def an(k):
        return TR(U(C((0, 0, -0.02), (0, 0, 0.2), 0.0125, 0.002), TB([(0, -0.075, 0.13), (0, -0.05, 0.18), (0, 0, 0.205), (0, 0.05, 0.18), (0, 0.075, 0.13)], [0.0085, 0.013, 0.0155, 0.013, 0.0085]), *[K((0, sg * 0.07, 0.135), (0, sg * 0.092, 0.17), 0.018, 0.0055) for sg in (-1, 1)], C((0, -0.05, 0.055), (0, 0.05, 0.055), 0.009, 0.003)), scale=k)
    a = [TR(an(k), (0, y, 0)) for y, k in ((-0.17, 0.85), (0.0, 1.15), (0.17, 0.85))]
    ch = chain([(0.045, y, 0.034 + 0.012 * math.sin(y * 30)) for y in np.linspace(-0.23, 0.23, 15)], 0.013, 0.0055)
    rs = [(E((0, y, 0.17), (0.05, 0.1, 0.036)), "#8a4a2a") for y in (-0.17, 0.17)]
    return J(0.0, tint(U(*a), *rs), Z(ch, "#8a8f98"), Z(rowbase(0.25, 0.06, 0.036), "#4a4a52"))


@spike("Candy Corn Row", "Tri-coloured sugar cones, stale but sharp.", "slime", "#f88a1a", "candy sweet halloween")
def _(s):
    c = U(*[Shape(lambda P, y=y, x=x, h=h: 0.8 * (np.sqrt((P[:, 0] - x) ** 2 * 1.4 + (P[:, 1] - y) ** 2) - np.interp(P[:, 2], [0, 0.015, h * 0.5, h * 0.92, h], [0.026, 0.034, 0.022, 0.0095, 0.003])), v3((x - 0.036, y - 0.036, 0)), v3((x + 0.036, y + 0.036, h))) for y, x, h in ((-0.2, 0, 0.12), (-0.12, 0.022, 0.15), (-0.045, -0.018, 0.18), (0.035, 0.018, 0.18), (0.115, -0.02, 0.15), (0.2, 0, 0.12))])
    b = [(BX((0, 0, 0.0), (0.2, 0.3, 0.052)), "#f8d02a"), (BX((0, 0, 0.18), (0.2, 0.3, 0.062)), "#faf6ec"), (BX((0, 0, 0.085), (0.2, 0.3, 0.034)), "#f8841a")]
    return J(0.0, (c, [b[0], b[1], b[2]]), Z(rowbase(0.25, 0.05, 0.03), "#5a3a26"))


@spike("Radio Tower Spikes", "Lattice masts with blinking red beacons.", "metal", "#b83a2a", "radio tower antenna signal")
def _(s):
    t, l_ = [], []
    for y, h in ((-0.17, 0.2), (0.0, 0.32), (0.17, 0.24)):
        w = 0.036
        cs = [(sx * w, sy * w) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        t += [TB([(a, y + b, 0), (a * 0.12, y + b * 0.12, h)], [0.0062, 0.005]) for a, b in cs]
        lv = np.linspace(0, 0.85, 6)
        for u, v_ in zip(lv, lv[1:]):
            for k in range(4):
                p, q = cs[k], cs[(k + 1) % 4]
                f, g = 1 - 0.88 * u, 1 - 0.88 * v_
                t.append(TB([(p[0] * f, y + p[1] * f, h * u), (q[0] * g, y + q[1] * g, h * v_)], [0.0044, 0.0044]))
        t.append(C((0, y, h - 0.01), (0, y, h + 0.036), 0.0055))
        l_.append(S((0, y, h + 0.042), 0.0125))
    wt = [(BX((0, 0, z), (0.2, 0.3, 0.02)), "#f0f0ec") for z in (0.05, 0.13, 0.21, 0.29)]
    return J(0.0, tint(Z(U(*t), "#c83a2a"), *wt), Z(U(*l_), "#ff2a2a"), Z(BX((0, 0, 0), (0.055, 0.23, 0.016), round_r=0.005), "#6a6a6e"))


@spike("Cocktail Parasols", "Cheerful paper umbrellas on needle sticks.", "flesh", "#f8d86a", "umbrella party tropical cute")
def _(s):
    st, out = [rowbase(0.22, 0.045, 0.03)], []
    for i, (x, y, h, c) in enumerate(((0.02, -0.18, 0.14, "#f05a7a"), (-0.025, -0.07, 0.2, "#3ab8d0"), (0.025, 0.05, 0.22, "#f8a02a"), (-0.015, 0.17, 0.15, "#7ac04a"))):
        a = (0.2 * (-1) ** i, 0.25 * (-1) ** (i // 2), 0)
        cn = displace(lathe([(0, 0.03), (0.006, 0.03), (0.075, -0.015), (0.072, -0.025), (0, 0.016)]), 0.003, lambda P: np.sin(np.arctan2(P[:, 1], P[:, 0]) * 8))
        w = Shape(lambda P: np.where(np.floor((np.arctan2(P[:, 1], P[:, 0]) + 2 * PI) / (PI / 4)) % 2 == 0, -1.0, 1.0), v3((-0.08, -0.08, -0.04)), v3((0.08, 0.08, 0.04)))
        out.append(MV(tint(Z(cn, c), (w, "#fdf6e4")), (x, y, h), a))
        d = TR(K((0, 0, -h - 0.01), (0, 0, 0.055), 0.0068, 0.0045), (x, y, h), a)
        st.append(d)
    return J(0.0, *out, Z(U(*st), "#c8a06a"))


@spike("Snail Shell Colony", "Pointed spiral shells crowd the back.", "bone", "#c89a6a", "snail shell spiral sea")
def _(s):
    sh = []
    for i, (x, y) in enumerate(((0.03, -0.18), (-0.045, -0.12), (0.035, -0.045), (-0.03, 0.03), (0.045, 0.1), (-0.035, 0.16), (0.02, 0.21))):
        k = 0.75 + 0.35 * ((i * 5) % 4) / 3
        q = helix(0.026, 0.002, 0.012, 0.14, 5, 46, i)
        sh.append(TR(TB(q, TP(0.021, 0.0055, 46)), (x, y, 0.0), (y * -1.2, x * 7, 0), k))
    st = [(Shape(lambda P: -np.sin(P[:, 2] * 200 + P[:, 1] * 60) - 0.45, v3((-0.2, -0.3, 0.03)), v3((0.2, 0.3, 0.2))), "#7a3a24")]
    return J(0.004, tint(Z(U(*sh), "#e0bc8a"), *st), Z(rowbase(0.26, 0.085, 0.036), "#6a7a6a"))


@spike("Ice Lolly Row", "Dripping frozen treats bitten at the corners.", "slime", "#f8f0dc", "popsicle ice sweet summer")
def _(s):
    st, out = [rowbase(0.24, 0.045, 0.03)], []
    for y, h, c in ((-0.18, 0.13, "#f04a5a"), (-0.06, 0.17, "#f8a83a"), (0.06, 0.17, "#8a4ad0"), (0.18, 0.13, "#3ac0a0")):
        b = BX((0, y, h), (0.017, 0.038, 0.06), round_r=0.016)
        g = [BX((sg * 0.02, y + d, h), (0.006, 0.0062, 0.036), round_r=0.003) for sg in (-1, 1) for d in (-0.013, 0.013)]
        bt = [S((0, y + 0.04, h + 0.055), 0.021)] if h > 0.15 else []
        dr = [TB([(0.008, y - 0.022, h - 0.05), (0.009, y - 0.022, h - 0.08)], [0.0085, 0.0075])]
        out.append(Z(U(V(b, 0.003, *g, *bt), *dr), c))
        st.append(BX((0, y, h * 0.4), (0.0055, 0.0115, h * 0.45), round_r=0.004))
    return J(0.0, *out, Z(U(*st), "#e0c08a"))


@spike("Picket Skulls", "Weathered fence with a skull on every other post.", "bone", "#8a7a68", "fence skull swamp warning", surf="bark")
def _(s):
    p = [sail([(y - 0.0225, 0.0), (y - 0.0225, h - 0.028), (y, h), (y + 0.0225, h - 0.028), (y + 0.0225, 0.0)], 0.019) for y, h in zip(np.linspace(-0.21, 0.21, 7), (0.17, 0.2, 0.165, 0.21, 0.17, 0.19, 0.165))]
    r = [BX((0.013, 0, z), (0.0085, 0.245, 0.0125), (0.03, 0, 0), 0.003) for z in (0.055, 0.12)]
    sk = [skull((0, y, h + 0.0), (0, 0, PI / 2 + a), 0.72) for y, h, a in ((-0.14, 0.215, 0.3), (0.0, 0.225, -0.2), (0.14, 0.205, 0.15))]
    return J(0.002, U(*p, *r, rowbase(0.24, 0.045, 0.03)), *sk)


@spike("Heron Beak Spikes", "Hungry chicks poke open beaks from the ridge.", "flesh", "#8a96a8", "bird chick beak funny", surf="fur")
def _(s):
    bd, bk, ey, th = [rowbase(0.24, 0.06, 0.036)], [], [], []
    for i, y in enumerate(np.linspace(-0.17, 0.17, 4)):
        x, h = 0.025 * (-1) ** i, 0.12 + 0.035 * (i in (1, 2))
        bd += [TB([(x * 0.4, y, 0), (x, y, h)], [0.025, 0.018]), S((x, y, h + 0.016), 0.029)]
        for sg in (-1, 1):
            bk.append(K((x, y + sg * 0.006, h + 0.03), (x, y + sg * 0.036, h + 0.125), 0.0145, 0.0048))
        th.append(E((x, y, h + 0.05), (0.0095, 0.013, 0.022)))
        ey += [S((x + sg * 0.027, y, h + 0.02), 0.0078) for sg in (-1, 1)]
    return J(0.003, B(0.008, *bd), Z(U(*bk), "#f0a82a"), Z(U(*th), "#e04a4a"), Z(U(*ey), INK))


@spike("Broken Sword Graveyard", "Snapped blades of everyone who tried.", "metal", "#9aa2ac", "sword battle knight broken")
def _(s):
    bl, gd, gp = [], [], []
    rng = np.random.default_rng(s)
    for i, (x, y) in enumerate(((0.035, -0.18), (-0.035, -0.1), (0.02, -0.01), (-0.045, 0.08), (0.035, 0.16))):
        a = (rng.uniform(-0.25, 0.25), x * 6, rng.uniform(-0.6, 0.6))
        T_ = lambda q, x=x, y=y, a=a: TR(q, (x, y, 0), a)  # noqa: E731
        if i % 2 == 0:
            bl.append(T_(sail([(-0.018, -0.01), (-0.018, 0.13), (0, 0.15), (0.018, 0.13), (0.018, -0.01)], 0.0125)))
            gd.append(T_(BX((0, 0, 0.145), (0.0095, 0.05, 0.0085), round_r=0.004)))
            gp.append(T_(U(C((0, 0, 0.15), (0, 0, 0.215), 0.0095, 0.002))))
            gd.append(T_(S((0, 0, 0.224), 0.0155)))
        else:
            h = 0.18 + 0.03 * i / 3
            bl.append(T_(sail([(-0.02, -0.01), (-0.02, h * 0.8), (-0.004, h * 0.92), (0.002, h * 0.8), (0.013, h), (0.02, h * 0.86), (0.02, -0.01)], 0.0125)))
    return J(0.0, U(*bl), Z(U(*gd), BRASS), Z(U(*gp), LEATHER), Z(displace(rowbase(0.25, 0.085, 0.04), 0.006, wave_noise(s, 26, 2, 8)), "#5a4a3a"))


@spike("Coral Finger Ridge", "Bright branching coral with a hidden shrimp.", "bone", "#f05a6a", "coral reef sea bright", surf="warty", amp=0.4)
def _(s):
    rng = np.random.default_rng(s)
    out = [rowbase(0.25, 0.06, 0.036)]
    for i, y in enumerate(np.linspace(-0.2, 0.2, 7)):
        x, h = 0.03 * (-1) ** i, 0.1 + 0.05 * (1 - abs(y) / 0.2)
        a = v3((x * 0.5, y, 0))
        b = v3((x, y + rng.uniform(-0.015, 0.015), h))
        out.append(TB([T(a), T(b)], [0.02, 0.0165]))
        for k in range(3):
            q = k * 2.1 + i
            e = b + v3((0.036 * math.cos(q), 0.036 * math.sin(q), 0.045 + 0.02 * (k % 2)))
            out.append(TB([T(b), T(e)], [0.0155, 0.0125]))
    sh = J(0.0, Z(TB([(0.06, -0.03, 0.05), (0.075, 0.0, 0.066), (0.066, 0.03, 0.055), (0.055, 0.045, 0.04)], [0.0095, 0.0115, 0.01, 0.0065]), "#fff2e0"), Z(U(TB([(0.062, -0.034, 0.055), (0.09, -0.07, 0.07)], [0.0048, 0.0042]), TB([(0.06, -0.034, 0.052), (0.07, -0.08, 0.06)], [0.0048, 0.0042])), "#e03a3a"))
    return J(0.0, B(0.01, *out), sh)


@spike("Screw Forest", "Wood screws driven the wrong way out.", "metal", "#b0a890", "screw tool metal workshop")
def _(s):
    sc = []
    for i, (x, y) in enumerate([(x + (0.022 if j % 2 else -0.022), y) for j, y in enumerate(np.linspace(-0.21, 0.21, 9)) for x in (-0.036, 0.036)]):
        h = 0.11 + 0.05 * (1 - abs(y) / 0.25) + 0.012 * (i % 3)
        c = K((0, 0, 0), (0, 0, h), 0.0125, 0.0055)
        t = TB(helix(0.0125, 0.005, 0.015, h * 0.96, 6, 44), TP(0.0062, 0.0045, 44))
        sc.append(TR(U(c, t), (x, y, 0.01), (y * -0.9, x * 5, 0)))
    return J(0.0, U(*sc), Z(BX((0, 0, 0.0), (0.085, 0.25, 0.022), round_r=0.006), WOOD), Z(U(*[BX((x, 0, 0.0215), (0.0022, 0.24, 0.0028)) for x in (-0.05, 0.01, 0.055)]), "#4a3020"))


@spike("Torch Procession", "Burning stakes light the way along the spine.", "bone", "#5a3a26", "torch fire ritual night")
def _(s):
    p, f = [rowbase(0.24, 0.045, 0.032)], []
    for i, (y, h) in enumerate(zip(np.linspace(-0.2, 0.2, 5), (0.12, 0.16, 0.19, 0.16, 0.12))):
        a = 0.18 * (-1) ** i
        x = math.sin(a) * h
        p += [TB([(0, y, 0), (x, y, h)], [0.0125, 0.015]), TR(TO((0, 0, 0), 0.0165, 0.007), (x, y, h - 0.006)), TR(TO((0, 0, 0), 0.0165, 0.007), (x, y, h - 0.022))]
        f.append(flame((x, y, h), 0.1, 0.021, 0.12 * (-1) ** i))
    return J(0.0, U(*p), Z(U(*f), FIRE))


@spike("Hydrothermal Tubes", "Giant tube worms with plush red plumes.", "bone", "#e8e4d8", "tubeworm deepsea vent")
def _(s):
    t, r_ = [rowbase(0.24, 0.07, 0.036)], []
    for i, (x, y) in enumerate(scatter(s + 3, 12, 0.055, 0.21, 0.044)):
        h = 0.1 + 0.05 * ((i * 7) % 5) / 4 + 0.045 * (1 - abs(y) / 0.22)
        q = [(x, y, 0), (x * 1.3, y, h * 0.5), (x * 1.9, y * 1.05, h)]
        t.append(TB(q, [0.0135, 0.0135, 0.0155]))
        c = v3(q[-1])
        r_ += [K(T(c), T(c + v3((dx * 0.014, dy * 0.014, 0.04))), 0.0085, 0.0062) for dx, dy, _ in RG(5, 1.0)] + [K(T(c), T(c + v3((0, 0, 0.052))), 0.01, 0.0065)]
    return J(0.0, Z(U(*t[1:]), "#efeade"), Z(t[0], "#4a4642"), Z(U(*r_), "#d01c2a"))
