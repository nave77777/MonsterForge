"""Category G — Armour and body additions (30)."""
import math

import numpy as np

from misc import armor_plate, bracer, lames, skull_relief, tank, pipe
from appendages import crystal_cluster
from kit import MIN_TIP, horn, rivets
from sdf import (blend, box, carve, cell_pattern, clip_plane, cylinder, displace, ellipsoid, mirror_x, polygon_slab,
                 ridge_pattern, round_cone, shell, sphere, torus, transform, tube, union, bezier)

R = []


def ar(n, name, desc, sub, material, color, fn, seed, tags=(), mirrorable=False):
    R.append(dict(id=f"MF_ARMOR_{n:03d}", name=name, desc=desc, sub=sub, material=material, color=color,
                  web_category="armor", tags=list(tags), mirrorable=mirrorable, build=lambda f=fn, s=seed: f(s)))


def P(**kw):
    return lambda s: armor_plate(kw, s)


def wrap(shape, attach):
    return shape, {"attach": attach}


GROOVES_V = [box((x, -0.1, 0), (0.005, 0.2, 0.3)) for x in (-0.12, 0.12)]

ar(1, "Chest Armor Plate", "Curved breastplate with a rolled rim, centre ridge and rivets.", "plate", "metal", "#8d939c",
   P(curve=(0.45, 0.3, 0.6), size=(0.3, 0.32), t=0.035, rim=0.012, rivets=10, add=[tube([(0, -0.02, 0.3), (0, -0.07, 0.0), (0, -0.02, -0.3)], [0.016] * 3)]), 801)
ar(2, "Back Armor Plate", "Broad back plate following the spine, with segment grooves.", "plate", "metal", "#7d838c",
   P(curve=(0.55, 0.35, 0.7), size=(0.34, 0.4), t=0.035, rim=0.01, rivets=8, pattern="grooves"), 802)
ar(3, "Shoulder Armor", "Layered pauldron of four overlapping lames with a spiked top plate.", "pauldron", "metal", "#8d939c",
   lambda s: wrap(lames(4, 0.2, 0.08, (0.3, 0.22, 0.3), spikes=True), "Over the shoulder ball"), 803, mirrorable=True)
ar(4, "Arm Armor", "Riveted vambrace with raised bands for the forearm.", "bracer", "metal", "#8d939c",
   lambda s: bracer(dict(len=0.32, r=0.08, rivets=6), s), 804, mirrorable=True)
ar(5, "Leg Armor", "Long greave with knee band and side spikes.", "greave", "metal", "#7d838c",
   lambda s: bracer(dict(len=0.42, r=0.09, bands=[-0.18, 0.0, 0.18], spikes=[(0.0, 0.0, 0.08), (math.pi, 0.0, 0.08)]), s), 805, mirrorable=True)
ar(6, "Head Armor", "Brutal helm with brow ridge, eye slits and nasal guard.", "helm", "metal", "#6d737c",
   lambda s: wrap(carve(blend(0.01, clip_plane(shell(ellipsoid((0, 0, 0.1), (0.2, 0.23, 0.2)), 0.035), (0, 0, 0.0), (0, 0, 1), k=0.01),
                                    tube([(-0.17, -0.18, 0.18), (0, -0.23, 0.17), (0.17, -0.18, 0.18)], [0.03] * 3), box((0, -0.235, 0.08), (0.02, 0.02, 0.09), round_r=0.008)),
                        0.004, mirror_x(box((0.08, -0.25, 0.14), (0.05, 0.08, 0.012), round_r=0.008))), "Fits over a head (inner radius ~0.18 u)"), 806)
ar(7, "Jaw Armor", "Hinged lower-jaw guard with tooth-like ridges.", "jaw", "metal", "#7d838c",
   P(curve=(0.25, 0.18, 0.2), size=(0.17, 0.08), t=0.03, rim=0.008, spikes=[(x, -0.06, 0.04) for x in (-0.1, -0.05, 0.0, 0.05, 0.1)]), 807)
ar(8, "Neck Armor", "Gorget of three stacked overlapping rings.", "gorget", "metal", "#8d939c",
   lambda s: wrap(union(*[carve(cylinder((0, 0, z), (0, 0, z + 0.06), 0.17 - 0.015 * i, round_r=0.012), 0.003, cylinder((0, 0, z - 0.1), (0, 0, z + 0.2), 0.13 - 0.015 * i))
                          for i, z in enumerate((0.0, 0.05, 0.1))]), "Ring around the neck"), 808)
ar(9, "Tail Armor", "Segmented tail sheath of tapering rings with dorsal spikes.", "tail", "metal", "#7d838c",
   lambda s: wrap(union(*[transform(bracer(dict(len=0.1, r=0.11 - 0.012 * i, t=0.025, bands=[0.0], spikes=[(math.pi / 2, 0, 0.05)]), s)[0], (0, 0, 0.11 * i))
                          for i in range(4)]), "Slides over a tail (axis Z)"), 809)
ar(10, "Wing Armor", "Leading-edge wing guard of riveted plates with a hooked spur.", "wing", "metal", "#8d939c",
   lambda s: wrap(union(*[transform(armor_plate(dict(curve=(0.2, 0.15, 0.25), size=(0.07, 0.12), t=0.025, rim=0.006, rivets=3), s)[0], (0.14 * i, 0, 0.04 * i), (0, -0.2 * i, 0))
                          for i in range(4)], horn((0.5, -0.05, 0.15), (1, 0, 0.4), 0.15, 0.03, curl=0.6, rings=False)), "Along a wing's leading edge"), 810, mirrorable=True)
ar(11, "Scale Armor", "Plate of overlapping rounded scales like lamellar armour.", "scale", "metal", "#8a7a5a",
   P(curve=(0.5, 0.35, 0.5), size=(0.3, 0.32), t=0.04, rim=0.01, pattern="scales"), 811)
ar(12, "Bone Armor", "Plate of lashed bones and a jawbone centrepiece.", "bone", "bone", "#d9cfb6",
   lambda s: wrap(blend(0.008, armor_plate(dict(curve=(0.5, 0.3, 0.5), size=(0.28, 0.3), t=0.03, pattern="bone"), s)[0],
                        *[round_cone((-0.22, -0.05 - 0.02 * abs(z) * 0, z), (0.22, -0.05, z), 0.022, 0.02) for z in (-0.2, -0.1, 0.0, 0.1, 0.2)]), "Over chest or back"), 812)
ar(13, "Horn Armor", "Armour plate sprouting a pair of forward-curving horns.", "horn", "bone", "#cfc3a3",
   P(curve=(0.45, 0.3, 0.45), size=(0.26, 0.26), t=0.035, rim=0.01, pattern="bone", spikes=[(0.12, 0.1, 0.18, 0.8), (-0.12, 0.1, 0.18, 0.8)]), 813)
ar(14, "Crystal Armor", "Plate studded with clustered crystal growths.", "crystal", "glow", "#7fd6ff",
   lambda s: wrap(union(armor_plate(dict(curve=(0.45, 0.3, 0.5), size=(0.28, 0.3), t=0.035, rim=0.01), s)[0],
                        crystal_cluster((0.08, -0.06, 0.1), (0.3, -1, 0.4), 3, 0.15, 0.03, s), crystal_cluster((-0.1, -0.05, -0.08), (-0.3, -1, 0.2), 3, 0.13, 0.028, s + 1)), "Over chest or back"), 814)
ar(15, "Metal Armor", "Clean forged plate with beveled edges, fluting and rivets.", "plate", "metal", "#b8bcc2",
   P(curve=(0.5, 0.32, 0.55), size=(0.3, 0.34), t=0.035, rim=0.012, rivets=12, grooves=GROOVES_V), 815)
ar(16, "Rusted Metal Armor", "Pitted, corroded plate with a torn edge and broken rivets.", "plate", "metal", "#7a5a40",
   P(curve=(0.5, 0.32, 0.55), size=(0.3, 0.34), t=0.035, rim=0.01, rivets=7, pattern="rust", cracks=4, cut=[ellipsoid((0.24, -0.1, 0.25), (0.08, 0.2, 0.06))]), 816)
ar(17, "Alien Armor", "Flowing alien carapace plate with organic channels and nodes.", "alien", "obsidian", "#3a4a5a",
   P(curve=(0.45, 0.28, 0.6), size=(0.26, 0.36), t=0.035, round=0.8, pattern="chitin",
     add=[tube(bezier((-0.18, -0.06, 0.25), (-0.05, -0.1, 0.1), (0.05, -0.1, -0.05), (0.18, -0.06, -0.25), n=7), [0.016] * 7), sphere((0, -0.11, 0.05), 0.04)]), 817)
ar(18, "Biomechanical Armor", "Plate fused with ribbed hoses and fleshy seams.", "biomech", "metal", "#5a5a60",
   P(curve=(0.45, 0.3, 0.5), size=(0.28, 0.3), t=0.035, rim=0.01,
     add=[tube([(x, -0.07, 0.28), (x * 1.3, -0.1, 0.0), (x, -0.07, -0.28)], [0.025] * 3) for x in (-0.12, 0.0, 0.12)], add_k=0.015), 818)
ar(19, "Organic Armor", "Grown plate of thick hide with ridged keratin edges.", "organic", "flesh", "#6a5a4a",
   P(curve=(0.45, 0.3, 0.5), size=(0.28, 0.3), t=0.045, round=0.6, pattern="warty", rim=0.012), 819)
ar(20, "Crab Shell Armor", "Crab carapace plate with spiny rim and bumpy surface.", "shell", "chitin", "#b4552f",
   P(curve=(0.4, 0.25, 0.45), size=(0.3, 0.26), t=0.035, round=0.7, pattern="warty", spikes=[(x, 0.0, 0.03) for x in (-0.26, -0.18, 0.18, 0.26)] + [(0.0, 0.24, 0.03)]), 820)
ar(21, "Insect Shell Armor", "Glossy beetle-wing shell plate with a central seam.", "shell", "chitin", "#2d3b2a",
   P(curve=(0.4, 0.3, 0.55), size=(0.28, 0.35), t=0.035, round=0.85, pattern="chitin", grooves=[box((0, -0.15, 0), (0.006, 0.2, 0.4))]), 821)
ar(22, "Spiked Armor Plate", "Heavy plate bristling with forward spikes.", "spiked", "metal", "#5a5a60",
   P(curve=(0.45, 0.3, 0.5), size=(0.28, 0.3), t=0.04, rim=0.012, spikes=[(x, z, 0.1) for x in (-0.14, 0.0, 0.14) for z in (-0.12, 0.12)]), 822)
ar(23, "Skull Armor Plate", "Plate bearing a sculpted monster skull trophy.", "skull", "bone", "#d9cfb6",
   lambda s: wrap(blend(0.008, armor_plate(dict(curve=(0.45, 0.3, 0.5), size=(0.26, 0.28), t=0.035, rim=0.01), s)[0], skull_relief((0, -0.08, 0.0), 1.4)), "Over chest or shoulder"), 823)
ar(24, "Leather Armor", "Stitched leather jerkin panel with straps and buckles.", "leather", "flesh", "#6a4a30",
   P(curve=(0.5, 0.32, 0.55), size=(0.3, 0.32), t=0.03, round=0.25, pattern="skin",
     grooves=[box((x, -0.1, 0), (0.004, 0.2, 0.32)) for x in (-0.2, 0.2)],
     add=[box((0, -0.04, z), (0.3, 0.025, 0.025), round_r=0.008) for z in (-0.15, 0.15)] + [box((0.18, -0.07, z), (0.03, 0.01, 0.035), round_r=0.006) for z in (-0.15, 0.15)]), 824)
ar(25, "Bone Shield Plate", "Round plate of radiating bones bound to a central boss.", "bone", "bone", "#d9cfb6",
   lambda s: wrap(blend(0.008, cylinder((0, 0, 0), (0, -0.04, 0), 0.26, round_r=0.015),
                        *[round_cone((0, -0.05, 0), (math.cos(a) * 0.25, -0.05, math.sin(a) * 0.25), 0.03, 0.022) for a in np.linspace(0, 2 * math.pi, 9, endpoint=False)],
                        sphere((0, -0.06, 0), 0.06)), "Strap side at origin"), 825)
ar(26, "Broken Armor Plate", "Shattered plate with a missing corner and deep cracks.", "damaged", "metal", "#6d737c",
   P(curve=(0.5, 0.32, 0.55), size=(0.3, 0.34), t=0.035, rim=0.01, rivets=6, cracks=6, cut=[box((0.25, -0.2, 0.25), (0.15, 0.4, 0.12), (0, 0.6, 0))]), 826)
ar(27, "Grooved Armor Plate", "Fluted plate with deep parallel grooves.", "plate", "metal", "#8d939c",
   P(curve=(0.5, 0.32, 0.55), size=(0.3, 0.34), t=0.04, rim=0.012, pattern="grooves"), 827)
ar(28, "Tube Armor", "Armour of bundled vertical tubes bound by straps.", "tube", "metal", "#6d6f73",
   lambda s: wrap(union(*[cylinder((x, -0.03 - 0.03 * math.cos(x * 3), -0.25), (x, -0.03 - 0.03 * math.cos(x * 3), 0.25), 0.035, round_r=0.012) for x in np.linspace(-0.24, 0.24, 7)],
                        *[box((0, -0.06, z), (0.28, 0.03, 0.02), round_r=0.008) for z in (-0.15, 0.15)]), "Over chest"), 828)
ar(29, "Heavy Chest Armor", "Massive two-layer cuirass with collar flange and bolts.", "plate", "metal", "#5a5f66",
   lambda s: wrap(union(armor_plate(dict(curve=(0.45, 0.3, 0.6), size=(0.34, 0.36), t=0.045, rim=0.014, rivets=12), s)[0],
                        transform(armor_plate(dict(curve=(0.4, 0.28, 0.5), size=(0.22, 0.2), t=0.04, rim=0.012, rivets=6), s)[0], (0, -0.05, 0.05)),
                        tube([(-0.26, -0.03, 0.34), (0, -0.08, 0.38), (0.26, -0.03, 0.34)], [0.03] * 3)), "Over chest"), 829)
ar(30, "Layered Organic Armor", "Overlapping living plates like a pangolin's hide.", "organic", "scales", "#6a5a3a",
   lambda s: wrap(union(*[transform(armor_plate(dict(curve=(0.4, 0.28, 0.4), size=(0.22, 0.08), t=0.03, round=0.9, pattern="skin"), s + i)[0], (0, -0.012 * i, 0.22 - 0.1 * i)) for i in range(5)]), "Over back or chest"), 830)
