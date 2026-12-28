"""v0.5 catalog, part m: 24 noses and 24 ears."""
from forms2 import *  # noqa: F401,F403
from forms2 import B, PI, math, np

HOLE = "#1c1214"

# ===================================================================== NOSES
# stand on z = 0 looking along +Z, +Y is up


@nose("Cow Nose", "Broad wet muzzle pad with comma nostrils.", "flesh", "#d8a0a0", "cow muzzle farm wet", surf="skin")
def _(s):
    b = B(0.02, E((0, 0.01, 0.02), (0.1, 0.065, 0.05)), M(E((0.055, 0.015, 0.04), (0.045, 0.045, 0.04))), E((0, -0.05, 0.02), (0.07, 0.034, 0.036)))
    return cut(b, 0.004, U(M(TB([(0.05, 0.03, 0.085), (0.075, 0.018, 0.075), (0.075, -0.004, 0.075)], [0.014, 0.012, 0.007])), TB([(0, 0.0, 0.075), (0, -0.05, 0.062)], [0.005, 0.005])), HOLE)


@nose("Horse Velvet Nose", "Long soft muzzle with flared nostrils.", "flesh", "#6a4a3a", "horse muzzle soft velvet", surf="skin", size=0.4)
def _(s):
    b = B(0.024, TB([(0, 0.02, 0), (0, 0.01, 0.1), (0, -0.02, 0.17)], [0.075, 0.062, 0.05]), M(E((0.04, 0.012, 0.16), (0.03, 0.034, 0.036))), E((0, -0.05, 0.16), (0.04, 0.028, 0.034)))
    c = cut(b, 0.005, M(E((0.05, 0.012, 0.188), (0.013, 0.021, 0.02), (0, 0.4, 0.3))), HOLE)
    return tint(c, (E((0, 0.05, 0.1), (0.022, 0.05, 0.09)), "#f0e8e0"))


@nose("Proboscis Monkey Nose", "Pendulous droop that swings when it talks.", "flesh", "#d88a6a", "monkey droopy long funny", surf="skin", size=0.4)
def _(s):
    b = B(0.024, E((0, 0.05, 0.02), (0.045, 0.05, 0.036)), E((0, -0.01, 0.05), (0.08, 0.06, 0.055)), M(E((0.05, -0.045, 0.045), (0.05, 0.04, 0.045))), pad(0.09, 0.03, 0.08))
    b = cut(b, 0.005, M(E((0.04, -0.045, 0.09), (0.017, 0.022, 0.02), (0, 0, 0.4))), HOLE)
    return cut(b, 0.004, U(*[TB([(-0.036, 0.055 + 0.018 * i, 0.055 - 0.008 * i), (0, 0.062 + 0.018 * i, 0.064 - 0.008 * i), (0.036, 0.055 + 0.018 * i, 0.055 - 0.008 * i)], [0.005] * 3) for i in range(3)]), "#a85a44")


@nose("Anteater Tube", "Endless tapering snout with a sticky tongue.", "flesh", "#7a6a5a", "anteater tongue long tube", surf="fur", size=0.5, cut=None)
def _(s):
    p = curve((0, 0.02, 0), (0, 0.03, 0.13), (0, 0.0, 0.25), (0, -0.07, 0.34), n=12)
    b = cut(TB(p, TP(0.07, 0.024, 12)), 0.003, U(M(S((0.0125, -0.055, 0.352), 0.0075)), S((0, -0.082, 0.345), 0.012)), HOLE)
    t = TB(curve((0, -0.07, 0.335), (0, -0.12, 0.4), (0.03, -0.15, 0.42), (0.05, -0.1, 0.45), n=9), TP(0.0105, 0.0055, 9))
    return J(0.0, b, Z(t, "#e05a7a"))


@nose("Echidna Beak", "Slim leathery beak ringed by short quills.", "bone", "#3a3030", "echidna spiny beak quill", size=0.4, cut=None)
def _(s):
    b = cut(TB([(0, 0, 0), (0, 0.0, 0.1), (0, 0.012, 0.21)], [0.034, 0.02, 0.0115]), 0.002, M(S((0.006, 0.02, 0.212), 0.005)), HOLE)
    q = Z(U(*[cone((0.05 * x * k, 0.05 * y * k, 0.012), (x * 1.0, y * 1.0, 0.75), 0.06 * (0.7 + 0.4 * k), 0.0105, 0.0042) for k, n in ((1.0, 12), (0.7, 8)) for x, y, _ in RG(n, 1, phase=k)]), "#e8d8a8")
    return J(0.0, b, q, Z(pad(0.06, 0.03), "#5a4030"))


@nose("Platypus Bill Nose", "Flat rubbery bill, grey above and pink below.", "slime", "#4a5058", "platypus duck bill flat", size=0.45, cut=None)
def _(s):
    o = SO([(-0.05, 0), (-0.07, 0.1), (-0.1, 0.19), (-0.06, 0.26), (0, 0.27), (0.06, 0.26), (0.1, 0.19), (0.07, 0.1), (0.05, 0)], 4)
    u = warp(SL(o, 0.028, 0.012), lambda P: np.stack([P[:, 0], P[:, 1] + 1.6 * P[:, 0] ** 2, P[:, 2]], 1), 0.03)
    l_ = Z(TR(SL([(x * 0.82, z * 0.9) for x, z in o], 0.018, 0.007), (0, -0.03, 0.0), (0.06, 0, 0)), "#d88a8a")
    b = B(0.014, u, E((0, 0.0, 0.0), (0.09, 0.055, 0.03)))
    return J(0.0, cut(b, 0.002, M(E((0.022, 0.018, 0.21), (0.007, 0.012, 0.012))), HOLE), l_)


@nose("Hammerhead Snout Bar", "Wide flat bar with a nostril at each end.", "slime", "#7a8a94", "hammerhead shark wide sea", size=0.5)
def _(s):
    b = B(0.02, SL(SO([(-0.19, 0.05), (-0.2, 0.09), (-0.1, 0.12), (0, 0.13), (0.1, 0.12), (0.2, 0.09), (0.19, 0.05), (0.07, 0.0), (-0.07, 0.0)], 4), 0.045, 0.02), pad(0.07, 0.04, 0.05))
    b = cut(b, 0.003, U(M(TB([(0.12, -0.022, 0.108), (0.17, -0.02, 0.09)], [0.007, 0.0085])), *[S((x, -0.024, z), 0.0052) for x, z in ((0, 0.1), (0.03, 0.105), (-0.03, 0.105), (0.055, 0.09), (-0.055, 0.09), (0.015, 0.08), (-0.015, 0.08))]), HOLE)
    return tint(b, (BX((0, -0.05, 0.08), (0.3, 0.036, 0.1)), "#e0e6e8")) if False else b


@nose("Mole Digger Snout", "Pink wriggling tip on a velvet cone.", "flesh", "#3a3438", "mole velvet pink digger", surf="fur", size=0.35)
def _(s):
    b = TB([(0, 0, 0), (0, 0.0, 0.07), (0, 0.01, 0.12)], [0.07, 0.045, 0.026])
    t = cut(Z(B(0.006, E((0, 0.012, 0.14), (0.03, 0.024, 0.018)), *[S((0.024 * x, 0.012 + 0.018 * y, 0.15), 0.0105) for x, y, _ in RG(7, 1)]), "#f09aa0"), 0.002, M(S((0.0105, 0.012, 0.163), 0.0062)), HOLE)
    w = Z(M(U(*[TB([(0.02, 0.0 + 0.012 * k, 0.11), (0.075, 0.016 * k, 0.13), (0.11, 0.024 * k - 0.01, 0.12)], [0.0055, 0.0045, 0.0032]) for k in (-1, 0, 1)])), "#d8d0c8")
    return J(0.003, b, t, w)


@nose("Vulture Beak Nose", "Bare red skin and a flesh-tearing hook.", "bone", "#e0d0b0", "vulture beak hook bird scavenger", size=0.4)
def _(s):
    k = TB(curve((0, 0.01, 0.03), (0, 0.02, 0.12), (0, 0.0, 0.2), (0, -0.08, 0.17), n=11), [0.04, 0.041, 0.041, 0.04, 0.038, 0.035, 0.031, 0.026, 0.02, 0.013, 0.006])
    c = cut(Z(B(0.014, E((0, 0.01, 0.03), (0.055, 0.055, 0.045)), pad(0.065, 0.034), *[S((0.045 * x, 0.045 * y + 0.01, 0.036), 0.018) for x, y, _ in RG(9, 1)]), "#c8403a"), 0.002, M(E((0.036, 0.022, 0.066), (0.02, 0.008, 0.012))), HOLE)
    return J(0.003, k, c)


@nose("Parrot Cere Nose", "Curved black beak under a powdery blue cere.", "bone", "#26262c", "parrot beak bird cere tropical", size=0.35)
def _(s):
    k = B(0.006, TB(curve((0, 0.02, 0.0), (0, 0.05, 0.1), (0, 0.0, 0.16), (0, -0.09, 0.09), n=11), [0.05, 0.05, 0.05, 0.048, 0.044, 0.039, 0.034, 0.028, 0.021, 0.014, 0.007]), TB([(0, -0.045, 0.0), (0, -0.06, 0.05), (0, -0.045, 0.075)], [0.034, 0.028, 0.014]))
    c = cut(Z(M(E((0.021, 0.055, 0.03), (0.028, 0.022, 0.03))), "#6aa8e0"), 0.002, M(S((0.026, 0.074, 0.044), 0.0085)), HOLE)
    return J(0.003, k, c)


@nose("Pufferfish Mouth Nose", "Pouting lips blow a stream of bubbles.", "slime", "#f0c04a", "fish bubble lips cute sea", size=0.4, cut=None)
def _(s):
    b = B(0.012, E((0, 0, 0.02), (0.075, 0.075, 0.05)), Shape(lambda P: 0 * P[:, 0] + 1, v3((0, 0, 0)), v3((0.01, 0.01, 0.01))) if False else TO((0, 0, 0.06), 0.036, 0.021))
    l_ = (TO((0, 0, 0.07), 0.034, 0.022), "#e8786a")
    c = cut(tint(b, l_), 0.003, S((0, 0, 0.075), 0.021), "#5a1a20")
    bb = Z(U(S((0, 0, 0.086), 0.022), S((0.012, 0.02, 0.12), 0.0175), S((-0.014, 0.034, 0.15), 0.021), S((0.006, 0.062, 0.178), 0.026)), "#c8ecf8")
    return J(0.0, c, bb)


@nose("Elephant Seal Bulge", "Inflated trunk sagging over the lips.", "flesh", "#8a7468", "elephant seal bulge blubber", surf="skin", size=0.45)
def _(s):
    b = B(0.022, E((0, 0.03, 0.03), (0.075, 0.07, 0.06)), E((0, 0.015, 0.085), (0.066, 0.06, 0.05)), E((0, -0.045, 0.11), (0.058, 0.055, 0.045)), E((0, -0.105, 0.1), (0.045, 0.036, 0.034)))
    w = U(*[TB([(0.075 * math.cos(a), y + 0.05 * math.sin(a) * 0.3, z + 0.045 * math.sin(a)) for a in np.linspace(0.25, PI - 0.25, 9)], [0.0055] * 9) for y, z in ((0.06, 0.04), (0.025, 0.07), (-0.015, 0.093))])
    return cut(cut(b, 0.004, w, "#5a463e"), 0.003, M(E((0.02, -0.125, 0.115), (0.012, 0.012, 0.018))), HOLE)


@nose("Goblin Hook", "Warty green hook with bristling hairs.", "flesh", "#6a9a3a", "goblin hook wart green hairy", surf="warty", size=0.4)
def _(s):
    b = B(0.014, TB(curve((0, 0.07, 0.0), (0, 0.075, 0.08), (0, 0.02, 0.17), (0, -0.07, 0.15), n=10), [0.03, 0.036, 0.04, 0.04, 0.038, 0.034, 0.03, 0.026, 0.021, 0.014]), M(E((0.036, -0.02, 0.04), (0.028, 0.03, 0.034))), pad(0.055, 0.03, 0.075), S((0.03, 0.05, 0.105), 0.0165), S((-0.018, 0.02, 0.155), 0.0135))
    c = cut(b, 0.004, M(E((0.036, -0.04, 0.045), (0.0135, 0.016, 0.016))), HOLE)
    h = Z(U(*[TB([p, T(v3(p) + v3(d) * 0.03)], [0.0045, 0.0032]) for p, d in (((0.04, 0.055, 0.115), (1, 0.6, 0.6)), ((0.034, 0.062, 0.112), (0.4, 1, 0.5)), ((-0.024, 0.025, 0.166), (-0.8, 0.4, 1)), ((0.036, -0.05, 0.045), (0.3, -1, 0.3)), ((-0.036, -0.05, 0.045), (-0.3, -1, 0.3)), ((0.042, -0.048, 0.042), (0.8, -1, 0.1)))]), "#2a2018")
    return J(0.0, c, h)


@nose("Robot Vent Nose", "Louvred intake with a red status lamp.", "metal", "#8a929e", "robot vent grille machine", size=0.3)
def _(s):
    f = Shape(lambda P: np.maximum(np.maximum(np.abs(P[:, 0]) - 0.03 - 0.034 * (0.07 - P[:, 1]) / 0.14, np.abs(P[:, 1]) - 0.07), np.abs(P[:, 2] - 0.036) - 0.045 + 0.24 * (P[:, 1] + 0.07) * 0.35) * 0.8, v3((-0.075, -0.08, -0.02)), v3((0.075, 0.08, 0.09)))
    b = cut(f, 0.002, U(*[BX((0, -0.045 + 0.022 * i, 0.075 - 0.0018 * i), (0.042 - 0.005 * i, 0.006, 0.02), (0.5, 0, 0)) for i in range(4)]), "#1a1c22")
    return J(0.0, b, Z(S((0, 0.052, 0.052), 0.012), "#ff3a2a"), Z(M(U(S((0.024, 0.055, 0.045), 0.007), S((0.05, -0.058, 0.072), 0.007))), "#4a505a"))


@nose("Steam Whistle Nose", "Brass whistle that shrieks when annoyed.", "metal", "#d0a040", "steam whistle brass train loud", size=0.4, cut=None)
def _(s):
    b = lathe([(0, 0), (0.05, 0), (0.05, 0.012), (0.018, 0.02), (0.018, 0.05), (0.04, 0.06), (0.04, 0.085), (0, 0.085)], 0.003)
    w = V(lathe([(0, 0.08), (0.036, 0.08), (0.038, 0.19), (0.026, 0.215), (0, 0.22)], 0.004), 0.002, BX((0, -0.04, 0.105), (0.03, 0.024, 0.0125)))
    st = Z(U(*[S(p, r) for p, r in (((0, -0.055, 0.11), 0.018), ((0.012, -0.08, 0.125), 0.024), ((-0.012, -0.11, 0.14), 0.03), ((0.018, -0.135, 0.165), 0.025))]), "#f0f2f6")
    return J(0.0, U(b, w, TO((0, 0, 0.17), 0.038, 0.006), S((0, 0, 0.224), 0.0125)), st, Z(TB([(0.036, 0, 0.07), (0.07, 0, 0.075), (0.08, 0.0, 0.1)], [0.0085, 0.0075, 0.0105]), "#c8302a"))


@nose("Gemstone Bridge Nose", "Aquiline nose cut from one faceted ruby.", "obsidian", "#d81e48", "ruby gem facet crystal elegant", size=0.35)
def _(s):
    n = [(0.9, 0.25, 0.45), (0.85, -0.3, 0.5), (0.5, 0.45, 0.75), (0.55, -0.1, 0.85), (0.3, -0.85, 0.35), (0, 0.55, 0.85), (0, -0.05, 1), (0, -0.95, 0.2), (1, 0, 0.1), (0.4, 0.9, 0.1)]
    d = (0.062, 0.05, 0.078, 0.082, 0.07, 0.092, 0.1, 0.074, 0.05, 0.088)
    f = lambda P: np.max([(np.abs(P[:, 0]) * a + P[:, 1] * b + P[:, 2] * c) / math.sqrt(a * a + b * b + c * c) - q for (a, b, c), q in zip(n, d)], 0)  # noqa: E731
    g = Shape(lambda P: np.maximum(f(P), -P[:, 2] - 0.012), v3((-0.08, -0.1, -0.015)), v3((0.08, 0.12, 0.12)))
    return J(0.0, g, Z(U(*[S((0.062 * x, 0.012 + 0.085 * y, 0.0), 0.0135) for x, y, _ in RG(12, 1)], flat([(0.058 * x, 0.01 + 0.08 * y) for x, y, _ in RG(14, 1)], 0, 0.01, 0.003)), GOLD))


@nose("Cork Stopper Nose", "Champagne cork wired on, ready to pop.", "bone", "#d0a470", "cork champagne bottle party", size=0.3, cut=None)
def _(s):
    c = displace(lathe([(0, 0), (0.036, 0), (0.034, 0.055), (0.05, 0.07), (0.052, 0.1), (0.036, 0.118), (0, 0.122)], 0.006), 0.0024, wave_noise(s, 120, 3, 10))
    w = Z(U(TO((0, 0, 0.052), 0.038, 0.0055), *[TB([(0.038 * x, 0.038 * y, 0.05), (0.057 * x, 0.057 * y, 0.085), (0.03 * x, 0.03 * y, 0.124), (0, 0, 0.126)], [0.0048] * 4) for x, y, _ in RG(4, 1, phase=PI / 4)], TR(TO((0, 0, 0), 0.0135, 0.0045), (0.052, 0, 0.05), (PI / 2, 0, 0))), "#c0c4cc")
    return J(0.0, c, w, Z(disc((0, 0, 0.125), 0.028, 0.004, 0.001), "#c8202e"), Z(pad(0.05, 0.02), GOLD))


@nose("Teapot Spout Nose", "Porcelain spout with painted roses and a drip.", "bone", "#f4f0ea", "teapot spout porcelain tea", size=0.4, cut=None)
def _(s):
    p = curve((0, -0.02, 0), (0, -0.03, 0.1), (0, 0.06, 0.1), (0, 0.08, 0.2), n=12)
    b = V(TB(p, TP(0.055, 0.026, 12)), 0.003, K((0, 0.075, 0.18), (0, 0.09, 0.25), 0.015, 0.021))
    rs = [(S((0.03, -0.01, 0.075), 0.022), "#e0607a"), (S((0.036, -0.012, 0.08), 0.0105), "#a82a4a"), (S((0.034, 0.016, 0.075), 0.012), "#4a9a5a"), (S((-0.036, 0.02, 0.09), 0.02), "#e0607a"), (S((-0.042, 0.022, 0.095), 0.01), "#a82a4a"), (S((-0.036, -0.008, 0.07), 0.0125), "#4a9a5a")]
    rm = Z(U(TR(TO((0, 0, 0), 0.0235, 0.0062), p[-1], aim(ends(p)[1])), TO((0, -0.02, 0.012), 0.056, 0.0075)), GOLD)
    dr = Z(U(S((0, 0.06, 0.225), 0.0105), cone((0, 0.062, 0.226), (0, 0.55, -0.1), 0.02, 0.0085, 0.004)), "#a8622a")
    return J(0.0, tint(b, *rs), rm, dr)


@nose("Banana Nose", "Half-peeled banana, brown spots included.", "flesh", "#f0d040", "banana fruit peel funny", size=0.45, cut=None)
def _(s):
    p = curve((0, 0.02, 0), (0, -0.01, 0.12), (0, 0.0, 0.2), (0, 0.06, 0.3), n=13)
    fr = Z(TB(p, [0.036, 0.04, 0.042, 0.042, 0.041, 0.04, 0.039, 0.037, 0.035, 0.032, 0.028, 0.022, 0.012]), "#f8f0d0")
    bs = TB(p[:6], [0.044, 0.048, 0.05, 0.05, 0.049, 0.046])
    pl = U(*[TB([(0.036 * x, 0.036 * y + p[5][1], 0.1), (0.075 * x, 0.075 * y, 0.13), (0.115 * x, 0.115 * y, 0.09), (0.125 * x, 0.125 * y, 0.04)], [0.0165, 0.0165, 0.014, 0.007]) for x, y, _ in RG(4, 1, phase=0.6)])
    sp = [(S(T(v3((0.046 * math.cos(a), 0.046 * math.sin(a), z))), 0.009), "#6a4018") for a, z in ((0.4, 0.04), (2, 0.07), (3.5, 0.03), (5, 0.08), (4.4, 0.05))]
    return J(0.0, fr, tint(B(0.006, bs, pl), *sp))


@nose("Cactus Bud Nose", "Prickly green nub with one proud flower.", "flesh", "#4a9a4a", "cactus prickly flower desert", size=0.35, cut=None)
def _(s):
    b = displace(E((0, 0, 0.045), (0.058, 0.058, 0.07)), 0.007, lambda P: np.cos(np.arctan2(P[:, 1], P[:, 0]) * 10))
    sp = Z(U(*[U(*[TB([T(v3(q)), T(v3(q) + v3((math.cos(a + t), math.sin(a + t), 0.4 + k)) * 0.03)], [0.0045, 0.003]) for t, k in ((-0.5, 0), (0.5, 0), (0, 0.6))]) for a in np.arange(10) * PI / 5 for z in (0.02, 0.055, 0.09) for q in (((0.064 * math.sqrt(max(1 - ((z - 0.045) / 0.075) ** 2, 0)) * math.cos(a), 0.064 * math.sqrt(max(1 - ((z - 0.045) / 0.075) ** 2, 0)) * math.sin(a), z),))]), "#f8f0c8")
    fl = J(0.0, Z(U(*[TR(E((0, 0.026, 0), (0.012, 0.026, 0.006)), (0, 0, 0.12), (0.45, 0, a)) for a in np.arange(8) * PI / 4]), "#f04a9a"), Z(S((0, 0, 0.122), 0.0135), "#f8d83a"))
    return J(0.0, b, sp, fl)


@nose("Mushroom Cap Nose", "Spotted toadstool sprouting from the face.", "flesh", "#d82a26", "mushroom toadstool red spots", size=0.35, cut=None)
def _(s):
    c = lathe([(0, 0.075), (0.085, 0.06), (0.09, 0.075), (0.065, 0.115), (0, 0.14)], 0.006)
    sp = Z(U(*[E(T(v3((0.06 * r * x, 0.06 * r * y, 0.134 - 0.036 * r * r))), (0.0145, 0.0145, 0.008)) for r, n, ph in ((0, 1, 0), (0.75, 5, 0.4), (1.22, 7, 0)) for x, y, _ in RG(n, 1, phase=ph)]), "#f8f4ea")
    st = Z(U(TB([(0, 0, 0), (0, 0.005, 0.04), (0, 0, 0.08)], [0.036, 0.026, 0.026]), TR(lathe([(0.02, 0.052), (0.045, 0.036), (0.046, 0.041), (0.02, 0.06)], 0.002))), "#f0e6d0")
    gl = Z(U(*[BX((0.052 * x, 0.052 * y, 0.066), (0.03, 0.0036, 0.007), (0, 0, a)) for a, (x, y, _) in zip(np.arange(18) * PI / 9, RG(18, 1))]), "#f0dcc0")
    return J(0.0, c, sp, st, gl, Z(pad(0.055, 0.02), "#6a8a3a"))


@nose("Volcano Nose", "Smouldering cone that sneezes lava.", "obsidian", "#4a3a38", "volcano lava eruption mountain", size=0.4)
def _(s):
    b = displace(V(lathe([(0, 0), (0.1, 0), (0.055, 0.055), (0.034, 0.11), (0, 0.11)], 0.005), 0.003, S((0, 0, 0.12), 0.024)), 0.006, wave_noise(s, 55, 3, 9))
    lv = Z(U(S((0, 0, 0.102), 0.02), B(0.004, *[TB([(0.02 * math.cos(a), 0.02 * math.sin(a), 0.108), (0.04 * math.cos(a), 0.04 * math.sin(a), 0.1), (0.062 * math.cos(a + 0.15), 0.062 * math.sin(a + 0.15), 0.055), (L * math.cos(a), L * math.sin(a), 0.105 - L)], [0.012, 0.0115, 0.0125, 0.0105]) for a, L in ((-1.4, 0.09), (0.4, 0.085), (2.3, 0.095))])), "#ff6a1a")
    sm = Z(U(S((0.0, 0.012, 0.135), 0.0195), S((0.01, 0.035, 0.158), 0.025), S((-0.01, 0.06, 0.19), 0.031)), "#8a8488")
    return J(0.0, b, lv, sm)


@nose("Cat Button Nose", "Tiny pink triangle with sweeping whiskers.", "flesh", "#f0a0a8", "cat whisker pink cute", size=0.35, cut=None)
def _(s):
    n = B(0.008, TR(flat(SO([(-0.03, 0.02), (0.03, 0.02), (0.008, -0.018), (-0.008, -0.018)], 3), 0.05, 0.015, 0.007)), S((0, 0.0, 0.045), 0.018))
    n = cut(n, 0.002, M(E((0.016, -0.002, 0.064), (0.0075, 0.005, 0.009))), HOLE)
    m = Z(B(0.01, M(E((0.036, -0.036, 0.02), (0.045, 0.036, 0.036))), pad(0.055, 0.03), S((0, 0.0, 0.025), 0.034)), "#f4ece4")
    w = Z(M(U(*[TB([(0.055, -0.036 + 0.012 * k, 0.045), (0.12, -0.034 + 0.03 * k, 0.07), (0.18, -0.045 + 0.045 * k, 0.05)], [0.005, 0.0042, 0.003]) for k in (-1, 0, 1)])), "#ffffff")
    return J(0.0, m, n, w)


@nose("Kraken Siphon Nose", "Fleshy funnel ringed with tiny suckered tentacles.", "slime", "#7a2a4a", "kraken siphon tentacle sea monster myth", size=0.45, cut=None)
def _(s):
    p = curve((0, 0.01, 0), (0, 0.01, 0.08), (0, 0.03, 0.12), (0, 0.0, 0.18), n=9)
    b = V(TB(p, [0.058, 0.055, 0.05, 0.045, 0.04, 0.037, 0.036, 0.038, 0.042]), 0.004, S((0, -0.008, 0.21), 0.034))
    tn, sr = [], []
    for i, (x, y, _) in enumerate(RG(7, 1, phase=0.2)):
        q = curve((0.045 * x, 0.045 * y, 0.01), (0.12 * x, 0.12 * y, 0.02), (0.13 * x, 0.13 * y, 0.1), (0.075 * x + 0.03 * y, 0.075 * y - 0.03 * x, 0.12 - 0.012 * (i % 3)), n=11)
        tn.append(TB(q, TP(0.021, 0.0075, 11)))
        sr += [S(T(v3(q[k]) + v3((-x, -y, 0.2)) * (0.021 - 0.00135 * k) * 0.75), 0.0078) for k in range(3, 9)]
    return J(0.0, cut(B(0.008, b, *tn, pad(0.062, 0.03)), 0.001, S((0, -0.008, 0.19), 0.018), HOLE), Z(U(*sr), "#f0b0b8"))


# ====================================================================== EARS
# stand on z = 0, open towards -Y


@earp("Fox Ear", "Sharp orange ear dipped in black.", "flesh", "#e07a2a", "fox pointed forest", surf="fur")
def _(s):
    d = dish(SO([(-0.075, 0), (-0.07, 0.11), (-0.012, 0.25), (0.012, 0.25), (0.07, 0.11), (0.075, 0)], 3), "#f4ece0", 0.03, 0.68, bend=1.4)
    d = (d[0], d[1] + [(halfspace((0, 0, 0.185), (0, 0, 1), (-0.1, -0.1, 0.1), (0.1, 0.1, 0.3)), "#1e1a1c")])
    f = Z(U(*[TB([(x, -0.02, 0.02), (x * 0.7, -0.04, 0.06), (x * 0.4, -0.034, 0.12)], [0.0115, 0.01, 0.005]) for x in (-0.036, -0.012, 0.012, 0.036)]), "#f8f4ea")
    return J(0.005, d, f, pad(0.07, 0.045))


@earp("Pig Flap Ear", "Pink floppy triangle folding over the brow.", "flesh", "#f0a8a8", "pig pink floppy farm", surf="skin")
def _(s):
    p = SO([(-0.07, 0), (-0.09, 0.1), (-0.03, 0.22), (0.03, 0.24), (0.085, 0.12), (0.07, 0)], 4)
    d = dish(p, "#e07a80", 0.026, 0.72, bend=1.0)
    w = lambda q, m=0.12: warp(q, lambda P: np.stack([P[:, 0], P[:, 1] + 4.2 * np.maximum(P[:, 2] - 0.09, 0) ** 2, P[:, 2]], 1), m)  # noqa: E731
    return J(0.006, (w(d[0]), [(w(q), c) for q, c in d[1]]), pad(0.07, 0.045))


@earp("Cow Tag Ear", "Sideways leaf ear wearing a yellow farm tag.", "flesh", "#5a3a2a", "cow farm tag yellow", surf="fur", cut=None)
def _(s):
    p = SO([(-0.04, 0), (-0.075, 0.1), (-0.05, 0.21), (0.02, 0.27), (0.075, 0.2), (0.08, 0.09), (0.04, 0)], 4)
    d = dish(p, "#e8b8a8", 0.03, 0.72, bend=1.5)
    t = tint(TR(SL(SO([(-0.036, 0), (0.036, 0), (0.04, -0.07), (-0.04, -0.07)], 2), 0.0125, 0.004), (0.02, -0.034, 0.12)), (BX((0.008, -0.05, 0.08), (0.006, 0.02, 0.018)), INK), (BX((0.03, -0.05, 0.08), (0.006, 0.02, 0.018)), INK))
    return J(0.004, d, (t[0], [(grow(t[0], 0.002), "#f8d020")] + t[1]), Z(C((0.02, -0.05, 0.115), (0.02, 0.025, 0.115), 0.0125, 0.003), "#f8d020"), pad(0.05, 0.04))


@earp("Hippo Button Ear", "Comically small tube ear for a huge skull.", "flesh", "#8a6a78", "hippo small tube cute", surf="skin", size=0.2)
def _(s):
    b = B(0.012, TB([(0, 0, 0), (0, 0, 0.05), (0.004, 0, 0.09)], [0.034, 0.036, 0.045]), pad(0.05, 0.03))
    return cut(b, 0.005, E((0.004, -0.036, 0.09), (0.03, 0.034, 0.036)), "#d89aa0")


@earp("Kangaroo Swivel Ear", "Tall rounded spoon turned towards every sound.", "flesh", "#b07a50", "kangaroo tall spoon outback", surf="fur", size=0.35)
def _(s):
    p = SO([(-0.034, 0), (-0.072, 0.12), (-0.06, 0.26), (0, 0.33), (0.06, 0.26), (0.072, 0.12), (0.034, 0)], 4)
    d = dish(p, "#f0c8b0", 0.03, 0.74, bend=2.2)
    d = (TR(d[0], rot=(0, 0.12, 0.5)), [(TR(q, rot=(0, 0.12, 0.5)), c) for q, c in d[1]])
    return J(0.006, d, pad(0.05, 0.04))


@earp("Hyena Ragged Ear", "Round spotted ear bitten along the edge.", "flesh", "#a88a60", "hyena round spotted torn", surf="fur")
def _(s):
    p = [(0.0 + 0.1 * math.cos(a), 0.11 + 0.11 * math.sin(a)) for a in np.linspace(-1.1, PI + 1.1, 24)]
    d = dish(p, "#3a2a28", 0.03, 0.7, bend=1.4)
    a = V(d[0], 0.004, C((0.1, -0.1, 0.16), (0.1, 0.1, 0.16), 0.022), C((0.075, -0.1, 0.2), (0.075, 0.1, 0.2), 0.015), C((-0.06, -0.1, 0.215), (-0.06, 0.1, 0.215), 0.017))
    return J(0.006, (a, d[1] + [(S(q, 0.017), "#4a3424") for q in ((-0.075, 0.04, 0.09), (0.06, 0.04, 0.08), (0.0, 0.03, 0.18), (-0.02, 0.03, 0.1), (0.05, 0.035, 0.14))]), pad(0.06, 0.04))


@earp("Otter Nub Ear", "Little folded valve that seals underwater.", "flesh", "#6a4a34", "otter small water river", surf="fur", size=0.18)
def _(s):
    b = B(0.01, E((0, 0, 0.034), (0.05, 0.026, 0.045)), pad(0.05, 0.028))
    b = cut(b, 0.004, E((0, -0.026, 0.036), (0.03, 0.02, 0.026)), "#a87a60")
    return J(0.003, b, TB([(-0.034, -0.02, 0.02), (0, -0.034, 0.012), (0.034, -0.02, 0.02)], [0.0125, 0.014, 0.0125]))


@earp("Owl Horn Tuft Ear", "Stiff barred feathers forming a stern horn.", "flesh", "#7a5634", "owl horned tuft feather night")
def _(s):
    f = [TR(E((0, 0, L / 2), (0.018, 0.01, L / 2)), (x, 0.006 * (i % 2), 0), (0.0, a, 0)) for i, (x, a, L) in enumerate(((-0.036, -0.3, 0.15), (-0.024, -0.12, 0.2), (-0.01, 0.03, 0.25), (0.005, 0.14, 0.28), (0.02, 0.27, 0.23), (0.034, 0.45, 0.16)))]
    b = B(0.004, *f, *[TR(E((0, 0, 0.05), (0.018, 0.012, 0.06)), (x, -0.02, 0), (0.15, x * 6, 0)) for x in (-0.034, -0.012, 0.012, 0.034)])
    return J(0.004, tint(b, (Shape(lambda P: 0.008 - 0.02 * np.abs(np.sin(P[:, 2] * 62 + np.abs(P[:, 0]) * 30)), v3((-0.12, -0.06, 0.03)), v3((0.2, 0.06, 0.3))), "#2e2018")), pad(0.05, 0.04))


@earp("Aye-Aye Net Ear", "Naked black ear crinkled like wet leather.", "flesh", "#2a262a", "lemur aye-aye nocturnal leathery", surf="skin", size=0.35)
def _(s):
    p = SO([(-0.045, 0), (-0.1, 0.1), (-0.09, 0.23), (-0.01, 0.31), (0.08, 0.26), (0.11, 0.13), (0.05, 0)], 4)
    d = dish(p, "#6a5458", 0.026, 0.82, bend=1.8)
    r = Z(U(*[TB([(x * 0.4, -0.0, 0.05), (x * 0.8, -0.006 + 1.0 * x * x, 0.13), (x, -0.004 + 1.2 * x * x, 0.22)], [0.0095, 0.008, 0.005]) for x in (-0.06, -0.03, 0, 0.034, 0.066)], *[TB([(-0.07, 0.0, z), (0, -0.01, z + 0.012), (0.075, 0.0, z)], [0.006, 0.0068, 0.006]) for z in (0.1, 0.15, 0.2)]), "#3a3236")
    return J(0.003, d, r, pad(0.055, 0.04))


@earp("Walrus Hole Ear", "Barely an ear: a pinhole in a roll of blubber.", "flesh", "#a8806a", "walrus seal hole blubber", surf="skin", size=0.18)
def _(s):
    b = B(0.014, E((0, 0, 0.0), (0.08, 0.06, 0.04)), TO((0, 0, 0.026), 0.034, 0.018), TB([(-0.07, 0.03, 0.01), (0, 0.055, 0.024), (0.07, 0.03, 0.01)], [0.018, 0.021, 0.018]))
    return cut(b, 0.004, S((0, 0, 0.036), 0.017), HOLE)


@earp("Crocodile Slit Ear", "Armoured lid closes over a narrow slit.", "scales", "#5a6a38", "crocodile slit reptile lid", surf="scales", size=0.22)
def _(s):
    b = E((0, 0, 0.0), (0.12, 0.055, 0.045))
    b = cut(b, 0.004, TR(E((0, 0, 0), (0.09, 0.013, 0.026)), (0, -0.018, 0.042), (0.3, 0, 0)), "#2a1a1c")
    r = U(*[E((x, 0.021, 0.05 - 1.2 * x * x), (0.021, 0.024, 0.018)) for x in np.linspace(-0.085, 0.085, 6)])
    return B(0.004, b, r) if False else J(0.004, b, r)


@earp("Umbrella Octopus Fin Ear", "Rubbery paddle flapping like an underwater wing.", "slime", "#f0986a", "octopus fin flap sea cute")
def _(s):
    p = SO([(-0.036, 0), (-0.05, 0.08), (-0.02, 0.2), (0.07, 0.27), (0.14, 0.22), (0.13, 0.1), (0.045, 0)], 5)
    f = poly2(p)
    b = Shape(lambda P: np.maximum(np.abs(P[:, 1] - 0.02 * np.sin(P[:, 2] * 22)) - 0.009 - 0.02 * np.clip(-f(P[:, 0], P[:, 2]) * 22, 0, 1), f(P[:, 0], P[:, 2])) * 0.75, v3((-0.07, -0.06, -0.01)), v3((0.16, 0.06, 0.28)))
    return tint(B(0.014, b, pad(0.05, 0.04)), *[(S((x, -0.02, z), r), "#f8d0b0") for x, z, r in ((0.05, 0.19, 0.021), (0.09, 0.15, 0.018), (0.02, 0.12, 0.018), (0.1, 0.21, 0.013))])


@earp("Mantis Shrimp Paddle Ear", "Oval sensor plate in signal colours.", "chitin", "#1e8a6a", "mantis shrimp antenna colour paddle", surf="chitin")
def _(s):
    st = TB([(0, 0, 0), (0.01, 0, 0.05), (0.02, 0, 0.09)], [0.026, 0.018, 0.017])
    pl = SL([(0.03 + 0.055 * math.cos(a), 0.18 + 0.1 * math.sin(a)) for a in np.linspace(0, 2 * PI, 25)[:-1]], 0.022, 0.008)
    q = lambda k: Shape(lambda P: np.hypot((P[:, 0] - 0.03) / 0.055, (P[:, 2] - 0.18) / 0.1) * 0.06 - 0.06 * k, v3((-0.03, -0.03, 0.07)), v3((0.09, 0.03, 0.29)))  # noqa: E731
    fr = Z(U(*[TB([(0.03 + 0.053 * math.cos(a), 0, 0.18 + 0.097 * math.sin(a)), (0.03 + 0.08 * math.cos(a), 0, 0.18 + 0.13 * math.sin(a))], [0.0062, 0.0036]) for a in np.linspace(-1.1, PI + 1.1, 24)]), "#f0a03a")
    return J(0.0, B(0.006, st, pad(0.045, 0.034)), tint(Z(pl, "#d8302a"), (q(0.72), "#f8d83a"), (q(0.48), "#2a6ae0"), (q(0.24), "#f04a9a")), fr)


@earp("Rolled Newspaper Ear", "Yesterday's news rolled into an ear trumpet.", "flesh", "#e8e4d8", "newspaper paper roll listen", cut=None)
def _(s):
    q = Shape(lambda P: np.maximum(np.maximum(np.abs(np.hypot(P[:, 0], P[:, 1]) - (0.021 + 0.24 * np.clip(P[:, 2], 0, 0.3) + 0.0085 * np.arctan2(P[:, 1], P[:, 0]) / PI)) - 0.006, -P[:, 2]), P[:, 2] - 0.24 - 0.02 * np.sin(np.arctan2(P[:, 1], P[:, 0]))) * 0.75, v3((-0.11, -0.11, 0)), v3((0.11, 0.11, 0.27)))
    ln = [(Shape(lambda P: np.maximum(np.abs(((P[:, 2] / 0.017) % 1) - 0.5) * 0.017 - 0.0035, 0.006 - np.abs(((np.arctan2(P[:, 1], P[:, 0]) / 0.8) % 1) - 0.5) * 0.1), v3((-0.11, -0.11, 0.03)), v3((0.11, 0.11, 0.185))), "#5a5a5a"), (Shape(lambda P: np.abs(P[:, 2] - 0.212) - 0.0105, v3((-0.11, -0.11, 0.19)), v3((0.11, 0.11, 0.23))), "#26262a")]
    b = tint(B(0.004, q, S((0, 0, 0.0), 0.026)), *ln)
    return J(0.0, (TR(b[0], rot=(0.35, 0.2, 0)), [(TR(a, rot=(0.35, 0.2, 0)), c) for a, c in b[1]]), Z(pad(0.045, 0.03), "#c8302a"))


@earp("Satellite Array Ear", "Trio of tiny dishes scanning the sky.", "metal", "#c8ccd4", "satellite array dish scanner tech", cut=None)
def _(s):
    m = [TB([(0, 0, 0), (0, 0, 0.12), (0.0, 0, 0.23)], [0.018, 0.0125, 0.0105])]
    d = []
    for p, r in (((0, -0.02, 0.25), 0.066), ((0.075, -0.02, 0.15), 0.05), ((-0.062, -0.02, 0.11), 0.042)):
        m.append(TB([(0, 0, p[2] - 0.045), T(v3(p) + v3((0, 0.018, 0)))], [0.0095, 0.0085]))
        k = V(clip_plane(E((0, 0, 0), (r, r, r * 0.5)), (0, 0, 0), (0, 0, -1)), 0.001, E((0, 0, 0.003), (r * 0.88, r * 0.88, r * 0.36)))
        d.append(TR(U(k, C((0, 0, -r * 0.4), (0, 0, r * 0.45), 0.005), S((0, 0, r * 0.5), 0.0105)), p, (PI / 2 - 0.35, 0, 0)))
    return J(0.0, Z(U(*m, disc((0, 0, 0.008), 0.05, 0.0135, 0.004)), "#4a505c"), U(*d))


@earp("Ship Porthole Ear", "Riveted brass porthole with a curious fish.", "metal", "#c8963a", "porthole ship fish sea brass", cut=None)
def _(s):
    F_ = lambda q: TR(q, (0, 0, 0.12), (PI / 2, 0, 0))  # noqa: E731
    r = F_(U(TO((0, 0, 0.012), 0.082, 0.021), *[S((0.082 * x, 0.082 * y, 0.034), 0.0095) for x, y, _ in RG(8, 1)], disc((0, 0, -0.012), 0.09, 0.014, 0.004)))
    g = F_(Z(disc((0, 0, 0.004), 0.07, 0.007, 0.002), "#2a8ac8")[0])
    fs = Z(U(E((0.004, -0.022, 0.12), (0.034, 0.013, 0.021)), TR(SL([(-0.028, 0), (-0.058, 0.022), (-0.058, -0.022)], 0.012, 0.003), (0, -0.018, 0.12))), "#f8802a")
    h = U(BX((0, 0.0, 0.02), (0.026, 0.02, 0.034), round_r=0.006), BX((0.106, 0.0, 0.12), (0.014, 0.017, 0.026), round_r=0.004))
    return J(0.0, U(r, h, pad(0.05, 0.028)), Z(g, "#2a8ac8"), fs, Z(S((0.022, -0.034, 0.125), 0.0055), INK), Z(U(S((0.045, -0.018, 0.145), 0.0065), S((0.038, -0.018, 0.16), 0.0052)), "#d8f4ff"))


@earp("Violin Scroll Ear", "Carved scroll and pegs from a fine violin.", "bone", "#8a3e1a", "violin scroll music wood carved", cut=None)
def _(s):
    q = [(0, 0.02 - 0.0, 0.0), (0, 0.022, 0.09), (0, 0.026, 0.16)] + [(0, 0.0 + r * math.cos(a), 0.2 + r * math.sin(a)) for r, a in ((0.055 * (1 - 0.8 * t), 0.35 + 11 * t) for t in np.linspace(0, 1, 30))]
    sc = TB(q, [0.026, 0.024, 0.0225] + TP(0.021, 0.013, 30))
    sc = U(sc, M(cone((0.0, 0, 0.2), (1, 0, 0), 0.045, 0.018, 0.0125)))
    pg = Z(U(*[U(C((-0.045 * sg, 0.02, z), (0.05 * sg, 0.02, z), 0.0068), TR(E((0, 0, 0), (0.0085, 0.017, 0.021)), (0.062 * sg, 0.02, z))) for sg, z in ((1, 0.05), (-1, 0.08), (1, 0.11), (-1, 0.14))]), INK)
    return J(0.003, sc, pg, pad(0.045, 0.03))


@earp("Stained Glass Ear", "Leaded pane shaped like a teardrop.", "metal", "#2c2e36", "stained glass window teardrop colour")
def _(s):
    p = SO([(-0.045, 0.01), (-0.09, 0.11), (-0.05, 0.22), (0, 0.32), (0.05, 0.22), (0.09, 0.11), (0.045, 0.01)], 4)
    g = SL(p, 0.0135, 0.003)
    ld = [loop([(x, 0, z) for x, z in p], 0.0105), TR(TO((0, 0, 0), 0.036, 0.0075), (0, 0, 0.12), (PI / 2, 0, 0))] + [TB([(0.036 * math.cos(a), 0, 0.12 + 0.036 * math.sin(a)), (u, 0, v)], [0.0068, 0.0068]) for a, u, v in ((PI / 2, 0, 0.31), (0.3, 0.088, 0.145), (PI - 0.3, -0.088, 0.145), (-0.9, 0.052, 0.03), (PI + 0.9, -0.052, 0.03))]
    an = lambda P: np.arctan2(P[:, 2] - 0.12, P[:, 0])  # noqa: E731
    lo, hi = v3((-0.1, -0.02, 0)), v3((0.1, 0.02, 0.33))
    pn = [(Shape(lambda P, a=a, b=b: np.maximum(a - an(P), an(P) - b) * 0.05, lo, hi), c) for a, b, c in ((0.3, PI / 2, "#d8304a"), (PI / 2, PI - 0.3, "#2a6ad8"), (-0.9, 0.3, "#f0b82a"), (-PI + 0.9, -0.9, "#2aa860"))]
    pn += [(Shape(lambda P: (PI - 0.3 - np.abs(an(P))) * 0.05 + np.maximum(np.abs(P[:, 2] - 0.09) - 0.06, 0) * 0 + np.maximum(P[:, 0], 0), lo, hi), "#8a4ad0"), (S((0, 0, 0.12), 0.036), "#f8f0d0")]
    return J(0.0, (g, [(grow(g, 0.002), "#8a4ad0")] + pn), Z(U(*ld, pad(0.045, 0.03)), "#2c2e36"))


@earp("Peacock Plume Ear", "Three eye-feathers arching from the head.", "flesh", "#1e7a5a", "peacock feather eye plume bird", size=0.4, cut=None)
def _(s):
    out = []
    for a, L in ((-0.5, 0.25), (0.0, 0.33), (0.5, 0.25)):
        e = (L * math.sin(a), 0.03, L * math.cos(a))
        st = TB(curve((0, 0, 0), (e[0] * 0.2, -0.03, e[2] * 0.4), (e[0] * 0.6, -0.02, e[2] * 0.7), e, n=8), [0.0095] * 8)
        b = [TB([(e[0] * k, 0.012, e[2] * k), (e[0] * k + sg * 0.034 * math.cos(a) + 0.02 * math.sin(a), 0.01, e[2] * k + 0.03)], [0.0068, 0.0036]) for k in (0.35, 0.47, 0.59, 0.7) for sg in (-1, 1)]
        ds = TR(E((0, 0, 0), (0.045, 0.013, 0.058)), e, (0, a, 0))
        out.append(tint(U(st, ds, *b), (E((e[0], 0, e[2]), (0.034, 0.05, 0.04)), "#d0a030"), (E((e[0], 0, e[2] - 0.005), (0.025, 0.05, 0.029)), "#2ac0c0"), (S((e[0], 0.02, e[2] - 0.01), 0.026), "#1c1a6a")))
    return J(0.003, *out, pad(0.045, 0.034))


@earp("Dragon Fringe Ear", "Long scaled ear trailing leathery points.", "scales", "#7a2a2a", "dragon frill scaled long", surf="scales", size=0.4)
def _(s):
    tp = [(0.02, 0.37), (0.11, 0.28), (0.13, 0.18), (0.11, 0.08)]
    p = [(-0.03, 0.0), (-0.045, 0.14), (0.02, 0.37), (0.052, 0.26), (0.11, 0.28), (0.075, 0.185), (0.13, 0.18), (0.075, 0.105), (0.11, 0.08), (0.04, 0.0)]
    m = warp(SL(p, 0.014, 0.004), lambda P: np.stack([P[:, 0], P[:, 1] - 1.5 * P[:, 0] ** 2, P[:, 2]], 1), 0.03)
    b = [TB([(0, 0, 0), (x * 0.35, 0.0, z * 0.5), (x, 1.5 * x * x, z)], [0.021, 0.014, 0.006]) for x, z in tp]
    return J(0.0, Z(m, "#e0905a"), B(0.008, *b, TB([(-0.02, 0, 0), (-0.036, 0, 0.14), (0.02, 0, 0.37)], [0.026, 0.019, 0.007]), pad(0.055, 0.04)))


@earp("Tentacle Curl Ear", "Two small tentacles curled into an ear shape.", "slime", "#7a3a8a", "tentacle curl sucker sea", cut=None)
def _(s):
    p = curve((0.03, 0, 0), (0.13, 0, 0.1), (0.06, 0, 0.27), (-0.03, 0, 0.24), n=12) + [(-0.03 + 0.03 * math.cos(a) - 0.0, 0, 0.205 + 0.034 * math.sin(a)) for a in np.linspace(PI / 2 + 0.5, PI * 2.2, 8)]
    q = curve((-0.02, 0, 0), (-0.1, 0, 0.04), (-0.08, 0, 0.14), (-0.02, 0, 0.12), n=10)
    r, r2 = TP(0.03, 0.0085, 20), TP(0.026, 0.0085, 10)
    a, h = suckers(p, r, (0, -1, 0), 0.42, 1, 2)
    a2, h2 = suckers(q, r2, (0, -1, 0), 0.42, 1, 2)
    k = U(a, a2)
    return J(0.0, B(0.006, TB(p, r), TB(q, r2), pad(0.055, 0.036)), (V(k, 0.001, U(h, h2)), [(grow(k, 0.002), "#e8b0d8")]))


@earp("Clam Shell Ear", "Giant clam lips glowing electric blue.", "bone", "#d8d0c0", "giant clam shell sea glow", cut=None)
def _(s):
    o = SO([(-0.04, 0.0)] + [(0.11 * math.sin(a) * (1 + 0.12 * math.cos(a * 7)), 0.13 + 0.12 * math.cos(a) * (1 + 0.12 * math.cos(a * 7))) for a in np.linspace(-2.2, 2.2, 23)] + [(0.04, 0.0)], 2)
    k = [TR(warp(displace(SL(o, 0.022, 0.007), 0.004, lambda P: np.cos(np.arctan2(P[:, 0], P[:, 2] + 0.01) * 16)), lambda P, g=g: np.stack([P[:, 0], P[:, 1] + g * 1.8 * ((P[:, 0]) ** 2 + (P[:, 2] - 0.1) ** 2), P[:, 2]], 1), 0.045), (0, g * 0.036, 0), (-g * 0.22, 0, 0)) for g in (-1, 1)]
    ml = Z(displace(SL([(x * 0.86, 0.02 + z * 0.86) for x, z in o], 0.055, 0.02), 0.006, lambda P: np.sin(P[:, 2] * 90 + P[:, 0] * 50)), "#1a6af0")
    ml = tint(ml, *[(S((x, 0, z), 0.034), "#3af0e0") for x, z in ((0, 0.24), (0.075, 0.19), (-0.075, 0.19))])
    return J(0.0, U(*k), ml, pad(0.05, 0.04))


@earp("Candle Wax Ear", "Half-melted ear with a burning wick.", "flesh", "#f0e4c0", "candle wax melt flame gothic", surf="slime", cut=None)
def _(s):
    p = SO([(-0.045, 0), (-0.07, 0.1), (-0.035, 0.18), (0.035, 0.18), (0.07, 0.1), (0.045, 0)], 4)
    b = B(0.012, cut(SL(p, 0.055, 0.02), 0.006, E((0, -0.036, 0.1), (0.036, 0.026, 0.055)), "#d8b880")[0], *[TB([(x, y, 0.17), (x * 1.5, y * 1.4, 0.1), (x * 1.6, y * 1.5, z)], [0.014, 0.0135, 0.0165]) for x, y, z in ((0.05, -0.012, 0.04), (-0.045, 0.012, 0.07), (0.02, 0.026, 0.03), (-0.02, -0.03, 0.045), (0.036, 0.022, 0.09))], disc((0, 0, 0.004), 0.085, 0.012, 0.006))
    return J(0.0, tint(b, (E((0, -0.036, 0.1), (0.032, 0.03, 0.05)), "#d8b070")), Z(TB([(0, 0, 0.17), (0.003, 0, 0.21)], [0.0062, 0.0055]), INK), Z(flame((0.003, 0, 0.2), 0.075, 0.018, 0.2), FIRE))


@earp("Satyr Vine Ear", "Pointed ear draped in grapes and vine leaves.", "flesh", "#c08a60", "satyr grape vine myth forest", surf="skin", size=0.35)
def _(s):
    p = SO([(-0.045, 0), (-0.07, 0.09), (0.0, 0.2), (0.12, 0.29), (0.09, 0.14), (0.06, 0.05), (0.04, 0)], 4)
    d = dish(p, "#e0a088", 0.028, 0.7, bend=1.2)
    vn = Z(TB(curve((-0.05, -0.02, 0.02), (-0.1, -0.03, 0.12), (0.03, -0.04, 0.17), (0.06, -0.03, 0.06), n=12), [0.0068] * 12), "#6a4a24")
    gr = Z(U(*[S((0.055 + 0.0135 * x, -0.04 + 0.012 * y, 0.055 - 0.018 * k), 0.0125) for k, n in ((0, 3), (1, 3), (2, 2), (3, 1)) for x, y, _ in RG(n, 1.0 if n > 1 else 0, phase=k)]), "#6a2a8a")
    lf = Z(U(*[TR(SL(SO(star(5, 0.034, 0.02), 2), 0.0115, 0.003), q, (0.2, 0, a)) for q, a in (((-0.06, -0.034, 0.06), 0.4), ((-0.012, -0.045, 0.145), -0.3), ((0.055, -0.04, 0.09), 0.2))]), "#4a9a3a")
    return J(0.003, d, vn, gr, lf, pad(0.055, 0.04))
