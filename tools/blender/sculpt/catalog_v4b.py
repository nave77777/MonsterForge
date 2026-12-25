"""v0.4 catalog, part b: 40 mouths and 40 noses. They look along +Z, +Y is up."""
from forms import *  # noqa: F401,F403
from forms import B, PI, math, np


def lips(rx, ry, lip=0.022, depth=0.05, z=0.035, throat="#3a0f14"):
    return maw(rx, ry, depth, lip, z, throat)


def teeth(*a, **k):
    return jaw_teeth(*a, **k)


# ================================================================ MOUTHS


@mouth("Toucan Bill", "Enormous banana-shaped bill in sunset colours.", "bone", "#f08a1e", "toucan bird beak tropical", size=0.6, cut=None)
def _(s):
    up = B(0.02, *[E((0, 0.03 + 0.05 * math.sin(t * 2.4), 0.02 + 0.4 * t), (0.05 - 0.028 * t, 0.075 - 0.045 * t, 0.07)) for t in np.linspace(0, 1, 9)], TB([(0, 0.055, 0.38), (0, 0.01, 0.46), (0, -0.03, 0.47)], [0.03, 0.02, 0.009]))
    lo = B(0.02, *[E((0, -0.045 + 0.04 * math.sin(t * 2.4), 0.02 + 0.36 * t), (0.042 - 0.024 * t, 0.032 - 0.018 * t, 0.06)) for t in np.linspace(0, 1, 8)])
    tip = halfspace((0, 0, 0.39), (0, -0.3, 1), (-0.2, -0.2, 0.3), (0.2, 0.2, 0.6))
    return J(0.0, (up, [(grow(up, 0.002), "#f0901e"), (E((0, 0.11, 0.2), (0.03, 0.06, 0.3)), "#f8d83a"), (tip, "#1c1a1c")]), Z(lo, "#c8401e"), Z(pad(0.08, 0.045, 0.1), "#1c1a1c"))


@mouth("Pelican Pouch", "Long flat bill over a sagging fish-filled pouch.", "flesh", "#e8a84a", "pelican bird beak pouch", size=0.6, cut=None)
def _(s):
    up = B(0.012, *[E((0, 0.03, 0.03 + 0.42 * t), (0.045 - 0.022 * t, 0.018, 0.06)) for t in np.linspace(0, 1, 9)], TB([(0, 0.03, 0.44), (0, 0.01, 0.485), (0, -0.015, 0.48)], [0.018, 0.013, 0.008]))
    po = B(0.03, *[E((0, -0.045 - 0.075 * math.sin(PI * t), 0.03 + 0.38 * t), (0.045 - 0.02 * t, 0.03 + 0.06 * math.sin(PI * t), 0.06)) for t in np.linspace(0, 1, 8)])
    fish = TB([(0.02, 0.0, 0.2), (0.05, 0.012, 0.27), (0.085, 0.03, 0.31)], [0.018, 0.022, 0.011])
    ft = E((0.1, 0.04, 0.325), (0.02, 0.022, 0.008), (0, 0.8, 0))
    return J(0.0, Z(up, "#e0a040"), po, Z(U(fish, ft), "#8ab0c8"), pad(0.075, 0.04, 0.09))


@mouth("Flamingo Bill", "Sharply bent pink bill dipped in black.", "bone", "#f0a0a8", "flamingo bird beak pink", size=0.5, cut=None)
def _(s):
    p = bezier((0, 0.0, 0), (0, 0.05, 0.16), (0, 0.03, 0.24), (0, -0.1, 0.27), n=12)
    b = B(0.01, *[E(q, (r, r * 1.15, 0.026)) for q, r in zip(p, (0.056, 0.055, 0.054, 0.053, 0.051, 0.048, 0.044, 0.04, 0.034, 0.027, 0.02, 0.013))])
    slit = [TB([(sg * 0.05, -0.015 + 0.05 * math.sin(t * 2.6), 0.04 + 0.19 * t) for t in np.linspace(0, 1, 7)], [0.006] * 7) for sg in (-1, 1)]
    tip = halfspace((0, -0.03, 0.22), (0, -1, 0.35), (-0.1, -0.2, 0.12), (0.1, 0.1, 0.35))
    return J(0.0, cut((b, [(tip, "#1c181a")]), 0.003, U(*slit), "#6a2a34"), pad(0.075, 0.04))


@mouth("Platypus Bill", "Broad rubbery paddle with a frontal shield.", "flesh", "#5a5048", "platypus duck odd", size=0.45, cut=None)
def _(s):
    u = flat(SO([(0, -0.02), (0.07, -0.02), (0.095, 0.06), (0.12, 0.17), (0.09, 0.26), (0, 0.28), (-0.09, 0.26), (-0.12, 0.17), (-0.095, 0.06), (-0.07, -0.02)], 4), 0, 0.02, 0.016)
    up = TR(u, (0, 0.02, 0.0), (PI / 2 - 0.12, 0, 0))
    lo = TR(u, (0, -0.03, 0.0), (PI / 2 + 0.1, 0, 0), 0.85)
    sh = E((0, 0.03, 0.0), (0.1, 0.075, 0.035))
    ho = M(S((0.025, 0.055, 0.2), 0.011))
    return J(0.0, cut(B(0.01, up, sh), 0.002, ho, "#241c1a"), Z(lo, "#8a6a5a"))


@mouth("Crossbill", "Scissor beak whose crossed tips pry anything open.", "bone", "#5a4a40", "bird beak crossed", size=0.4, cut=None)
def _(s):
    up = B(0.01, E((0, 0.02, 0.02), (0.055, 0.045, 0.05)), BZ((0, 0.025, 0.03), (0, 0.05, 0.14), (-0.01, 0.02, 0.22), (-0.045, -0.06, 0.23), 0.042, 0.008, 9))
    lo = B(0.01, E((0, -0.03, 0.02), (0.05, 0.035, 0.045)), BZ((0, -0.03, 0.03), (0, -0.045, 0.12), (0.01, -0.02, 0.19), (0.045, 0.05, 0.2), 0.034, 0.008, 9))
    return J(0.0, up, Z(lo, "#7a6452"), pad(0.075, 0.035))


@mouth("Anteater Snout", "Long tubular snout with a ribbon tongue flicking out.", "flesh", "#6a5a4c", "anteater tongue long", surf="fur", size=0.6, cut=None)
def _(s):
    p = bezier((0, 0.0, -0.01), (0, 0.03, 0.16), (0, 0.0, 0.3), (0, -0.07, 0.4), n=11)
    t = TB(p, TP(0.075, 0.028, 11))
    tg = BZ((0, -0.07, 0.4), (0, -0.09, 0.5), (0.05, -0.17, 0.5), (0.02, -0.24, 0.44), 0.011, 0.007, 12)
    no = M(S((0.013, -0.05, 0.425), 0.009))
    return J(0.0, cut(t, 0.002, no), Z(S((0, -0.055, 0.412), 0.017), "#1c1816"), Z(tg, "#d86a7a"))


@mouth("Catfish Mouth", "Wide flat lips trailing six long barbels.", "slime", "#6a6a5a", "catfish whiskers river", size=0.5, cut=None)
def _(s):
    m, p = lips(0.14, 0.04, 0.026, 0.045)
    w = [BZ((x, y, 0.045), (x * 1.6, y * 1.5 + dy, 0.12), (x * 2.2, y * 2 + dy * 2, 0.1), (x * 2.1, y * 2 + dy * 4 - 0.04, 0.03), 0.013, 0.006, 11) for x, y, dy in ((0.11, 0.035, 0.03), (-0.11, 0.035, 0.03), (0.06, -0.045, -0.035), (-0.06, -0.045, -0.035), (0.13, -0.01, -0.02), (-0.13, -0.01, -0.02))]
    return J(0.006, (m, p), *w)


@mouth("Lobster Mandibles", "Six stacked jointed mouthparts, all in motion.", "chitin", "#b8432a", "lobster crab crustacean", size=0.45, cut=None)
def _(s):
    out = [pad(0.1, 0.035)]
    for i, (y, L, r) in enumerate(((0.045, 0.1, 0.02), (0.0, 0.14, 0.023), (-0.045, 0.17, 0.021))):
        a = TB([(0.095, y, 0.0), (0.115, y - 0.02, L * 0.55), (0.055, y - 0.045, L), (0.018, y - 0.05, L * 1.02)], [r, r * 0.95, r * 0.8, 0.008])
        out.append(M(B(0.004, a, S((0.115, y - 0.02, L * 0.55), r * 1.15), *[K((0.09 - 0.022 * j, y - 0.033 - 0.004 * j, L * (0.72 + 0.1 * j)), (0.075 - 0.024 * j, y - 0.035, L * (0.6 + 0.1 * j)), 0.0085, 0.0055) for j in range(3)])))
    ant = M(TB([(0.03, 0.08, 0.01), (0.05, 0.13, 0.08), (0.09, 0.16, 0.16)], [0.01, 0.008, 0.006]))
    c = E((0, 0.0, 0.015), (0.045, 0.06, 0.03))
    return J(0.003, B(0.004, *out, ant), Z(c, "#3a1210"))


@mouth("Leech Triad", "Three saw-edged jaws meeting in a wet star.", "slime", "#3a3028", "leech worm sucker horror", size=0.35)
def _(s):
    b = B(0.012, pad(0.1, 0.05), TO((0, 0, 0.045), 0.075, 0.026))
    h = E((0, 0, 0.055), (0.066, 0.066, 0.04))
    jw = []
    for a in (PI / 2, PI / 2 + 2 * PI / 3, PI / 2 + 4 * PI / 3):
        c, q = math.cos(a), math.sin(a)
        blade = E((c * 0.036, q * 0.036, 0.03), (0.036, 0.013, 0.036), (0, 0, a))
        jw.append(Z(U(blade, *[S((c * (0.012 + 0.012 * i), q * (0.012 + 0.012 * i), 0.066 - 0.0042 * (i - 1.6) ** 2), 0.007) for i in range(5)]), "#e8c8b0"))
    fo = [E((x, y, 0.03), (0.018, 0.009, 0.02), (0, 0, math.atan2(y, x))) for x, y, _ in RG(18, 0.098)]
    return J(0.001, cut(B(0.005, b, *fo), 0.004, h, "#5a1420", 0.003), *jw)


@mouth("Goblin Shark Jaws", "Jaws that shoot forward far beyond the lips.", "slime", "#c89a94", "shark deepsea protruding", size=0.55, cut=None)
def _(s):
    sl = M(BZ((0.1, 0.0, 0.0), (0.12, 0.0, 0.1), (0.09, -0.01, 0.2), (0.055, -0.01, 0.23), 0.034, 0.02, 9))
    up = loop([(0.075 * math.cos(a), 0.035 + 0.03 * math.sin(a), 0.21) for a in np.linspace(0, 2 * PI, 14, endpoint=False)], 0.013)
    jaw1 = TB([(-0.08, 0.02, 0.2), (-0.05, 0.05, 0.255), (0, 0.055, 0.28), (0.05, 0.05, 0.255), (0.08, 0.02, 0.2)], [0.02] * 5)
    jaw2 = TB([(-0.075, -0.04, 0.19), (-0.045, -0.075, 0.24), (0, -0.085, 0.262), (0.045, -0.075, 0.24), (0.075, -0.04, 0.19)], [0.02] * 5)
    th = [tooth((x, 0.045, 0.28 - abs(x) * 0.8), (0, -1, 0.25), 0.045 - abs(x) * 0.2, 0.007) for x in np.linspace(-0.055, 0.055, 8)] + [tooth((x, -0.075, 0.262 - abs(x) * 0.8), (0, 1, 0.25), 0.045 - abs(x) * 0.2, 0.007) for x in np.linspace(-0.05, 0.05, 7)]
    th_ = E((0, -0.01, 0.12), (0.075, 0.045, 0.1))
    return J(0.003, B(0.015, sl, jaw1, jaw2, pad(0.12, 0.04, 0.09)), Z(th_, "#8a3a44"), *th)


@mouth("Gulper Gape", "Loose balloon of a mouth, all skin and hunger.", "slime", "#2a2630", "eel gulper deepsea huge", size=0.6, cut=None)
def _(s):
    p = SO([(0.14, 0.05), (0.08, 0.12), (-0.08, 0.12), (-0.14, 0.05), (-0.13, -0.12), (-0.05, -0.21), (0.05, -0.21), (0.13, -0.12)], 4)
    rim = loop([(x, y, 0.1) for x, y in p], 0.014)
    bag = V(clip_plane(B(0.02, E((0, -0.045, 0.06), (0.15, 0.17, 0.12)), pad(0.09, 0.05)), (0, 0, 0.1), (0, 0, -1)), 0.004, E((0, -0.045, 0.12), (0.128, 0.15, 0.1)))
    t = [tooth((x, y, 0.105), (-x, -y - 0.045, 0.6), 0.03, 0.0055) for x, y in p[::2]]
    return J(0.0, (B(0.012, bag, rim), [(E((0, -0.045, 0.12), (0.131, 0.153, 0.103)), "#6a2438")]), *t)


@mouth("Snail Radula", "Rasping ribbon of tiny teeth rolls out of a soft mouth.", "slime", "#a08a6a", "snail slug tongue", size=0.4, cut=None)
def _(s):
    m, p = lips(0.075, 0.06, 0.024, 0.04)
    path = bezier((0, 0.0, 0.01), (0, 0.02, 0.12), (0, -0.07, 0.17), (0, -0.14, 0.1), n=13)
    rb = U(*[E(q, (0.036, 0.012, 0.018), (aim(T(v3(path[min(i + 1, 12)]) - v3(path[max(i - 1, 0)])))[0], 0, 0)) for i, q in enumerate(path)])
    t = []
    for i in range(3, 12):
        d = v3(path[i + 1]) - v3(path[i - 1])
        n = v3((0, -d[2], d[1])) / -np.linalg.norm(d)
        n = n if n[2] > 0 or n[1] > 0 else -n
        for x in (-0.022, 0, 0.022):
            q = v3(path[i]) + v3((x, 0, 0)) + n * 0.009
            t.append(K(T(q), T(q + n * 0.013 - d * 0.15), 0.0058, 0.0042))
    tn = [E((sg * 0.075, 0.07, 0.05), (0.018, 0.016, 0.03)) for sg in (-1, 1)]
    return J(0.003, (B(0.008, m, *tn), p), Z(rb, "#d86a72"), Z(U(*t), TOOTH))


@mouth("Alien Inner Mouth", "A second set of fangs rides a ribbed throat arm.", "obsidian", "#2a2c30", "alien inner jaws space", size=0.55, cut=None)
def _(s):
    m, p = lips(0.1, 0.075, 0.024, 0.06, throat="#141418")
    arm = displace(TB([(0, 0, -0.01), (0, 0.0, 0.17)], [0.032, 0.03]), 0.004, ridge_pattern((0, 0, 1), 0.02, 2))
    hd = V(BX((0, 0, 0.2), (0.042, 0.036, 0.045), round_r=0.012), 0.003, E((0, -0.002, 0.25), (0.033, 0.019, 0.04)))
    t2 = [tooth((x, sg * 0.022, 0.24), (0, -sg, 0.15), 0.022, 0.0055, SILVER) for x in np.linspace(-0.025, 0.025, 5) for sg in (-1, 1)]
    return J(0.002, (m, p), *teeth(0.095, 0.07, 0.036, 6, 0.036, 0.009, seed=s, color=SILVER), Z(U(arm), "#5a4a50"), hd, *t2)


@mouth("Hinged Ventriloquist Jaw", "Painted wooden dummy mouth with a drop-down chin.", "bone", "#d8a878", "dummy puppet doll wood toy", size=0.4)
def _(s):
    f = BX((0, 0.0, 0.0), (0.105, 0.09, 0.034), round_r=0.016)
    gap = BX((0, -0.012, 0.045), (0.056, 0.018, 0.03))
    seam = M(BX((0.062, -0.05, 0.034), (0.0035, 0.05, 0.012)))
    lip = U(TB([(-0.05, 0.016, 0.036), (-0.02, 0.026, 0.044), (0, 0.02, 0.046), (0.02, 0.026, 0.044), (0.05, 0.016, 0.036)], [0.01, 0.013, 0.012, 0.013, 0.01]), TB([(-0.045, -0.04, 0.036), (0, -0.046, 0.046), (0.045, -0.04, 0.036)], [0.01, 0.014, 0.01]))
    ck = [Z(E((x, 0.03, 0.03), (0.022, 0.022, 0.008)), "#e88a7a") for x in (-0.078, 0.078)]
    tt = U(*[BX((x, 0.004, 0.022), (0.0098, 0.011, 0.012), round_r=0.002) for x in np.linspace(-0.043, 0.043, 5)])
    return J(0.0, cut(cut(f, 0.002, gap, "#1a0f0c"), 0.001, seam, "#5a3a22"), Z(lip, "#c0282a"), *ck, Z(tt, WHITE), M(S((0.062, 0.004, 0.034), 0.0095)))


@mouth("Nutcracker Mouth", "Lever-jawed toy soldier grin under a curled moustache.", "bone", "#e0b088", "nutcracker toy soldier winter", size=0.45)
def _(s):
    f = BX((0, 0, 0), (0.095, 0.095, 0.036), round_r=0.014)
    b = BX((0, -0.022, 0.034), (0.052, 0.026, 0.014), round_r=0.003)
    gr = [BX((x, -0.022, 0.05), (0.0025, 0.024, 0.006)) for x in np.linspace(-0.034, 0.034, 5)] + [BX((0, -0.022, 0.05), (0.052, 0.0025, 0.006))]
    mu = M(TB([(0.0, 0.028, 0.045), (0.04, 0.03, 0.055), (0.085, 0.016, 0.05), (0.11, 0.04, 0.045), (0.095, 0.058, 0.045)], [0.016, 0.018, 0.013, 0.009, 0.006]))
    be = B(0.004, *[TB([(x, -0.058, 0.03), (x * 1.05, -0.1, 0.05), (x * 0.9, -0.14 + abs(x) * 0.5, 0.036)], [0.014, 0.015, 0.008]) for x in np.linspace(-0.06, 0.06, 6)])
    return J(0.0, f, cut(Z(b, WHITE), 0.001, U(*gr), "#3a3a3a", 0.0008), Z(mu, "#2a201c"), Z(be, "#f0ece4"))


@mouth("Coin Slot Mouth", "Brass slot that swallows treasure and never gives change.", "metal", "#b08a3a", "coin machine arcade gold", size=0.4)
def _(s):
    p = V(U(BX((0, 0, 0.0), (0.1, 0.075, 0.034), round_r=0.012), BX((0, 0.01, 0.03), (0.062, 0.02, 0.018), round_r=0.008)), 0.002, BX((0, 0.01, 0.06), (0.045, 0.006, 0.05)))
    c = V(TR(disc((0, 0, 0), 0.036, 0.0045, 0.001), (0.008, 0.01, 0.075), (PI / 2, 0, 0.0)), 0.001, TR(TO((0, 0, 0.005), 0.026, 0.0025), (0.008, 0.01, 0.075), (PI / 2, 0, 0)))
    rv = rivets([(x, y, 0.034) for x in (-0.08, 0.08) for y in (-0.055, 0.055)], 0.01)
    tray = V(BX((0, -0.052, 0.035), (0.04, 0.014, 0.018), round_r=0.005), 0.001, BX((0, -0.046, 0.055), (0.032, 0.008, 0.02)))
    return J(0.0, p, Z(c, "#f0c83a"), Z(U(rv, tray), "#6a5020"))


@mouth("Furnace Mouth", "Cast-iron stove door with a fire roaring inside.", "metal", "#3a3a3e", "furnace stove fire iron", size=0.45)
def _(s):
    f = BX((0, 0, 0), (0.125, 0.105, 0.036), round_r=0.012)
    op = U(BX((0, -0.01, 0.05), (0.088, 0.05, 0.05), round_r=0.014))
    br = [C((x, -0.068, 0.034), (x, 0.045, 0.034), 0.0085) for x in np.linspace(-0.066, 0.066, 5)]
    fl = [flame((x, -0.045, 0.012), 0.0 + h, 0.018) for x, h in ((0, 0.01),)]
    fire = U(*[TB([(x, -0.052, 0.014), (x + 0.004, -0.02, 0.022), (x - 0.004, -0.045 + h, 0.018)], [0.016, 0.013, 0.005]) for x, h in ((-0.065, 0.055), (-0.035, 0.085), (0.0, 0.065), (0.032, 0.09), (0.062, 0.05))])
    hg = U(M(C((0.112, 0.05, 0.035), (0.112, 0.08, 0.035), 0.012, 0.002)), BX((0, 0.075, 0.036), (0.06, 0.01, 0.01), round_r=0.004), rivets([(x, -0.085, 0.036) for x in np.linspace(-0.1, 0.1, 6)], 0.009))
    return J(0.0, cut(f, 0.002, op, "#c83a10", 0.003), Z(fire, "#ffb02a"), U(*br, hg))


@mouth("Letterbox Mouth", "Front-door mail slot with a letter half swallowed.", "metal", "#c8a03a", "letter mail door funny", size=0.4)
def _(s):
    p = V(BX((0, 0, 0), (0.125, 0.058, 0.026), round_r=0.01), 0.002, BX((0, 0, 0.03), (0.092, 0.024, 0.04), round_r=0.004))
    fl = TR(BX((0, 0, 0), (0.09, 0.026, 0.0065), round_r=0.003), (0, 0.026, 0.05), (-1.1, 0, 0))
    lt = TR(BX((0, 0, 0), (0.06, 0.0055, 0.06), round_r=0.001), (0.008, -0.008, 0.06), (0.15, 0, 0.0))
    sl = TR(disc((0, 0, 0), 0.013, 0.005), (0.008, -0.022, 0.072), (PI / 2 + 0.15, 0, 0))
    return J(0.0, (p, [(BX((0, 0, 0.01), (0.093, 0.025, 0.03)), "#1a1614")]), fl, Z(lt, PAPER), Z(sl, RED), Z(rivets([(x, 0, 0.026) for x in (-0.108, 0.108)], 0.0085), "#6a5020"))


@mouth("Harmonica Mouth", "Chrome mouth organ grips a row of square reeds.", "metal", "#c0c6cc", "harmonica music instrument", size=0.45)
def _(s):
    b = U(BX((0, 0.021, 0.035), (0.13, 0.014, 0.036), round_r=0.01), BX((0, -0.021, 0.035), (0.13, 0.014, 0.036), round_r=0.01))
    c = BX((0, 0, 0.034), (0.128, 0.012, 0.038), round_r=0.002)
    h = U(*[BX((x, 0, 0.075), (0.0075, 0.0075, 0.03)) for x in np.linspace(-0.105, 0.105, 10)])
    lp = [TB([(-0.15, 0, 0.0), (-0.08, sg * 0.055, 0.03), (0.08, sg * 0.055, 0.03), (0.15, 0, 0.0)], [0.013, 0.021, 0.021, 0.013]) for sg in (-1, 1)]
    return J(0.0, b, cut(Z(c, "#7a2a20"), 0.001, h, "#120c0a"), Z(B(0.012, *lp, E((0, 0, 0), (0.15, 0.07, 0.025))), "#a8685a"))


@mouth("Piano Key Teeth", "Grinning keyboard with sharps and naturals.", "flesh", "#5a2a4a", "piano music teeth funny", size=0.45)
def _(s):
    q = lambda x: 3.0 * x * x - 0.02  # noqa: E731
    lp = [TB([(x, q(x) + sg * 0.052 * math.cos(x * 9), 0.034) for x in np.linspace(-0.155, 0.155, 13)], [0.012] + [0.019] * 11 + [0.012]) for sg in (1, -1)]
    w, k = [], []
    xs = np.linspace(-0.119, 0.119, 10)
    for i, x in enumerate(xs):
        h = 0.045 * math.cos(x * 9)
        a = math.atan(6 * x)
        w.append(BX((x, q(x), 0.028), (0.0118, h, 0.014), (0, 0, a), 0.003))
        if i < 9 and i % 7 not in (2, 6):
            xm = (x + xs[i + 1]) / 2
            hm = 0.045 * math.cos(xm * 9)
            k.append(BX((xm - 0.0 * a, q(xm) + hm * 0.45, 0.04), (0.007, hm * 0.55, 0.011), (0, 0, math.atan(6 * xm)), 0.002))
    return J(0.0, B(0.01, *lp, E((0, 0, 0), (0.17, 0.09, 0.024))), Z(U(*w), "#f8f4ea"), Z(U(*k), INK))


@mouth("Gramophone Needle Jaw", "Spinning record mouth played by its own needle.", "obsidian", "#18161a", "record vinyl music", size=0.4)
def _(s):
    d = displace(disc((0, 0, 0.02), 0.13, 0.013, 0.003), 0.0016, lambda P: np.sin(np.hypot(P[:, 0], P[:, 1]) * 900), mask=lambda P: (np.hypot(P[:, 0], P[:, 1]) > 0.055).astype(np.float32))
    lb = disc((0, 0, 0.03), 0.045, 0.006)
    ar = U(TB([(0.12, 0.11, 0.0), (0.12, 0.11, 0.07), (0.1, 0.04, 0.075), (0.065, 0.0, 0.05)], [0.017, 0.013, 0.01, 0.011]), K((0.065, 0, 0.05), (0.06, -0.004, 0.034), 0.009, 0.005))
    tt = [tooth((x, y, 0.034), (-x, -y, 0.4), 0.018, 0.0065) for x, y, _ in RG(10, 0.036)]
    return J(0.0, d, cut(Z(lb, "#c8302c"), 0.001, S((0, 0, 0.045), 0.024), "#2a0a0c"), Z(ar, GOLD), *tt, pad(0.08, 0.02))


@mouth("Vampire Kiss", "Full red lips parted over two long fangs.", "flesh", "#d8c4b8", "vampire lips kiss fangs", size=0.35)
def _(s):
    up = B(0.012, M(E((0.03, 0.026, 0.036), (0.042, 0.02, 0.022), (0, 0, -0.25))), M(TB([(0.05, 0.02, 0.032), (0.095, 0.0, 0.014)], [0.014, 0.006])))
    lo = B(0.014, E((0, -0.036, 0.036), (0.058, 0.022, 0.026)), M(TB([(0.05, -0.028, 0.03), (0.095, 0.0, 0.014)], [0.014, 0.006])))
    h = E((0, -0.004, 0.026), (0.058, 0.015, 0.014))
    fg = [tooth((x, 0.012, 0.036), (0, -1, 0.05), 0.036, 0.0085, WHITE) for x in (-0.026, 0.026)]
    dr = TB([(0.028, -0.024, 0.052), (0.034, -0.06, 0.055), (0.035, -0.082, 0.044)], [0.0045, 0.0055, 0.008])
    return J(0.0, E((0, 0, 0), (0.115, 0.075, 0.026)), Z(B(0.003, up, lo), "#b01a2c"), Z(h, "#2a0a10"), *fg, Z(dr, "#8a0a14"))


@mouth("Braced Teeth", "Crooked grin wired up with steel braces.", "flesh", "#c08a70", "braces teeth funny school", size=0.4)
def _(s):
    m, p = lips(0.13, 0.055, 0.02, 0.045)
    rng = np.random.default_rng(s)
    t, br = [], []
    for sg in (1, -1):
        w = []
        for x in np.linspace(-0.095, 0.095, 8):
            h = 0.024 * math.cos(x * 9) + 0.004
            b = BX((x, sg * h * 0.95, 0.036), (0.0105, h, 0.011), (0, 0, rng.uniform(-0.16, 0.16)), 0.004)
            t.append(b)
            w.append((x, sg * h * 0.95, 0.05))
            br.append(BX((x, sg * h * 0.95, 0.049), (0.006, 0.006, 0.005), round_r=0.0015))
        br.append(TB(w, [0.0042] * 8))
    return J(0.0, (m, p), Z(U(*t), WHITE), Z(U(*br), "#a8b4c0"))


@mouth("Gold Tooth Smirk", "Lopsided rogue's smile with one gleaming tooth.", "flesh", "#a87458", "smirk gold rogue pirate", surf="skin", size=0.4)
def _(s):
    q = lambda x: 0.55 * x + 2.4 * x * x - 0.02  # noqa: E731
    xs = np.linspace(-0.125, 0.14, 11)
    lp = [TB([(x, q(x) + sg * 0.03 * math.sin(PI * (i + 0.3) / 10.6), 0.034) for i, x in enumerate(xs)], [0.01] + [0.016] * 9 + [0.01]) for sg in (1, -1)]
    tt = [BX((x, q(x), 0.028), (0.0108, 0.02 * math.sin(PI * (x + 0.135) / 0.29) + 0.005, 0.012), (0, 0, 0.5), 0.003) for x in np.linspace(-0.08, 0.115, 9)]
    sc = TB([(0.09, 0.13, 0.02), (0.1, 0.06, 0.036), (0.085, -0.02, 0.04), (0.09, -0.07, 0.022)], [0.005, 0.007, 0.007, 0.005])
    return J(0.0, B(0.01, E((0, 0, 0), (0.16, 0.1, 0.028)), *lp), Z(U(*tt[:5], *tt[6:]), TOOTH), Z(tt[5], "#f0b820"), Z(sc, "#c89a88"))


@mouth("Bubblegum Mouth", "Puckered lips blowing an enormous pink bubble.", "flesh", "#b88a72", "gum bubble candy funny", size=0.45, cut=None)
def _(s):
    lp = B(0.008, TO((0, 0, 0.035), 0.036, 0.02), pad(0.08, 0.035, 0.07))
    bu = S((0, 0.006, 0.145), 0.098)
    return J(0.0, lp, (B(0.01, bu, C((0, 0, 0.02), (0, 0, 0.07), 0.02)), [(grow(bu, 0.003), "#f47ab0"), (C((0, 0, 0.02), (0, 0, 0.07), 0.024), "#f47ab0"), (E((-0.04, 0.055, 0.21), (0.018, 0.028, 0.03), (0, 0, 0.6)), "#ffd0e4")]))


@mouth("Pipe Smoker", "Clenched teeth around a carved pipe with a smoke curl.", "flesh", "#b08a6a", "pipe smoke old sailor", size=0.45, cut=None)
def _(s):
    m, p = lips(0.08, 0.03, 0.018, 0.035)
    st = BZ((0.02, 0.0, 0.03), (0.03, -0.01, 0.12), (0.04, -0.07, 0.14), (0.045, -0.075, 0.2), 0.0095, 0.015, 9)
    bo = V(TR(lathe([(0, -0.03), (0.026, -0.03), (0.036, 0.0), (0.033, 0.05), (0, 0.05)]), (0.045, -0.055, 0.215), (-PI / 2, 0, 0)), 0.002, C((0.045, -0.02, 0.215), (0.045, 0.03, 0.215), 0.023))
    sm = TB([(0.045, 0.01, 0.215), (0.06, 0.05, 0.22), (0.035, 0.09, 0.23), (0.065, 0.13, 0.225), (0.05, 0.165, 0.22)], [0.012, 0.018, 0.022, 0.018, 0.008])
    tt = [BX((x, 0, 0.034), (0.0088, 0.017, 0.01), round_r=0.003) for x in np.linspace(-0.055, 0.055, 6)]
    return J(0.0, (m, p), Z(U(*tt), TOOTH), Z(st, INK), Z(bo, "#7a4224"), Z(S((0.045, -0.008, 0.215), 0.02), "#ff7a2a"), Z(sm, "#d0d0d4"))


@mouth("Stone Gargoyle Spout", "Carved lips around a drain that spits green water.", "bone", "#8a8c88", "gargoyle stone fountain gothic", surf="stone", amp=0.3, size=0.5, cut=None)
def _(s):
    b = B(0.012, BX((0, 0, 0.0), (0.095, 0.085, 0.035), round_r=0.012), TO((0, -0.005, 0.045), 0.052, 0.024), M(TB([(0.04, 0.05, 0.05), (0.085, 0.07, 0.045), (0.1, 0.04, 0.03)], [0.018, 0.015, 0.009])))
    h = C((0, -0.005, 0.0), (0, -0.005, 0.12), 0.036)
    w = BZ((0, -0.005, 0.03), (0, 0.0, 0.13), (0, -0.08, 0.16), (0, -0.24, 0.13), 0.028, 0.02, 11)
    sp = [S((x, y, z), 0.013) for x, y, z in ((0.03, -0.25, 0.15), (-0.028, -0.24, 0.125), (0.01, -0.275, 0.12))]
    return J(0.0, cut(b, 0.003, h, "#1c221c"), Z(B(0.006, w, *sp), "#5ac08a"))


@mouth("Moss Maw", "Old log mouth with fungus lips and splinter teeth.", "bone", "#5a4330", "wood log moss forest", surf="bark", size=0.45)
def _(s):
    m, p = lips(0.12, 0.065, 0.03, 0.055, throat="#1c130c")
    sp = teeth(0.112, 0.062, 0.036, 6, 0.042, 0.009, seed=s, jitter=0.4, color="#c8a878")
    mo = [Z(E((x, y, 0.045), (r, r * 0.6, 0.017)), "#6a9a3a") for x, y, r in ((-0.08, 0.075, 0.035), (0.03, 0.095, 0.045), (0.1, 0.045, 0.028))]
    fu = [Z(clip_plane(E((x, y, 0.05), (0.034, 0.03, 0.013)), (0, 0, 0.047), (0, 0, 1)), "#e09a4a") for x, y in ((-0.11, -0.055), (-0.07, -0.09))]
    return J(0.002, (m, p), *sp, *mo, *fu)


@mouth("Spiral Maw", "Teeth corkscrew inward down an endless gullet.", "flesh", "#8a3a4a", "worm spiral horror dune", size=0.45)
def _(s):
    rm = B(0.012, pad(0.14, 0.05), TO((0, 0, 0.045), 0.11, 0.028))
    h = lathe([(0.0, -0.02), (0.02, -0.02), (0.1, 0.05), (0.1, 0.12), (0, 0.12)])
    t = [tooth((r * math.cos(a), r * math.sin(a), 0.058 - (0.105 - r) * 0.7), (-math.cos(a) + 0.5 * math.sin(a), -math.sin(a) - 0.5 * math.cos(a), 0.45), 0.014 + r * 0.24, 0.0055 + r * 0.045) for r, a in ((0.105 - 0.08 * i / 33, i * 0.56) for i in range(34))]
    return J(0.001, cut(rm, 0.004, h, "#4a1020", 0.003), *t)


@mouth("Hydra Tongues", "Three snake-headed tongues writhe out together.", "flesh", "#5a6a4a", "hydra snake tongues three", size=0.5, cut=None)
def _(s):
    m, p = lips(0.12, 0.07, 0.024, 0.055)
    out = []
    for dx, dy, c in ((-0.13, 0.03, 1), (0.0, -0.09, 1), (0.14, 0.04, 1)):
        q = bezier((dx * 0.25, dy * 0.2, 0.0), (dx * 0.2, dy * 0.2 + 0.05, 0.12), (dx * 1.1, dy * 1.1 - 0.05, 0.14), (dx, dy, 0.24), n=11)
        h = v3(q[-1])
        d = v3(q[-1]) - v3(q[-2])
        hd = MV(J(0.0, B(0.008, E((0, 0, 0.014), (0.024, 0.017, 0.03)), E((0, 0, 0.0), (0.017, 0.015, 0.02))), Z(M(S((0.017, 0.009, 0.016), 0.0068)), "#f8e03a"), Z(M(TB([(0.0, -0.002, 0.04), (0.003, -0.002, 0.056), (0.01, -0.002, 0.066)], [0.005, 0.0045, 0.004])), "#2a0a10")), T(h), aim(T(d)))
        out.append(J(0.004, Z(TB(q, TP(0.024, 0.0155, 11)), "#c84a5a"), (hd[0], [(grow(hd[0], 0.0015), "#c84a5a")] + hd[1])))
    return J(0.0, (m, p), *teeth(0.112, 0.066, 0.036, 6, 0.028, 0.008, seed=s, bottom=False), *out)


@mouth("Sawtooth Zigzag", "Two steel bear-trap plates that lock like a zip.", "metal", "#6a6e76", "trap steel robot zigzag", size=0.45)
def _(s):
    z = [(x, 0.02 * (1 if i % 2 else -1)) for i, x in enumerate(np.linspace(-0.13, 0.13, 13))]
    up = flat([(-0.145, 0.075), *[(x, y + 0.008) for x, y in z], (0.145, 0.075)], 0.03, 0.013, 0.002)
    lo = flat([(-0.145, -0.075), *[(x, y - 0.008) for x, y in z], (0.145, -0.075)], 0.03, 0.013, 0.002)
    fr = U(M(C((0.145, -0.07, 0.03), (0.145, 0.07, 0.03), 0.02, 0.004)), rivets([(x, y, 0.044) for x in np.linspace(-0.1, 0.1, 5) for y in (-0.06, 0.06)], 0.009))
    return J(0.0, up, Z(lo, "#8a5a3a"), Z(fr, IRON), Z(BX((0, 0, 0), (0.14, 0.07, 0.022), round_r=0.005), "#141416"))


@mouth("Caterpillar Muzzle", "Chubby face of stubby feelers and munching side jaws.", "flesh", "#8ac04a", "caterpillar bug cute", size=0.35)
def _(s):
    b = B(0.014, pad(0.095, 0.045), M(E((0.034, 0.0, 0.04), (0.04, 0.046, 0.034))))
    jw = [Z(TB([(sg * 0.036, -0.032, 0.05), (sg * 0.036, -0.05, 0.075), (sg * 0.008, -0.05, 0.088)], [0.0175, 0.015, 0.008]), "#6a3a1a") for sg in (-1, 1)]
    fe = [K((sg * x, y, 0.045), (sg * x * 1.35, y - 0.025, 0.095), 0.0115, 0.008) for sg in (-1, 1) for x, y in ((0.06, -0.03), (0.075, 0.0))]
    lf = Z(flat(SO([(0.0, -0.06), (0.05, -0.075), (0.085, -0.125), (0.02, -0.13), (0.012, -0.108), (-0.01, -0.118), (-0.035, -0.09)], 3), 0.082, 0.0065, 0.003), "#3a8a3a")
    ck = [Z(E((sg * 0.065, 0.028, 0.05), (0.017, 0.015, 0.012)), "#f0a08a") for sg in (-1, 1)]
    return J(0.0, B(0.004, b, *fe), *jw, lf, *ck)


@mouth("Fang Curtain", "Needle fangs so long they never fit inside.", "slime", "#2c3038", "viperfish deepsea fangs", size=0.45, cut=None)
def _(s):
    m, p = lips(0.12, 0.055, 0.022, 0.05, throat="#4a0f1c")
    t = [tooth((x, 0.055 * math.cos(x * 9), 0.036), (x * 1.2, -1, 0.42), L, 0.0085, "#e8f0f0", 0.12) for x, L in ((-0.095, 0.09), (-0.06, 0.15), (-0.025, 0.11), (0.02, 0.17), (0.06, 0.12), (0.095, 0.1))]
    t += [tooth((x, -0.055 * math.cos(x * 9), 0.036), (x * 1.2, 1, 0.5), L, 0.008, "#e8f0f0", 0.12) for x, L in ((-0.078, 0.13), (-0.04, 0.09), (0.0, 0.14), (0.04, 0.1), (0.08, 0.12))]
    return J(0.002, (m, p), *t)


@mouth("Goatee Grin", "Sly pointed smile over a waxed devil beard.", "flesh", "#b0483a", "devil beard goatee", size=0.45, cut=None)
def _(s):
    q = lambda x: 4.2 * x * x - 0.01  # noqa: E731
    xs = np.linspace(-0.115, 0.115, 11)
    h = TB([(x, q(x), 0.03) for x in xs], [0.006] + [0.014] * 9 + [0.006])
    lp = [TB([(x, q(x) + sg * 0.02 * math.cos(x * 12.5), 0.036) for x in xs], [0.008] + [0.012] * 9 + [0.008]) for sg in (-1, 1)]
    tt = [tooth((x, q(x) + 0.014, 0.034), (0, -1, 0.1), 0.017, 0.0065, WHITE) for x in np.linspace(-0.075, 0.075, 9)]
    be = B(0.006, E((0, -0.066, 0.03), (0.036, 0.026, 0.022)), TB([(0, -0.07, 0.036), (0, -0.13, 0.06), (0.0, -0.19, 0.075), (0.02, -0.235, 0.11)], [0.034, 0.025, 0.014, 0.006]))
    mu = M(TB([(0.006, 0.042, 0.04), (0.05, 0.05, 0.042), (0.1, 0.07, 0.03), (0.125, 0.1, 0.03)], [0.011, 0.012, 0.008, 0.005]))
    return J(0.0, B(0.008, E((0, 0, 0), (0.125, 0.09, 0.026)), *lp), Z(h, "#2a0a0c"), *tt, Z(U(be, mu), "#1c1416"))


@mouth("Whirlpool Mouth", "Water spins down a drain where the throat should be.", "slime", "#2a7a9a", "water whirlpool sea", size=0.45)
def _(s):
    b = lathe([(0, -0.03), (0.15, -0.03), (0.15, 0.02), (0.13, 0.045), (0.09, 0.03), (0.04, -0.005), (0.028, -0.02), (0, -0.02)])
    sw = [TB([(r * math.cos(a), r * math.sin(a), 0.05 - 0.55 * (0.13 - r) * (1 if r > 0.05 else 1.1)) for r, a in ((0.132 - 0.1 * t, ph + 4.4 * t) for t in np.linspace(0, 1, 18))], TP(0.0135, 0.0065, 18)) for ph in (0, PI / 2, PI, 3 * PI / 2)]
    sp = [S((x, y, 0.045 + 0.006 * (i % 2)), 0.0095) for i, (x, y, _) in enumerate(RG(9, 0.138))]
    return J(0.0, b, Z(U(*sw[::2], *sp), "#d8f0f4"), Z(U(*sw[1::2]), "#4ab0c8"), Z(disc((0, 0, -0.012), 0.032, 0.01), "#0a1c2a"))


@mouth("Trumpet Lips", "Brass horn bell bursting straight from the face.", "metal", "#d0a040", "trumpet horn music brass", size=0.5, cut=None)
def _(s):
    b = vessel([(0.03, -0.02), (0.027, 0.05), (0.03, 0.12), (0.045, 0.18), (0.08, 0.225), (0.115, 0.24)], 0.011)
    va = U(*[U(C((x, 0.03, 0.05 + 0.0), (x, 0.085, 0.05), 0.0135, 0.002), C((x, 0.08, 0.05), (x, 0.105, 0.05), 0.0065), disc((x, 0.108, 0.05), 0.0, 0.0) if False else S((x, 0.106, 0.05), 0.0105)) for x in (-0.034, 0, 0.034)])
    pi = TB([(-0.05, 0.02, 0.05), (-0.06, -0.04, 0.05), (0, -0.062, 0.05), (0.06, -0.04, 0.05), (0.05, 0.02, 0.05)], [0.01] * 5)
    return J(0.0, b, U(pi, C((-0.05, 0.032, 0.05), (0.05, 0.032, 0.05), 0.013, 0.002), TO((0, 0, 0.238), 0.113, 0.0075)), Z(va, "#e8e0c8"), Z(B(0.008, pad(0.075, 0.03), TO((0, 0, 0.02), 0.045, 0.018)), "#b0705a"))


@mouth("Baby Pacifier", "Pastel dummy plugged into two chubby lips.", "slime", "#8ac8e8", "baby pacifier cute funny", size=0.4, cut=None)
def _(s):
    sh = V(domed(SO([(0.09, 0.03), (0.04, 0.05), (0, 0.036), (-0.04, 0.05), (-0.09, 0.03), (-0.09, -0.03), (-0.04, -0.05), (0, -0.036), (0.04, -0.05), (0.09, -0.03)], 4), 0.011, -1.5, 0.05), 0.002, M(S((0.055, 0, 0.055), 0.013)))
    r = TR(TO((0, 0, 0), 0.036, 0.0085), (0, -0.034, 0.088), (0.35, 0, 0))
    return J(0.0, sh, Z(E((0, 0, 0.066), (0.022, 0.022, 0.018)), "#f8d04a"), Z(r, "#f08ab0"), Z(B(0.012, pad(0.1, 0.035, 0.08), TO((0, 0, 0.02), 0.05, 0.022)), "#d8a088"))


@mouth("Broken Porcelain Mouth", "Cracked doll lips with a missing shard.", "bone", "#f0e8e0", "doll porcelain creepy crack", size=0.35)
def _(s):
    b = E((0, 0, 0), (0.115, 0.1, 0.05))
    h = flat([(0.03, -0.012), (0.075, 0.005), (0.09, -0.04), (0.055, -0.07), (0.028, -0.045)], 0.05, 0.036, 0.001)
    ck = [TB([(a, b_, 0.05 - (a * a + b_ * b_) * 2.4), (c, d, 0.05 - (c * c + d * d) * 2.4)], [0.0035, 0.003]) for a, b_, c, d in ((0.03, -0.045, 0.0, -0.075), (0.0, -0.075, 0.008, -0.09), (0.075, 0.005, 0.07, 0.045), (0.07, 0.045, 0.092, 0.055), (0.03, -0.012, 0.018, 0.0), (0.028, 0.052, 0.07, 0.045))]
    lp = B(0.008, M(E((0.015, 0.012, 0.048), (0.02, 0.0105, 0.011), (0, 0, -0.35))), E((0, -0.009, 0.049), (0.024, 0.011, 0.012)))
    ck2 = [Z(E((x, 0.034, 0.037), (0.024, 0.02, 0.011)), "#f0b0ac") for x in (-0.07,)]
    return J(0.0, cut(cut(b, 0.001, h, "#1a1210", 0.002), 0.001, U(*ck), "#4a3a34", 0.001), Z(lp, "#c8283a"), *ck2)


# ================================================================== NOSES


@nose("Carrot Nose", "Wrinkled orange snowman carrot with a leafy stub.", "flesh", "#e87a1e", "carrot snowman winter", size=0.4, cut=None)
def _(s):
    p = bezier((0, 0, -0.01), (0, 0.005, 0.12), (0, 0.0, 0.2), (0.01, -0.02, 0.31), n=12)
    c = TB(p, TP(0.046, 0.009, 12))
    return J(0.0, B(0.003, c, rings_on(p, TP(0.044, 0.007, 12), (1, 3, 4, 6, 8), 0.0055)), Z(pad(0.055, 0.02), "#f4f8fa"))


@nose("Toucan Knob", "Bulbous casque sitting on a hooked nose bridge.", "bone", "#e0b040", "hornbill bird casque", size=0.4)
def _(s):
    b = B(0.014, E((0, -0.02, 0.05), (0.034, 0.055, 0.08)), TB([(0, -0.02, 0.1), (0, -0.05, 0.15), (0, -0.09, 0.15)], [0.032, 0.022, 0.009]), pad(0.055, 0.035, 0.075))
    k = B(0.01, E((0, 0.05, 0.055), (0.036, 0.034, 0.06)), TB([(0, 0.05, 0.1), (0, 0.075, 0.135)], [0.028, 0.012]))
    st = [(BX((0, y, 0.06), (0.05, 0.005, 0.1)), "#8a2a1a") for y in (0.036, 0.052, 0.068)]
    return J(0.003, b, tint(Z(k, "#c8401e"), *st))


@nose("Tapir Trunk", "Short bendy proboscis with a soft square tip.", "flesh", "#4a4442", "tapir trunk short", surf="skin", size=0.35, cut=None)
def _(s):
    p = bezier((0, 0.02, -0.01), (0, 0.045, 0.09), (0, 0.0, 0.15), (0, -0.07, 0.14), n=9)
    b = B(0.01, TB(p, TP(0.056, 0.032, 9)), rings_on(p, TP(0.055, 0.032, 9), (2, 3, 4, 5, 6), 0.0065), BX((0, -0.075, 0.14), (0.034, 0.016, 0.026), round_r=0.012))
    return cut(b, 0.002, M(E((0.014, -0.094, 0.138), (0.0085, 0.012, 0.013))), "#1c1414")


@nose("Handlebar Moustache Nose", "Round pink nose above a waxed, curling moustache.", "flesh", "#e8a090", "moustache gentleman funny", size=0.4)
def _(s):
    n = B(0.012, E((0, 0.015, 0.045), (0.036, 0.034, 0.038)), M(E((0.032, 0.002, 0.03), (0.02, 0.018, 0.022))), pad(0.055, 0.03))
    m = M(displace(TB([(0.004, -0.036, 0.04), (0.05, -0.05, 0.05), (0.1, -0.045, 0.045), (0.145, -0.01, 0.036), (0.145, 0.035, 0.034), (0.112, 0.042, 0.036), (0.108, 0.015, 0.038)], [0.017, 0.026, 0.02, 0.013, 0.0095, 0.0078, 0.006]), 0.0022, lambda P: np.sin((P[:, 1] - 0.6 * np.abs(P[:, 0])) * 420)))
    return J(0.0, cut(n, 0.002, M(E((0.02, -0.018, 0.052), (0.0085, 0.007, 0.012))), "#6a2a28"), Z(m, "#5a3018"))


@nose("Rhino Double Horn Nose", "Broad snout carrying one tall horn and one small.", "flesh", "#7a7672", "rhino horn beast", surf="skin", size=0.5)
def _(s):
    b = B(0.02, E((0, 0, 0.0), (0.085, 0.1, 0.06)), M(E((0.045, -0.045, 0.03), (0.03, 0.03, 0.03))))
    h = J(0.0, BZ((0, -0.01, 0.03), (0, -0.02, 0.14), (0, 0.02, 0.22), (0, 0.075, 0.28), 0.044, 0.009, 9), BZ((0, 0.07, 0.03), (0, 0.075, 0.08), (0, 0.09, 0.11), (0, 0.115, 0.135), 0.03, 0.008, 7))
    return J(0.008, cut(b, 0.003, M(E((0.055, -0.065, 0.045), (0.014, 0.011, 0.016))), "#2a2222"), Z(h[0], "#d8ccb0"))


@nose("Hooded Seal Balloon", "One nostril blows a scarlet balloon to impress.", "slime", "#8a929a", "seal balloon inflatable sea", size=0.45, cut=None)
def _(s):
    b = B(0.016, pad(0.085, 0.05, 0.075), M(E((0.034, -0.02, 0.045), (0.042, 0.036, 0.034))), E((0, 0.02, 0.05), (0.03, 0.028, 0.026)))
    sp = [(S((x, y, 0.055), r), "#4a5058") for x, y, r in ((0.05, 0.03, 0.016), (-0.055, 0.015, 0.014), (-0.02, 0.055, 0.012), (0.062, -0.01, 0.01))]
    bl = B(0.012, C((0.018, 0.008, 0.06), (0.03, 0.02, 0.095), 0.012), E((0.05, 0.035, 0.165), (0.075, 0.07, 0.08)))
    wh = [K((sg * x, -0.035, 0.07), (sg * (x + 0.075), -0.055 - 0.012 * i, 0.075), 0.0052, 0.0044) for sg in (-1, 1) for i, x in enumerate((0.04, 0.032, 0.05))]
    return J(0.0, cut(tint(b, *sp), 0.002, E((-0.018, 0.008, 0.077), (0.0085, 0.007, 0.012)), "#1c1818"), Z(bl, "#d8202a"), Z(E((0.022, 0.07, 0.215), (0.013, 0.01, 0.014)), "#f8a0a0"), Z(U(*wh), "#e8e8ea"))


@nose("Narwhal Lance", "Long spiral ivory tusk thrust from the nose.", "bone", "#e8dfc8", "narwhal tusk spiral sea", size=0.8, res=210)
def _(s):
    c = K((0, 0, 0), (0, 0, 0.62), 0.032, 0.01)
    f = [TB(helix(0.026, 0.006, 0.02, 0.6, 7, 70, ph), TP(0.012, 0.006, 70)) for ph in (0, PI)]
    return J(0.0, U(c, *f), Z(B(0.014, pad(0.075, 0.045), TO((0, 0, 0.025), 0.034, 0.016)), "#7a8a98"))


@nose("Weevil Rostrum", "Curved beetle snout with elbowed feelers.", "chitin", "#5a2a1c", "weevil beetle insect", size=0.45, cut=None)
def _(s):
    p = bezier((0, 0.0, -0.01), (0, 0.05, 0.12), (0, 0.0, 0.24), (0, -0.12, 0.27), n=12)
    an = M(TB([(0.015, 0.02, 0.15), (0.08, 0.05, 0.16), (0.12, 0.0, 0.21)], [0.008, 0.007, 0.007]))
    cl = M(E((0.127, -0.012, 0.218), (0.013, 0.024, 0.014)))
    return J(0.002, B(0.006, TB(p, TP(0.044, 0.018, 12)), pad(0.065, 0.035), S((0, -0.12, 0.27), 0.023), an, cl))


@nose("Mosquito Drill", "Bundle of striped needles in a parted sheath.", "chitin", "#3a3034", "mosquito needle blood", size=0.5, cut=None)
def _(s):
    nd = [K((x, y, 0.0), (x * 0.6, y * 0.6, 0.4 - 0.02 * i), 0.0095, 0.006) for i, (x, y, _) in enumerate(RG(4, 0.011))]
    sh = [BZ((sg * 0.016, 0, 0.02), (sg * 0.03, 0, 0.15), (sg * 0.09, -0.02, 0.2), (sg * 0.05, -0.05, 0.3), 0.017, 0.007, 9) for sg in (-1, 1)]
    drop = K((0, -0.005, 0.4), (0, -0.03, 0.4), 0.007, 0.014)
    return J(0.0, B(0.006, *sh, pad(0.05, 0.035), S((0, 0, 0.03), 0.036)), tint(Z(U(*nd), "#e0d0c0"), *[(BX((0, 0, z), (0.05, 0.05, 0.018)), "#3a2a2a") for z in (0.1, 0.18, 0.26)]), Z(drop, "#b0141e"))


@nose("Bulldog Button", "Squashed nose buried in deep velvet wrinkles.", "flesh", "#b88a5a", "bulldog pug dog cute", surf="fur", size=0.35)
def _(s):
    w = [TB([(-0.085 + 0.008 * i, -0.02 + 0.03 * i, 0.02), (-0.03, 0.03 + 0.027 * i, 0.05 - 0.006 * i), (0, 0.02 + 0.027 * i, 0.056 - 0.006 * i), (0.03, 0.03 + 0.027 * i, 0.05 - 0.006 * i), (0.085 - 0.008 * i, -0.02 + 0.03 * i, 0.02)], [0.014, 0.017, 0.016, 0.017, 0.014]) for i in range(3)]
    n = B(0.008, M(E((0.018, -0.008, 0.055), (0.024, 0.02, 0.018))), E((0, 0.0, 0.055), (0.024, 0.016, 0.018)))
    return J(0.001, B(0.006, pad(0.1, 0.035, 0.09), M(E((0.036, -0.045, 0.02), (0.045, 0.036, 0.035))), *w), cut(Z(n, INK), 0.002, M(E((0.02, -0.012, 0.074), (0.008, 0.0075, 0.012))), "#050405", 0.0005))


@nose("Koala Spoon", "Large smooth oval of black leather.", "flesh", "#8a8f96", "koala cute bear", surf="fur", size=0.35)
def _(s):
    n = B(0.01, E((0, 0.01, 0.045), (0.036, 0.06, 0.035)), E((0, -0.032, 0.05), (0.042, 0.022, 0.026)))
    return J(0.001, B(0.01, pad(0.09, 0.04, 0.095), M(E((0.034, -0.05, 0.02), (0.038, 0.028, 0.03)))), cut(Z(n, "#1a181c"), 0.002, M(E((0.022, -0.036, 0.07), (0.0095, 0.007, 0.012))), "#050506", 0.0005))


@nose("Camel Snoot", "Soft split upper lip with slanted closing nostrils.", "flesh", "#c8a06a", "camel desert muzzle", surf="fur", size=0.4, cut=None)
def _(s):
    b = B(0.02, E((0, 0.015, 0.03), (0.06, 0.06, 0.06)), M(E((0.028, -0.045, 0.055), (0.034, 0.045, 0.042))))
    sl = M(TB([(0.01, -0.005, 0.1), (0.024, 0.008, 0.098), (0.04, 0.008, 0.088)], [0.004, 0.0058, 0.004]))
    return cut(V(b, 0.004, BX((0, -0.06, 0.1), (0.003, 0.05, 0.03))), 0.002, sl, "#3a2418")


@nose("Mandrill Flares", "Scarlet nose bridge between ridged blue cheeks.", "flesh", "#4a5a9a", "mandrill monkey colour", size=0.45)
def _(s):
    ck = [M(TB([(0.03 + 0.014 * i, 0.085, 0.03), (0.036 + 0.017 * i, 0.0, 0.05 - 0.004 * i), (0.03 + 0.014 * i, -0.055, 0.045)], [0.007, 0.0105, 0.007])) for i in range(4)]
    br = B(0.012, TB([(0, 0.11, 0.025), (0, 0.02, 0.055), (0, -0.055, 0.075)], [0.013, 0.018, 0.022]), M(E((0.026, -0.07, 0.066), (0.024, 0.02, 0.022))))
    return J(0.002, tint(B(0.006, pad(0.1, 0.035, 0.12), *ck)), cut(Z(br, "#d82a22"), 0.002, M(E((0.027, -0.08, 0.084), (0.011, 0.008, 0.01))), "#3a0a0a", 0.001))


@nose("Snub Bat Buttons", "Two tubular nostrils pointing in opposite directions.", "flesh", "#b8785a", "bat tube nostril", surf="skin", size=0.3)
def _(s):
    t = M(TB([(0.01, 0, 0.02), (0.035, 0.0, 0.06), (0.075, 0.005, 0.085)], [0.034, 0.026, 0.026]))
    h = M(C((0.055, 0.003, 0.075), (0.1, 0.007, 0.1), 0.016))
    return cut(B(0.012, pad(0.07, 0.04), t, M(TR(TO((0, 0, 0), 0.0225, 0.0075), (0.078, 0.005, 0.087), aim((1, 0.05, 0.55))))), 0.002, h, "#3a1614")


@nose("Snot Dripper", "Red raw nose with a long green drip.", "flesh", "#d88a78", "snot sick gross funny", surf="skin", size=0.35, cut=None)
def _(s):
    b = B(0.014, TB([(0, 0.07, 0.01), (0, 0.02, 0.05), (0, -0.02, 0.07)], [0.018, 0.024, 0.032]), M(E((0.03, -0.028, 0.045), (0.022, 0.022, 0.026))), pad(0.06, 0.03, 0.08))
    ho = M(E((0.02, -0.05, 0.052), (0.0105, 0.012, 0.012)))
    dr = B(0.004, TB([(0.02, -0.042, 0.056), (0.022, -0.09, 0.066), (0.02, -0.14, 0.056)], [0.0095, 0.008, 0.017]), S((0.02, -0.15, 0.055), 0.02), TB([(-0.02, -0.044, 0.056), (-0.021, -0.078, 0.064)], [0.009, 0.013]))
    a, p = cut(b, 0.002, ho, "#4a1a18")
    return J(0.0, (a, [(S((0, -0.03, 0.09), 0.04), "#e0503e")] + p), Z(dr, "#9ad03a"))


@nose("Bull Ring Snout", "Wet bovine muzzle pierced by a heavy brass ring.", "flesh", "#4a342a", "bull ring cow", surf="skin", size=0.4, cut=None)
def _(s):
    b = B(0.02, E((0, 0, 0.02), (0.085, 0.055, 0.05)), M(E((0.045, 0.0, 0.05), (0.036, 0.034, 0.024))))
    h = M(E((0.046, 0.0, 0.078), (0.013, 0.019, 0.018), (0, 0, -0.5)))
    r = TR(TO((0, 0, 0), 0.046, 0.0095), (0, -0.055, 0.076), (PI / 2 - 1.25, 0, 0))
    return J(0.0, cut((b, [(E((0, 0, 0.075), (0.1, 0.055, 0.03)), "#2a1c1c")]), 0.003, h, "#0f0808"), Z(r, GOLD))


@nose("Septum Bone", "Flat warrior nose with a sharpened bone through it.", "flesh", "#8a5a42", "bone piercing warrior tribal", surf="skin", size=0.35)
def _(s):
    b = B(0.016, TB([(0, 0.075, 0.015), (0, 0.01, 0.05)], [0.02, 0.026]), E((0, -0.02, 0.055), (0.028, 0.024, 0.026)), M(E((0.038, -0.022, 0.036), (0.026, 0.022, 0.024))), pad(0.08, 0.03))
    bo = U(TB([(-0.115, -0.03, 0.05), (0, -0.036, 0.06), (0.115, -0.03, 0.05)], [0.0065, 0.0125, 0.0065]), M(TO((0.075, -0.0325, 0.054), 0.012, 0.0045, (0, PI / 2, 0))))
    return J(0.0, b, Z(bo, "#ece2c8"))


@nose("Broken Boxer Nose", "Bent three times and patched with tape.", "flesh", "#c08a70", "boxer broken plaster fight", surf="skin", size=0.35)
def _(s):
    b = B(0.012, TB([(0.0, 0.085, 0.012), (0.016, 0.045, 0.045), (-0.014, 0.01, 0.055), (0.006, -0.03, 0.062)], [0.018, 0.023, 0.024, 0.027]), E((0.036, -0.036, 0.036), (0.022, 0.02, 0.024)), E((-0.026, -0.036, 0.036), (0.024, 0.02, 0.024)), pad(0.065, 0.03, 0.08))
    tp = TB([(-0.055, 0.035, 0.018), (-0.02, 0.03, 0.06), (0.005, 0.028, 0.078), (0.03, 0.03, 0.055), (0.06, 0.038, 0.016)], [0.013] * 5)
    a, p = cut(b, 0.002, U(E((0.028, -0.052, 0.045), (0.01, 0.0085, 0.01)), E((-0.018, -0.052, 0.045), (0.009, 0.0085, 0.01))), "#4a1f1c")
    return J(0.0, (a, p), cut(Z(tp, "#f0e4d0"), 0.001, U(*[S((x, 0.03, 0.09), 0.003) for x in (-0.004, 0.012)]), "#b8a890"))


@nose("Potion Bulb Nose", "Round glass flask bubbling with purple brew.", "glow", "#c8e0e4", "potion alchemy glass", size=0.35, cut=None)
def _(s):
    f = B(0.012, S((0, 0, 0.06), 0.055), C((0, 0.04, 0.075), (0, 0.095, 0.1), 0.02, 0.003))
    lip = TR(TO((0, 0, 0), 0.021, 0.0065), (0, 0.095, 0.1), aim((0, 0.91, 0.41)))
    liq = halfspace((0, 0.012, 0.0), (0, -1, 0), (-0.06, -0.06, 0.0), (0.06, 0.02, 0.13))
    bu = [S(q, r) for q, r in (((0.02, 0.02, 0.112), 0.008), ((-0.018, 0.03, 0.105), 0.006), ((0.0, 0.106, 0.107), 0.013), ((0.012, 0.122, 0.114), 0.009))]
    return J(0.0, (f, [(liq, "#8a3ac8")]), Z(U(*bu), "#c88af0"), lip, Z(pad(0.055, 0.025), BRASS))


@nose("Doorknocker Nose", "Bronze lion ring you could knock with.", "metal", "#8a6a3a", "door knocker bronze ring", size=0.45, cut=None)
def _(s):
    pl = B(0.006, disc((0, 0.01, 0.0), 0.085, 0.024, 0.01), TO((0, 0.01, 0.02), 0.072, 0.009))
    kn = B(0.008, E((0, 0.025, 0.035), (0.034, 0.03, 0.035)), M(E((0.02, 0.01, 0.06), (0.018, 0.014, 0.014))))
    r = TB([(0.068 * math.sin(a), -0.045 - 0.072 * math.cos(a) + 0.02, 0.058 - 0.016 * (1 + math.cos(a)) * 0.6) for a in np.linspace(-2.5, 2.5, 17)], [0.01 + 0.007 * math.cos(a) ** 2 for a in np.linspace(-1.5, 1.5, 17)])
    return J(0.0, pl, kn, Z(r, "#c89a48"), M(C((0.03, 0.03, 0.055), (0.05, 0.03, 0.05), 0.011, 0.002)))


@nose("Faucet Nose", "Leaky chrome tap with a red valve wheel.", "metal", "#b8c0c8", "tap faucet water funny", size=0.4, cut=None)
def _(s):
    b = B(0.006, C((0, 0, -0.01), (0, 0, 0.03), 0.042, 0.006), TB([(0, 0, 0.0), (0, 0.0, 0.085), (0, -0.015, 0.12), (0, -0.05, 0.13), (0, -0.075, 0.125)], [0.024, 0.024, 0.023, 0.021, 0.021]), TR(TO((0, 0, 0), 0.021, 0.006), (0, -0.078, 0.124), (PI / 2, 0, 0)), C((0, 0.0, 0.07), (0, 0.055, 0.07), 0.0125, 0.002))
    wh = TR(U(TO((0, 0, 0), 0.036, 0.0085), *[C((0, 0, 0), (x, y, 0), 0.0065) for x, y, _ in RG(4, 0.036)], S((0, 0, 0), 0.012)), (0, 0.058, 0.07), (PI / 2, 0, 0))
    dr = K((0, -0.13, 0.124), (0, -0.108, 0.124), 0.0135, 0.004)
    st = K((0, -0.075, 0.124), (0, -0.118, 0.124), 0.009, 0.0045)
    return J(0.0, b, Z(wh, RED), Z(B(0.004, dr, st), "#4ab0f0"))


@nose("Plug Socket Snout", "Two-pin electrical snout with a scorch mark.", "metal", "#d8d4c8", "electric plug robot", size=0.35)
def _(s):
    p = V(BX((0, 0, 0), (0.075, 0.075, 0.03), round_r=0.012), 0.002, disc((0, 0, 0.034), 0.054, 0.014))
    h = M(disc((0.021, 0, 0.02), 0.011, 0.03))
    sc = [E((0.05, 0.05, 0.03), (0.035, 0.024, 0.012), (0, 0, 0.7))]
    bo = TB([(0.02, 0.0, 0.03), (0.034, 0.018, 0.05), (0.022, 0.028, 0.06), (0.044, 0.048, 0.07), (0.036, 0.055, 0.08)], [0.006, 0.0065, 0.006, 0.0055, 0.0045])
    a, q = cut(p, 0.001, h, "#0c0c0e")
    return J(0.0, (a, [(sc[0], "#4a4038")] + q), Z(bo, "#ffe84a"), Z(rivets([(0, y, 0.026) for y in (-0.036, 0.036)], 0.0075), STEEL))


@nose("Anglerfish Nose Lamp", "Bent stalk dangling a lightbulb before the face.", "metal", "#4a4e56", "bulb lamp light idea", size=0.5, cut=None)
def _(s):
    p = bezier((0, 0, 0), (0, 0.13, 0.08), (0, 0.13, 0.24), (0, 0.03, 0.25), n=12)
    b = K((0, -0.055, 0.25), (0, -0.01, 0.25), 0.04, 0.017)
    sk = U(C((0, -0.005, 0.25), (0, 0.032, 0.25), 0.02, 0.003), *[TO((0, y, 0.25), 0.02, 0.0045, (PI / 2, 0, 0)) for y in (0.004, 0.014, 0.024)])
    return J(0.0, U(TB(p, [0.0115] * 12), pad(0.045, 0.028)), Z(sk, BRASS), Z(b, "#fff2a0"))


@nose("Pinwheel Nose", "Paper windmill that spins when the monster sneezes.", "flesh", "#e84a5a", "pinwheel toy wind cute", size=0.35)
def _(s):
    bl = [[], []]
    for i in range(6):
        a = i * PI / 3
        q = B(0.003, E((0.055, 0.014, 0.06), (0.045, 0.024, 0.0095), (0.55, 0, 0.35)))
        bl[i % 2].append(TR(q, rot=(0, 0, a)))
    return J(0.0, Z(U(*bl[0]), "#f0c83a"), Z(U(*bl[1]), "#3a9ad8"), U(C((0, 0, 0), (0, 0, 0.066), 0.012), pad(0.045, 0.028), S((0, 0, 0.074), 0.019)))


@nose("Star Sticker Nose", "Shiny five-point star, first prize for smelling.", "metal", "#f0b820", "star gold cute award", size=0.3)
def _(s):
    st = warp(flat(star(5, 0.09, 0.042), 0.034, 0.02, 0.008), lambda P: np.stack([P[:, 0], P[:, 1], P[:, 2] + 1.6 * (P[:, 0] ** 2 + P[:, 1] ** 2)], 1), 0.02)
    ri = [TB([(0, 0, 0.056), (x * 0.9, y * 0.9, 0.044)], [0.01, 0.005]) for x, y in star(5, 0.08, 0.036)[::2]]
    return J(0.0, B(0.004, st, *ri), pad(0.05, 0.03))


@nose("Heart Nose", "Plush pink heart that blushes and squeaks.", "slime", "#f06a90", "heart cute love plush", size=0.3)
def _(s):
    h = B(0.012, M(E((0.022, 0.016, 0.045), (0.034, 0.03, 0.03), (0, 0, 0.7))), K((0, 0.005, 0.045), (0, -0.045, 0.036), 0.03, 0.011))
    return J(0.002, tint(h, (E((-0.026, 0.03, 0.074), (0.012, 0.008, 0.012), (0, 0, 0.6)), "#ffd0de")), Z(pad(0.05, 0.03), "#f8e0d8"))


@nose("Strawberry Nose", "Seeded berry with a leafy collar and a blossom.", "slime", "#d8202a", "strawberry fruit food cute", size=0.3, cut=None)
def _(s):
    b = B(0.012, S((0, 0, 0.045), 0.05), S((0, -0.006, 0.1), 0.024))
    sd = []
    for d in fib(34, -0.1):
        c = v3((0, 0, 0.05))
        q = v3((d[0] * 0.049, d[1] * 0.049, 0.05 + d[2] * 0.0) ) if d[2] < 0.55 else None
        if q is not None:
            z = 0.045 + d[2] * 0.055
            r = math.sqrt(max(0.05 ** 2 - (z - 0.045) ** 2, 0.0004)) + 0.0012
            n = math.hypot(d[0], d[1])
            sd.append(E((d[0] / n * r, d[1] / n * r, z), (0.0042, 0.0042, 0.0065)))
    lf = [TR(E((0.05, 0, 0.0), (0.036, 0.016, 0.0085), (0, 0.35, 0)), (0, 0, 0.018), (0, 0, a)) for a in np.linspace(0, 2 * PI, 8)[:-1]]
    return J(0.0, b, Z(U(*sd), "#f8e07a"), Z(B(0.006, *lf, pad(0.045, 0.028)), GREEN))


@nose("Acorn Nose", "Autumn acorn in a scaly cup with an oak leaf.", "bone", "#b07a3a", "acorn autumn forest oak", size=0.35, cut=None)
def _(s):
    n = B(0.006, E((0, 0, 0.075), (0.042, 0.042, 0.055)), K((0, 0, 0.12), (0, 0, 0.145), 0.012, 0.0055))
    c = displace(clip_plane(E((0, 0, 0.045), (0.056, 0.056, 0.05)), (0, 0, 0.055), (0, 0, -1), 0.006), 0.0035, cell_pattern(0.014, s, 0.4))
    lf = flat(SO([(0, 0), (0.028, 0.03), (0.016, 0.045), (0.04, 0.07), (0.02, 0.085), (0.03, 0.115), (0, 0.14), (-0.03, 0.115), (-0.02, 0.085), (-0.04, 0.07), (-0.016, 0.045), (-0.028, 0.03)], 2), 0, 0.007, 0.003)
    return J(0.0, n, Z(U(c, pad(0.045, 0.03)), "#6a4a2a"), Z(TR(lf, (0.03, 0.03, 0.02), (0.35, -0.3, -0.7)), "#c8602a"))


@nose("Crystal Cluster Nose", "Amethyst points grow where the nostrils were.", "glow", "#a06ae0", "crystal amethyst gem", size=0.35)
def _(s):
    cr = []
    for x, y, L, r in ((0, 0.005, 0.15, 0.022), (0.032, -0.012, 0.1, 0.017), (-0.032, -0.008, 0.115, 0.018), (0.012, 0.036, 0.09, 0.015), (-0.02, 0.036, 0.075, 0.013), (0.005, -0.036, 0.08, 0.015), (0.05, 0.022, 0.06, 0.012), (-0.052, 0.02, 0.055, 0.012)):
        hx = [(r * math.cos(a), r * math.sin(a)) for a in np.linspace(0, 2 * PI, 7)[:-1]]
        q = U(flat(hx, L * 0.36, L * 0.4, 0.001), *[V(K((0, 0, L * 0.7), (0, 0, L * 0.98), r * 0.86, 0.004), 0.001)])
        cr.append(TR(q, (x, y, 0.0), (-y * 9, x * 9, x * 20)))
    return J(0.0, U(*cr), Z(pad(0.075, 0.035), "#5a5660"))


@nose("Trilobite Shield Nose", "Fossil headshield with a segmented bridge.", "chitin", "#7a6a52", "fossil trilobite ancient shield", surf="chitin", size=0.4)
def _(s):
    sh = V(domed(SO([(0, 0.06), (0.07, 0.045), (0.1, -0.01), (0.105, -0.07), (0.075, -0.03), (0.0, -0.035), (-0.075, -0.03), (-0.105, -0.07), (-0.1, -0.01), (-0.07, 0.045)], 3), 0.018, 2.5, 0.042), 0.001)
    gl = B(0.008, E((0, 0.02, 0.05), (0.03, 0.036, 0.022)), *[E((0, -0.02 - 0.017 * i, 0.044 - 0.004 * i), (0.032 - 0.004 * i, 0.0095, 0.018)) for i in range(4)])
    ey = [Z(E((x, 0.02, 0.05), (0.011, 0.018, 0.013), (0, 0, x * 5)), INK) for x in (-0.055, 0.055)]
    return J(0.002, B(0.005, sh, gl, pad(0.07, 0.035, 0.06)), *ey)


@nose("Bellows Nose", "Leather bellows that wheeze sparks from a brass tip.", "flesh", "#6a3a22", "bellows forge steampunk", size=0.45, cut=None)
def _(s):
    fo = displace(E((0, 0, 0.075), (0.06, 0.05, 0.085)), 0.009, ridge_pattern((0, 0, 1), 0.034, 1.4))
    bd = [BX((0, y, 0.075), (0.056, 0.008, 0.085), round_r=0.006) for y in (-0.056, 0.056)]
    tp = K((0, 0, 0.15), (0, 0, 0.24), 0.026, 0.0125)
    sp = [K((0, 0, 0.24), (x, y, 0.29), 0.007, 0.0048) for x, y in ((0.02, 0.01), (-0.02, 0.012), (0.0, -0.022))]
    return J(0.0, U(fo, pad(0.06, 0.028)), Z(U(*bd), "#a8783a"), Z(U(tp, TO((0, 0, 0.16), 0.026, 0.0065)), BRASS), Z(U(*sp), FIRE))


@nose("Skeleton Key Nose", "Ornate old key turned halfway into the face.", "metal", "#8a7a5a", "key lock old dungeon", size=0.45, cut=None)
def _(s):
    k = U(C((0, 0, -0.01), (0, 0, 0.15), 0.0125, 0.002), TO((0, 0, 0.045), 0.013, 0.007), TO((0, 0, 0.13), 0.013, 0.007), *[TR(TO((0, 0, 0), 0.026, 0.0085), (x, y, z), (PI / 2, 0, 0)) for x, y, z in ((0, 0, 0.215), (0.03, 0, 0.175), (-0.03, 0, 0.175))])
    esc = V(flat(SO([(0, 0.065), (0.036, 0.04), (0.026, 0.0), (0.036, -0.045), (0, -0.07), (-0.036, -0.045), (-0.026, 0.0), (-0.036, 0.04)], 4), 0.008, 0.013, 0.004), 0.001)
    return J(0.0, k, Z(U(esc, pad(0.045, 0.025)), "#5a4a34"), Z(rivets([(0, y, 0.02) for y in (-0.052, 0.05)], 0.0075), GOLD))


@nose("Snake Pit Nose", "Heat-sensing pits above a flicking forked tongue.", "scales", "#8a7a3a", "viper snake pit", surf="fine_scales", size=0.35, cut=None)
def _(s):
    b = B(0.016, E((0, 0, 0.02), (0.062, 0.05, 0.055)), E((0, 0.02, 0.05), (0.042, 0.03, 0.03)))
    h = U(M(E((0.03, 0.016, 0.076), (0.013, 0.0105, 0.016))), M(S((0.012, -0.008, 0.08), 0.0065)))
    tg = U(TB([(0, -0.036, 0.05), (0, -0.045, 0.11), (0, -0.04, 0.15)], [0.0085, 0.0075, 0.0065]), M(TB([(0, -0.04, 0.148), (0.014, -0.03, 0.18), (0.03, -0.034, 0.2)], [0.0065, 0.0055, 0.0045])))
    return J(0.0, cut(b, 0.003, h, "#1c1408"), Z(tg, "#1c141c"))


@nose("Porcupine Puff Nose", "Tiny round nose lost in a burst of whiskers.", "flesh", "#a89078", "whiskers mouse cute rat", surf="fur", size=0.45, cut=None)
def _(s):
    w = [BZ((sg * 0.03, 0.006 - 0.012 * i, 0.03), (sg * 0.09, 0.02 - 0.024 * i, 0.07), (sg * 0.15, 0.035 - 0.034 * i, 0.06), (sg * 0.2, 0.03 - 0.045 * i, 0.03), 0.006, 0.0045, 8) for sg in (-1, 1) for i in range(4)]
    return J(0.0, B(0.012, pad(0.06, 0.035), M(E((0.024, -0.012, 0.035), (0.03, 0.026, 0.026)))), Z(U(*w), "#f0ece4"), Z(E((0, 0.014, 0.062), (0.019, 0.015, 0.014)), "#e86a7a"), Z(U(*[BX((x, -0.045, 0.04), (0.0085, 0.017, 0.006), round_r=0.003) for x in (-0.009, 0.009)]), WHITE))


@nose("Mask Beak Nose", "Long stitched plague beak with herb vents.", "flesh", "#4a3a2a", "plague doctor beak leather", size=0.55, cut=None)
def _(s):
    p = bezier((0, 0.01, -0.01), (0, 0.04, 0.16), (0, 0.0, 0.3), (0, -0.13, 0.38), n=12)
    b = TB(p, TP(0.064, 0.012, 12))
    st = U(*[E((0, y + 0.0, z), (0.011, 0.004, 0.0045)) for y, z in ()]) if False else None
    sm = [TB([(sg * (0.063 - 0.0042 * i), p[i][1], p[i][2]), (sg * (0.058 - 0.0042 * i), p[i][1], p[i][2] + 0.013)], [0.0055, 0.0055]) for sg in (-1, 1) for i in range(1, 10)]
    v = M(U(*[E((0.036 - 0.004 * j, p[4 + j][1] - 0.03, p[4 + j][2]), (0.016, 0.0065, 0.0065)) for j in range(3)]))
    return J(0.0, cut(b, 0.002, v, "#0f0a08"), Z(U(*sm), "#d8c8a0"), Z(U(TO((0, 0.008, 0.012), 0.066, 0.011), rivets([(x, y + 0.008, 0.024) for x, y, _ in RG(8, 0.066)], 0.0075)), BRASS))


@nose("Coral Tube Nose", "Cluster of reef tubes with tiny feathery worms.", "bone", "#e07a6a", "coral reef worm sea", surf="warty", size=0.35)
def _(s):
    tb_, wm = [pad(0.065, 0.035)], []
    hs = []
    for i, (x, y, L, r) in enumerate(((0, 0, 0.1, 0.021), (0.04, 0.01, 0.075, 0.018), (-0.036, 0.018, 0.085, 0.0185), (0.012, 0.042, 0.06, 0.016), (-0.012, -0.036, 0.065, 0.0165), (0.034, -0.032, 0.05, 0.014))):
        e = (x * 1.5, y * 1.5, L)
        tb_.append(TB([(x * 0.7, y * 0.7, 0), e], [r * 0.85, r]))
        hs.append(S(T(v3(e) + v3((x * 0.3, y * 0.3, r * 0.75))), r * 0.75))
        if i < 4:
            wm.append(Z(U(*[TB([e, (e[0] + a * 0.6, e[1] + b * 0.6, L + 0.026), (e[0] + a * 1.4, e[1] + b * 1.4, L + 0.04)], [0.0052, 0.0048, 0.0042]) for a, b, _ in RG(6, r * 0.95)]), "#f8d84a" if i % 2 else "#6ad0e8"))
    return J(0.0, cut(B(0.005, *tb_), 0.002, U(*hs), "#5a1f24"), *wm)
