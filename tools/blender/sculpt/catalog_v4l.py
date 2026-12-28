"""v0.5 catalog, part l: 29 wings (the last three from myth) and 24 fins."""
from forms2 import *  # noqa: F401,F403
from forms2 import B, PI, math, np


def bird(n1=7, n2=6, L1=0.42, L2=0.56, w=0.058, bone_=((0, 0, 0), (0.3, -0.01, 0.2), (0.62, 0, 0.2)), a2=(2.5, 1.35), cv=8, lc=0.2):
    """Generic feathered wing: (flight feathers, coverts, arm)."""
    e = bone_[-1]
    pr = [feather((0.07 + (e[0] - 0.1) * i / n1, 0.1 + 0.08 * i / n1), PI - 0.12 - 0.42 * i / n1, L1 + 0.07 * i / n1, w, 0.021, y=0.008 * (i % 2)) for i in range(n1)]
    pr += [feather((e[0] - 0.01, e[2] - 0.02), float(a), L2 - 0.02 * abs(k - n2 / 2), w, 0.021, y=0.008 * (k % 2)) for k, a in enumerate(np.linspace(*a2, n2))]
    cs = [feather((0.05 + (e[0] - 0.05) * i / cv, e[2] * 0.85), PI - 0.2 - 0.6 * i / cv, lc, w * 0.9, 0.024, y=-0.021) for i in range(cv)]
    return U(*pr), U(*cs), TB(list(bone_), [0.075, 0.058, 0.036])


def panel(o, t=0.022, r=0.006):
    return SL(SO(o, 3), t, r)


@wingp("Hummingbird Blur Wing", "Slim jewel-green blade with a ruby shoulder.", "flesh", "#1e9a6a", "hummingbird tiny fast feather jewel", size=0.8)
def _(s):
    f, c, a = bird(5, 7, 0.2, 0.62, 0.042, ((0, 0, 0), (0.16, -0.01, 0.1), (0.3, 0, 0.12)), (1.9, 1.05), 5, 0.13)
    return J(0.0, Z(f, "#3a4a6a"), Z(c, "#1e9a6a"), Z(B(0.01, a, S((0.05, -0.02, 0.04), 0.07)), "#d8204a"))


@wingp("Flamingo Wing", "Coral pink coverts over jet-black flight feathers.", "flesh", "#f0808a", "flamingo pink bird tropical", size=1.2)
def _(s):
    f, c, a = bird(8, 6, 0.36, 0.5)
    m = U(*[feather((0.08 + 0.075 * i, 0.12), PI - 0.15 - 0.08 * i, 0.3, 0.05, 0.022, y=-0.012) for i in range(8)])
    return J(0.0, Z(f, "#1c1a1e"), Z(m, "#f8b0b0"), B(0.012, c, a))


@wingp("Penguin Paddle Wing", "Stiff waterproof flipper, black over white.", "slime", "#1e2430", "penguin flipper swim ice", size=0.8)
def _(s):
    o = SO([(-0.02, 0.09), (0.2, 0.13), (0.55, 0.02), (0.85, -0.22), (0.83, -0.27), (0.5, -0.17), (0.2, -0.09), (-0.02, -0.09)], 4)
    f = poly2(o)
    b = Shape(lambda P: np.maximum(np.abs(P[:, 1]) - 0.012 - 0.036 * np.clip(-f(P[:, 0], P[:, 2]) * 9, 0, 1), f(P[:, 0], P[:, 2])) * 0.7, v3((-0.05, -0.06, -0.3)), v3((0.9, 0.06, 0.16)))
    return tint(B(0.02, b, E((0.01, 0, 0), (0.07, 0.06, 0.1))), (Shape(lambda P: P[:, 1] + 0.012 + 0.0 * P[:, 0], v3((0.09, -0.08, -0.3)), v3((0.9, 0.0, 0.16))), "#f0f2f4"))


@wingp("Pterosaur Wing", "One endless finger stretches a leathery sail.", "scales", "#a86a3a", "pterosaur dinosaur prehistoric membrane", surf="skin", size=1.3)
def _(s):
    o = SO([(0, 0.05), (0.22, 0.22), (0.45, 0.24), (1.25, -0.12), (0.8, -0.06), (0.45, -0.18), (0.1, -0.38), (0, -0.25)], 4)
    m = displace(SL(o, 0.016, 0.004), 0.004, lambda P: np.sin(np.arctan2(P[:, 2] - 0.3, P[:, 0] - 0.2) * 40))
    bn = B(0.008, TB([(0, 0, 0), (0.22, 0, 0.23), (0.45, 0, 0.25)], [0.055, 0.042, 0.042]), TB([(0.45, 0, 0.25), (0.75, 0, 0.18), (1.02, 0, 0.04), (1.25, 0, -0.12)], [0.036, 0.028, 0.02, 0.009]))
    cl = Z(U(*[cone((0.45, -0.02, 0.27), (x, -0.3, 1), 0.11, 0.015, 0.005) for x in (-0.5, 0.0, 0.5)]), "#2a2420")
    st = [(TB([(0.3 + 0.2 * i, 0, 0.3), (0.2 + 0.2 * i, 0, -0.4)], [0.026, 0.045]), "#5a2a1a") for i in range(4)]
    return J(0.0, tint(m, *st), Z(bn, "#7a4a2a"), cl)


@wingp("Flying Squirrel Patagium", "Furry skin flap ending in a little paw.", "flesh", "#8a7a6a", "squirrel glide fur flap", surf="fur", size=0.8)
def _(s):
    o = SO([(0, 0.12), (0.5, 0.2), (0.62, 0.1), (0.5, -0.12), (0.3, -0.4), (0, -0.5)], 4)
    b = B(0.02, SL(o, 0.045, 0.02), TB([(0, 0, 0.1), (0.3, 0, 0.19), (0.62, 0, 0.18)], [0.07, 0.05, 0.04]), E((0.66, -0.01, 0.18), (0.05, 0.04, 0.045)))
    ed = (Shape(lambda P: -poly2(o)(P[:, 0], P[:, 2]) - 0.03, v3((0.1, -0.05, -0.55)), v3((0.7, 0.05, 0.1))), "#f0e8dc")
    return J(0.0, tint(b, ed), Z(U(*[cone((0.69, -0.01, 0.18 + 0.024 * k), (1, 0, 0.5 * k), 0.05, 0.0105, 0.005) for k in (-1, 0, 1)]), "#3a2a24"))


@wingp("Cicada Veined Wing", "Amber glass panes framed by thick green veins.", "chitin", "#d8b060", "cicada insect vein glass amber", size=1.1)
def _(s):
    o = SO([(0, 0.05), (0.4, 0.22), (0.9, 0.2), (1.1, 0.02), (0.8, -0.14), (0.35, -0.13), (0, -0.05)], 4)
    o2 = SO([(0, -0.03), (0.3, -0.14), (0.55, -0.32), (0.4, -0.45), (0.15, -0.3)], 4)
    f = [SL(o, 0.012, 0.003), TR(SL(o2, 0.012, 0.003), (0, 0.012, 0))]
    vn = [loop([(x, 0, z) for x, z in o], 0.0125), loop([(x, 0.012, z) for x, z in o2], 0.0105)]
    vn += [TB([(0, 0, 0.02), (0.4, 0, a), (0.85, 0, b)], [0.014, 0.0095, 0.0075]) for a, b in ((0.14, 0.16), (0.06, 0.08), (0.0, 0.0), (-0.06, -0.08))]
    vn += [TB([(x, 0, z), (x + 0.04, 0, z - 0.09)], [0.0075, 0.0075]) for x, z in ((0.4, 0.21), (0.55, 0.13), (0.7, 0.2), (0.5, 0.05), (0.75, 0.07), (0.65, -0.01), (0.88, 0.14))]
    vn += [TB([(0, 0.012, -0.03), (0.3, 0.012, -0.2), (x, 0.012, z)], [0.0095, 0.0085, 0.0075]) for x, z in ((0.5, -0.32), (0.4, -0.42), (0.24, -0.36))]
    return J(0.0, U(*f), Z(U(*vn, E((0, 0, 0), (0.05, 0.045, 0.07))), "#3a6a2a"))


@wingp("Mosquito Hum Wing", "Narrow smoky wing with fringed scales.", "chitin", "#8a8a98", "mosquito fly insect thin", size=0.8)
def _(s):
    o = SO([(0, 0.02), (0.3, 0.09), (0.8, 0.09), (0.95, 0.0), (0.75, -0.09), (0.3, -0.08), (0, -0.02)], 4)
    v = [loop([(x, 0, z) for x, z in o], 0.0095)] + [TB([(0, 0, 0), (0.4, 0, 0.6 * z), (0.86, 0, z)], [0.0105, 0.0075, 0.0062]) for z in (0.05, 0.0, -0.045)]
    fr = [K((x, 0, z), (x + 0.02, 0, z - 0.045), 0.0062, 0.0036) for x, z in ((a, -0.088 + 0.09 * max(a - 0.75, 0) / 0.2) for a in np.linspace(0.28, 0.92, 22))]
    return J(0.0, SL(o, 0.012, 0.003), Z(U(*v, *fr, S((0, 0, 0), 0.036)), "#2a2430"))


@wingp("Luna Moth Wing", "Pale green silk trailing a long twisted tail.", "flesh", "#b0e0a0", "luna moth green night silk", size=1.1)
def _(s):
    u = SO([(0, 0.05), (0.3, 0.3), (0.75, 0.38), (0.68, 0.18), (0.6, 0.02), (0.25, -0.03)], 4)
    l_ = SO([(0, -0.02), (0.3, 0.0), (0.42, -0.14), (0.3, -0.32), (0.34, -0.6), (0.44, -0.8), (0.33, -0.82), (0.22, -0.6), (0.18, -0.34), (0.03, -0.22)], 4)
    b = tint(U(SL(u, 0.02, 0.006), TR(SL(l_, 0.02, 0.006), (0, 0.014, 0))), *[(C((x, -0.05, z), (x, 0.05, z), r), c) for x, z, r, c in ((0.43, 0.19, 0.045, "#c84a8a"), (0.43, 0.19, 0.03, "#f8f0c0"), (0.24, -0.14, 0.036, "#c84a8a"), (0.24, -0.14, 0.022, "#f8f0c0"))])
    return J(0.0, b, Z(TB([(0, 0, 0.04), (0.3, 0, 0.295), (0.75, 0, 0.38)], [0.03, 0.019, 0.009]), "#8a2a4a"), Z(displace(E((0, 0, 0), (0.06, 0.055, 0.1)), 0.006, wave_noise(s, 60, 2, 8)), "#f8f8f0"))


@wingp("Earwig Fan Wing", "Origami fan that folds into a tiny case.", "chitin", "#d8a88a", "insect fan fold origami", size=0.9)
def _(s):
    c = (0.12, 0.05)
    a = np.linspace(1.35, -2.1, 25)
    p = [c] + [(c[0] + 0.62 * math.cos(t) * (1 - 0.05 * (i % 2)), c[1] + 0.5 * math.sin(t) * (1 - 0.05 * (i % 2))) for i, t in enumerate(a)]
    f = warp(SL(p, 0.014, 0.003), lambda P: np.stack([P[:, 0], P[:, 1] - 0.012 * np.sin(np.arctan2(P[:, 2] - c[1], P[:, 0] - c[0]) * 22), P[:, 2]], 1), 0.016)
    r = Z(U(*[TB([(c[0], -0.012, c[1]), (c[0] + 0.36 * math.cos(t), -0.014, c[1] + 0.29 * math.sin(t))], [0.0125, 0.0068]) for t in a[1::3]]), "#6a3a24")
    return J(0.0, f, r, Z(B(0.012, E((0.09, 0, 0.05), (0.12, 0.04, 0.07)), S((0, 0, 0), 0.055)), "#4a2418"))


@wingp("Fairy Dew Wing", "Teardrop petals of light rimmed with dewdrops.", "slime", "#c8a8f8", "fairy magic light dew sparkle", size=0.9)
def _(s):
    out, rm, dr = [], [], []
    for a, L, w in ((0.75, 0.75, 0.15), (0.1, 0.6, 0.12), (-0.65, 0.5, 0.1)):
        o = SO([(0, 0), (w * 0.8, L * 0.45), (w, L * 0.72), (0, L), (-w, L * 0.72), (-w * 0.8, L * 0.45)], 4)
        q = lambda x, z: (x * math.sin(a) + z * math.cos(a), -x * math.cos(a) + z * math.sin(a))  # noqa: E731,B023
        p = [q(x, z) for x, z in o]
        out.append(SL(p, 0.014, 0.004))
        rm += [loop([(x, 0, z) for x, z in p], 0.0085), TB([(0, 0, 0), (*q(0.0, L * 0.5)[:1], 0, q(0, L * 0.5)[1]), (q(0, L * 0.9)[0], 0, q(0, L * 0.9)[1])], [0.0105, 0.0085, 0.0055])]
        dr += [S((x, -0.01, z), 0.0165) for x, z in p[len(p) // 4: 3 * len(p) // 4: 5]]
    return J(0.0, U(*out), Z(U(*rm, S((0, 0, 0), 0.05)), "#f8e8ff"), Z(U(*dr), "#7af0ff"))


@wingp("Autumn Maple Leaf Wing", "One great red leaf with curling points.", "flesh", "#d84a1e", "maple leaf autumn forest tree", size=1.0)
def _(s):
    h = [(0, 0.03), (0.22, 0.09), (0.18, 0.3), (0.3, 0.24), (0.42, 0.48), (0.54, 0.27), (0.68, 0.35), (0.66, 0.17), (1.0, 0.04), (0.7, -0.08), (0.75, -0.24), (0.55, -0.18), (0.42, -0.42), (0.3, -0.17), (0.17, -0.24), (0.22, -0.02), (0, -0.03)]
    b = warp(SL(SO(h, 1), 0.024, 0.006), lambda P: np.stack([P[:, 0], P[:, 1] + 0.12 * P[:, 2] ** 2 - 0.05 * P[:, 0] ** 2, P[:, 2]], 1), 0.07)
    v = [TB([(0, 0, 0), (0.24, 0.0, 0.03), (x * 0.6 + 0.1, 0.03 * x, z * 0.6), (x, 0.05 * x * x - 0.12 * z * z, z)], [0.022, 0.0165, 0.0115, 0.006]) for x, z in ((0.93, 0.03), (0.42, 0.42), (0.42, -0.37), (0.63, 0.31), (0.69, -0.2))]
    return J(0.0, tint(b, (Shape(lambda P: 0.42 - P[:, 0] + 0.05 * np.sin(P[:, 2] * 24), v3((-0.1, -0.2, -0.5)), v3((0.42, 0.2, 0.5))), "#f0962a")), Z(U(*v), "#8a2a14"))


@wingp("Fern Frond Wing", "Arching fronds laced with curled fiddleheads.", "flesh", "#3a8a3a", "fern frond plant jungle leaf", size=1.0)
def _(s):
    st, lf = [], []
    for L, a, k in ((0.95, 0.42, 1.0), (0.8, -0.05, 0.85), (0.6, -0.55, 0.7)):
        e = (L * math.cos(a), L * math.sin(a))
        m = curve((0, 0, 0), (0.3 * L, 0, e[1] * 0.7 + 0.12), (0.7 * L, 0, e[1] + 0.06), (e[0], 0, e[1] - 0.12), n=16)
        st.append(TB(m, TP(0.022, 0.007, 16)))
        for i in range(2, 15):
            d = v3(m[i + 1]) - v3(m[i - 1])
            t = math.atan2(d[2], d[0])
            for sg in (-1, 1):
                q = 0.17 * k * math.sin(PI * (i / 17) ** 0.7) + 0.02
                g = t + sg * 1.15
                lf.append(TR(E((0, 0, q / 2), (0.021 * k, 0.0095, q / 2)), m[i], (0, PI / 2 - g, 0)))
    return J(0.0, Z(U(*st, S((0, 0, 0), 0.045)), "#7a5a2a"), U(*lf))


@wingp("Coral Fan Wing", "Lacy branching sea coral in the shape of a wing.", "bone", "#e85a7a", "coral reef sea lace branch", surf="warty", amp=0.5, size=1.0)
def _(s):
    rng, out = np.random.default_rng(4), []

    def grow_(p, a, L, r, d):
        q = (p[0] + L * math.cos(a), p[1] + L * math.sin(a))
        out.append(K((p[0], 0, p[1]), (q[0], 0.02 * rng.uniform(-1, 1), q[1]), r, r * 0.8))
        if d:
            for sg in (-1, 1):
                grow_(q, a + sg * rng.uniform(0.25, 0.5), L * rng.uniform(0.78, 0.92), max(r * 0.74, 0.0095), d - 1)
    for a in (0.75, 0.2, -0.35):
        grow_((0, 0), a, 0.26, 0.04, 5)
    return U(S((0, 0, 0), 0.06), *out)


@wingp("Peacock Butterfly Eye Wing", "Two huge staring eyes glare from crimson scales.", "flesh", "#a82a24", "butterfly eye peacock red scare", size=1.0)
def _(s):
    u = SO([(0, 0.04), (0.35, 0.34), (0.75, 0.42), (0.82, 0.3), (0.74, 0.12), (0.7, 0.0), (0.3, -0.02)], 4)
    l_ = SO([(0, 0.0), (0.35, -0.01), (0.6, -0.12), (0.62, -0.3), (0.42, -0.42), (0.18, -0.36), (0.02, -0.16)], 4)
    e = [(C((x, -0.05, z), (x, 0.05, z), r), c) for x, z, k in ((0.6, 0.24, 1.0), (0.42, -0.22, 1.05)) for r, c in ((0.115 * k, "#1a1418"), (0.095 * k, "#e8c860"), (0.07 * k, "#2a5ac0"), (0.036 * k, "#0e0c14"))] + [(C((x, -0.05, z), (x, 0.05, z), 0.014), "#ffffff") for x, z in ((0.585, 0.265), (0.405, -0.195))]
    ed = lambda o: (Shape(lambda P, o=poly2(o): np.maximum(-o(P[:, 0], P[:, 2]) - 0.03, o(P[:, 0], P[:, 2]) - 0.004), v3((0.1, -0.05, -0.5)), v3((0.9, 0.05, 0.5))), "#4a3a34")  # noqa: E731
    a, b = tint(SL(u, 0.021, 0.006), ed(u), *e), tint(TR(SL(l_, 0.021, 0.006), (0, 0.014, 0)), ed(l_), *e)
    return J(0.0, a, b, Z(displace(E((0, 0, 0), (0.05, 0.05, 0.1)), 0.006, wave_noise(s, 60, 2, 8)), "#3a2420"))


@wingp("Windmill Sail Wing", "Lattice mill sail with patched canvas.", "bone", "#8a6238", "windmill sail lattice wood farm", size=1.1)
def _(s):
    fr = [BX((0.52, 0, 0), (0.54, 0.02, 0.022), round_r=0.004)] + [BX((0.3 + 0.115 * i, 0, 0.0), (0.0105, 0.0125, 0.2), round_r=0.003) for i in range(7)] + [BX((0.64, 0, z), (0.36, 0.0125, 0.0105), round_r=0.003) for z in (-0.2, -0.1, 0.1, 0.2)]
    cv = displace(BX((0.64, 0.021, 0.0), (0.35, 0.012, 0.19), round_r=0.004), 0.0015, lambda P: np.sin(P[:, 0] * 27) + np.sin(P[:, 2] * 40))
    cv = V(cv, 0.003, TR(SL([(-0.05, 0.03), (0.03, 0.06), (0.05, -0.03), (-0.02, -0.06)], 0.1), (0.82, 0.02, 0.1)))
    return J(0.0, U(*fr, C((0, -0.045, 0), (0, 0.045, 0), 0.075, 0.012)), tint(Z(cv, "#f0e6cc"), (BX((0.5, 0.02, -0.1), (0.075, 0.04, 0.07)), "#c86a4a")), Z(C((0, -0.06, 0), (0, 0.06, 0), 0.03, 0.006), IRON))


@wingp("Solar Panel Wing", "Satellite array of blue cells on a gold boom.", "metal", "#c8a040", "solar panel satellite space tech", size=1.2)
def _(s):
    p, c = [], []
    for i in range(3):
        x = 0.36 + 0.285 * i
        p.append(BX((x, 0, 0), (0.13, 0.014, 0.21), round_r=0.004))
        c += [BX((x - 0.093 + 0.062 * u, -0.012, -0.165 + 0.066 * v), (0.0275, 0.007, 0.0295), round_r=0.002) for u in range(4) for v in range(6)]
    bm = U(C((0, 0, 0), (0.95, 0.02, 0), 0.0165), C((0.0, 0, 0), (0.1, 0, 0), 0.05, 0.01), *[C((0.12, 0, 0), (0.24, 0, z), 0.0105) for z in (-0.15, 0.15)])
    return J(0.0, Z(U(*p), "#d8dce4"), Z(U(*c), "#1a3a9a"), bm)


@wingp("Pirate Flag Wing", "Tattered black flag flying from a crossbeam.", "flesh", "#1e1c22", "pirate flag skull tattered", size=1.0)
def _(s):
    o = [(0.04, 0.2), (0.95, 0.24), (0.9, 0.1), (0.98, 0.02), (0.88, -0.08), (0.94, -0.2), (0.8, -0.18), (0.74, -0.3), (0.62, -0.2), (0.5, -0.33), (0.38, -0.21), (0.26, -0.3), (0.16, -0.2), (0.04, -0.25)]
    w = lambda P: np.stack([P[:, 0], P[:, 1] - 0.022 * np.sin(P[:, 0] * 13 + P[:, 2] * 4), P[:, 2]], 1)  # noqa: E731
    f = warp(V(SL(o, 0.016, 0.004), 0.002, C((0.8, -1, 0.12), (0.8, 1, 0.12), 0.026)), w, 0.026)
    k = [(warp(U(E((0.45, 0, 0.05), (0.095, 0.1, 0.085)), BX((0.45, 0, -0.045), (0.05, 0.1, 0.036), round_r=0.01)), w, 0.0), "#f0ece0"), (U(C((0.412, -1, 0.04), (0.412, 1, 0.04), 0.026), C((0.488, -1, 0.04), (0.488, 1, 0.04), 0.026), BX((0.45, 0, -0.01), (0.011, 1, 0.014)), *[BX((x, 0, -0.06), (0.005, 1, 0.02)) for x in (0.43, 0.45, 0.47)]), "#1e1c22")]
    x_ = [(U(*[TB([(0.45 - 0.17 * sg, 0, 0.1), (0.45 + 0.17 * sg, 0, -0.13)], [0.017, 0.017]) for sg in (-1, 1)]), "#f0ece0")]
    return J(0.0, tint(f, *x_, *k), Z(U(C((0, 0, 0.215), (1.02, 0, 0.255), 0.019, 0.004), S((1.02, 0, 0.255), 0.032), TB([(0, 0, 0), (0.02, 0, 0.22)], [0.045, 0.03])), "#6a4426"))


@wingp("Chainsaw Blade Wing", "Three toothed guide bars roaring in a fan.", "metal", "#b8bec6", "chainsaw blade machine danger", size=1.0)
def _(s):
    br, ch = [], []
    for a, L in ((0.5, 0.95), (0.0, 0.85), (-0.5, 0.7)):
        R_ = lambda q: TR(q, rot=(0, -a, 0))  # noqa: E731,B023
        o = [(0.08, 0.05), (L - 0.05, 0.05), (L, 0.0), (L - 0.05, -0.05), (0.08, -0.05)]
        br.append(R_(SL(SO(o, 2), 0.021, 0.004)))
        for z in (-0.056, 0.056):
            ch += [R_(TR(SL([(-0.021, 0), (0.021, 0), (0.021, 0.021), (0.004, 0.012), (-0.021, 0.03)], 0.026, 0.002), (float(x), 0, z), (0, 0 if z > 0 else PI, 0))) for x in np.arange(0.16, L - 0.05, 0.06)]
        ch.append(R_(loop([(x, 0, z * 1.08) for x, z in SO(o, 2)], 0.0085)))
    return J(0.0, U(*br), Z(U(*ch), "#3a3e44"), Z(BX((0.03, 0, 0), (0.08, 0.055, 0.12), round_r=0.02), "#e85a1a"))


@wingp("Hologram Wing", "Floating shards of hard light around an emitter.", "glow", "#5af0ff", "hologram light energy scifi shard", size=1.1)
def _(s):
    sh_ = []
    for i in range(3):
        for j in range(5 - i):
            a = 0.62 - 0.36 * j - 0.12 * i
            r0, r1 = 0.13 + 0.27 * i, 0.37 + 0.27 * i
            w = 0.036 + 0.026 * i
            sh_.append(TR(SL([(r0, -w * 0.7), (r0 + 0.03, w * 0.8), (r1, w), (r1 + 0.05, 0), (r1 - 0.02, -w)], 0.014, 0.003), rot=(0, -a, 0)))
    ln = [TB([(0.04, 0, 0), (0.92 * math.cos(a) * (1 if a > -0.4 else 0.75), 0.0, 0.92 * math.sin(a) * (1 if a > -0.4 else 0.75))], [0.0085, 0.0062]) for a in (0.5, 0.14, -0.22, -0.58, -0.94)]
    return J(0.0, U(*sh_), Z(U(*ln), "#b8fcff"), Z(U(disc((0, 0, 0), 0.07, 0.03, 0.01), S((0, 0, 0), 0.06)), "#3a4250"))


@wingp("Umbrella Rib Wing", "Black umbrella half with polished steel ribs.", "flesh", "#26262e", "umbrella rain rib gothic", size=0.9)
def _(s):
    tips = [(0.62 * math.cos(a) + 0.02, 0.62 * math.sin(a)) for a in np.linspace(1.4, -1.4, 7)]
    m, b = membrane(tips, (0.02, 0), 0.018, 0.17, 0.0125, 0.0085)
    bw = lambda q, pad_: warp(q, lambda P: np.stack([P[:, 0], P[:, 1] - 0.42 * (P[:, 0] ** 2 + P[:, 2] ** 2), P[:, 2]], 1), pad_)  # noqa: E731
    tp = U(*[S((x, 0, z), 0.0145) for x, z in tips])
    return J(0.0, bw(m, 0.17), Z(bw(U(b, tp), 0.17), "#c8ccd4"), Z(U(K((0, 0.06, 0), (0, -0.13, 0), 0.03, 0.0095), S((0, 0, 0), 0.045)), "#8a5a2a"))


@wingp("Feather Duster Wing", "Rainbow household dusters strapped in a row.", "flesh", "#e85ab0", "duster rainbow funny cleaning", size=0.9)
def _(s):
    h, out = [TB([(0, 0, 0), (0.12, 0, 0.09), (0.24, 0, 0.1)], [0.05, 0.036, 0.03])], []
    rng = np.random.default_rng(s)
    for i, (a, L, c) in enumerate(zip((0.65, 0.25, -0.15, -0.55, -0.95), (0.5, 0.5, 0.46, 0.4, 0.33), ("#e84a5a", "#f0a02a", "#4ac06a", "#3a9ae0", "#a85ae0"))):
        d = v3((math.cos(a), 0, math.sin(a)))
        o = v3((0.12, 0, 0.06 - 0.03 * i))
        h.append(C(T(o), T(o + d * L * 0.6), 0.0125))
        w = v3((-d[2], 0, d[0]))
        t = [TB([T(o + d * (L * (0.42 + 0.09 * k))), T(o + d * (L * (0.55 + 0.1 * k)) + (w * math.cos(q) + v3((0, 1, 0)) * math.sin(q)) * 0.075), T(o + d * (L * (0.75 + 0.1 * k)) + (w * math.cos(q) + v3((0, 1, 0)) * math.sin(q)) * rng.uniform(0.07, 0.1))], [0.021, 0.028, 0.0095]) for k in range(4) for q in np.arange(7) * 2 * PI / 7 + k * 0.4]
        out.append(Z(U(*t), c))
    return J(0.0, Z(U(*h), "#8a5a34"), *out)


@wingp("Snowflake Lattice Wing", "Half of a giant six-pointed snowflake.", "slime", "#d0ecfa", "snowflake ice winter lattice", size=0.9)
def _(s):
    q = []
    for a in (1.05, 0.52, 0.0, -0.52, -1.05):
        L = 0.82 if abs(a) != 0.52 else 0.52
        R_ = lambda x, z: (x * math.cos(a) - z * math.sin(a), 0, x * math.sin(a) + z * math.cos(a))  # noqa: E731,B023
        q.append(TB([R_(0, 0), R_(L, 0)], [0.021, 0.0105]))
        for k in np.linspace(0.34, 0.85, 4 if L > 0.6 else 2):
            w = 0.19 * L * (1.15 - 0.6 * abs(k - 0.55))
            q += [TB([R_(L * k, 0), R_(L * k + w * 0.75, sg * w)], [0.0135, 0.0095]) for sg in (-1, 1)]
        q.append(TR(flat(ell(0.036, 0.036, 6), 0, 0.012, 0.003), R_(L, 0), (PI / 2, 0, 0)))
    q += [TB([(0.23 * math.cos(a), 0, 0.23 * math.sin(a)), (0.23 * math.cos(a - 0.52), 0, 0.23 * math.sin(a - 0.52))], [0.0125, 0.0125]) for a in (1.05, 0.52, 0.0, -0.52)]
    return U(S((0, 0, 0), 0.055), *q)


@wingp("Smoke Raven Wing", "Shadow plumes dissolving into curling smoke.", "slime", "#2e2838", "smoke shadow ghost raven dark", size=1.1)
def _(s):
    p = []
    for i, a in enumerate(np.linspace(0.62, -1.35, 9)):
        L = 0.95 - 0.055 * i
        d, w = v3((math.cos(a), 0, math.sin(a))), v3((-math.sin(a), 0, math.cos(a)))
        c = [v3((0.02, 0, 0.0)), d * L * 0.45 + w * 0.06, d * L * 0.8 - w * 0.03]
        cx = d * L * 0.86 + w * 0.045
        c += [cx + (-w * math.cos(t) + d * math.sin(t)) * 0.07 * (1 - t / 7) for t in np.linspace(0.2, 5, 9)]
        p.append(TB([T(k + v3((0, 0.012 * (-1) ** i, 0))) for k in c], [0.055, 0.052, 0.036] + TP(0.028, 0.009, 9)))
    b = B(0.024, S((0, 0, 0), 0.08), *p)
    return tint(b, (Shape(lambda P: 0.55 - np.hypot(P[:, 0], P[:, 2]), v3((-0.4, -0.2, -1.1)), v3((1.2, 0.2, 0.9))), "#7a6a98"))


@wingp("Kite Diamond Wing", "Bright quartered kite with a ribboned tail.", "flesh", "#f0c030", "kite toy sky ribbon festival", size=1.0)
def _(s):
    o = [(0.02, 0.0), (0.4, 0.34), (0.95, 0.12), (0.45, -0.24)]
    k = tint(SL(o, 0.018, 0.004), (Shape(lambda P: np.maximum(-(P[:, 0] - 0.42), -(P[:, 2] - 0.126 * P[:, 0])), v3((0, -0.1, -0.3)), v3((1, 0.1, 0.4))), "#e0302e"), (Shape(lambda P: np.maximum(P[:, 0] - 0.42, P[:, 2] - 0.126 * P[:, 0]), v3((0, -0.1, -0.3)), v3((1, 0.1, 0.4))), "#2a7ad8"))
    fr = Z(U(TB([(0, 0, 0), (0.95, 0, 0.12)], [0.014, 0.0105]), TB([(0.4, 0, 0.34), (0.45, 0, -0.24)], [0.0105, 0.0105]), loop([(x, 0, z) for x, z in o], 0.0075), S((0, 0, 0), 0.045)), "#8a5a30")
    tl = curve((0.45, 0, -0.24), (0.55, 0.05, -0.4), (0.35, -0.05, -0.5), (0.5, 0, -0.72), n=14)
    bw = [Z(U(*[TR(SL([(0, 0), (0.055, 0.03), (0.055, -0.03)], 0.016, 0.004), tl[i], (0, a, 0)) for a in (0.3, 0.3 + PI)], S(tl[i], 0.014)), c) for i, c in ((4, "#e0302e"), (8, "#2a7ad8"), (12, "#3ab05a"))]
    return J(0.0, k, fr, Z(TB(tl, [0.0075] * 14), PAPER), *bw)


@wingp("Silk Folding Fan Wing", "Festival fan of folded paper and red silk.", "flesh", "#d8262e", "folding fan paper silk festival", size=0.9)
def _(s):
    n = 17
    a = np.linspace(1.15, -1.15, n)
    p = [(0.24 * math.cos(t), 0.24 * math.sin(t)) for t in a] + [(0.78 * math.cos(t), 0.78 * math.sin(t)) for t in a[::-1]]
    zz = lambda P: np.abs(((np.arctan2(P[:, 2], P[:, 0]) / 0.1437) % 1) * 2 - 1) * 0.034 - 0.017  # noqa: E731
    f = warp(SL(p, 0.014, 0.003), lambda P: np.stack([P[:, 0], P[:, 1] - zz(P), P[:, 2]], 1), 0.02)
    r_ = lambda P: np.hypot(P[:, 0], P[:, 2])  # noqa: E731
    pt = [(Shape(lambda P: np.abs(r_(P) - 0.74) - 0.02, v3((-0.1, -0.1, -0.85)), v3((0.85, 0.1, 0.85))), GOLD), (S((0.5, 0, 0.14), 0.13), "#f8e8c8"), (TB([(0.3, 0, -0.34), (0.42, 0, -0.22), (0.62, 0, -0.18)], [0.012, 0.017, 0.01]), GOLD)]
    rb = Z(U(*[TB([(0, 0, 0), (0.3 * math.cos(t), 0, 0.3 * math.sin(t))], [0.0095, 0.0125]) for t in a[::2]], S((0, 0, 0), 0.045)), "#3a2018")
    return J(0.0, tint(f, *pt), rb)


# ===================================================================== MYTH


@wingp("Phoenix Flame Wing", "Burning plumes fade from white heat to ember red.", "flesh", "#e8401a", "phoenix fire bird myth flame rebirth", size=1.3)
def _(s):
    f, c, a = bird(8, 7, 0.44, 0.62, 0.056, a2=(2.5, 1.1))
    fl = U(*[flame((0.08 + 0.085 * i, 0, 0.14 + 0.05 * math.sin(i * 0.45)), 0.13 + 0.03 * (i % 3), 0.026, 0.3) for i in range(8)])
    d = lambda P: np.hypot(P[:, 0] - 0.25, P[:, 2] - 0.15)  # noqa: E731
    z = [(Shape(lambda P: 0.62 - d(P), v3((-0.4, -0.2, -0.8)), v3((1.4, 0.2, 0.9))), "#a81a1a"), (Shape(lambda P: d(P) - 0.3, v3((-0.4, -0.2, -0.8)), v3((1.4, 0.2, 0.9))), "#f8b02a")]
    return J(0.0, tint(f, *z), Z(B(0.01, c, a), "#ffd84a"), Z(fl, "#ff8a1e"))


@wingp("Harpy Storm Wing", "Ragged teal feathers with a clawed wrist.", "flesh", "#3a6a78", "harpy myth greek storm claw bird", size=1.2)
def _(s):
    f, c, a = bird(7, 6, 0.4, 0.55, 0.058)
    f = V(f, 0.002, *[TR(SL([(-0.01, 0), (0.05, 0.02), (0.05, -0.03)], 0.2), (x, 0, z), (0, r, 0)) for x, z, r in ((0.2, -0.24, 0.5), (0.4, -0.2, 0.3), (0.85, -0.1, -0.2), (1.02, 0.06, 0.2), (0.62, -0.28, 0.1))])
    cl = J(0.0, Z(U(*[BZ((0.62, -0.02, 0.21), (0.62 + 0.07 * k, -0.05, 0.3), (0.64 + 0.12 * k, -0.08, 0.36), (0.66 + 0.13 * k, -0.15, 0.32), 0.022, 0.006, 8) for k in (-0.6, 0.15, 0.9)]), "#e0b050"))
    return J(0.0, tint(f, (Shape(lambda P: np.sin(P[:, 2] * 40 + P[:, 0] * 22) * 0.02 + 0.007, v3((-0.2, -0.1, -0.6)), v3((1.3, 0.1, 0.8))), "#1e3a48")), B(0.012, c, a), cl)


@wingp("Hydra Venom Wing", "Three-headed membrane, a serpent on every finger.", "scales", "#3a7a4a", "hydra serpent myth heads venom membrane", surf="scales", size=1.2, res=230)
def _(s):
    tips = [(0.72, 0.5), (0.95, 0.12), (0.74, -0.25), (0.3, -0.36)]
    m, b = membrane(tips, (0.02, 0.02), 0.018, 0.2, 0.045, 0.026)
    hd = []
    for (x, z) in tips[:3]:
        a = math.atan2(z, x)
        q = B(0.008, E((0.045, 0, 0), (0.07, 0.045, 0.036)), S((0, 0, 0), 0.034), E((0.09, -0.0, 0.004), (0.045, 0.034, 0.021)))
        q = V(q, 0.004, TR(SL([(0.05, 0), (0.2, 0.03), (0.2, -0.026)], 0.2), (0, 0, -0.008)))
        p = [(U(S((0.055, -0.04, 0.02), 0.0125), S((0.055, 0.04, 0.02), 0.0125)), "#f8d820")]
        hd.append(MV((U(q, S((0.055, -0.036, 0.022), 0.0125), S((0.055, 0.036, 0.022), 0.0125)), p), (x, 0, z), (0, -a, 0)))
        hd.append(MV(Z(U(TB([(0.06, 0, -0.005), (0.14, 0, -0.005)], [0.008, 0.006]), *[TB([(0.14, 0, -0.005), (0.17, 0, -0.005 + 0.014 * k)], [0.006, 0.004]) for k in (-1, 1)]), "#d8203a"), (x, 0, z), (0, -a, 0)))
    return J(0.0, Z(m, "#8ab04a"), B(0.012, b, S((0, 0, 0), 0.075)), *hd)


# ====================================================================== FINS
# stand on z = 0, spine along Y


@fin("Goldfish Fantail Fin", "Double flowing veil in orange and white.", "slime", "#f0822a", "goldfish veil fancy orange")
def _(s):
    o = SO([(-0.12, 0), (-0.14, 0.14), (-0.02, 0.3), (0.12, 0.27), (0.3, 0.34), (0.26, 0.16), (0.32, 0.06), (0.15, 0.0)], 4)
    w = lambda sg: warp(sail(o, 0.016), lambda P: np.stack([P[:, 0] - sg * (0.35 * P[:, 2] + 0.02 * np.sin(P[:, 1] * 24)) , P[:, 1], P[:, 2]], 1), 0.15)  # noqa: E731
    b = displace(U(w(1), w(-1)), 0.003, lambda P: np.sin(np.arctan2(P[:, 2] + 0.1, P[:, 1] + 0.15) * 45))
    return J(0.0, tint(b, (Shape(lambda P: 0.29 - np.hypot(P[:, 1] + 0.06, P[:, 2]), v3((-0.3, -0.3, 0)), v3((0.3, 0.45, 0.45))), "#fdf4ea")), rowbase(0.17, 0.045, 0.036))


@fin("Betta Crown Fin", "Spiky crowntail rays in royal purple.", "slime", "#5a2ab0", "betta crowntail fighting fish purple")
def _(s):
    r, w = [], []
    for i, a in enumerate(np.linspace(0.35, PI - 0.35, 13)):
        d = (0, math.cos(a), math.sin(a))
        q = [(0, d[1] * k + 0.02 * k * math.sin(i), d[2] * k) for k in (0.03, 0.2, 0.34 + 0.03 * (i % 2))]
        r.append(TB(q, [0.0125, 0.0095, 0.005]))
    f = sail([(-0.1, 0)] + [(0.21 * math.cos(a) * (1 if i % 2 else 0.8), 0.21 * math.sin(a) * (1 if i % 2 else 0.8)) for i, a in enumerate(np.linspace(PI - 0.35, 0.35, 25))] + [(0.1, 0)], 0.013)
    return J(0.0, f, Z(B(0.004, *r, rowbase(0.16, 0.04, 0.034)), "#d82a7a"))


@fin("Sturgeon Scute Fin", "Row of keeled bony diamonds, each one hooked.", "bone", "#8a8a7a", "sturgeon scute fish ancient bony")
def _(s):
    q = [TR(B(0.006, TR(E((0, 0, 0), (0.055, 0.045, 0.018))), sail([(-0.034, 0), (0.0, 0.05 + 0.02 * i), (0.05, 0.075 + 0.03 * i), (0.036, 0)], 0.018)), (0, y, 0.02), (0.1, 0, 0), 1.0) for i, y in zip((0, 1, 2, 3, 3, 2, 1, 0), along(8, 0.21))]
    return B(0.006, rowbase(0.27, 0.05, 0.03), *q)


@fin("Bubble Jelly Sail", "Translucent jelly crest with trapped bubbles.", "slime", "#7ad08a", "jelly slime translucent bubble")
def _(s):
    o = SO([(-0.24, 0), (-0.2, 0.13), (-0.08, 0.21), (0.0, 0.16), (0.09, 0.26), (0.18, 0.17), (0.25, 0.0)], 4)
    b = B(0.024, sail(o, 0.055), rowbase(0.26, 0.055, 0.036), *[TB([(0, y, 0.05), (0.045 * sg, y, 0.02), (0.075 * sg, y, 0.0)], [0.026, 0.021, 0.024]) for y, sg in ((-0.15, 1), (0.02, -1), (0.16, 1), (-0.06, -1))])
    bb = [(S((0.028 * (-1) ** i, y, z), r), "#d8ffe0") for i, (y, z, r) in enumerate(((-0.14, 0.09, 0.024), (-0.06, 0.14, 0.018), (0.05, 0.08, 0.026), (0.1, 0.17, 0.021), (0.17, 0.08, 0.018), (0.0, 0.05, 0.015)))]
    return tint(b, *bb)


@fin("Vulture Ruff Crest", "Scruffy collar feathers standing on end.", "flesh", "#4a3a34", "vulture feather ruff scruffy bird")
def _(s):
    rng = np.random.default_rng(s)
    q = [TB([(x, y, 0.01), (x * 2.2, y + 0.03, L * 0.55), (x * 3 + rng.uniform(-0.02, 0.02), y + 0.1, L)], [0.018, 0.028, 0.006]) for y in np.linspace(-0.22, 0.2, 14) for x in (-0.024, 0.0, 0.024) for L in (rng.uniform(0.12, 0.24),)]
    return tint(B(0.006, rowbase(0.25, 0.045, 0.034), *q), (Shape(lambda P: P[:, 2] - 0.06, v3((-0.2, -0.4, -0.1)), v3((0.2, 0.4, 0.06))), "#e8dcd0"))


@fin("Hoopoe Fan Crest", "Cinnamon fan of feathers with black tips.", "flesh", "#e09a5a", "hoopoe bird fan crest")
def _(s):
    f = [TR(SL(SO([(-0.0085, 0), (-0.02, L * 0.7), (-0.017, L * 0.93), (0, L), (0.017, L * 0.93), (0.02, L * 0.7), (0.0085, 0)], 3), 0.013, 0.004), (0, y, 0), (-a, 0, PI / 2)) for y, a, L in ((0.14 * math.sin(t), t, 0.3 - 0.03 * t * t) for t in np.linspace(-1.0, 1.0, 13))]
    f = [TR(SL(SO([(-0.0085, 0), (-0.024, L * 0.7), (-0.02, L * 0.93), (0, L), (0.02, L * 0.93), (0.024, L * 0.7), (0.0085, 0)], 3), 0.013, 0.004), rot=(0, 0, PI / 2)) for L in ()] or f
    q = [TR(sail(SO([(-0.0085, 0), (-0.024, L * 0.7), (-0.02, L * 0.93), (0, L), (0.02, L * 0.93), (0.024, L * 0.7), (0.0085, 0)], 3), 0.013), (0.006 * (-1) ** i, 0.12 * math.sin(t), 0.0), (-t, 0, 0)) for i, (t, L) in enumerate((t, 0.29 - 0.03 * t * t) for t in np.linspace(-1.05, 1.05, 13))]
    rr = lambda P: np.hypot(P[:, 1] * 0.9, P[:, 2])  # noqa: E731
    z = [(Shape(lambda P: 0.262 - rr(P), v3((-0.1, -0.5, 0)), v3((0.1, 0.5, 0.5))), "#1c1a1e"), (Shape(lambda P: np.abs(rr(P) - 0.235) - 0.014, v3((-0.1, -0.5, 0)), v3((0.1, 0.5, 0.5))), "#f8f0e0")]
    return J(0.0, tint(U(*q), *z), rowbase(0.15, 0.036, 0.034))


@fin("Hammerhead Twin Keel", "Two raked fins joined by a flat bridge.", "slime", "#6a7a86", "hammerhead shark twin keel")
def _(s):
    f = [TR(sail(SO([(-0.09, 0), (0.03, 0.17), (0.13, 0.26), (0.11, 0.12), (0.12, 0)], 4), 0.03), (sg * 0.055, 0, 0), (0, sg * 0.28, 0)) for sg in (-1, 1)]
    br = BX((0, 0.085, 0.155), (0.1, 0.045, 0.011), (0.25, 0, 0), 0.008)
    return tint(B(0.016, *f, br, E((0, 0.02, 0), (0.1, 0.17, 0.034))), (M(S((0.13, 0.13, 0.26), 0.055)), "#e8ecee"))


@fin("Axolotl Frill Crest", "Feathery pink gills waving in a row.", "flesh", "#f8b0c0", "axolotl gill frill cute feathery")
def _(s):
    st, fr = [rowbase(0.24, 0.045, 0.036)], []
    for i, y in enumerate(along(5, 0.17)):
        L = 0.24 - 0.35 * abs(y)
        p = curve((0, y, 0), (0.0, y - 0.03, L * 0.4), (0, y + 0.02, L * 0.75), (0, y + 0.09, L), n=10)
        st.append(TB(p, TP(0.021, 0.0095, 10)))
        for k in range(2, 10):
            for sg in (-1, 1):
                q = v3(p[k])
                fr.append(TB([T(q), T(q + v3((sg * 0.036, 0.012, 0.012))), T(q + v3((sg * 0.055, 0.03, -0.004)))], [0.0095, 0.0078, 0.0045]))
    return J(0.0, B(0.004, *st), Z(U(*fr), "#d83a6a"))


@fin("Venetian Mask Plume", "Ostrich plumes bursting from a jewelled clasp.", "flesh", "#7a2a9a", "carnival plume ostrich feather jewel")
def _(s):
    out = []
    rng = np.random.default_rng(s)
    for t, L, c in ((-0.75, 0.27, "#7a2a9a"), (-0.25, 0.34, "#d8b04a"), (0.3, 0.34, "#7a2a9a"), (0.85, 0.28, "#1ea0a0")):
        d = v3((0, math.sin(t), math.cos(t)))
        p = curve((0, 0, 0.0), T(d * L * 0.5), T(d * L * 0.95 + v3((0, 0.02, 0))), T(d * L + v3((0, 0.1, -0.05))), n=11)
        b = [TB([p[k], T(v3(p[k]) + v3((0.05 * math.cos(a), 0.05 * math.sin(a) + 0.01, 0.014)) * min(k / 3, 1)), T(v3(p[k]) + v3((0.06 * math.cos(a), 0.06 * math.sin(a) + 0.02, -0.014)) * min(k / 3, 1))], [0.0105, 0.0105, 0.0055]) for k in range(1, 11) for a in np.arange(6) * PI / 3 + rng.uniform(0, 1)]
        out.append(Z(U(TB(p, TP(0.012, 0.007, 11)), *b), c))
    cl = J(0.0, Z(TR(disc((0, 0, 0), 0.055, 0.03, 0.01), (0, 0, 0.012)), GOLD), Z(U(*[S((0.05 * x, 0.05 * y, 0.036), 0.0125) for x, y, _ in RG(8, 1)]), "#d82a4a"))
    return J(0.0, *out, cl)


@fin("Tesla Coil Crest", "Copper-wound mast throwing sparks both ways.", "metal", "#b8703a", "tesla electric coil spark science", cut=None)
def _(s):
    m = U(lathe([(0, 0), (0.09, 0), (0.09, 0.024), (0.036, 0.034), (0.034, 0.2), (0, 0.2)], 0.004), *[TO((0, 0, 0.045 + 0.0135 * i), 0.036, 0.0066) for i in range(11)])
    t = Z(U(TO((0, 0, 0.225), 0.062, 0.026), disc((0, 0, 0.225), 0.05, 0.013)), "#c0c6ce")
    rng = np.random.default_rng(5)
    sp = []
    for sg in (-1, 1):
        for k in range(3):
            q = [(0, sg * 0.08, 0.235)]
            for j in range(5):
                q.append((q[-1][0] + rng.uniform(-0.02, 0.02), q[-1][1] + sg * 0.034, q[-1][2] + (0.045, 0.0, -0.036)[k] + rng.uniform(-0.028, 0.028)))
            sp.append(TB(q, TP(0.0085, 0.0042, 6)))
    return J(0.0, m, t, Z(U(*sp), "#a8d8ff"))


@fin("Medieval Portcullis Crest", "Spiked iron gate lowered along the spine.", "metal", "#4a4a50", "gate portcullis castle iron spike", cut=None)
def _(s):
    b = [BX((0, y, 0.14), (0.011, 0.0125, 0.13), round_r=0.003) for y in along(7, 0.2)] + [BX((0, 0, z), (0.0125, 0.225, 0.0115), round_r=0.003) for z in (0.07, 0.14, 0.21)]
    b += [TR(SL([(-0.017, 0), (0.017, 0), (0, 0.055)], 0.022, 0.002), (0, y, 0.265), (0, 0, PI / 2)) for y in along(7, 0.2)]
    rv = Z(U(*[M(S((0.012, y, z), 0.0095)) for y in along(7, 0.2) for z in (0.07, 0.14, 0.21)]), "#8a8a92")
    st = Z(displace(U(BX((0, 0, 0.0), (0.045, 0.26, 0.03), round_r=0.008), *[BX((0, sg * 0.24, 0.1), (0.034, 0.024, 0.11), round_r=0.008) for sg in (-1, 1)]), 0.004, wave_noise(s, 45, 3, 8)), "#8a857a")
    return J(0.0, U(*b), rv, st)


@fin("Surfboard Fin", "Glossy board planted nose up with hibiscus art.", "slime", "#2ac0c0", "surf board beach summer hibiscus")
def _(s):
    o = SO([(0.03, 0), (-0.075, 0.03), (-0.09, 0.17), (-0.05, 0.32), (0, 0.38), (0.05, 0.32), (0.09, 0.17), (0.075, 0.03)], 4)
    b = TR(sail(o, 0.034), (0, 0, 0), (-0.25, 0, 0))
    R_ = lambda q: TR(q, rot=(-0.25, 0, 0))  # noqa: E731
    z = [(R_(BX((0, 0, 0.2), (0.1, 0.0065, 0.3))), "#f8f4e8"), (R_(BX((0, 0.034, 0.2), (0.1, 0.006, 0.3))), "#f0702a")]
    fl = [(R_(U(*[E((0, 0.034 * x, 0.24 + 0.034 * y), (0.1, 0.021, 0.021)) for x, y, _ in RG(5, 1)])), "#f03a7a"), (R_(E((0, 0, 0.24), (0.1, 0.014, 0.014))), "#f8d83a")]
    return J(0.0, tint(b, *z, *fl), Z(rowbase(0.14, 0.055, 0.045), "#e8d0a0"))


@fin("Skateboard Half Pipe Crest", "Curved ramp with a tiny board dropping in.", "bone", "#c89a5a", "skateboard ramp sport street", cut=None)
def _(s):
    rp = [(-0.24, 0.0), (-0.24, 0.21), (-0.2, 0.21)] + [(-0.2 + 0.2 * (1 - math.cos(t)), 0.21 - 0.18 * math.sin(t)) for t in np.linspace(0.1, PI / 2, 8)] + [(0.2 - 0.2 * math.cos(t), 0.21 - 0.18 * math.sin(t)) for t in np.linspace(PI / 2, 0.1, 8)] + [(0.2, 0.21), (0.24, 0.21), (0.24, 0.0)]
    r = sail(rp, 0.11)
    cp = Z(U(*[C((-0.06, y, 0.212), (0.06, y, 0.212), 0.0095) for y in (-0.2, 0.2)]), "#c8ccd2")
    bd = MV(J(0.0, Z(B(0.004, BX((0, 0, 0.026), (0.022, 0.055, 0.0075), round_r=0.005), *[BX((0, sg * 0.066, 0.034), (0.022, 0.018, 0.0075), (sg * 0.5, 0, 0), 0.005) for sg in (-1, 1)]), "#e02a3a"), Z(M(U(*[C((0.012, y, 0.01), (0.026, y, 0.01), 0.0115, 0.003) for y in (-0.036, 0.036)])), "#f8f4e8"), Z(U(*[C((-0.014, y, 0.012), (0.014, y, 0.012), 0.0075) for y in (-0.036, 0.036)], *[BX((0, y, 0.018), (0.0085, 0.0095, 0.009)) for y in (-0.036, 0.036)]), "#8a9098")), (0, -0.145, 0.066), (-0.95, 0, 0))
    gr = [(sail([(-0.12, 0.03), (-0.05, 0.075), (0.0, 0.025), (0.06, 0.07), (0.14, 0.03), (0.1, 0.01), (-0.1, 0.01)], 0.4), "#2a9ad8")]
    return J(0.0, tint(r, *gr), cp, bd)


@fin("Sound Wave Crest", "Equaliser bars frozen at the loudest beat.", "glow", "#3af0a0", "music equalizer sound wave neon", cut=None)
def _(s):
    h = [0.07, 0.12, 0.2, 0.15, 0.27, 0.33, 0.24, 0.3, 0.17, 0.22, 0.12, 0.08]
    q = [BX((0, y, 0.03 + 0.0285 * k), (0.026, 0.0145, 0.0105), round_r=0.003) for y, L in zip(np.linspace(-0.215, 0.215, 12), h) for k in range(int(L / 0.0285))]
    p = [C((0, y, 0.0), (0, y, L), 0.0085) for y, L in zip(np.linspace(-0.215, 0.215, 12), h)]
    b = tint(U(*q), (BX((0, 0, 0.21), (0.1, 0.3, 0.043)), "#f8e03a"), (BX((0, 0, 0.32), (0.1, 0.3, 0.068)), "#ff3a6a"))
    return J(0.0, b, Z(U(*p, BX((0, 0, 0), (0.04, 0.245, 0.022), round_r=0.006)), "#22242e"))


@fin("Origami Crane Row", "Three folded cranes flying nose to tail.", "flesh", "#f8f4ee", "origami crane paper bird fold", cut=None)
def _(s):
    out = []
    for y, z, c in ((-0.17, 0.13, "#e84a4a"), (0.0, 0.17, "#f8f4ee"), (0.17, 0.13, "#4a8ae0")):
        w = M(TR(SL([(0, -0.045), (0.16, 0.0), (0.15, 0.02), (0, 0.05)], 0.0125, 0.001), rot=(PI / 2 * -1, 0, 0)))
        w = M(TR(flat([(0, -0.04), (0.15, 0.005), (0, 0.045)], 0, 0.0065, 0.001), (0, 0, 0.01), (0, -0.55, 0)))
        bd = sail([(-0.055, 0.0), (0, -0.036), (0.055, 0.0), (0, 0.021)], 0.026)
        nk = sail([(-0.03, -0.0), (-0.1, 0.075), (-0.13, 0.06), (-0.1, 0.092), (-0.0, 0.0)], 0.0125)
        tl = sail([(0.02, -0.01), (0.12, 0.085), (0.045, 0.01)], 0.0125)
        out.append(MV(Z(U(w, bd, nk, tl), c), (0, y, z), s=0.85))
        out.append(Z(C((0, y, 0), (0, y, z - 0.02), 0.0062), "#c8b890"))
    return J(0.0, *out, Z(rowbase(0.24, 0.04, 0.028), "#c8b890"))


@fin("Bonsai Garden Crest", "Miniature windswept pine on a mossy rock.", "bone", "#6a4a30", "bonsai tree zen garden rock", surf="bark", cut=None)
def _(s):
    t = curve((0, -0.08, 0.02), (0, -0.17, 0.13), (0, 0.06, 0.13), (0, 0.02, 0.26), n=14)
    br = [TB(t, TP(0.034, 0.012, 14)), TB([t[6], (0.02, -0.1, 0.19), (0.02, -0.16, 0.19)], [0.017, 0.013, 0.008]), TB([t[9], (0, 0.1, 0.2), (-0.01, 0.17, 0.21)], [0.016, 0.012, 0.008]), *[TB([(0, -0.08, 0.03), (0.05 * math.cos(a), -0.08 + 0.06 * math.sin(a), 0.012)], [0.02, 0.009]) for a in np.arange(5) * 1.26]]
    lf = Z(displace(U(E((0.0, 0.02, 0.275), (0.075, 0.1, 0.034)), E((0.02, -0.16, 0.21), (0.055, 0.075, 0.026)), E((-0.01, 0.17, 0.225), (0.055, 0.08, 0.028))), 0.009, cell_pattern(0.022, s, 0.8)), "#3a7a34")
    rk = tint(Z(displace(E((0, 0, 0.0), (0.09, 0.24, 0.045)), 0.012, wave_noise(s, 22, 3, 8)), "#8a8a84"), (E((0.02, -0.03, 0.05), (0.08, 0.13, 0.026)), "#7a9a3a"))
    return J(0.0, B(0.006, *br), lf, rk)


@fin("Clockwork Gear Crest", "Interlocking brass gears that rise and fall.", "metal", "#c8963a", "gear clockwork steampunk brass", cut=None)
def _(s):
    g = [gearw(r, 0.013, n, (x, y, z), (1, 0, 0)) for x, y, z, r, n in ((0, -0.15, 0.09, 0.085, 12), (0.012, 0.01, 0.14, 0.12, 16), (0, 0.17, 0.1, 0.09, 12))]
    g = [V(q, 0.003, *[C((-0.1, y + r * 0.55 * u, z + r * 0.55 * v), (0.1, y + r * 0.55 * u, z + r * 0.55 * v), r * 0.17) for u, v, _ in RG(5, 1)]) for q, (y, z, r) in zip(g, ((-0.15, 0.09, 0.085), (0.01, 0.14, 0.12), (0.17, 0.1, 0.09)))]
    ax = Z(U(*[U(C((-0.04, y, z), (0.04, y, z), 0.0135, 0.003), M(BX((0.032, y, z / 2), (0.0075, 0.014, z / 2), round_r=0.003))) for y, z in ((-0.15, 0.09), (0.01, 0.14), (0.17, 0.1))], BX((0, 0, 0), (0.05, 0.25, 0.022), round_r=0.006)), "#4a4038")
    return J(0.0, Z(g[0], "#c8963a"), Z(g[1], "#b0b6be"), Z(g[2], "#c06a3a"), ax)


@fin("Ribbon Dancer Crest", "Silk ribbon looping up and down the back.", "flesh", "#e83a6a", "ribbon silk loop dance party")
def _(s):
    q = [(0.03 * math.sin(t * 2), -0.22 + 0.44 * t / (6 * PI) + 0.05 * math.sin(t), 0.12 - 0.1 * math.cos(t)) for t in np.linspace(0, 6 * PI, 70)]
    b = U(*[E(T((v3(a) + v3(c)) / 2), (0.034, 0.0125, 0.0125)) for a, c in zip(q, q[1:])])
    b = B(0.012, *[K((sg * 0.026 + a[0], a[1], a[2]), (sg * 0.026 + c[0], c[1], c[2]), 0.009, 0.009) for a, c in zip(q, q[1:]) for sg in (-1, 0, 1)])
    return J(0.0, tint(b, (Shape(lambda P: 0.018 - np.abs(P[:, 0] - 0.0), v3((-0.08, -0.35, -0.01)), v3((0.08, 0.35, 0.3))), "#f8b8c8")), Z(rowbase(0.24, 0.036, 0.024), GOLD))


@fin("Ruined Bridge Crest", "Crumbling stone arches overgrown with ivy.", "bone", "#8a8a80", "stone bridge arch ruin ivy", surf="stone")
def _(s):
    o = [(-0.26, 0), (-0.26, 0.12)] + [(y, 0.2 - 1.0 * y * y) for y in np.linspace(-0.22, 0.22, 9)] + [(0.26, 0.12), (0.26, 0)]
    b = V(sail(o, 0.085), 0.004, *[U(C((-0.1, y, r * 0.9), (0.1, y, r * 0.9), r), BX((0, y, 0), (0.1, r, r * 0.9))) for y, r in ((-0.15, 0.05), (0.0, 0.075), (0.15, 0.05))])
    cr = U(*[BX((sg * 0.036, y, 0.215 - 1.0 * y * y), (0.012, 0.017, 0.022), round_r=0.003) for sg in (-1, 1) for y in np.linspace(-0.2, 0.2, 9)])
    iv = Z(U(*[E((sg * 0.05, y + 0.012 * math.sin(k * 3), 0.17 - 0.024 * k - y * y), (0.012, 0.018, 0.016)) for sg, y, n in ((1, -0.08, 5), (1, 0.09, 4), (-1, 0.02, 3), (-1, -0.17, 3), (1, 0.2, 3)) for k in range(n)]), "#4a8a34")
    return J(0.0, displace(U(b, cr), 0.003, cell_pattern(0.045, s, 0.2)), iv, BX((0, 0, 0.0), (0.05, 0.26, 0.014), round_r=0.004))


@fin("Comet Tail Crest", "Rocky comet dragging streamers of starlight.", "glow", "#7ad0ff", "comet star space ice trail")
def _(s):
    hd = Z(displace(S((0, -0.17, 0.2), 0.07), 0.013, cell_pattern(0.05, s, 0.8)), "#6a6470")
    t = [TB(curve((x * 0.5, -0.15, 0.2 + z * 0.5), (x, -0.02, 0.26 + z), (x * 1.3, 0.12, 0.2 + z), (x * 0.6, 0.3, 0.09 + z * 1.6), n=11), [w * k for k in (0.7, 1, 1, 0.95, 0.88, 0.8, 0.7, 0.58, 0.44, 0.3, 0.16)]) for x, z, w in ((0, 0.036, 0.036), (0.036, 0.0, 0.03), (-0.036, 0.0, 0.03), (0, -0.04, 0.034), (0.02, 0.07, 0.022))]
    st = TB([(0, -0.17, 0.15), (0, -0.15, 0.0)], [0.024, 0.036])
    s2 = TB([(0, 0.08, 0.17), (0, 0.1, 0.0)], [0.02, 0.03])
    return J(0.0, B(0.01, *t), hd, Z(B(0.016, st, s2, rowbase(0.22, 0.04, 0.026)), "#3a3a5a"), Z(U(*[S((0.07 * (-1) ** i, y, z), 0.0095) for i, (y, z) in enumerate(())] or [S((0, -0.17, 0.27), 0.012)]), "#ffffff"))


@fin("Feather Boa Crest", "Outrageous fluffy boa pinned down the back.", "flesh", "#f05ac0", "boa fluffy glamour feather pink")
def _(s):
    rng = np.random.default_rng(s)
    p = [(0.03 * math.sin(t * 9), -0.23 + 0.46 * t, 0.07 + 0.022 * math.sin(t * 12)) for t in np.linspace(0, 1, 26)]
    f = []
    for q in p:
        for d in rng.normal(size=(9, 3)):
            d = d / np.linalg.norm(d)
            d[2] = abs(d[2]) * 1.1 if d[2] < -0.3 else d[2]
            f.append(TB([q, T(v3(q) + d * 0.055), T(v3(q) + d * 0.085 + v3((0, 0.02, -0.018)))], [0.013, 0.0125, 0.0055]))
    return J(0.0, B(0.006, TB(p, [0.034] * 26), *f), Z(rowbase(0.24, 0.036, 0.022), "#8a2a7a"))


@fin("Leviathan Spine Fin", "Abyssal rays with glowing tips and torn webs.", "scales", "#16343e", "leviathan abyss sea monster glow myth", surf="scales")
def _(s):
    ys = np.linspace(-0.24, 0.2, 7)
    tp = [(y + 0.1, 0.36 - 1.9 * (y + 0.03) ** 2) for y in ys]
    r = [TB([(0, y, 0), (0, y + 0.0, z * 0.55), (0, a, z)], [0.026, 0.017, 0.007]) for y, (a, z) in zip(ys, tp)]
    w = [V(sail([(ys[i], 0), (ys[i] + 0.004, tp[i][1] * 0.55), (tp[i][0] - 0.02, tp[i][1] * 0.85), ((tp[i][0] + tp[i + 1][0]) / 2 - 0.02, tp[i][1] * 0.6), (tp[i + 1][0] - 0.03, tp[i + 1][1] * 0.8), (ys[i + 1] + 0.004, tp[i + 1][1] * 0.5), (ys[i + 1], 0)], 0.0125), 0.002, C((-0.1, (ys[i] + ys[i + 1]) / 2 + 0.02, 0.1 + 0.03 * (i % 3)), (0.1, (ys[i] + ys[i + 1]) / 2 + 0.02, 0.1 + 0.03 * (i % 3)), 0.014 + 0.004 * (i % 2))) for i in range(6)]
    gl = Z(U(*[S((0, a, z), 0.018) for a, z in tp]), "#5afce0")
    return J(0.0, B(0.008, rowbase(0.27, 0.055, 0.036), *r), Z(U(*w), "#2a7a80"), gl)


@fin("Popcorn Bucket Crest", "Striped tub spilling buttery popcorn.", "flesh", "#f4ecd8", "popcorn cinema snack funny food")
def _(s):
    tb_ = lathe([(0, 0), (0.075, 0), (0.115, 0.17), (0.12, 0.18), (0, 0.18)], 0.005)
    st = (Shape(lambda P: np.sin(np.arctan2(P[:, 1], P[:, 0]) * 9) * 0.02, v3((-0.13, -0.13, 0)), v3((0.13, 0.13, 0.19))), "#d8242e")
    rng = np.random.default_rng(s)
    pc = []
    pts = [(0.085 * d[0], 0.085 * d[1], 0.185 + 0.06 * d[2]) for d in fib(22, 0.0)] + [(0.15, 0.03, 0.02), (-0.13, 0.12, 0.02), (0.02, -0.17, 0.02), (0.05, 0.19, 0.02), (-0.09, -0.14, 0.02)]
    for q in pts:
        pc.append(B(0.006, *[S(T(v3(q) + rng.uniform(-0.02, 0.02, 3)), rng.uniform(0.015, 0.021)) for _ in range(4)]))
    k = U(*pc)
    bt = [(S(T(v3(q) + v3((0, 0, -0.01))), 0.017), "#f0b83a") for q in pts[::2]]
    return J(0.0, tint(Z(tb_, "#f8f4ec"), st), tint(k, *bt), Z(E((0, 0, 0), (0.18, 0.22, 0.02)), "#a8242e"))
