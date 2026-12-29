"""Category H — Accessories and weapons (30)."""
import math

import numpy as np

from misc import armor_plate, bracer, chain_links, grip, pipe, polearm, skull_relief, spiral_shell, sword, tank
from appendages import crystal_cluster
from kit import MIN_TIP, blade_path, claw, horn, rivets, surface
from limbs import pincer
from sdf import (blend, box, carve, cell_pattern, clip_plane, cylinder, displace, ellipsoid, intersect, mirror_x,
                 polygon_slab, ridge_pattern, round_cone, shell, sphere, torus, transform, tube, union, wave_noise, bezier)

X = []


def acc(n, name, desc, sub, material, color, fn, seed, tags=()):
    X.append(dict(id=f"MF_ACCESSORY_{n:03d}", name=name, desc=desc, sub=sub, material=material, color=color,
                  web_category="accessories", tags=list(tags), build=lambda f=fn, s=seed: f(s)))


def W(shape, attach):
    return shape, {"attach": attach}


def axe(s):
    head = polygon_slab([(0.0, 0.05), (0.2, 0.18), (0.26, 0.0), (0.2, -0.18), (0.0, -0.05)], 0.03, 0.006)
    head = transform(head, (0.03, 0, 0.62))
    head = carve(head, 0.002, box((0.24, 0, 0.62), (0.03, 0.03, 0.2), (0, 0, 0)))  # bevel line
    beard = transform(polygon_slab([(0.0, 0.03), (-0.1, 0.06), (-0.12, -0.04), (0.0, -0.03)], 0.03, 0.006), (-0.02, 0, 0.62))
    spike = round_cone((0, 0, 0.72), (0, 0, 0.85), 0.025, MIN_TIP)
    return polearm(dict(len=1.0, head=union(head, beard, spike, cylinder((0, 0, 0.55), (0, 0, 0.7), 0.035, round_r=0.008)), pattern=None), s)


acc(1, "Monster Axe", "Brutal bearded war-axe with a spiked top and leather-wrapped haft.", "weapon", "metal", "#8d939c", axe, 901, ("axe", "weapon"))
acc(2, "Organic Blade", "Living curved blade grown from chitin, with vein channels and a sinew grip.", "weapon", "chitin", "#4a3a4a",
    lambda s: sword(dict(len=0.8, w=0.07, outline=[(-0.05, 0), (0.06, 0), (0.1, 0.4), (0.02, 0.8), (-0.03, 0.45)], guard=0.08, pattern="chitin",
                         add=[tube([(0, 0, 0.15), (0.03, 0, 0.5), (0.02, 0, 0.8)], [0.012, 0.01, 0.008])]), s), 902, ("blade",))
acc(3, "Monster Sword", "Oversized cleaver-sword with a fuller, heavy crossguard and spiked pommel.", "weapon", "metal", "#b8bcc2",
    lambda s: sword(dict(len=1.0, w=0.09, guard=0.2, outline=[(-0.09, 0), (0.09, 0), (0.1, 0.85), (0.0, 1.0), (-0.07, 0.9)],
                         add=[round_cone((0, 0, -0.17), (0, 0, -0.26), 0.03, MIN_TIP)]), s), 903, ("sword",))
acc(4, "Bone Blade", "Jagged blade carved from a single long bone, serrated along both edges.", "weapon", "bone", "#d9cfb6",
    lambda s: sword(dict(len=0.8, w=0.06, guard=0.1, serrate=True, pattern="bone"), s), 904, ("bone",))
acc(5, "Crystal Blade", "Blade of fused crystal prisms on a metal hilt.", "weapon", "glow", "#7fd6ff",
    lambda s: W(union(grip((0, 0, -0.12), (0, 0, 0.09), 0.025), box((0, 0, 0.11), (0.12, 0.03, 0.025), round_r=0.01), sphere((0, 0, -0.14), 0.04),
                      crystal_cluster((0, 0, 0.12), (0, 0, 1), 3, 0.75, 0.045, s, spread=0.06)), "Grip at origin"), 905, ("crystal",))
acc(6, "Monster Spear", "Long spear with a barbed leaf head and bound collar.", "weapon", "metal", "#8d939c",
    lambda s: polearm(dict(len=1.5, head=union(transform(polygon_slab([(-0.05, 0), (0.05, 0), (0.06, 0.12), (0.0, 0.3), (-0.06, 0.12)], 0.025, 0.006), (0, 0, 0.82)),
                                                 mirror_x(round_cone((0.03, 0, 0.84), (0.09, 0, 0.8), 0.012, MIN_TIP)), cylinder((0, 0, 0.75), (0, 0, 0.84), 0.03, round_r=0.008))), s), 906, ("spear",))
acc(7, "Throwing Spikes", "Bundle of three heavy throwing spikes tied with a cord.", "weapon", "metal", "#6d6f73",
    lambda s: W(blend(0.006, *[round_cone((x, 0, 0), (x * 1.3, 0, 0.42), 0.022, MIN_TIP) for x in (-0.035, 0.0, 0.035)],
                      *[torus((0, 0, z), 0.07, 0.012) for z in (0.08, 0.14)]), "Bundle base at origin"), 907, ("throwing",))
acc(8, "Heavy Hammer", "Two-handed war hammer with a flanged block head and back spike.", "weapon", "metal", "#5a5f66",
    lambda s: polearm(dict(len=1.0, head=union(box((0, 0, 0.6), (0.17, 0.09, 0.09), round_r=0.02), mirror_x(box((0.18, 0, 0.6), (0.02, 0.11, 0.11), round_r=0.01)),
                                                 round_cone((-0.17, 0, 0.6), (-0.3, 0, 0.6), 0.04, MIN_TIP), rivets([(x, -0.09, 0.6) for x in (-0.1, 0.0, 0.1)], 0.015))), s), 908, ("hammer",))
acc(9, "Monster Club", "Gnarled wooden club studded with iron spikes.", "weapon", "bone", "#6a4a30",
    lambda s: W(surface(blend(0.01, round_cone((0, 0, -0.15), (0, 0, 0.6), 0.03, 0.09),
                              *[round_cone((math.cos(a) * 0.08, math.sin(a) * 0.08, z), (math.cos(a) * 0.15, math.sin(a) * 0.15, z + 0.02), 0.014, MIN_TIP)
                                for i, (a, z) in enumerate(zip(np.linspace(0, 12, 9), np.linspace(0.3, 0.58, 9)))]), "bark", 0.6, s), "Grip at origin"), 909, ("club",))
acc(10, "Crab Pincer Weapon", "Severed giant crab claw mounted on a handle as a gripping weapon.", "weapon", "chitin", "#b4552f",
    lambda s: W(blend(0.02, grip((0, 0, -0.2), (0, 0, 0.1), 0.03), cylinder((0, 0, 0.06), (0, 0, 0.14), 0.07, round_r=0.01),
                      transform(pincer((0, 0, 0), 1.0, size=1.2), (0, -0.05, 0.02), (math.pi, 0, 0))), "Grip at origin"), 910, ("pincer",))
acc(11, "Skull Shield", "Round shield bossed with a monster skull and studded rim.", "shield", "metal", "#6a5a4a",
    lambda s: W(blend(0.008, cylinder((0, 0.03, 0), (0, -0.02, 0), 0.32, round_r=0.02), torus((0, -0.02, 0), 0.31, 0.02, (math.pi / 2, 0, 0)),
                      skull_relief((0, -0.04, 0.02), 2.0), rivets([(math.cos(a) * 0.28, -0.04, math.sin(a) * 0.28) for a in np.linspace(0, 2 * math.pi, 14, endpoint=False)], 0.014)), "Back face (+Y) at origin"), 911, ("shield", "skull"))
acc(12, "Metal Shield", "Kite shield with raised rim, central ridge and rivets.", "shield", "metal", "#8d939c",
    lambda s: W(union(transform(polygon_slab([(-0.22, 0.25), (0.22, 0.25), (0.2, -0.05), (0.0, -0.4), (-0.2, -0.05)], 0.04, 0.012), (0, 0, 0), (0, 0, 0)),
                      tube([(0, -0.03, 0.24), (0, -0.04, -0.35)], [0.016, 0.012]), rivets([(x, -0.03, 0.2) for x in (-0.17, 0.17)] + [(x, -0.03, -0.05) for x in (-0.15, 0.15)], 0.016)), "Back face at origin"), 912, ("shield",))
acc(13, "Heavy Chains", "Length of heavy forged chain (links fused for single-shell printing).", "chain", "metal", "#5a5550",
    lambda s: W(displace(chain_links(7, 0.05, 0.016), 0.002, cell_pattern(0.03, s, jitter=1.0)), "First link at origin"), 913, ("chain",))
acc(14, "Monster Cuffs", "Heavy iron shackle cuff with a broken chain stub.", "restraint", "metal", "#5a5550",
    lambda s: W(union(bracer(dict(len=0.1, r=0.09, t=0.035, bands=[], rivets=4), s)[0], transform(chain_links(3, 0.035, 0.012), (0.13, 0, -0.02), (0, math.pi / 2, 0))), "Wraps a wrist"), 914, ("shackle",))
acc(15, "Organic Rings", "Set of three stacked ribbed rings grown from horn.", "jewelry", "bone", "#a07a5a",
    lambda s: W(blend(0.006, *[torus((0, 0, 0.035 * i), 0.1 - 0.008 * i, 0.016) for i in range(3)]), "Slides over a limb or horn"), 915, ("rings",))
acc(16, "Spiked Collar", "Thick leather collar with riveted iron spikes and a buckle.", "collar", "flesh", "#4a3a2a",
    lambda s: W(union(carve(cylinder((0, 0, 0), (0, 0, 0.07), 0.2, round_r=0.01), 0.003, cylinder((0, 0, -0.1), (0, 0, 0.2), 0.17)),
                      *[round_cone((math.cos(a) * 0.2, math.sin(a) * 0.2, 0.035), (math.cos(a) * 0.29, math.sin(a) * 0.29, 0.035), 0.02, MIN_TIP) for a in np.linspace(0, 2 * math.pi, 10, endpoint=False)],
                      box((0, -0.2, 0.035), (0.04, 0.015, 0.04), round_r=0.008)), "Around the neck (inner radius 0.17 u)"), 916, ("collar", "spikes"))
acc(17, "Skull Trophy", "Small horned skull hanging from a cord loop.", "trophy", "bone", "#d9cfb6",
    lambda s: W(blend(0.006, skull_relief((0, 0, -0.12), 1.6), torus((0, 0, 0.0), 0.03, 0.01, (math.pi / 2, 0, 0)), cylinder((0, 0, -0.03), (0, 0, 0.0), 0.012),
                      mirror_x(horn((0.08, 0.0, -0.06), (1, 0.2, 0.6), 0.1, 0.02, curl=1.0))), "Cord loop at origin"), 917, ("skull", "trophy"))
acc(18, "Bone Trophy", "Bundle of crossed bones lashed together with cord.", "trophy", "bone", "#d9cfb6",
    lambda s: W(surface(blend(0.006, *[transform(blend(0.01, round_cone((0, 0, -0.14), (0, 0, 0.14), 0.016, 0.016), sphere((0.012, 0, 0.15), 0.025), sphere((-0.012, 0, 0.15), 0.025),
                                                        sphere((0.012, 0, -0.15), 0.025), sphere((-0.012, 0, -0.15), 0.025)), (0, 0, 0), (0, a, 0)) for a in (-0.6, 0.6)],
                                       torus((0, 0, 0), 0.03, 0.01, (math.pi / 2, 0, 0))), "bone", 0.3, s), "Lashing at origin"), 918, ("bone",))
acc(19, "Horn Trophy", "Pair of ridged horns mounted on a carved bone plaque.", "trophy", "bone", "#cfc3a3",
    lambda s: W(blend(0.01, box((0, 0, 0), (0.1, 0.02, 0.08), round_r=0.015), mirror_x(horn((0.05, -0.02, 0.03), (0.8, -0.3, 0.6), 0.22, 0.03, curl=1.3))), "Plaque back at origin"), 919, ("horn",))
acc(20, "Organic Bag", "Leathery sack cinched with cord, bulging with contents.", "bag", "flesh", "#6a4a30",
    lambda s: W(surface(blend(0.02, ellipsoid((0, 0, -0.12), (0.12, 0.1, 0.13)), round_cone((0, 0, -0.02), (0, 0, 0.05), 0.04, 0.05), torus((0, 0, 0.0), 0.045, 0.012)), "skin", 0.4, s, amp_mul=1.5), "Cord at origin; hangs on a belt"), 920, ("bag",))
acc(21, "Alien Oxygen Tank", "Ribbed alien gas canister with valve crown and glowing seam.", "tank", "metal", "#7a8a9a",
    lambda s: W(union(tank((0, 0, 0), (0, 0, 0.4), 0.08, bands=3), *[torus((0, 0, z), 0.082, 0.006) for z in (0.12, 0.2, 0.28)]), "Base at origin"), 921, ("tank", "alien"))
acc(22, "Energy Tank", "Cylindrical energy cell with a glowing core window and cage bars.", "tank", "glow", "#7fd6ff",
    lambda s: W(union(cylinder((0, 0, 0), (0, 0, 0.35), 0.06, round_r=0.02), *[cylinder((math.cos(a) * 0.075, math.sin(a) * 0.075, 0.02), (math.cos(a) * 0.075, math.sin(a) * 0.075, 0.33), 0.012)
                                                                              for a in np.linspace(0, 2 * math.pi, 6, endpoint=False)],
                      cylinder((0, 0, -0.02), (0, 0, 0.04), 0.09, round_r=0.01), cylinder((0, 0, 0.31), (0, 0, 0.37), 0.09, round_r=0.01)), "Base at origin"), 922, ("energy",))
acc(23, "Mechanical Tubes", "Bundle of three curving hydraulic tubes with couplings.", "mech", "metal", "#6d6f73",
    lambda s: W(union(*[pipe(bezier((x, 0, 0), (x, -0.15, 0.15), (x * 1.5, -0.1, 0.35), (x * 2, 0.05, 0.45), n=8), 0.022) for x in (-0.05, 0.0, 0.05)],
                      *[torus(q, 0.03, 0.01, (0.8, 0, 0)) for q in ((0, -0.08, 0.1), (0, -0.12, 0.25))]), "Base ends at origin"), 923, ("tubes",))
acc(24, "Small Back Engine", "Compact turbine engine with cooling fins and an exhaust nozzle.", "engine", "metal", "#5a5f66",
    lambda s: W(union(cylinder((0, 0, 0.05), (0, 0.35, 0.05), 0.11, round_r=0.02), *[torus((0, y, 0.05), 0.11, 0.012, (math.pi / 2, 0, 0)) for y in np.linspace(0.05, 0.25, 6)],
                      carve(cylinder((0, 0.33, 0.05), (0, 0.45, 0.05), 0.09, round_r=0.01), 0.003, cylinder((0, 0.36, 0.05), (0, 0.5, 0.05), 0.06)),
                      box((0, 0.15, -0.06), (0.12, 0.14, 0.02), round_r=0.01)), "Mount plate at origin"), 924, ("engine",))
acc(25, "Weapon Mount", "Shoulder turret mount with a rotating ring and twin barrels.", "mount", "metal", "#6d6f73",
    lambda s: W(union(cylinder((0, 0, 0), (0, 0, 0.05), 0.12, round_r=0.01), torus((0, 0, 0.06), 0.1, 0.015), box((0, 0, 0.13), (0.08, 0.1, 0.06), round_r=0.015),
                      *[carve(cylinder((x, -0.08, 0.13), (x, -0.4, 0.13), 0.022, round_r=0.006), 0.002, cylinder((x, -0.3, 0.13), (x, -0.5, 0.13), 0.012)) for x in (-0.04, 0.04)]),
                "Mount base at origin; barrels face -Y"), 925, ("turret",))
acc(26, "Energy Capsule", "Glowing capsule in a protective ring cradle.", "energy", "glow", "#9be07a",
    lambda s: W(union(round_cone((0, 0, 0.03), (0, 0, 0.22), 0.05, 0.05), torus((0, 0, 0.125), 0.07, 0.012), torus((0, 0, 0.125), 0.07, 0.012, (math.pi / 2, 0, 0)),
                      cylinder((0, 0, 0), (0, 0, 0.03), 0.07, round_r=0.01)), "Base at origin"), 926, ("capsule",))
acc(27, "Alien Sensor Device", "Organic-metal sensor dish with antennae and lens.", "sensor", "obsidian", "#3a4a5a",
    lambda s: W(union(cylinder((0, 0, 0), (0, 0, 0.12), 0.025), carve(ellipsoid((0, -0.02, 0.18), (0.12, 0.05, 0.12)), 0.004, ellipsoid((0, -0.07, 0.18), (0.1, 0.05, 0.1))),
                      sphere((0, -0.03, 0.18), 0.03), round_cone((0.06, 0, 0.25), (0.1, 0.02, 0.38), 0.012, MIN_TIP), round_cone((-0.06, 0, 0.25), (-0.1, 0.02, 0.36), 0.012, MIN_TIP)), "Stem base at origin"), 927, ("sensor",))
acc(28, "Mechanical Backpack", "Armoured backpack with twin tanks, vents and cable ports.", "pack", "metal", "#6d6f73",
    lambda s: W(union(box((0, 0.08, 0.2), (0.17, 0.08, 0.2), round_r=0.03), tank((0.12, 0.17, 0.05), (0.12, 0.17, 0.38), 0.055, bands=2), tank((-0.12, 0.17, 0.05), (-0.12, 0.17, 0.38), 0.055, bands=2),
                      *[box((0, 0.165, 0.1 + i * 0.05), (0.06, 0.008, 0.01), round_r=0.004) for i in range(4)], pipe([(0.1, 0.0, 0.38), (0.0, -0.05, 0.45), (-0.1, 0.0, 0.38)], 0.015)), "Back face at origin"), 928, ("backpack",))
acc(29, "Monster Harness", "Crossed leather chest straps joined by riveted ring plates.", "harness", "flesh", "#4a3a2a",
    lambda s: W(union(*[transform(carve(cylinder((0, 0, -0.03), (0, 0, 0.03), 0.42, round_r=0.008), 0.003, cylinder((0, 0, -0.1), (0, 0, 0.1), 0.39)), (0, 0, 0), (math.pi / 2 + a, 0, 0)) for a in (-0.55, 0.55)],
                      *[cylinder((sg * 0.405, 0, 0), (sg * 0.45, 0, 0), 0.07, round_r=0.01) for sg in (-1, 1)], rivets([(sg * 0.452, math.cos(a) * 0.05, math.sin(a) * 0.05) for sg in (-1, 1) for a in np.linspace(0, 2 * math.pi, 6, endpoint=False)], 0.01)), "Fits a torso ~0.8 u wide"), 929, ("harness",))
acc(30, "Reinforced Shoulder Harness", "Single-shoulder harness with an armoured pauldron and strap buckles.", "harness", "metal", "#5a5f66",
    lambda s: W(union(transform(armor_plate(dict(curve=(0.3, 0.22, 0.3), size=(0.18, 0.16), t=0.035, rim=0.01, rivets=6), s)[0], (0, 0, 0.1), (-1.2, 0, 0)),
                      transform(carve(cylinder((0, 0, -0.03), (0, 0, 0.03), 0.38, round_r=0.008), 0.003, cylinder((0, 0, -0.1), (0, 0, 0.1), 0.35)), (0, 0.0, -0.3), (math.pi / 2, 0.6, 0)),
                      box((0.33, -0.03, -0.142), (0.04, 0.02, 0.04), round_r=0.008)), "Over one shoulder"), 930, ("harness", "pauldron"))
