"""v0.5 catalog, part k: 34 bodies (the last four are creatures of myth)."""
from forms2 import *  # noqa: F401,F403
from forms2 import B, PI, math, np


def bip(neck_=(0, 0, 0.46), arm=(0.3, 0, 0.28), leg=(0.16, 0, -0.4), tail=(0, 0.24, -0.26), wing=(0.17, 0.2, 0.22), spine=(0, 0.26, 0.05), chest=(0, -0.26, 0.08), collar=(0, 0, 0.42)):
    return biped_sockets(neck=neck_, arm=arm, leg=leg, tail=tail, wing=wing, spine=spine, chest=chest, collar=collar)


def quad(neck_=(0, -0.55, 0.2), front=(0.2, -0.32, -0.12), hind=(0.2, 0.34, -0.12), tail=(0, 0.6, 0.06), wing=(0.17, -0.12, 0.2), spine=(0, 0.05, 0.27), chest=(0, -0.55, -0.02), collar=(0, -0.48, 0.18), rot=0.6):
    return quad_sockets(neck=neck_, front=front, hind=hind, tail=tail, wing=wing, spine=spine, chest=chest, collar=collar, neck_rot=rot)


def trunk(shoulder=0.26, chest_=0.2, belly=0.18, hip=0.17, k=0.05):
    """Plain two-legged torso."""
    return B(k, E((0, 0, 0.18), (shoulder, chest_, 0.2)), E((0, -0.01, -0.06), (belly, belly * 0.85, 0.2)), E((0, 0, -0.3), (hip + 0.05, hip, 0.13)), C((0, 0, 0.3), (0, 0, 0.46), 0.11, 0.03), M(S((shoulder + 0.03, 0, 0.27), 0.095)), M(S((0.16, 0, -0.38), 0.105)))


def horse_(k=1.0, h=0.0):
    """Plain four-legged barrel with shoulders and haunches."""
    return B(0.06, E((0, 0, 0.04), (0.2 * k, 0.42, 0.21 * k)), E((0, -0.32, 0.04), (0.19 * k, 0.2, 0.22 * k)), E((0, 0.34, 0.06), (0.2 * k, 0.22, 0.21 * k)), M(S((0.17 * k, -0.32, -0.1), 0.105)), M(S((0.17 * k, 0.34, -0.1), 0.115)), TB([(0, -0.38, 0.08), (0, -0.55, 0.2 + h)], [0.16, 0.12]), S((0, 0.55, 0.06), 0.075))


@bodyp("Elephant Bulk", "Vast wrinkled barrel on pillar joints.", "flesh", "#8a8a90", "elephant heavy giant wrinkled", surf="skin", size=1.6, amp=1.3, sock=quad(neck_=(0, -0.58, 0.22), front=(0.24, -0.34, -0.2), hind=(0.24, 0.36, -0.2), wing=(0.24, -0.1, 0.24), spine=(0, 0.02, 0.36), tail=(0, 0.6, 0.12)))
def _(s):
    b = B(0.08, E((0, 0, 0.04), (0.32, 0.5, 0.32)), E((0, -0.34, 0.08), (0.27, 0.24, 0.29)), E((0, 0.36, 0.08), (0.28, 0.22, 0.28)), M(S((0.22, -0.34, -0.16), 0.15)), M(S((0.22, 0.36, -0.16), 0.155)), TB([(0, -0.4, 0.12), (0, -0.6, 0.22)], [0.2, 0.15]))
    w = U(*[TB([sx(b, y, 0.16, 0.0), sx(b, y + 0.03, 0.0, 0.0), sx(b, y - 0.02, -0.14, 0.0)], [0.007] * 3) for y in np.linspace(-0.2, 0.22, 7)])
    return cut(b, 0.012, M(w), "#5a5a60")


@bodyp("Giraffe Slope Body", "High shoulders sliding down to low hips.", "flesh", "#e8c078", "giraffe tall savanna pattern", size=1.4, sock=quad(neck_=(0, -0.48, 0.42), front=(0.15, -0.3, -0.12), hind=(0.16, 0.34, -0.16), spine=(0, 0.02, 0.29), tail=(0, 0.52, 0.02), chest=(0, -0.5, 0.05), collar=(0, -0.45, 0.36), rot=0.25))
def _(s):
    b = B(0.06, E((0, 0, 0.04), (0.18, 0.42, 0.19), (-0.22, 0, 0)), E((0, -0.3, 0.13), (0.17, 0.19, 0.24)), E((0, 0.34, 0.0), (0.18, 0.18, 0.18)), M(S((0.13, -0.3, -0.08), 0.1)), M(S((0.15, 0.34, -0.11), 0.105)), TB([(0, -0.34, 0.24), (0, -0.48, 0.42)], [0.15, 0.1]), S((0, 0.49, 0.03), 0.06))
    n = cell_pattern(0.135, 5, 0.7)
    return tint(displace(b, 0.004, n), (Shape(lambda P: (0.12 - n(P)) * 0.03, v3((-0.35, -0.7, -0.12)), v3((0.35, 0.6, 0.6))), "#9a5226"))


@bodyp("Zebra Barrel", "Compact striped body with a bristling mane line.", "flesh", "#f4f0ea", "zebra stripe savanna horse", size=1.3, sock=quad())
def _(s):
    b = horse_(0.95)
    st = (Shape(lambda P: (np.sin(P[:, 1] * 46 + 5.5 * np.abs(P[:, 2]) * np.sign(P[:, 1] + 0.05) + 1.2 * np.sin(P[:, 2] * 9)) * -0.02) + 0.003, v3((-0.4, -0.75, -0.3)), v3((0.4, 0.7, 0.4))), "#1c1a1e")
    mn = Z(TB([fz for fz in (tz(b, 0, y, 0.0) for y in np.linspace(-0.55, -0.15, 8))], [0.035] * 8), "#1c1a1e")
    return J(0.01, tint(b, st), mn)


@bodyp("Highland Cow Body", "Curtain of long ginger hair to the knees.", "flesh", "#b0602a", "cow highland shaggy farm hair", size=1.4, res=210, sock=quad(front=(0.2, -0.32, -0.14), hind=(0.2, 0.34, -0.14)))
def _(s):
    b = horse_(1.12)
    rng = np.random.default_rng(s)
    h = []
    for y in np.linspace(-0.44, 0.48, 14):
        for z, L in ((0.17, 0.2), (0.06, 0.2), (-0.05, 0.22)):
            p = v3(sx(b, y + rng.uniform(-0.02, 0.02), z))
            h.append(TB([T(p), T(p + v3((0.03, 0.01, -L * 0.5))), T(p + v3((0.0, rng.uniform(-0.03, 0.03), -L)))], [0.034, 0.03, 0.009]))
    return B(0.012, b, M(U(*h)))


@bodyp("Porcupine Body", "Rump and back bristling with banded quills.", "flesh", "#4a3a30", "porcupine quill spiny rodent", size=1.2, res=220, sock=quad(neck_=(0, -0.46, 0.12), front=(0.16, -0.26, -0.12), hind=(0.18, 0.24, -0.12), tail=(0, 0.42, -0.04), spine=(0, -0.12, 0.27), chest=(0, -0.46, -0.05), collar=(0, -0.42, 0.12)))
def _(s):
    b = B(0.06, E((0, 0.08, 0.04), (0.25, 0.34, 0.24)), E((0, -0.26, 0.02), (0.17, 0.2, 0.17)), TB([(0, -0.3, 0.05), (0, -0.46, 0.12)], [0.13, 0.1]), M(S((0.14, -0.26, -0.1), 0.085)), M(S((0.16, 0.24, -0.1), 0.095)))
    q = []
    for d in fib(150, -0.05):
        if d[1] < -0.55:
            continue
        p = v3(ray(b, T(v3((0, 0.05, 0.0)) + v3(d)), T(-v3(d)), 1.0))
        e = v3((d[0], d[1] + 0.75, d[2] * 0.8 + 0.1))
        e = e / np.linalg.norm(e)
        q.append(K(T(p - e * 0.01), T(p + e * (0.2 + 0.08 * max(d[1], 0))), 0.014, 0.005))
    qs = U(*q)
    c = v3((0, 0.05, 0.0))
    bd = (Shape(lambda P: np.sin(np.linalg.norm(P - c, axis=1) * 70) * 0.01, qs.lo, qs.hi), "#2a201a")
    return J(0.0, surface(b, "fur", 1.0, s), tint(Z(qs, "#f0e6d0"), bd))


@bodyp("Pangolin Body", "Overlapping scales like a walking pine cone.", "scales", "#8a6038", "pangolin scales armour anteater", size=1.3, res=230, sock=quad(neck_=(0, -0.52, 0.06), front=(0.16, -0.28, -0.14), hind=(0.18, 0.28, -0.14), tail=(0, 0.52, -0.02), chest=(0, -0.5, -0.08), collar=(0, -0.46, 0.08), rot=0.9))
def _(s):
    b = B(0.06, E((0, 0.03, 0.04), (0.21, 0.42, 0.23)), TB([(0, -0.3, 0.02), (0, -0.52, 0.05)], [0.15, 0.095]), TB([(0, 0.32, 0.02), (0, 0.52, -0.02)], [0.16, 0.12]), M(S((0.14, -0.28, -0.11), 0.09)), M(S((0.16, 0.28, -0.11), 0.1)))
    sc = []
    for j, y in enumerate(np.linspace(-0.46, 0.5, 13)):
        for a in np.linspace(-1.75, 1.75, 9 if j % 2 else 8):
            d = (math.sin(a), 0, math.cos(a))
            p = ray(b, T(v3((0, y, 0.02)) + v3(d)), T(-v3(d)), 1.0)
            n = nrm(b, p)
            sc.append(TR(E((0, 0.034, 0.0), (0.045, 0.06, 0.0125), (0.24, 0, 0)), p, aim(n)))
    un = (E((0, -0.05, -0.22), (0.14, 0.45, 0.09)), "#e0c0a0")
    return tint(U(b, *sc), un)


@bodyp("Flat Stingray Body", "Rippling disc with no neck and a pale belly.", "slime", "#5a6a78", "stingray ray sea flat disc", size=1.4, sock=quad_sockets(neck=(0, -0.42, 0.08), front=(0.34, -0.12, -0.02), hind=(0.2, 0.28, -0.03), tail=(0, 0.42, 0.02), wing=(0.24, 0.0, 0.1), spine=(0, 0.02, 0.17), chest=(0, -0.42, -0.02), collar=(0, -0.36, 0.1), neck_rot=0.9))
def _(s):
    o = SO([(0, -0.46), (0.24, -0.34), (0.58, -0.02), (0.36, 0.22), (0.12, 0.42), (-0.12, 0.42), (-0.36, 0.22), (-0.58, -0.02), (-0.24, -0.34)], 5)
    f = poly2(o)
    d = Shape(lambda P: np.maximum(np.abs(P[:, 2] - 0.05 * np.sin(np.abs(P[:, 0]) * 9 + P[:, 1] * 5) * np.clip(np.abs(P[:, 0]) * 2.5 - 0.2, 0, 1)) - 0.018 - 0.12 * np.clip(-f(P[:, 0], P[:, 1]) * 2.4, 0, 1) ** 1.2, f(P[:, 0], P[:, 1])) * 0.6, v3((-0.6, -0.48, -0.17)), v3((0.6, 0.44, 0.2)))
    b = B(0.03, d, E((0, 0.0, 0.05), (0.18, 0.4, 0.11)), S((0, 0.38, 0.02), 0.075))
    sp = [(S((x, y, 0.13 - 0.2 * x * x), 0.036), "#3a8ad0") for x, y in scatter(3, 26, 0.44, 0.34, 0.1)]
    un = (Shape(lambda P: P[:, 2] + 0.02 - 0.05 * np.sin(np.abs(P[:, 0]) * 9 + P[:, 1] * 5) * np.clip(np.abs(P[:, 0]) * 2.5 - 0.2, 0, 1), v3((-0.62, -0.5, -0.2)), v3((0.62, 0.45, 0.04))), "#eef0ec")
    return cut(tint(b, *sp, un), 0.004, M(U(*[TB([(0.07, -0.2 + 0.05 * i, -0.13), (0.14, -0.19 + 0.05 * i, -0.125)], [0.01, 0.01]) for i in range(5)])), "#a85a5a")


@bodyp("Starfish Body", "Five thick arms ready to become limbs.", "flesh", "#e8783a", "starfish sea star five arms", surf="warty", size=1.2, sock=bip(neck_=(0, 0, 0.5), arm=(0.46, 0, 0.14), leg=(0.27, 0, -0.38), tail=(0, 0.1, -0.12), wing=(0.16, 0.13, 0.12), spine=(0, 0.15, 0.0), chest=(0, -0.17, 0.02), collar=(0, 0, 0.38)))
def _(s):
    a = [(math.sin(t), 0, math.cos(t)) for t in np.arange(5) * 2 * PI / 5]
    b = B(0.06, E((0, 0, 0), (0.2, 0.15, 0.2)), *[TB([(0, 0, 0), T(v3(d) * 0.28), T(v3(d) * 0.48)], [0.16, 0.12, 0.085]) for d in a])
    kn = Z(U(*[S(fy(b, *T(v3(d) * r + v3((d[2], 0, -d[0])) * w))[:3] if False else fy(b, float(d[0] * r + d[2] * w), float(d[2] * r - d[0] * w)), 0.019) for d in a for r, w in ((0.12, 0), (0.2, 0.05), (0.2, -0.05), (0.28, 0), (0.35, 0.036), (0.35, -0.036), (0.42, 0))]), "#f8dca0")
    return J(0.006, b, kn)


@bodyp("Umbrella Octopus Body", "Soft umbrella skirt around a round deep-sea torso.", "slime", "#e88a8a", "octopus deepsea cute soft umbrella", surf="slime", size=1.1, sock=bip(neck_=(0, 0, 0.34), arm=(0.24, -0.04, 0.12), leg=(0.18, -0.04, -0.3), tail=(0, 0.26, -0.24), wing=(0.17, 0.14, 0.18), spine=(0, 0.24, 0.05), chest=(0, -0.25, 0.04), collar=(0, 0, 0.3)))
def _(s):
    b = B(0.05, E((0, 0, 0.1), (0.25, 0.24, 0.23)), S((0, 0, 0.3), 0.1))
    sk = Shape(lambda P: (np.abs(np.hypot(P[:, 0], P[:, 1]) - (0.22 + 0.55 * np.clip(0.06 - P[:, 2], 0, 1) ** 1.3 + 0.028 * np.sin(np.arctan2(P[:, 1], P[:, 0]) * 8) * np.clip(0.05 - P[:, 2], 0, 0.4) * 4)) - 0.018) * 0.7, v3((-0.48, -0.48, -0.36)), v3((0.48, 0.48, 0.06)))
    sk = clip_plane(sk, (0, 0, -0.34), (0, 0, 1), 0.01)
    cr = E((0, 0, -0.14), (0.24, 0.24, 0.2))
    ed = (Shape(lambda P: P[:, 2] + 0.29, v3((-0.5, -0.5, -0.4)), v3((0.5, 0.5, -0.27))), "#ffd0c0")
    return tint(B(0.03, b, sk, cr), ed)


@bodyp("Cobra Hood Body", "Reared serpent trunk with a spread patterned hood.", "scales", "#8a6a34", "cobra snake hood venom", surf="scales", size=1.3, sock=bip(neck_=(0, -0.04, 0.5), arm=(0.27, -0.01, 0.2), leg=(0.17, 0.02, -0.42), tail=(0, 0.28, -0.44), wing=(0.15, 0.08, 0.22), spine=(0, 0.1, 0.22), chest=(0, -0.15, 0.1), collar=(0, -0.03, 0.44)))
def _(s):
    p = [(0, 0.12, -0.42), (0, 0.06, -0.2), (0, 0.01, 0.05), (0, 0.0, 0.3), (0, -0.03, 0.5)]
    hd = TR(E((0, 0, 0), (0.31, 0.06, 0.28)), (0, 0.02, 0.22))
    b = B(0.04, TB(p, [0.17, 0.16, 0.14, 0.12, 0.095]), hd, TB([(0, 0.12, -0.42), (0.16, -0.02, -0.46), (0.1, 0.24, -0.47), (-0.15, 0.2, -0.47), (-0.17, 0.0, -0.46), (0, -0.08, -0.45)], [0.14, 0.1, 0.1, 0.1, 0.1, 0.09]), S((0, 0.28, -0.45), 0.08))
    bl = displace(TB([(0, -0.09, -0.36), (0, -0.09, -0.15), (0, -0.115, 0.06), (0, -0.1, 0.3), (0, -0.1, 0.46)], [0.09, 0.085, 0.075, 0.07, 0.05]), 0.006, ridge_pattern((0, 0, 1), 0.05, 4))
    mk = [(M(TO((0.1, 0.09, 0.27), 0.055, 0.016, (PI / 2, 0, 0))), "#2a1c10"), (TB([(-0.1, 0.09, 0.215), (0, 0.1, 0.17), (0.1, 0.09, 0.215)], [0.02] * 3), "#2a1c10"), (M(BX((0.2, -0.06, 0.2), (0.05, 0.04, 0.02))), "#3a2814")]
    return J(0.01, tint(b, *mk), Z(bl, "#e8d098"))


@bodyp("Sumo Colossus Torso", "Mountain of belly tied with a thick rope belt.", "flesh", "#d8a078", "sumo fat belly huge wrestler", surf="skin", size=1.3, sock=bip(arm=(0.36, 0, 0.26), leg=(0.22, -0.02, -0.4), spine=(0, 0.31, 0.05), chest=(0, -0.3, 0.16), tail=(0, 0.3, -0.24), wing=(0.2, 0.24, 0.22)))
def _(s):
    b = B(0.05, E((0, -0.02, -0.08), (0.38, 0.35, 0.29)), E((0, 0.02, 0.2), (0.33, 0.25, 0.2)), M(E((0.15, -0.2, 0.17), (0.145, 0.1, 0.1))), M(S((0.33, 0, 0.26), 0.13)), M(S((0.21, -0.02, -0.34), 0.16)), C((0, 0.0, 0.3), (0, 0, 0.46), 0.14, 0.04))
    b = cut(b, 0.012, U(E((0, -0.375, -0.09), (0.018, 0.024, 0.024)), TB([fy(b, x, 0.075 - 0.9 * x * x + 0.0) for x in np.linspace(-0.26, 0.26, 11)], [0.009] * 11)), "#8a5a40")
    q = [(0.375 * math.cos(a), -0.02 + 0.345 * math.sin(a), -0.24 + 0.02 * math.sin(a)) for a in np.linspace(0, 2 * PI, 60)]
    rp = displace(TB(q, [0.045] * 60), 0.012, lambda P: np.sin(np.arctan2(P[:, 1], P[:, 0]) * 26 + P[:, 2] * 60))
    ts = Z(U(*[TR(SL([(-0.024, 0), (0.024, 0), (0.024, -0.045), (0, -0.06), (0.03, -0.12), (-0.03, -0.12), (-0.0, -0.06), (-0.024, -0.045)], 0.014, 0.003), (x, -0.39 + abs(x) * 0.35, -0.26)) for x in (-0.18, 0, 0.18)]), "#f8f8f4")
    return J(0.0, b, Z(rp, "#f0e4c0"), ts)


@bodyp("Hourglass Timekeeper Torso", "Brass frame and glass bulbs full of falling sand.", "metal", "#b8863a", "hourglass sand time brass glass", size=1.2, sock=bip(neck_=(0, 0, 0.47), arm=(0.27, 0, 0.36), leg=(0.16, 0, -0.45), tail=(0, 0.24, -0.4), wing=(0.15, 0.2, 0.36), spine=(0, 0.22, 0.0), chest=(0, -0.24, 0.02), collar=(0, 0, 0.42)))
def _(s):
    g = lathe([(0, -0.38), (0.19, -0.38), (0.2, -0.28), (0.15, -0.12), (0.045, -0.015), (0.045, 0.015), (0.15, 0.12), (0.2, 0.28), (0.19, 0.38), (0, 0.38)], 0.01)
    sd = [(halfspace((0, 0, -0.18), (0, 0, -1), (-0.22, -0.22, -0.4), (0.22, 0.22, -0.15)), "#e8b85a"), (Shape(lambda P: P[:, 2] - 0.19, v3((-0.22, -0.22, 0)), v3((0.22, 0.22, 0.2))), "#e8b85a"), (C((0, 0, -0.2), (0, 0, 0.02), 0.07), "#e8b85a")]
    fr = U(*[disc((0, 0, z), 0.25, 0.03, 0.012) for z in (-0.41, 0.41)], *[displace(C((0.215 * x, 0.215 * y, -0.4), (0.215 * x, 0.215 * y, 0.4), 0.021), 0.005, ridge_pattern((0, 0, 1), 0.06)) for x, y, _ in RG(4, 1, phase=PI / 4)], *[S((0.215 * x, 0.215 * y, 0), 0.036) for x, y, _ in RG(4, 1, phase=PI / 4)], M(S((0.26, 0, 0.38), 0.07)), M(S((0.16, 0, -0.44), 0.08)), C((0, 0, 0.4), (0, 0, 0.48), 0.09, 0.02))
    return J(0.0, tint(Z(g, "#cfe8ec"), *sd), fr, Z(S((0, 0, -0.18), 0.09), "#e8b85a"))


@bodyp("Snowball Stack Torso", "Two packed snowballs, coal buttons and a scarf.", "bone", "#f4f8fc", "snowman snow winter christmas", surf="slime", size=1.1, sock=bip(arm=(0.23, 0, 0.18), leg=(0.17, -0.03, -0.42), neck_=(0, 0, 0.4), collar=(0, 0, 0.36), chest=(0, -0.23, 0.12), spine=(0, 0.24, 0.12), tail=(0, 0.3, -0.24), wing=(0.14, 0.16, 0.24)))
def _(s):
    b = B(0.025, S((0, 0, -0.17), 0.31), S((0, 0, 0.17), 0.23))
    bt = Z(U(*[S(fy(b, 0, z, 0.003), 0.028) for z in (0.24, 0.13, 0.02)]), INK)
    sc = displace(U(TO((0, 0, 0.34), 0.13, 0.045, (0.1, 0, 0)), TB([(0.08, -0.13, 0.32), (0.12, -0.22, 0.2), (0.12, -0.24, 0.05)], [0.036, 0.045, 0.042])), 0.004, wave_noise(s, 60, 2, 9))
    st = (Shape(lambda P: np.sin(np.arctan2(P[:, 1], P[:, 0]) * 9 + P[:, 2] * 45) * 0.02, sc.lo, sc.hi), "#f4ecd8")
    tw = Z(M(U(TB([(0.2, 0, 0.17), (0.27, 0, 0.2)], [0.03, 0.03]))), "#5a3a24")
    return J(0.0, b, bt, tint(Z(sc, "#c8202e"), st), tw)


@bodyp("Copper Boiler Torso", "Riveted steam boiler with a gauge and firebox.", "metal", "#b0683a", "steam boiler copper machine firebox", size=1.2, sock=bip(neck_=(0, 0, 0.47), arm=(0.29, 0, 0.26), leg=(0.15, 0, -0.45), spine=(0, 0.25, 0.1), chest=(0, -0.25, 0.2), tail=(0, 0.24, -0.3)))
def _(s):
    b = U(lathe([(0, -0.4), (0.22, -0.4), (0.24, -0.36), (0.24, 0.3), (0.2, 0.39), (0.1, 0.43), (0.09, 0.47), (0, 0.47)], 0.014), M(C((0.2, 0, 0.26), (0.31, 0, 0.26), 0.07, 0.012)), M(C((0.15, 0, -0.37), (0.15, 0, -0.46), 0.075, 0.012)))
    b = cut(b, 0.005, BX((0, -0.24, -0.22), (0.085, 0.045, 0.06), round_r=0.02), "#ff7a1a")
    bd = Z(U(*[U(TO((0, 0, z), 0.24, 0.014), *[S((0.25 * x, 0.25 * y, z), 0.014) for x, y, _ in RG(16, 1)]) for z in (-0.33, -0.08, 0.28)]), "#7a8088")
    gr = Z(U(*[C((x, -0.235, -0.28), (x, -0.235, -0.16), 0.009) for x in (-0.05, -0.017, 0.017, 0.05)], TR(TO((0, 0, 0), 0.0, 0.0), (0, 0, 0)) if False else BX((0, -0.236, -0.295), (0.1, 0.02, 0.012), round_r=0.004), BX((0, -0.236, -0.145), (0.1, 0.02, 0.012), round_r=0.004)), "#3a3e44")
    gg = J(0.0, Z(C((0.09, -0.21, 0.12), (0.1, -0.26, 0.12), 0.065, 0.008), BRASS), Z(C((0.1, -0.255, 0.12), (0.101, -0.267, 0.12), 0.052), "#f4f0dc"), Z(K((0.101, -0.27, 0.12), (0.075, -0.27, 0.15), 0.008, 0.005), "#d8281e"))
    pp = Z(U(TB([(-0.23, -0.05, 0.2), (-0.3, -0.08, 0.1), (-0.3, -0.08, -0.15), (-0.23, -0.06, -0.22)], [0.026] * 4), TB([(0.05, 0.22, 0.1), (0.08, 0.32, 0.2), (0.08, 0.32, 0.45)], [0.034, 0.034, 0.034]), TO((0.08, 0.32, 0.45), 0.034, 0.01)), BRASS)
    return J(0.0, b, bd, gr, gg, pp)


@bodyp("Birdcage Ribs Torso", "Hollow wire torso with a red songbird inside.", "metal", "#c8a04a", "birdcage bird wire cage gothic", size=1.2, sock=bip(neck_=(0, 0, 0.46), arm=(0.26, 0, 0.2), leg=(0.15, 0, -0.42), spine=(0, 0.24, 0.02), chest=(0, -0.24, 0.02), wing=(0.16, 0.18, 0.2), tail=(0, 0.22, -0.34)))
def _(s):
    pr = [(0.21, -0.38), (0.24, -0.2), (0.24, 0.08), (0.2, 0.24), (0.11, 0.36), (0.03, 0.42)]
    w = [TB([(r * x, r * y, z) for r, z in pr], [0.0125] * 6) for x, y, _ in RG(14, 1)] + [TO((0, 0, z), r, 0.014) for r, z in ((0.24, -0.2), (0.243, 0.0), (0.2, 0.24))]
    fr = [disc((0, 0, -0.39), 0.23, 0.024, 0.01), C((0, 0, 0.38), (0, 0, 0.47), 0.07, 0.02), M(S((0.24, 0, 0.2), 0.075)), M(S((0.15, 0, -0.41), 0.08)), C((0, 0, 0.12), (0, 0, 0.4), 0.0125), TO((0, 0, 0.02), 0.1, 0.0125, (PI / 2, 0, 0)), C((-0.24, 0, -0.08), (0.24, 0, -0.08), 0.0125)]
    bd = J(0.0, Z(B(0.012, E((0, 0, 0.0), (0.05, 0.08, 0.055), (0.5, 0, 0)), S((0, -0.06, 0.07), 0.042), TB([(0, 0.05, -0.03), (0, 0.14, -0.08)], [0.03, 0.017]), M(E((0.045, 0.02, 0.0), (0.016, 0.06, 0.034), (0.5, 0, 0)))), "#d8281e"), Z(cone((0, -0.095, 0.07), (0, -1, 0), 0.036, 0.013, 0.005), "#f0b02a"), Z(M(S((0.026, -0.086, 0.085), 0.0085)), INK), Z(M(C((0.016, 0, -0.04), (0.016, 0, -0.085), 0.0085)), "#f0b02a"))
    return J(0.0, U(*w, *fr), bd)


@bodyp("Treasure Chest Torso", "Iron-bound chest that overflows with gold.", "bone", "#7a4a28", "treasure chest gold pirate mimic", size=1.2, sock=bip(neck_=(0, 0.02, 0.44), arm=(0.36, 0, 0.12), leg=(0.2, 0, -0.32), tail=(0, 0.23, -0.18), wing=(0.24, 0.2, 0.2), spine=(0, 0.24, 0.15), chest=(0, -0.25, -0.1), collar=(0, 0.02, 0.38)))
def _(s):
    wd = lambda q: displace(q, 0.005, lambda P: np.where(np.abs((P[:, 2] / 0.075) % 1 - 0.5) > 0.44, -1.3, 0.2))  # noqa: E731
    b = V(wd(BX((0, 0, -0.12), (0.32, 0.22, 0.17), round_r=0.01)), 0.004, BX((0, 0, 0.06), (0.28, 0.18, 0.06)))
    ld = TR(clip_plane(C((-0.32, 0, 0), (0.32, 0, 0), 0.22, 0.01), (0, 0, 0), (0, 0, 1)), (0, 0.03, 0.17), (-0.32, 0, 0))
    ld = V(ld, 0.004, TR(C((-0.28, 0, 0), (0.28, 0, 0), 0.18), (0, -0.0, 0.1), (-0.32, 0, 0)))
    ir = Z(U(*[BX((x, 0, -0.12), (0.024, 0.232, 0.18), round_r=0.005) for x in (-0.22, 0.22)], *[TR(clip_plane(C((x - 0.024, 0, 0), (x + 0.024, 0, 0), 0.234, 0.004), (0, 0, 0), (0, 0, 1)), (0, 0.03, 0.17), (-0.32, 0, 0)) for x in (-0.22, 0.22)], BX((0, -0.225, 0.02), (0.06, 0.018, 0.055), round_r=0.008), M(S((0.33, 0, 0.12), 0.07)), M(S((0.2, 0, -0.3), 0.08)), C((0, 0.03, 0.36), (0, 0.02, 0.45), 0.08, 0.02)), "#4a4e56")
    ir = cut(ir, 0.002, U(C((0, -0.3, 0.03), (0, -0.2, 0.03), 0.014), BX((0, -0.25, 0.005), (0.006, 0.05, 0.022))), INK)
    rng = np.random.default_rng(s)
    cn = Z(U(E((0, -0.02, 0.05), (0.28, 0.18, 0.08)), *[TR(disc((0, 0, 0), 0.036, 0.0085, 0.003), (rng.uniform(-0.25, 0.25), rng.uniform(-0.2, 0.02), rng.uniform(0.07, 0.13)), (rng.uniform(-0.8, 0.8), rng.uniform(-0.8, 0.8), 0)) for _ in range(46)]), GOLD)
    gm = Z(U(S((0.12, -0.15, 0.13), 0.034), S((-0.16, -0.14, 0.125), 0.03)), "#d8204a")
    return J(0.0, U(b, ld), ir, cn, gm)


@bodyp("Honeypot Torso", "Glazed pot-belly brimming with sticky honey.", "bone", "#c87a3a", "honey pot jar sticky food", size=1.1, sock=bip(neck_=(0, 0, 0.42), arm=(0.31, 0, 0.12), leg=(0.16, 0, -0.38), spine=(0, 0.31, -0.02), chest=(0, -0.32, -0.02), collar=(0, 0, 0.36), tail=(0, 0.28, -0.2)))
def _(s):
    b = B(0.012, lathe([(0, -0.38), (0.19, -0.38), (0.29, -0.2), (0.31, -0.02), (0.26, 0.16), (0.19, 0.25), (0.23, 0.31), (0.23, 0.35), (0, 0.34)], 0.014), M(S((0.29, 0, 0.12), 0.085)), M(S((0.16, 0, -0.36), 0.095)))
    q = [(0.235 * math.sin(a), -0.235 * math.cos(a)) for a in np.linspace(0, 2 * PI, 40)]
    h = Z(B(0.01, E((0, 0, 0.35), (0.22, 0.22, 0.045)), TB([(x, y, 0.34) for x, y in q], [0.034] * 40), *[TB([(0.24 * math.sin(a), -0.24 * math.cos(a), 0.33), (0.215 * math.sin(a), -0.215 * math.cos(a), 0.24), T(v3(ray(b, (0.8 * math.sin(a), -0.8 * math.cos(a), z), (-math.sin(a), math.cos(a), 0))))], [0.036, 0.034, 0.04]) for a, z in ((0.3, 0.02), (-0.5, 0.12), (1.1, 0.1), (-1.4, -0.02), (2.2, 0.06), (-2.4, 0.12), (3.1, 0.0))]), "#f8b02a")
    lb = Z(warp(TR(SL([(-0.13, 0.06), (0.13, 0.06), (0.13, -0.06), (-0.13, -0.06)], 0.02, 0.006), (0, -0.312, -0.1)), lambda P: np.stack([P[:, 0], P[:, 1] - 1.7 * P[:, 0] ** 2 - 0.45 * (P[:, 2] + 0.04) ** 2, P[:, 2]], 1), 0.04), "#f4e8c8")
    be = [Z(E((sg * 0.05, -0.33, -0.1), (0.026, 0.014, 0.018)), "#2a1c10") for sg in (-1, 1)]
    return J(0.0, b, h, lb, *be, Z(C((0, 0, 0.34), (0, 0, 0.42), 0.08, 0.02), "#c87a3a"))


@bodyp("Cello Torso", "Varnished cello with strings and scroll shoulders.", "bone", "#9a4a1e", "cello violin music string wood", size=1.3, sock=bip(neck_=(0, 0, 0.5), arm=(0.24, 0, 0.26), leg=(0.17, 0, -0.44), spine=(0, 0.1, 0.0), chest=(0, -0.13, 0.12), wing=(0.13, 0.1, 0.24), tail=(0, 0.1, -0.36), collar=(0, 0, 0.42)))
def _(s):
    o = SO([(0, 0.38), (0.14, 0.36), (0.22, 0.24), (0.17, 0.1), (0.13, 0.0), (0.2, -0.12), (0.28, -0.26), (0.2, -0.42), (0, -0.45), (-0.2, -0.42), (-0.28, -0.26), (-0.2, -0.12), (-0.13, 0.0), (-0.17, 0.1), (-0.22, 0.24), (-0.14, 0.36)], 5)
    b = U(SL(o, 0.17, 0.02), *[TR(SL(scaled(o, 1.05, (0, 0)), 0.022, 0.008), (0, y, 0)) for y in (-0.08, 0.08)])
    fh = M(TB([(0.09, -0.1, 0.03), (0.115, -0.1, -0.01), (0.1, -0.1, -0.07), (0.125, -0.1, -0.11)], [0.018, 0.009, 0.009, 0.018]))
    b = cut(b, 0.003, fh, INK)
    bl = Z(U(TR(SL([(-0.026, -0.02), (0.026, -0.02), (0.021, 0.5), (-0.021, 0.5)], 0.024, 0.006), (0, -0.115, 0)), TR(SL([(-0.021, -0.17), (0.021, -0.17), (0.036, -0.38), (-0.036, -0.38)], 0.02, 0.005), (0, -0.108, 0))), INK)
    bg = Z(TR(SL([(-0.05, 0), (0.05, 0), (0.036, 0.055), (-0.036, 0.055)], 0.013, 0.003), (0, -0.11, -0.11)), "#e8c890")
    st = Z(U(*[TB([(x * 1.5, -0.12, -0.2), (x * 1.6, -0.15, -0.055), (x, -0.137, 0.45)], [0.0055] * 3) for x in (-0.016, -0.0055, 0.0055, 0.016)]), "#e0e4ea")
    jt = Z(U(M(S((0.22, 0, 0.26), 0.075)), M(S((0.17, 0, -0.42), 0.085)), C((0, 0, 0.34), (0, 0, 0.5), 0.07, 0.02)), "#6a2e12")
    return J(0.0, b, bl, bg, st, jt)


@bodyp("Cloud Puff Torso", "Weightless cumulus with a rainbow sash.", "slime", "#f0f4fa", "cloud sky rainbow soft dream", size=1.2, sock=bip(arm=(0.31, 0, 0.18), leg=(0.18, -0.02, -0.32), neck_=(0, 0, 0.38), collar=(0, 0, 0.33), spine=(0, 0.29, 0.02), chest=(0, -0.28, 0.02), tail=(0, 0.28, -0.18)))
def _(s):
    rng = np.random.default_rng(s)
    b = B(0.028, E((0, 0, 0), (0.24, 0.2, 0.28)), *[S(T(v3(d) * v3((0.24, 0.19, 0.25))), rng.uniform(0.075, 0.115)) for d in fib(34, -0.95)])
    un = (Shape(lambda P: P[:, 2] + 0.2, v3((-0.5, -0.4, -0.5)), v3((0.5, 0.4, -0.18))), "#c0cce0")
    f = lambda P: P[:, 2] - 0.75 * P[:, 0]  # noqa: E731
    rb = [(Shape(lambda P, i=i: np.abs(f(P) + 0.075 - 0.032 * i) - 0.017, v3((-0.45, -0.45, -0.45)), v3((0.45, 0.45, 0.45))), c) for i, c in enumerate(("#7a4ad0", "#3a8ae0", "#4ac06a", "#f8d83a", "#f08a2a", "#e83a4a"))]
    return tint(b, un, *rb)


@bodyp("Lava Rock Torso", "Black crust split by rivers of molten rock.", "obsidian", "#2a2426", "lava magma volcano rock fire", size=1.2, sock=bip(spine=(0, 0.24, 0.1), chest=(0, -0.24, 0.12)))
def _(s):
    b = trunk(0.29, 0.21, 0.2)
    c = cell_pattern(0.15, 4, 0.85)
    d = displace(b, 0.024, lambda P: np.clip(c(P) * 1.7, -1.1, 0.75))
    return tint(d, (Shape(lambda P: (c(P) + 0.28) * 0.05, v3((-0.5, -0.4, -0.55)), v3((0.5, 0.4, 0.55))), "#ff6a1a"), (Shape(lambda P: (c(P) + 0.5) * 0.05, v3((-0.5, -0.4, -0.55)), v3((0.5, 0.4, 0.55))), "#ffd04a"))


@bodyp("Wicker Effigy Torso", "Woven willow figure stuffed with straw.", "bone", "#a87a44", "wicker straw folk basket woven", size=1.2, sock=bip())
def _(s):
    b = trunk(0.27, 0.2, 0.19)
    n = 26
    wv = lambda P: np.where(np.sin(np.arctan2(P[:, 1], P[:, 0]) * n) * np.sin(P[:, 2] * 70) > 0, np.abs(np.cos(P[:, 2] * 70)), np.abs(np.cos(np.arctan2(P[:, 1], P[:, 0]) * n)))  # noqa: E731
    w = displace(b, 0.016, lambda P: wv(P) * 1.6 - 0.9)
    bn = Z(U(TO((0, 0, 0.44), 0.115, 0.024), TB([(0.2 * math.cos(a), 0.17 * math.sin(a), -0.15) for a in np.linspace(0, 2 * PI, 30)], [0.024] * 30)), "#6a4a24")
    st = Z(U(*[TB([T(v3(p) * 0.96), T(v3(p) + v3((d[0] * 0.05, d[1] * 0.05, 0.02))), T(v3(p) + v3((d[0] * 0.1, d[1] * 0.1, -0.04)))], [0.0125, 0.0105, 0.006]) for (p, d) in [((sg * 0.36, 0.05 * k, 0.27 + 0.03 * k), (sg, 0.4 * k)) for sg in (-1, 1) for k in (-1, 0, 1, 1.6)] + [((0.1 * math.cos(a), 0.1 * math.sin(a), 0.45), (math.cos(a), math.sin(a))) for a in np.linspace(0, 6, 11)]]), STRAW)
    return J(0.0, w, bn, st)


@bodyp("Diving Suit Torso", "Bulky canvas suit with a brass chest plate.", "flesh", "#c89a5a", "diver suit brass sea vintage canvas", size=1.2, sock=bip(chest=(0, -0.27, 0.05), spine=(0, 0.28, 0.12)))
def _(s):
    b = trunk(0.28, 0.215, 0.22, 0.2)
    f = displace(b, 0.012, wave_noise(s, 13, 3, 10))
    f = B(0.012, f, *[TO((sg * 0.16, 0, -0.41), 0.1, 0.022) for sg in (-1, 1)])
    cl = Z(U(V(clip_plane(E((0, 0, 0.27), (0.24, 0.225, 0.2)), (0, 0, 0.25), (0, 0, 1)), 0.003, S((0, 0, -9), 0.1)), TO((0, 0, 0.43), 0.13, 0.026), *[S((0.2 * math.cos(a), 0.19 * math.sin(a), 0.33), 0.02) for a in np.linspace(0, 2 * PI, 11)[:-1]]), "#c88a3a")
    bl = Z(U(TB([(0.232 * math.cos(a), 0.205 * math.sin(a), -0.2) for a in np.linspace(0, 2 * PI, 40)], [0.026] * 40), *[BX((x, -0.225, -0.24), (0.045, 0.036, 0.055), round_r=0.01) for x in (-0.13, 0, 0.13)]), "#4a3a34")
    tk = Z(U(M(C((0.08, 0.27, -0.08), (0.08, 0.27, 0.2), 0.062, 0.02)), TB([(0.08, 0.27, 0.22), (0.05, 0.28, 0.32), (0, 0.2, 0.4)], [0.021] * 3)), "#6a7a80")
    return J(0.0, f, cl, bl, tk)


@bodyp("Rocket Fuselage Torso", "Checkered retro rocket with fins and a porthole.", "metal", "#e8eaee", "rocket space ship retro fins", size=1.3, sock=bip(neck_=(0, 0, 0.48), arm=(0.22, 0, 0.2), leg=(0.15, 0, -0.44), spine=(0, 0.23, 0.05), chest=(0, -0.23, -0.05), wing=(0.14, 0.17, 0.12), tail=(0, 0.17, -0.42), collar=(0, 0, 0.42)))
def _(s):
    r = [(0, -0.42), (0.14, -0.42), (0.19, -0.3), (0.225, -0.05), (0.2, 0.2), (0.13, 0.38), (0.09, 0.47), (0, 0.48)]
    b = lathe(r, 0.01)
    ck = (Shape(lambda P: np.maximum(np.sin(np.arctan2(P[:, 1], P[:, 0]) * 6) * np.sin((P[:, 2] - 0.2) * 45) * 0.03, np.abs(P[:, 2] - 0.27) - 0.07), v3((-0.25, -0.25, 0.18)), v3((0.25, 0.25, 0.36))), "#d8241e")
    st = (Shape(lambda P: np.abs(P[:, 2] + 0.24) - 0.03, v3((-0.25, -0.25, -0.3)), v3((0.25, 0.25, -0.2))), "#d8241e")
    fn = Z(U(*[TR(SL(SO([(0.13, -0.18), (0.3, -0.36), (0.33, -0.52), (0.25, -0.46), (0.12, -0.42)], 3), 0.036, 0.01), rot=(0, 0, a)) for a in (PI / 4, 3 * PI / 4, 5 * PI / 4, 7 * PI / 4)]), "#d8241e")
    wn = J(0.0, Z(TR(TO((0, 0, 0), 0.075, 0.02), (0, -0.215, 0.05), (PI / 2, 0, 0)), "#5a626e"), Z(E((0, -0.205, 0.05), (0.07, 0.03, 0.07)), "#4ac0e8"), Z(U(*[S((0.076 * x, -0.236, 0.05 + 0.076 * y), 0.0095) for x, y, _ in RG(8, 1)]), "#c8ccd4"))
    jt = Z(U(M(S((0.21, 0, 0.2), 0.07)), M(S((0.14, 0, -0.42), 0.08)), lathe([(0, -0.5), (0.1, -0.5), (0.07, -0.41), (0, -0.41)], 0.008)), "#5a626e")
    return J(0.0, tint(b, ck, st), fn, wn, jt)


@bodyp("Mushroom Colony Torso", "Rotting log trunk shelved with bracket fungi.", "bone", "#6a4e38", "mushroom fungus log forest rot", surf="bark", size=1.2, sock=bip(arm=(0.26, 0, 0.26), chest=(0, -0.22, 0.12), spine=(0, 0.23, 0.05)))
def _(s):
    b = B(0.03, displace(TB([(0, 0, -0.38), (0.02, 0, -0.05), (0, 0, 0.42)], [0.215, 0.185, 0.17]), 0.01, wave_noise(s, 10, 2, 8)), M(TB([(0.12, 0, 0.24), (0.28, 0, 0.27)], [0.1, 0.075])), M(S((0.16, 0, -0.38), 0.1)))
    br, rm, pl = [], [], []
    for a, z, r in ((-0.5, -0.1, 0.14), (-0.3, 0.02, 0.11), (-0.65, 0.13, 0.09), (0.6, -0.24, 0.13), (0.8, -0.13, 0.1), (2.4, 0.1, 0.13), (3.4, -0.05, 0.14), (3.0, -0.22, 0.1), (-2.2, 0.16, 0.11)):
        d = v3((math.sin(a), -math.cos(a), 0))
        p = T(v3(ray(b, T(d + v3((0, 0, z))), T(-d))) - d * 0.02)
        br.append(E(p, (r, r, 0.03), (0.0, 0, 0)))
        rm.append((TO(p, r * 0.93, 0.026), "#f8e8c0"))
        rm.append((TO(p, r * 0.62, 0.016), "#a84a1a"))
    ts = [MV(J(0.0, Z(C((0, 0, 0), (0, 0, 0.09), 0.014), "#f0e4cc"), Z(lathe([(0, 0.075), (0.055, 0.075), (0.045, 0.105), (0, 0.13)], 0.006), "#d8281e")), ray(b, (x, y, 1), (0, 0, -1)), (0, x * 2, 0), k) for x, y, k in ((0.2, 0.0, 0.8), (-0.22, 0.02, 1.0), (-0.27, -0.04, 0.65))]
    ms = (Shape(lambda P: 0.36 - P[:, 2] + 0.03 * np.sin(np.arctan2(P[:, 1], P[:, 0]) * 7), v3((-0.25, -0.25, 0.3)), v3((0.25, 0.25, 0.6))), "#6a8a3a")
    return J(0.0, tint(b, ms), tint(Z(U(*br), "#d87a2a"), *rm), *ts)


@bodyp("Lantern Paper Torso", "Glowing pleated paper lantern with tassels.", "glow", "#f0502a", "lantern paper festival light red", size=1.1, sock=bip(neck_=(0, 0, 0.42), arm=(0.29, 0, 0.12), leg=(0.13, 0, -0.38), spine=(0, 0.3, 0.02), chest=(0, -0.31, 0.02), collar=(0, 0, 0.36), tail=(0, 0.2, -0.3)))
def _(s):
    b = displace(E((0, 0, 0.0), (0.31, 0.31, 0.33)), 0.014, ridge_pattern((0, 0, 1), 0.066, 1.4))
    fr = Z(U(C((0, 0, 0.29), (0, 0, 0.37), 0.14, 0.014), C((0, 0, -0.37), (0, 0, -0.29), 0.14, 0.014), C((0, 0, 0.36), (0, 0, 0.43), 0.07, 0.02), M(S((0.29, 0, 0.12), 0.075)), M(S((0.13, 0, -0.35), 0.075))), "#2a1c1a")
    gd = [(TB([(0.034, -0.34, 0.12), (-0.03, -0.34, 0.05), (0.034, -0.34, 0.0), (-0.03, -0.34, -0.1)], [0.016, 0.02, 0.018, 0.012]), "#2a1c1a"), (TO((0, -0.31, 0.01), 0.15, 0.014, (PI / 2, 0, 0)), "#f8d060")]
    ts = Z(U(*[TB([(x, -0.05, -0.36), (x, -0.06, -0.52 - 0.03 * (i % 2))], [0.013, 0.0095]) for i, x in enumerate(np.linspace(-0.05, 0.05, 6))], S((0, -0.05, -0.38), 0.045)), GOLD)
    return J(0.0, tint(b, *gd), fr, ts)


@bodyp("Trilobite Body", "Ancient three-lobed armour in jointed rows.", "chitin", "#8a7048", "trilobite fossil ancient sea arthropod", size=1.4, res=230, sock=quad(neck_=(0, -0.46, 0.1), front=(0.27, -0.2, -0.05), hind=(0.2, 0.26, -0.05), tail=(0, 0.52, 0.02), spine=(0, 0.02, 0.24), wing=(0.18, 0, 0.18), chest=(0, -0.46, -0.02), collar=(0, -0.42, 0.1), rot=0.8))
def _(s):
    b = [E((0, 0.03, 0.0), (0.24, 0.45, 0.09))]
    for i, y in enumerate(np.linspace(-0.22, 0.36, 10)):
        k = 1 - 0.55 * max((y + 0.05) / 0.42, 0) ** 1.6
        b += [E((0, y, 0.09), (0.085 * k, 0.045, 0.12 * k)), M(TB([(0.06 * k, y, 0.14 * k), (0.2 * k, y + 0.01, 0.12 * k), (0.32 * k, y + 0.05, -0.01), (0.35 * k, y + 0.1, -0.05)], [0.034, 0.032, 0.026, 0.009]))]
    hd = B(0.02, clip_plane(E((0, -0.24, 0.0), (0.34, 0.25, 0.17)), (0, -0.23, 0), (0, -1, 0.0), 0.01), E((0, -0.32, 0.1), (0.1, 0.13, 0.095)), M(cone((0.3, -0.24, 0.0), (0.3, 1, 0), 0.24, 0.04, 0.01)))
    ey_ = Z(M(displace(E((0.17, -0.31, 0.12), (0.045, 0.06, 0.05)), 0.003, cell_pattern(0.017, s, 0.2))), "#3a2a1a")
    tl = clip_plane(E((0, 0.42, 0.02), (0.15, 0.13, 0.09)), (0, 0.4, 0), (0, 1, 0), 0.01)
    return J(0.006, B(0.012, *b, tl), Z(hd, "#6a5030"), ey_)


@bodyp("Accordion Torso", "Squeezebox belly with pearl keys.", "bone", "#c8202e", "accordion music squeezebox instrument", size=1.2, sock=bip(neck_=(0, 0, 0.44), arm=(0.36, 0, 0.18), leg=(0.2, 0, -0.33), spine=(0, 0.19, 0.0), chest=(0, -0.19, 0.0), wing=(0.24, 0.16, 0.2), tail=(0, 0.18, -0.2), collar=(0, 0, 0.36)))
def _(s):
    bl = displace(BX((0, 0, 0), (0.22, 0.17, 0.27), round_r=0.02), 0.03, lambda P: np.abs(((P[:, 0] / 0.055) % 1) * 2 - 1) * 2 - 1.2)
    sd = M(BX((0.27, 0, 0), (0.07, 0.19, 0.3), round_r=0.03))
    ky = [Z(U(*[BX((0.27, -0.195, -0.24 + 0.04 * i), (0.055, 0.013, 0.0175), round_r=0.004) for i in range(13)]), "#f8f4ea"), Z(U(*[BX((0.245, -0.21, -0.22 + 0.04 * i), (0.03, 0.013, 0.01), round_r=0.003) for i in range(12) if i % 7 not in (2, 6)]), INK), Z(U(*[S((-0.235 - 0.034 * i, -0.195, -0.23 + 0.042 * j), 0.0115) for i in range(3) for j in range(12)]), "#f8f4ea")]
    tr_ = Z(U(M(U(*[BX((0.27, 0, z), (0.076, 0.196, 0.0095), round_r=0.004) for z in (-0.28, 0.28)])), M(S((0.35, 0, 0.18), 0.07)), M(S((0.2, 0, -0.32), 0.08)), C((0, 0, 0.24), (0, 0, 0.45), 0.08, 0.02)), GOLD)
    return J(0.0, Z(bl, "#2a2228"), sd, *ky, tr_, Z(M(U(*[BX((0.0, 0, 0), (0.001, 0.001, 0.001))])), INK))


@bodyp("Tardigrade Body", "Pudgy water bear in puckered folds.", "slime", "#c8a888", "tardigrade water bear micro cute", surf="skin", size=1.3, sock=quad(neck_=(0, -0.52, 0.06), front=(0.18, -0.3, -0.16), hind=(0.18, 0.28, -0.16), tail=(0, 0.5, -0.04), spine=(0, 0.0, 0.27), chest=(0, -0.52, -0.05), collar=(0, -0.44, 0.08), rot=0.9))
def _(s):
    b = B(0.035, *[E((0, y, z), (r, 0.13, r * 0.98)) for y, z, r in ((-0.44, 0.02, 0.15), (-0.29, 0.04, 0.22), (-0.1, 0.05, 0.25), (0.1, 0.04, 0.25), (0.28, 0.02, 0.23), (0.42, 0.0, 0.16))], *[M(K((0.16, y, -0.1), (0.22, y - 0.02, -0.24), 0.08, 0.055)) for y in (-0.08, 0.1)])
    w = U(*[TB([(0.27 * math.cos(a), y + 0.012 * math.sin(a * 5), 0.04 + 0.262 * math.sin(a)) for a in np.linspace(-0.5, PI + 0.5, 20)], [0.0085] * 20) for y in (-0.15, -0.05, 0.05, 0.15)])
    cl = Z(M(U(*[cone((0.215 + 0.024 * k, y - 0.045, -0.275), (0.2 * k, -0.6, -1), 0.05, 0.011, 0.005) for y in (-0.08, 0.1) for k in (-1, 0, 1)])), "#6a4a34")
    return J(0.0, cut(b, 0.008, w, "#9a7a60"), cl)


# ==================================================================== MYTH


@bodyp("Centaur Body", "Horse's barrel rising into a human waist.", "flesh", "#8a5a34", "centaur horse human myth greek", size=1.5, res=230, sock=quad_sockets(neck=(0, -0.42, 0.78), front=(0.17, -0.3, -0.14), hind=(0.17, 0.36, -0.14), tail=(0, 0.58, 0.06), wing=(0.17, 0.0, 0.2), spine=(0, 0.14, 0.25), chest=(0, -0.58, 0.52), collar=(0, -0.42, 0.72), neck_rot=0.05))
def _(s):
    h = B(0.06, E((0, 0.05, 0.02), (0.19, 0.4, 0.2)), E((0, -0.27, 0.02), (0.18, 0.2, 0.21)), E((0, 0.36, 0.04), (0.195, 0.21, 0.2)), M(S((0.16, -0.3, -0.12), 0.1)), M(S((0.17, 0.36, -0.12), 0.11)), S((0, 0.55, 0.05), 0.07))
    t = B(0.045, TB([(0, -0.3, 0.12), (0, -0.4, 0.34)], [0.17, 0.145]), E((0, -0.42, 0.52), (0.21, 0.145, 0.15)), M(E((0.09, -0.52, 0.56), (0.09, 0.05, 0.065))), M(S((0.22, -0.42, 0.6), 0.08)), C((0, -0.42, 0.62), (0, -0.42, 0.78), 0.075, 0.02), *[M(E((0.04, -0.52, z), (0.036, 0.03, 0.034))) for z in (0.43, 0.36, 0.29)])
    bl = Z(U(TB([(0.165 * math.cos(a), -0.36 + 0.15 * math.sin(a), 0.21 + 0.03 * math.sin(a)) for a in np.linspace(0, 2 * PI, 30)], [0.024] * 30), TR(disc((0, 0, 0), 0.04, 0.012, 0.004), (0, -0.52, 0.18), (PI / 2, 0, 0))), GOLD)
    return J(0.02, h, Z(t, "#d8a078")) if False else J(0.0, tint(B(0.05, h, t), (Shape(lambda P: 0.19 - P[:, 2] + 0.35 * np.maximum(P[:, 1] + 0.3, 0), v3((-0.35, -0.65, 0.1)), v3((0.35, -0.1, 0.85))), "#d8a078")), bl)


@bodyp("Naga Coil Body", "Armoured torso above great serpent coils.", "scales", "#2a7a6a", "naga serpent coil myth snake", surf="scales", size=1.4, sock=bip(neck_=(0, 0, 0.56), arm=(0.27, 0, 0.36), leg=(0.3, -0.05, -0.36), tail=(0.05, 0.42, -0.42), wing=(0.16, 0.16, 0.34), spine=(0, 0.18, 0.2), chest=(0, -0.19, 0.32), collar=(0, 0, 0.5)))
def _(s):
    q = [(0, 0.0, -0.05), (0.05, 0.05, -0.2)] + [((0.12 + 0.045 * a) * math.cos(a + 0.6), (0.12 + 0.045 * a) * math.sin(a + 0.6), -0.3 - 0.018 * a) for a in np.linspace(0.3, 6.9, 26)]
    b = B(0.03, E((0, 0, 0.3), (0.22, 0.15, 0.16)), TB([(0, 0, 0.2), (0, 0, 0.02), (0, 0.0, -0.15)], [0.15, 0.135, 0.15]), M(S((0.24, 0, 0.37), 0.085)), C((0, 0, 0.4), (0, 0, 0.56), 0.075, 0.02), TB(q, TP(0.15, 0.095, 28)), S((0.05, 0.4, -0.42), 0.09))
    bl = displace(TB([(0, -0.09, 0.26), (0, -0.1, 0.05), (0, -0.1, -0.12)], [0.085, 0.08, 0.085]), 0.006, ridge_pattern((0, 0, 1), 0.048, 4))
    ar = Z(U(TB([(0.21 * math.cos(a), 0.15 * math.sin(a), 0.42 - 0.05 * abs(math.cos(a))) for a in np.linspace(0, 2 * PI, 30)], [0.024] * 30), *[TR(SL([(-0.028, 0), (0.028, 0), (0, -0.09)], 0.018, 0.005), (0.14 * math.sin(a), -0.16 * math.cos(a), 0.4 - 0.02 * math.cos(a)), (0, 0, a)) for a in np.linspace(-1, 1, 5)]), GOLD)
    return J(0.0, b, Z(bl, "#e8d8a0"), ar)


@bodyp("Kraken Throne Body", "Barnacled mantle ringed with writhing tentacles.", "slime", "#7a2438", "kraken squid tentacle sea monster", size=1.5, res=230, sock=bip(neck_=(0, 0, 0.44), arm=(0.27, 0, 0.18), leg=(0.18, -0.02, -0.3), tail=(0, 0.28, -0.22), wing=(0.17, 0.18, 0.2), spine=(0, 0.26, 0.1), chest=(0, -0.27, 0.08), collar=(0, 0, 0.38)))
def _(s):
    b = B(0.05, E((0, 0, 0.08), (0.26, 0.24, 0.32)), E((0, 0, -0.2), (0.24, 0.23, 0.14)), M(S((0.25, 0, 0.18), 0.09)), C((0, 0, 0.3), (0, 0, 0.44), 0.1, 0.03))
    tn, sr, sd = [], [], []
    for i, a in enumerate(np.arange(9) * 2 * PI / 9 + 0.17):
        d, w = v3((math.cos(a), math.sin(a), 0)), v3((-math.sin(a), math.cos(a), 0)) * (0.12 * (-1) ** i)
        p = bezier(T(d * 0.16 + v3((0, 0, -0.2))), T(d * 0.38 + v3((0, 0, -0.26))), T(d * 0.45 + w + v3((0, 0, -0.5))), T(d * (0.62 if i % 2 else 0.5) + w * 1.8 + v3((0, 0, -0.44 + 0.1 * (i % 3)))), n=13)
        r = TP(0.08, 0.016, 13)
        tn.append(TB(p, r))
        c, h = suckers(p, r, T(v3((0, 0, -1)) + d * 0.6), 0.4, 1, 2)
        sr.append(c)
        sd.append(h)
    bn = []
    for x, z, r in ((0.12, 0.25, 0.034), (0.17, 0.19, 0.026), (-0.15, 0.02, 0.036), (-0.1, -0.03, 0.026), (-0.19, 0.08, 0.026), (0.06, -0.08, 0.028)):
        p = fy(b, x, z)
        bn.append(put(b, V(K((0, 0, 0), (0, 0, r), r, r * 0.6), 0.002, S((0, 0, r * 1.7), r * 0.55)), p)[0])
    k = U(*sr)
    return J(0.0, B(0.03, b, *tn), (V(k, 0.002, U(*sd)), [(grow(k, 0.002), "#f0b0a0")]), Z(U(*bn), "#e0dac8"))


@bodyp("Chimera Body", "Lion's front, goat's hind and a dragon's spine.", "flesh", "#c8903a", "chimera lion goat dragon myth hybrid", size=1.5, res=230, sock=quad(tail=(0, 0.6, 0.06), spine=(0, -0.16, 0.27)))
def _(s):
    b = horse_(1.05)
    fr = tufts(b, [d for d in fib(110, -0.8)], (0, -0.42, 0.1), 0.6, 0.11, 0.03, (0, 0.55, -0.35), seed=s)
    gt = tufts(b, [d for d in fib(90, -0.8) if d[1] > -0.4], (0, 0.36, 0.0), 0.6, 0.09, 0.021, (0, 0.2, -0.8), seed=s + 1)
    sp = Z(U(*[cone(tz(b, 0, y), (0, 0.7, 1), 0.13 - 0.2 * abs(y - 0.1), 0.034, 0.008) for y in np.linspace(-0.08, 0.42, 6)]), "#3a7a4a")
    sc = displace(b, 0.007, cell_pattern(0.05, s))
    zn = (E((0, 0.08, 0.2), (0.26, 0.3, 0.17)), "#3a7a4a")
    return J(0.0, tint(sc, zn), Z(fr, "#8a4a1a"), Z(gt, "#d8d0c4"), sp)
