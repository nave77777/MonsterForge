"""v0.4 catalog, part a: 50 eyes. Parts stand on z = 0, look along +Z, +Y is up."""
from forms import *  # noqa: F401,F403
from forms import B, PI, math, np

# ------------------------------------------------------------------ from nature


@eye("Nautilus Pinhole Eye", "Tiger-striped shell hood over a lensless pinhole eye.", "chitin", "#e8dcc4", "nautilus shell sea")
def _(s):
    hood = V(E((0, 0.02, 0.0), (0.1, 0.1, 0.1)), 0.01, E((0, -0.05, 0.08), (0.075, 0.06, 0.07)))
    st = [(TR(BX((0, 0, 0), (0.012, 0.2, 0.2)), (x, 0.06, 0), (0, 0, x * 5)), "#a8482a") for x in (-0.075, -0.04, 0, 0.04, 0.075)]
    return J(0.004, tint(hood, *st), MV(EB("#c9b48a", "round", 0.9, 0.2, 0.05, "#c9b48a"), (0, -0.02, 0.035)))


@eye("Mantis Shrimp Eye", "Two-lobed oval eye split by a glittering midband.", "chitin", "#3aa08a", "shrimp sea compound")
def _(s):
    egg = displace(E((0, 0.01, 0.135), (0.062, 0.05, 0.045)), 0.002, cell_pattern(0.011, s, 0.2))
    mid = [(BX((0, 0, 0.13), (0.013, 0.1, 0.1)), "#f0d05a"), (BX((0, 0, 0.13), (0.004, 0.1, 0.1)), "#2a1a4a"), (E((0.035, 0.02, 0.18), (0.012, 0.018, 0.02)), INK), (E((-0.035, 0.02, 0.18), (0.012, 0.018, 0.02)), INK)]
    return J(0.006, (egg, [(grow(egg, 0.002), "#8a6ac8")] + mid), B(0.008, C((0, 0, -0.02), (0, 0.008, 0.1), 0.024, 0.006), TO((0, 0, 0.03), 0.026, 0.01), pad(0.05, 0.03)))


@eye("Barreleye Dome", "Two green tube eyes staring up out of a clear forehead.", "slime", "#2c3a44", "barreleye fish deepsea", mirror=False, prefers=("brow",), size=0.4)
def _(s):
    t = [MV(J(0.0, Z(C((0, 0, 0), (0, 0, 0.075), 0.034, 0.006), "#3a5a3a"), Z(E((0, 0, 0.078), (0.031, 0.031, 0.02)), "#7affa0"), Z(S((0, 0, 0.094), 0.011), INK)), (x, 0, 0.015), (0.15, x * 3, 0)) for x in (-0.045, 0.045)]
    ribs = [TB([(0.105 * math.cos(a) * math.cos(b), 0.085 * math.sin(a) * math.cos(b), 0.125 * math.sin(b)) for b in np.linspace(0, PI, 15)], [0.0065] * 15) for a in (0.0, PI / 3, 2 * PI / 3)]
    return J(0.003, B(0.008, E((0, 0, 0), (0.12, 0.1, 0.03)), loop([(x, y, 0.012) for x, y in ell(0.108, 0.088)], 0.013)), *t, Z(U(*ribs), GLASS))


@eye("Stalk-Eyed Fly Bar", "Hair-thin crossbar holding a red eye far out on each end.", "chitin", "#4a3020", "fly insect stalk wide", mirror=False, prefers=("brow",), size=0.6)
def _(s):
    bar = M(TB([(0, 0, 0.03), (0.09, 0.02, 0.07), (0.2, 0.045, 0.075), (0.27, 0.05, 0.08)], [0.028, 0.015, 0.012, 0.018]))
    e = [Z(displace(E((x, 0.05, 0.085), (0.038, 0.034, 0.034)), 0.0016, cell_pattern(0.011, s, 0.2)), "#c02a24") for x in (-0.285, 0.285)]
    an = M(TB([(0.19, 0.045, 0.08), (0.2, 0.09, 0.1), (0.21, 0.13, 0.095)], [0.009, 0.007, 0.0055]))
    return J(0.003, B(0.01, bar, pad(0.06, 0.035), an), *e)


@eye("Crocodile Periscope Eye", "Eye raised on an armoured bump to peek over the waterline.", "scales", "#5a6a3a", "crocodile reptile swamp", surf="scales")
def _(s):
    m = B(0.02, E((0, 0.02, 0.0), (0.09, 0.12, 0.075)), *[K((x, 0.075 + 0.02 * i, 0.055 - 0.018 * i), (x * 1.2, 0.1 + 0.03 * i, 0.09 - 0.025 * i), 0.017, 0.009) for i in range(3) for x in (-0.03, 0.03)])
    return J(0.003, m, MV(J(0.002, EB("#c9b03a", "slit", 0.85, 0.45, 0.045), lids(0.045, 0.3, 0.5, 0.2)), (0, -0.025, 0.06), (0.5, 0, 0)))


@eye("Eyelash Viper Eye", "Raised spiky scales stand over a cold copper eye.", "scales", "#c9a83a", "snake viper lash", surf="fine_scales")
def _(s):
    sp = [K((x, 0.045, 0.05 - abs(x) * 0.3), (x * 1.9, 0.12 - abs(x) * 0.5, 0.11 - abs(x) * 0.5), 0.017, 0.007) for x in (-0.05, -0.022, 0.006, 0.034, 0.058)]
    return eye_on_pad(EB("#b5602a", "slit", 0.95, 0.4, R, "#b5602a"), lids(R, 0.55, 0.7, 0.12), extra=[B(0.006, *sp)])


@eye("Bubble-Eye Goldfish", "Tiny eye perched on a huge wobbling fluid sac.", "slime", "#f08a3a", "goldfish bubble fish cute", size=0.4, cut=None)
def _(s):
    sac = E((0, -0.055, 0.045), (0.105, 0.09, 0.075))
    return J(0.004, B(0.02, tint(sac)[0], pad(0.06, 0.04)), MV(EB("#f0c040", "round", 0.85, 0.5, 0.038), (0, 0.045, 0.075), (-0.4, 0, 0)), TO((0, 0.045, 0.07), 0.038, 0.009, (-0.4, 0, 0)))


@eye("Flounder Pair", "Two mismatched eyes that migrated to the same side.", "slime", "#8a7a52", "flatfish flounder pair", mirror=False, prefers=("brow",), surf="warty", size=0.4)
def _(s):
    r = B(0.02, E((0, 0, 0), (0.13, 0.075, 0.04)), TB([(-0.09, -0.03, 0.03), (0, 0.0, 0.055), (0.09, 0.03, 0.03)], [0.016, 0.022, 0.016]))
    return J(0.004, r, MV(J(0.002, EB("#d0b23a", "bar", 0.8, 0.5, 0.05), lids(0.05, 0.7, 0.8, 0.13)), (-0.06, 0.02, 0.045), (-0.2, -0.3, 0)), MV(J(0.002, EB("#d0b23a", "bar", 0.8, 0.5, 0.036), lids(0.036, 0.5, 0.8, 0.15)), (0.065, -0.015, 0.042), (0.2, 0.35, 0)))


@eye("Moth Wing Eyespot", "False eye of furry scales, fringed like a moth's wing.", "flesh", "#a8764a", "moth wing eyespot fur", size=0.4, surf="fur")
def _(s):
    d = U(E((0, 0, 0), (0.12, 0.1, 0.03)), *[E((x, y * 0.85, 0.008), (0.034, 0.013, 0.012), (0, 0, math.atan2(y * 0.85, x))) for x, y, _ in RG(26, 0.115)])
    a = B(0.004, d, E((0, 0, 0.02), (0.075, 0.07, 0.022)), TO((0, 0, 0.03), 0.052, 0.008))
    return a, [(C((0, 0, 0), (0, 0, 0.1), 0.072), "#e8c86a"), (C((0, 0, 0), (0, 0, 0.1), 0.052), "#24304a"), (C((0, 0, 0), (0, 0, 0.1), 0.026), "#7ab0d8"), (S((-0.012, 0.016, 0.043), 0.013), "#f4f4f4")]


@eye("Doll's Eye Berries", "White berries with black dots on blood-red stems.", "flesh", "#c02a4a", "plant berry poison", mirror=False, size=0.5)
def _(s):
    out = [TB([(0, 0, -0.02), (0, 0.01, 0.12), (0, 0, 0.27)], [0.02, 0.015, 0.012]), pad(0.05, 0.03)]
    be = []
    for i, (x, y, z) in enumerate([(0.09, 0.0, 0.1), (-0.05, 0.08, 0.12), (-0.06, -0.075, 0.13), (0.06, 0.07, 0.18), (-0.09, 0.0, 0.2), (0.05, -0.08, 0.2), (0.0, 0.06, 0.26), (0.0, -0.02, 0.31)]):
        out.append(TB([(0, 0, z - 0.03), (x * 0.6, y * 0.6, z), (x, y, z)], [0.009, 0.008, 0.008]))
        d = v3((x, y, 0.09)) / np.linalg.norm((x, y, 0.09))
        c = v3((x, y, z)) + d * 0.02
        be.append((S(T(c), 0.03), [(S(T(c), 0.0315), "#f6f3ec"), (S(T(c + d * 0.03), 0.0125), INK)]))
    return J(0.002, U(*out), *be)


@eye("Pitcher Plant Eye", "An eye floats in the mouth of a hooded pitcher.", "flesh", "#7aa03a", "plant pitcher carnivorous", size=0.5)
def _(s):
    p = vessel([(0.03, -0.02), (0.045, 0.04), (0.07, 0.11), (0.066, 0.17), (0.075, 0.2)], 0.014)
    lip = [TO((0, 0, 0.2), 0.072, 0.013)]
    hood = TR(E((0, 0, 0), (0.075, 0.085, 0.016)), (0, 0.115, 0.27), (0.95, 0, 0))
    vein = [(TB([(0.066 * math.cos(a), 0.066 * math.sin(a), z) for z, a in ((0.02, q), (0.1, q + 0.15), (0.19, q))], [0.012] * 3), "#8a2438") for q in np.linspace(0, 2 * PI, 9)[:-1]]
    return J(0.003, tint(B(0.012, p, TB([(0, 0.07, 0.18), (0, 0.095, 0.24)], [0.02, 0.018]), hood, pad(0.05, 0.03)), *vein), Z(U(*lip), "#a02840"), MV(EB("#e8c02a", "slit", 0.75, 0.42, 0.052), (0, 0, 0.175), (0.2, 0, 0)))


@eye("Ladybird Shutter Eye", "Spotted wing cases swing open to show the eye beneath.", "chitin", "#c8261e", "ladybug beetle insect cute", size=0.4)
def _(s):
    cs = []
    for sg in (-1, 1):
        h = intersect(shell(E((0, 0, 0), (0.08, 0.1, 0.075)), 0.014), BX((sg * 0.06, 0, 0.05), (0.058, 0.12, 0.07)))
        dots = [(S(q, 0.019), INK) for q in ((sg * 0.05, 0.035, 0.055), (sg * 0.055, -0.035, 0.05), (sg * 0.075, 0.0, 0.02))]
        cs.append(MV((h, [(grow(h, 0.002), "#c8261e")] + dots), (sg * 0.055, 0, 0.012), (0, sg * 0.55, 0)))
    return J(0.002, Z(B(0.01, pad(0.095, 0.03), E((0, 0.1, 0.012), (0.045, 0.035, 0.03)), M(TB([(0.02, 0.12, 0.02), (0.04, 0.16, 0.035)], [0.008, 0.007]))), "#1c1a1c"), *cs, MV(EB("#3a9a5a", "round", 0.75, 0.4, 0.05), (0, 0, 0.035)))


@eye("Potato Eye", "Knobbly tuber with a sprouting, sleepy eye.", "flesh", "#b08a52", "potato vegetable funny", surf="warty", size=0.35)
def _(s):
    b = B(0.03, E((0, 0, 0.02), (0.1, 0.075, 0.055)), E((0.05, 0.02, 0.02), (0.06, 0.055, 0.045)))
    sp = [Z(B(0.004, BZ((x, y, 0.05), (x * 1.2, y * 1.3, 0.1), (x * 1.6, y * 1.2, 0.11), (x * 1.5, y * 1.6, 0.15), 0.012, 0.007, 6), S((x * 1.5, y * 1.6, 0.15), 0.013)), "#c8d08a") for x, y in ((0.075, 0.04), (-0.07, 0.035), (0.08, -0.03))]
    return J(0.003, b, MV(J(0.002, EB("#6a4a2a", "round", 0.65, 0.34, 0.036), lids(0.036, 0.2, 0.45, 0.2)), (-0.005, 0, 0.066)), *sp)


# -------------------------------------------------------------- worn and wounded


@eye("Monocled Eye", "A gold-rimmed monocle on a fine chain.", "flesh", "#b08468", "monocle gentleman gold", cut=None)
def _(s):
    m = U(TO((0, 0, 0.088), 0.062, 0.009), TO((0.069, -0.02, 0.085), 0.01, 0.0045))
    ch = [S(q, 0.0062) for q in bezier((0.074, -0.028, 0.08), (0.1, -0.1, 0.05), (0.09, -0.17, 0.03), (0.02, -0.2, 0.01), n=20)]
    return J(0.0, eye_on_pad(EB("#5a7a4a"), lids(R, 0.35, 0.6)), Z(U(m, *ch), GOLD))


@eye("Round Spectacles", "Wire-framed glasses with two magnified eyes behind them.", "metal", "#5a4632", "glasses scholar pair", mirror=False, prefers=("brow",), size=0.5)
def _(s):
    f = U(*[TO((x, 0, 0.055), 0.066, 0.0085) for x in (-0.082, 0.082)], TB([(-0.02, 0.012, 0.055), (0, 0.024, 0.066), (0.02, 0.012, 0.055)], [0.008] * 3), M(TB([(0.147, 0.01, 0.055), (0.165, 0.01, 0.04), (0.165, 0.01, -0.02)], [0.008] * 3)))
    e = [MV(EB("#6a8a4a", "round", 0.55, 0.28, 0.056), (x, 0, 0.018)) for x in (-0.082, 0.082)]
    return J(0.0, f, *e, Z(U(M(pad(0.02, 0.02)), E((0, 0, 0), (0.15, 0.05, 0.018))), "#a87a62"))


@eye("Skull Eye Patch", "Stitched leather patch bearing a tiny white skull.", "flesh", "#2a2422", "pirate patch leather", size=0.4)
def _(s):
    p = domed(SO([(0, 0.075), (0.075, 0.055), (0.08, -0.01), (0.035, -0.075), (-0.035, -0.075), (-0.08, -0.01), (-0.075, 0.055)], 4), 0.011, 4.0, 0.045)
    st = [BX((x * 0.9, y * 0.85, 0.036), (0.009, 0.0035, 0.007), (0, 0, math.atan2(x, -y))) for x, y, _ in RG(16, 0.077)]
    strap = [TB([(0.07, 0.05, 0.026), (0.12, 0.085, 0.005), (0.15, 0.105, -0.02)], [0.014] * 3), TB([(-0.07, 0.05, 0.026), (-0.12, 0.04, 0.005), (-0.15, 0.03, -0.02)], [0.014] * 3)]
    return J(0.0, B(0.004, p, *strap, pad(0.07, 0.03)), Z(U(*st), "#8a6a48"), MV(skull(s=0.62), (0, 0, 0.062), (-PI / 2, 0, 0)))


@eye("Bandaged Eye", "One eye peers out between layers of old wrapping.", "bone", "#d8cbb0", "mummy bandage undead")
def _(s):
    w = [TB([(-0.11, y0, -0.01), (-0.06, y0 * 0.95 + d * 0.3, 0.055), (0, (y0 + y1) / 2, 0.078), (0.06, y1 * 0.95, 0.055), (0.11, y1, -0.01)], [0.017] * 5) for y0, y1, d in ((0.075, 0.05, 0.01), (0.045, 0.085, 0), (-0.05, -0.075, 0), (-0.08, -0.045, 0.01), (0.1, 0.035, 0), (-0.03, -0.1, 0))]
    loose = TB([(0.07, -0.07, 0.03), (0.11, -0.1, 0.04), (0.12, -0.15, 0.02)], [0.014, 0.012, 0.009])
    return J(0.002, B(0.003, E((0, 0, 0), (0.095, 0.1, 0.045)), *w, loose), MV(EB("#c23a2a", "round", 0.6, 0.28), (0, 0, 0.022)))


@eye("Shiner", "Puffy purple black eye with a crossed plaster.", "flesh", "#a8786a", "bruise swollen fight funny")
def _(s):
    e = eye_on_pad(EB("#4a7a9a"), lids(R, 0.12, 0.15, 0.24), extra=[E((0, -0.045, 0.035), (0.07, 0.035, 0.035)), E((0, 0.055, 0.035), (0.075, 0.03, 0.035))])
    br = [(E((0, 0, 0.0), (0.095, 0.085, 0.034)), "#a8786a"), (Shape(lambda P: np.sqrt((P[:, 0] / 1.1) ** 2 + P[:, 1] ** 2) - 0.078, v3((-0.1, -0.1, 0.01)), v3((0.1, 0.1, 0.066))), "#6a3a6a")]
    pl = U(*[TR(BX((0, 0, 0), (0.045, 0.013, 0.005), round_r=0.004), (0.055, 0.075, 0.056), (-0.5, 0.35, a)) for a in (0.6, 0.6 + PI / 2)])
    return J(0.0, (e[0], br + e[1]), Z(pl, "#ecc8a0"))


@eye("Weeping Eye", "Fat tears spill over the lid and gather in a puddle.", "flesh", "#8a9aa8", "crying tears sad", size=0.4, cut=None)
def _(s):
    t = [TB([(x, -0.04, 0.062), (x * 1.3, -0.075, 0.045), (x * 1.4, -0.12 - L, 0.02)], [0.009, 0.012, 0.017]) for x, L in ((-0.03, 0.03), (0.0, 0.0), (0.032, 0.05))]
    pud = E((0, -0.2, 0.0), (0.075, 0.03, 0.012))
    dr = [S((-0.02, -0.165, 0.016), 0.015)]
    return J(0.0, eye_on_pad(EB("#4a8ac0", "round", 0.7, 0.36), lids(R, 0.4, 0.75), extra=[E((0, -0.12, 0.0), (0.06, 0.09, 0.016))]), Z(U(*t, pud, *dr), "#7ac8f0"))


@eye("Worm-Eaten Eye", "A fat maggot wriggles out through the pupil.", "flesh", "#7a8a5a", "zombie worm horror", surf="rot")
def _(s):
    w = bezier((0, 0, 0.09), (0.0, 0.0, 0.15), (0.05, -0.02, 0.17), (0.07, -0.035, 0.12), n=9)
    worm = U(*[S(p, 0.0155 - 0.0006 * i) for i, p in enumerate(w)])
    hd = [Z(S((0.077, -0.038, 0.108), 0.0085), "#5a3a1a")]
    return J(0.0, eye_on_pad(EB("#a8a03a", "round", 0.65, 0.42, R, "#d8d4a0"), lids(R, 0.45, 0.55, 0.15), extra=[E((0.07, 0.03, 0.01), (0.03, 0.03, 0.025))]), Z(worm, "#efe4c0"), *hd)


@eye("Cobwebbed Socket", "Abandoned eye socket where a spider has moved in.", "bone", "#cbbfa4", "spider web skull", surf="bone", size=0.4)
def _(s):
    rim = V(B(0.012, pad(0.115, 0.05), TO((0, 0, 0.04), 0.085, 0.024)), 0.008, S((0, 0, 0.05), 0.074))
    sp = [K((0, 0.0, 0.048), (x, y, 0.053), 0.0045, 0.006) for x, y, _ in RG(8, 0.088, phase=0.2)]
    rg = [loop([(x, y, 0.047 + r * 0.05) for x, y, _ in RG(8, r, phase=0.2)], 0.0042) for r in (0.028, 0.05, 0.07)]
    sd = U(S((0.018, 0.02, 0.064), 0.015), S((0.018, 0.0, 0.062), 0.0095), *[TB([(0.018, 0.01 + y, 0.062), (0.018 + sx * 0.022, 0.01 + y * 1.8, 0.074), (0.018 + sx * 0.036, 0.01 + y * 2.6, 0.052)], [0.005, 0.0045, 0.0042]) for sx in (-1, 1) for y in (-0.012, -0.004, 0.005, 0.013)])
    return J(0.0, (rim, [(S((0, 0, 0.05), 0.076), "#1a1614")]), Z(U(*sp, *rg), "#e8e8ea"), Z(sd, "#2a1a1a"))


@eye("Dead Man's Coin", "Tarnished gold coin resting on a closed lid.", "flesh", "#8a8a86", "coin gold undead ferryman", surf="skin")
def _(s):
    c = V(disc((0, 0, 0.07), 0.055, 0.009, 0.003), 0.0015, V(disc((0, 0, 0.08), 0.047, 0.004), 0.001, disc((0, 0, 0.08), 0.041, 0.006)))
    pr = [TR(BX((0, 0, 0), (0.007, 0.02, 0.006), round_r=0.003), (x, y, 0.08), (0, 0, math.atan2(y, x) - PI / 2)) for x, y, _ in RG(5, 0.02)]
    return J(0.0, B(0.015, pad(0.1, 0.035), E((0, 0, 0.02), (0.075, 0.06, 0.045)), TB([(-0.08, 0, 0.02), (0, -0.04, 0.04), (0.08, 0, 0.02)], [0.008, 0.011, 0.008])), Z(U(c, *pr), "#c9a03a"))


@eye("Candle Socket", "A dribbling candle burns where the eye used to be.", "bone", "#d2c6a8", "candle skull ritual fire", surf="bone", size=0.4)
def _(s):
    rim = V(B(0.012, pad(0.1, 0.045), TO((0, 0, 0.035), 0.068, 0.024)), 0.006, S((0, 0, 0.045), 0.054))
    cn = B(0.006, C((0, 0, 0.0), (0, 0, 0.13), 0.029, 0.007), E((0, 0, 0.02), (0.047, 0.047, 0.016)), *[TB([(x, y, 0.125), (x * 1.15, y * 1.15, z)], [0.009, 0.012]) for (x, y, _), z in zip(RG(5, 0.027), (0.05, 0.085, 0.03, 0.07, 0.045))])
    return J(0.0, (rim, [(S((0, 0, 0.045), 0.056), "#201814")]), Z(cn, "#efe4c4"), Z(flame((0, 0, 0.128), 0.075, 0.016), FIRE))


@eye("Bushy Brow Eye", "Wild wizard eyebrow sprouting over a twinkling eye.", "flesh", "#c09a80", "eyebrow wizard old hair")
def _(s):
    rng = np.random.default_rng(s)
    h = [TB([(x, 0.05, 0.06 - abs(x) * 0.35), (x * 1.25 + 0.01, 0.075 + rng.uniform(0, 0.02), 0.095 - abs(x) * 0.4), (x * 1.6 + 0.03, 0.085 + rng.uniform(0, 0.045), 0.075 + rng.uniform(-0.02, 0.03))], [0.013, 0.011, 0.006]) for x in np.linspace(-0.075, 0.075, 15)]
    return J(0.0, eye_on_pad(EB("#5a9ad0"), lids(R, 0.4, 0.5)), Z(B(0.004, *h), "#e6e6e4"))


@eye("Zippered Eye", "A brass zip is pulled halfway open across the lid.", "flesh", "#6a5a7a", "zipper stitched doll")
def _(s):
    lid = V(B(0.012, pad(0.1, 0.035), E((0, 0, 0.02), (0.08, 0.075, 0.065))), 0.004, E((-0.022, 0, 0.09), (0.056, 0.034, 0.05)))
    q = lambda x: 0.085 * math.sqrt(max(1 - (x / 0.105) ** 2, 0.05))  # noqa: E731
    tt = [BX((x, y, q(x)), (0.0042, 0.009, 0.007)) for x in np.linspace(-0.078, 0.028, 9) for y in ((0.036 * math.sqrt(max(1 - ((x + 0.022) / 0.062) ** 2, 0)) + 0.004), -(0.036 * math.sqrt(max(1 - ((x + 0.022) / 0.062) ** 2, 0)) + 0.004))]
    tt += [BX((x, 0, q(x)), (0.0042, 0.011, 0.006)) for x in np.linspace(0.042, 0.088, 5)]
    pull = U(BX((0.037, 0, 0.088), (0.011, 0.015, 0.008), round_r=0.003), TO((0.055, -0.02, 0.092), 0.013, 0.0045), BX((0.066, -0.04, 0.085), (0.007, 0.018, 0.004), (0, 0, 0.5), 0.002))
    return J(0.0, lid, MV(EB("#8ad03a", "round", 0.7, 0.34, 0.055), (-0.02, 0, 0.022)), Z(U(*tt, pull), GOLD))


# ------------------------------------------------------------- devices and objects


@eye("Pocket Watch Eye", "The iris is a ticking clock face with ornate hands.", "metal", "#b08a3a", "clock time steampunk", size=0.4)
def _(s):
    cs = U(disc((0, 0, 0.02), 0.095, 0.03, 0.01), TO((0, 0, 0.05), 0.086, 0.012), C((0, 0.09, 0.02), (0, 0.12, 0.02), 0.014, 0.003), TO((0, 0.138, 0.02), 0.02, 0.006))
    face = V(cs, 0.002, disc((0, 0, 0.065), 0.075, 0.018))
    mk = [BX((x, y, 0.047), (0.0035, 0.0095, 0.005), (0, 0, math.atan2(y, x) - PI / 2)) for x, y, _ in RG(12, 0.061)]
    hd = U(BX((0, 0.021, 0.053), (0.0045, 0.026, 0.005)), TR(BX((0, 0.026, 0), (0.0035, 0.031, 0.004)), (0, 0, 0.056), (0, 0, -1.9)), S((0, 0, 0.054), 0.009))
    return J(0.0, (face, [(disc((0, 0, 0.06), 0.076, 0.016), "#f0e6cc")]), Z(U(*mk, hd), INK))


@eye("Compass Eye", "Needle pupil that always points at its prey.", "metal", "#8a6a3a", "compass navigation explorer", size=0.4)
def _(s):
    cs = V(U(disc((0, 0, 0.015), 0.095, 0.035, 0.012), TO((0, 0, 0.05), 0.085, 0.011)), 0.002, disc((0, 0, 0.068), 0.074, 0.022))
    rose = flat(star(4, 0.066, 0.018), 0.048, 0.005, 0.001)
    r2 = flat(star(4, 0.046, 0.016, PI / 4), 0.046, 0.005, 0.001)
    n1, n2 = flat([(-0.011, 0), (0.011, 0), (0, 0.06)], 0.06, 0.005, 0.001), flat([(-0.011, 0), (0.011, 0), (0, -0.06)], 0.06, 0.005, 0.001)
    q = (0, 0, -0.6)
    return J(0.0, (cs, [(disc((0, 0, 0.055), 0.075, 0.016), "#e8dcc0")]), Z(U(rose, r2), "#7a8a9a"), Z(TR(n1, rot=q), RED), Z(TR(n2, rot=q), INK), Z(S((0, 0, 0.062), 0.011), GOLD))


@eye("Gearwork Eye", "Meshed brass cogs turn around a glowing lens.", "metal", "#a07a3a", "gear cog steampunk clockwork", size=0.4)
def _(s):
    def cog(c, r, n, h, ph=0.0):
        return U(disc(c, r, h, 0.002), *[BX((c[0] + x, c[1] + y, c[2]), (0.012, 0.0075, h), (0, 0, math.atan2(y, x)), 0.002) for x, y, _ in RG(n, r + 0.006, phase=ph)])
    a = V(cog((0, 0, 0.045), 0.07, 14, 0.013), 0.001, disc((0, 0, 0.05), 0.044, 0.04))
    b = V(cog((0.105, 0.03, 0.03), 0.032, 8, 0.011, 0.2), 0.001, disc((0.105, 0.03, 0.03), 0.012, 0.04))
    c = V(cog((-0.06, -0.095, 0.03), 0.036, 9, 0.011, 0.1), 0.001, disc((-0.06, -0.095, 0.03), 0.013, 0.04))
    return J(0.0, Z(U(a, TO((0, 0, 0.06), 0.046, 0.007)), "#c89a48"), b, Z(c, "#7a828a"), Z(E((0, 0, 0.04), (0.043, 0.043, 0.032)), "#ff7a2a"), Z(S((0, 0, 0.066), 0.014), INK), Z(U(pad(0.11, 0.03), disc((0.105, 0.03, 0.0), 0.04, 0.02), disc((-0.06, -0.095, 0.0), 0.04, 0.02)), "#3a3430"))


@eye("Traffic Light Eyes", "Three stacked lamps: stop, wait and run.", "metal", "#2a2e2a", "traffic light signal funny", mirror=False, prefers=("brow",), size=0.5)
def _(s):
    h = BX((0, 0, 0.02), (0.062, 0.155, 0.045), round_r=0.016)
    vis = [clip_plane(V(C((0, y, 0.05), (0, y, 0.105), 0.046), 0.001, C((0, y, 0.0), (0, y, 0.2), 0.037)), (0, y - 0.005, 0), (0, 1, 0)) for y in (-0.095, 0, 0.095)]
    return J(0.0, U(h, *vis), *[Z(E((0, y, 0.062), (0.035, 0.035, 0.02)), c) for y, c in ((0.095, "#f03a2a"), (0, "#f8c030"), (-0.095, "#3ad05a"))])


@eye("Pixel Eye", "Blocky screen eye drawn in chunky squares.", "metal", "#2a2d34", "pixel robot screen retro", size=0.4)
def _(s):
    rows = ["..WWWW..", ".WWWWWW.", "WWBBBBWW", "WBBKKBBW", "WBBKKBBW", "WWBBBBWW", ".WWWWWW.", "..WWWW.."]
    cs = {"W": "#f0f4f4", "B": "#3ab0f0", "K": "#101418"}
    z = {"W": 0.034, "B": 0.042, "K": 0.034}
    px = [(BX(((i - 3.5) * 0.0225, (3.5 - j) * 0.0225, z[c]), (0.0102, 0.0102, 0.016)), c) for j, r in enumerate(rows) for i, c in enumerate(r) if c != "."]
    return J(0.0, V(BX((0, 0, 0.0), (0.112, 0.112, 0.036), round_r=0.01), 0.002, BX((0, 0, 0.04), (0.096, 0.096, 0.014))), *[Z(U(*[b for b, k in px if k == c]), cs[c]) for c in "WBK"])


@eye("Lighthouse Lens", "Stepped glass rings throw a beam from a brass cradle.", "metal", "#a8813f", "lighthouse lamp light glass", size=0.4)
def _(s):
    g = U(*[TO((0, 0, 0.055 + 0.014 * (3 - i)), 0.022 + 0.018 * i, 0.0125) for i in range(4)], E((0, 0, 0.075), (0.026, 0.026, 0.036)), disc((0, 0, 0.04), 0.08, 0.018))
    br = [TB([(x, y, 0.0), (x * 1.06, y * 1.06, 0.05), (x * 0.86, y * 0.86, 0.095)], [0.012, 0.011, 0.009]) for x, y, _ in RG(6, 0.094)]
    return J(0.0, Z(g, "#fff0a8"), U(disc((0, 0, 0.0), 0.105, 0.022, 0.006), *br))


@eye("Binocular Eyes", "Leather-wrapped field glasses fused to the brow.", "metal", "#3a3632", "binoculars scout explorer", mirror=False, prefers=("brow",), size=0.5)
def _(s):
    t = M(U(C((0.062, 0, -0.03), (0.062, 0, 0.06), 0.042, 0.004), K((0.062, 0, 0.06), (0.062, 0, 0.09), 0.044, 0.054), C((0.062, 0, 0.09), (0.062, 0, 0.17), 0.056, 0.005)))
    rg = M(U(TO((0.062, 0, 0.168), 0.053, 0.007), TO((0.062, 0, 0.1), 0.056, 0.006), TO((0.062, 0, 0.04), 0.043, 0.005)))
    le = [Z(E((x, 0, 0.158), (0.046, 0.046, 0.013)), "#5a3aa0") for x in (-0.062, 0.062)]
    return J(0.0, V(t, 0.001, M(C((0.062, 0, 0.158), (0.062, 0, 0.3), 0.046))), Z(rg, BRASS), Z(U(C((0, 0, 0.0), (0, 0, 0.12), 0.017, 0.003), BX((0, 0.0, 0.05), (0.05, 0.012, 0.012)), TO((0, 0, 0.12), 0.015, 0.006)), BRASS), *le)


@eye("Headlight Eye", "Vintage car lamp with a chrome bezel and wire guard.", "metal", "#c0c6cc", "car headlamp chrome light", size=0.4)
def _(s):
    bowl = lathe([(0, -0.03), (0.04, -0.03), (0.085, 0.02), (0.098, 0.07), (0.09, 0.08), (0, 0.075)])
    g = [TB([(x, -0.085 * k, 0.088), (x, 0, 0.108), (x, 0.085 * k, 0.088)], [0.0055] * 3) for x, k in ((-0.035, 0.9), (0.035, 0.9), (0, 1.0))] + [TB([(-0.085, 0, 0.088), (0, 0, 0.108), (0.085, 0, 0.088)], [0.0055] * 3)]
    return J(0.0, U(bowl, TO((0, 0, 0.078), 0.092, 0.012), *g), Z(E((0, 0, 0.074), (0.082, 0.082, 0.02)), "#fff3b0"), Z(pad(0.06, 0.035), "#7a2020"))


@eye("Porthole Eye", "Something watches through a riveted brass ship's window.", "metal", "#b08a3a", "ship submarine brass sea", size=0.4)
def _(s):
    f = V(disc((0, 0, 0.015), 0.115, 0.03, 0.008), 0.002, disc((0, 0, 0.05), 0.075, 0.03))
    rv = rivets([(x, y, 0.046) for x, y, _ in RG(8, 0.096)], 0.012)
    hinge = U(BX((-0.118, 0, 0.03), (0.018, 0.026, 0.018), round_r=0.004), C((-0.13, -0.03, 0.04), (-0.13, 0.03, 0.04), 0.01, 0.002), BX((0.12, 0, 0.035), (0.02, 0.012, 0.01), round_r=0.004))
    return J(0.0, (U(f, rv, hinge, TO((0, 0, 0.045), 0.078, 0.01)), [(disc((0, 0, 0.04), 0.076, 0.025), "#123a4a")]), MV(EB("#e8d040", "slit", 0.85, 0.42, 0.048, "#a8c8a0"), (0.008, -0.006, 0.02), (0, 0.15, 0)))


@eye("Theatre Curtain Eye", "Velvet drapes part to reveal the star of the show.", "flesh", "#9a1a2a", "theatre curtain stage", size=0.5)
def _(s):
    dr = [TB([(sg * (0.035 + i * 0.026), 0.09, 0.055), (sg * (0.05 + i * 0.026), 0.0, 0.055 + 0.01 * (i % 2)), (sg * (0.095 + i * 0.012), -0.045, 0.045), (sg * (0.075 + i * 0.022), -0.11, 0.045)], [0.017, 0.016, 0.013, 0.02]) for sg in (-1, 1) for i in range(4)]
    val = [E((x, 0.092, 0.066), (0.03, 0.036, 0.02)) for x in np.linspace(-0.11, 0.11, 6)]
    gold = U(C((-0.15, 0.125, 0.05), (0.15, 0.125, 0.05), 0.011, 0.002), S((-0.155, 0.125, 0.05), 0.019), S((0.155, 0.125, 0.05), 0.019), *[E((x, 0.056, 0.074), (0.03, 0.007, 0.009)) for x in np.linspace(-0.11, 0.11, 6)], M(TB([(0.075, -0.045, 0.06), (0.105, -0.048, 0.066), (0.14, -0.04, 0.05)], [0.01] * 3)))
    return J(0.0, B(0.004, *dr, *val), Z(BX((0, 0, 0), (0.135, 0.115, 0.03), round_r=0.01), "#3a1a14"), Z(gold, GOLD), MV(EB("#3a8a6a", "round", 0.65, 0.32, 0.055), (0, 0.01, 0.035)))


@eye("Radar Screen Eye", "Round green scope with a sweeping beam and blips.", "metal", "#4a504a", "radar robot screen military", size=0.4)
def _(s):
    c = V(BX((0, 0, 0.0), (0.108, 0.108, 0.045), round_r=0.022), 0.002, disc((0, 0, 0.06), 0.086, 0.03))
    g = U(*[TO((0, 0, 0.032), r, 0.004) for r in (0.03, 0.055, 0.08)], BX((0, 0, 0.032), (0.08, 0.003, 0.004)), BX((0, 0, 0.032), (0.003, 0.08, 0.004)))
    sw = flat([(0, 0)] + [(0.078 * math.cos(a), 0.078 * math.sin(a)) for a in np.linspace(0.5, 1.25, 7)], 0.032, 0.0055, 0.001)
    bl = [S(q, 0.0085) for q in ((-0.035, 0.03, 0.034), (0.03, -0.045, 0.034), (-0.05, -0.028, 0.034))]
    kn = [C((x, -0.096, 0.03), (x, -0.096, 0.055), 0.0085, 0.002) for x in (-0.09, 0.09)]
    return J(0.0, (U(c, *kn), [(disc((0, 0, 0.04), 0.087, 0.02), "#0a2a16")]), Z(U(g, sw), "#3ad06a"), Z(U(*bl), "#e0ffb0"))


@eye("Padlock Eye", "Iron padlock with a keyhole pupil that sees everything.", "metal", "#6a6258", "lock key dungeon", size=0.45)
def _(s):
    b = B(0.006, BX((0, -0.03, 0.02), (0.085, 0.075, 0.045), round_r=0.018), M(rivets([(0.065, 0.025, 0.063), (0.065, -0.085, 0.063)], 0.011)))
    sh = TB([(-0.055, 0.03, 0.02), (-0.055, 0.09, 0.02), (-0.03, 0.13, 0.02), (0.03, 0.13, 0.02), (0.055, 0.09, 0.02), (0.055, 0.03, 0.02)], [0.018] * 6)
    return J(0.0, b, Z(sh, "#b8bec6"), MV(EB("#d8a030", "keyhole", 0.9, 0.55, 0.052, "#d8a030"), (0, -0.03, 0.04)), TO((0, -0.03, 0.064), 0.05, 0.009))


# ------------------------------------------------------------------ food and toys


@eye("Doughnut Eye", "Pink iced ring with sprinkles around a hungry eye.", "flesh", "#c8904a", "donut candy food sweet", size=0.4)
def _(s):
    d = TO((0, 0, 0.03), 0.075, 0.042)
    ice = clip_plane(TO((0, 0, 0.034), 0.075, 0.0425), (0, 0, 0.034), (0, 0, 1), 0.004)
    dr = [E((x, y, 0.036), (0.016, 0.016, 0.017)) for (x, y, _) in RG(11, 0.112)]
    rng = np.random.default_rng(s)
    sp = {}
    for i, (x, y, _) in enumerate(RG(26, 0.075)):
        a = rng.uniform(-0.024, 0.024)
        u = 1 + a / 0.075
        z = 0.034 + math.sqrt(0.0425 ** 2 - a * a)
        q = rng.uniform(0, PI)
        c = v3((x * u, y * u, z))
        o = v3((math.cos(q), math.sin(q), 0)) * 0.008
        sp.setdefault(("#f8e04a", "#4ac8f0", "#ffffff", "#7a4ad0")[i % 4], []).append(K(T(c - o), T(c + o), 0.0046, 0.0045))
    return J(0.0, d, Z(B(0.004, ice, *dr), "#f08ab0"), MV(EB("#5a3a1a", "round", 0.7, 0.38, 0.045), (0, 0, 0.022)), *[Z(U(*v), k) for k, v in sp.items()])


@eye("Fried Egg Eye", "Sunny side up, with a yolk that follows you.", "slime", "#f6f2e8", "egg food funny", size=0.4)
def _(s):
    w = flat(SO([(0.12, 0.02), (0.08, 0.09), (0.0, 0.085), (-0.07, 0.12), (-0.115, 0.04), (-0.13, -0.05), (-0.05, -0.085), (0.02, -0.12), (0.1, -0.07)], 5), 0.0, 0.016, 0.012)
    y = E((0, 0, 0.014), (0.056, 0.056, 0.042))
    return J(0.0, B(0.012, w, E((0, 0, 0), (0.085, 0.08, 0.025))), (y, [(grow(y, 0.002), "#f8b020"), (S((0.004, 0.0, 0.062), 0.019), INK), (S((-0.006, 0.012, 0.062), 0.006), "#ffffff")]))


@eye("Olive Eye", "Stuffed green olive speared on a cocktail stick.", "slime", "#8a9a3a", "olive food funny", size=0.4, cut=None)
def _(s):
    o = V(E((0, 0, 0.055), (0.055, 0.055, 0.066)), 0.003, S((0, 0, 0.128), 0.022))
    st = [K((-0.12, -0.05, 0.07), (0.13, 0.055, 0.045), 0.007, 0.0055)]
    fr = [K((-0.115, -0.05, 0.07), (-0.15 + dx, -0.063 + dy, 0.07 + dz), 0.008, 0.006) for dx, dy, dz in ((0, 0.02, 0.02), (-0.01, -0.02, 0.012), (0, 0, -0.022), (0.005, 0.005, 0.03))]
    return J(0.0, B(0.01, o, pad(0.05, 0.02)), Z(E((0, 0, 0.108), (0.021, 0.021, 0.018)), "#d8362a"), Z(U(*st), "#d8b078"), Z(U(*fr), "#3ab0d0"))


@eye("Cherry Twins", "Glossy cherry eyes dangling from one leafy stem.", "slime", "#b01a2a", "cherry fruit food pair", mirror=False, prefers=("brow",), size=0.5, cut=None)
def _(s):
    ch = []
    for x, y in ((-0.075, -0.09), (0.08, -0.115)):
        c = B(0.012, S((x - 0.014, y, 0.05), 0.047), S((x + 0.014, y, 0.05), 0.047))
        ch.append((c, [(S((x, y, 0.098), 0.026), WHITE), (S((x, y - 0.004, 0.103), 0.0135), INK)]))
    st = U(BZ((-0.075, -0.05, 0.05), (-0.06, 0.02, 0.06), (-0.03, 0.06, 0.05), (0, 0.09, 0.02), 0.007, 0.009), BZ((0.08, -0.075, 0.05), (0.07, 0.0, 0.06), (0.04, 0.05, 0.05), (0, 0.09, 0.02), 0.007, 0.009), pad(0.03, 0.02), E((0, 0.085, 0.01), (0.03, 0.025, 0.025)))
    lf = MV(Z(leaf([0.008, 0.034, 0.04, 0.026, 0.005], 0.13, 0.016, cup=4), GREEN), (0.0, 0.09, 0.03), (-0.9, 0.7, 0))
    return J(0.0, *ch, Z(U(st, E((0, 0.0, 0.0), (0.05, 0.08, 0.02))), "#6a7a3a"), lf)


@eye("Jack-o'-Lantern Eye", "Jagged triangle cut through pumpkin rind, lit from within.", "flesh", "#e07a1e", "pumpkin halloween glow", size=0.4)
def _(s):
    p = B(0.004, *[E((x, 0, 0), (0.036, 0.115, 0.075 - abs(x) * 0.28)) for x in np.linspace(-0.09, 0.09, 5)])
    h = flat([(-0.055, -0.04), (0.058, -0.045), (0.026, -0.012), (0.004, 0.062), (-0.016, 0.0)], 0.07, 0.045, 0.002)
    return J(0.0, cut(p, 0.002, h, "#ffd83a", 0.003), Z(TB([(0, 0.1, 0.02), (0.01, 0.135, 0.035), (0.03, 0.15, 0.03)], [0.015, 0.012, 0.014]), "#5a7a2a"))


@eye("Snow Globe Eye", "Snow drifts around a tiny pine inside the eyeball.", "metal", "#7a2a2a", "snow globe winter toy", size=0.4)
def _(s):
    b = lathe([(0, -0.03), (0.085, -0.03), (0.085, 0.0), (0.07, 0.012), (0.066, 0.035), (0.0, 0.035)])
    gl = V(S((0, 0, 0.085), 0.07), 0.001, E((0, -0.004, 0.13), (0.058, 0.058, 0.055)))
    tr = [Z(K((0, 0, 0.075 + 0.022 * i), (0, 0, 0.1 + 0.022 * i), 0.026 - 0.007 * i, 0.006), "#2f8a4a") for i in range(3)]
    fl = [S((0.045 * math.cos(a), 0.045 * math.sin(a), z), 0.006) for a, z in ((0.3, 0.1), (1.5, 0.115), (2.6, 0.095), (3.8, 0.12), (5.0, 0.105))]
    return J(0.0, b, (gl, [(grow(gl, 0.002), "#a8d8ec"), (E((0, 0, 0.075), (0.058, 0.058, 0.018)), "#ffffff")]), *tr, Z(U(*fl), "#ffffff"), Z(TO((0, 0, 0.03), 0.068, 0.009), GOLD))


@eye("Cube Eye", "A die-shaped block with an eye on every face.", "metal", "#d8d4c8", "cube dice block weird", size=0.4)
def _(s):
    b = BX((0, 0, 0), (0.062, 0.062, 0.062), round_r=0.014)
    e = [((0, 0, 1), "#d03a3a"), ((1, 0, 0.0), "#3a8ad0"), ((-1, 0, 0.0), "#3ab06a"), ((0, 1, 0), "#d0a03a"), ((0, -1, 0), "#8a4ad0")]
    q = J(0.001, Z(b, "#d8d4c8", 0.001), *[MV(EB(c, "round", 0.8, 0.4, 0.035), T(v3(d) * 0.045), aim(d)) for d, c in e])
    return J(0.0, MV(q, (0, 0, 0.1), (0.5, 0.6, 0)), pad(0.055, 0.03), C((0, 0, 0), (0, 0, 0.05), 0.02))


# ------------------------------------------------------------- cosmic and arcane


@eye("Ringed Planet Eye", "Banded gas giant whose storm is a pupil.", "glow", "#d8a86a", "planet saturn space", size=0.5)
def _(s):
    p = S((0, 0, 0), 0.066)
    ba = [(BX((0, y, 0), (0.1, 0.009, 0.1)), c) for y, c in ((0.045, "#a8683a"), (0.018, "#f0dcb0"), (-0.03, "#b8784a"))]
    ri = V(disc((0, 0, 0), 0.135, 0.006, 0.002), 0.001, disc((0, 0, 0), 0.085, 0.05))
    gap = TO((0, 0, 0), 0.114, 0.004)
    a = J(0.0, (p, [(grow(p, 0.002), "#d8a86a")] + ba + [(E((0.012, -0.005, 0.064), (0.024, 0.016, 0.02)), INK), (E((0.012, -0.005, 0.067), (0.011, 0.008, 0.02)), "#ff5a2a")]), MV(Z(V(ri, 0.001, gap), "#e8d8b8"), rot=(-1.15, 0.25, 0)))
    return J(0.0, MV(a, (0, 0, 0.115)), Z(U(C((0, 0, 0), (0, 0, 0.07), 0.014), pad(0.05, 0.028)), "#2a2a44"))


@eye("Black Hole Eye", "Light bends into a glowing spiral around pure nothing.", "obsidian", "#141018", "space void cosmic", size=0.4)
def _(s):
    d = lathe([(0.0, -0.02), (0.13, -0.02), (0.13, 0.012), (0.085, 0.018), (0.05, 0.005), (0.03, -0.012), (0, -0.012)])
    arms = [TB([(r * math.cos(a), r * math.sin(a), 0.022 + 0.01 * (r / 0.12)) for r, a in ((0.125 - 0.082 * t, ph + 3.6 * t) for t in np.linspace(0, 1, 16))], TP(0.006, 0.012, 16)) for ph in (0, 2.09, 4.19)]
    halo = TO((0, 0, 0.03), 0.05, 0.0085)
    return J(0.0, d, Z(U(*arms), "#ff8a3a"), Z(halo, "#fff0c0"), Z(S((0, 0, 0.022), 0.041), "#050308"))


@eye("Moon Phase Eye", "Five moons arc over the brow, waxing and waning.", "metal", "#3a3f5a", "moon night mystic many", mirror=False, prefers=("brow",), size=0.5)
def _(s):
    band = TB([(0.17 * math.sin(a), 0.13 * math.cos(a) - 0.08, 0.005) for a in np.linspace(-1.35, 1.35, 13)], [0.026] * 13)
    ms = []
    for i, a in enumerate(np.linspace(-1.2, 1.2, 5)):
        c = (0.17 * math.sin(a), 0.13 * math.cos(a) - 0.08, 0.032)
        r = 0.028 + 0.012 * (i == 2) + 0.004 * (i in (1, 3))
        m = S(c, r)
        p = [(grow(m, 0.002), "#f2ecd0")]
        if i != 2:
            p.append((S((c[0] + (0.6 if i in (1, 3) else 0.28) * r * (1 if i < 2 else -1) * (1.6 if i in (1, 3) else 1), c[1], c[2] + r * 0.4), r * 1.05), "#23263a"))
        else:
            p.append((S((c[0], c[1], c[2] + r), r * 0.42), "#23263a"))
        ms.append((m, p))
    return J(0.0, B(0.006, band, *[TO((0.17 * math.sin(a), 0.13 * math.cos(a) - 0.08, 0.02), 0.034 + 0.01 * (i == 2), 0.007) for i, a in enumerate(np.linspace(-1.2, 1.2, 5))]), *ms)


@eye("Sunburst Eye", "Hammered gold sun with wavy rays and a calm eye.", "metal", "#d8a030", "sun gold ray mystic", size=0.45)
def _(s):
    ry = []
    for i, (x, y, _) in enumerate(RG(16, 1.0)):
        L = 0.15 if i % 2 == 0 else 0.118
        n = (-y, x)
        w = 0.012 if i % 2 == 0 else 0
        ry.append(TB([(x * 0.06, y * 0.06, 0.015), (x * 0.09 + n[0] * w, y * 0.09 + n[1] * w, 0.02), (x * 0.12 - n[0] * w, y * 0.12 - n[1] * w, 0.016), (x * L, y * L, 0.01)], [0.018, 0.015, 0.011, 0.006]))
    return J(0.0, B(0.004, disc((0, 0, 0), 0.082, 0.026, 0.008), TO((0, 0, 0.026), 0.062, 0.011), *ry), MV(J(0.002, EB("#e8842a", "round", 0.7, 0.32, 0.05), Z(lids(0.05, 0.45, 0.6, 0.12), "#d8a030")), (0, 0, 0.02)))


@eye("Magma Eye", "Cracked rock splits around a molten iris.", "bone", "#3a3230", "lava fire rock volcano", surf="stone", amp=0.4, size=0.4)
def _(s):
    rng = np.random.default_rng(s)
    sh = [TR(BX((0, 0, 0), (0.03 + rng.uniform(0, 0.012), 0.022, 0.04), round_r=0.006), (x, y, 0.012 + rng.uniform(0, 0.015)), (y * 4, -x * 4, math.atan2(y, x) + PI / 2)) for x, y, _ in RG(9, 0.082)]
    core = E((0, 0, 0), (0.09, 0.09, 0.028))
    e = S((0, 0, 0.012), 0.056)
    cr = [TB([(x, y, 0.045), (x * 1.6, y * 1.6 + 0.004, 0.03)], [0.006, 0.005]) for x, y, _ in RG(7, 0.036, 0.4)]
    return J(0.0, U(*sh), Z(core, "#ff5a1a"), (e, [(grow(e, 0.002), "#2a1a18"), (S((0, 0, 0.068), 0.04), "#ff8a1a"), (E((0, 0, 0.068), (0.009, 0.034, 0.03)), "#ffe88a")]), Z(U(*cr), "#ff8a1a"))


@eye("Frozen Eye", "Preserved in a faceted block of ice, icicles and all.", "glow", "#a8dcf0", "ice winter crystal", size=0.4, cut=None)
def _(s):
    pts = [(0.095, 0.04), (0.05, 0.095), (-0.03, 0.1), (-0.095, 0.05), (-0.09, -0.04), (-0.035, -0.09), (0.05, -0.085), (0.1, -0.03)]
    bl = V(TR(flat(pts, 0.035, 0.052, 0.006), rot=(0.06, -0.05, 0)), 0.003, C((0, 0, 0.06), (0, 0, 0.2), 0.058))
    ic = [K((x, -0.075, z), (x * 1.05, -0.12 - L, z - 0.01), 0.016, 0.005) for x, z, L in ((-0.055, 0.04, 0.06), (-0.02, 0.065, 0.09), (0.02, 0.03, 0.04), (0.05, 0.05, 0.075))]
    fr = [flat(star(3, 0.03, 0.006, a), 0.09, 0.004, 0.001) for a in (0, PI)]
    return J(0.0, U(bl, *ic), MV(EB("#2a7ad0", "round", 0.7, 0.3, 0.048), (0, 0, 0.03)), Z(U(*[TR(f, q) for f, q in zip(fr, ((0.066, 0.045, 0), (-0.068, -0.03, 0)))]), "#ffffff"))


@eye("Nested Eye", "The pupil opens onto a smaller eye, which has one too.", "flesh", "#7a4a6a", "weird recursion surreal", size=0.4)
def _(s):
    def lv(r, z, c):
        b = V(S((0, 0, z), r), 0.003, S((0, 0, z + r * 1.0), r * 0.62))
        return b, [(grow(b, 0.002), WHITE), (S((0, 0, z + r), r * 0.8), c), (S((0, 0, z + r), r * 0.64), "#1a0e14")]
    e2 = ball(0.021, "#3ad0a0", "round", 0.75, 0.42)
    return J(0.002, B(0.012, pad(0.12, 0.035), TR(lids(0.09, 0.75, 0.85, 0.1), (0, 0, 0.03))), lv(0.09, 0.03, "#d08a2a"), lv(0.046, 0.062, "#c03a5a"), MV(e2, (0, 0, 0.083)))


@eye("Palm Eye", "Severed hand holds up a palm with an eye in it.", "flesh", "#a87a68", "hand witch horror", mirror=False, size=0.5, surf="skin", amp=0.6)
def _(s):
    pm = B(0.02, E((0, 0, 0.13), (0.07, 0.03, 0.075)), TB([(0, 0.0, -0.02), (0, 0.0, 0.08)], [0.046, 0.042]), pad(0.075, 0.03))
    fg = [finger((x, 0, 0.185), (x * 3.2, 0, 1), L, 0.0175, 0.12, "#4a2a2a") for x, L in ((-0.05, 0.1), (-0.017, 0.125), (0.017, 0.13), (0.05, 0.105))]
    th = finger((0.055, -0.01, 0.1), (1.1, -0.2, 0.8), 0.095, 0.019, 0.2, "#4a2a2a")
    return MV(J(0.008, pm, *fg, th, MV(J(0.002, EB("#6a3ad0", "round", 0.68, 0.34, 0.036), lids(0.036, 0.6, 0.6, 0.18)), (0, -0.018, 0.135), (PI / 2, 0, 0))), (0, -0.13, 0.028), (-PI / 2, 0, 0))


@eye("Stained Glass Eye", "Leaded panes of coloured glass form a rose window eye.", "metal", "#2a2a2e", "glass window colour gothic", size=0.4)
def _(s):
    ld = U(TO((0, 0, 0.03), 0.108, 0.0105), TO((0, 0, 0.036), 0.06, 0.007), TO((0, 0, 0.038), 0.028, 0.007), *[BX((x, y, 0.034), (0.026, 0.005, 0.008), (0, 0, math.atan2(y, x))) for x, y, _ in RG(12, 0.084)], *[BX((x, y, 0.037), (0.016, 0.005, 0.007), (0, 0, math.atan2(y, x))) for x, y, _ in RG(6, 0.044)])
    gl = E((0, 0, 0.0), (0.11, 0.11, 0.036))
    sect = lambda n, k, r0, r1: Shape(lambda P: np.maximum(np.maximum(r0 - np.hypot(P[:, 0], P[:, 1]), np.hypot(P[:, 0], P[:, 1]) - r1), np.where((np.floor((np.arctan2(P[:, 1], P[:, 0]) + 2 * PI) / (2 * PI / n)) % 3).astype(int) == k, -1.0, 1.0)), v3((-0.12, -0.12, 0)), v3((0.12, 0.12, 0.05)))  # noqa: E731
    return J(0.0, (gl, [(sect(12, k, 0.06, 0.12), c) for k, c in enumerate(("#c8302c", "#2f6fc0", "#e0a030"))] + [(sect(6, k, 0.028, 0.06), c) for k, c in enumerate(("#3a9a5a", "#8a4ac0", "#e0d060"))] + [(S((0, 0, 0.036), 0.028), "#101018")]), ld)
