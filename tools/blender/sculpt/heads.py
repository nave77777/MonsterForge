"""
Head builders. Origin = centre of the neck cut (z = 0), creature faces -Y.
Every builder returns (shape, info) where info carries attachment hints.
"""
import math

import numpy as np

from kit import *  # noqa: F401,F403
from sdf import above, blend, box, capsule, carve, cell_pattern, clip_plane, cylinder, displace, ellipsoid, intersect
from sdf import mirror_x, polygon_slab, ridge_pattern, round_cone, sphere, torus, transform, tube, union, wave_noise


def _rotx(p, pivot, a):
    y, z = p[1] - pivot[1], p[2] - pivot[2]
    return (p[0], pivot[1] + y * math.cos(a) - z * math.sin(a), pivot[2] + y * math.sin(a) + z * math.cos(a))


def _chain_pt(p0, p1, t):
    return lerp(p0, p1, t)


# ---------------------------------------------------------------------------
# Vertebrate head (reptiles, mammals, fish, demons, zombies, skulls)
# ---------------------------------------------------------------------------


def organic_head(p, seed=0):
    nr, _ = p.get("neck", (0.13, 0.18))
    cy, cz, crx, cry, crz = p.get("cranium", (0.03, 0.28, 0.16, 0.19, 0.15))
    sn = dict(len=0.25, w0=0.12, h0=0.1, w1=0.07, h1=0.06, droop=0.03, z=cz - 0.03)
    sn.update(p.get("snout", {}))
    s0 = (0, cy - cry * 0.55, sn["z"])
    s1 = (0, s0[1] - sn["len"], sn["z"] - sn["droop"])

    def sw(t):
        return sn["w0"] + (sn["w1"] - sn["w0"]) * t

    def sh(t):
        return sn["h0"] + (sn["h1"] - sn["h0"]) * t

    jw = dict(len=sn["len"] * 0.92, w0=sn["w0"] * 0.92, h0=sn["h0"] * 0.55, w1=sn["w1"] * 0.8, h1=sn["h1"] * 0.45, open=0.0)
    jw.update(p.get("jaw", {}))
    hinge = (0, s0[1] + 0.03, sn["z"] - sn["h0"] * 0.95)
    j0 = hinge
    j1 = (0, hinge[1] - jw["len"], hinge[2] - 0.01 - jw.get("drop", 0.0))
    j0r, j1r = _rotx(j0, hinge, jw["open"]), _rotx(j1, hinge, jw["open"])

    neck = round_cone((0, 0.05, 0), (0, cy + 0.03, cz - crz * 0.4), nr * 1.08, nr)
    cranium = ellipsoid((0, cy, cz), (crx, cry, crz))
    masseter = mirror_x(ellipsoid((crx * 0.78, hinge[1] + 0.03, hinge[2] + 0.05), (0.05, 0.07, 0.07)))
    snout = ellip_chain(s0, s1, (sn["w0"], sn["h0"]), (sn["w1"], sn["h1"]), n=5, k=0.04)
    lower = ellip_chain(j0r, j1r, (jw["w0"], jw["h0"]), (jw["w1"], jw["h1"]), n=5, k=0.03)

    head = blend(0.06, neck, cranium, masseter)
    head = blend(p.get("snout_blend", 0.05), head, snout)
    head = blend(0.03 if jw["open"] > 0.15 else 0.025, head, lower)

    protect = []
    # Mouth line for closed jaws.
    if jw["open"] < 0.15:
        pts = []
        for t in np.linspace(0.98, 0.0, 6):
            c = _chain_pt(s0, s1, t)
            pts.append((sw(t) * (0.15 if t > 0.95 else 0.93), c[1] - (0.01 if t > 0.95 else 0), c[2] - sh(t) * 0.82))
        head = carve(head, 0.006, mirror_x(tube(pts, [0.006] * len(pts))))

    # Teeth.
    th = p.get("teeth")
    if th:
        n, size = th.get("count", 8), th.get("size", 0.014)
        rows = []
        if th.get("upper", True):
            for side in (1,):
                teeth = []
                for i, t in enumerate(np.linspace(0.12, 0.96, n)):
                    c = _chain_pt(s0, s1, t)
                    base = (sw(t) * th.get("inset", 0.72) * side, c[1], c[2] - sh(t) * 0.8)
                    s = size * (1.9 if i in th.get("fangs", ()) else 1.0) * (0.8 + 0.4 * ((i * 7919 + seed) % 10) / 10)
                    tip = (base[0] * 1.02, base[1] - s * 0.4, base[2] - s * 2.3)
                    # Root sunk inside the snout so every tooth is anchored (no floating shells).
                    root = (base[0] * 0.55, base[1], base[2] + sh(t) * 0.45)
                    teeth.append(blend(s * 0.3, round_cone(root, base, s * 0.7, s * 0.6), round_cone(base, tip, s * 0.55, MIN_TIP)))
                rows.append(mirror_x(union(*teeth)))
        if th.get("lower", True) and jw["open"] > 0.12:
            teeth = []
            for i, t in enumerate(np.linspace(0.15, 0.94, max(n - 1, 2))):
                c = _chain_pt(j0, j1, t)
                w = jw["w0"] + (jw["w1"] - jw["w0"]) * t
                h = jw["h0"] + (jw["h1"] - jw["h0"]) * t
                base = (w * th.get("inset", 0.72), c[1], c[2] + h * 0.75)
                tip = (base[0], base[1] - size * 0.3, base[2] + size * 2.0)
                root = (base[0] * 0.55, base[1], base[2] - h * 0.45)
                base, tip, root = (_rotx(q, hinge, jw["open"]) for q in (base, tip, root))
                teeth.append(blend(size * 0.3, round_cone(root, base, size * 0.65, size * 0.55), round_cone(base, tip, size * 0.5, MIN_TIP)))
            rows.append(mirror_x(union(*teeth)))
        if rows:
            teeth_all = union(*rows)
            protect.append(teeth_all)
            head = blend(0.004, head, teeth_all)
        if jw["open"] > 0.2 and th.get("tongue", True):
            tg = ellip_chain(_rotx((0, hinge[1] - 0.02, hinge[2] + 0.03), hinge, jw["open"]),
                             _rotx((0, hinge[1] - jw["len"] * 0.7, hinge[2] + 0.025), hinge, jw["open"]),
                             (jw["w0"] * 0.5, 0.02), (jw["w1"] * 0.4, 0.015), n=3, k=0.02)
            head = blend(0.01, head, tg)

    for tk in p.get("tusks", []):
        tsk = mirror_x(horn(tk["base"], tk["dir"], tk["len"], tk["r"], curl=tk.get("curl", 0.6), rings=True))
        protect.append(tsk)
        head = blend(0.01, head, tsk)

    # Nose.
    tip = s1
    if p.get("nose_pad"):
        pad = ellipsoid((0, tip[1] - 0.006, tip[2] + sn["h1"] * 0.35), (sn["w1"] * 0.8, sn["w1"] * 0.55, sn["h1"] * 0.6))
        head = blend(0.015, head, pad)
    if p.get("nostrils", True):
        nr_ = sn["w1"] * p.get("nostril_size", 0.22)
        head = carve(head, 0.006, mirror_x(nostril_cut((sn["w1"] * 0.42, tip[1] - sn["h1"] * 0.2, tip[2] + sn["h1"] * 0.55), nr_)))

    # Brow ridges and eyes.
    ey = p.get("eyes")
    if ey:
        positions = ey.get("positions") or [ey["pos"]]
        r = ey.get("r", 0.035)
        for pos in positions:
            if p.get("skull"):
                head = carve(head, 0.01, mirror_x(sphere(pos, r * 1.5)) if pos[0] != 0 else sphere(pos, r * 1.5))
                continue
            add, cut = eye(pos, r, lid=ey.get("lid", 0.45))
            m = (lambda s: mirror_x(s)) if pos[0] != 0 else (lambda s: s)
            head = carve(head, 0.012, m(cut))
            if p.get("brow", 0) and pos[0] != 0:
                bx, byy, bz = pos
                head = blend(0.025, head, m(capsule((bx * 0.35, byy - r * 0.3, bz + r * 1.25), (bx + r * 1.4, byy + r * 0.6, bz + r * 1.15), p["brow"])))
            head = blend(0.006, head, m(add))
            protect.append(m(sphere(pos, r * 1.25)))

    # Ears.
    for ear in p.get("ears", []):
        ex, eyy, ez = ear["pos"]
        size = ear["size"]
        tilt = ear.get("tilt", (0.3, 0.4, 0))
        if ear["type"] == "pointed":
            e = blend(0.02, ellipsoid((ex, eyy, ez), (size * 0.3, size * 0.7, size), tilt),
                      round_cone((ex, eyy + size * 0.2, ez + size * 0.5), (ex + size * 0.6, eyy + size * 0.6, ez + size * 1.6), size * 0.35, MIN_TIP))
            bowl = ellipsoid((ex + size * 0.2, eyy - size * 0.22, ez + size * 0.15), (size * 0.07, size * 0.3, size * 0.55), tilt)
        elif ear["type"] == "round":
            e = ellipsoid((ex, eyy, ez), (size * 0.35, size * 0.75, size * 0.8), tilt)
            bowl = ellipsoid((ex, eyy - size * 0.2, ez + size * 0.05), (size * 0.22, size * 0.45, size * 0.55), tilt)
        elif ear["type"] == "long":
            e = ellipsoid((ex, eyy, ez), (size * 0.3, size * 0.55, size * 1.2), tilt)
            bowl = ellipsoid((ex, eyy - size * 0.18, ez), (size * 0.16, size * 0.35, size * 0.95), tilt)
        else:  # fin / frill
            e = ellipsoid((ex, eyy, ez), (size * 0.15, size * 0.9, size * 0.9), tilt)
            bowl = None
        head = blend(0.025, head, mirror_x(e))
        if bowl is not None:
            head = carve(head, 0.008, mirror_x(bowl))

    # Horns.
    for h in p.get("horns", []):
        hs = horn(h["base"], h["dir"], h["len"], h["r"], curl=h.get("curl", 0.5), side_sweep=h.get("sweep", 0.0))
        hs = mirror_x(hs) if h["base"][0] != 0 else hs
        protect.append(hs)
        head = blend(h.get("k", 0.02), head, hs)

    # Mane / ruff: tufts radiating from a ring behind the face.
    mane = p.get("mane")
    if mane:
        tufts = []
        R, zc, yc, n, L = mane["r"], mane["z"], mane["y"], mane["n"], mane["len"]
        for i in range(n):
            a = -math.pi * 0.95 + 1.9 * math.pi * i / (n - 1)
            for ring in range(mane.get("rings", 2)):
                rr = R * (1 + 0.25 * ring)
                base = (math.sin(a) * rr, yc + ring * 0.06, zc + math.cos(a) * rr)
                out = (math.sin(a), 0.6 + 0.2 * ring, math.cos(a))
                tip = tuple(b + o * L * (1 - 0.15 * ring) for b, o in zip(base, out))
                tufts.append(round_cone(base, tip, L * 0.42, L * 0.12))
        head = blend(max(L * 0.5, 0.03), head, blend(L * 0.3, *tufts))

    for s in p.get("add", []):
        head = blend(p.get("add_k", 0.02), head, s)
    for s in p.get("cut", []):
        head = carve(head, p.get("cut_k", 0.006), s)

    if p.get("surface"):
        mask = keep_off(*protect) if protect else None
        head = surface(head, p["surface"], p.get("size", 0.6), seed, mask=mask, amp_mul=p.get("amp", 1.0), flow=p.get("flow", (0, 1, -0.3)))
    for s in p.get("post_cut", []):
        head = carve(head, 0.004, s)
    return above(head, 0.0), {"attach": "neck cut at origin (flat face, z=0)"}


# ---------------------------------------------------------------------------
# Beaked heads (birds, turtles)
# ---------------------------------------------------------------------------


def beak_head(p, seed=0):
    cz = p.get("cz", 0.27)
    cr = p.get("cranium", (0.13, 0.15, 0.13))
    neck = round_cone((0, 0.05, 0), (0, 0.02, cz - 0.08), p.get("neck_r", 0.1), p.get("neck_r", 0.1) * 0.9)
    cranium = ellipsoid((0, 0.01, cz), cr)
    b = p["beak"]
    by0 = -cr[1] * 0.75
    up_pts = bezier((0, by0, cz + 0.01), (0, by0 - b["len"] * 0.5, cz + b.get("arch", 0.03)),
                    (0, by0 - b["len"] * 0.95, cz - 0.01), (0, by0 - b["len"], cz - b.get("hook", 0.06)), n=7)
    radii = [b["w"] * (1 - i / 6) ** 0.8 + MIN_TIP for i in range(7)]
    upper = blend(0.02, tube(up_pts, radii), ellipsoid((0, by0 - b["len"] * 0.25, cz - 0.015), (b["w"] * 0.95, b["len"] * 0.3, b["w"] * 0.8)))
    lo_pts = bezier((0, by0 + 0.01, cz - b["w"] * 0.9), (0, by0 - b["len"] * 0.4, cz - b["w"] * 0.9 - b.get("gape", 0.0)),
                    (0, by0 - b["len"] * 0.75, cz - b["w"] * 0.6 - b.get("gape", 0.0)), (0, by0 - b["len"] * 0.82, cz - b["w"] * 0.55 - b.get("gape", 0)), n=6)
    lower = tube(lo_pts, [b["w"] * 0.7 * (1 - i / 5) + MIN_TIP for i in range(6)])
    head = blend(0.06, neck, cranium)
    head = blend(0.02, head, upper)
    head = blend(0.015, head, lower)
    # Beak seam and nostrils (cere).
    head = carve(head, 0.004, mirror_x(nostril_cut((b["w"] * 0.45, by0 - b["len"] * 0.18, cz + b["w"] * 0.6), b["w"] * 0.18)))
    # Eyes.
    e = p["eye"]
    add, cut = eye(e["pos"], e["r"], lid=e.get("lid", 0.35))
    head = carve(head, 0.01, mirror_x(cut))
    if p.get("brow"):
        head = blend(0.02, head, mirror_x(capsule((e["pos"][0] * 0.5, e["pos"][1] - 0.01, e["pos"][2] + e["r"] * 1.2),
                                                   (e["pos"][0] + e["r"], e["pos"][1] + e["r"], e["pos"][2] + e["r"] * 1.1), p["brow"])))
    head = blend(0.006, head, mirror_x(add))
    for s in p.get("add", []):
        head = blend(0.02, head, s)
    protect = [upper, lower, mirror_x(sphere(e["pos"], e["r"] * 1.3))]
    head = surface(head, p.get("surface", "feathers"), 0.5, seed, mask=keep_off(*protect, falloff=0.015), flow=(0, 1, -0.2))
    # Beak keratin growth lines.
    head = displace(head, 0.0015, ridge_pattern((0, 1, 0.3), 0.012), mask=lambda P: 1 - keep_off(upper, lower, falloff=0.01)(P))
    return above(head, 0.0), {"attach": "neck cut at origin"}


# ---------------------------------------------------------------------------
# Insect / arachnid heads
# ---------------------------------------------------------------------------


def insect_head(p, seed=0):
    cz = p.get("cz", 0.2)
    hr = p.get("head", (0.15, 0.13, 0.13))
    neck = round_cone((0, 0.04, 0), (0, 0.01, cz - 0.05), p.get("neck_r", 0.08), p.get("neck_r", 0.08) * 0.9)
    capsule_ = ellipsoid((0, -0.02, cz), hr, p.get("tilt", (0, 0, 0)))
    head = blend(0.03, neck, capsule_)
    protect = []
    # Compound / simple eyes.
    eyes = []
    for e in p.get("eyes", []):
        es = ellipsoid(e["pos"], e["r"]) if isinstance(e["r"], (tuple, list)) else sphere(e["pos"], e["r"])
        eyes.append(mirror_x(es) if e["pos"][0] != 0 else es)
    if eyes:
        ey = union(*eyes)
        head = blend(0.008, head, ey)
        protect.append(ey)
    # Mandibles / chelicerae.
    m = p.get("mandibles")
    if m:
        b = m["base"]
        pts = bezier(b, (b[0] + m["spread"], b[1] - m["len"] * 0.5, b[2] - 0.01),
                     (b[0] + m["spread"] * 0.4, b[1] - m["len"] * 0.95, b[2] - 0.02), (b[0] - m["spread"] * 0.35, b[1] - m["len"], b[2] - 0.02), n=7)
        mand = blade_path(pts, [m["r"] * (1.1 - i / 7) + MIN_TIP for i in range(7)], m["r"] * 0.55)
        inner = []
        for i in (2, 3, 4):
            q = pts[i]
            inner.append(round_cone(q, (q[0] - m["r"] * 1.8, q[1] - 0.004, q[2]), m["r"] * 0.45, MIN_TIP))
        mand = union(mand, *inner)
        head = blend(0.01, head, mirror_x(mand))
        protect.append(mirror_x(mand))
    # Antennae: beaded segments.
    a = p.get("antennae")
    if a:
        pts = bezier(a["base"], (a["base"][0] + a["spread"] * 0.3, a["base"][1] - a["len"] * 0.3, a["base"][2] + a["len"] * 0.4),
                     (a["base"][0] + a["spread"], a["base"][1] - a["len"] * 0.6, a["base"][2] + a["len"] * 0.7),
                     (a["base"][0] + a["spread"] * 1.3, a["base"][1] - a["len"] * 0.5 + a.get("droop", 0), a["base"][2] + a["len"] * 0.9), n=12)
        segs = [sphere(q, a["r"] * (1.25 - 0.3 * i / 12)) for i, q in enumerate(pts)]
        ant = blend(0.006, tube(pts, [a["r"]] * len(pts)), *segs)
        if a.get("club"):
            ant = blend(0.01, ant, ellipsoid(pts[-1], (a["r"] * 2.2, a["r"] * 3, a["r"] * 2.2)))
        head = blend(0.01, head, mirror_x(ant))
    for h in p.get("horns", []):
        hs = horn(h["base"], h["dir"], h["len"], h["r"], curl=h.get("curl", 0.5), rings=False)
        hs = mirror_x(hs) if h["base"][0] != 0 else hs
        head = blend(0.03, head, hs)
    for s in p.get("add", []):
        head = blend(0.015, head, s)
    for s in p.get("cut", []):
        head = carve(head, 0.004, s)
    # Hairs for spiders, ommatidia on eyes, sutures on capsule.
    if eyes:
        eyemask = lambda P: 1 - keep_off(*eyes, falloff=0.004)(P)  # noqa: E731
        head = displace(head, 0.0025, cell_pattern(0.008, seed), mask=eyemask)
    head = surface(head, p.get("surface", "chitin"), 0.4, seed, mask=keep_off(*protect) if protect else None)
    for s in p.get("post_cut", []):
        head = carve(head, 0.003, s)
    return above(head, 0.0), {"attach": "neck cut at origin"}


# ---------------------------------------------------------------------------
# Cephalopods & jellies
# ---------------------------------------------------------------------------


def cephalopod_head(p, seed=0):
    mz = p.get("mz", 0.3)
    mantle = ellipsoid((0, p.get("my", 0.06), mz), p.get("mantle", (0.18, 0.22, 0.24)), (p.get("mtilt", -0.4), 0, 0))
    base = ellipsoid((0, -0.02, 0.1), (0.15, 0.13, 0.1))
    head = blend(0.06, base, mantle)
    e = p["eye"]
    add, cut = eye(e["pos"], e["r"], lid=0.3)
    head = carve(head, 0.01, mirror_x(cut))
    head = blend(0.008, head, mirror_x(add))
    # W-shaped pupil slit carved into the eyeball.
    ex, eyy, ez = e["pos"]
    head = carve(head, 0.002, mirror_x(box((ex + e["r"] * 0.35, eyy - e["r"] * 0.7, ez), (e["r"] * 0.4, e["r"] * 0.35, e["r"] * 0.12), (0, 0, -0.6))))
    arms = []
    n = p.get("arms", 8)
    for i in range(n):
        a = 2 * math.pi * (i + 0.5) / n
        b = (math.sin(a) * 0.09, -0.02 + math.cos(a) * 0.09 - 0.03, 0.06)
        mid = (math.sin(a) * 0.17, -0.02 + math.cos(a) * 0.17 - 0.05, 0.02)
        tip = (math.sin(a) * 0.21, -0.02 + math.cos(a) * 0.21 - 0.02, 0.06 + 0.04 * ((i % 2) - 0.5))
        arms.append(tube([b, mid, tip], [0.045, 0.03, MIN_TIP * 1.4]))
        # Suckers on the underside.
        for t in (0.35, 0.6, 0.8):
            q = lerp(b, mid, t * 1.5) if t < 0.66 else lerp(mid, tip, (t - 0.5) * 2)
            arms.append(torus((q[0], q[1], q[2] - 0.022 * (1 - t)), 0.008, 0.003))
    head = blend(0.03, head, union(*arms))
    if p.get("siphon", True):
        head = blend(0.02, head, round_cone((0.1, 0.08, 0.15), (0.16, 0.12, 0.1), 0.03, 0.022))
    for s in p.get("add", []):
        head = blend(0.02, head, s)
    head = surface(head, p.get("surface", "skin"), 0.5, seed, mask=keep_off(mirror_x(sphere(e["pos"], e["r"] * 1.3))), amp_mul=1.5)
    return above(head, 0.0), {"attach": "underside at origin"}


def jelly_head(p, seed=0):
    bz = 0.22
    bell = clip_plane(ellipsoid((0, 0, bz), (0.26, 0.26, 0.2)), (0, 0, bz - 0.02), (0, 0, 1), k=0.02)
    rim = []
    for i in range(16):
        a = 2 * math.pi * i / 16
        rim.append(sphere((math.cos(a) * 0.245, math.sin(a) * 0.245, bz - 0.02), 0.035))
    body = blend(0.02, bell, union(*rim))
    stem = round_cone((0, 0, 0), (0, 0, bz), 0.1, 0.12)
    arms = []
    for i in range(6):
        a = 2 * math.pi * i / 6 + 0.3
        pts = [(math.cos(a) * 0.08, math.sin(a) * 0.08, bz - 0.04), (math.cos(a) * 0.15, math.sin(a) * 0.15, 0.1),
               (math.cos(a) * 0.12, math.sin(a) * 0.12, 0.02)]
        arms.append(tube(pts, [0.035, 0.03, 0.022]))
    head = blend(0.03, body, stem, union(*arms))
    # Radial canals on the bell (ridges) and frilled arm edges.
    head = displace(head, 0.004, lambda P: np.cos(np.arctan2(P[:, 1], P[:, 0]) * 16) * np.clip((P[:, 2] - bz) / 0.05, 0, 1))
    head = surface(head, "slime", 0.5, seed, amp_mul=1.5)
    # Glowing nodes inside the bell rim.
    head = blend(0.01, head, union(*[sphere((math.cos(a) * 0.17, math.sin(a) * 0.17, bz + 0.12), 0.025)
                                     for a in np.linspace(0, 2 * math.pi, 6, endpoint=False)]))
    return above(head, 0.0), {"attach": "stem base at origin"}


# ---------------------------------------------------------------------------
# Hard-surface heads
# ---------------------------------------------------------------------------


def machine_head(p, seed=0):
    cz = p.get("cz", 0.25)
    w, d, h = p.get("dims", (0.17, 0.2, 0.14))
    neck = cylinder((0, 0.02, 0), (0, 0.02, cz - h * 0.6), 0.09, round_r=0.01)
    collar = union(*[torus((0, 0.02, z), 0.095, 0.012) for z in (0.04, 0.08)])
    cranium = box((0, 0, cz), (w, d, h), round_r=p.get("round", 0.04))
    head = union(neck, collar, cranium)
    jaw = p.get("jaw")
    if jaw:
        j = box((0, -d * 0.35, cz - h * 0.95), (w * 0.85, d * 0.75, h * 0.35), (jaw.get("open", 0.2), 0, 0), round_r=0.02)
        head = union(head, j)
        if jaw.get("teeth"):
            teeth = []
            for i in range(7):
                x = -w * 0.7 + i * w * 1.4 / 6
                teeth.append(box((x, -d * 1.0, cz - h * 0.62), (0.012, 0.012, 0.03), (0, 0, 0), round_r=0.004))
            head = union(head, *teeth)
    cuts = []
    # Visor / eye lenses.
    vis = p.get("visor")
    if vis == "slit":
        cuts.append(box((0, -d - 0.02, cz + h * 0.25), (w * 0.8, 0.05, 0.022), round_r=0.01))
        head = carve(head, 0.003, *cuts)
        head = union(head, box((0, -d + 0.015, cz + h * 0.25), (w * 0.78, 0.02, 0.016), round_r=0.008))
    for lens in p.get("lenses", []):
        x, z, r = lens
        head = carve(head, 0.003, mirror_x(cylinder((x, -d - 0.03, z), (x, -d + 0.03, z), r * 1.15)) if x else cylinder((0, -d - 0.03, z), (0, -d + 0.03, z), r * 1.15))
        ln = cylinder((x, -d - 0.004, z), (x, -d + 0.04, z), r, round_r=r * 0.3)
        ring = torus((x, -d - 0.006, z), r * 1.08, r * 0.14, (math.pi / 2, 0, 0))
        head = union(head, mirror_x(union(ln, ring)) if x else union(ln, ring))
    # Panel lines, vents and bolts.
    grooves = [box((0, 0, cz + h * 0.98), (0.004, d * 1.1, 0.01)),
               mirror_x(box((w * 0.98, 0, cz), (0.01, d * 1.1, 0.004))),
               mirror_x(box((w * 0.55, d * 0.98, cz), (0.004, 0.01, h * 1.1)))]
    for i in range(p.get("vents", 4)):
        grooves.append(mirror_x(box((w + 0.005, -d * 0.4 + i * 0.03, cz - h * 0.3), (0.012, 0.006, h * 0.35), round_r=0.003)))
    head = carve(head, 0.002, *grooves)
    bolts = []
    for (x, y, z) in p.get("bolts", [(w * 0.75, -d * 0.98, cz + h * 0.75), (w * 0.75, -d * 0.98, cz - h * 0.6)]):
        bolts.append(mirror_x(cylinder((x, y + 0.006, z), (x, y - 0.006, z), 0.012, round_r=0.004)))
    head = union(head, *bolts)
    for s in p.get("add", []):
        head = union(head, s) if p.get("hard", True) else blend(0.02, head, s)
    for s in p.get("cut", []):
        head = carve(head, 0.003, s)
    if p.get("wear"):
        head = displace(head, 0.0025, cell_pattern(0.05, seed, jitter=1.0))
    return above(head, 0.0), {"attach": "neck cylinder base at origin"}


def golem_head(p, seed=0):
    rng = np.random.default_rng(seed)
    blocks = [box((0, 0.02, 0.27), (0.17, 0.17, 0.15), (0.05, 0.03, -0.04), round_r=0.03),
              box((0, -0.12, 0.17), (0.15, 0.1, 0.07), (-0.1, 0, 0.03), round_r=0.025),  # jaw slab
              box((0, -0.11, 0.37), (0.19, 0.07, 0.04), (0.15, 0, 0.02), round_r=0.02),  # brow slab
              cylinder((0, 0.04, 0), (0, 0.03, 0.16), 0.13, round_r=0.03)]
    for i in range(p.get("rubble", 6)):
        c = (rng.uniform(-0.17, 0.17), rng.uniform(-0.05, 0.15), rng.uniform(0.2, 0.42))
        blocks.append(box(c, tuple(rng.uniform(0.03, 0.06, 3)), tuple(rng.uniform(-0.4, 0.4, 3)), round_r=0.012))
    head = blend(0.012, *blocks)
    # Glowing eye cavities: carve then set an inner core.
    for x in (0.08,):
        head = carve(head, 0.01, mirror_x(sphere((x, -0.17, 0.3), 0.042)))
        head = union(head, mirror_x(sphere((x, -0.14, 0.3), 0.03)))
    cracks = []
    for i in range(7):
        a = (rng.uniform(-0.15, 0.15), rng.uniform(-0.2, 0.1), rng.uniform(0.18, 0.42))
        b = tuple(x + rng.uniform(-0.08, 0.08) for x in a)
        cracks.append(round_cone(a, b, 0.006, 0.003))
    head = carve(head, 0.003, *cracks)
    for s in p.get("add", []):
        head = blend(0.01, head, s)
    head = surface(head, "stone", 0.6, seed)
    return above(head, 0.0), {"attach": "neck base at origin"}


def blob_head(p, seed=0):
    rng = np.random.default_rng(seed)
    lobes = [ellipsoid((0, 0, 0.25), (0.2, 0.19, 0.2))]
    for i in range(p.get("lobes", 6)):
        c = tuple(rng.uniform(-0.15, 0.15, 3) + np.array([0, 0, 0.26]))
        lobes.append(sphere(c, rng.uniform(0.07, 0.12)))
    lobes.append(round_cone((0, 0.03, 0), (0, 0, 0.15), 0.13, 0.15))
    head = blend(0.06, *lobes)
    protect = []
    for e in p.get("eyes", []):
        add, cut = eye(e[0], e[1], lid=0.35)
        head = carve(head, 0.01, cut)
        head = blend(0.006, head, add)
        protect.append(sphere(e[0], e[1] * 1.3))
    for m in p.get("mouths", []):
        c, w, ang = m
        mouth = ellipsoid(c, (w, w * 0.5, w * 0.35), (0, 0, ang))
        head = carve(head, 0.01, mouth)
        teeth = []
        for i in range(6):
            t = (i / 5 - 0.5) * 1.6
            teeth.append(round_cone((c[0] + t * w * 0.6, c[1] - w * 0.15, c[2] + w * 0.3), (c[0] + t * w * 0.6, c[1] - w * 0.2, c[2] + w * 0.05), w * 0.12, MIN_TIP))
            teeth.append(round_cone((c[0] + t * w * 0.55, c[1] - w * 0.15, c[2] - w * 0.3), (c[0] + t * w * 0.55, c[1] - w * 0.2, c[2] - w * 0.06), w * 0.11, MIN_TIP))
        tt = union(*teeth)
        head = blend(0.004, head, tt)
        protect.append(tt)
    for s in p.get("add", []):
        head = blend(0.03, head, s)
    head = surface(head, p.get("surface", "slime"), 0.6, seed, mask=keep_off(*protect) if protect else None, amp_mul=1.6)
    return above(head, 0.0), {"attach": "base at origin"}
