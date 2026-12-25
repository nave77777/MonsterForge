"""Category F — Special appendages (35). Origin = attachment base."""
import math

import numpy as np

from heads import organic_head
from limbs import organic_limb, tentacle_limb
from misc import base_pad, finish, pipe, spiral_shell, tank, chain_links
from appendages import crystal_cluster
from kit import MIN_TIP, blade_path, claw, eye, horn, keep_off, spike_row, surface
from sdf import (above, blend, box, carve, cell_pattern, clip_plane, cylinder, displace, ellipsoid, mirror_x,
                 polygon_slab, ridge_pattern, round_cone, shell, sphere, torus, transform, tube, union, wave_noise, bezier)

S = []

# Web category for each special item (existing editor shelves where they fit).
def sp(n, name, desc, sub, material, color, fn, seed, web="special", tags=(), mirrorable=False):
    S.append(dict(id=f"MF_SPECIAL_{n:03d}", name=name, desc=desc, sub=sub, material=material, color=color,
                  web_category=web, tags=list(tags), mirrorable=mirrorable, build=lambda f=fn, s=seed: f(s)))


def _wrap(shape, attach, kind=None, size=0.5, seed=0, mask=None, amp=1.0):
    if kind:
        shape = surface(shape, kind, size, seed, mask=mask, amp_mul=amp)
    return above(shape, -0.001), {"attach": attach}


def horn_pair(seed, curl, length, r, sweep=0.0, spread=0.14, rings=True):
    base = blend(0.03, ellipsoid((0, 0, 0.02), (spread + 0.08, 0.1, 0.05)))
    h = mirror_x(horn((spread, 0, 0.03), (0.5, 0.2, 1), length, r, curl=curl, side_sweep=sweep, rings=rings))
    return _wrap(blend(0.02, base, h), "Saddle base sits on the skull top", "bone", 0.5, seed, amp=0.6)


def antler_pair(seed):
    from catalog_heads import antler
    base = ellipsoid((0, 0, 0.02), (0.2, 0.1, 0.05))
    return _wrap(blend(0.02, base, mirror_x(antler((0.1, 0, 0.02), 1.1))), "Saddle base on skull top", "bone", 0.5, seed, amp=0.6)


def spike_strip(seed, n=6, length=0.7, size=0.06, curved=True):
    pts = [(0, -length / 2 + length * i / (n - 1), 0.03) for i in range(n)]
    strip = round_cone((0, -length / 2 - 0.03, 0.0), (0, length / 2 + 0.03, 0.0), 0.06, 0.05)
    strip = clip_plane(strip, (0, 0, 0), (0, 0, 1))
    spikes = [horn(q, (0, 0.5, 1), size * (1.4 - abs(i - n / 2) / n), size * 0.4, curl=-0.5 if curved else 0, rings=False) for i, q in enumerate(pts)]
    return _wrap(blend(0.015, strip, *spikes), "Flat strip along the spine", "bone", 0.5, seed, amp=0.6)


def spike_band(seed, r=0.1, n=5, size=0.08, height=0.08):
    band = carve(cylinder((0, 0, 0), (0, 0, height), r + 0.025, round_r=0.008), 0.004, cylinder((0, 0, -0.1), (0, 0, 0.2), r - 0.005))
    spikes = [horn((math.cos(a) * (r + 0.02), math.sin(a) * (r + 0.02), height / 2), (math.cos(a), math.sin(a), 0.4), size, size * 0.35, curl=0.2, rings=False)
              for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    return _wrap(blend(0.008, band, *spikes), "Ring slides over a limb or tail (inner radius %.2f u)" % r, "bone", 0.4, seed, amp=0.6)


def head_spikes(seed):
    cap = clip_plane(shell(ellipsoid((0, 0, 0.0), (0.2, 0.22, 0.16)), 0.035), (0, 0, 0.0), (0, 0, 1), k=0.01)
    spikes = []
    for i, (x, y) in enumerate([(0, -0.12), (0.08, -0.06), (-0.08, -0.06), (0, 0.0), (0.12, 0.04), (-0.12, 0.04), (0, 0.12), (0.07, 0.14), (-0.07, 0.14)]):
        z = 0.16 * math.sqrt(max(1 - (x / 0.2) ** 2 - (y / 0.22) ** 2, 0))
        spikes.append(horn((x, y, z), (x * 2, y * 2 + 0.6, 1), 0.12 - 0.005 * i, 0.025, curl=-0.3, rings=False))
    return _wrap(blend(0.01, cap, *spikes), "Skullcap fits over a head", "bone", 0.5, seed, amp=0.6)


def tentacles(seed, n, r0, length):
    rng = np.random.default_rng(seed)
    base = base_pad(0.1 + r0, 0.05)
    ts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        d = np.array([math.cos(a) * 0.5, math.sin(a) * 0.5, 1.0])
        p0 = (math.cos(a) * r0, math.sin(a) * r0, 0.02)
        pts = bezier(p0, tuple(np.array(p0) + d * length * 0.4), tuple(np.array(p0) + d * length * 0.7 + rng.uniform(-0.15, 0.15, 3)),
                     tuple(np.array(p0) + d * length + rng.uniform(-0.2, 0.2, 3)), n=7)
        ts.append(tube(pts, [max(r0 * (1 - k / 6) ** 0.9, MIN_TIP * 1.3) for k in range(7)]))
    return _wrap(blend(0.03, base, *ts), "Pad base on any surface", "slime", 0.6, seed, amp=1.2)


def extra_mouth(seed):
    pad = ellipsoid((0, 0, 0.03), (0.17, 0.12, 0.08))
    lips = torus((0, 0, 0.09), 0.09, 0.03, (0, 0, 0))
    lips = transform(lips, (0, 0, 0), (0, 0, 0))
    m = blend(0.02, pad, ellipsoid((0, 0, 0.08), (0.12, 0.09, 0.05)))
    m = carve(m, 0.01, ellipsoid((0, 0, 0.12), (0.08, 0.05, 0.05)))
    teeth = []
    for a in np.linspace(0, 2 * math.pi, 12, endpoint=False):
        b = (math.cos(a) * 0.085, math.sin(a) * 0.055, 0.1)
        teeth.append(blend(0.004, round_cone((b[0] * 1.2, b[1] * 1.2, 0.08), b, 0.014, 0.012), round_cone(b, (b[0] * 0.55, b[1] * 0.55, 0.115), 0.012, MIN_TIP)))
    tt = union(*teeth)
    return _wrap(blend(0.004, m, tt), "Flesh pad on any surface", "warty", 0.5, seed, mask=keep_off(tt))


def eye_pad(seed, eyes):
    pad = ellipsoid((0, 0, 0.03), (0.16, 0.14, 0.07))
    protect = []
    for c, r in eyes:
        add, cut = eye(c, r, lid=0.35)
        # eye() faces -Y; rotate design so the eyes look up/out of the pad: place them on the pad top.
        pad = carve(pad, 0.008, cut)
        pad = blend(0.006, pad, add)
        protect.append(sphere(c, r * 1.3))
    return _wrap(pad, "Pad with eyes facing -Y (front)", "skin", 0.4, seed, mask=keep_off(*protect))


def gills(seed):
    base = ellipsoid((0, 0, 0.02), (0.06, 0.16, 0.05))
    fronds = []
    for i, ang in enumerate((-0.6, 0.0, 0.6)):
        pts = [(0.02, -0.08 + i * 0.08, 0.03), (0.12, -0.1 + i * 0.1 + ang * 0.05, 0.1), (0.2, -0.12 + i * 0.12 + ang * 0.1, 0.12)]
        fronds.append(tube(pts, [0.025, 0.02, MIN_TIP * 1.2]))
        for t in np.linspace(0.2, 0.9, 6):
            q = pts[1] if t < 0.5 else pts[2]
            fronds.append(ellipsoid(q, (0.012, 0.02, 0.03)))
    return _wrap(blend(0.015, base, *fronds), "Neck side; left gill cluster (mirror for right)", "slime", 0.4, seed)


def breathing_sacs(seed):
    sacs = blend(0.04, ellipsoid((0, 0, 0.1), (0.16, 0.14, 0.12)), mirror_x(ellipsoid((0.12, 0.0, 0.08), (0.1, 0.11, 0.1))))
    sacs = displace(sacs, 0.006, ridge_pattern((0, 0, 1), 0.03, sharp=2))
    return _wrap(sacs, "Throat/neck underside", "skin", 0.5, seed, amp=1.4)


def external_ribs(seed):
    plate = clip_plane(ellipsoid((0, 0, 0), (0.25, 0.4, 0.06)), (0, 0, 0), (0, 0, 1))
    ribs = [mirror_x(tube([(0.03, y, 0.04), (0.22, y + 0.02, 0.2), (0.32, y + 0.04, 0.12), (0.34, y + 0.05, 0.0)], [0.025, 0.022, 0.02, 0.018])) for y in np.linspace(-0.3, 0.3, 6)]
    spine = tube([(0, -0.38, 0.05), (0, 0.38, 0.05)], [0.04, 0.035])
    return _wrap(blend(0.015, plate, spine, *ribs), "Back plate; ribs arch over the flanks", "bone", 0.7, seed, amp=0.7)


def exo_plates(seed):
    parts = []
    for i in range(5):
        y = -0.3 + i * 0.14
        parts.append(clip_plane(shell(ellipsoid((0, y, -0.12), (0.3, 0.1, 0.24)), 0.03), (0, 0, 0), (0, 0, 1), k=0.005))
    return _wrap(blend(0.006, *parts), "Overlapping dorsal segments", "chitin", 0.6, seed)


def natural_shell(seed):
    dome = clip_plane(ellipsoid((0, 0, 0), (0.32, 0.4, 0.26)), (0, 0, 0.0), (0, 0, 1), k=0.01)
    dome = displace(dome, 0.012, cell_pattern(0.16, seed, jitter=0.4))
    dome = blend(0.01, dome, torus((0, 0, 0.01), 0.34, 0.03))
    return _wrap(dome, "Dome sits on the back", "plates", 0.7, seed, amp=0.6)


def hump(seed):
    h = blend(0.06, ellipsoid((0, 0, 0.05), (0.25, 0.32, 0.2)), ellipsoid((0.05, 0.08, 0.15), (0.15, 0.18, 0.12)))
    h = carve(h, 0.015, *[torus((0, 0, 0.04 + 0.05 * i), 0.24 - 0.04 * i, 0.008) for i in range(3)])
    return _wrap(h, "Back between shoulders", "warty", 0.6, seed)


def bone_collar(seed):
    ring = torus((0, 0, 0.04), 0.22, 0.045)
    spikes = [horn((math.cos(a) * 0.25, math.sin(a) * 0.25, 0.05), (math.cos(a), math.sin(a), 0.7), 0.14, 0.03, curl=-0.3, rings=False)
              for a in np.linspace(0, 2 * math.pi, 9, endpoint=False)]
    return _wrap(blend(0.008, ring, *spikes), "Ring around the neck (inner radius 0.18 u)", "bone", 0.5, seed, amp=0.6)


def mane(seed, spiky=False):
    base = clip_plane(round_cone((0, -0.2, 0.0), (0, 0.3, 0.0), 0.08, 0.06), (0, 0, 0), (0, 0, 1))
    tufts = []
    rng = np.random.default_rng(seed)
    for i in range(16):
        y = -0.18 + i * 0.03
        a = rng.uniform(-0.6, 0.6)
        start = (rng.uniform(-0.04, 0.04), y, 0.03)
        L = rng.uniform(0.18, 0.26) * (1.3 if spiky else 1)
        end = (start[0] + math.sin(a) * 0.1, y + L * 0.7, 0.03 + L * 0.6)
        tufts.append(round_cone(start, end, 0.035 if not spiky else 0.018, 0.008 if not spiky else MIN_TIP))
    shape = blend(0.02 if not spiky else 0.008, base, *tufts)
    return _wrap(shape, "Strip along the neck/spine", "fur" if not spiky else "bone", 0.5, seed, amp=0.8)


def crystals(seed, glow=False):
    rock = blend(0.02, ellipsoid((0, 0, 0.02), (0.16, 0.13, 0.06)), sphere((0.06, 0.04, 0.03), 0.06))
    cl = crystal_cluster((0, 0, 0.03), (0, 0, 1), 7 if not glow else 5, 0.38 if not glow else 0.45, 0.05, seed, spread=0.55)
    rock = surface(rock, "stone", 0.4, seed)
    return above(union(rock, cl), -0.001), {"attach": "Rock base on any surface"}


def biomech(seed):
    t = tube(bezier((0, 0, 0.0), (0, -0.1, 0.25), (0.05, -0.3, 0.45), (0.05, -0.5, 0.5), n=8), [0.07, 0.065, 0.06, 0.055, 0.05, 0.045, 0.04, 0.035])
    rings = [torus(q, 0.065 - 0.003 * i, 0.012, (0.6, 0, 0)) for i, q in enumerate(bezier((0, 0, 0.0), (0, -0.1, 0.25), (0.05, -0.3, 0.45), (0.05, -0.5, 0.5), n=8)[1:-1])]
    cl = [blade_path([(0.05, -0.5, 0.5), (0.05 + 0.06 * s, -0.6, 0.48), (0.05 + 0.06 * s, -0.68, 0.4)], [0.025, 0.02, MIN_TIP], 0.014) for s in (-1, 1)]
    base = cylinder((0, 0, 0), (0, 0, 0.05), 0.1, round_r=0.015)
    shape = union(blend(0.01, t, *cl), base, *rings)
    return above(surface(shape, "skin", 0.5, seed, amp_mul=0.5), -0.001), {"attach": "Bolted round base"}


def exhausts(seed):
    plate = box((0, 0, 0.02), (0.15, 0.12, 0.02), round_r=0.01)
    pipes = []
    for i, x in enumerate((-0.09, 0.0, 0.09)):
        pts = [(x, 0.0, 0.03), (x, 0.05, 0.15), (x, 0.15, 0.25 + 0.03 * i)]
        pipes.append(pipe(pts, 0.032))
        end = pts[-1]
        pipes.append(carve(cylinder(end, (end[0], end[1] + 0.03, end[2] + 0.04), 0.042, round_r=0.006), 0.003, cylinder(end, (end[0], end[1] + 0.06, end[2] + 0.08), 0.026)))
    shape = union(plate, *pipes, *[cylinder((x, y, 0.035), (x, y, 0.05), 0.012) for x in (-0.13, 0.13) for y in (-0.1, 0.1)])
    return above(displace(shape, 0.002, cell_pattern(0.04, seed, jitter=1.0)), -0.001), {"attach": "Bolted plate on the back"}


def breathing_apparatus(seed):
    pack = box((0, 0, 0.12), (0.17, 0.08, 0.14), round_r=0.03)
    t1 = tank((0.12, 0.05, 0.02), (0.12, 0.05, 0.32), 0.06)
    t2 = tank((-0.12, 0.05, 0.02), (-0.12, 0.05, 0.32), 0.06)
    hose = pipe([(0.0, -0.06, 0.25), (0.0, -0.18, 0.35), (0.05, -0.3, 0.3), (0.1, -0.35, 0.15)], 0.018, flanges=True)
    mask = blend(0.01, ellipsoid((0.1, -0.37, 0.12), (0.05, 0.035, 0.05)), cylinder((0.1, -0.4, 0.1), (0.1, -0.44, 0.08), 0.03, round_r=0.008))
    return above(union(pack, t1, t2, hose, mask), -0.001), {"attach": "Back-mounted; flat pack face at origin"}


def mandible_pair(seed):
    base = ellipsoid((0, 0, 0.02), (0.14, 0.1, 0.05))
    pts = bezier((0.05, -0.04, 0.03), (0.16, -0.14, 0.04), (0.08, -0.28, 0.05), (-0.02, -0.3, 0.05), n=7)
    m = blade_path(pts, [0.035, 0.032, 0.028, 0.022, 0.016, 0.012, MIN_TIP], 0.02)
    teeth = [round_cone(q, (q[0] - 0.03, q[1] - 0.005, q[2]), 0.01, MIN_TIP) for q in pts[2:5]]
    return _wrap(blend(0.01, base, mirror_x(union(m, *teeth))), "Mouth area; pincers point -Y", "chitin", 0.4, seed)


def extra_neck(seed):
    pts = bezier((0, 0, 0), (0, 0.05, 0.25), (0, -0.15, 0.45), (0, -0.2, 0.62), n=8)
    neck = tube(pts, [0.15, 0.14, 0.125, 0.115, 0.105, 0.1, 0.095, 0.09])
    neck = blend(0.03, neck, ellipsoid((0, 0.0, 0.0), (0.2, 0.18, 0.06)))
    neck = displace(neck, 0.005, ridge_pattern((0, 0, 1), 0.04, sharp=3), mask=lambda P: np.clip(-(P[:, 1] + 0.05) / 0.05, 0, 1))
    return _wrap(neck, "Base on the shoulders; top end takes a head", "scales", 0.7, seed)


def extra_jaw(seed):
    jaw = blend(0.02, ellipsoid((0, -0.1, 0.05), (0.13, 0.17, 0.05)), ellipsoid((0, 0.05, 0.06), (0.11, 0.06, 0.06)))
    teeth = []
    for i, t in enumerate(np.linspace(0.1, 0.9, 7)):
        y = 0.04 - 0.28 * t
        w = 0.11 * (1 - 0.4 * t)
        for sx in (-1, 1):
            b = (sx * w * 0.8, y, 0.08)
            teeth.append(blend(0.004, round_cone((sx * w * 0.5, y, 0.04), b, 0.016, 0.014), round_cone(b, (sx * w * 0.85, y - 0.005, 0.13 + 0.02 * (i == 5)), 0.013, MIN_TIP)))
    tt = union(*teeth)
    return _wrap(blend(0.004, jaw, tt), "Lower jaw; hinge end at +Y", "bone", 0.5, seed, mask=keep_off(tt), amp=0.6)


def extra_arm(seed):
    from catalog_limbs import ARM
    return organic_limb(dict(joints=ARM, scale=0.85, end=dict(type="hand", fingers=3, claw_len=0.9), surface="skin"), seed)


def extra_head(seed):
    return organic_head(dict(
        cranium=(0.02, 0.24, 0.11, 0.13, 0.1), neck=(0.09, 0.15),
        snout=dict(len=0.2, w0=0.08, h0=0.06, w1=0.05, h1=0.04, droop=0.02, z=0.22), jaw=dict(open=0.35),
        teeth=dict(count=6, size=0.01, fangs=(4,)), eyes=dict(pos=(0.075, -0.06, 0.27), r=0.02), brow=0.015,
        horns=[dict(base=(0.05, 0.04, 0.32), dir=(0.3, 0.9, 0.4), len=0.15, r=0.022, curl=0.6)],
        surface="scales", size=0.45), seed)


def unicorn_horn(seed):
    h = horn((0, 0, 0.02), (0, -0.25, 1), 0.5, 0.05, curl=0.0, rings=False)
    # Spiral ridge: helical displacement around the horn axis.
    h = displace(h, 0.006, lambda P: np.sin(np.arctan2(P[:, 1] + 0.25 * P[:, 2] / 1.03, P[:, 0]) * 2 - P[:, 2] * 70))
    base = ellipsoid((0, 0, 0.02), (0.09, 0.09, 0.04))
    return _wrap(blend(0.015, base, h), "Forehead", None)


def feelers(seed):
    base = ellipsoid((0, 0, 0.02), (0.12, 0.07, 0.04))
    ants = []
    for sx in (-1, 1):
        pts = bezier((sx * 0.05, 0, 0.03), (sx * 0.1, -0.1, 0.2), (sx * 0.2, -0.25, 0.35), (sx * 0.28, -0.4, 0.38), n=12)
        ants.append(blend(0.005, tube(pts, [0.014] * 12), *[sphere(q, 0.018) for q in pts[1::2]]))
    return _wrap(blend(0.01, base, *ants), "Forehead; feelers sweep forward", "chitin", 0.4, seed)


sp(1, "Curved Horn Pair", "Pair of ridged horns curling back and out from a saddle base.", "horns", "bone", "#d8cdb2", lambda s: horn_pair(s, 1.6, 0.42, 0.06, sweep=0.3), 701, web="horns")
sp(2, "Straight Horn Pair", "Two long straight tapered horns with growth rings.", "horns", "bone", "#cfc3a3", lambda s: horn_pair(s, 0.15, 0.45, 0.05, spread=0.12), 702, web="horns")
sp(3, "Unicorn Horn", "Single spiralled horn rising from a forehead boss.", "horns", "bone", "#efe7d6", unicorn_horn, 703, web="horns")
sp(4, "Branching Horns", "Pair of branching antlers with three tines each.", "horns", "bone", "#7a5a3a", antler_pair, 704, web="horns")
sp(5, "Back Spikes", "Strip of back-swept dorsal spikes graduated in size.", "spikes", "bone", "#d8cdb2", lambda s: spike_strip(s), 705, web="spikes")
sp(6, "Arm Spikes", "Bony bracer ring with outward spikes for a forearm.", "spikes", "bone", "#d8cdb2", lambda s: spike_band(s, r=0.09, n=4, size=0.1), 706, web="spikes")
sp(7, "Tail Spikes", "Spiked ring that slides over a tail.", "spikes", "bone", "#cfc3a3", lambda s: spike_band(s, r=0.11, n=6, size=0.08, height=0.06), 707, web="spikes")
sp(8, "Head Spikes", "Skullcap crowned with backward-raking spikes.", "spikes", "bone", "#d8cdb2", head_spikes, 708, web="spikes")
sp(9, "Organic Tentacles", "Cluster of five slender writhing tentacles on a flesh pad.", "tentacles", "slime", "#6a4a6a", lambda s: tentacles(s, 5, 0.05, 0.55), 709)
sp(10, "Thick Tentacle Cluster", "Three heavy tentacles bursting from a fleshy base.", "tentacles", "slime", "#4a5a3a", lambda s: tentacles(s, 3, 0.1, 0.7), 710)
sp(11, "Extra Arm", "Additional clawed arm for an extra shoulder socket.", "limb", "flesh", "#8a5a4a", extra_arm, 711, web="arms", mirrorable=True)
sp(12, "Extra Neck", "Second scaled neck rising from the shoulders, ready for another head.", "neck", "scales", "#5a7a5a", extra_neck, 712)
sp(13, "Extra Head", "Small horned wyrm head for multi-headed creatures.", "head", "scales", "#6a5a3a", extra_head, 713, web="head")
sp(14, "Extra Jaw", "Toothed lower jaw that can be mounted anywhere.", "mouth", "bone", "#d8cdb2", extra_jaw, 714, web="mouth")
sp(15, "Extra Mouth", "Round lipped mouth ringed with teeth on a flesh pad.", "mouth", "flesh", "#8a4a5a", extra_mouth, 715, web="mouth")
sp(16, "Extra Eyes", "Flesh pad carrying three lidded eyes.", "eyes", "flesh", "#9a7a6a", lambda s: eye_pad(s, [((0.0, -0.13, 0.09), 0.042), ((0.09, -0.11, 0.08), 0.034), ((-0.09, -0.11, 0.08), 0.034)]), 716, web="eyes")
sp(17, "Central Large Eye", "Single huge lidded eye on a heavy brow pad.", "eyes", "flesh", "#8a6a5a", lambda s: eye_pad(s, [((0.0, -0.12, 0.1), 0.075)]), 717, web="eyes")
sp(18, "Multiple Small Eyes", "Cluster of nine small spider-like eyes.", "eyes", "obsidian", "#2a2a30",
   lambda s: eye_pad(s, [((x, -0.09 + abs(x) * 0.3, z), 0.022) for x in (-0.07, 0, 0.07) for z in (0.04, 0.08, 0.12)]), 718, web="eyes")
sp(19, "Insect Feelers", "Pair of beaded insect antennae on a forehead plate.", "antennae", "chitin", "#5a3a2a", feelers, 719)
sp(20, "Reptile Gills", "Feathery external gill fronds like a giant salamander.", "gills", "slime", "#c96a7a", gills, 720, mirrorable=True)
sp(21, "Breathing Sacs", "Inflated, ribbed throat sacs.", "sacs", "flesh", "#b06a5a", breathing_sacs, 721)
sp(22, "External Rib Structure", "Exposed ribs arching from a back plate over the flanks.", "bone", "bone", "#d9cfb6", external_ribs, 722)
sp(23, "External Skeleton Plates", "Overlapping exoskeleton segments for the back.", "armor", "chitin", "#3a2e3a", exo_plates, 723)
sp(24, "Natural Shell", "Domed natural shell with irregular scute pattern and rim.", "shell", "scales", "#6b6a45", natural_shell, 724)
sp(25, "Monster Hump", "Fleshy hump with heavy skin folds.", "hump", "flesh", "#7a5a4a", hump, 725)
sp(26, "Bone Collar", "Thick bone ring bristling with raked spikes.", "collar", "bone", "#d8cdb2", bone_collar, 726, web="accessories")
sp(27, "Organic Mane", "Strip of thick hair clumps flowing back along the neck.", "mane", "flesh", "#5a3a2a", lambda s: mane(s, False), 727)
sp(28, "Spiked Mane", "Strip of sharp quills raking back like a porcupine.", "mane", "bone", "#3a3030", lambda s: mane(s, True), 728)
sp(29, "Crystal Growth", "Cluster of faceted crystal prisms erupting from a rock.", "crystal", "obsidian", "#6a5a9a", lambda s: crystals(s, False), 729)
sp(30, "Glowing Crystal Growth", "Tall glowing crystal spires on a rock base.", "crystal", "glow", "#7fd6ff", lambda s: crystals(s, True), 730)
sp(31, "Biomechanical Appendage", "Fleshy tube sheathed in metal rings ending in a twin-blade grabber.", "biomech", "metal", "#5a5a60", biomech, 731)
sp(32, "Exhaust Pipes", "Three curved exhaust pipes on a bolted mounting plate.", "mech", "metal", "#5a5550", exhausts, 732)
sp(33, "Spiral Shell", "Logarithmic spiral shell with growth ridges.", "shell", "bone", "#d9b48a", lambda s: (above(spiral_shell(seed=s), -0.001), {"attach": "Opening at origin side"}), 733)
sp(34, "Back-mounted Breathing Apparatus", "Twin tanks on a back pack with a hose and face mask.", "mech", "metal", "#6d6f73", breathing_apparatus, 734)
sp(35, "Extra Jaw Mandibles", "Pair of toothed insect mandibles on a mouth plate.", "mouth", "chitin", "#5a2a1e", mandible_pair, 735, web="mouth")
