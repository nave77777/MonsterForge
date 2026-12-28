"""v0.5 catalog, part o: 30 legs and 30 tails (each group ends with creatures of myth)."""
from forms2 import *  # noqa: F401,F403
from forms2 import B, PI, math, np

BACK = [(0, 0, 0), (0, 0.13, -0.42), (0, -0.02, -0.84)]  # thigh forward, shin back


def toes(xs, y, z, r, L=0.0):
    return [TB([(x * 0.7, y + 0.09, z + 0.02), (x, y, z), (x * 1.05, y - L, z - 0.006)], [r * 1.05, r, r * 0.8]) for x in xs]


def nails(xs, y, z, L, r, c="#2a2422"):
    return Z(U(*[cone((x, y, z), (x * 0.6, -1, -0.45), L, r, 0.005) for x in xs]), c)


def curl(a, r0, L, h=0.1, n=14):
    return curve((0, 0, 0), (0, L * 0.35, -h), (0, L * 0.75, -h * 1.5), a, n=n)


# ====================================================================== LEGS


@legp("Hippo Stump", "Barrel-thick leg with four blunt toes.", "flesh", "#8a6a78", "hippo stump thick river", surf="skin", size=0.8)
def _(s):
    b = B(0.04, TB([(0, 0, 0), (0, 0.03, -0.35), (0, 0, -0.72)], [0.17, 0.135, 0.12]), E((0, -0.03, -0.8), (0.14, 0.15, 0.09)))
    w = U(*[TB([(0.15 * math.cos(t), 0.02 + 0.15 * math.sin(t), z + 0.01 * math.sin(t * 3)) for t in np.linspace(0, 2 * PI, 26)], [0.0085] * 26) for z in (-0.52, -0.6, -0.68)])
    return J(0.004, cut(b, 0.008, w, "#6a4a58"), Z(U(*[E((x, y, -0.845), (0.034, 0.03, 0.036)) for x, y in ((-0.1, -0.115), (-0.036, -0.165), (0.036, -0.165), (0.1, -0.115))]), "#d8b8a8"))


@legp("Rabbit Thumper", "Coiled haunch and an oversized padded foot.", "flesh", "#c8a888", "rabbit bunny jump cute", surf="fur")
def _(s):
    b = B(0.04, E((0, 0.03, -0.14), (0.13, 0.19, 0.2)), TB([(0, 0.02, -0.28), (0, 0.17, -0.5), (0, 0.13, -0.8)], [0.09, 0.055, 0.05]), TB([(0, 0.14, -0.82), (0, -0.05, -0.855), (0, -0.25, -0.85)], [0.052, 0.055, 0.062]), *[S((x, -0.3, -0.855), 0.036) for x in (-0.05, 0, 0.05)])
    p = Z(U(E((0, -0.22, -0.905), (0.045, 0.045, 0.013)), *[E((x, -0.305, -0.888), (0.0175, 0.018, 0.012)) for x in (-0.05, 0, 0.05)]), "#f0a0a8")
    return J(0.003, tint(b, (E((0, -0.1, -0.88), (0.12, 0.3, 0.04)), "#f8f0e8")), p)


@legp("Camel Sand Pad", "Knobby-kneed leg on a broad two-toed cushion.", "flesh", "#c89a62", "camel desert sand knee", surf="fur")
def _(s):
    b = B(0.024, TB([(0, 0, 0), (0, -0.01, -0.42), (0, 0.03, -0.8)], [0.12, 0.055, 0.045]), E((0, -0.02, -0.43), (0.07, 0.075, 0.075)), E((0, -0.04, -0.855), (0.11, 0.14, 0.045)))
    b = V(b, 0.006, TR(SL([(-0.012, 0), (0.012, 0), (0.0, 0.14)], 0.2), (0, -0.2, -0.86), (-PI / 2, 0, 0)))
    return J(0.003, tint(b, (E((0, -0.075, -0.43), (0.05, 0.04, 0.05)), "#8a6a4a")), Z(M(E((0.055, -0.16, -0.85), (0.026, 0.03, 0.024))), "#4a3828"))


@legp("Rhino Pillar", "Armour-plated column with three broad toes.", "flesh", "#7a7a7e", "rhino armour heavy plate", surf="skin", size=0.95)
def _(s):
    b = B(0.02, TB([(0, 0, 0), (0, 0.05, -0.4), (0, 0, -0.76)], [0.15, 0.1, 0.095]), E((0, -0.03, -0.83), (0.115, 0.125, 0.065)))
    pl = [displace(V(E((0, 0.0, -0.08), (0.185, 0.185, 0.2)), 0.004, E((0, 0, -0.3), (0.16, 0.16, 0.18))), 0.005, cell_pattern(0.04, s, 0.3)), V(TR(E((0, 0, 0), (0.135, 0.135, 0.12)), (0, 0.04, -0.4)), 0.004, E((0, 0.02, -0.54), (0.115, 0.115, 0.1)))]
    return J(0.006, U(b, *pl), Z(U(E((0, -0.13, -0.85), (0.05, 0.04, 0.04)), M(E((0.085, -0.075, -0.855), (0.036, 0.045, 0.036)))), "#3a3634"))


@legp("Heron Wader", "Reed-thin wading leg with endless spread toes.", "scales", "#5a7a5a", "heron bird wade thin swamp")
def _(s):
    b = B(0.008, E((0, 0, 0.0), (0.075, 0.085, 0.12)), TB([(0, 0, -0.08), (0, 0.045, -0.42), (0, 0, -0.87)], [0.036, 0.02, 0.018]), S((0, 0.045, -0.42), 0.032), *[TB([(0, 0, -0.87), (x * 0.55, y * 0.55, -0.875), (x, y, -0.892)], [0.02, 0.0135, 0.0085]) for x, y in ((-0.17, -0.2), (0.0, -0.3), (0.17, -0.2), (0.0, 0.19))])
    f = Z(U(*[TR(E((0, 0, -0.06), (0.024, 0.01, 0.08)), (0.07 * math.cos(t), 0.08 * math.sin(t), -0.03), (0.2 * math.sin(t), -0.2 * math.cos(t), t)) for t in np.arange(11) * 2 * PI / 11]), "#8a9ab0")
    w = Z(U(*[TB([(0.02 * sg, 0.01, -0.6 - 0.1 * i), (0.06 * sg, 0.0, -0.66 - 0.1 * i), (0.05 * sg, 0.0, -0.74 - 0.1 * i)], [0.0095, 0.012, 0.005]) for i, sg in ((0, 1), (1, -1))]), "#2e6a2e")
    return J(0.003, b, f, w)


@legp("Tortoise Trunk", "Scale-studded elephantine leg with stubby claws.", "scales", "#8a7a4a", "tortoise turtle scale slow", surf="scales", size=0.7)
def _(s):
    b = B(0.03, TB([(0, 0, 0), (0.0, 0.04, -0.3), (0, 0, -0.58)], [0.14, 0.12, 0.105]), E((0, -0.01, -0.62), (0.125, 0.125, 0.045)))
    k = Z(U(*[TR(TR(lathe([(0, 0), (0.036, 0), (0.015, 0.024), (0, 0.027)], 0.004)), T(v3((0.118 * math.cos(t), 0.03 + 0.118 * math.sin(t), z))), aim((math.cos(t), math.sin(t), 0.1))) for z, n in ((-0.22, 7), (-0.32, 8), (-0.42, 7), (-0.52, 8)) for t in np.linspace(PI + 0.2, 2 * PI - 0.2, n) + (0.1 if n == 7 else 0)]), "#c8a84a")
    return J(0.003, b, k, Z(U(*[cone((0.115 * math.sin(t), -0.115 * math.cos(t), -0.62), (math.sin(t), -math.cos(t), -0.35), 0.055, 0.021, 0.009) for t in np.linspace(-1.1, 1.1, 5)]), "#3a3020"))


@legp("Grasshopper Spring Leg", "Folded jumping leg, spined along the shin.", "chitin", "#7ab03a", "grasshopper cricket jump insect", surf="chitin", size=1.1)
def _(s):
    f = B(0.01, TB([(0, 0, 0), (0, 0.13, 0.06), (0, 0.33, 0.13), (0, 0.5, 0.17)], [0.055, 0.1, 0.06, 0.036]))
    ch = [(U(*[TR(BX((0, 0, 0), (0.2, 0.005, 0.075)), (0, 0.08 + 0.042 * i, 0.03 + 0.017 * i), (0.65, 0, 0)) for i in range(8)]), "#4a7a1e")]
    t = TB([(0, 0.51, 0.16), (0, 0.34, -0.35), (0, 0.16, -0.8)], [0.036, 0.021, 0.0195])
    sp = Z(U(*[M(cone((0.01, 0.51 - 0.39 * k + 0.012, 0.16 - 1.07 * k), (0.8, 0.7, -0.5), 0.05, 0.0095, 0.004)) for k in np.linspace(0.25, 0.82, 8)]), "#d8382a")
    ft = TB([(0, 0.16, -0.8), (0, 0.08, -0.87), (0, -0.07, -0.89)], [0.021, 0.018, 0.013])
    return J(0.0, tint(f, *ch), Z(U(t, S((0, 0.5, 0.165), 0.045)), "#d8602a"), sp, B(0.004, ft, M(TB([(0, -0.06, -0.89), (0.026, -0.11, -0.9)], [0.0115, 0.005]))))


@legp("Flea Hopper", "Bristly over-bent leg for ridiculous jumps.", "chitin", "#6a2e1a", "flea bristle jump insect parasite", surf="chitin", size=0.9)
def _(s):
    b = B(0.008, E((0, 0.02, -0.04), (0.085, 0.13, 0.11)), TB([(0, 0.06, -0.08), (0, 0.26, -0.2)], [0.085, 0.075]), TB([(0, 0.27, -0.21), (0, -0.02, -0.52)], [0.06, 0.036]), *[TB([a, c], [r, r * 0.7]) for a, c, r in (((0, -0.02, -0.52), (0, 0.09, -0.65), 0.034), ((0, 0.09, -0.65), (0, 0.05, -0.76), 0.028), ((0, 0.05, -0.76), (0, -0.05, -0.86), 0.025))], M(cone((0.0, -0.05, -0.86), (0.4, -1, -0.3), 0.08, 0.014, 0.005)))
    h = [((0.0, 0.31, -0.16), (0, 1, 0.3)), ((0.05, 0.27, -0.13), (0.7, 0.6, 0.6)), ((-0.05, 0.27, -0.13), (-0.7, 0.6, 0.6)), ((0.03, 0.18, -0.34), (0.7, 0.5, -0.6)), ((-0.03, 0.18, -0.34), (-0.7, 0.5, -0.6)), ((0.02, 0.07, -0.45), (0.6, 0.6, -0.6)), ((-0.02, 0.07, -0.45), (-0.6, 0.6, -0.6)), ((0.01, 0.1, -0.63), (0.5, 1, -0.2)), ((-0.01, 0.1, -0.63), (-0.5, 1, -0.2)), ((0, 0.065, -0.75), (0, 1, -0.5)), ((0.06, 0.1, 0.0), (0.8, 0.5, 0.5)), ((-0.06, 0.1, 0.0), (-0.8, 0.5, 0.5))]
    return J(0.0, b, Z(U(*[cone(p, d, 0.11, 0.0095, 0.004) for p, d in h]), "#1e100a"))


@legp("Starfish Sucker Leg", "Bumpy orange ray lined with tube feet.", "flesh", "#e87a2e", "starfish tube feet sea sucker", surf="warty")
def _(s):
    p = curve((0, 0, 0), (0, 0.18, -0.3), (0, 0.15, -0.72), (0, -0.2, -0.86), n=14)
    b = TB(p, TP(0.13, 0.036, 14))
    t = []
    for i in range(2, 14):
        for sg in (-1, 1):
            q = v3(p[i]) + v3((sg * 0.04 * (1 - i / 22), -0.1 * (1 - i / 18), -0.02))
            t += [TB([T(q), T(q + v3((sg * 0.012, -0.045, -0.024)))], [0.014, 0.0115]), S(T(q + v3((sg * 0.012, -0.05, -0.027))), 0.0185)]
    n = Z(U(*[S(T(v3(p[i]) + v3((0.05 * u, 0.125 * (1 - i / 18), 0.03)) ), 0.021 - 0.0007 * i) for i in range(1, 13) for u in ((-1, 1) if i % 2 else (0,))]), "#f8d8a0")
    return J(0.003, b, Z(U(*t), "#f8c8a0"), n)


@legp("Pelican Splay Foot", "Stout orange shank with four fully webbed toes.", "slime", "#f0a03a", "pelican web bird sea splay", size=0.75)
def _(s):
    th = Z(displace(E((0, 0, -0.03), (0.12, 0.13, 0.16)), 0.012, wave_noise(s, 26, 2, 8)), "#f4f0ea")
    sk = TB([(0, 0, -0.12), (0, 0.04, -0.4), (0, 0, -0.7)], [0.06, 0.045, 0.045])
    tp = [(-0.2, -0.1), (-0.12, -0.27), (0.03, -0.31), (0.16, -0.2)]
    wb = flat([(0.03, 0.04), (-0.05, 0.02), (-0.2, -0.1), (-0.145, -0.17), (-0.12, -0.27), (-0.045, -0.25), (0.03, -0.31), (0.09, -0.23), (0.16, -0.2), (0.075, -0.03)], -0.745, 0.012, 0.004)
    return J(0.003, B(0.01, sk, wb, *[TB([(0, 0, -0.71), (x * 0.6, y * 0.6, -0.725), (x, y, -0.742)], [0.036, 0.024, 0.0165]) for x, y in tp]), th, Z(U(*[cone((x, y, -0.742), (x, y, -0.05), 0.04, 0.0115, 0.005) for x, y in tp]), "#3a2a1a"))


@legp("Dinosaur Thunder Leg", "Huge drumstick thigh and a three-clawed stomp.", "scales", "#6a5a3a", "dinosaur tyrant stomp thigh", surf="scales", size=1.2)
def _(s):
    b = B(0.04, E((0, 0.02, -0.12), (0.17, 0.23, 0.26)), TB([(0, 0.02, -0.28), (0, 0.17, -0.5), (0, 0.06, -0.84)], [0.13, 0.08, 0.06]), *[TB([(0, 0.04, -0.85), (x * 0.6, y * 0.55, -0.86), (x, y, -0.885)], [0.066, 0.055, 0.045]) for x, y in ((-0.15, -0.16), (0, -0.25), (0.15, -0.16))], TB([(0, 0.07, -0.76), (0, 0.17, -0.8)], [0.036, 0.024]))
    c = Z(U(*[BZ((x, y + 0.01, -0.875), (x * 1.15, y - 0.06, -0.85), (x * 1.2, y - 0.1, -0.88), (x * 1.2, y - 0.11, -0.92), 0.036, 0.008, 8) for x, y in ((-0.15, -0.16), (0, -0.25), (0.15, -0.16))], cone((0, 0.165, -0.8), (0, 1, -0.5), 0.07, 0.02, 0.006)), "#1e1a18")
    return J(0.0, tint(b, *[(TB([(0.19 * sg, 0.18, z), (0.17 * sg, 0.02, z - 0.05), (0.12 * sg, -0.08, z - 0.06)], [0.026, 0.021, 0.01]), "#2e2a1e") for sg in (-1, 1) for z in (0.02, -0.07, -0.16, -0.25)]), c)


@legp("Mammoth Fur Pillar", "Matted wool hanging over broad ivory toenails.", "flesh", "#6a3a1e", "mammoth wool ice age fur")
def _(s):
    rng = np.random.default_rng(s)
    b = TB([(0, 0, 0), (0, 0.03, -0.4), (0, 0, -0.82)], [0.15, 0.115, 0.115])
    f = []
    for z in np.linspace(0.05, -0.62, 9):
        for t in np.arange(11) * 2 * PI / 11 + rng.uniform(0, 0.6):
            d, r = v3((math.cos(t), math.sin(t), 0)), 0.13 + 0.03 * z
            c = v3((0, 0.03 * math.sin(-z * 3.8), z))
            f.append(TB([T(c + d * r * 0.8), T(c + d * (r + 0.04) + v3((0, 0, -0.08))), T(c + d * (r + 0.024) + v3((rng.uniform(-0.02, 0.02), 0, -0.21)))], [0.034, 0.031, 0.0075]))
    ft = Z(E((0, -0.01, -0.85), (0.135, 0.14, 0.05)), "#5a4a42")
    return J(0.0, B(0.008, b, *f), ft, Z(U(*[E((0.125 * math.sin(t), -0.01 - 0.13 * math.cos(t), -0.865), (0.028, 0.028, 0.03)) for t in np.linspace(-1.0, 1.0, 5)]), "#e8dcc0"))


@legp("Sock and Sandal", "The most feared footwear of all.", "flesh", "#d8a888", "sock sandal funny dad summer", surf="skin")
def _(s):
    a = TB([(0, 0, 0), (0, 0.04, -0.36), (0, 0.0, -0.62)], [0.11, 0.075, 0.056])
    k = tint(Z(B(0.03, TB([(0, 0.01, -0.5), (0, 0.0, -0.78)], [0.074, 0.066]), TB([(0, 0.02, -0.82), (0, -0.13, -0.835), (0, -0.23, -0.845)], [0.066, 0.064, 0.052])), "#f8f8f4"), *[(BX((0, 0, z), (0.2, 0.2, 0.011)), c) for z, c in ((-0.54, "#c8202e"), (-0.58, "#2a4ab0"))])
    k = (B(0.004, k[0], TO((0, 0.01, -0.5), 0.074, 0.013)), k[1])
    o = SO([(-0.06, 0.1), (0.06, 0.1), (0.075, -0.05), (0.09, -0.18), (0.05, -0.3), (-0.05, -0.3), (-0.08, -0.18), (-0.07, -0.05)], 3)
    sl = Z(flat(o, -0.905, 0.021, 0.008), "#5a3a24")
    st = Z(U(*[TB([(0.082 * math.cos(t) * k_, y + 0.0, -0.9 + h * math.sin(t)) for t in np.linspace(-0.1, PI + 0.1, 13)], [0.015] * 13) for y, h, k_ in ((-0.09, 0.135, 0.95), (-0.17, 0.12, 1.05))], TB([(0.085 * math.sin(t), 0.02 + 0.085 * math.cos(t), -0.83) for t in np.linspace(-1.9, 1.9, 13)], [0.013] * 13)), "#8a5a34")
    return J(0.0, a, k, sl, st, Z(BX((0.078, -0.09, -0.83), (0.013, 0.021, 0.021), (0, 0.2, 0), 0.004), "#c8ccd2"))


@legp("Ballet Pointe Slipper", "Poised on tiptoe in satin and ribbons.", "flesh", "#f0d0c0", "ballet dance slipper ribbon graceful")
def _(s):
    a = TB([(0, 0, 0), (0, 0.02, -0.2), (0, 0.035, -0.38), (0, 0.045, -0.5), (0, 0.02, -0.66)], [0.105, 0.08, 0.058, 0.068, 0.036])
    sh_ = Z(B(0.014, TB([(0, 0.02, -0.66), (0, -0.01, -0.78), (0, -0.012, -0.9)], [0.05, 0.055, 0.036]), S((0, 0.04, -0.68), 0.036)), "#f08aa8")
    rb = Z(U(*[TB([(0.052 * k * math.cos(t), 0.028 + 0.052 * k * math.sin(t), z0 + dz * math.sin(t + ph)) for t in np.linspace(0, 2 * PI, 26)], [0.0105] * 26) for z0, dz, ph, k in ((-0.58, 0.05, 0, 1.08), (-0.58, 0.05, PI, 1.08), (-0.5, 0.036, 0, 1.36))], M(TR(SL([(0, 0), (0.06, 0.03), (0.06, -0.03)], 0.0135, 0.004), (0, -0.036, -0.5))), M(TB([(0, -0.04, -0.5), (0.03, -0.05, -0.56), (0.026, -0.05, -0.62)], [0.0085, 0.0085, 0.006])), S((0, -0.042, -0.5), 0.0155)), "#f8b8cc")
    return J(0.0, a, sh_, rb)


@legp("Armoured Stiletto", "Needle heel, plated greave and gold trim.", "metal", "#8a2a3a", "stiletto heel armour greave elegant")
def _(s):
    a = B(0.012, TB([(0, 0, 0), (0, 0.03, -0.38)], [0.1, 0.066]), TB([(0, 0.03, -0.4), (0, 0.06, -0.54), (0, 0.03, -0.74)], [0.066, 0.07, 0.045]))
    f = TB([(0, 0.04, -0.74), (0, -0.07, -0.82), (0, -0.2, -0.88), (0, -0.28, -0.885)], [0.052, 0.05, 0.036, 0.018])
    h = K((0, 0.075, -0.75), (0, 0.09, -0.9), 0.026, 0.0085)
    g = Z(U(TO((0, 0.03, -0.38), 0.075, 0.014), TB([(0, -0.045, -0.4), (0, -0.02, -0.55), (0, -0.02, -0.7)], [0.014, 0.014, 0.01]), TO((0, 0.032, -0.73), 0.05, 0.011), cone((0, -0.045, -0.36), (0, -0.4, 1), 0.1, 0.03, 0.007), M(TB([(0.05, 0.0, -0.45), (0.062, 0.03, -0.55), (0.04, 0.0, -0.66)], [0.008, 0.008, 0.006]))), GOLD)
    return J(0.0, a, B(0.01, f, h), g)


@legp("Snowshoe Leg", "Fur boot strapped to a woven snowshoe.", "flesh", "#a87a50", "snowshoe winter fur boot arctic", surf="fur")
def _(s):
    a = B(0.02, TB([(0, 0, 0), (0, 0.03, -0.4), (0, 0.01, -0.78)], [0.12, 0.1, 0.085]), E((0, -0.07, -0.82), (0.08, 0.15, 0.06)))
    cf = Z(displace(TO((0, 0.03, -0.42), 0.1, 0.045), 0.012, wave_noise(s, 40, 2, 8)), "#f4ece0")
    o = SO([(0, -0.38), (0.13, -0.3), (0.16, -0.1), (0.1, 0.14), (0.025, 0.32), (-0.025, 0.32), (-0.1, 0.14), (-0.16, -0.1), (-0.13, -0.3)], 4)
    f = poly2(o)
    w = Shape(lambda P: np.maximum(np.minimum(np.sqrt((np.abs((((P[:, 0] + P[:, 1]) / 0.06) % 1) - 0.5) * 0.042) ** 2 + (P[:, 2] + 0.89) ** 2), np.sqrt((np.abs((((P[:, 0] - P[:, 1]) / 0.06) % 1) - 0.5) * 0.042) ** 2 + (P[:, 2] + 0.89) ** 2)) - 0.0068, f(P[:, 0], P[:, 1])), v3((-0.17, -0.4, -0.91)), v3((0.17, 0.34, -0.87)))
    return J(0.0, a, cf, Z(U(loop([(x, y, -0.89) for x, y in o], 0.0165), *[BX((0, y, -0.885), (k, 0.013, 0.013), round_r=0.004) for y, k in ((-0.21, 0.14), (0.05, 0.125))]), "#8a5a2a"), Z(w, "#e0c890"), Z(U(*[TB([(0.085 * math.cos(t), y, -0.88 + 0.12 * math.sin(t)) for t in np.linspace(0, PI, 11)], [0.013] * 11) for y in (-0.1, -0.02)]), "#3a2418"))


@legp("Unicycle Leg", "Saddle post, spinning pedals and one big wheel.", "metal", "#c8202e", "unicycle wheel circus pedal", size=1.0)
def _(s):
    f = U(S((0, 0, 0), 0.085), C((0, 0, -0.03), (0, 0, -0.32), 0.032), M(TB([(0, 0, -0.32), (0.055, 0, -0.38), (0.055, 0, -0.68)], [0.026, 0.021, 0.021])))
    X_ = lambda q: TR(q, (0, 0, -0.66), (0, PI / 2, 0))  # noqa: E731
    ty = Z(X_(displace(TO((0, 0, 0), 0.22, 0.034), 0.005, lambda P: np.sin(np.arctan2(P[:, 1], P[:, 0]) * 34))), "#1e1e22")
    sp = Z(X_(U(TO((0, 0, 0), 0.188, 0.0115), *[C((0.02 * x, 0.02 * y, 0.012 * (-1) ** i), (0.19 * x, 0.19 * y, 0), 0.0055) for i, (x, y, _) in enumerate(RG(16, 1))], C((0, 0, -0.075), (0, 0, 0.075), 0.021, 0.004))), "#c8ccd4")
    pd = Z(U(TB([(0.075, 0, -0.66), (0.085, -0.075, -0.6)], [0.0125, 0.0125]), BX((0.125, -0.08, -0.595), (0.045, 0.034, 0.0125), round_r=0.004), TB([(-0.075, 0, -0.66), (-0.085, 0.075, -0.72)], [0.0125, 0.0125]), BX((-0.125, 0.08, -0.725), (0.045, 0.034, 0.0125), round_r=0.004)), "#3a3e46")
    return J(0.0, f, ty, sp, pd)


@legp("Pogo Stick Leg", "Chrome pogo with foot rests and rubber tip.", "metal", "#2a8ad8", "pogo stick bounce toy spring")
def _(s):
    a = U(S((0, 0, 0), 0.09), C((0, 0, 0), (0, 0, -0.45), 0.05, 0.01), M(BX((0.1, 0, -0.42), (0.07, 0.036, 0.0135), round_r=0.006)))
    sp = Z(U(TB(helix(0.052, 0.052, -0.78, -0.45, 6, 90), [0.0125] * 90), C((0, 0, -0.4), (0, 0, -0.84), 0.024)), "#c8ccd6")
    g = Z(U(M(U(*[BX((0.06 + 0.026 * i, 0, -0.404), (0.007, 0.034, 0.008)) for i in range(4)])), lathe([(0, -0.9), (0.055, -0.9), (0.06, -0.87), (0.03, -0.8), (0, -0.8)], 0.006), *[TO((0, 0, z), 0.052, 0.0095) for z in (-0.12, -0.16)]), "#1e1e22")
    return J(0.0, tint(a, (BX((0, 0, -0.28), (0.1, 0.1, 0.03)), "#f8d83a")), sp, g)


@legp("Barber Pole Leg", "Red, white and blue candy-striped prosthetic.", "bone", "#f8f8f8", "barber pole stripe candy vintage")
def _(s):
    p = tint(C((0, 0, -0.16), (0, 0, -0.76), 0.06, 0.006), *[(Shape(lambda P, k=k: (np.abs((((np.arctan2(P[:, 1], P[:, 0]) / (2 * PI)) + P[:, 2] * 3.2 + k) % 1) - 0.5) - 0.125) * 0.06, v3((-0.08, -0.08, -0.77)), v3((0.08, 0.08, -0.15))), c) for k, c in ((0, "#d8202e"), (0.5, "#2a4ab8"))])
    m = Z(U(S((0, 0, 0), 0.1), lathe([(0, -0.18), (0.085, -0.18), (0.085, -0.13), (0.055, -0.08), (0, -0.05)], 0.006), lathe([(0, -0.9), (0.12, -0.9), (0.12, -0.87), (0.07, -0.82), (0.085, -0.78), (0.085, -0.74), (0, -0.74)], 0.006)), "#c8a03a")
    return J(0.0, p, m)


@legp("Scarecrow Straw Leg", "Patched trouser leg stuffed with straw.", "flesh", "#3a5a8a", "scarecrow straw patch farm autumn")
def _(s):
    a = B(0.02, TB([(0, 0, 0), (0.01, 0.05, -0.4), (0, 0, -0.74)], [0.125, 0.1, 0.105]))
    a = displace(a, 0.012, wave_noise(s, 14, 3, 10))
    pt = [(BX((0.02, -0.1, -0.36), (0.055, 0.1, 0.06), (0, 0.2, 0)), "#d8a02a"), (BX((-0.03, -0.1, -0.12), (0.045, 0.12, 0.04), (0, -0.15, 0)), "#c83a2a")]
    rp = Z(U(TO((0, 0.0, -0.69), 0.105, 0.015), TB([(0.02, -0.1, -0.69), (0.036, -0.13, -0.75), (0.03, -0.125, -0.8)], [0.0105, 0.0095, 0.009])), "#e8d8a8")
    rng = np.random.default_rng(s)
    st = Z(U(*[TB([(0.07 * r * math.cos(t), 0.07 * r * math.sin(t), -0.7), (0.12 * r * math.cos(t), 0.12 * r * math.sin(t), -0.82), (0.17 * r * math.cos(t + 0.1), 0.17 * r * math.sin(t + 0.1), -0.9 - rng.uniform(-0.02, 0.01))], [0.018, 0.0135, 0.006]) for r, n in ((1, 20), (0.6, 12), (0.25, 5)) for t in np.arange(n) * 2 * PI / n + rng.uniform(0, 1)]), STRAW)
    return J(0.0, tint(a, *pt), rp, st)


@legp("Grandfather Clock Leg", "Longcase clock with a swinging pendulum.", "bone", "#6a3a1e", "clock pendulum antique wood time")
def _(s):
    b = U(S((0, 0, 0), 0.1), BX((0, 0, -0.18), (0.11, 0.075, 0.11), round_r=0.008), BX((0, 0, -0.5), (0.08, 0.06, 0.24), round_r=0.006), BX((0, 0, -0.8), (0.11, 0.08, 0.075), round_r=0.008), BX((0, 0, -0.885), (0.125, 0.095, 0.021), round_r=0.006), BX((0, 0, -0.295), (0.12, 0.085, 0.0125), round_r=0.005))
    b = cut(b, 0.003, BX((0, -0.06, -0.52), (0.055, 0.036, 0.18), round_r=0.01), "#1e100a")
    d = Z(C((0, -0.07, -0.18), (0, -0.084, -0.18), 0.085, 0.003), "#f8f0dc")
    h = Z(U(TB([(0, -0.09, -0.18), (0.034, -0.09, -0.15)], [0.0062, 0.005]), TB([(0, -0.09, -0.18), (-0.012, -0.09, -0.115)], [0.0055, 0.0045]), *[S((0.07 * x, -0.085, -0.18 + 0.07 * y), 0.0062) for x, y, _ in RG(12, 1)]), INK)
    p = Z(U(TR(TO((0, 0, 0), 0.087, 0.0095), (0, -0.078, -0.18), (PI / 2, 0, 0)), TB([(0, -0.036, -0.34), (0.024, -0.036, -0.62)], [0.0075, 0.0075]), TR(disc((0, 0, 0), 0.034, 0.0105, 0.004), (0.025, -0.04, -0.63), (PI / 2, 0, 0)), M(S((0.1, -0.03, -0.055), 0.021))), GOLD)
    return J(0.0, b, d, h, p)


@legp("Mushroom Stalk Leg", "Springy toadstool stem planted cap-down.", "flesh", "#f0e4d0", "mushroom toadstool forest spotted", size=0.8)
def _(s):
    st = B(0.014, TB([(0, 0, 0), (0.02, 0.03, -0.36), (0, 0, -0.72)], [0.095, 0.062, 0.07]), S((0, 0, 0), 0.1))
    rg = TR(displace(lathe([(0.055, -0.3), (0.13, -0.37), (0.135, -0.36), (0.06, -0.27)], 0.004), 0.004, lambda P: np.sin(np.arctan2(P[:, 1], P[:, 0]) * 16)), (0.018, 0.028, 0))
    c = lathe([(0, -0.74), (0.2, -0.75), (0.215, -0.79), (0.15, -0.86), (0, -0.89)], 0.01)
    gl = Z(U(*[BX((0.13 * x, 0.13 * y, -0.745), (0.075, 0.0055, 0.014), (0, 0, t)) for t, (x, y, _) in zip(np.arange(26) * PI / 13, RG(26, 1))]), "#f8ecd8")
    sp = Z(U(*[E((0.205 * math.cos(t), 0.205 * math.sin(t), -0.805), (0.026, 0.026, 0.02)) for t in np.arange(9) * 2 * PI / 9]), "#f8f8f0")
    return J(0.0, U(st, rg), Z(c, "#c82a5a"), gl, sp)


@legp("Shopping Trolley Caster", "Wobbly caster on a bent steel bracket.", "metal", "#a8b0bc", "caster wheel trolley cart metal", size=0.7)
def _(s):
    a = U(S((0, 0, 0), 0.08), C((0, 0, 0), (0, 0, -0.34), 0.036), *[TO((0, 0, z), 0.038, 0.009) for z in (-0.1, -0.13, -0.3)], disc((0, 0, -0.36), 0.07, 0.024, 0.006), disc((0, 0, -0.405), 0.062, 0.0135, 0.004))
    br = M(TR(SL(SO([(-0.06, -0.4), (0.06, -0.4), (0.1, -0.52), (0.13, -0.62), (0.08, -0.64), (0.0, -0.5)], 2), 0.0165, 0.004), (0.045, 0, 0), (0, 0, PI / 2)))
    br = U(br, BX((0, 0, -0.41), (0.055, 0.06, 0.012), round_r=0.004))
    w = Z(C((-0.03, 0.1, -0.61), (0.03, 0.1, -0.61), 0.125, 0.014), "#2a2c32")
    hb = Z(U(C((-0.036, 0.1, -0.61), (0.036, 0.1, -0.61), 0.07, 0.006), C((-0.065, 0.1, -0.61), (0.065, 0.1, -0.61), 0.02, 0.004)), "#d8302a")
    gm = Z(B(0.004, *[E((0.02 * i, 0.1 + 0.12 * math.cos(t), -0.61 + 0.12 * math.sin(t)), (0.02, 0.024, 0.02)) for i, t in ((0, -0.4), (1, -0.6), (0, -0.7))]), "#f08ac0")
    return J(0.0, a, br, w, hb, gm)


# ----------------------------------------------------------------- legs of myth


@legp("Satyr Shaggy Hoof", "Curly goat haunch above a cloven brass hoof.", "flesh", "#6a4426", "satyr faun goat myth greek hoof")
def _(s):
    rng = np.random.default_rng(s)
    b = TB([(0, 0, 0), (0, -0.05, -0.3), (0, 0.15, -0.56), (0, 0.0, -0.82)], [0.13, 0.11, 0.06, 0.05])
    c = []
    for d in fib(110):
        p = v3(ray(b, T(v3((0, -0.02, -0.2)) + v3(d) * v3((0.4, 0.4, 0.5))), T(-v3(d) * v3((0.4, 0.4, 0.5))), 0.9))
        if p[2] < -0.6:
            continue
        c.append(TR(TO((0, 0, 0), 0.024, 0.0155), T(p), aim(T(v3(d) + rng.uniform(-0.4, 0.4, 3)))))
    ff = U(*[TB([(0.05 * math.cos(t), 0.02 + 0.05 * math.sin(t), -0.72), (0.09 * math.cos(t), 0.0 + 0.09 * math.sin(t), -0.8), (0.1 * math.cos(t), 0.1 * math.sin(t) - 0.01, -0.87)], [0.026, 0.024, 0.007]) for t in np.arange(10) * PI / 5])
    hf = Z(M(TR(B(0.006, K((0, 0, 0.02), (0, -0.036, -0.055), 0.04, 0.05)), (0.036, -0.03, -0.85))), "#c89a3a")
    hf = Z(clip_plane(M(K((0.034, -0.02, -0.8), (0.04, -0.075, -0.9), 0.036, 0.046)), (0, 0, -0.91), (0, 0, 1), 0.004), "#c89a3a")
    return J(0.0, B(0.006, b, *c, ff), hf)


@legp("Phoenix Ember Talon", "Blazing thigh plumes over a red-hot talon.", "flesh", "#e85a1e", "phoenix fire talon bird myth flame")
def _(s):
    th = B(0.01, E((0, 0, -0.04), (0.11, 0.13, 0.16)), *[TB([(0.09 * k * math.cos(t), 0.1 * k * math.sin(t), z), (0.13 * k * math.cos(t), 0.14 * k * math.sin(t), z - 0.1), (0.1 * k * math.cos(t), 0.02 + 0.13 * k * math.sin(t), z - 0.24)], [0.045, 0.04, 0.008]) for z, k, n in ((0.0, 1, 9), (-0.1, 0.9, 9), (-0.18, 0.7, 8)) for t in np.arange(n) * 2 * PI / n + z * 9])
    sk = Z(B(0.008, displace(TB([(0, 0.0, -0.2), (0, 0.06, -0.48), (0, 0, -0.83)], [0.05, 0.036, 0.034]), 0.004, ridge_pattern((0, 0, 1), 0.036)), *[TB([(0, 0, -0.84), (x * 0.5, y * 0.5, -0.85), (x, y, -0.885)], [0.036, 0.03, 0.024]) for x, y in ((-0.12, -0.15), (0, -0.2), (0.12, -0.15), (0, 0.12))]), "#f8b83a")
    cl = Z(U(*[BZ((x, y, -0.88), (x * 1.3, y * 1.3, -0.85), (x * 1.45, y * 1.45, -0.89), (x * 1.45, y * 1.45, -0.925), 0.024, 0.006, 8) for x, y in ((-0.12, -0.15), (0, -0.2), (0.12, -0.15), (0, 0.12))]), "#3a1410")
    fl = Z(U(*[flame((x, y, z), 0.13, 0.026, 0.4) for x, y, z in ((0.03, 0.05, -0.62), (-0.03, 0.06, -0.55), (0.1, 0.06, -0.06), (-0.1, 0.07, -0.05), (0.0, 0.13, -0.08))]), "#ffd84a")
    return J(0.0, tint(th, (halfspace((0, 0, -0.28), (0, 0, -1), (-0.3, -0.3, -0.6), (0.3, 0.3, -0.2)), "#f8a02a")), sk, cl, fl)


@legp("Hut Witch Chicken Leg", "Gnarled giant bird leg bound with charms.", "scales", "#d8a03a", "witch hut chicken folk myth bird charm", surf="scales", size=1.1)
def _(s):
    b = B(0.014, TB([(0, 0, 0), (0, -0.05, -0.2), (0, 0.13, -0.46), (0, 0.0, -0.82)], [0.13, 0.1, 0.066, 0.055]), S((0, 0.13, -0.46), 0.075), *[TB([(0, 0, -0.83), (x * 0.55, y * 0.55, -0.83), (x, y, -0.88)], [0.055, 0.045, 0.036]) for x, y in ((-0.18, -0.16), (0, -0.25), (0.18, -0.16), (0, 0.18))], *[S((x * 0.55, y * 0.55, -0.83), 0.05) for x, y in ((-0.18, -0.16), (0, -0.25), (0.18, -0.16))])
    c = Z(U(*[cone((x, y, -0.88), (x, y, -0.05), 0.09, 0.026, 0.007) for x, y in ((-0.18, -0.16), (0, -0.25), (0.18, -0.16), (0, 0.18))]), "#2e2018")
    rp = Z(U(*[TO((0, 0.055 - 0.02 * i, -0.63 - 0.024 * i), 0.062, 0.0095, (0.15, 0, 0)) for i in range(3)], TB([(0.03, 0.0, -0.66), (0.055, -0.045, -0.72), (0.055, -0.05, -0.75)], [0.0062] * 3), TB([(-0.02, -0.01, -0.66), (-0.036, -0.055, -0.7), (-0.036, -0.06, -0.73)], [0.0062] * 3)), "#c8302a")
    sk = MV(skull(s=0.55), (0.055, -0.055, -0.775))
    ky = Z(U(TR(TO((0, 0, 0), 0.016, 0.0055), (-0.036, -0.062, -0.745), (PI / 2, 0, 0)), C((-0.036, -0.062, -0.76), (-0.036, -0.062, -0.81), 0.0055), BX((-0.028, -0.062, -0.8), (0.01, 0.005, 0.0075))), BRASS)
    return J(0.0, b, c, rp, sk, ky)


@legp("Kraken Root Leg", "Tentacle leg coiled and braced on its suckers.", "slime", "#6a2a4a", "kraken tentacle sucker sea monster myth", size=1.1)
def _(s):
    p = curve((0, 0, 0), (0, 0.24, -0.3), (0, 0.12, -0.72), (0.0, -0.05, -0.83), n=13) + [((0.05 + 0.02 * k) * 0 + 0.17 * (1 - 0.06 * k) * math.sin(t), -0.18 + 0.15 * (1 - 0.06 * k) * math.cos(t) * 1.0, -0.855) for k, t in enumerate(np.linspace(0.35, 5.6, 12))]
    r = TP(0.125, 0.021, len(p))
    b = TB(p, r)
    a, h = suckers(p[:14], r[:14], (0, -1, 0), 0.45, 1, 1)
    sp = [(S(T(v3(p[i]) + v3((0.1 * (-1) ** i, 0.07, 0.02)) * (1 - i / 26)), 0.04 * (1 - i / 34)), "#d87aa0") for i in range(1, 22, 2)]
    return J(0.0, tint(b, *sp), (V(a, 0.002, h), [(grow(a, 0.002), "#f0c0c8")]))


@legp("Golem Rune Pillar", "Carved stone leg glowing with old runes.", "bone", "#7a7a80", "golem rune stone magic myth glow", surf="stone", size=1.0)
def _(s):
    b = U(E((0, 0, 0), (0.13, 0.13, 0.12)), BX((0, 0, -0.2), (0.115, 0.115, 0.12), (0, 0, 0.1), 0.02), BX((0, 0.0, -0.5), (0.1, 0.1, 0.16), (0, 0, -0.08), 0.02), BX((0, -0.03, -0.79), (0.145, 0.17, 0.095), round_r=0.024), C((0, 0, -0.1), (0, 0, -0.75), 0.07))
    ru = []
    for y0, z0, g in ((-0.115, -0.2, [((-0.04, 0.05), (-0.04, -0.05)), ((-0.04, 0.05), (0.036, 0.01)), ((0.036, 0.01), (-0.04, -0.012))]), (-0.1, -0.43, [((0, 0.05), (0, -0.05)), ((0, 0.05), (0.036, 0.018)), ((0, 0.05), (-0.036, 0.018))]), (-0.1, -0.57, [((-0.036, 0.045), (0.036, -0.045)), ((0.036, 0.045), (-0.036, -0.045)), ((-0.036, 0.045), (-0.036, -0.045)), ((0.036, 0.045), (0.036, -0.045))]), (-0.2, -0.79, [((-0.06, 0.036), (0, -0.036)), ((0, -0.036), (0.06, 0.036)), ((-0.03, 0.04), (0.03, 0.04))])):
        ru += [TB([(a[0], y0, z0 + a[1]), (c[0], y0, z0 + c[1])], [0.0105, 0.0105]) for a, c in g]
    k = displace(b, 0.006, cell_pattern(0.07, s, 0.4))
    ms = (Shape(lambda P: -(P[:, 2] + 0.715) + 0.02 * np.sin(P[:, 0] * 50) + np.maximum(-P[:, 2] - 0.86, 0) * 0, v3((-0.2, 0.0, -0.75)), v3((0.2, 0.2, -0.68))), "#6a8a3a")
    return cut(tint(k, ms), 0.003, U(*ru), "#5af0ff")


@legp("Centipede Demon Leg", "Three stacked segments, each with its own hooks.", "chitin", "#7a1e14", "centipede demon segments insect horror", surf="chitin", size=1.1)
def _(s):
    p = curve((0, 0, 0), (0, 0.22, -0.25), (0, 0.2, -0.6), (0, -0.05, -0.86), n=9)
    sg_ = [E(q, (0.095 - 0.006 * i, 0.09 - 0.006 * i, 0.066 - 0.003 * i), (0.5 - 0.11 * i, 0, 0)) for i, q in enumerate(p)]
    lg = Z(M(U(*[TB([(0.06, q[1], q[2]), (0.17, q[1] - 0.02, q[2] + 0.02), (0.23, q[1] - 0.05, q[2] - 0.09)], [0.0195, 0.0165, 0.005]) for q in p[1:]])), "#f0a02a")
    pl = tint(U(*sg_), *[(TO(q, 0.09 - 0.006 * i, 0.012, (0.5 - 0.11 * i, 0, 0)), "#2a0a08") for i, q in enumerate(p)])
    fk = Z(M(BZ((0.03, -0.09, -0.86), (0.1, -0.15, -0.84), (0.09, -0.24, -0.87), (0.02, -0.25, -0.9), 0.026, 0.007, 9)), "#1e0e0c")
    return J(0.0, pl, B(0.004, TB(p, [0.055] * 9)), lg, fk)


# ===================================================================== TAILS


@tailp("Tiger Rope Tail", "Long ringed tail with an elegant upward hook.", "flesh", "#e8862a", "tiger cat ring stripe", surf="fur")
def _(s):
    p = curve((0, 0, 0), (0, 0.4, -0.25), (0, 0.85, -0.35), (0, 0.98, 0.12), n=18)
    b = TB(p, [0.055] * 14 + [0.052, 0.049, 0.045, 0.036])
    return tint(b, *[(TR(BX((0, 0, 0), (0.1, 0.1, 0.013)), p[i], aim(T(v3(p[i + 1]) - v3(p[i])))), "#1e1816") for i in range(2, 16, 2)], (S(p[-1], 0.085), "#1e1816"))


@tailp("Cow Tassel Tail", "Bare whip with a messy fly-swatting tuft.", "flesh", "#d8c0a8", "cow tassel farm fly", surf="skin")
def _(s):
    p = curve((0, 0, 0), (0, 0.25, 0.05), (0, 0.38, -0.25), (0, 0.36, -0.68), n=14)
    rng = np.random.default_rng(s)
    t = Z(B(0.005, *[TB([T(v3(p[-2]) + v3((0.01 * math.cos(a), 0.01 * math.sin(a), 0))), T(v3(p[-1]) + v3((0.05 * math.cos(a), 0.05 * math.sin(a), -0.08))), T(v3(p[-1]) + v3((0.045 * math.cos(a + 0.5), 0.045 * math.sin(a + 0.5), -0.2 - rng.uniform(0, 0.08))))], [0.02, 0.026, 0.006]) for a in np.arange(11) * 2 * PI / 11]), "#3a261a")
    return J(0.003, TB(p, TP(0.05, 0.019, 14)), t)


@tailp("Kangaroo Balance Tail", "Heavy muscular prop, thick as a leg.", "flesh", "#b0784a", "kangaroo thick muscular balance", surf="fur")
def _(s):
    p = curve((0, 0, 0), (0, 0.3, -0.2), (0, 0.6, -0.46), (0, 1.12, -0.42), n=14)
    return tint(TB(p, [0.17, 0.165, 0.155, 0.142, 0.13, 0.118, 0.106, 0.095, 0.084, 0.074, 0.064, 0.054, 0.044, 0.03]), (Shape(lambda P: P[:, 2] + 0.1 + 0.34 * np.clip(P[:, 1], 0, 1), v3((-0.2, -0.1, -0.7)), v3((0.2, 1.2, 0.0))), "#e8cca8"))


@tailp("Chameleon Spiral Tail", "Tight watch-spring curl of banded scales.", "scales", "#3ab06a", "chameleon spiral lizard colour", surf="fine_scales")
def _(s):
    p = curve((0, 0, 0), (0, 0.24, 0.0), (0, 0.5, 0.06), (0, 0.62, -0.1), n=10) + [(0, 0.42 + r * math.cos(t), -0.12 + r * math.sin(t)) for r, t in ((0.2 - 0.155 * k, -0.15 - 12.5 * k) for k in np.linspace(0.02, 1, 36))]
    b = TB(p, TP(0.085, 0.019, len(p)))
    cs = ("#f0d03a", "#2a8ad8", "#e85a3a")
    return tint(b, *[(S(p[i], 0.085 * (1 - i / 60)), cs[(i // 4) % 3]) for i in range(3, 44, 4)])


@tailp("Leopard Gecko Fat Tail", "Swollen turnip tail storing a winter's snacks.", "scales", "#f0d060", "gecko leopard fat reptile spotted", surf="warty", size=0.7)
def _(s):
    p = curve((0, 0, 0), (0, 0.15, -0.04), (0, 0.45, -0.1), (0, 0.75, 0.05), n=13)
    b = displace(TB(p, [0.07, 0.066, 0.085, 0.115, 0.135, 0.138, 0.13, 0.115, 0.095, 0.072, 0.05, 0.031, 0.012]), 0.007, ridge_pattern((0, 1, 0), 0.06))
    rng = np.random.default_rng(s)
    return tint(b, *[(S(T(v3(p[i]) + v3((0.12 * math.cos(a), 0, 0.12 * math.sin(a)))), rng.uniform(0.022, 0.034)), "#3a2a2a") for i in range(1, 11) for a in rng.uniform(-0.3, PI + 0.3, 4)])


@tailp("Ankylosaur Wrecker", "Interlocked bone rods ending in a boulder club.", "scales", "#7a6a48", "ankylosaur club dinosaur bone", surf="scales", size=1.1)
def _(s):
    p = curve((0, 0, 0), (0, 0.3, -0.14), (0, 0.6, -0.18), (0, 0.86, -0.08), n=12)
    b = TB(p, TP(0.13, 0.062, 12))
    sp = Z(M(U(*[cone(T(v3(p[i]) + v3((0.1 - 0.0045 * i, 0, 0.01))), (1, 0.35, 0.15), 0.15 - 0.008 * i, 0.036 - 0.0016 * i, 0.008) for i in range(1, 10, 2)])), "#d8c8a0")
    os_ = [E(T(v3(p[i]) + v3((0, 0, 0.12 - 0.005 * i))), (0.045, 0.036, 0.024)) for i in range(0, 11)]
    cl = Z(displace(B(0.03, M(E((0.1, 0.97, -0.05), (0.13, 0.15, 0.085))), E((0, 1.05, -0.05), (0.1, 0.12, 0.085)), E((0, 0.88, -0.07), (0.08, 0.06, 0.066))), 0.008, cell_pattern(0.06, s, 0.4)), "#b8a47a")
    return J(0.0, B(0.008, b, *os_), sp, cl)


@tailp("Stegosaur Thagomizer", "Swinging tail armed with four great spikes.", "scales", "#5a7a3a", "stegosaurus spike dinosaur plates", surf="scales", size=1.1)
def _(s):
    p = curve((0, 0, 0), (0, 0.35, -0.15), (0, 0.75, -0.22), (0, 1.12, 0.02), n=14)
    b = TB(p, TP(0.12, 0.03, 14))
    pl = Z(U(*[TR(sail(SO([(-0.045, 0), (-0.055, 0.06), (0, 0.15), (0.055, 0.06), (0.045, 0)], 2), 0.022), (0.02 * (-1) ** i, p[j][1], p[j][2] + 0.1 - 0.006 * j), (-0.2 + 0.05 * i, 0.25 * (-1) ** i, 0), 1.0 - 0.1 * i) for i, j in enumerate((1, 2, 4, 5, 7, 8))]), "#c86a2a")
    sp = Z(M(U(*[cone(T(v3(p[j]) + v3((0.02, 0, 0.012))), (1, 0.55, 0.5), 0.34 - 0.03 * k, 0.034, 0.007) for k, j in enumerate((9, 11))])), "#f0e6cc")
    return J(0.0, b, pl, sp)


@tailp("Turkey Fan Tail", "Bronze fan of barred feathers held upright.", "flesh", "#7a4a26", "turkey fan feather bird farm", size=1.1)
def _(s):
    f = []
    for k, (n, L, w, y) in enumerate(((13, 0.62, 0.062, 0.14), (11, 0.42, 0.055, 0.115), (9, 0.26, 0.05, 0.09))):
        for t in np.linspace(-1.35, 1.35, n):
            f.append(TR(E((0, 0, L / 2), (w, 0.011, L / 2)), (0, y + 0.006 * (round(t * 10) % 2), 0.0), (-0.35, 0, 0)) if False else TR(TR(E((0, 0, L * 0.54), (w, 0.012, L * 0.48)), rot=(0, t, 0)), (0, y + 0.007 * (int(t * 9) % 2), 0.02), (-0.3, 0, 0)))
    r = lambda P: np.hypot(P[:, 0], np.hypot(P[:, 1] - 0.12, P[:, 2] - 0.02))  # noqa: E731
    lo, hi = v3((-0.8, -0.1, -0.4)), v3((0.8, 0.5, 0.8))
    z = [(Shape(lambda P: np.abs(r(P) - 0.55) - 0.024, lo, hi), "#1e1410"), (Shape(lambda P: 0.585 - r(P), lo, hi), "#f4e8d0"), (Shape(lambda P: np.abs(r(P) - 0.36) - 0.016, lo, hi), "#1e1410"), (Shape(lambda P: np.abs(r(P) - 0.4) - 0.0135, lo, hi), "#e0b070"), (Shape(lambda P: np.abs(r(P) - 0.22) - 0.0125, lo, hi), "#1e1410")]
    return J(0.0, tint(U(*f), *z), Z(B(0.02, E((0, 0.05, 0.01), (0.1, 0.12, 0.09)), S((0, 0, 0), 0.085)), "#4a2a1a"))


@tailp("Pheasant Banner Tail", "Two extravagantly long banded quills.", "flesh", "#c88a3a", "pheasant long feather bird game", size=1.2)
def _(s):
    f = []
    for x, L, u in ((0.03, 1.35, 0.18), (-0.03, 1.2, 0.1), (0.075, 0.75, 0.05), (-0.075, 0.75, 0.05), (0.1, 0.5, 0.02), (-0.1, 0.5, 0.02)):
        p = curve((x * 0.4, 0.02, 0), (x, L * 0.35, u), (x * 1.3, L * 0.7, u), (x * 2, L, -0.06), n=22)
        w = [0.012 + 0.036 * math.sin(PI * (k / 21) ** 0.7) + 0.004 for k in range(22)]
        f.append(B(0.01, *[E(q, (a, L / 32, 0.0125)) for q, a in zip(p, w)]))
    st = (Shape(lambda P: 0.011 - np.abs(((P[:, 1] / 0.075) % 1) - 0.5) * 0.075, v3((-0.3, 0.12, -0.3)), v3((0.3, 1.4, 0.4))), "#3a1e14")
    st = (Shape(lambda P: np.abs(((P[:, 1] / 0.075) % 1) - 0.5) * 0.075 - 0.009, v3((-0.3, 0.12, -0.3)), v3((0.3, 1.4, 0.4))), "#3a1e14")
    return J(0.0, tint(U(*f), st), Z(B(0.014, S((0, 0, 0), 0.07), E((0, 0.06, 0.012), (0.085, 0.09, 0.05))), "#1e6a5a"))


@tailp("Platypus Paddle Tail", "Broad flat furry rudder.", "flesh", "#4a3222", "platypus paddle flat swim", surf="fur", size=0.7)
def _(s):
    o = SO([(-0.06, 0.02), (-0.13, 0.2), (-0.16, 0.45), (-0.09, 0.66), (0, 0.7), (0.09, 0.66), (0.16, 0.45), (0.13, 0.2), (0.06, 0.02)], 4)
    f = poly2(o)
    b = Shape(lambda P: np.maximum(np.abs(P[:, 2] + 0.12 * P[:, 1] - 0.0) - 0.02 - 0.05 * np.clip(-f(P[:, 0], P[:, 1]) * 9, 0, 1), f(P[:, 0], P[:, 1])) * 0.7, v3((-0.17, 0, -0.17)), v3((0.17, 0.72, 0.09)))
    return B(0.03, b, TB([(0, 0, 0), (0, 0.12, -0.01)], [0.085, 0.075]))


@tailp("Tadpole Ribbon Tail", "Muscular core inside a translucent fin.", "slime", "#4a6a3a", "tadpole frog ribbon swim", size=0.9)
def _(s):
    p = [(0.07 * math.sin(t * 5), t * 0.95, -0.02 - 0.06 * t) for t in np.linspace(0, 1, 16)]
    c = TB(p, TP(0.085, 0.013, 16))
    o = SO([(0, 0.05), (0.12, 0.13), (0.45, 0.17), (0.85, 0.08), (1.08, -0.06), (0.8, -0.18), (0.4, -0.2), (0.12, -0.12), (0, -0.05)], 4)
    fn = warp(sail(o, 0.0145), lambda P: np.stack([P[:, 0] - 0.07 * np.sin(P[:, 1] / 0.95 * 5), P[:, 1], P[:, 2]], 1), 0.08)
    sp = [(S((0.05 * math.sin(i), 0.12 + 0.07 * i, 0.09 * math.sin(i * 2.3)), 0.021), "#2a3a1e") for i in range(12)]
    return J(0.004, c, tint(Z(fn, "#a8c078"), *sp))


@tailp("Thresher Whip Tail", "Scythe-like shark lobe longer than the body.", "slime", "#4a6078", "thresher shark scythe whip sea", size=1.3)
def _(s):
    b = TB([(0, 0, 0), (0, 0.18, 0.0), (0, 0.32, 0.01)], [0.11, 0.07, 0.045])
    o = SO([(0.26, 0.0), (0.4, 0.14), (0.7, 0.42), (1.05, 0.66), (1.3, 0.74), (1.02, 0.55), (0.68, 0.24), (0.5, 0.02), (0.52, -0.16), (0.44, -0.12), (0.34, -0.03)], 4)
    return tint(B(0.014, b, sail(o, 0.03), M(E((0.05, 0.27, 0.0), (0.03, 0.07, 0.012)))), (Shape(lambda P: P[:, 2] + 0.03, v3((-0.2, -0.15, -0.3)), v3((0.2, 0.7, 0.0))), "#e8ecf0"))


@tailp("Seahorse Coil Tail", "Square-ringed tail gripping a blade of kelp.", "bone", "#e8b04a", "seahorse coil ring sea kelp", size=0.9)
def _(s):
    p = curve((0, 0, 0), (0, 0.2, -0.05), (0, 0.4, -0.2), (0, 0.42, -0.42), n=12) + [(0, 0.28 + r * math.cos(t), -0.46 + r * math.sin(t)) for r, t in ((0.14 - 0.095 * k, 0.15 - 8.5 * k) for k in np.linspace(0.04, 1, 26))]
    r = TP(0.085, 0.02, len(p))
    b = B(0.006, TB(p, r), rings_on(p, [q * 0.98 for q in r], range(1, 37, 2), 0.013))
    kn = Z(U(*[S(T(v3(p[i]) + v3((sg * r[i], 0, 0))), 0.017 - 0.0002 * i) for i in range(1, 24, 2) for sg in (-1, 1)]), "#f8e8b8")
    kp = Z(TB(curve((-0.16, 0.24, -0.42), (-0.05, 0.3, -0.48), (0.05, 0.26, -0.44), (0.19, 0.3, -0.52), n=11), [0.009, 0.02, 0.028, 0.026, 0.024, 0.022, 0.024, 0.027, 0.028, 0.02, 0.008]), "#3a7a3a")
    return J(0.0, b, kn, kp)


@tailp("Caudipteryx Fan Tail", "Slim reptile tail with a fan of striped plumes.", "scales", "#8a5a34", "dinosaur feathered fan plume raptor", surf="fine_scales")
def _(s):
    p = curve((0, 0, 0), (0, 0.3, -0.08), (0, 0.55, -0.1), (0, 0.8, 0.0), n=12)
    fe = []
    for i, t in enumerate(np.linspace(-1.25, 1.25, 11)):
        L = 0.34 - 0.05 * abs(t)
        fe.append(TR(E((0, L / 2, 0), (0.036, L / 2, 0.011)), (0, 0.72 + 0.05 * math.cos(t), -0.015 + 0.006 * (i % 2)), (0.12, 0, -t)))
    r = lambda P: np.hypot(P[:, 0], P[:, 1] - 0.76)  # noqa: E731
    lo, hi = v3((-0.45, 0.6, -0.2)), v3((0.45, 1.2, 0.2))
    return J(0.0, TB(p, TP(0.09, 0.024, 12)), tint(Z(U(*fe), "#f4ecdc"), *[(Shape(lambda P, q=q: np.abs(r(P) - q) - 0.024, lo, hi), "#2a4a6a") for q in (0.14, 0.24, 0.335)]))


@tailp("Slug Mantle Tail", "Glossy tapering foot with a frilled skirt.", "slime", "#c88a2a", "slug snail slime banana", surf="slime", size=0.8)
def _(s):
    p = curve((0, 0, 0), (0, 0.25, -0.02), (0, 0.55, -0.1), (0, 0.9, -0.08), n=12)
    b = TB(p, TP(0.13, 0.026, 12))
    o = SO([(-0.15, 0.0), (-0.14, 0.3), (-0.1, 0.6), (0, 0.96), (0.1, 0.6), (0.14, 0.3), (0.15, 0.0)], 4)
    sk = warp(flat(o, 0, 0.014, 0.006), lambda P: np.stack([P[:, 0], P[:, 1], P[:, 2] + 0.1 + 0.05 * np.clip(P[:, 1], 0, 1) - 0.014 * np.sin(P[:, 1] * 50) * np.clip(np.abs(P[:, 0]) * 9, 0, 1)], 1), 0.13)
    rng = np.random.default_rng(s)
    return J(0.0, tint(b, *[(S((rng.uniform(-0.1, 0.1), y, 0.09 - 0.12 * y), rng.uniform(0.02, 0.034)), "#3a2410") for y in np.linspace(0.05, 0.75, 14)]), Z(sk, "#f0c05a"))


@tailp("Mermaid Lunate Tail", "Shimmering fluke with gauzy trailing edges.", "scales", "#2aa0a8", "mermaid siren fluke sea myth", surf="scales", size=1.3, res=230)
def _(s):
    p = curve((0, 0, 0), (0, 0.35, -0.15), (0, 0.65, -0.25), (0, 0.95, -0.08), n=14)
    b = TB(p, TP(0.17, 0.045, 14))
    o = SO([(0.0, 0.92), (0.13, 1.0), (0.36, 1.06), (0.52, 1.3), (0.33, 1.23), (0.2, 1.27), (0.1, 1.19), (0, 1.1)], 4)
    o = o[:-1] if False else [(0.0, 0.9), (0.13, 1.0), (0.36, 1.08), (0.54, 1.34), (0.4, 1.27), (0.32, 1.34), (0.24, 1.23), (0.15, 1.27), (0.08, 1.15), (0, 1.16)]
    fl = displace(warp(M(flat(SO(o, 2), 0, 0.012, 0.004)), lambda P: np.stack([P[:, 0], P[:, 1], P[:, 2] + 0.08 - 0.35 * (P[:, 1] - 0.92) * 0.5 - 0.25 * P[:, 0] ** 2], 1), 0.14), 0.003, lambda P: np.sin(np.arctan2(np.abs(P[:, 0]), P[:, 1] - 0.85) * 40))
    sf = Z(M(TR(flat(SO([(0, 0), (0.16, 0.12), (0.2, 0.24), (0.08, 0.17), (0, 0.13)], 3), 0, 0.0115, 0.004), (0.12, 0.16, -0.07), (0, 0.4, 0))), "#e87ab0")
    return J(0.004, b, tint(Z(fl, "#e87ab0"), (Shape(lambda P: 1.13 - P[:, 1] - 0.25 * np.abs(P[:, 0]), v3((-0.6, 0.9, -0.3)), v3((0.6, 1.4, 0.3))), "#f8d0e8")), sf)


@tailp("Feather Quill Pen Tail", "Giant writing quill dripping midnight ink.", "flesh", "#f4f0e8", "quill pen ink feather writer", size=0.9)
def _(s):
    p = curve((0, 0, 0), (0, 0.3, 0.1), (0, 0.6, 0.12), (0, 1.0, -0.12), n=16)
    v = [E(p[i], (0.075 * math.sin(PI * (0.12 + 0.8 * (1 - i / 11))) ** 0.7, 0.055, 0.013)) for i in range(0, 11)]
    v = V(U(*v), 0.002, *[TR(SL([(0, 0), (0.1, 0.03), (0.1, -0.01)], 0.2), T(v3(p[i]) + v3((0.02 * sg, 0, 0))), (PI / 2, 0, 0 if sg > 0 else PI)) for i, sg in ((3, 1), (6, -1), (8, 1))])
    sf = Z(U(TB(p, TP(0.021, 0.015, 16)), S((0, 0, 0), 0.05)), "#e0cfa0")
    nb = Z(U(TB([p[-3], p[-2], p[-1]], [0.02, 0.018, 0.005]), S(T(v3(p[-1]) + v3((0, 0.0, -0.045))), 0.0165), cone(T(v3(p[-1]) + v3((0, 0, -0.035))), (0, 0, 1), 0.036, 0.0125, 0.0042)), "#1a1a4a")
    return J(0.0, v, sf, nb)


@tailp("Tin Can Trail", "Clattering cans tied on for a wedding getaway.", "metal", "#b8c0ca", "tin can string wedding noisy funny", size=1.0)
def _(s):
    st, cn, lb = [TB([(0, 0, 0), (0, 0.06, 0.0)], [0.05, 0.036])], [], []
    for i, (x, y, z, yaw) in enumerate(((-0.2, 0.62, -0.3, 0.5), (0.05, 0.84, -0.34, -0.2), (0.24, 0.56, -0.28, -0.8), (-0.04, 0.5, -0.24, 0.1))):
        st.append(TB(curve((0, 0.04, 0), (x * 0.3, 0.2, 0.02), (x * 0.8, y * 0.7, z * 0.5), (x, y, z), n=9), [0.0085] * 9))
        d = v3((math.sin(-yaw), math.cos(yaw), -0.12 * (-1) ** i))
        d = d / np.linalg.norm(d)
        q = v3((x, y, z))
        cn.append(V(U(C(T(q), T(q + d * 0.17), 0.062, 0.004), *[TR(TO((0, 0, 0), 0.062, 0.0062), T(q + d * k), aim(T(d))) for k in (0.006, 0.165)]), 0.002, C(T(q + d * 0.05), T(q + d * 0.3), 0.053)))
        lb.append(C(T(q + d * 0.035), T(q + d * 0.135), 0.0645, 0.002))
    return J(0.0, Z(U(*st), "#d8c8a0"), U(*cn), *[Z(q, c) for q, c in zip(lb, ("#d8302a", "#2a8a4a", "#f0b82a", "#2a5ac0"))])


@tailp("Fire Hose Tail", "Canvas hose with a brass nozzle mid-spray.", "flesh", "#c8302a", "fire hose water brass nozzle", size=1.1)
def _(s):
    p = curve((0, 0, 0), (0.0, 0.3, -0.3), (0.25, 0.4, -0.3), (0.2, 0.62, -0.18), n=14) + curve((0.2, 0.62, -0.18), (0.13, 0.86, -0.04), (-0.13, 0.75, -0.05), (-0.08, 0.98, 0.12), n=12)[1:]
    h = displace(TB(p, [0.05] * 25), 0.003, ridge_pattern((0.3, 1, 0.4), 0.02))
    e, d = v3(p[-1]), v3((0.1, 0.8, 0.6)) / np.linalg.norm((0.1, 0.8, 0.6))
    nz = Z(U(C(T(e - d * 0.02), T(e + d * 0.06), 0.06, 0.006), K(T(e + d * 0.05), T(e + d * 0.2), 0.045, 0.024), TR(TO((0, 0, 0), 0.028, 0.0095), T(e + d * 0.205), aim(T(d))), C(T(v3(p[0]) - v3((0, 0.02, 0))), (0, 0.06, -0.05), 0.066, 0.008)), BRASS)
    o = e + d * 0.2
    w = Z(B(0.012, *[TB([T(o), T(o + d * 0.12 + v3((x, 0, z)) * 0.5), T(o + d * 0.26 + v3((x, 0, z - 0.05)))], [0.018, 0.018, 0.009]) for x, z in ((0, 0.03), (0.07, 0), (-0.07, 0), (0.036, -0.045), (-0.036, -0.045))]), "#6ac8f0")
    return J(0.0, h, nz, w)


@tailp("Zipper Tail", "Half-open zip revealing something glowing.", "flesh", "#2a2a36", "zipper zip funny glow secret", size=0.9)
def _(s):
    p = curve((0, 0, 0), (0, 0.3, -0.12), (0, 0.6, -0.16), (0, 0.95, 0.02), n=16)
    r = TP(0.105, 0.04, 16)
    top = [T(v3(q) + v3((0, 0, a * 0.95))) for q, a in zip(p, r)]
    gp = [0.036 * max(math.sin(PI * min(i / 9, 1)), 0) + 0.004 for i in range(16)]
    b = cut(TB(p, r), 0.004, U(*[E(q, (g, 0.05, 0.05)) for q, g in zip(top[:10], gp)]), "#5af08a")
    t = Z(U(*[BX((sg * (gp[min(int(k), 15)] + 0.01), *T(v3(top[int(k)]) * (1 - k % 1) + v3(top[min(int(k) + 1, 15)]) * (k % 1))[1:]), (0.0125, 0.0068, 0.0125), round_r=0.002) for k in np.arange(0.3, 14.4, 0.36) for sg in (-1, 1)]), "#d8b04a")
    pl = Z(U(BX(T(v3(top[9]) + v3((0, 0.01, 0.018))), (0.028, 0.036, 0.013), round_r=0.005), TR(U(TO((0, 0.03, 0), 0.019, 0.0062), BX((0, 0.075, 0), (0.015, 0.034, 0.0062), round_r=0.004)), T(v3(top[9]) + v3((0.0, 0.01, 0.03))), (0.35, 0, 0.35))), "#c8ccd4")
    return J(0.0, b, t, pl)


@tailp("Dreamcatcher Tail", "Woven hoop with beads and hanging feathers.", "bone", "#8a5a34", "dreamcatcher feather bead web hoop", size=0.9)
def _(s):
    a = TB(curve((0, 0, 0), (0, 0.15, 0.03), (0, 0.24, 0.02), (0, 0.32, -0.02), n=8), TP(0.05, 0.021, 8))
    c, R0 = v3((0, 0.52, -0.05)), 0.2
    hp = TR(TO((0, 0, 0), R0, 0.017), T(c), (0, 0.0, 0))
    hp = TO(T(c), R0, 0.017)
    wb = []
    for k in range(4):
        n, r0, r1 = 10, R0 * 0.77 ** k, R0 * 0.77 ** (k + 1)
        for i in range(n):
            t0, t1, t2 = ((i + 0.5 * k) * 2 * PI / n, (i + 0.5 * k + 0.5) * 2 * PI / n, (i + 0.5 * k + 1) * 2 * PI / n)
            wb += [TB([(c[0] + r0 * math.cos(t), c[1] + r0 * math.sin(t), c[2]), (c[0] + r1 * math.cos(t1), c[1] + r1 * math.sin(t1), c[2])], [0.0052, 0.0052]) for t in (t0, t2)]
    f = []
    bd = [S(T(c + v3((r * math.cos(t), r * math.sin(t), 0))), 0.0125) for r, t in ((0.12, 0.6), (0.095, 2.6), (0.07, 4.4), (0.12, 5.2))]
    for x, L in ((-0.13, 0.3), (0.0, 0.42), (0.13, 0.3)):
        y = c[1] + math.sqrt(R0 ** 2 - x * x)
        wb.append(TB([(x, y, -0.05), (x, y + 0.02, -0.1), (x, y + 0.03, -0.17)], [0.0062] * 3))
        bd += [S((x, y + 0.02, -0.11), 0.0155), S((x, y + 0.027, -0.145), 0.0135)]
        f.append(TR(E((0, 0, -L / 2), (0.036, 0.0105, L / 2)), (x, y + 0.03, -0.16), (0.12, 0, 0)))
    return J(0.0, U(a, hp), Z(U(*wb), "#f0e8d8"), Z(U(*bd), "#2ab0c0"), tint(Z(U(*f), "#f8f4ec"), (halfspace((0, 0, -0.38), (0, 0, -1), (-0.3, 0.5, -0.7), (0.3, 1.0, -0.3)), "#7a3a2a")))


@tailp("Bee Sting Abdomen Tail", "Fuzzy striped abdomen with a barbed sting.", "flesh", "#f0b81e", "bee wasp sting stripe insect", surf="fur", size=0.7)
def _(s):
    b = TB([(0, 0, 0), (0, 0.08, -0.01), (0, 0.24, -0.04), (0, 0.42, -0.1), (0, 0.58, -0.2)], [0.055, 0.12, 0.165, 0.145, 0.05])
    st = [(TR(BX((0, 0, 0), (0.3, 0.036, 0.3)), (0, y, -0.02), (a, 0, 0)), "#1e1814") for y, a in ((0.13, -0.1), (0.27, -0.25), (0.41, -0.4), (0.56, -0.55))]
    sg_ = Z(U(K((0, 0.57, -0.19), (0, 0.72, -0.31), 0.024, 0.005), *[cone((0, 0.62 + 0.03 * i, -0.23 - 0.024 * i), (sg, -0.5, 0.4), 0.026, 0.0068, 0.0036) for i in range(3) for sg in (-1, 1)]), "#4a2a14")
    return J(0.0, tint(b, *st), sg_)


# ---------------------------------------------------------------- tails of myth


@tailp("Kraken Mantle Tail", "Four suckered arms and two long clubs.", "slime", "#8a2a3a", "kraken squid tentacle club sea monster myth", size=1.4, res=230)
def _(s):
    t, sr, sh_ = [E((0, 0.05, 0), (0.12, 0.12, 0.11))], [], []
    for i, a in enumerate((0.5, 1.9, 3.5, 5.2)):
        c, z = math.cos(a), math.sin(a)
        p = curve((0.05 * c, 0.05, 0.05 * z), (0.18 * c, 0.4, 0.16 * z - 0.08), (0.42 * c, 0.6, 0.34 * z), (0.3 * c - 0.12 * z, 0.92 - 0.08 * (i % 2), 0.36 * z + 0.12 * c), n=15)
        r = TP(0.075, 0.014, 15)
        t.append(TB(p, r))
        k, h = suckers(p, r, (-c, 0, -z), 0.46, 1, 2)
        sr.append(k)
        sh_.append(h)
    for sg in (-1, 1):
        p = curve((0.03 * sg, 0.08, 0), (0.1 * sg, 0.55, 0.12), (0.03 * sg, 0.95, -0.2), (0.17 * sg, 1.22, 0.05), n=14)
        r = [0.036] * 10 + [0.045, 0.062, 0.05, 0.016]
        t.append(TB(p, r))
        k, h = suckers(p, r, (0, 0, 1), 0.42, 1, 10)
        sr.append(k)
        sh_.append(h)
    k = U(*sr)
    return J(0.0, B(0.02, *t), (V(k, 0.002, U(*sh_)), [(grow(k, 0.002), "#f4c0b0")]))


@tailp("Manticore Quill Sting", "Lion's tail bristling with venomous darts.", "flesh", "#b8742e", "manticore sting quill lion myth venom", size=1.2)
def _(s):
    p = curve((0, 0, 0), (0, 0.45, -0.25), (0, 0.9, -0.05), (0, 0.68, 0.42), n=16)
    b = displace(TB(p, TP(0.085, 0.05, 16)), 0.005, wave_noise(s, 50, 2, 9))
    e, d = v3(p[-1]), v3((0, -0.45, 0.9))
    bl = B(0.01, E(T(e), (0.085, 0.085, 0.1)), E(T(e + v3((0, -0.02, 0.05))), (0.06, 0.06, 0.07)))
    q = Z(U(*[cone(T(e + v3(n) * 0.06), T(v3(n) + v3((0, -0.1, 0.3))), 0.18, 0.0125, 0.0045) for n in fib(30, -0.55)]), "#2a1814")
    st = Z(BZ(T(e + v3((0, 0, 0.07))), T(e + v3((0, 0.02, 0.22))), T(e + v3((0, -0.1, 0.32))), T(e + v3((0, -0.24, 0.27))), 0.042, 0.006, 11), "#a81e2a")
    vn = Z(S(T(e + v3((0, -0.245, 0.25))), 0.0165), "#8af03a")
    return J(0.0, b, Z(bl, "#7a3a1a"), q, st, vn)


@tailp("Hydra Hatchling Tail", "Three thin necks with baby serpent heads.", "scales", "#3a7a5a", "hydra serpent heads myth baby", surf="scales", size=1.1, res=230)
def _(s):
    t, ey_, tg = [TB([(0, 0, 0), (0, 0.2, -0.05), (0, 0.36, -0.06)], [0.11, 0.09, 0.075])], [], []
    for x, z in ((-0.3, 0.16), (0.03, 0.34), (0.32, 0.06)):
        t.append(TB(curve((x * 0.1, 0.33, -0.06), (x * 0.3, 0.6, -0.12), (x * 1.3, 0.62, z * 0.4), (x, 0.8, z), n=12), TP(0.056, 0.036, 12)))
        R_ = lambda q: TR(q, (x, 0.82, z), (0.15, 0, PI - x * 0.9))  # noqa: E731,B023
        t.append(R_(V(B(0.008, E((0, 0, 0), (0.05, 0.062, 0.042)), E((0, -0.07, 0.0), (0.036, 0.05, 0.026))), 0.003, TR(E((0, -0.09, -0.008), (0.05, 0.05, 0.0075))))))
        ey_.append(R_(M(S((0.034, -0.03, 0.024), 0.0145))))
        tg.append(R_(U(TB([(0, -0.07, -0.008), (0, -0.155, -0.01)], [0.0078, 0.006]), M(TB([(0, -0.155, -0.01), (0.016, -0.185, -0.012)], [0.006, 0.0036])))))
    return J(0.0, B(0.012, *t), Z(U(*ey_), "#f8c820"), Z(U(*tg), "#d8304a"))


@tailp("Nine-Tailed Spirit Plume", "Fan of spirit-fox brushes tipped with foxfire.", "flesh", "#f8f4f0", "fox spirit nine tails myth foxfire", size=1.4, res=230)
def _(s):
    t = [S((0, 0.02, 0), 0.085)]
    tips = []
    for i in range(9):
        a = (i - 4) * 0.36
        d = v3((math.sin(a), 0, math.cos(a)))
        p = curve((0, 0.02, 0), T(d * 0.14 + v3((0, 0.32, -0.12))), T(d * 0.62 + v3((0, 0.62, -0.05))), T(d * 0.85 + v3((0, 0.42 + 0.04 * (i % 2), 0.0))), n=11)
        t.append(TB(p, [0.036, 0.045, 0.058, 0.072, 0.082, 0.088, 0.088, 0.08, 0.064, 0.042, 0.012]))
        tips.append((S(p[-1], 0.2), "#4ab8f8"))
        tips.append((S(p[-1], 0.1), "#c8f4ff"))
    b = displace(B(0.006, *t), 0.007, wave_noise(s, 34, 3, 9))
    return tint(b, *tips[::2], *tips[1::2])


@tailp("Leviathan Reef Tail", "Barnacled sea-serpent tail with a shredded fluke.", "scales", "#1e4a5a", "leviathan sea serpent myth abyss barnacle", surf="scales", size=1.4)
def _(s):
    p = curve((0, 0, 0), (0, 0.4, -0.35), (0, 0.75, 0.25), (0, 1.1, 0.02), n=18)
    r = TP(0.15, 0.045, 18)
    b = TB(p, r)
    sp = Z(U(*[TR(sail([(-0.055, 0), (0.05, 0.13 - 0.004 * i), (0.036, 0)], 0.018), T(v3(p[i]) + v3((0, 0, r[i] * 0.85))), (math.atan2(p[i + 1][2] - p[i][2], p[i + 1][1] - p[i][1]), 0, 0)) for i in range(1, 16, 2)]), "#3ab0a0")
    o = [(1.05, 0.03), (1.18, 0.2), (1.42, 0.4), (1.34, 0.22), (1.4, 0.13), (1.27, 0.08), (1.38, -0.02), (1.26, -0.05), (1.36, -0.2), (1.2, -0.13), (1.05, -0.02)]
    fl = Z(sail(o, 0.02), "#3ab0a0")
    bn = Z(U(*[V(K(T(q), T(q + n * 0.04), 0.034, 0.019), 0.001, S(T(q + n * 0.06), 0.017)) for i, sg, u in ((1, 1, 0.1), (2, 1, -0.3), (2, -1, 0.2), (4, 1, 0.2), (5, -1, -0.1), (8, 1, 0.0), (9, 1, 0.35), (11, -1, 0.1)) for n in (v3((sg, 0, u)) / math.hypot(1, u),) for q in (v3(p[i]) + n * r[i] * 0.95,)]), "#d8d0bc")
    bl = displace(TB([T(v3(q) + v3((0, 0, -a * 0.36))) for q, a in zip(p, r)], [a * 0.75 for a in r]), 0.005, ridge_pattern((0, 1, 0.2), 0.05))
    return J(0.0, b, Z(bl, "#c8d8c0"), sp, fl, bn)


@tailp("Chimera Serpent Goat Tail", "Half snake, half goat beard, fully confused.", "scales", "#6a8a2a", "chimera snake goat myth hybrid", surf="scales", size=1.1)
def _(s):
    p = curve((0, 0, 0), (0, 0.4, -0.25), (0, 0.85, -0.1), (0, 0.72, 0.4), n=15)
    b = TB(p, TP(0.09, 0.05, 15))
    e = v3(p[-1])
    R_ = lambda q: TR(q, T(e + v3((0, 0.0, 0.03))), (-0.35, 0, 0))  # noqa: E731
    h = R_(V(B(0.012, E((0, 0, 0), (0.085, 0.09, 0.06)), E((0, -0.11, 0.0), (0.06, 0.08, 0.036)), E((0, -0.1, -0.05), (0.045, 0.075, 0.019), (0.3, 0, 0))), 0.004, E((0, -0.14, -0.026), (0.07, 0.075, 0.016), (0.15, 0, 0))))
    hn = Z(R_(M(BZ((0.034, 0.03, 0.045), (0.05, 0.05, 0.13), (0.09, 0.14, 0.17), (0.12, 0.2, 0.1), 0.024, 0.006, 10))), "#d8c8a0")
    bd = Z(R_(B(0.004, *[TB([(x, -0.12, -0.066), (x * 1.3, -0.13, -0.13), (x * 0.6, -0.1, -0.2)], [0.015, 0.014, 0.005]) for x in (-0.024, -0.008, 0.008, 0.024)])), "#f0e8d8")
    ey_ = Z(R_(M(S((0.058, -0.055, 0.03), 0.021))), "#f8a81e")
    tg = Z(R_(U(TB([(0, -0.12, -0.026), (0, -0.23, -0.02)], [0.01, 0.0075]), M(TB([(0, -0.23, -0.02), (0.021, -0.27, -0.02)], [0.0072, 0.004])))), "#d82a4a")
    return J(0.0, tint(B(0.02, b, h), *[(S(T(v3(p[i]) + v3((0, 0.0, 0.06))), 0.05), "#3a4a14") for i in range(1, 13, 2)]), hn, bd, ey_, tg)
