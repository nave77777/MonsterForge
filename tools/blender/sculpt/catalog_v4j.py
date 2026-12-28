"""v0.5 catalog, part j: 50 armour pieces (20 chest plates, 8 pauldrons, 16 helmets, 6 back pieces) and 50 spikes."""
from forms2 import *  # noqa: F401,F403
from forms2 import B, PI, math, np

# cut=None: these are centred on the origin, the default cut would take off their lower half.
plate = reg("ARMOR", prefers=("chest",), mirror=False, size=0.55, front=True, cut=None)
shoulder = reg("ARMOR", mirror=True, size=0.4, front=True, cut=None)
VEST_ = [(-0.15, 0.27), (-0.08, 0.2), (0.08, 0.2), (0.15, 0.27), (0.22, 0.24), (0.21, 0.08), (0.25, -0.02), (0.22, -0.25), (0, -0.3), (-0.22, -0.25), (-0.25, -0.02), (-0.21, 0.08), (-0.22, 0.24)]
dorsal = reg("ARMOR", prefers=("spine",), mirror=False, size=0.6, cut=None)


def straps(c="#5a3a26"):
    return Z(M(TB([(0.12, 0.0, 0.22), (0.14, 0.03, 0.3), (0.12, 0.1, 0.33)], [0.022, 0.02, 0.018])), c)


# ================================================================ CHEST PLATES


@plate("Muscled Bronze Cuirass", "Heroic torso hammered out of warm bronze.", "metal", "#b87a3a", "bronze hero ancient greek muscle", size=0.55)
def _(s):
    v = vest(0.03)
    m = B(0.014, v, M(E((0.075, -0.012, 0.1), (0.075, 0.034, 0.055))), *[M(E((0.036, -0.014, z), (0.034, 0.024, 0.03))) for z in (0.0, -0.065, -0.13)], M(TB([(0.14, -0.014, 0.0), (0.12, -0.016, -0.12), (0.05, -0.016, -0.22)], [0.02, 0.018, 0.013])))
    r = U(M(TB([(0.02, -0.016, 0.21), (0.08, -0.016, 0.2), (0.15, -0.012, 0.26)], [0.01] * 3)), TB([(-0.21, -0.01, -0.245), (0, -0.014, -0.295), (0.21, -0.01, -0.245)], [0.012] * 3))
    return BP(J(0.0, m, Z(r, GOLD), Z(M(S((0.085, -0.045, 0.09), 0.008)), GOLD), straps()))


@plate("Riveted Brigandine", "Crimson cloth faced with rows of hidden plates.", "flesh", "#8a1e2a", "brigandine rivets medieval cloth", size=0.55)
def _(s):
    v = displace(vest(0.034), 0.004, lambda P: np.where(np.abs(((P[:, 2] + 0.3) / 0.055) % 1 - 0.5) > 0.43, -1.0, 0.2))
    rv = Z(U(*[S((x + 0.012 * (j % 2), -0.019, 0.17 - 0.055 * j), 0.0085) for j in range(8) for x in np.linspace(-0.18, 0.17, 9)]), BRASS)
    pl = Z(U(BX((0, -0.02, -0.04), (0.012, 0.009, 0.21), round_r=0.003), *[BX((0, -0.024, z), (0.034, 0.0065, 0.011), round_r=0.003) for z in (0.1, -0.02, -0.14)]), "#2a1c18")
    return BP(J(0.0, v, rv, pl, straps("#2a1c18")))


@plate("Chainmail Hauberk Bib", "Interlinked rings with a dagged lower edge.", "metal", "#8a9098", "chainmail rings medieval knight", size=0.55)
def _(s):
    o = [(-0.15, 0.25), (-0.07, 0.2), (0.07, 0.2), (0.15, 0.25), (0.21, 0.2), (0.21, -0.16)] + [(0.21 - 0.42 * (i + 1) / 10, -0.27 if i % 2 == 0 else -0.17) for i in range(10)]
    b = SL(o, 0.02, 0.005)
    rg = [TR(TO((0, 0, 0), 0.0125, 0.0046, (PI / 2 + 0.5 * (-1) ** j, 0, 0)), (-0.195 + 0.026 * i + 0.013 * (j % 2), -0.013, 0.19 - 0.021 * j)) for j in range(20) for i in range(16) if j < 17 or (i % 3 == 1)]
    return BP(J(0.0, b, Z(U(*rg), "#b0b6be"), Z(TB([(-0.15, -0.008, 0.25), (-0.07, -0.014, 0.2), (0.07, -0.014, 0.2), (0.15, -0.008, 0.25)], [0.015] * 4), "#6a4a2a")))


@plate("Wolf Pelt Mantle", "Snarling wolf skin draped over the chest.", "flesh", "#6a625c", "wolf fur pelt barbarian", surf="fur", size=0.55)
def _(s):
    rng = np.random.default_rng(s)
    p = B(0.01, vest(0.03, 0.95), *[TB([(x, -0.006, z), (x * 1.08, -0.03, z - 0.04), (x * 1.1 + rng.uniform(-0.015, 0.015), -0.016, z - 0.1)], [0.024, 0.022, 0.007]) for z in (0.17, 0.08, -0.01, -0.1, -0.19) for x in np.linspace(-0.18, 0.18, 7)])
    h = B(0.012, E((0, -0.045, 0.1), (0.062, 0.05, 0.06)), TB([(0, -0.07, 0.085), (0, -0.14, 0.05)], [0.036, 0.022]), M(cone((0.044, -0.03, 0.145), (0.5, 0.1, 1), 0.07, 0.022)))
    return BP(J(0.0, p, h, Z(M(S((0.03, -0.088, 0.112), 0.0095)), "#e8b020"), Z(S((0, -0.16, 0.058), 0.0125), INK), Z(M(U(*[cone((0.016 + 0.006 * i, -0.14 + 0.024 * i, 0.035), (0, -0.1, -1), 0.03, 0.0066, 0.004) for i in range(3)])), WHITE)))


@plate("Sarcophagus Breastplate", "Lapis and gold wings spread over a scarab.", "metal", "#d8a83a", "egypt scarab gold tomb pharaoh", size=0.55)
def _(s):
    v = vest(0.026)
    w = [MP(tint(Z(q, c))) for k, (L, c, z0) in enumerate(((0.17, "#2a4ab0", 0.05), (0.13, "#2ab0a0", 0.055), (0.085, "#c83a2a", 0.058))) for q in (U(*[TR(E((0, 0, L * 0.5), (0.0145, 0.0085, L * 0.52)), (0.04, -0.015 - 0.006 * k, z0), (0, a, 0)) for a in np.linspace(0.75, 2.2, 8)]),)]
    sb = J(0.0, Z(E((0, -0.034, 0.03), (0.042, 0.026, 0.055)), "#1e8a7a"), Z(U(S((0, -0.036, 0.095), 0.021), BX((0, -0.058, 0.025), (0.003, 0.004, 0.045)), M(TB([(0.036, -0.03, 0.06), (0.07, -0.032, 0.09), (0.055, -0.032, 0.13)], [0.008, 0.0075, 0.006])), M(TB([(0.036, -0.03, 0.0), (0.066, -0.032, -0.03), (0.05, -0.032, -0.07)], [0.008, 0.0075, 0.006]))), "#e8c050"), Z(TR(disc((0, 0, 0), 0.03, 0.009, 0.004), (0, -0.034, 0.145), (PI / 2, 0, 0)), "#d8301e"))
    bd = Z(U(*[BX((0, -0.017, z), (0.2, 0.0065, 0.008), round_r=0.003) for z in (-0.12, -0.16, -0.2, -0.24)]), "#2a4ab0")
    return BP(J(0.0, v, *w, sb, bd))


@plate("Coral Reef Breastplate", "Living reef of corals, anemones and a clam.", "bone", "#d86a6a", "coral reef sea ocean alive", surf="warty", size=0.55)
def _(s):
    rng = np.random.default_rng(s)
    v = vest(0.032)
    br = []
    for x, z, a in ((-0.13, -0.18, 0.2), (0.14, -0.14, -0.25), (-0.12, 0.05, -0.1)):
        for d in (-0.6, -0.1, 0.45):
            q = [(x, -0.015, z), (x + 0.05 * math.sin(a + d), -0.034, z + 0.06), (x + 0.1 * math.sin(a + d * 1.4), -0.045, z + 0.12)]
            br.append(TB(q, [0.013, 0.0115, 0.0095]))
    an = [K((0.09 + 0.045 * x, -0.02, 0.1 + 0.045 * y), (0.09 + 0.062 * x, -0.07, 0.1 + 0.062 * y), 0.0105, 0.0088) for x, y, _ in list(RG(9, 1)) + list(RG(5, 0.45))]
    cl = J(0.0, *[Z(displace(TR(E((0, 0, 0), (0.06, 0.02, 0.045)), (0.0, -0.03, -0.09 + sg * 0.024), (sg * 0.5, 0, 0)), 0.004, lambda P: np.sin(P[:, 0] * 260)), "#e8dcc8") for sg in (-1, 1)], Z(S((0, -0.056, -0.09), 0.0135), "#f8f4ff"))
    br_ = Z(E((-0.02, -0.022, 0.14), (0.05, 0.03, 0.04)), "#e8c03a")
    return BP(J(0.0, tint(v, *[(S((x, -0.02, z), 0.03), "#3a6a7a") for x, z in zip(rng.uniform(-0.2, 0.2, 14), rng.uniform(-0.25, 0.2, 14))]), Z(U(*br), "#f0885a"), Z(U(*an), "#b06ad8"), cl, br_))


@plate("Stitched Flesh Plate", "Mismatched hides sewn together with thick cord.", "flesh", "#a8886a", "stitched skin horror patchwork", surf="skin", size=0.55)
def _(s):
    f = poly2(SO(VEST_, 2))
    reg_ = [(-0.1, 0.14, "#8a9a6a"), (0.1, 0.12, "#c89a80"), (-0.02, -0.02, "#7a6a80"), (-0.14, -0.14, "#c0a070"), (0.12, -0.13, "#8a7060"), (0.02, -0.24, "#a8b088")]
    d = lambda P: np.sort(np.stack([np.hypot(P[:, 0] - x, P[:, 2] - z) for x, z, _ in reg_], 0), 0)  # noqa: E731
    v = displace(vest(0.034), 0.006, lambda P: np.clip((d(P)[1] - d(P)[0]) / 0.02, 0, 1) * 1.6 - 1)
    pt = [(Shape(lambda P, i=i: (np.hypot(P[:, 0] - reg_[i][0], P[:, 2] - reg_[i][1]) - np.min([np.hypot(P[:, 0] - a, P[:, 2] - b) for j, (a, b, _) in enumerate(reg_) if j != i], 0)) * 0.5, v3((-0.3, -0.05, -0.35)), v3((0.3, 0.05, 0.35))), reg_[i][2]) for i in range(6)]
    st = []
    for i in range(6):
        for j in range(i):
            a, b = np.array(reg_[i][:2], float), np.array(reg_[j][:2], float)
            m, n = (a + b) / 2, (b - a) / np.linalg.norm(b - a)
            t = np.array([-n[1], n[0]])
            for k in np.linspace(-0.09, 0.09, 6):
                q = m + t * k
                near = sorted((np.hypot(*(q - np.array(r_[:2]))), u) for u, r_ in enumerate(reg_))[:2]
                if {near[0][1], near[1][1]} == {i, j} and f(np.array([q[0]]), np.array([q[1]]))[0] < -0.015:
                    e0, e1 = q - n * 0.02, q + n * 0.02
                    st.append(TB([(e0[0], -0.014, e0[1]), (q[0], -0.027, q[1]), (e1[0], -0.014, e1[1])], [0.0055] * 3))
    return BP(J(0.0, tint(v, *pt), Z(U(*st), "#1e1a1a")))


@plate("Royal Peacock Vest", "Iridescent plumes fan across the breast.", "flesh", "#1e5a8a", "peacock feather royal bird", size=0.55)
def _(s):
    out = [vest(0.024)]
    ey_ = []
    for j, z in enumerate((0.17, 0.09, 0.01, -0.07, -0.15)):
        for x in np.linspace(-0.17, 0.17, 5 if j % 2 else 6):
            c = (float(x), -0.012 - 0.004 * j * 0 - 0.006 * (4 - j) * 0.5, z - 0.02)
            out.append(TR(E((0, 0, 0), (0.04, 0.0095, 0.066)), c, (0.1, x * 1.2, 0)))
            e = (c[0], c[1] - 0.008, c[2] - 0.028)
            ey_ += [(E(e, (0.026, 0.02, 0.03)), "#c8a03a"), (E(e, (0.019, 0.02, 0.022)), "#2ac0a8"), (E((e[0], e[1], e[2] + 0.004), (0.011, 0.02, 0.012)), "#1a1a5a")]
    return BP(J(0.0, tint(displace(U(*out), 0.0016, lambda P: np.sin((P[:, 2] + np.abs(P[:, 0]) * 0.5) * 500)), *ey_), Z(M(TB([(0.03, -0.02, 0.2), (0.1, -0.02, 0.2), (0.16, -0.01, 0.25)], [0.013] * 3)), GOLD)))


@plate("Reactor Core Harness", "Glowing power core held by hazard-striped struts.", "metal", "#4a5058", "reactor energy core scifi glow", size=0.55)
def _(s):
    c = J(0.0, Z(TR(U(TO((0, 0, 0.02), 0.078, 0.016), disc((0, 0, 0), 0.085, 0.014, 0.004)), rot=(PI / 2, 0, 0)), "#8a929c"), Z(E((0, -0.024, 0), (0.06, 0.024, 0.06)), "#5af0ff"), Z(TR(U(*[TB([(0.02 * x, 0.02 * y, 0.05), (0.075 * x, 0.075 * y, 0.032)], [0.007, 0.0075]) for x, y, _ in RG(3, 1, phase=PI / 2)], TO((0, 0, 0.05), 0.02, 0.006)), rot=(PI / 2, 0, 0)), "#2a2e34"))
    st = M(U(BX((0.125, -0.004, 0.11), (0.075, 0.014, 0.024), (0, -0.75, 0), 0.006), BX((0.125, -0.004, -0.11), (0.075, 0.014, 0.024), (0, 0.75, 0), 0.006), BX((0.14, -0.002, 0), (0.06, 0.012, 0.02), round_r=0.005)))
    hz = (Shape(lambda P: np.sin((P[:, 0] + P[:, 2]) * 190) * 0.01, v3((-0.21, -0.04, 0.06)), v3((0.21, 0.0, 0.18))), "#f0c020")
    bk = M(U(BX((0.2, 0, 0), (0.02, 0.024, 0.22), round_r=0.008), *[S((0.2, -0.026, z), 0.009) for z in (-0.18, -0.06, 0.06, 0.18)]))
    hs = Z(M(U(*[TB([(0.05, -0.02, -0.07 - 0.0 * i), (0.07 + 0.03 * i, -0.045, -0.16), (0.195, -0.02, -0.15 - 0.03 * i)], [0.0095] * 3) for i in range(2)])), "#c83a2a")
    return BP(J(0.0, tint(st, hz), bk, c, hs))


@plate("Rope and Driftwood Vest", "Castaway armour lashed from beach timber.", "bone", "#a89478", "castaway rope wood island pirate", size=0.55)
def _(s):
    rng = np.random.default_rng(s)
    lg = [displace(TB([(-0.19 + rng.uniform(-0.03, 0.02), 0, 0.17 - 0.068 * i), (0, -0.012, 0.17 - 0.068 * i + rng.uniform(-0.008, 0.008)), (0.19 + rng.uniform(-0.02, 0.03), 0, 0.17 - 0.068 * i)], [0.027, 0.033, 0.026]), 0.0025, ridge_pattern((0, 0.4, 1), 0.012, 2)) for i in range(7)]
    rp = [TO((x, 0, 0.17 - 0.068 * i), 0.037, 0.0085, (0, PI / 2 + 0.25 * (-1) ** i, 0)) for i in range(7) for x in (-0.115, 0.115)] + [TB([(x, -0.03, 0.2), (x, -0.036, -0.27)], [0.0095, 0.0095]) for x in (-0.115, 0.115)]
    sh_ = [Z(V(TR(displace(E((0, 0, 0), (0.034, 0.012, 0.03)), 0.0035, lambda P: np.sin(np.arctan2(P[:, 0], P[:, 2] + 0.02) * 14)), (0.0, -0.045, 0.1)), 0.001, S((0, 0, -9), 0.01)), "#f0c8b8"), Z(TR(SL(SO(star(5, 0.045, 0.021), 2), 0.02, 0.007), (0.02, -0.043, -0.1), (0, 0.4, 0)), "#e8783a")]
    return BP(J(0.0, U(*lg), Z(U(*rp), "#d8c08a"), *sh_))


@plate("Jester Motley Tabard", "Diamond-checked quilt with bells along the hem.", "flesh", "#c82a3a", "jester motley fool bells diamond", size=0.55)
def _(s):
    o = [(-0.15, 0.25), (-0.07, 0.2), (0.07, 0.2), (0.15, 0.25), (0.2, 0.2), (0.2, -0.16), (0.12, -0.27), (0.05, -0.17), (0, -0.28), (-0.05, -0.17), (-0.12, -0.27), (-0.2, -0.16), (-0.2, 0.2)]
    q = lambda P: (np.abs((P[:, 0] / 0.09 + 0.5) % 1 - 0.5) + np.abs((P[:, 2] / 0.13 + 0.5) % 1 - 0.5))  # noqa: E731
    v = displace(SL(o, 0.032, 0.01), 0.005, lambda P: np.clip(np.abs(q(P) - 0.5) / 0.09, 0, 1) * 1.5 - 1)
    dm = (Shape(lambda P: (q(P) - 0.5) * 0.045, v3((-0.22, -0.05, -0.3)), v3((0.22, 0.05, 0.3))), "#f0c83a")
    hf = (Shape(lambda P: np.maximum((0.5 - q(P)) * 0.045, P[:, 0]), v3((-0.22, -0.05, -0.3)), v3((0.0, 0.05, 0.3))), "#2a6a4a")
    bl = Z(U(*[B(0.002, S((x, -0.012, z - 0.012), 0.0185), TO((x, -0.012, z - 0.012), 0.0185, 0.0035)) for x, z in ((-0.12, -0.27), (0, -0.28), (0.12, -0.27))]), GOLD)
    cl = Z(U(*[TR(SL([(-0.034, 0.02), (0.034, 0.02), (0, -0.075)], 0.02, 0.005), (0.14 * math.sin(a), -0.024, 0.27 - 0.075 * math.cos(a)), (0, -a, 0)) for a in np.linspace(-1.1, 1.1, 5)]), "#f4ecd8")
    return BP(J(0.0, tint(v, dm, hf), bl, cl))


@plate("Dreadnought Tank Plate", "Riveted hull front with a hatch and gun port.", "metal", "#5a6648", "tank war military hull heavy", size=0.55)
def _(s):
    b = U(BX((0, 0.0, 0.08), (0.2, 0.024, 0.13), round_r=0.01), TR(BX((0, 0, 0), (0.2, 0.024, 0.09), round_r=0.01), (0, 0.004, -0.13), (0.2, 0, 0)))
    b = cut(b, 0.002, BX((0.09, -0.03, 0.12), (0.055, 0.014, 0.011)), INK)
    g = Z(U(TR(E((0, 0, 0), (0.06, 0.05, 0.05)), (-0.08, -0.02, 0.06)), V(C((-0.08, -0.05, 0.06), (-0.08, -0.2, 0.06), 0.021, 0.004), 0.001, C((-0.08, -0.15, 0.06), (-0.08, -0.3, 0.06), 0.012)), C((-0.08, -0.17, 0.06), (-0.08, -0.2, 0.06), 0.027, 0.004)), "#3a4230")
    rv = U(*[S((sg * x, -0.025, z), 0.0095) for sg in (-1, 1) for x, z in ((0.18, 0.19), (0.18, 0.08), (0.18, -0.02), (0.1, 0.19), (0.03, 0.19))])
    tk = Z(U(*[BX((x, -0.034, -0.15), (0.017, 0.014, 0.07), (0.2, 0, 0), 0.005) for x in np.linspace(-0.17, 0.17, 9)]), "#2a2c28")
    sr = [(TR(SL(star(5, 0.04, 0.016), 0.09), (0.09, -0.02, 0.03)), "#e8e4d0")]
    return BP(J(0.0, tint(U(b[0], rv), *b[1], *sr), g, tk, Z(BX((0.09, -0.03, 0.145), (0.062, 0.014, 0.0095), round_r=0.003), "#3a4230")))


@plate("Beaded Bone Hairpipe Vest", "Long bone beads strung in ladder rows.", "bone", "#e8dcc0", "bone beads tribal feather", size=0.55)
def _(s):
    b = [K((sg * 0.014, -0.002, z), (sg * 0.13, -0.002, z), 0.0145, 0.0105) for sg in (-1, 1) for z in np.linspace(0.19, -0.23, 14)]
    lt = Z(U(*[BX((x, -0.002, -0.02), (0.012, 0.018, 0.235), round_r=0.004) for x in (-0.145, 0, 0.145)]), "#6a3a20")
    bd = [Z(U(*[S((x, -0.022, z), 0.0095) for x in (-0.145, 0, 0.145) for z in np.linspace(0.19 - 0.03 * k, -0.23 + 0.03 * k, 7)]), c) for k, c in ((0, "#2a9ac0"),)]
    fr = Z(M(U(*[TB([(0.145, 0, -0.24), (0.15 + 0.012 * i, -0.01, -0.29), (0.14 + 0.02 * i, 0, -0.33 - 0.008 * i)], [0.007, 0.0065, 0.005]) for i in range(-1, 2)])), "#8a5a34")
    dk = Z(TR(U(TO((0, 0, 0), 0.034, 0.008), disc((0, 0, 0), 0.034, 0.006)), (0, -0.028, 0.06), (PI / 2, 0, 0)), "#d8a03a")
    return BP(J(0.0, U(*b), lt, *bd, fr, dk, straps("#6a3a20")))


@plate("Ice Hockey Goalie Pad", "Overstuffed padded chest guard with clip buckles.", "flesh", "#f0f0ec", "hockey sport pad goalie winter", size=0.55)
def _(s):
    p = [M(E((0.09, 0, 0.13), (0.085, 0.04, 0.075))), BX((0, -0.004, 0.03), (0.16, 0.034, 0.034), round_r=0.03), BX((0, -0.004, -0.045), (0.165, 0.034, 0.034), round_r=0.03), BX((0, -0.004, -0.12), (0.155, 0.034, 0.034), round_r=0.03), BX((0, -0.004, -0.195), (0.13, 0.034, 0.034), round_r=0.03), M(E((0.21, 0.01, 0.17), (0.05, 0.05, 0.065)))]
    st = [(BX((0, 0, -0.045), (0.3, 0.1, 0.02)), "#c8202a"), (BX((0, 0, 0.13), (0.3, 0.1, 0.012)), "#1c3a8a"), (M(E((0.215, -0.02, 0.17), (0.05, 0.05, 0.03))), "#1c3a8a")]
    sp = Z(U(M(BX((0.075, -0.036, -0.08), (0.011, 0.0065, 0.15), round_r=0.003)), M(BX((0.075, -0.042, 0.04), (0.02, 0.0085, 0.014), round_r=0.004))), INK)
    return BP(J(0.0, tint(U(*p), *st), sp))


@plate("Spider Brood Plate", "Black carapace with egg sacs and a red hourglass.", "chitin", "#1e1a20", "spider brood web egg horror", surf="chitin", size=0.55)
def _(s):
    b = B(0.012, vest(0.028), E((0, -0.02, -0.03), (0.1, 0.05, 0.13)))
    hg = (U(*[TR(SL([(-0.03, sg * 0.055), (0.03, sg * 0.055), (0.006, 0), (-0.006, 0)], 0.3), (0, 0, -0.03)) for sg in (-1, 1)]), "#e0201e")
    lg = M(U(*[TB([(0.07, -0.03, 0.06 - 0.05 * i), (0.15, -0.075, 0.12 - 0.075 * i), (0.215, -0.03, 0.09 - 0.1 * i)], [0.013, 0.011, 0.006]) for i in range(4)]))
    eg = Z(U(*[S((x, -0.02, z), r) for x, z, r in ((-0.13, 0.17, 0.026), (-0.09, 0.19, 0.021), (-0.1, 0.15, 0.021), (0.12, -0.2, 0.026), (0.08, -0.22, 0.021), (0.14, 0.17, 0.021), (0.1, 0.18, 0.024))]), "#e8e4d4")
    ey_ = Z(M(U(S((0.016, -0.05, 0.11), 0.0115), S((0.036, -0.036, 0.115), 0.0085), S((0.012, -0.045, 0.133), 0.007))), "#d82a2a")
    return BP(J(0.0, tint(b, hg), lg, eg, ey_, S((0, -0.02, 0.105), 0.04)))


@plate("Stained Glass Rose Plate", "Leaded rose window worn as a breastplate.", "metal", "#2a2c32", "stained glass cathedral rose window", size=0.5)
def _(s):
    c = ("#d8303a", "#2a6ad0", "#f0b82a", "#2aa05a", "#8a3ac0")
    ld = [TR(TO((0, 0, 0), r, 0.0105), rot=(PI / 2, 0, 0)) for r in (0.055, 0.135, 0.215)] + [TB([(0.055 * x, 0, 0.055 * y), (0.215 * x, 0, 0.215 * y)], [0.0085, 0.0085]) for x, y, _ in RG(12, 1)] + [TR(TO((0, 0, 0), 0.03, 0.0075), (0.175 * x, 0, 0.175 * y), (PI / 2, 0, 0)) for x, y, _ in RG(12, 1, phase=PI / 12)]
    gl = TR(disc((0, 0, 0), 0.215, 0.009, 0.002), rot=(PI / 2, 0, 0))
    pz = []
    for i in range(12):
        a = lambda P, i=i: np.abs((np.arctan2(P[:, 2], P[:, 0]) - (i + 0.5) * PI / 6 + PI) % (2 * PI) - PI) - PI / 12  # noqa: E731
        for k, (r0, r1) in enumerate(((0.055, 0.135), (0.135, 0.22))):
            pz.append((Shape(lambda P, a=a, r0=r0, r1=r1: np.maximum(a(P) * 0.1, np.abs(np.hypot(P[:, 0], P[:, 2]) - (r0 + r1) / 2) - (r1 - r0) / 2), v3((-0.22, -0.02, -0.22)), v3((0.22, 0.02, 0.22))), c[(i + 2 * k) % (3 if k else 2) + (2 if k else 0)]))
    pz += [(S((0, 0, 0), 0.055), c[2])] + [(S((0.175 * x, 0, 0.175 * y), 0.03), "#f4e8a0") for x, y, _ in RG(12, 1, phase=PI / 12)]
    return BP(J(0.0, (gl, pz), Z(U(*ld, S((0, -0.006, 0), 0.018)), "#2a2c32")))


@plate("Hedge Knight Topiary Mail", "Clipped green hedge in the shape of a heart.", "flesh", "#3a7a2e", "hedge topiary leaf garden heart", size=0.5)
def _(s):
    o = SO([(0, 0.14), (0.09, 0.22), (0.2, 0.18), (0.22, 0.05), (0.12, -0.12), (0, -0.25), (-0.12, -0.12), (-0.22, 0.05), (-0.2, 0.18), (-0.09, 0.22)], 4)
    b = displace(SL(o, 0.08, 0.036), 0.01, cell_pattern(0.02, s, 0.9))
    rs = []
    for x, z in ((-0.1, 0.1), (0.1, 0.06), (0.0, -0.09), (-0.04, 0.0), (0.12, 0.15)):
        q = displace(S((x, -0.045, z), 0.024), 0.004, lambda P, x=x, z=z: np.sin(np.arctan2(P[:, 2] - z, P[:, 0] - x) * 3 + np.hypot(P[:, 0] - x, P[:, 2] - z) * 420))
        rs.append(Z(q, "#e84a6a"))
    bd = Z(B(0.006, E((0.05, -0.055, 0.17), (0.024, 0.02, 0.018)), S((0.026, -0.066, 0.185), 0.0135), cone((0.07, -0.055, 0.17), (1, 0, 0.5), 0.05, 0.011)), "#3a8ad8")
    return BP(J(0.0, b, *rs, bd, Z(cone((0.014, -0.074, 0.185), (-1, -0.4, 0), 0.02, 0.006, 0.004), "#f0a02a")))


@plate("Vault Door Breastplate", "Bank-grade steel with a spoked wheel and bolts.", "metal", "#8a929c", "vault safe bank lock steel", size=0.5)
def _(s):
    F_ = lambda q: TR(q, rot=(PI / 2, 0, 0))  # noqa: E731
    b = F_(U(disc((0, 0, 0), 0.21, 0.024, 0.008), V(disc((0, 0, 0.024), 0.2, 0.013, 0.004), 0.002, disc((0, 0, 0.034), 0.155, 0.013))))
    bt = Z(F_(U(*[S((0.178 * x, 0.178 * y, 0.036), 0.0125) for x, y, _ in RG(16, 1)])), "#5a6068")
    wh = Z(F_(U(TO((0, 0, 0.066), 0.08, 0.0115), disc((0, 0, 0.055), 0.024, 0.024, 0.005), *[TB([(0, 0, 0.066), (0.108 * x, 0.108 * y, 0.066)], [0.0105, 0.0095]) for x, y, _ in RG(5, 1, phase=0.3)], *[S((0.112 * x, 0.112 * y, 0.066), 0.0155) for x, y, _ in RG(5, 1, phase=0.3)])), BRASS)
    pn = Z(M(C((0.19, 0, 0.07), (0.25, 0, 0.07), 0.017, 0.004)), "#c8ccd2")
    p2 = Z(M(C((0.19, 0, -0.07), (0.25, 0, -0.07), 0.017, 0.004)), "#c8ccd2")
    dl = J(0.0, Z(F_(disc((0.0, -0.13, 0.03), 0.03, 0.013, 0.003)), INK), Z(BX((0, -0.045, -0.118), (0.0035, 0.004, 0.011)), WHITE))
    return BP(J(0.0, b, bt, wh, pn, p2, dl))


@plate("Sunburst Aztec Pectoral", "Turquoise sun disc with stepped gold rays.", "metal", "#d8a02e", "aztec sun turquoise gold temple", size=0.5)
def _(s):
    F_ = lambda q: TR(q, rot=(PI / 2, 0, 0))  # noqa: E731
    ry = []
    for i, (x, y, _) in enumerate(RG(16, 1)):
        L = 0.235 if i % 2 == 0 else 0.19
        ry.append(TR(SL([(-0.024, 0.1), (0.024, 0.1), (0.024, L - 0.05), (0.014, L - 0.05), (0.014, L - 0.02), (0, L), (-0.014, L - 0.02), (-0.014, L - 0.05), (-0.024, L - 0.05)], 0.024, 0.004), rot=(0, i * PI / 8, 0)))
    b = J(0.0, U(*ry), F_(disc((0, 0, 0.01), 0.135, 0.017, 0.005)), Z(F_(displace(disc((0, 0, 0.022), 0.122, 0.01, 0.003), 0.003, cell_pattern(0.024, s, 0.3))), "#2ab0a8"))
    f = J(0.0, Z(F_(U(disc((0, 0, 0.034), 0.075, 0.013, 0.005))), "#d8a02e"), Z(F_(U(*[BX((sg * 0.026, 0.018, 0.047), (0.016, 0.009, 0.007), round_r=0.003) for sg in (-1, 1)], BX((0, -0.034, 0.047), (0.03, 0.0125, 0.007), round_r=0.003))), "#7a1c1a"), Z(U(BX((0, -0.054, 0.0), (0.009, 0.013, 0.024), round_r=0.004), F_(TO((0, 0, 0.044), 0.068, 0.007)), *[BX((-0.018 + 0.012 * i, -0.056, -0.034), (0.0042, 0.004, 0.009)) for i in range(4)], BX((0, -0.045, -0.063), (0.009, 0.013, 0.021), round_r=0.004)), "#f0cc6a"))
    return BP(J(0.0, b, f))


@plate("Parachute Harness Rig", "Webbing, buckles, a reserve pack and a rip cord.", "flesh", "#6a6a44", "parachute harness military webbing", size=0.55)
def _(s):
    w = M(U(BX((0.1, -0.002, 0.09), (0.02, 0.0125, 0.18), (0, 0.12, 0), 0.004), BX((0.13, -0.002, -0.18), (0.02, 0.0125, 0.12), (0, -0.35, 0), 0.004)))
    w = U(w, BX((0, -0.008, 0.11), (0.12, 0.011, 0.018), round_r=0.004), BX((0, -0.008, -0.2), (0.19, 0.011, 0.02), round_r=0.004))
    pk = Z(displace(BX((0, -0.045, -0.05), (0.1, 0.055, 0.085), round_r=0.03), 0.004, wave_noise(s, 40, 2, 8)), "#8a8a5a")
    fl = Z(U(BX((0, -0.1, -0.05), (0.034, 0.008, 0.088), round_r=0.003), BX((0, -0.104, -0.05), (0.018, 0.0085, 0.013), round_r=0.003)), "#4a4a2e")
    bk = Z(U(M(U(BX((0.1, -0.021, 0.18), (0.028, 0.0095, 0.02), round_r=0.004), BX((0.13, -0.021, -0.16), (0.028, 0.0095, 0.018), round_r=0.004))), TR(TO((0, 0, 0), 0.028, 0.0085, (PI / 2, 0, 0)), (0, -0.026, 0.11))), "#b8bec6")
    rc = Z(U(TB([(-0.1, -0.024, 0.06), (-0.12, -0.04, 0.02)], [0.0075, 0.0075]), TR(TO((0, 0, 0), 0.024, 0.0078, (PI / 2, 0, 0)), (-0.124, -0.042, -0.012))), "#e0201e")
    return BP(J(0.0, w, pk, fl, bk, rc))


# ================================================================== PAULDRONS


@shoulder("Layered Samurai Sode", "Hanging lacquered boards tied with blue cord.", "metal", "#7a1a20", "samurai shoulder lacquer cord")
def _(s):
    b = [TR(BX((0, 0, 0), (0.12, 0.012, 0.034), round_r=0.005), (0, -0.03 + 0.006 * i, 0.11 - 0.052 * i), (0.2, 0, 0)) for i in range(5)]
    c = Z(U(*[BX((x, -0.042 + 0.006 * i, 0.115 - 0.052 * i), (0.0065, 0.0055, 0.018), round_r=0.002) for i in range(5) for x in np.linspace(-0.095, 0.095, 8)]), "#2a4aa0")
    t = Z(U(BX((0, -0.036, 0.155), (0.125, 0.017, 0.013), round_r=0.006), *[S((x, -0.054, 0.155), 0.01) for x in (-0.09, 0, 0.09)]), GOLD)
    return J(0.0, U(*b, E((0, 0.02, 0.05), (0.1, 0.045, 0.1))), c, t)


@shoulder("Screaming Skull Pauldron", "Horned beast skull clamped over the shoulder.", "bone", "#dccfae", "skull shoulder bone horned", surf="bone")
def _(s):
    k = skull((0, -0.045, 0.02), s=1.9)
    h = Z(M(BZ((0.07, -0.03, 0.08), (0.15, -0.04, 0.1), (0.19, -0.05, 0.16), (0.16, -0.06, 0.22), 0.024, 0.008, 9)), "#6a5a44")
    d = Z(clip_plane(E((0, 0.05, 0), (0.12, 0.09, 0.13)), (0, 0.05, 0), (0, -1, 0)), "#4a3a30")
    return J(0.0, d, k, h)


@shoulder("Spiked Ball Pauldron", "Half a morning star bolted to a round plate.", "metal", "#6a7078", "spike shoulder mace punk")
def _(s):
    d = V(clip_plane(S((0, 0.04, 0), 0.12), (0, 0.045, 0), (0, -1, 0)), 0.002, S((0, 0.06, 0), 0.09))
    sp = Z(U(*[cone(T(v3((0, 0.04, 0)) + v3((x, -z, y)) * 0.115), (x, -z, y), 0.085, 0.024) for x, y, z in fib(15, 0.15)]), "#c8ccd2")
    r = Z(TR(TO((0, 0, 0), 0.122, 0.0145), (0, 0.036, 0), (PI / 2, 0, 0)), "#3a3e44")
    return J(0.0, d, sp, r, C((0, 0.03, 0), (0, 0.045, 0), 0.115))


@shoulder("Seashell Pauldron", "Giant ribbed scallop with a pearl clasp.", "bone", "#f0c0a8", "shell scallop shoulder sea mermaid pearl")
def _(s):
    o = SO([(0, -0.11)] + [(0.16 * math.sin(a), -0.02 + 0.15 * math.cos(a)) for a in np.linspace(-1.75, 1.75, 11)][::-1], 3)
    sh_ = warp(SL(o, 0.03, 0.01), lambda P: np.stack([P[:, 0], P[:, 1] + 0.05 - 2.6 * (P[:, 0] ** 2 + P[:, 2] ** 2), P[:, 2]], 1), 0.09)
    sh_ = displace(sh_, 0.009, lambda P: np.abs(np.sin(np.arctan2(P[:, 0], P[:, 2] + 0.115) * 11)) * 1.6 - 0.9)
    bd = [(Shape(lambda P, r=r: np.abs(np.hypot(P[:, 0], P[:, 2] + 0.115) - r) - 0.008, v3((-0.2, -0.1, -0.12)), v3((0.2, 0.1, 0.2))), "#d87a7a") for r in (0.1, 0.16, 0.215)]
    return J(0.004, tint(sh_, *bd), M(BX((0.034, -0.04, -0.11), (0.034, 0.014, 0.018), round_r=0.006)), Z(S((0, -0.066, -0.105), 0.021), "#f8f4ff"))


@shoulder("Falcon Wing Pauldron", "Steel feathers sweep up from the shoulder.", "metal", "#a8b0bc", "wing falcon shoulder feather steel")
def _(s):
    f = [TR(SL(SO([(-0.02, 0), (0.022, 0), (0.03, 0.09 + 0.02 * i), (0, 0.15 + 0.03 * i), (-0.02, 0.09 + 0.02 * i)], 2), 0.016, 0.005), (-0.075 + 0.036 * i, -0.02 - 0.007 * i, -0.02 + 0.012 * i), (0.05, 0.25 + 0.17 * i, 0)) for i in range(5)]
    d = clip_plane(E((0, 0.04, -0.01), (0.12, 0.09, 0.1)), (0, 0.04, 0), (0, -1, 0))
    hd = Z(B(0.006, E((-0.07, -0.07, 0.03), (0.034, 0.04, 0.034)), BZ((-0.07, -0.1, 0.035), (-0.07, -0.14, 0.035), (-0.07, -0.145, 0.01), (-0.07, -0.135, -0.005), 0.018, 0.006, 7)), GOLD)
    return J(0.0, displace(U(*f), 0.0015, lambda P: np.sin(P[:, 2] * 300 + P[:, 0] * 200)), d, hd, Z(M(S((0.0, 0, -9), 0.01)), GOLD) if False else Z(U(S((-0.045, -0.095, 0.045), 0.008), S((-0.095, -0.095, 0.045), 0.008)), "#d82a2a"))


@shoulder("Log Stump Pauldron", "Hollow log with rings, moss and a peeping owl.", "bone", "#7a5a3a", "log wood stump owl forest", surf="bark")
def _(s):
    lg = V(TR(C((0, 0, -0.1), (0, 0, 0.1), 0.105, 0.012), (0, 0.02, 0.0), (0, PI / 2, 0)), 0.004, BX((0, 0.12, 0), (0.2, 0.06, 0.2)))
    en = [(C((-0.12, 0.02, 0), (-0.098, 0.02, 0), 0.09), "#d8b080"), (C((0.098, 0.02, 0), (0.12, 0.02, 0), 0.09), "#d8b080")] + [(TR(TO((0, 0, 0), r, 0.005), (x, 0.02, 0), (0, PI / 2, 0)), "#8a5a30") for x in (-0.1, 0.1) for r in (0.03, 0.055, 0.08)]
    b = cut(tint(lg, *en), 0.006, S((0.0, -0.085, 0.01), 0.045), "#1c120a")
    ow = J(0.0, Z(E((0, -0.066, 0.005), (0.034, 0.024, 0.036)), "#a8805a"), Z(M(S((0.0135, -0.088, 0.018), 0.0115)), "#f8d83a"), Z(M(S((0.0135, -0.098, 0.018), 0.0055)), INK), Z(cone((0, -0.088, 0.008), (0, -0.7, -1), 0.018, 0.006, 0.0035), "#e8a02a"))
    ms = Z(displace(E((-0.03, 0.02, 0.105), (0.066, 0.07, 0.018)), 0.005, wave_noise(s, 90, 2, 8)), "#6a9a3a")
    return J(0.0, b, ow, ms, TB([(0.06, -0.05, 0.08), (0.1, -0.09, 0.14)], [0.018, 0.009]))


@shoulder("Exhaust Pipe Pauldron", "Engine block shoulder belching from three pipes.", "metal", "#8a4a2a", "engine exhaust pipe punk machine")
def _(s):
    b = BX((0, 0.01, -0.01), (0.11, 0.055, 0.08), round_r=0.014)
    fn = U(*[BX((0, -0.03, -0.075 + 0.026 * i), (0.115, 0.045, 0.0065), round_r=0.002) for i in range(6)])
    pp = Z(U(*[V(TB([(x, -0.03, 0.06), (x, -0.05, 0.12), (x * 1.3, -0.02, 0.17), (x * 1.5, 0.02, 0.215 + 0.02 * i)], [0.021, 0.021, 0.021, 0.024]), 0.001, S((x * 1.5, 0.026, 0.235 + 0.02 * i), 0.021)) for i, x in enumerate((-0.065, 0.0, 0.065))]), "#c8ccd2")
    bt = Z(U(*[S((sg * 0.09, -0.078, z), 0.0105) for sg in (-1, 1) for z in (-0.06, 0.045)], TB([(-0.1, -0.08, 0.0), (0, -0.09, 0.01), (0.1, -0.08, -0.01)], [0.0095] * 3)), "#2a2c30")
    return J(0.0, b, Z(fn, "#5a5e66"), pp, bt)


@shoulder("Crystal Outcrop Pauldron", "Violet shards burst from a cracked stone cap.", "bone", "#5a5860", "crystal stone shoulder magic", surf="stone")
def _(s):
    d = clip_plane(E((0, 0.04, 0), (0.13, 0.1, 0.12)), (0, 0.045, 0), (0, -1, 0))
    rng = np.random.default_rng(s)
    cs = []
    for x, y, z in fib(13, 0.35):
        L = rng.uniform(0.07, 0.17)
        p = TR(lathe([(0, 0), (0.021, 0), (0.024, L * 0.7), (0, L)], 0.002), (0.1 * x, 0.03 - 0.08 * z, 0.09 * y), aim((x * 0.9, -z, y * 0.9 + 0.35)))
        cs.append(p)
    return J(0.0, d, Z(U(*cs), "#a85af0"))


# ==================================================================== HELMETS


@gear("Kabuto War Helmet", "Ridged bowl, flared neck guard and gold crescent.", "metal", "#2a2c3a", "samurai kabuto helmet crescent warrior")
def _(s):
    d = displace(dome(0.165, 0.18, 0.19), 0.004, lambda P: np.abs(np.sin(np.arctan2(P[:, 1], P[:, 0]) * 12)) * 1.6 - 0.8)
    ng = clip_plane(U(*[V(lathe([(0.165 + 0.024 * i, 0.03 - 0.034 * i), (0.205 + 0.024 * i, 0.0 - 0.034 * i), (0.21 + 0.024 * i, 0.01 - 0.034 * i), (0.165 + 0.024 * i, 0.045 - 0.034 * i)], 0.004), 0.001, S((0, 0, -9), 0.01)) for i in range(3)]), (0, -0.075, 0), (0, 1, 0))
    br = Z(TR(E((0, 0, 0), (0.15, 0.085, 0.013)), (0, -0.15, 0.02), (0.35, 0, 0)), "#7a1a20")
    cr = Z(TR(SL(SO([(-0.17, 0.2), (-0.13, 0.08), (0, 0.01), (0.13, 0.08), (0.17, 0.2), (0.09, 0.1), (0, 0.055), (-0.09, 0.1)], 4), 0.017, 0.004), (0, -0.19, 0.08), (0.12, 0, 0)), GOLD)
    c2 = Z(U(S((0, 0, 0.215), 0.021), S((0, -0.196, 0.115), 0.018), M(TB([(0.16, -0.08, 0.02), (0.21, -0.1, 0.04), (0.23, -0.1, 0.075)], [0.018, 0.016, 0.009]))), "#c8302c")
    return J(0.0, d, ng, br, cr, c2)


@gear("Shark Goalie Mask", "Blue cage mask painted with a toothy shark grin.", "bone", "#2a5a8a", "hockey mask cage sport helmet")
def _(s):
    d = dome(0.165, 0.18, 0.2, z0=-0.09)
    b = cut(d, 0.004, M(E((0.055, -0.17, 0.04), (0.045, 0.08, 0.026))), INK)
    h = cut(b, 0.002, U(*[C((sg * x, -0.3, z), (sg * x, -0.05, z), 0.0085) for sg in (-1, 1) for x, z in ((0.115, 0.0), (0.125, -0.02))]), INK)
    cg = Z(U(*[TB([(0.17 * math.sin(a), -0.188 * math.cos(a), z) for a in np.linspace(-0.75, 0.75, 9)], [0.007] * 9) for z in (0.03, 0.055)], *[TB([fy(d, x, 0.0, -0.007), fy(d, x, 0.04, -0.01), fy(d, x, 0.09, -0.007)], [0.007] * 3) for x in (-0.09, -0.045, 0.045, 0.09)]), "#5a5e66")
    tt = [(TR(SL([(-0.016, 0), (0.016, 0), (0, -0.034)], 0.4), (x, -0.2, -0.045)), "#f8f8f4") for x in np.linspace(-0.08, 0.08, 6)]
    return J(0.0, tint(h, *tt), cg, Z(clip_plane(TO((0, 0, 0.05), 0.182, 0.0115, (-0.1, 0, 0)), (0, -0.05, 0), (0, 1, 0)), INK))


@gear("Sallet and Bevor", "Sleek swept steel with a single eye slot.", "metal", "#b0b8c2", "sallet knight helmet medieval steel")
def _(s):
    o = B(0.02, E((0, 0, 0.03), (0.165, 0.185, 0.18)), E((0, 0.14, -0.015), (0.12, 0.16, 0.034), (-0.25, 0, 0)))
    b = clip_plane(V(o, 0.002, E((0, 0, 0.02), (0.143, 0.163, 0.165))), (0, 0, -0.045), (0, 0.2, 1), 0.002)
    b = cut(b, 0.003, intersect(TO((0, -0.0, 0.04), 0.17, 0.0125), BX((0, -0.2, 0.04), (0.14, 0.13, 0.05))), INK)
    rd = TB([(0, -0.185, 0.075), (0, -0.11, 0.185), (0, 0.02, 0.215), (0, 0.15, 0.13), (0, 0.27, -0.01)], [0.011, 0.014, 0.014, 0.012, 0.007])
    bv = clip_plane(V(E((0, -0.02, -0.06), (0.155, 0.185, 0.12)), 0.002, E((0, 0, -0.05), (0.137, 0.165, 0.13))), (0, -0.0, -0.012), (0, -0.35, -1), 0.002)
    bv = clip_plane(bv, (0, 0.05, 0), (0, -1, 0))
    return J(0.0, U(b[0], rd), (S((0, 0, 0.0), 0.0001), b[1]) if False else (bv, b[1]), Z(M(U(S((0.165, -0.03, 0.02), 0.014), *[S(sx(o, y, -0.0, 0.0), 0.0085) for y in (0.04, 0.09)])), BRASS))


@gear("Crowned King Helm", "Iron cap ringed with a jewelled gold crown.", "metal", "#5a6068", "king crown jewel royal helmet")
def _(s):
    d = dome(0.158, 0.17, 0.17)
    cr = V(lathe([(0, 0.02), (0.176, 0.02), (0.196, 0.17), (0, 0.17)], 0.003), 0.001, K((0, 0, 0), (0, 0, 0.24), 0.166, 0.194))
    cr = V(cr, 0.002, *[TR(SL([(-0.036, 0.19), (0.036, 0.19), (0.0, 0.085)], 0.12, 0.002), (0.185 * math.cos(a), 0.185 * math.sin(a), 0), (0, 0, a + PI / 2)) for a in np.linspace(0, 2 * PI, 9)[:-1]])
    tp = U(*[S((0.196 * x, 0.196 * y, 0.175), 0.0145) for x, y, _ in RG(8, 1, phase=PI / 8)], TO((0, 0, 0.03), 0.178, 0.0095))
    jw = [Z(U(*[E((0.186 * x, 0.186 * y, 0.063), (0.018, 0.018, 0.018)) for i, (x, y, _) in enumerate(RG(8, 1, phase=PI / 8)) if i % 2 == k]), c) for k, c in ((0, "#d8203a"), (1, "#2a6ae0"))]
    return J(0.0, d, Z(U(cr, tp), GOLD), *jw, Z(M(TR(E((0, 0, 0), (0.014, 0.05, 0.055)), (0.158, -0.04, -0.04))), "#5a6068"))


@gear("Aviator Leather Cap", "Flying cap with goggles pushed up on the brow.", "flesh", "#6a4024", "pilot aviator goggles leather vintage", surf="skin")
def _(s):
    d = dome(0.16, 0.172, 0.18, z0=-0.03)
    fl = M(B(0.01, E((0.155, 0.0, -0.04), (0.018, 0.06, 0.085)), TB([(0.15, -0.03, -0.09), (0.12, -0.08, -0.14), (0.1, -0.1, -0.2)], [0.017, 0.013, 0.012])))
    sm = [(TB([(sg * 0.05, -0.17, 0.06), (sg * 0.055, -0.06, 0.18), (sg * 0.055, 0.08, 0.175), (sg * 0.05, 0.17, 0.05)], [0.0065] * 4), "#d8b888") for sg in (-1, 1)]
    g = [MP(MV(J(0.0, Z(U(TO((0, 0, 0.012), 0.045, 0.014), C((0, 0, -0.02), (0, 0, 0.01), 0.05, 0.004)), BRASS), Z(E((0, 0, 0.008), (0.042, 0.042, 0.014)), "#6ab0a0")), (0.057, -0.135, 0.135), aim((0.18, -1, 0.65))))]
    st = Z(U(TB([(0.182 * math.sin(a), -0.188 * math.cos(a), 0.11 - 0.05 * abs(a) / PI) for a in np.linspace(0.6, 2 * PI - 0.6, 26)], [0.0135] * 26) if False else TR(TO((0, 0, 0), 0.158, 0.0145), (0, 0.004, 0.09), (0.18, 0, 0)), C((-0.02, -0.16, 0.135), (0.02, -0.16, 0.135), 0.0095)), "#2a1c14")
    er = Z(M(TR(disc((0, 0, 0), 0.036, 0.012, 0.005), (0.176, 0.0, -0.03), (0, PI / 2, 0))), "#4a2c18")
    return J(0.0, tint(U(d, fl), *sm), *g, st, er)


@gear("Antlered Druid Hood", "Mossy hood with branching antlers and berries.", "flesh", "#4a5a34", "druid antler hood forest moss")
def _(s):
    h = displace(V(B(0.02, E((0, 0.02, 0.02), (0.165, 0.18, 0.2)), cone((0, 0.12, 0.13), (0, 1, 0.3), 0.12, 0.08, 0.02)), 0.004, E((0, -0.08, -0.01), (0.12, 0.2, 0.17))), 0.006, wave_noise(s, 22, 2, 8))
    h = clip_plane(h, (0, 0, -0.12), (0, 0, 1), 0.003)
    m = curve((0.08, 0.02, 0.17), (0.17, 0.05, 0.27), (0.32, 0.02, 0.32), (0.3, -0.04, 0.5), n=12)
    an = Z(M(U(TB(m, TP(0.022, 0.009, 12)), *[TB([m[i], T(v3(m[i]) + v3((0.01, -0.05, 0.08))), T(v3(m[i]) + v3((0.0, -0.06, 0.14)))], [0.015, 0.012, 0.007]) for i in (3, 6, 8)])), "#c8a87a")
    lf = Z(U(*[E((0.12 * math.sin(a), -0.13 - 0.02 * math.cos(a), 0.02 + 0.15 * math.cos(a)), (0.03, 0.014, 0.018), (0, a, 0.3 * i)) for i, a in enumerate(np.linspace(-1.9, 1.9, 13))]), "#6a9a34")
    br = Z(U(*[S((0.115 * math.sin(a), -0.155, 0.02 + 0.145 * math.cos(a)), 0.0125) for a in (-1.2, -0.95, 0.4, 0.6, 1.4)]), "#d82a2a")
    return J(0.0, h, an, lf, br)


@gear("Bear Hood Headdress", "Roaring bear's upper jaw frames the wearer.", "flesh", "#5a3a24", "bear hood barbarian fur shaman", surf="fur")
def _(s):
    h = V(B(0.024, E((0, 0.02, 0.05), (0.17, 0.18, 0.19)), E((0, -0.13, 0.15), (0.095, 0.11, 0.055)), M(S((0.12, 0.03, 0.2), 0.05))), 0.004, E((0, -0.02, -0.01), (0.14, 0.16, 0.15)), M(S((0.13, -0.01, 0.215), 0.028)))
    h = clip_plane(h, (0, 0, -0.13), (0, 0.3, 1), 0.003)
    pw = M(B(0.008, TB([(0.15, 0.02, -0.06), (0.14, -0.08, -0.16), (0.11, -0.12, -0.24)], [0.045, 0.04, 0.045])))
    cl = Z(M(U(*[cone((0.08 + 0.03 * i, -0.15, -0.265), (0, -0.5, -1), 0.04, 0.011, 0.005) for i in range(3)])), "#e8dcc0")
    tt = Z(M(U(cone((0.055, -0.21, 0.115), (0, -0.05, -1), 0.06, 0.014, 0.005), *[cone((0.02 + 0.0 * i, -0.23, 0.115), (0, 0, -1), 0.024, 0.009, 0.005) for i in range(1)], *[cone((0.075, -0.17 + 0.03 * i, 0.11), (0, 0, -1), 0.03, 0.01, 0.005) for i in range(2)])), "#f0e6cc")
    return J(0.0, h, pw, cl, tt, Z(E((0, -0.235, 0.17), (0.034, 0.017, 0.021)), INK), Z(M(S((0.066, -0.125, 0.21), 0.0135)), "#e8a02a"))


@gear("Steam Engineer Helm", "Brass boiler cap with gauges, valves and a stack.", "metal", "#b0803a", "steampunk brass gauge steam helmet")
def _(s):
    d = dome()
    bd = Z(U(TO((0, 0, 0.015), 0.174, 0.018), TB([(0, -0.18, 0.03), (0, -0.13, 0.17), (0, 0, 0.225), (0, 0.13, 0.17), (0, 0.18, 0.03)], [0.0145] * 5)), "#6a3a20")
    gg = J(0.0, Z(U(C((0.09, -0.13, 0.1), (0.105, -0.18, 0.12), 0.045, 0.006)), "#8a929c"), Z(C((0.105, -0.18, 0.12), (0.107, -0.186, 0.1225), 0.036), "#f4f0dc"), Z(K((0.107, -0.19, 0.122), (0.125, -0.187, 0.142), 0.0055, 0.004), "#d82a1e"))
    st = Z(V(U(C((-0.08, 0.03, 0.16), (-0.1, 0.03, 0.33), 0.034, 0.004), C((-0.099, 0.03, 0.32), (-0.102, 0.03, 0.345), 0.045, 0.005)), 0.002, C((-0.095, 0.03, 0.28), (-0.105, 0.03, 0.4), 0.026)), "#4a4e56")
    vl = Z(U(C((0.06, 0.05, 0.19), (0.075, 0.06, 0.26), 0.011), TR(U(TO((0, 0, 0), 0.034, 0.008), *[TB([(0, 0, 0), (0.034 * x, 0.034 * y, 0)], [0.007, 0.007]) for x, y, _ in RG(4, 1)]), (0.076, 0.061, 0.265), aim((0.2, 0.13, 1)))), "#c8302a")
    pp = Z(U(TB([(-0.17, -0.04, 0.05), (-0.22, -0.05, 0.1), (-0.17, 0.0, 0.2), (-0.1, 0.03, 0.22)], [0.0135] * 4), rivets([(0.186 * x, 0.186 * y, 0.02) for x, y, _ in RG(14, 1)], 0.011)), "#d8a860")
    return J(0.0, d, bd, gg, st, vl, pp)


@gear("Hoplite Bronze Helm", "Cheek guards, long nasal and a tall side crest.", "metal", "#c08a40", "hoplite greek ancient bronze crest")
def _(s):
    o = B(0.01, E((0, 0, 0.03), (0.16, 0.18, 0.185)), TB([(0, 0, -0.02), (0, 0, -0.13)], [0.15, 0.155]))
    b = clip_plane(V(o, 0.002, E((0, 0, 0.02), (0.14, 0.16, 0.165)), TB([(0, 0, -0.02), (0, 0, -0.3)], [0.133, 0.14])), (0, 0, -0.14), (0, -0.2, 1), 0.002)
    ey_ = M(TR(SL(SO([(0.022, 0.0), (0.05, 0.028), (0.105, 0.02), (0.09, -0.02), (0.045, -0.02), (0.022, -0.17), (0.0, -0.17), (0.0, -0.09), (0.014, -0.06)], 3), 0.3, 0.003), (0.0, -0.17, 0.03)))
    ey_ = U(M(E((0.066, -0.17, 0.035), (0.045, 0.09, 0.023), (0, -0.15, 0))), TR(SL([(-0.013, -0.03), (0.013, -0.03), (0.03, -0.2), (-0.03, -0.2)], 0.2), (0, -0.17, 0)))
    b = V(b, 0.004, ey_)
    ns = K((0, -0.18, 0.05), (0, -0.19, -0.05), 0.0135, 0.016)
    cr = displace(TR(SL(SO([(-0.17, 0.12), (-0.21, 0.24), (-0.1, 0.37), (0.08, 0.38), (0.22, 0.25), (0.25, 0.02), (0.18, 0.02), (0.13, 0.16), (0, 0.215), (-0.12, 0.17)], 3), 0.034, 0.01), rot=(0, 0, PI / 2)), 0.004, lambda P: np.sin(np.arctan2(P[:, 1], P[:, 2] - 0.05) * 60))
    return J(0.0, b, ns, Z(cr, "#2a3a8a"))


@gear("Welder's Mask", "Flip-down steel shield with a dark window.", "metal", "#3a4a4a", "welder mask industrial sparks tool")
def _(s):
    f = clip_plane(V(B(0.015, BX((0, -0.05, -0.02), (0.15, 0.15, 0.17), round_r=0.06)), 0.002, BX((0, -0.03, -0.02), (0.132, 0.152, 0.2), round_r=0.05)), (0, -0.01, 0), (0, -1, 0))
    wn = J(0.0, Z(BX((0, -0.2, 0.05), (0.095, 0.014, 0.05), round_r=0.006), "#22262a"), Z(BX((0, -0.212, 0.05), (0.075, 0.006, 0.032), round_r=0.003), "#2a7a4a"))
    st = Z(U(clip_plane(TO((0, 0, 0.08), 0.16, 0.014), (0, -0.03, 0), (0, 1, 0)), TB([(-0.155, 0.0, 0.08), (-0.09, 0.01, 0.2), (0.09, 0.01, 0.2), (0.155, 0.0, 0.08)], [0.014] * 4), M(TR(disc((0, 0, 0), 0.03, 0.014, 0.004), (0.165, 0, 0.08), (0, PI / 2, 0)))), "#c8a02a")
    fl = [(SL(SO([(-0.1, -0.19), (-0.07, -0.09), (-0.045, -0.13), (-0.01, -0.045), (0.02, -0.12), (0.05, -0.07), (0.1, -0.19)], 3), 0.6), "#f0761e")]
    return J(0.0, tint(f, *fl), wn, st)


@gear("Viking Spectacle Helm", "Iron cap with ringed eye guards and mail curtain.", "metal", "#7a8088", "viking norse helmet raider mail")
def _(s):
    d = dome()
    rb = Z(U(TB([(0, -0.185, 0.04), (0, -0.13, 0.17), (0, 0, 0.228), (0, 0.13, 0.17), (0, 0.18, 0.03)], [0.016] * 5), M(TB([(0.174, 0, 0.03), (0.12, 0, 0.17), (0, 0, 0.226)], [0.014] * 3)), TO((0, 0, 0.012), 0.172, 0.0185), cone((0, 0, 0.225), (0, 0, 1), 0.06, 0.02, 0.008)), BRASS)
    sp = Z(U(M(TR(TO((0, 0, 0), 0.043, 0.0125), (0.052, -0.176, -0.02), (PI / 2 - 0.05, 0, 0.3))), K((0, -0.195, 0.02), (0, -0.215, -0.07), 0.014, 0.017)), BRASS)
    ml = Z(U(*[TR(TO((0, 0, 0), 0.0165, 0.0055, (PI / 2 + 0.5 * (-1) ** j, 0, 0)), (0.17 * math.cos(a), 0.17 * math.sin(a), -0.01 - 0.026 * j), (0, 0, a + PI / 2)) for j in range(6) for a in np.linspace(-0.45, PI + 0.45, 23) + 0.07 * (j % 2)]), "#a8aeb6")
    return J(0.0, d, rb, sp, ml)


@gear("Cauldron Helmet", "Witch's pot worn upside down, still dripping.", "metal", "#2e3034", "witch cauldron potion funny helmet")
def _(s):
    c = V(TR(lathe([(0, -0.06), (0.17, -0.06), (0.2, -0.04), (0.165, -0.015), (0.2, 0.06), (0.17, 0.15), (0.09, 0.2), (0, 0.21)], 0.008)), 0.002, E((0, 0, -0.04), (0.155, 0.155, 0.2)))
    lg = U(*[cone((0.09 * x, 0.09 * y, 0.18), (x * 0.6, y * 0.6, 1), 0.08, 0.026, 0.016) for x, y, _ in RG(3, 1, phase=PI / 2)])
    hd = TB(curve((0.195, 0, -0.03), (0.3, 0.0, -0.1), (0.2, 0.2, -0.22), (-0.0, 0.24, -0.2)) + curve((0, 0.24, -0.2), (-0.2, 0.2, -0.22), (-0.3, 0, -0.1), (-0.195, 0, -0.03))[1:], [0.0095] * 31)
    dr = Z(B(0.006, *[TB([(0.17 * math.sin(a), -0.17 * math.cos(a), -0.05), (0.19 * math.sin(a), -0.19 * math.cos(a), -0.07), (0.19 * math.sin(a), -0.19 * math.cos(a), -0.07 - L)], [0.017, 0.014, 0.018]) for a, L in ((-0.8, 0.05), (-0.45, 0.02), (0.1, 0.08), (0.5, 0.03), (0.95, 0.06))], TB([(0.182 * math.sin(a), -0.182 * math.cos(a), -0.052) for a in np.linspace(-1.1, 1.2, 14)], [0.0145] * 14)), "#7ae03a")
    return J(0.0, c, lg, hd, dr, Z(U(*[S((0.196 * x, 0.196 * y, 0.03), 0.0115) for x, y, _ in RG(10, 1)]), "#5a5e64"))


@gear("Riot Visor Helmet", "Black composite shell with a clear face shield.", "obsidian", "#20242c", "riot police visor modern helmet")
def _(s):
    d = dome(0.17, 0.185, 0.2, z0=-0.05)
    v = clip_plane(clip_plane(clip_plane(shell(E((0, -0.01, -0.03), (0.185, 0.21, 0.24)), 0.017), (0, -0.05, 0), (0, -1, 0)), (0, 0, 0.09), (0, 0, -1)), (0, 0, -0.17), (0, 0, 1))
    br = Z(U(clip_plane(TO((0, 0, 0.09), 0.19, 0.017), (0, 0.01, 0), (0, -1, 0)), M(TR(disc((0, 0, 0), 0.034, 0.014, 0.004), (0.182, 0.0, 0.07), (0, PI / 2, 0)))), "#5a626e")
    st = [(BX((0, 0, 0.1), (0.022, 0.4, 0.3)), "#f0c81e")]
    ng = displace(clip_plane(V(E((0, 0.02, -0.07), (0.16, 0.18, 0.06)), 0.002, E((0, 0, -0.07), (0.135, 0.15, 0.1))), (0, 0.05, 0), (0, 1, 0)), 0.004, ridge_pattern((0, 0, 1), 0.024))
    return J(0.0, tint(d, *st), Z(v, "#a8d0e0"), br, ng)


@gear("Paper Party Crown", "Torn tissue crown out of a holiday cracker.", "flesh", "#e84a6a", "party paper crown holiday funny")
def _(s):
    n = 9
    cr = Shape(lambda P: np.maximum(np.maximum(np.abs(np.hypot(P[:, 0], P[:, 1]) - 0.17 - 0.006 * np.sin(np.arctan2(P[:, 1], P[:, 0]) * 9)) - 0.009, -P[:, 2] - 0.01), P[:, 2] - 0.13 + 0.075 * np.abs(((np.arctan2(P[:, 1], P[:, 0]) * n / (2 * PI)) % 1) * 2 - 1)) * 0.7, v3((-0.2, -0.2, -0.02)), v3((0.2, 0.2, 0.15)))
    cr = V(cr, 0.001, TR(SL([(-0.012, 0.2), (0.012, 0.2), (0, 0.04)], 0.1), (0.1, 0.14, 0), (0, 0, 0.6)))
    st = [(Shape(lambda P: np.abs(P[:, 2] - 0.02) - 0.011, v3((-0.2, -0.2, 0)), v3((0.2, 0.2, 0.05))), "#f8d83a")]
    pm = [Z(S((0.176 * math.cos(a), 0.176 * math.sin(a), 0.132), 0.0165), c) for i, a in enumerate((np.arange(n) + 0.5) * 2 * PI / n) for c in (("#f8d83a", "#4ac0e0", "#8ae05a")[i % 3],)]
    sr = Z(U(TB(helix(0.02, 0.02, 0, 0.16, 4, 50), [0.0075] * 50)), "#4ac0e0")
    return J(0.0, tint(cr, *st), *pm, (TR(sr[0], (0.17, 0.02, 0.0), (PI - 0.2, 0, 0)), [(TR(sr[1][0][0], (0.17, 0.02, 0.0), (PI - 0.2, 0, 0)), "#4ac0e0")]), Z(clip_plane(V(E((0, 0, -0.01), (0.165, 0.165, 0.05)), 0.001, E((0, 0, -0.03), (0.155, 0.155, 0.05))), (0, 0, 0), (0, 0, 1)), "#e84a6a"))


@gear("Lobster Tail Helmet", "Cavalry pot with a jointed neck guard and bars.", "metal", "#6a727e", "cavalry helmet articulated soldier")
def _(s):
    d = displace(dome(0.165, 0.18, 0.18), 0.004, lambda P: np.abs(np.sin(np.arctan2(P[:, 1], P[:, 0]) * 8)) - 0.5)
    tl = [clip_plane(V(E((0, 0.07 + 0.03 * i, -0.0 - 0.036 * i), (0.15 - 0.006 * i, 0.13, 0.05), (-0.5, 0, 0)), 0.002, E((0, 0.045 + 0.03 * i, -0.02 - 0.036 * i), (0.14 - 0.006 * i, 0.125, 0.05), (-0.5, 0, 0))), (0, 0.06, 0), (0, 1, 0)) for i in range(5)]
    pk = TR(E((0, 0, 0), (0.14, 0.09, 0.012)), (0, -0.19, 0.03), (0.15, 0, 0))
    br = Z(U(*[TB([(x, -0.24, 0.02), (x * 1.1, -0.25, -0.06), (x * 0.7, -0.2, -0.15)], [0.0095] * 3) for x in (-0.07, 0, 0.07)], TB([(-0.05, -0.2, -0.15), (0, -0.21, -0.153), (0.05, -0.2, -0.15)], [0.0095] * 3)), "#a8aeb8")
    ck = M(TR(E((0, 0, 0), (0.014, 0.05, 0.08)), (0.158, -0.05, -0.06)))
    return J(0.0, U(d, pk, ck), Z(U(*tl), "#8a929e"), br, Z(S((0, 0, 0.21), 0.021), BRASS))


# ================================================================= BACK PIECES


@dorsal("Nautilus Shell Carapace", "Great striped spiral shell worn as a backplate.", "bone", "#f0e0c8", "nautilus shell spiral back sea")
def _(s):
    q, r = [], []
    for t in np.linspace(0, 1, 44):
        a, k = t * 13 + 1.2, math.exp(-1.9 * t)
        q.append((0, 0.2 * k * math.cos(a), 0.16 + 0.2 * k * math.sin(a)))
        r.append(0.115 * k)
    b = V(TB(q, r), 0.006, S(T(v3(q[0]) + (v3(q[0]) - v3(q[1])) * 1.4), 0.095))
    st = [(TR(BX((0, 0, 0), (0.2, 0.011, 0.075)), (0, 0.255 * math.cos(a), 0.16 + 0.255 * math.sin(a)), (a - PI / 2 + 0.3, 0, 0)), "#a8482a") for a in np.linspace(1.9, 6.6, 12)]
    return J(0.004, tint(b, *st), Z(E((0, 0, 0.0), (0.09, 0.18, 0.03)), "#7a5a40"))


@dorsal("Oak Round Shield Back", "Painted round shield slung over the back.", "bone", "#8a5a30", "round shield viking wood back", flip=True)
def _(s):
    f = TR(disc((0, 0, 0.045), 0.24, 0.014, 0.004))
    f = displace(f, 0.004, lambda P: np.where(np.abs((P[:, 0] / 0.06) % 1 - 0.5) > 0.44, -1.4, 0.2))
    pt = [(Shape(lambda P: np.sin(np.arctan2(P[:, 1], P[:, 0]) * 2) * 0.03, v3((-0.21, -0.21, 0.03)), v3((0.21, 0.21, 0.1))), "#b8241e")]
    rm = Z(U(TO((0, 0, 0.045), 0.24, 0.02), *[S((0.24 * x, 0.24 * y, 0.066), 0.0125) for x, y, _ in RG(12, 1)], E((0, 0, 0.055), (0.075, 0.075, 0.05)), *[S((0.066 * x, 0.066 * y, 0.066), 0.0105) for x, y, _ in RG(8, 1)]), "#6a727c")
    ax = Z(TB([(-0.12, 0.1, 0.075), (-0.15, 0.14, 0.09)], [0.006, 0.006]), "#d8c8a8")
    return J(0.0, tint(f, *pt), rm, ax, Z(E((0, 0, 0.012), (0.09, 0.09, 0.034)), "#4a3020"))


@dorsal("Standing Stone Backplate", "Row of mossy standing stones on armoured hide.", "bone", "#7a7a72", "stone slab moss dorsal back", surf="stone")
def _(s):
    b = [E((0, 0, 0), (0.13, 0.28, 0.045))]
    ms = []
    for i, (y, h) in enumerate(((-0.2, 0.13), (-0.1, 0.2), (0.01, 0.25), (0.12, 0.2), (0.21, 0.13))):
        x = 0.036 * (-1) ** i
        b.append(BX((x, y, h * 0.5), (0.036, 0.045, h * 0.55), (0.1 * (i - 2), 0.12 * (-1) ** i, 0.3 * (-1) ** i), 0.01))
        ms.append((S((x, y - 0.01, h * 1.02), 0.045), "#6a8a3a"))
    return tint(U(*b), *ms)


@dorsal("Jet Turbine Backplate", "Twin intake fans under angular black armour.", "metal", "#3a3e48", "jet turbine engine back tech", flip=True)
def _(s):
    b = U(TR(SL([(-0.2, -0.2), (0.2, -0.2), (0.24, 0.05), (0.14, 0.24), (-0.14, 0.24), (-0.24, 0.05)], 0.05, 0.012), (0, 0, 0.025), (-PI / 2, 0, 0)), M(C((0.1, 0.02, 0.03), (0.1, 0.02, 0.11), 0.095, 0.01)))
    b = V(b, 0.003, M(C((0.1, 0.02, 0.06), (0.1, 0.02, 0.2), 0.075)))
    bl = Z(M(TR(U(*[TR(BX((0.036, 0, 0), (0.036, 0.0075, 0.02), (0.6, 0, 0), 0.003), rot=(0, 0, a)) for a in np.linspace(0, 2 * PI, 10)[:-1]], E((0, 0, 0.01), (0.021, 0.021, 0.036))), (0.1, 0.02, 0.075))), "#c8ccd4")
    gl = Z(M(TO((0.1, 0.02, 0.11), 0.085, 0.0075)), "#5ad0ff")
    vt = Z(U(*[BX((0, 0.17 - 0.024 * i, 0.055), (0.06, 0.0065, 0.01)) for i in range(3)], M(BX((0.13, -0.16, 0.058), (0.036, 0.018, 0.012), round_r=0.004))), "#f07a1e")
    return J(0.0, b, bl, gl, vt)


@dorsal("Beetle Wing Case Mantle", "Split emerald shell that opens down the spine.", "chitin", "#1e8a4a", "beetle shell emerald insect back", surf="chitin", size=0.5)
def _(s):
    w = M(TR(clip_plane(V(E((0, 0, 0), (0.12, 0.28, 0.11)), 0.003, E((0, 0, -0.024), (0.108, 0.265, 0.1))), (0, 0, 0), (0, 0, 1)), (0.115, 0.03, 0.02), (0.05, 0.15, 0.12)))
    gr = displace(w, 0.004, lambda P: np.sin(np.abs(P[:, 0]) * 190))
    pn = J(0.0, Z(E((0, -0.25, 0.03), (0.15, 0.075, 0.07)), "#0e5a3a"), Z(U(*[E((0, y, 0.02), (0.1 - 0.12 * abs(y), 0.045, 0.055)) for y in np.linspace(-0.17, 0.25, 7)]), "#3a2a4a"))
    gd = [(M(S((0.11, y, 0.13), 0.03)), "#f0d040") for y in (-0.09, 0.05, 0.17)]
    return J(0.0, tint(gr, *gd), pn, Z(M(TB([(0.05, 0.24, 0.03), (0.12, 0.33, 0.06), (0.14, 0.4, 0.03)], [0.02, 0.016, 0.006])), "#c8e0d0"))


@dorsal("Bone Ribcage Mantle", "Beast's ribs curl forward around the wearer.", "bone", "#e0d4b4", "ribs bone skeleton mantle back", surf="bone")
def _(s):
    sp = [B(0.006, E((0, y, 0.03), (0.036, 0.026, 0.03)), cone((0, y, 0.045), (0, 0.5, 1), 0.075, 0.017, 0.009), M(cone((0.02, y, 0.035), (1, 0.1, 0.35), 0.05, 0.013, 0.009))) for y in np.linspace(-0.24, 0.26, 8)]
    rb = M(U(*[TB(curve((0.024, y, 0.034), (0.17, y - 0.01, 0.11), (0.29 - 0.12 * abs(y), y - 0.05, 0.02), (0.25 - 0.1 * abs(y), y - 0.09, -0.15 + 0.1 * abs(y))), TP(0.021, 0.011, 16)) for y in np.linspace(-0.2, 0.22, 6)]))
    return B(0.004, U(*sp), rb, TB([(0, -0.26, 0.012), (0, 0.27, 0.012)], [0.03, 0.026]))


# ===================================================================== SPIKES
# rows run along Y (head end at -Y), standing on z = 0


@spike("Swordfish Bill Row", "Seven serrated bills set like a bony fence.", "bone", "#c8bfa8", "swordfish bill bone sea")
def _(s):
    b = [TR(SL([(-0.017, 0)] + [((-0.016 + 0.0135 * i / 9) + (0.006 if i % 2 else 0), 0.026 * i) for i in range(1, 9)] + [(0, L)] + [((0.016 - 0.0135 * i / 9) - (0.006 if i % 2 else 0), 0.026 * i) for i in range(8, 0, -1)] + [(0.017, 0)], 0.014, 0.003), (0, y, 0.0), (-0.35, 0, PI / 2 * 0)) for y, L in zip(along(7, 0.2), (0.2, 0.24, 0.28, 0.3, 0.28, 0.25, 0.22))]
    return B(0.006, *b, rowbase(0.25, 0.045))


@spike("Scythe Claw Row", "Raptor sickles hooked towards the tail.", "scales", "#4a5a4a", "claw sickle raptor curved", surf="fine_scales")
def _(s):
    c = Z(U(*[BZ((0, y, 0.02), (0, y - 0.05, 0.13 * k), (0, y + 0.03, 0.27 * k), (0, y + 0.13, 0.2 * k), 0.03 * k, 0.006, 11) for y, k in zip(along(6, 0.19), (0.7, 0.9, 1.05, 1.05, 0.9, 0.7))]), "#1e1a1c")
    return J(0.0, c, B(0.012, rowbase(0.26, 0.06, 0.034), *[TO((0, y, 0.026), 0.034 * k, 0.013) for y, k in zip(along(6, 0.19), (0.7, 0.9, 1.05, 1.05, 0.9, 0.7))]))


@spike("Obsidian Shard Wall", "Knapped black glass blades with razor edges.", "obsidian", "#1a1622", "obsidian volcanic glass shard")
def _(s):
    rng = np.random.default_rng(s)
    b = []
    for y in along(8, 0.21):
        h = rng.uniform(0.13, 0.28)
        w = rng.uniform(0.03, 0.05)
        q = TR(SL([(-w, 0), (-w * 0.9, h * 0.4), (-w * 0.2, h), (w * 0.4, h * 0.7), (w, h * 0.2), (w * 0.8, 0)], 0.034, 0.002), (rng.uniform(-0.02, 0.02), y, 0), (rng.uniform(-0.15, 0.15), rng.uniform(-0.3, 0.3), rng.uniform(0.8, 2.2)))
        b.append(V(q, 0.001, *[S(T(v3((rng.uniform(-0.05, 0.05), y + rng.uniform(-0.05, 0.05), rng.uniform(0.05, h)))), 0.024) for _ in range(3)]))
    return J(0.0, U(*b), Z(displace(rowbase(0.27, 0.075, 0.034), 0.006, wave_noise(s, 40, 3, 8)), "#5a4a48"))


@spike("Bird Skull Pikes", "Raven skulls speared on thin black rods.", "metal", "#2a2a30", "raven skull pike trophy dark", cut=None)
def _(s):
    r, k = [rowbase(0.24, 0.05)], []
    for i, (y, h) in enumerate(zip(along(4, 0.17), (0.15, 0.2, 0.17, 0.22))):
        r.append(K((0, y, 0), (0, y, h + 0.075), 0.011, 0.006))
        q = V(B(0.008, E((0, 0, 0), (0.028, 0.034, 0.027)), BZ((0, -0.02, -0.002), (0, -0.07, 0.004), (0, -0.1, -0.01), (0, -0.105, -0.034), 0.018, 0.005, 8)), 0.002, M(S((0.024, -0.017, 0.006), 0.0125)))
        k.append(MV((q, [(grow(q, 0.002), "#e8dfc8"), (M(S((0.021, -0.017, 0.006), 0.0135)), INK)]), (0, y, h), (0, 0, 0.35 * (-1) ** i)))
    return J(0.0, U(*r), *k)


@spike("Rhubarb Thorn Canes", "Fat crimson canes crowded with hooked thorns.", "flesh", "#a82a4a", "thorn cane plant red hooked")
def _(s):
    rng = np.random.default_rng(s)
    c, t = [rowbase(0.24, 0.05)], []
    for i, y in enumerate(along(5, 0.17)):
        p = curve((0, y, 0), (0.03 * (-1) ** i, y - 0.02, 0.1), (-0.05 * (-1) ** i, y + 0.02, 0.2), (0.02 * (-1) ** i, y + 0.07, 0.3 - 0.03 * abs(i - 2)), n=10)
        c.append(TB(p, TP(0.024, 0.011, 10)))
        for j in range(1, 9):
            a = j * 2.4 + i
            t.append(TB([p[j], T(v3(p[j]) + v3((0.034 * math.cos(a), 0.034 * math.sin(a), 0.004))), T(v3(p[j]) + v3((0.05 * math.cos(a), 0.05 * math.sin(a), -0.012)))], [0.0135, 0.0085, 0.004]))
    return J(0.0, B(0.006, *c), Z(U(*t), "#e8c08a"))


@spike("Railroad Spike Row", "Rusted square spikes driven in at odd angles.", "metal", "#8a4a2a", "railroad iron rust nail industrial")
def _(s):
    rng = np.random.default_rng(s)
    b = [TR(U(TR(lathe([(0, 0), (0.018, 0), (0.018, 0.17), (0, 0.17)], 0.002)) if False else BX((0, 0, 0.09), (0.0145, 0.0145, 0.1), round_r=0.002), BX((0.008, 0, 0.195), (0.03, 0.024, 0.0115), (0, 0.1, 0), 0.005)), (rng.uniform(-0.03, 0.03), y, 0), (rng.uniform(-0.35, 0.35), rng.uniform(-0.3, 0.3), rng.uniform(0, 3))) for y in along(8, 0.21)]
    tm = Z(displace(BX((0, 0, 0), (0.06, 0.26, 0.03), round_r=0.008), 0.003, ridge_pattern((1, 0, 0.3), 0.012)), "#4a3a2e")
    return J(0.0, displace(U(*b), 0.0018, wave_noise(s, 130, 2, 9)), tm)


@spike("Unicorn Horn Grove", "Pearly spiral horns rising in a gentle arc.", "bone", "#f4ecf8", "unicorn horn spiral pearl fantasy")
def _(s):
    h = []
    for y, L in zip(along(7, 0.19), (0.13, 0.19, 0.25, 0.29, 0.25, 0.19, 0.13)):
        q = TR(displace(K((0, 0, 0), (0, 0, L), 0.024, 0.005), 0.003, lambda P: np.sin(np.arctan2(P[:, 1], P[:, 0]) * 2 - P[:, 2] * 170)), (0, y, 0.01), (-y * 1.5 - 0.15, 0, 0))
        h.append(q)
    bs = Z(rowbase(0.24, 0.05, 0.036), "#c8a0d8")
    st = Z(U(*[S((0.034 * (-1) ** i, y, 0.026), 0.0115) for i, y in enumerate(along(9, 0.19))]), "#f0d060")
    return J(0.0, U(*h), bs, st)


@spike("Sawtooth Croc Ridge", "Twin keels of leathery scutes merging at the tail.", "scales", "#5a6a34", "crocodile scute ridge reptile", surf="scales")
def _(s):
    k = []
    for i, y in enumerate(np.linspace(-0.22, 0.24, 10)):
        x = max(0.055 - 0.13 * max(y + 0.02, 0), 0.0)
        h = 0.055 + 0.055 * math.sin((i + 1.5) / 11 * PI)
        for sg in ((-1, 1) if x > 0.022 else (0,)):
            k.append(TR(sail([(-0.03, 0), (0.012, h), (0.032, h * 0.75), (0.026, 0)], 0.018), (sg * x, y, 0.012), (0, sg * 0.25, 0)))
    return B(0.012, rowbase(0.28, 0.085, 0.036), *k)


@spike("Glowing Fungus Spines", "Thin toadstools with luminous blue gills.", "flesh", "#4a4458", "mushroom fungus glow cave")
def _(s):
    st, cp, gl = [rowbase(0.24, 0.06)], [], []
    rng = np.random.default_rng(s)
    for i, y in enumerate(along(9, 0.2)):
        x, h = rng.uniform(-0.03, 0.03), rng.uniform(0.09, 0.24)
        st.append(TB([(x * 0.4, y, 0), (x * 1.4, y, h * 0.5), (x, y, h)], [0.0125, 0.009, 0.0085]))
        r = 0.024 + 0.1 * h * 0.8
        cp.append(TR(lathe([(0, 0.0), (r, -0.012), (r * 1.02, -0.004), (r * 0.6, 0.02), (0, 0.045)], 0.003), (x, y, h), (0, x * 5, 0)))
        gl.append(TR(lathe([(0, -0.006), (r * 0.92, -0.017), (r * 0.92, -0.009), (0, 0.004)], 0.002), (x, y, h), (0, x * 5, 0)))
    return J(0.0, B(0.004, *st), Z(U(*cp), "#7a5ab0"), Z(U(*gl), "#5af0f0"))


@spike("Spear Rack", "Bundle of tribal spears lashed upright.", "bone", "#8a6238", "spear weapon tribal warrior", cut=None)
def _(s):
    sh_, hd, lc = [], [], []
    for i, y in enumerate(along(6, 0.18)):
        x, a = 0.02 * (-1) ** i, 0.12 * math.sin(i * 2.2)
        L = 0.25 + 0.03 * (i % 3)
        R_ = lambda q: TR(q, (x, y, 0), (a, 0.12 * (-1) ** i, 0))  # noqa: E731
        sh_.append(R_(C((0, 0, 0), (0, 0, L), 0.0085)))
        hd.append(R_(TR(SL([(-0.007, 0), (-0.022, 0.02), (0, 0.095), (0.022, 0.02), (0.007, 0)], 0.013, 0.002), (0, 0, L - 0.012), (0, 0, i))))
        lc.append(R_(TO((0, 0, L), 0.009, 0.0055)))
        lc.append(R_(TB([(0.008, 0, L - 0.01), (0.03, 0.01, L - 0.04), (0.026, 0.01, L - 0.075)], [0.006, 0.0085, 0.0042])))
    cr = Z(M(TB([(0.034, -0.21, 0.1), (0.034, 0.21, 0.11)], [0.0085, 0.0085])), "#5a3a20")
    return J(0.0, U(*sh_), cr, Z(U(*hd), "#a8b0b8"), Z(U(*lc), "#d83a2a"), Z(rowbase(0.24, 0.055, 0.036), "#6a4a30"))


@spike("Porcelain Shard Mosaic", "Broken blue-and-white plates set edge up.", "bone", "#f0f2f4", "porcelain plate broken ceramic")
def _(s):
    rng = np.random.default_rng(s)
    out, pt = [], []
    for i, y in enumerate(along(9, 0.21)):
        r, h = 0.075, rng.uniform(0.02, 0.06)
        p = [(-0.05, 0), (0.05, 0)] + [(0.09 * math.sin(a), h + 0.075 * math.cos(a)) for a in np.linspace(0.75, -0.75, 6)]
        q = TR(SL(p, 0.014, 0.003), (rng.uniform(-0.02, 0.02), y, 0.0), (rng.uniform(-0.25, 0.25), 0.3 * (-1) ** i, rng.uniform(-0.5, 0.5)))
        out.append(q)
        c = (0, y, h + 0.02)
        pt += [(TO(c, 0.05, 0.008, (PI / 2, 0, 0)), "#2a4ab0"), (S(T(v3(c) + v3((0, 0, -0.01))), 0.018), "#2a4ab0")]
    return J(0.0, tint(U(*out), *pt), Z(rowbase(0.26, 0.075, 0.034), "#a89a8a"))


@spike("Ghost Hand Spines", "Pale fingers clawing up through the hide.", "slime", "#b8d0c8", "ghost finger hand spirit horror", surf="skin", size=0.4)
def _(s):
    f = [rowbase(0.24, 0.06, 0.036)]
    for i, (y, x) in enumerate(zip(along(7, 0.19), (0.02, -0.03, 0.035, -0.01, 0.03, -0.035, 0.0))):
        f.append(finger((x, y, 0.0), (x * 3, 0.1 * (-1) ** i, 1), 0.2 + 0.03 * (i % 3), 0.017, 0.35)[0] if isinstance(finger((x, y, 0.0), (0, 0, 1), 0.2, 0.017), tuple) else finger((x, y, 0.0), (x * 3, 0.1 * (-1) ** i, 1), 0.2 + 0.03 * (i % 3), 0.017, 0.35))
    return B(0.014, *f)


@spike("Tomato Pin Cushion", "Colourful ball-headed sewing pins and a tomato.", "flesh", "#d8342a", "sewing pin cushion needle funny", cut=None)
def _(s):
    c = displace(E((0, 0, 0.03), (0.12, 0.2, 0.075)), 0.007, lambda P: np.abs(np.cos(np.arctan2(P[:, 1] * 0.6, P[:, 0]) * 4)) * 2 - 1)
    pn, hd = [], [[], [], []]
    for i, d in enumerate(fib(17, 0.45)):
        p = v3((d[0] * 0.11, d[1] * 0.19, 0.03 + d[2] * 0.07))
        e = p + v3((d[0] * 0.09, d[1] * 0.09, 0.11 + 0.03 * (i % 3)))
        pn.append(C(T(p), T(e), 0.0062))
        hd[i % 3].append(S(T(e), 0.0165))
    lf = Z(U(*[TR(E((0, 0.034, 0), (0.014, 0.04, 0.006)), (0, 0, 0.105), (0, 0, a)) for a in np.linspace(0, 2 * PI, 6)[:-1]]), "#3a8a3a")
    return J(0.0, c, Z(U(*pn), "#c8ccd2"), *[Z(U(*q), k) for q, k in zip(hd, ("#f8d83a", "#3a8ae0", "#f4f4f4"))], lf)


@spike("Marlin Fin Rays", "Bare fin rays with shreds of blue membrane.", "scales", "#2a4a8a", "fin ray fish marlin torn")
def _(s):
    ys = np.linspace(-0.24, 0.2, 12)
    tp = [(y + 0.07, 0.29 * math.exp(-((y + 0.12) / 0.2) ** 2) + 0.05) for y in ys]
    ry = [TB([(0, y, 0), (0, y + 0.02, z * 0.55), (0, a, z)], [0.0115, 0.0085, 0.005]) for y, (a, z) in zip(ys, tp)]
    mb = [sail([(ys[i], 0), (ys[i] + 0.02, tp[i][1] * k), ((ys[i] + ys[i + 1]) / 2 + 0.01, tp[i][1] * k * 0.6), (ys[i + 1] + 0.02, tp[i + 1][1] * k), (ys[i + 1], 0)], 0.0125) for i, k in enumerate((0.7, 0.8, 0.45, 0.85, 0.7, 0.4, 0.8, 0.6, 0.75, 0.5, 0.7))]
    return J(0.0, B(0.005, rowbase(0.27, 0.036), *ry), Z(U(*mb), "#5aa0e0"))


@spike("Gothic Iron Railing", "Cemetery fence with fleur-de-lis finials.", "metal", "#22242a", "gothic fence iron cemetery", cut=None)
def _(s):
    b = []
    for y in along(7, 0.21):
        b += [C((0, y, 0), (0, y, 0.2), 0.0085), TR(SL(SO([(0, 0.075), (0.012, 0.04), (0.03, 0.045), (0.028, 0.02), (0.012, 0.015), (0.014, 0), (-0.014, 0), (-0.012, 0.015), (-0.028, 0.02), (-0.03, 0.045), (-0.012, 0.04)], 2), 0.013, 0.003), (0, y, 0.195), (0, 0, PI / 2)), S((0, y, 0.195), 0.0125)]
    b += [BX((0, 0, z), (0.0085, 0.235, 0.0095), round_r=0.003) for z in (0.05, 0.165)]
    b += [TR(TO((0, 0, 0), 0.03, 0.0062), (0, (a + c) / 2, 0.108), (0, PI / 2, 0)) for a, c in zip(along(7, 0.21), along(7, 0.21)[1:])]
    return J(0.0, U(*b), Z(displace(BX((0, 0, 0.0), (0.045, 0.25, 0.026), round_r=0.006), 0.003, wave_noise(s, 60, 2, 8)), "#7a7a78"))


@spike("Carrot Patch", "Upside-down carrots poking tips to the sky.", "flesh", "#f07a1e", "carrot vegetable garden funny")
def _(s):
    c = []
    for i, y in enumerate(along(6, 0.19)):
        L = 0.17 + 0.05 * (i % 3)
        c.append(TR(displace(K((0, 0, 0), (0, 0, L), 0.034, 0.007), 0.0028, lambda P: np.sin(P[:, 2] * 210 + 2 * np.sin(np.arctan2(P[:, 1], P[:, 0]) * 2))), (0.025 * (-1) ** i, y, 0), (0.2 * math.sin(i * 3), 0.2 * math.cos(i * 2), 0)))
    lf = Z(U(*[TB([(0.025 * (-1) ** i, y, 0.02), (0.07 * math.cos(a), y + 0.05 * math.sin(a), 0.045), (0.1 * math.cos(a), y + 0.075 * math.sin(a), 0.014)], [0.009, 0.0115, 0.005]) for i, y in enumerate(along(6, 0.19)) for a in (0.4, 2.2, 3.8, 5.4)]), "#4a9a2e")
    return J(0.0, U(*c), lf, Z(displace(rowbase(0.26, 0.085, 0.034), 0.006, wave_noise(s, 50, 3, 8)), "#5a3a24"))


@spike("Tuning Fork Array", "Steel forks humming in rising pitch.", "metal", "#b8c0cc", "music tuning fork sound steel", cut=None)
def _(s):
    f = []
    for y, k in zip(along(7, 0.2), TP(1.15, 0.6, 7)):
        f += [C((0, y, 0), (0, y, 0.09 * k), 0.0095), TB([(-0.024 * k, y, 0.26 * k), (-0.024 * k, y, 0.13 * k), (-0.015 * k, y, 0.1 * k), (0, y, 0.09 * k), (0.015 * k, y, 0.1 * k), (0.024 * k, y, 0.13 * k), (0.024 * k, y, 0.26 * k)], [0.0088] * 7)]
    return J(0.0, U(*f), Z(BX((0, 0, 0), (0.04, 0.25, 0.03), round_r=0.008), "#6a3a20"), Z(U(*[S((0, y, 0.03), 0.0125) for y in along(7, 0.2)]), BRASS))


@spike("Mammoth Tusk Arch", "Pairs of ivory tusks crossing over the back.", "bone", "#efe4c8", "tusk ivory mammoth arch")
def _(s):
    t = M(U(*[TB(curve((0.075, y, 0.0), (0.2 * k, y, 0.1), (0.13 * k, y + 0.02, 0.27 * k), (-0.05, y + 0.04, 0.25 * k), n=14), TP(0.028 * k, 0.007, 14)) for y, k in ((-0.18, 0.75), (-0.06, 1.0), (0.07, 1.0), (0.19, 0.75))]))
    bn = Z(M(U(*[TO((0.085, y, 0.02), 0.028 * k, 0.011, (0, 0.5, 0)) for y, k in ((-0.18, 0.75), (-0.06, 1.0), (0.07, 1.0), (0.19, 0.75))])), "#8a5a3a")
    return J(0.0, t, bn, Z(E((0, 0, 0), (0.12, 0.26, 0.036)), "#7a5a48"))


@spike("Tornado Glass Spires", "Twisting blown-glass spikes in sunset colours.", "slime", "#f07a5a", "glass spiral blown art color")
def _(s):
    g = []
    for i, (y, c) in enumerate(zip(along(6, 0.19), ("#f0c03a", "#f0903a", "#f05a4a", "#d83a8a", "#8a4ad0", "#3a7ae0"))):
        L = 0.17 + 0.09 * math.sin((i + 0.5) / 6 * PI)
        q = displace(TB([(0, y, 0), (0.012, y, L * 0.4), (-0.01, y, L * 0.75), (0, y + 0.02, L)], [0.034, 0.024, 0.014, 0.0045]), 0.005, lambda P, y=y: np.sin(np.arctan2(P[:, 1] - y, P[:, 0]) * 3 - P[:, 2] * 70))
        g.append(Z(q, c))
    return J(0.0, *g, Z(rowbase(0.24, 0.055, 0.036), "#4a2a5a"))


@spike("Stacked Vertebra Spires", "Tall towers of fish bones with side needles.", "bone", "#e4dcc8", "fishbone spine bone needle", surf="bone", size=0.4)
def _(s):
    b = [rowbase(0.24, 0.045)]
    for y, n in zip(along(4, 0.17), (4, 6, 5, 3)):
        for i in range(n):
            z, k = 0.03 + 0.042 * i, 1 - 0.1 * i
            b += [E((0, y, z), (0.018 * k, 0.018 * k, 0.017)), M(cone((0.01, y, z), (1, 0, 0.7), 0.07 * k, 0.0085, 0.0045))]
        b += [C((0, y, 0), (0, y, 0.03 + 0.042 * n), 0.0085), cone((0, y, 0.02 + 0.042 * n), (0, 0.2, 1), 0.05, 0.0105, 0.0045)]
    return B(0.003, *b)


@spike("Monster Truck Exhausts", "Chrome stacks spitting flames down the spine.", "metal", "#c0c6d0", "exhaust chrome truck flame", cut=None)
def _(s):
    st, fl = [], []
    for i, y in enumerate(along(4, 0.17)):
        for sg in (-1, 1):
            h = 0.17 + 0.02 * i
            st.append(V(U(TB([(sg * 0.036, y, 0), (sg * 0.055, y, h * 0.6), (sg * 0.08, y + 0.02, h)], [0.0175, 0.0175, 0.0195]), TO((sg * 0.05, y, h * 0.45), 0.018, 0.006)), 0.001, S((sg * 0.084, y + 0.023, h + 0.014), 0.017)))
            fl.append(flame((sg * 0.079, y + 0.02, h - 0.012), 0.085, 0.0155, sg * 0.25))
    return J(0.0, U(*st), Z(U(*fl), FIRE), Z(U(BX((0, 0, 0.0), (0.06, 0.24, 0.036), round_r=0.01), *[BX((0, y, 0.036), (0.034, 0.012, 0.012), round_r=0.004) for y in along(6, 0.2)]), "#3a3e46"))


@spike("Ruined Column Row", "Broken marble pillars from a lost temple.", "bone", "#e8e4da", "column marble temple ruin greek")
def _(s):
    c = []
    rng = np.random.default_rng(s)
    for i, (y, h) in enumerate(zip(along(5, 0.19), (0.12, 0.22, 0.09, 0.26, 0.15))):
        q = displace(C((0, y, 0), (0, y, h), 0.03, 0.003), 0.0032, lambda P, y=y: np.cos(np.arctan2(P[:, 1] - y, P[:, 0]) * 11))
        q = clip_plane(q, (0, y, h - 0.02), (rng.uniform(-0.6, 0.6), rng.uniform(-0.6, 0.6), -1))
        c += [q, BX((0, y, 0.022), (0.04, 0.04, 0.0105), round_r=0.003), TO((0, y, 0.04), 0.031, 0.008)]
    c += [BX((0, 0.19 * 0.5, 0.262), (0.036, 0.07, 0.013), (0.12, 0, 0), 0.003), E((0, 0.095, 0.24), (0.04, 0.04, 0.012))]
    iv = Z(U(*[E((0.032 * math.cos(a), -0.095 + 0.032 * math.sin(a), 0.03 + 0.02 * a), (0.012, 0.012, 0.0085)) for a in np.linspace(0, 8, 16)]), "#4a8a3a")
    return J(0.0, U(*c), iv, Z(rowbase(0.27, 0.075, 0.03), "#a8a090"))


@spike("Rocket Battery", "Red-nosed missiles racked and ready.", "metal", "#e8eaee", "rocket missile military launcher", cut=None)
def _(s):
    b, n, f = [], [], []
    for y in along(4, 0.17):
        for x in (-0.034, 0.034):
            R_ = lambda q: TR(q, (x, y, 0.045), (-0.18, 0, 0))  # noqa: E731
            b.append(R_(C((0, 0, 0), (0, 0, 0.13), 0.021, 0.003)))
            n.append(R_(lathe([(0, 0.128), (0.021, 0.128), (0.014, 0.17), (0, 0.195)], 0.003)))
            f += [R_(TR(SL([(0.015, 0.0), (0.036, -0.012), (0.036, 0.012), (0.015, 0.045)], 0.0095, 0.002), rot=(0, 0, a))) for a in (PI / 4, 3 * PI / 4, 5 * PI / 4, 7 * PI / 4)]
    rk = Z(U(BX((0, 0, 0.01), (0.075, 0.24, 0.022), round_r=0.005), *[BX((0, y, 0.045), (0.07, 0.013, 0.021), round_r=0.004) for y in along(4, 0.17)]), "#4a5a34")
    return J(0.0, U(*b), Z(U(*n), "#d8241e"), Z(U(*f), "#d8241e"), rk)


@spike("Weathered Tombstones", "Crooked graves with a skeletal hand between.", "bone", "#8a9088", "tombstone grave cemetery spooky", surf="stone", size=0.35)
def _(s):
    g = []
    for i, (y, w, h) in enumerate(((-0.18, 0.045, 0.13), (-0.06, 0.055, 0.18), (0.1, 0.05, 0.15), (0.2, 0.036, 0.11))):
        g.append(TR(SL([(-w, 0), (w, 0), (w, h * 0.65)] + [(w * math.cos(a), h * 0.65 + h * 0.35 * math.sin(a)) for a in np.linspace(0.4, PI - 0.4, 6)] + [(-w, h * 0.65)], 0.034, 0.005), (0, y, 0), (0.15 * (-1) ** i, 0.12 * (-1) ** (i // 2), 0.1)))
    b = V(U(*g), 0.002, *[BX((0, -0.09, 0.12 - 0.022 * i), (0.032 - 0.006 * i, 0.02, 0.004)) for i in range(3)], BX((0, 0.075, 0.095), (0.0055, 0.02, 0.036)), BX((0, 0.075, 0.105), (0.021, 0.02, 0.0055)))
    hn = Z(U(C((0, 0.02, 0), (0, 0.02, 0.05), 0.0095), *[TB([(x * 0.5, 0.02, 0.05), (x, 0.02, 0.09), (x * 1.3, 0.0, 0.115)], [0.0075, 0.0065, 0.0045]) for x in (-0.022, -0.008, 0.008, 0.022)]), BONE)
    return J(0.0, b, hn, Z(displace(rowbase(0.27, 0.09, 0.036), 0.008, wave_noise(s, 45, 3, 8)), "#4a5a34"))


@spike("Cathedral Organ Pipes", "Golden pipes stepping up and down the back.", "metal", "#d0a040", "organ pipe music church gold", cut=None)
def _(s):
    p, m = [], []
    for y in np.linspace(-0.21, 0.21, 11):
        h = 0.27 - 0.6 * abs(y)
        p.append(V(lathe([(0, 0.0), (0.0065, 0.0), (0.018, 0.045), (0.018, h), (0, h)], 0.002), 0.001, C((0, 0, h - 0.02), (0, 0, h + 0.1), 0.012), BX((-0.02, 0, 0.055), (0.012, 0.012, 0.0085))))
        p[-1] = TR(p[-1], (0, y, 0.015))
        m.append(BX((-0.014, y, 0.07), (0.007, 0.011, 0.008)))
    return J(0.0, U(*p), Z(U(*m), INK), Z(U(BX((0, 0, 0), (0.05, 0.25, 0.03), round_r=0.008), BX((0.018, 0, 0.1), (0.0085, 0.235, 0.0115), round_r=0.003)), "#5a2a1c"))


@spike("Barbecue Skewers", "Barbecue skewers of sausage, pepper and onion.", "flesh", "#b84a2a", "food skewer barbecue funny grill", cut=None)
def _(s):
    k, a, b, c = [], [], [], []
    for i, y in enumerate(along(5, 0.18)):
        t = 0.15 * (-1) ** i
        R_ = lambda q: TR(q, (0, y, 0), (0, t, 0))  # noqa: E731
        k.append(R_(K((0, 0, 0), (0, 0, 0.3), 0.007, 0.004)))
        for j in range(5):
            z = 0.065 + 0.043 * j
            (a if j % 3 == 0 else b if j % 3 == 1 else c).append(R_(C((0, 0, z - 0.018), (0, 0, z + 0.018), 0.026, 0.012) if j % 3 == 0 else BX((0, 0, z), (0.027, 0.023, 0.014), (0.1, 0.1, j), 0.006)))
    return J(0.0, Z(U(*k), "#d8b880"), U(*a), Z(U(*b), "#4aa03a"), Z(U(*c), "#f4e8c8"), Z(rowbase(0.24, 0.05, 0.034), "#5a3a28"))


@spike("Pharaoh Obelisk Line", "Gold-capped obelisks carved with symbols.", "bone", "#d8b878", "obelisk egypt pharaoh gold desert")
def _(s):
    o, g, h = [], [], []
    for y, k in zip(along(5, 0.19), (0.7, 0.9, 1.1, 0.9, 0.7)):
        w = 0.026 * k
        f = lambda P, y=y, w=w, k=k: np.maximum(np.maximum(np.abs(P[:, 0]), np.abs(P[:, 1] - y)) - w * (1.15 - 0.4 * P[:, 2] / (0.24 * k)), P[:, 2] - 0.21 * k)  # noqa: E731
        o.append(Shape(f, v3((-0.04, y - 0.04, -0.01)), v3((0.04, y + 0.04, 0.22 * k))))
        g.append(Shape(lambda P, y=y, w=w, k=k: (np.maximum(np.maximum(np.abs(P[:, 0]), np.abs(P[:, 1] - y)) - (0.255 * k - P[:, 2]) * w * 0.8 / (0.045 * k), 0.208 * k - P[:, 2])) * 0.7, v3((-0.04, y - 0.04, 0.2 * k)), v3((0.04, y + 0.04, 0.26 * k))))
        for j, z in enumerate(np.linspace(0.05, 0.18, 6) * k):
            for sg in (-1, 1):
                h.append(BX((sg * w * 0.95, y, z), (0.0075, 0.011, 0.004)) if j % 2 else S((sg * w * 0.98, y, z), 0.0075))
        o.append(BX((0, y, 0.02), (0.036 * k, 0.036 * k, 0.014), round_r=0.002))
    return J(0.0, cut(U(*o), 0.001, U(*h), "#8a5a2a"), Z(U(*g), GOLD), Z(rowbase(0.26, 0.07, 0.03), "#c8a060"))


@spike("Frozen Wave Crest", "Curling breakers of ice caught mid-splash.", "slime", "#a8dcf0", "ice wave frozen water winter")
def _(s):
    w = [B(0.008, BZ((0, y, 0), (-0.02, y - 0.02, 0.14 * k), (0.02, y + 0.02, 0.24 * k), (0.1 * k, y + 0.06, 0.19 * k), 0.045 * k, 0.012, 10), *[cone((0.1 * k * u, y + 0.045 * u, 0.215 * k - 0.02 * (1 - u)), (0.3, 0.1, -1), 0.06 * k, 0.0125 * k, 0.0045) for u in (0.5, 0.75, 1.0)]) for y, k in zip(along(6, 0.19), (0.7, 0.95, 1.15, 1.1, 0.9, 0.65))]
    tp = [(S((0.085 * k, y + 0.05, 0.21 * k), 0.036 * k), "#f4fcff") for y, k in zip(along(6, 0.19), (0.7, 0.95, 1.15, 1.1, 0.9, 0.65))]
    return tint(B(0.02, *w, rowbase(0.25, 0.06, 0.036)), *tp)


@spike("Wind-Up Key Row", "Brass clockwork keys turning in a line.", "metal", "#c89a3a", "clockwork key brass toy windup", cut=None)
def _(s):
    k = []
    for i, (y, m) in enumerate(zip(along(5, 0.19), (0.75, 0.95, 1.1, 0.95, 0.75))):
        w = SL(SO([(0, 0.02), (0.045, 0.0), (0.075, 0.03), (0.06, 0.07), (0.02, 0.06), (0, 0.045), (-0.02, 0.06), (-0.06, 0.07), (-0.075, 0.03), (-0.045, 0.0)], 3), 0.018, 0.005)
        w = V(w, 0.002, *[C((sg * 0.045, -0.05, 0.034), (sg * 0.045, 0.05, 0.034), 0.015) for sg in (-1, 1)])
        k.append(TR(U(C((0, 0, 0), (0, 0, 0.12), 0.0115), TO((0, 0, 0.04), 0.0125, 0.006), TR(w, (0, 0, 0.11))), (0, y, 0), (0, 0, 0.5 * i), m * 1.15))
    return J(0.0, U(*k), Z(U(rowbase(0.25, 0.055, 0.034), *[disc((0, y, 0.028), 0.028, 0.0085, 0.003) for y in along(5, 0.19)]), "#5a4a40"))


@spike("Swamp Reed Cattails", "Brown bulrushes and bent reeds.", "flesh", "#5a7a3a", "cattail reed swamp plant", cut=None)
def _(s):
    rng = np.random.default_rng(s)
    st, hd = [], []
    for i, y in enumerate(along(8, 0.2)):
        x, h = rng.uniform(-0.035, 0.035), rng.uniform(0.18, 0.3)
        st.append(TB([(x * 0.5, y, 0), (x, y, h * 0.6), (x * 1.3, y + 0.01, h)], [0.0075, 0.0065, 0.0045]))
        if i % 3 != 1:
            hd.append(TB([(x * 1.05, y, h * 0.68), (x * 1.2, y + 0.006, h * 0.88)], [0.0165, 0.0165]))
        lx = 0.07 * (-1) ** i
        st.append(TB([(x * 0.5, y, 0), (lx * 0.5, y + 0.02, h * 0.55), (lx, y + 0.05, h * 0.6), (lx * 1.4, y + 0.06, h * 0.42)], [0.0115, 0.0105, 0.0085, 0.0042]))
    return J(0.0, U(*st), Z(U(*hd), "#6a3a1c"), Z(displace(rowbase(0.26, 0.075, 0.03), 0.005, wave_noise(s, 50, 2, 8)), "#4a4028"))


@spike("Plasma Coil Pylons", "Humming coils linked by an arc of energy.", "metal", "#4a4e5a", "plasma energy coil scifi electric", cut=None)
def _(s):
    p, cl = [], []
    ys = along(4, 0.18)
    for y in ys:
        p += [K((0, y, 0), (0, y, 0.19), 0.024, 0.0125), disc((0, y, 0.03), 0.036, 0.0115, 0.004)]
        cl += [TO((0, y, 0.06 + 0.026 * i), 0.026 - 0.0018 * i, 0.0075) for i in range(5)]
    or_ = [S((0, y, 0.215), 0.028) for y in ys]
    rng = np.random.default_rng(s)
    ar = [TB([(0, a, 0.215)] + [(rng.uniform(-0.02, 0.02), a + (b - a) * t, 0.215 + rng.uniform(-0.025, 0.03)) for t in (0.2, 0.35, 0.5, 0.65, 0.8)] + [(0, b, 0.215)], [0.0068] * 7) for a, b in zip(ys, ys[1:])]
    return J(0.0, U(*p, BX((0, 0, 0), (0.045, 0.24, 0.026), round_r=0.008)), Z(U(*cl), "#d08a3a"), Z(U(*or_, *ar), "#7af0ff"))


@spike("Dragon Egg Nest Ridge", "Speckled eggs cradled between hooked thorns.", "scales", "#6a3a2a", "dragon egg nest thorn", surf="scales", size=0.4)
def _(s):
    t = [M(BZ((0.05, y, 0.0), (0.12, y, 0.05), (0.12, y, 0.14), (0.055, y + 0.02, 0.2), 0.024, 0.006, 9)) for y in along(6, 0.21)]
    eg = [Z(displace(E((0, y, 0.066), (0.043, 0.04, 0.056), (0.1, 0, 0)), 0.002, cell_pattern(0.017, s)), c) for y, c in zip(along(4, 0.145), ("#3a9a8a", "#d8b04a", "#8a4ab0", "#c84a3a"))]
    return J(0.0, B(0.01, rowbase(0.27, 0.085, 0.036), *t), *eg)


@spike("Ski Slope Pines", "Snowy firs marching along a white ridge.", "flesh", "#2e6a44", "snow pine tree winter forest")
def _(s):
    tr_, sn = [], []
    for i, y in enumerate(along(6, 0.2)):
        k = 0.75 + 0.35 * ((i * 7) % 4) / 3
        x = 0.025 * (-1) ** i
        for j in range(4):
            z, r = (0.045 + 0.05 * j) * k, (0.06 - 0.0125 * j) * k
            tr_.append(TR(lathe([(0, 0), (r, -0.008), (r * 0.35, 0.05 * k), (0, 0.062 * k)], 0.003), (x, y, z)))
            sn.append((TR(lathe([(0, 0.02 * k), (r * 0.75, 0.016 * k), (r * 0.3, 0.065 * k), (0, 0.075 * k)], 0.002), (x, y, z)), "#f8fcff"))
    return J(0.0, tint(displace(U(*tr_), 0.004, wave_noise(s, 130, 2, 9)), *sn), Z(B(0.01, rowbase(0.27, 0.085, 0.045), *[E((0.02 * (-1) ** i, y, 0.02), (0.07, 0.05, 0.034)) for i, y in enumerate(along(5, 0.18))]), "#f4f8fc"))


@spike("Harpoon Whale Scars", "Bent whaling irons with trailing rope.", "metal", "#6a6058", "harpoon whale sailor sea iron", cut=None)
def _(s):
    h, w, r = [], [], []
    for i, (y, a, x) in enumerate(((-0.17, 0.2, 0.2), (-0.05, -0.15, -0.3), (0.07, 0.3, 0.15), (0.18, 0.1, -0.15))):
        R_ = lambda q: TR(q, (0, y, 0), (a, x, 0))  # noqa: E731
        h.append(R_(C((0, 0, 0), (0, 0, 0.13), 0.0085)))
        w.append(R_(K((0, 0, 0.12), (0, 0, 0.3), 0.0145, 0.012)))
        r.append(R_(TB(helix(0.0155, 0.0155, 0.125, 0.165, 4, 34), [0.0055] * 34)))
        e = v3((math.sin(x) * 0.15, y - math.sin(a) * 0.15, 0.14))
        r.append(TB(curve(T(e), T(e + v3((0.06, 0.03, 0.02))), (0.09, y + 0.05, 0.08), (0.075, y + 0.07, 0.0)), [0.0062] * 16))
    sc = [(TB([(-0.05, y - 0.02, 0.036), (0.0, y, 0.045), (0.05, y + 0.03, 0.036)], [0.011] * 3), "#c89a98") for y in (-0.17, -0.05, 0.07, 0.18)]
    return J(0.0, U(*h), Z(U(*w), "#8a5a34"), Z(U(*r), "#d8c8a0"), Z(E((0, 0, 0), (0.11, 0.26, 0.04)), "#5a6470") if False else tint(Z(E((0, 0, 0), (0.11, 0.26, 0.04)), "#5a6470"), *sc))


@spike("Woolly Cactus Columns", "Woolly column cactus with bright magenta blooms.", "flesh", "#7a9a7a", "cactus woolly desert flower")
def _(s):
    c, fl, wl = [], [], []
    for i, (y, x, h) in enumerate(((-0.17, 0.02, 0.13), (-0.08, -0.03, 0.21), (0.02, 0.025, 0.26), (0.11, -0.02, 0.18), (0.19, 0.02, 0.12))):
        c.append(displace(TB([(x, y, 0), (x, y, h)], [0.03, 0.028]), 0.005, lambda P, x=x, y=y: np.cos(np.arctan2(P[:, 1] - y, P[:, 0] - x) * 8)))
        for j in range(int(h / 0.03)):
            wl += [K((x + 0.028 * math.cos(a), y + 0.028 * math.sin(a), 0.03 + 0.03 * j), (x + 0.05 * math.cos(a), y + 0.05 * math.sin(a), 0.036 + 0.03 * j), 0.0058, 0.0038) for a in np.arange(4) * PI / 2 + 0.4 + j * 0.39]
        if i % 2 == 0:
            fl += [TB([(x, y, h + 0.02), (x + 0.02 * u, y + 0.02 * v, h + 0.05), (x + 0.038 * u, y + 0.038 * v, h + 0.052)], [0.009, 0.0115, 0.005]) for u, v, _ in RG(7, 1)]
    return J(0.0, U(*c), Z(U(*wl), "#f4f0e0"), Z(U(*fl), "#e02a8a"), Z(displace(rowbase(0.26, 0.075, 0.032), 0.004, wave_noise(s, 70, 2, 8)), "#c8a878"))


@spike("Fairground Flag Lances", "Jousting lances with fluttering pennants.", "bone", "#e8e0d0", "joust lance flag pennant knight", cut=None)
def _(s):
    p, fl = [], []
    cs = ("#d8283a", "#2a5ac8", "#f0c02a", "#2a9a4a", "#8a3ab0")
    for i, y in enumerate(along(5, 0.18)):
        t = 0.1 * (i - 2)
        lc = lathe([(0, 0), (0.0125, 0), (0.0125, 0.05), (0.03, 0.058), (0.016, 0.1), (0.0075, 0.28), (0, 0.31)], 0.002)
        st = (Shape(lambda P: np.sin(np.arctan2(P[:, 1], P[:, 0]) + P[:, 2] * 75) * 0.01, v3((-0.04, -0.04, 0)), v3((0.04, 0.04, 0.32))), cs[i])
        p.append(MV((lc, [st]), (0, y, 0.0), (t, 0, 0)))
        f = warp(TR(SL([(0, 0), (0, 0.055), (0.11, 0.04), (0.075, 0.027), (0.11, 0.012)], 0.0125, 0.003), (0.0, 0, 0.2)), lambda P: np.stack([P[:, 0], P[:, 1] - 0.013 * np.sin(P[:, 0] * 60), P[:, 2]], 1), 0.016)
        fl.append(MV(Z(f, cs[(i + 2) % 5]), (0, y, 0), (t, 0, 0.35)))
    return J(0.0, *p, *fl, Z(rowbase(0.24, 0.055, 0.034), "#5a4030"))


@spike("Bone Antler Hedge", "Shed antlers planted upright in rows.", "bone", "#b89a70", "antler bone shed deer hedge")
def _(s):
    a = [rowbase(0.25, 0.055, 0.034)]
    for i, y in enumerate(along(5, 0.18)):
        sg = (-1) ** i
        m = curve((0.02 * sg, y, 0), (0.09 * sg, y, 0.08), (0.05 * sg, y - 0.02, 0.2), (0.1 * sg, y - 0.03, 0.29), n=10)
        a.append(TB(m, TP(0.018, 0.0065, 10)))
        a += [TB([m[k], T(v3(m[k]) + v3((-0.05 * sg, 0.03 * (-1) ** k, 0.035))), T(v3(m[k]) + v3((-0.055 * sg, 0.035 * (-1) ** k, 0.085)))], [0.0125, 0.0095, 0.005]) for k in (3, 5, 7)]
    return B(0.006, *a)


@spike("Shark Fin School", "Grey fins cutting through a strip of water.", "slime", "#5a6a7a", "shark fin school sea water")
def _(s):
    f = [TR(sail(SO([(-0.09, 0), (-0.04, 0.085), (0.05, 0.16), (0.045, 0.08), (0.08, 0)], 4), 0.03), (x, y, 0.0), (0, x * 2, 0.15 * (-1) ** i), k) for i, (x, y, k) in enumerate(((0.0, -0.19, 1.0), (0.06, -0.09, 0.8), (-0.055, -0.04, 0.95), (0.03, 0.06, 1.15), (-0.045, 0.15, 0.8), (0.04, 0.21, 0.65)))]
    wt = Z(displace(E((0, 0, 0), (0.12, 0.29, 0.034)), 0.006, lambda P: np.sin(P[:, 1] * 60 + 3 * np.sin(P[:, 0] * 25))), "#2a7ab8")
    fm = Z(U(*[TO((x, y, 0.024), 0.045 * k, 0.009) for x, y, k in ((0.0, -0.19, 1.0), (0.06, -0.09, 0.8), (-0.055, -0.04, 0.95), (0.03, 0.06, 1.15), (-0.045, 0.15, 0.8), (0.04, 0.21, 0.65))]), "#f0f8fc")
    return J(0.0, U(*f), wt, fm)


@spike("Corkscrew Vine Tendrils", "Springy green coils reaching for the light.", "flesh", "#6ab03a", "vine tendril coil plant spring")
def _(s):
    v = []
    for i, y in enumerate(along(6, 0.19)):
        h = 0.17 + 0.04 * ((i * 5) % 4)
        q = [(x, y + yy, z) for x, yy, z in helix(0.034, 0.008, 0.02, h, 3.5, 40, i)]
        v.append(TB([(0, y, 0)] + q, [0.0145] + TP(0.013, 0.0055, 40)))
    lf = Z(U(*[TR(leaf([0.008, 0.026, 0.024, 0.004], 0.08, 0.012), (0.045 * (-1) ** i, y, 0.01), (0.2, 0.9 * (-1) ** i, 0)) for i, y in enumerate(along(7, 0.21))]), "#3a7a2a")
    return J(0.0, B(0.004, *v), lf, rowbase(0.24, 0.05, 0.03))


@spike("Crown Jewel Ridge", "Cut gems in gold claws, largest in the middle.", "metal", "#dcae4a", "jewel gem crown gold treasure")
def _(s):
    cl, gm = [rowbase(0.24, 0.045, 0.034)], []
    for (y, k), c in zip(zip(along(7, 0.2), (0.55, 0.72, 0.9, 1.15, 0.9, 0.72, 0.55)), ("#2ac070", "#d8204a", "#2a6ae0", "#f4f8ff", "#2a6ae0", "#d8204a", "#2ac070")):
        f = lambda P, y=y, k=k: np.max([np.abs(P[:, 0]) * math.cos(a) + np.abs(P[:, 1] - y) * math.sin(a) for a in (0.0, PI / 4, PI / 2)], 0)  # noqa: E731
        g = Shape(lambda P, f=f, k=k: np.maximum(np.maximum(f(P) - 0.034 * k, (f(P) * 0.75 + (P[:, 2] - 0.11 * k) - 0.034 * k) * 0.8), (f(P) - (P[:, 2] - 0.035 * k) * 0.8) * 0.75), v3((-0.04, y - 0.04, 0.03 * k)), v3((0.04, y + 0.04, 0.15 * k)))
        gm.append(Z(g, c))
        cl += [TB([(0.01 * u, y + 0.01 * v, 0.01), (0.03 * k * u, y + 0.03 * k * v, 0.055 * k), (0.036 * k * u, y + 0.036 * k * v, 0.1 * k)], [0.009, 0.0078, 0.0068]) for u, v, _ in RG(4, 1, phase=PI / 4)]
    return J(0.0, U(*cl), *gm)


@spike("Bent Paperclip Spikes", "Unfolded office wire sharpened out of boredom.", "metal", "#a8b0bc", "paperclip office wire funny", cut=None)
def _(s):
    w = []
    for i, y in enumerate(along(7, 0.2)):
        k = 0.8 + 0.12 * (i % 3)
        q = [(0, 0, 0), (0.0, 0, 0.12), (0.012, 0, 0.142), (0.034, 0, 0.142), (0.046, 0, 0.12), (0.046, 0, 0.05), (0.034, 0, 0.034), (0.022, 0, 0.034), (0.016, 0, 0.05), (0.016, 0, 0.1), (0.028, 0, 0.2), (0.02, 0, 0.29)]
        w.append(TR(TB(q, [0.0065] * 10 + [0.006, 0.0036]), (-0.018, y, 0), (0.15 * (-1) ** i, 0, 0.6 * i), k))
    cs = [Z(q, c) for q, c in zip(w, ("#e0303a", "#a8b0bc", "#2a8ae0", "#f0c02a", "#a8b0bc", "#3ab05a", "#e07ac0"))]
    er = tint(BX((0, 0, 0), (0.05, 0.25, 0.034), round_r=0.01), (BX((0, 0.3, 0), (0.1, 0.18, 0.1)), "#3a6ab8"))
    return J(0.0, *cs, (er[0], [(grow(er[0], 0.002), "#e87a8a")] + er[1]))


@spike("Venus Trap Teeth Row", "Toothed traps gaping open along the back.", "flesh", "#6aa03a", "flytrap plant carnivorous teeth", size=0.4)
def _(s):
    lb, pk, tt = [rowbase(0.25, 0.045, 0.03)], [], []
    for i, y in enumerate(along(4, 0.17)):
        k = (0.85, 1.05, 1.05, 0.8)[i]
        for sg in (-1, 1):
            R_ = lambda q: TR(q, (0, y, 0.06), (0, sg * 0.55, 0), k)  # noqa: E731
            lb.append(R_(E((0, 0, 0.06), (0.016, 0.062, 0.066))))
            pk.append(R_(E((-sg * 0.012, 0, 0.066), (0.0085, 0.048, 0.05))))
            tt += [R_(TB([(0, 0.055 * math.sin(a), 0.06 + 0.062 * math.cos(a)), (-sg * 0.01, 0.085 * math.sin(a), 0.06 + 0.095 * math.cos(a)), (-sg * 0.026, 0.1 * math.sin(a), 0.06 + 0.112 * math.cos(a))], [0.0075, 0.0062, 0.0042])) for a in np.linspace(-1.3, 1.3, 8)]
        lb.append(TB([(0, y, 0), (0, y, 0.08)], [0.018, 0.016]))
    return J(0.0, B(0.006, *lb), Z(U(*pk), "#d83a5a"), Z(U(*tt), "#d8e08a"))


@spike("Dragon Boat Oar Row", "Crossed paddles painted in festival red.", "bone", "#a8703a", "oar paddle boat festival wood", cut=None)
def _(s):
    o, bl = [], []
    for i, y in enumerate(along(5, 0.18)):
        for sg in (-1, 1):
            R_ = lambda q: TR(q, (0, y + 0.012 * sg, 0.0), (0, sg * 0.38, 0))  # noqa: E731
            o.append(R_(C((0, 0, 0), (0, 0, 0.2), 0.0085)))
            bl.append(R_(SL(SO([(-0.009, 0.17), (-0.024, 0.2), (-0.026, 0.28), (0, 0.3), (0.026, 0.28), (0.024, 0.2), (0.009, 0.17)], 2), 0.013, 0.004)))
    b = U(*bl)
    st = (Shape(lambda P: np.abs(np.hypot(P[:, 0], P[:, 2]) - 0.255) - 0.0125, v3((-0.2, -0.3, 0.1)), v3((0.2, 0.3, 0.3))), "#f0c84a")
    return J(0.0, U(*o), tint(Z(b, "#c8281e"), st), Z(U(rowbase(0.24, 0.055, 0.034), TB([(0, -0.2, 0.052), (0, 0.2, 0.052)], [0.012, 0.012])), "#4a3020"))


@gear("Beekeeper Veil Hat", "Straw hat, mesh veil and a few angry visitors.", "flesh", "#e0c078", "beekeeper bee veil straw hat garden")
def _(s):
    h = displace(lathe([(0, 0.03), (0.25, 0.02), (0.255, 0.034), (0.14, 0.055), (0.125, 0.15), (0.09, 0.18), (0, 0.185)], 0.008), 0.003, lambda P: np.sin(np.hypot(P[:, 0], P[:, 1]) * 260) + np.sin(P[:, 2] * 260) * 0.5)
    vl = [TB([(0.215 * x, 0.215 * y, 0.03), (0.2 * x, 0.2 * y, -0.1), (0.17 * x, 0.17 * y, -0.24)], [0.0055] * 3) for x, y, _ in RG(26, 1)] + [TO((0, 0, z), r, 0.0055) for z, r in ((-0.015, 0.211), (-0.055, 0.206), (-0.095, 0.2), (-0.135, 0.192), (-0.175, 0.184))] + [TO((0, 0, -0.235), 0.171, 0.014)]
    bd = Z(TO((0, 0, 0.065), 0.137, 0.013), "#5a3a20")
    be = [MV(tint(Z(E((0, 0, 0), (0.014, 0.022, 0.014)), "#f8c82a"), (BX((0, 0.004, 0), (0.03, 0.004, 0.03)), INK), (BX((0, 0.016, 0), (0.03, 0.004, 0.03)), INK)), p, (0, 0, a)) for p, a in (((0.09, -0.19, -0.07), 0.5), ((-0.12, -0.165, -0.15), -0.8), ((0.05, -0.1, 0.165), 1.2))]
    return J(0.0, h, Z(U(*vl), "#3a3a40"), bd, *be)


@spike("Fossil Ammonite Row", "Coiled fossils standing on edge in old rock.", "bone", "#b09470", "fossil ammonite shell stone ancient")
def _(s):
    a = []
    for i, (y, k) in enumerate(zip(along(4, 0.17), (0.75, 1.1, 0.95, 0.7))):
        q = [(0, 0.075 * math.exp(-0.17 * t) * math.cos(t), 0.075 * math.exp(-0.17 * t) * math.sin(t)) for t in np.linspace(0, 13, 46)]
        c = displace(TB(q, [0.036 * math.exp(-0.17 * t) + 0.004 for t in np.linspace(0, 13, 46)]), 0.0035, lambda P: np.sin(np.arctan2(P[:, 2], P[:, 1]) * 26))
        a.append(TR(c, (0, y, 0.09 * k), (0.4 * i, 0, 0.5 * (-1) ** i), k))
    return J(0.0, U(*a), Z(displace(rowbase(0.27, 0.075, 0.04), 0.008, wave_noise(s, 40, 3, 8)), "#6a6258"))


@spike("Thunderbolt Fence", "Zigzag bolts of solid lightning.", "glow", "#ffe040", "lightning bolt thunder storm electric")
def _(s):
    b = [TR(SL([(-0.024, 0), (0.0, 0.1), (-0.036, 0.1), (0.0, 0.29), (0.004, 0.15), (0.04, 0.15), (0.02, 0)], 0.022, 0.003), (0.02 * (-1) ** i, y, 0), (-0.3 * y, 0.1 * (-1) ** i, 1.1 * (-1) ** i), k) for i, (y, k) in enumerate(zip(along(7, 0.2), (0.6, 0.8, 0.95, 1.05, 0.95, 0.8, 0.6)))]
    return J(0.0, U(*b), Z(B(0.012, *[S((0.02 * (-1) ** i, y, 0.005), 0.05) for i, y in enumerate(along(8, 0.2))]), "#4a5468"))


@spike("Honeycomb Terraces", "Waxy hexagon towers dripping with honey.", "bone", "#e8a830", "honeycomb hexagon bee honey wax")
def _(s):
    rng = np.random.default_rng(s)
    hx, hl = [], []
    for j in range(13):
        for i in (-1, 0, 1):
            x, y = 0.036 * i + (0.018 if j % 2 else 0), -0.2 + 0.0315 * j
            h = max(0.02, 0.2 - 1.1 * abs(y) * 0.6 - 0.07 * abs(i) + rng.uniform(-0.025, 0.035))
            p = [(x + 0.0212 * math.cos(a), y + 0.0212 * math.sin(a)) for a in np.arange(6) * PI / 3 + PI / 6]
            hx.append(flat(p, h / 2, h / 2, 0.002))
            hl.append(flat([(x + (u - x) * 0.7, y + (v - y) * 0.7) for u, v in p], h, 0.014, 0.001))
    dr = Z(B(0.004, *[TB([(x, y, z), (x * 1.6, y, z - 0.012), (x * 1.8, y, z - 0.012 - L)], [0.013, 0.0105, 0.0125]) for x, y, z, L in ((0.045, -0.05, 0.1, 0.04), (-0.045, 0.03, 0.1, 0.055), (0.05, 0.08, 0.075, 0.03))]), "#ffc03a")
    b = cut(U(*hx, rowbase(0.24, 0.06, 0.03)), 0.001, U(*hl), "#a85a12")
    return J(0.0, b, dr)


@spike("Broken Bottle Row", "Jagged green and brown glass from a rough night.", "slime", "#2e7a4a", "glass bottle broken shard", cut=None)
def _(s):
    b = []
    for i, y in enumerate(along(5, 0.18)):
        h = 0.13 + 0.035 * ((i * 2) % 3)
        q = Shape(lambda P, y=y, h=h, i=i: np.maximum(np.abs(np.hypot(P[:, 0], P[:, 1] - y) - 0.03) - 0.006, P[:, 2] - h - 0.03 * np.sin(np.arctan2(P[:, 1] - y, P[:, 0]) * 3 + i) - 0.026 * np.abs(((np.arctan2(P[:, 1] - y, P[:, 0]) * 7 / (2 * PI) + i * 0.3) % 1) * 2 - 1)) * 0.6, v3((-0.04, y - 0.04, 0)), v3((0.04, y + 0.04, h + 0.065)))
        b.append(TR(Z(U(q, disc((0, y, 0.012), 0.035, 0.013)), "#000000")[0], (0.02 * (-1) ** i, 0, 0), (0, 0.12 * (-1) ** i, 0)))
    lb = [(BX((0.03 * (-1) ** i, y - 0.03, 0.065), (0.026, 0.02, 0.022)), "#f0e4c0") for i, y in enumerate(along(5, 0.18)) if i % 2]
    return J(0.0, tint(U(*b), (BX((0, 0.0, 0.1), (0.1, 0.045, 0.2)), "#7a4a1e"), (BX((0, 0.18, 0.1), (0.1, 0.045, 0.2)), "#7a4a1e"), *lb), Z(rowbase(0.24, 0.065, 0.032), "#6a6a6a"))


@spike("Candelabra Ridge", "Branching silver holding wind-blown candles.", "metal", "#b8bec8", "candle candelabra silver flame gothic", cut=None)
def _(s):
    m, w, f = [rowbase(0.24, 0.045, 0.034)], [], []
    for y, h in zip(along(3, 0.16), (0.12, 0.16, 0.12)):
        m += [C((0, y, 0), (0, y, h), 0.0095), S((0, y, h * 0.5), 0.016), M(TB(curve((0, y, h * 0.5), (0.05, y, h * 0.35), (0.085, y, h * 0.5), (0.08, y, h * 0.85), n=9), [0.0078] * 9))]
        for x, z in ((0, h), (0.08, h * 0.85), (-0.08, h * 0.85)):
            m.append(TR(lathe([(0, 0), (0.021, 0.004), (0.023, 0.014), (0, 0.014)], 0.002), (x, y, z)))
            w += [C((x, y, z + 0.01), (x, y, z + 0.065), 0.0125, 0.003), TB([(x + 0.011, y, z + 0.06), (x + 0.0145, y, z + 0.035)], [0.0055, 0.0065])]
            f.append(flame((x, y, z + 0.06), 0.05, 0.0105, 0.25))
    return J(0.0, U(*m), Z(U(*w), "#f4ecd8"), Z(U(*f), FIRE))


@spike("Grand Piano Keys", "Ivory and ebony keys flipped up like teeth.", "bone", "#f4f0e4", "piano key music black white")
def _(s):
    k, b = [], []
    for i, y in enumerate(np.linspace(-0.21, 0.21, 12)):
        h = 0.16 + 0.035 * math.sin(i * 0.9)
        k.append(TR(BX((0, 0, h / 2), (0.036, 0.0155, h / 2 + 0.01), round_r=0.003), (0, y, 0), (0, 0.1 * math.sin(i * 0.9), 0)))
        if i % 7 not in (2, 6) and i < 11:
            b.append(TR(BX((0.012, 0, h / 2 + 0.035), (0.03, 0.0095, h / 2 + 0.015), round_r=0.003), (0.012, y + 0.019, 0), (0, 0.1 * math.sin(i * 0.9), 0)))
    return J(0.0, U(*k), Z(U(*b), INK), Z(BX((0, 0, 0), (0.06, 0.25, 0.034), round_r=0.008), "#1a1416"))


@spike("Sea Dragon Trident Tips", "Coral-crusted tridents of a drowned army.", "metal", "#3a8a7a", "trident sea bronze verdigris coral", cut=None)
def _(s):
    t, co = [], []
    for i, (y, k) in enumerate(zip(along(5, 0.18), (0.8, 1.0, 1.1, 1.0, 0.8))):
        R_ = lambda q: TR(q, (0, y, 0), (0.1 * (-1) ** i, 0.12 * math.sin(i * 2), 0.5 * (-1) ** i), k)  # noqa: E731
        t.append(R_(U(C((0, 0, 0), (0, 0, 0.17), 0.0095), K((0, 0, 0.16), (0, 0, 0.28), 0.0115, 0.0045), M(TB([(0, 0, 0.16), (0.04, 0, 0.165), (0.046, 0, 0.2), (0.038, 0, 0.26)], [0.0095, 0.0105, 0.01, 0.0045])), M(cone((0.044, 0, 0.215), (1, 0, -0.7), 0.026, 0.0075, 0.004)), TO((0, 0, 0.15), 0.0115, 0.006))))
        co += [R_(S((0.009 * math.cos(a), 0.009 * math.sin(a), 0.02 + 0.017 * a), 0.0125)) for a in np.linspace(0, 6, 7)]
    return J(0.0, U(*t), Z(B(0.005, *co), "#e8886a"), Z(displace(rowbase(0.25, 0.065, 0.036), 0.007, wave_noise(s, 45, 3, 8)), "#c8b890"))
