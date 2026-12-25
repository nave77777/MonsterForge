"""Category A — Heads and jaws (40). Each entry is an original MonsterForge design."""
import math

from heads import beak_head, blob_head, cephalopod_head, golem_head, insect_head, jelly_head, machine_head, organic_head
from kit import horn, spike_row, MIN_TIP
from sdf import (blend, box, capsule, clip_plane, cylinder, ellipsoid, mirror_x, polygon_slab, round_cone, shell, sphere,
                 torus, transform, tube, union, bezier)


def antler(base, scale=1.0, flip=1):
    bx, by, bz = base
    s = scale
    beam = [(bx, by, bz), (bx + 0.06 * s, by + 0.06 * s, bz + 0.16 * s), (bx + 0.14 * s, by + 0.12 * s, bz + 0.3 * s),
            (bx + 0.2 * s, by + 0.2 * s, bz + 0.42 * s)]
    parts = [tube(beam, [0.03 * s, 0.026 * s, 0.02 * s, 0.014 * s])]
    for i, (dx, dy, dz) in ((1, (0.0, -0.12, 0.1)), (2, (0.1, -0.08, 0.1)), (3, (-0.02, 0.02, 0.12))):
        p = beam[i]
        parts.append(tube([p, (p[0] + dx * s, p[1] + dy * s, p[2] + dz * s)], [0.018 * s, MIN_TIP]))
    return union(*parts)


def vertebrae(top_z, n=3, r=0.07):
    return union(*[cylinder((0, 0.04, top_z * i / n), (0, 0.04, top_z * i / n + top_z / n * 0.6), r, round_r=0.015) for i in range(n)])


H = []


def head(n, name, desc, sub, material, color, builder, params, seed, tags=()):
    H.append(dict(id=f"MF_HEAD_{n:03d}", name=name, desc=desc, sub=sub, material=material, color=color,
                  web_category="head", tags=list(tags), build=lambda b=builder, p=params, s=seed: b(p, s)))


DRAGON = dict(
    cranium=(0.03, 0.3, 0.15, 0.18, 0.13), neck=(0.13, 0.2),
    snout=dict(len=0.34, w0=0.12, h0=0.095, w1=0.075, h1=0.055, droop=0.04, z=0.27),
    jaw=dict(open=0.38), teeth=dict(count=9, size=0.013, fangs=(7,)),
    eyes=dict(pos=(0.11, -0.1, 0.34), r=0.03, lid=0.5), brow=0.03, nostril_size=0.28,
    horns=[dict(base=(0.08, 0.06, 0.4), dir=(0.3, 0.9, 0.35), len=0.32, r=0.042, curl=0.8),
           dict(base=(0.13, 0.1, 0.33), dir=(0.6, 0.7, -0.1), len=0.18, r=0.026, curl=0.6)],
    add=[spike_row([(0, 0.13, 0.4), (0, 0.18, 0.31), (0, 0.2, 0.21), (0, 0.2, 0.11)], (0, 0.3, 1), [0.03, 0.028, 0.025, 0.022], lean=(0, 0.6, 0)),
         mirror_x(spike_row([(0.15, 0.0, 0.22), (0.16, 0.06, 0.26)], (1, 0.3, 0), [0.022, 0.02], lean=(0, 0.8, 0)))],
    surface="scales", size=0.7)

head(1, "Dragon Head", "Horned dragon head with a roaring open jaw, interlocking fangs, armoured brow and dorsal neck spines.",
     "dragon", "scales", "#56683a", organic_head, DRAGON, 101, ("dragon", "reptile", "horns"))

head(2, "Small Dragon Head", "Young dragon: short rounded snout, oversized eyes, budding horns and a closed fanged smile.",
     "dragon", "scales", "#7a5a9a", organic_head, dict(
         cranium=(0.03, 0.28, 0.14, 0.15, 0.13), neck=(0.11, 0.18),
         snout=dict(len=0.19, w0=0.1, h0=0.085, w1=0.07, h1=0.055, droop=0.02, z=0.25),
         jaw=dict(open=0.05), teeth=dict(count=4, size=0.012, fangs=(3,), upper=True, inset=0.95),
         eyes=dict(pos=(0.1, -0.07, 0.32), r=0.038, lid=0.3), brow=0.018,
         horns=[dict(base=(0.07, 0.05, 0.38), dir=(0.2, 0.8, 0.6), len=0.13, r=0.03, curl=0.5)],
         add=[spike_row([(0, 0.1, 0.39), (0, 0.15, 0.3), (0, 0.17, 0.2)], (0, 0.3, 1), [0.02, 0.018, 0.016], lean=(0, 0.5, 0))],
         surface="scales", size=0.55, amp=0.8), 102, ("dragon", "cute", "juvenile"))

head(3, "Lizard Head", "Flat wedge-shaped lizard head with side eyes, heavy jowls and fine pebbled scales.",
     "reptile", "scales", "#6b7a3a", organic_head, dict(
         cranium=(0.03, 0.22, 0.15, 0.17, 0.09), neck=(0.12, 0.15),
         snout=dict(len=0.22, w0=0.13, h0=0.065, w1=0.08, h1=0.04, droop=0.01, z=0.2),
         jaw=dict(open=0.02, h0=0.05), eyes=dict(pos=(0.12, -0.06, 0.25), r=0.026, lid=0.5), brow=0.016,
         add=[mirror_x(ellipsoid((0.15, 0.04, 0.15), (0.05, 0.08, 0.05)))],
         surface="fine_scales", size=0.6), 103, ("lizard", "reptile"))

head(4, "Wolf Head", "Snarling wolf: lean muzzle with bared fangs, alert pointed ears and a thick ruff of fur.",
     "mammal", "flesh", "#6e6a66", organic_head, dict(
         cranium=(0.04, 0.28, 0.14, 0.16, 0.13),
         snout=dict(len=0.26, w0=0.09, h0=0.085, w1=0.05, h1=0.05, droop=0.02, z=0.25),
         jaw=dict(open=0.25), teeth=dict(count=7, size=0.011, fangs=(5,)), nose_pad=True,
         ears=[dict(type="pointed", pos=(0.09, 0.08, 0.4), size=0.07, tilt=(0.2, 0.25, 0))],
         eyes=dict(pos=(0.08, -0.1, 0.31), r=0.022, lid=0.45), brow=0.018,
         mane=dict(r=0.15, z=0.2, y=0.1, n=7, len=0.06, rings=1), surface="fur", size=0.6, amp=0.7), 104, ("wolf", "canine", "fur"))

head(5, "Lion Head", "Roaring lion with a broad muzzle, heavy layered mane and exposed canines.",
     "mammal", "flesh", "#b08a4f", organic_head, dict(
         cranium=(0.04, 0.29, 0.16, 0.17, 0.15),
         snout=dict(len=0.17, w0=0.12, h0=0.1, w1=0.085, h1=0.07, droop=0.02, z=0.26),
         jaw=dict(open=0.45), teeth=dict(count=6, size=0.013, fangs=(4,)), nose_pad=True,
         ears=[dict(type="round", pos=(0.12, 0.07, 0.42), size=0.05)],
         eyes=dict(pos=(0.075, -0.1, 0.33), r=0.022), brow=0.02,
         mane=dict(r=0.2, z=0.27, y=0.09, n=11, len=0.1, rings=2), surface="fur", size=0.65, amp=0.7), 105, ("lion", "feline", "mane"))

head(6, "Bear Head", "Massive bear head with a short heavy muzzle, small deep eyes and rounded ears.",
     "mammal", "flesh", "#4e3a2a", organic_head, dict(
         cranium=(0.04, 0.3, 0.17, 0.17, 0.16),
         snout=dict(len=0.2, w0=0.1, h0=0.09, w1=0.07, h1=0.06, droop=0.03, z=0.26),
         jaw=dict(open=0.08), nose_pad=True,
         ears=[dict(type="round", pos=(0.13, 0.06, 0.45), size=0.055)],
         eyes=dict(pos=(0.075, -0.09, 0.34), r=0.018), brow=0.02, surface="fur", size=0.65), 106, ("bear", "fur"))

head(7, "Hyena Head", "Sloping hyena skull with bone-crushing jaws, big round ears and a bristled crest.",
     "mammal", "flesh", "#8a7a5a", organic_head, dict(
         cranium=(0.04, 0.28, 0.14, 0.16, 0.13),
         snout=dict(len=0.22, w0=0.1, h0=0.09, w1=0.065, h1=0.055, droop=0.04, z=0.25),
         jaw=dict(open=0.3), teeth=dict(count=6, size=0.014, fangs=(4,)), nose_pad=True,
         ears=[dict(type="round", pos=(0.1, 0.08, 0.42), size=0.08, tilt=(0.1, 0.3, 0))],
         eyes=dict(pos=(0.08, -0.1, 0.31), r=0.02), brow=0.016,
         add=[spike_row([(0, 0.06, 0.43), (0, 0.13, 0.38), (0, 0.18, 0.3), (0, 0.2, 0.2)], (0, 0.2, 1), [0.02] * 4, lean=(0, 0.7, 0))],
         surface="fur", size=0.6), 107, ("hyena", "scavenger"))

head(8, "Shark Head", "Torpedo shark head with gaping jaws full of serrated teeth, gill slits and rough dermal denticles.",
     "aquatic", "scales", "#5d6f7c", organic_head, dict(
         cranium=(0.0, 0.27, 0.16, 0.22, 0.15), neck=(0.16, 0.2),
         snout=dict(len=0.22, w0=0.14, h0=0.11, w1=0.05, h1=0.05, droop=-0.02, z=0.3),
         jaw=dict(open=0.5, len=0.22, drop=0.02), teeth=dict(count=10, size=0.012, inset=0.82, tongue=False),
         eyes=dict(pos=(0.13, -0.12, 0.31), r=0.018, lid=0.1), nostril_size=0.18,
         cut=[mirror_x(box((0.16, 0.04 + i * 0.035, 0.25), (0.03, 0.006, 0.07), (0.15, 0, 0))) for i in range(4)],
         surface="fine_scales", size=0.6, amp=0.5), 108, ("shark", "fish", "aquatic"))

head(9, "Crocodile Head", "Long armoured crocodile snout with interlocking side teeth, raised eye turrets and dorsal scutes.",
     "reptile", "scales", "#4b5a3a", organic_head, dict(
         cranium=(0.04, 0.24, 0.15, 0.15, 0.1), neck=(0.14, 0.15),
         snout=dict(len=0.42, w0=0.11, h0=0.07, w1=0.07, h1=0.045, droop=0.0, z=0.22),
         jaw=dict(open=0.04), teeth=dict(count=10, size=0.011, inset=0.97),
         eyes=dict(pos=(0.07, -0.02, 0.33), r=0.022, lid=0.5),
         add=[mirror_x(ellipsoid((0.07, -0.02, 0.31), (0.04, 0.045, 0.035))),
              ellipsoid((0, -0.58, 0.26), (0.05, 0.04, 0.03)),
              *[mirror_x(box((0.05, 0.05 + i * 0.06, 0.34 - i * 0.03), (0.025, 0.022, 0.018), (0.3, 0, 0), round_r=0.008)) for i in range(4)]],
         surface="plates", size=0.7), 109, ("crocodile", "reptile", "aquatic"))

head(10, "Serpent Head", "Striking viper with hinged fangs, brow scales over slit eyes, heat pits and a forked tongue.",
     "reptile", "scales", "#6b5b2a", organic_head, dict(
         cranium=(0.02, 0.24, 0.14, 0.18, 0.1), neck=(0.11, 0.15),
         snout=dict(len=0.16, w0=0.12, h0=0.07, w1=0.07, h1=0.05, droop=0.01, z=0.24),
         jaw=dict(open=0.7), teeth=dict(count=2, size=0.02, fangs=(1,), lower=False),
         eyes=dict(pos=(0.1, -0.08, 0.27), r=0.022, lid=0.6), brow=0.016,
         cut=[mirror_x(sphere((0.07, -0.2, 0.25), 0.012))],
         add=[tube([(0, -0.2, 0.17), (0, -0.3, 0.16), (0.015, -0.36, 0.17)], [0.012, 0.012, MIN_TIP]),
              tube([(0, -0.3, 0.16), (-0.015, -0.36, 0.17)], [0.012, MIN_TIP])],
         surface="fine_scales", size=0.55), 110, ("snake", "viper", "serpent"))

head(11, "Turtle Head", "Ancient turtle head with a sharp horny beak and deeply wrinkled skin.",
     "reptile", "scales", "#6b6a45", beak_head, dict(
         cranium=(0.12, 0.15, 0.12), beak=dict(len=0.14, w=0.07, hook=0.05, arch=0.02, gape=0.0),
         eye=dict(pos=(0.09, -0.07, 0.29), r=0.022, lid=0.5), brow=0.016, surface="warty"), 111, ("turtle", "beak"))

head(12, "Raptor Bird Head", "Hook-beaked bird of prey with a fierce brow, forward eyes and swept crest feathers.",
     "bird", "flesh", "#6b4a2f", beak_head, dict(
         cranium=(0.12, 0.14, 0.13), beak=dict(len=0.17, w=0.065, hook=0.09, arch=0.05, gape=0.02),
         eye=dict(pos=(0.085, -0.08, 0.3), r=0.026, lid=0.2), brow=0.022,
         add=[mirror_x(round_cone((0.04, 0.1, 0.36), (0.07, 0.26, 0.4), 0.03, MIN_TIP)), round_cone((0, 0.12, 0.38), (0, 0.28, 0.44), 0.03, MIN_TIP)],
         surface="feathers"), 112, ("eagle", "bird", "beak"))

head(13, "Raven Head", "Glossy raven with a heavy straight beak, bristled nostrils and layered feathers.",
     "bird", "obsidian", "#26272c", beak_head, dict(
         cranium=(0.11, 0.13, 0.12), beak=dict(len=0.26, w=0.06, hook=0.035, arch=0.025),
         eye=dict(pos=(0.08, -0.06, 0.3), r=0.02, lid=0.25), surface="feathers"), 113, ("raven", "bird", "crow"))

head(14, "Bat Head", "Pug-nosed bat with a leaf nose, cavernous ears and needle fangs.",
     "mammal", "flesh", "#3d3230", organic_head, dict(
         cranium=(0.03, 0.3, 0.15, 0.14, 0.14),
         snout=dict(len=0.1, w0=0.08, h0=0.07, w1=0.06, h1=0.05, droop=0.0, z=0.26),
         jaw=dict(open=0.45), teeth=dict(count=4, size=0.012, fangs=(2,)),
         ears=[dict(type="pointed", pos=(0.1, 0.05, 0.4), size=0.14, tilt=(0.1, 0.3, 0))],
         eyes=dict(pos=(0.07, -0.1, 0.32), r=0.015), brow=0.014,
         add=[ellipsoid((0, -0.25, 0.32), (0.035, 0.012, 0.06), (0.3, 0, 0))],
         surface="fur", size=0.55), 114, ("bat", "fangs"))

head(15, "Stag Head", "Proud stag with a long muzzle, tall branching antlers and leaf-shaped ears.",
     "mammal", "flesh", "#7a5a3a", organic_head, dict(
         cranium=(0.04, 0.32, 0.12, 0.14, 0.12),
         snout=dict(len=0.3, w0=0.07, h0=0.08, w1=0.045, h1=0.05, droop=0.06, z=0.29), jaw=dict(open=0.03), nose_pad=True,
         ears=[dict(type="long", pos=(0.11, 0.08, 0.38), size=0.07, tilt=(0.3, 0.9, 0))],
         eyes=dict(pos=(0.095, -0.07, 0.34), r=0.022),
         add=[mirror_x(antler((0.06, 0.02, 0.4), 1.0))], surface="fur", size=0.6, amp=0.6), 115, ("stag", "deer", "antlers"))

head(16, "Deer Head", "Gentle doe head with large ears, big dark eyes and a soft tapered muzzle.",
     "mammal", "flesh", "#9a7048", organic_head, dict(
         cranium=(0.04, 0.31, 0.11, 0.13, 0.11),
         snout=dict(len=0.26, w0=0.065, h0=0.07, w1=0.042, h1=0.045, droop=0.06, z=0.28), jaw=dict(open=0.02), nose_pad=True,
         ears=[dict(type="long", pos=(0.1, 0.07, 0.4), size=0.1, tilt=(0.2, 0.8, 0))],
         eyes=dict(pos=(0.09, -0.06, 0.33), r=0.026, lid=0.3), surface="fur", size=0.55, amp=0.6), 116, ("deer", "doe"))

head(17, "Boar Head", "Bristly boar with a flat disc snout, upswept tusks and a spiny ridge of hair.",
     "mammal", "flesh", "#4a3b30", organic_head, dict(
         cranium=(0.04, 0.29, 0.15, 0.17, 0.15),
         snout=dict(len=0.22, w0=0.1, h0=0.1, w1=0.07, h1=0.07, droop=0.05, z=0.26), jaw=dict(open=0.05),
         tusks=[dict(base=(0.07, -0.25, 0.17), dir=(0.4, -0.3, 1), len=0.13, r=0.022, curl=0.9)],
         ears=[dict(type="pointed", pos=(0.11, 0.06, 0.42), size=0.06, tilt=(0.5, 0.3, 0))],
         eyes=dict(pos=(0.085, -0.08, 0.34), r=0.016), brow=0.016,
         add=[cylinder((0, -0.25, 0.205), (0, -0.305, 0.205), 0.068, round_r=0.015),
              spike_row([(0, 0.05, 0.44), (0, 0.12, 0.4), (0, 0.17, 0.32), (0, 0.2, 0.22)], (0, 0.2, 1), [0.018] * 4, lean=(0, 0.5, 0))],
         cut=[mirror_x(ellipsoid((0.025, -0.31, 0.21), (0.014, 0.02, 0.022)))],
         nostrils=False, surface="fur", size=0.6, flow=(0, 1, 0.5)), 117, ("boar", "pig", "tusks"))

head(18, "Goat Head", "Gaunt goat with long swept-back ridged horns, a chin beard and horizontal-pupil eyes.",
     "mammal", "flesh", "#8a7e6a", organic_head, dict(
         cranium=(0.03, 0.31, 0.12, 0.15, 0.13),
         snout=dict(len=0.25, w0=0.075, h0=0.085, w1=0.05, h1=0.05, droop=0.07, z=0.28), jaw=dict(open=0.02), nose_pad=True,
         horns=[dict(base=(0.06, 0.0, 0.42), dir=(0.2, 0.6, 0.8), len=0.36, r=0.04, curl=1.3, sweep=0.4)],
         ears=[dict(type="long", pos=(0.12, 0.06, 0.36), size=0.06, tilt=(0.0, 1.3, 0))],
         eyes=dict(pos=(0.09, -0.06, 0.35), r=0.022, lid=0.5),
         add=[round_cone((0, -0.27, 0.17), (0, -0.31, 0.03), 0.042, 0.016)],
         surface="fur", size=0.6), 118, ("goat", "horns"))

head(19, "Beetle Head", "Rhinoceros-beetle head with a curved horn, heavy mandibles and clubbed antennae.",
     "insect", "chitin", "#2d3b2a", insect_head, dict(
         head=(0.15, 0.13, 0.11), cz=0.18, eyes=[dict(pos=(0.12, -0.06, 0.2), r=(0.035, 0.04, 0.035))],
         mandibles=dict(base=(0.06, -0.13, 0.13), len=0.14, spread=0.07, r=0.025),
         antennae=dict(base=(0.08, -0.12, 0.21), len=0.14, spread=0.1, r=0.012, club=True),
         horns=[dict(base=(0, -0.08, 0.26), dir=(0, -0.45, 1), len=0.26, r=0.045, curl=-0.9)]), 119, ("beetle", "insect", "horn"))

head(20, "Mantis Head", "Triangular mantis head with huge wraparound eyes, three ocelli and slender antennae.",
     "insect", "chitin", "#7a9a4a", insect_head, dict(
         head=(0.16, 0.08, 0.1), cz=0.22, eyes=[dict(pos=(0.15, -0.02, 0.27), r=(0.05, 0.05, 0.065))],
         mandibles=dict(base=(0.03, -0.08, 0.13), len=0.07, spread=0.02, r=0.016),
         antennae=dict(base=(0.03, -0.07, 0.3), len=0.24, spread=0.06, r=0.012),
         add=[sphere((0, -0.06, 0.3), 0.012), sphere((0.025, -0.05, 0.31), 0.01), sphere((-0.025, -0.05, 0.31), 0.01),
              ellipsoid((0, -0.08, 0.17), (0.07, 0.03, 0.06))]), 120, ("mantis", "insect"))

head(21, "Spider Head", "Hairy spider cephalothorax front with eight eyes, swollen chelicerae and curved fangs.",
     "arachnid", "chitin", "#3a2e28", insect_head, dict(
         head=(0.15, 0.15, 0.12), cz=0.2, surface="fur",
         eyes=[dict(pos=(0.04, -0.14, 0.25), r=0.03), dict(pos=(0.09, -0.12, 0.27), r=0.02),
               dict(pos=(0.05, -0.1, 0.31), r=0.018), dict(pos=(0.11, -0.08, 0.3), r=0.016)],
         mandibles=dict(base=(0.04, -0.14, 0.14), len=0.12, spread=0.02, r=0.035),
         add=[mirror_x(tube([(0.09, -0.12, 0.12), (0.14, -0.2, 0.1), (0.13, -0.26, 0.04)], [0.022, 0.018, 0.016]))]), 121, ("spider", "arachnid"))

head(22, "Ant Head", "Soldier-ant head with oversized toothed mandibles and elbowed antennae.",
     "insect", "chitin", "#5a2a1e", insect_head, dict(
         head=(0.14, 0.12, 0.13), cz=0.2, eyes=[dict(pos=(0.12, -0.04, 0.22), r=(0.025, 0.03, 0.03))],
         mandibles=dict(base=(0.06, -0.12, 0.12), len=0.17, spread=0.08, r=0.028),
         antennae=dict(base=(0.05, -0.1, 0.24), len=0.3, spread=0.14, r=0.012, droop=0.1)), 122, ("ant", "insect", "soldier"))

head(23, "Alien Head", "Elongated alien cranium with ribbed ridges, almond eyes and a small lipless mouth.",
     "alien", "flesh", "#8a9a8a", organic_head, dict(
         cranium=(0.08, 0.34, 0.15, 0.24, 0.15),
         snout=dict(len=0.08, w0=0.06, h0=0.06, w1=0.045, h1=0.04, droop=0.03, z=0.24), jaw=dict(open=0.02),
         eyes=dict(pos=(0.08, -0.1, 0.31), r=0.04, lid=0.6), nostril_size=0.12,
         add=[ellipsoid((0, 0.22, 0.42), (0.12, 0.2, 0.11), (-0.5, 0, 0)),
              *[torus((0, 0.1 + 0.07 * i, 0.4 + 0.02 * i), 0.13 - 0.02 * i, 0.012, (1.3 - 0.15 * i, 0, 0)) for i in range(3)]],
         surface="skin", size=0.6), 123, ("alien", "sci-fi"))

head(24, "Deep Sea Creature Head", "Abyssal predator with a huge underbite of needle teeth, tiny eyes and a glowing lure.",
     "aquatic", "flesh", "#3a3f46", organic_head, dict(
         cranium=(0.0, 0.27, 0.18, 0.18, 0.16),
         snout=dict(len=0.1, w0=0.15, h0=0.08, w1=0.12, h1=0.05, droop=-0.02, z=0.3),
         jaw=dict(open=0.55, len=0.28, w0=0.16, w1=0.13, drop=0.03), teeth=dict(count=9, size=0.016, fangs=(3, 6), inset=0.85, tongue=False),
         eyes=dict(pos=(0.12, -0.08, 0.36), r=0.015),
         add=[tube(bezier((0, -0.1, 0.42), (0, -0.05, 0.6), (0, -0.25, 0.65), (0, -0.33, 0.52), n=8), [0.016] * 8),
              sphere((0, -0.34, 0.5), 0.035)],
         surface="warty", size=0.6), 124, ("anglerfish", "deep sea", "lure"))

head(25, "Octopus Head", "Bulbous octopus mantle with horizontal-pupil eyes, siphon and curling sucker-lined arms.",
     "cephalopod", "flesh", "#8a4a4a", cephalopod_head, dict(mantle=(0.18, 0.22, 0.24), eye=dict(pos=(0.14, -0.08, 0.2), r=0.035)),
     125, ("octopus", "tentacles"))

head(26, "Jellyfish Head", "Translucent jelly bell with scalloped rim, radial canals, glowing nodes and frilled oral arms.",
     "cephalopod", "glow", "#7fc8d8", jelly_head, dict(), 126, ("jellyfish", "glow"))

SKULL = dict(
    skull=True, cranium=(0.03, 0.3, 0.16, 0.18, 0.15), neck=(0.07, 0.12),
    snout=dict(len=0.16, w0=0.11, h0=0.09, w1=0.08, h1=0.06, droop=0.03, z=0.26),
    jaw=dict(open=0.25), teeth=dict(count=7, size=0.014, fangs=(5,), tongue=False), nostril_size=0.45,
    eyes=dict(pos=(0.075, -0.1, 0.31), r=0.035),
    horns=[dict(base=(0.11, 0.02, 0.4), dir=(0.6, 0.6, 0.4), len=0.3, r=0.04, curl=1.6, sweep=-0.3)],
    cut=[mirror_x(ellipsoid((0.16, 0.03, 0.27), (0.04, 0.06, 0.04)))],
    add=[vertebrae(0.15)], surface="bone", size=0.6,
    post_cut=[round_cone((0.05, -0.05, 0.45), (0.0, 0.05, 0.43), 0.004, 0.002), round_cone((-0.08, 0.0, 0.42), (-0.12, 0.08, 0.38), 0.004, 0.002)])
head(27, "Monster Skull", "Bleached monster skull with hollow sockets, ram horns, temporal openings and cracked bone.",
     "undead", "bone", "#d9cfb6", organic_head, SKULL, 127, ("skull", "undead", "bone"))

SKDRAGON = dict(DRAGON)
SKDRAGON.update(skull=True, neck=(0.07, 0.12), surface="bone", nostril_size=0.5, add=[vertebrae(0.18, 4)],
                cut=[mirror_x(ellipsoid((0.15, 0.04, 0.3), (0.04, 0.07, 0.05))), mirror_x(ellipsoid((0.08, -0.3, 0.27), (0.025, 0.06, 0.02)))],
                teeth=dict(count=9, size=0.013, fangs=(7,), tongue=False))
head(28, "Skeletal Dragon Head", "Fossil-dry dragon skull with skeletal horns, open fenestrae and a full rack of teeth.",
     "undead", "bone", "#cfc3a3", organic_head, SKDRAGON, 128, ("dragon", "skeleton", "undead"))

head(29, "Zombie Head", "Rotting humanoid head with sunken eyes, torn cheek exposing teeth and peeling skin.",
     "undead", "flesh", "#7a8a6a", organic_head, dict(
         cranium=(0.02, 0.33, 0.13, 0.15, 0.16), neck=(0.09, 0.15),
         snout=dict(len=0.07, w0=0.1, h0=0.1, w1=0.08, h1=0.08, droop=0.02, z=0.23),
         jaw=dict(open=0.22), teeth=dict(count=5, size=0.011, tongue=False), nose_pad=False, nostril_size=0.3,
         ears=[dict(type="round", pos=(0.13, 0.03, 0.31), size=0.04)],
         eyes=dict(pos=(0.06, -0.12, 0.33), r=0.022, lid=0.7), brow=0.014,
         add=[ellipsoid((0, -0.18, 0.29), (0.025, 0.035, 0.045))],
         cut=[ellipsoid((0.09, -0.13, 0.21), (0.03, 0.04, 0.025)), sphere((-0.1, 0.05, 0.42), 0.03)],
         surface="rot", size=0.55), 129, ("zombie", "undead", "humanoid"))

head(30, "Demon Head", "Infernal demon with forward-curving ram horns, a heavy furrowed brow, pointed ears and fangs.",
     "demon", "flesh", "#8a2a22", organic_head, dict(
         cranium=(0.02, 0.32, 0.14, 0.16, 0.15), neck=(0.12, 0.15),
         snout=dict(len=0.1, w0=0.11, h0=0.1, w1=0.08, h1=0.07, droop=0.03, z=0.23),
         jaw=dict(open=0.2), teeth=dict(count=5, size=0.013, fangs=(3,)), nostril_size=0.3,
         ears=[dict(type="pointed", pos=(0.13, 0.04, 0.33), size=0.07, tilt=(0.3, 0.9, 0))],
         eyes=dict(pos=(0.065, -0.12, 0.33), r=0.022, lid=0.55), brow=0.03,
         horns=[dict(base=(0.08, -0.04, 0.43), dir=(0.5, 0.3, 1), len=0.34, r=0.045, curl=2.0, sweep=0.2)],
         add=[ellipsoid((0, -0.17, 0.3), (0.03, 0.04, 0.06))], surface="warty", size=0.6), 130, ("demon", "infernal", "horns"))

head(31, "Stone Golem Head", "Rough-hewn stone golem head of stacked slabs, cracked surfaces and glowing eye cavities.",
     "construct", "bone", "#77716a", golem_head, dict(rubble=7), 131, ("golem", "stone", "construct"))

head(32, "Mechanical Monster Head", "Armoured war-machine head with a hinged steel jaw, tooth plates, sensor lens and vents.",
     "construct", "metal", "#6d6f73", machine_head, dict(
         dims=(0.17, 0.22, 0.12), jaw=dict(open=0.3, teeth=True), lenses=[(0.09, 0.3, 0.03)], vents=5, wear=True,
         add=[mirror_x(cylinder((0.17, 0.05, 0.2), (0.17, -0.12, 0.12), 0.022, round_r=0.006))]), 132, ("mech", "robot", "monster"))

head(33, "Robot Head", "Rounded robot head with a visor slit, side ear-discs, antenna mast and rivets.",
     "construct", "metal", "#b8bcc2", machine_head, dict(
         dims=(0.16, 0.15, 0.15), visor="slit", round=0.05, vents=3,
         add=[mirror_x(cylinder((0.16, 0, 0.26), (0.19, 0, 0.26), 0.06, round_r=0.01)), cylinder((0.08, 0.05, 0.38), (0.1, 0.07, 0.55), 0.012),
              sphere((0.1, 0.07, 0.56), 0.022)]), 133, ("robot", "sci-fi"))

head(34, "Cyborg Head", "Half-organic cyborg: scarred flesh face fused with a bolted cranial plate and a lens eye.",
     "construct", "flesh", "#9a7a6a", organic_head, dict(
         cranium=(0.02, 0.33, 0.13, 0.15, 0.15), neck=(0.1, 0.15),
         snout=dict(len=0.07, w0=0.1, h0=0.1, w1=0.08, h1=0.08, droop=0.02, z=0.23), jaw=dict(open=0.03),
         ears=[dict(type="round", pos=(0.13, 0.03, 0.31), size=0.04)],
         eyes=dict(pos=(0.06, -0.12, 0.33), r=0.022, lid=0.5), brow=0.016,
         add=[box((0.07, 0.0, 0.4), (0.09, 0.15, 0.08), (0.2, 0.15, 0.1), round_r=0.02),
              cylinder((-0.065, -0.13, 0.33), (-0.065, -0.16, 0.33), 0.03, round_r=0.006),
              *[cylinder((0.07 + dx, -0.15 + dy, 0.45), (0.07 + dx, -0.15 + dy, 0.47), 0.01) for dx, dy in ((-0.05, 0.05), (0.06, 0.08), (0.0, 0.18))]],
         surface="skin", size=0.55), 134, ("cyborg", "sci-fi"))

head(35, "Amorphous Monster Head", "Shapeless ooze head with mismatched eyes and a lopsided toothy maw.",
     "aberration", "slime", "#6a8a4a", blob_head, dict(
         lobes=7, eyes=[((0.08, -0.17, 0.33), 0.035), ((-0.1, -0.14, 0.38), 0.025), ((0.13, -0.08, 0.42), 0.02)],
         mouths=[((0.0, -0.19, 0.2), 0.09, 0.15)]), 135, ("ooze", "blob", "aberration"))

head(36, "Multiple Mouth Head", "Fleshy aberration with three fanged mouths stacked around a single staring eye.",
     "aberration", "flesh", "#8a5a6a", blob_head, dict(
         lobes=4, surface="skin", eyes=[((0.0, -0.18, 0.38), 0.04)],
         mouths=[((0.0, -0.2, 0.22), 0.08, 0.0), ((0.13, -0.13, 0.3), 0.06, 1.0), ((-0.13, -0.13, 0.3), 0.06, -1.0)]), 136, ("mouths", "aberration"))

head(37, "Four-Eyed Monster Head", "Broad-faced predator with two stacked pairs of eyes, a flat nose and a wide fanged mouth.",
     "aberration", "flesh", "#5a6a7a", organic_head, dict(
         cranium=(0.03, 0.3, 0.17, 0.16, 0.16),
         snout=dict(len=0.12, w0=0.13, h0=0.09, w1=0.1, h1=0.07, droop=0.02, z=0.23),
         jaw=dict(open=0.18), teeth=dict(count=6, size=0.012, fangs=(4,)),
         eyes=dict(positions=[(0.08, -0.12, 0.33), (0.11, -0.09, 0.4)], r=0.024, lid=0.45), brow=0.014,
         ears=[dict(type="fin", pos=(0.16, 0.05, 0.32), size=0.07)], surface="warty", size=0.6), 137, ("four eyes", "aberration"))

head(38, "Long-Necked Reptile Head", "Small plesiosaur-like head carried high on a long curving neck.",
     "reptile", "scales", "#5a7a5a", organic_head, dict(
         cranium=(-0.02, 0.62, 0.1, 0.12, 0.08), neck=(0.1, 0.5),
         snout=dict(len=0.16, w0=0.07, h0=0.055, w1=0.045, h1=0.035, droop=0.02, z=0.6),
         jaw=dict(open=0.2), teeth=dict(count=6, size=0.009, inset=0.9),
         eyes=dict(pos=(0.07, -0.08, 0.64), r=0.018),
         add=[tube(bezier((0, 0.06, 0.0), (0, 0.1, 0.25), (0, -0.05, 0.4), (0, -0.04, 0.58), n=8), [0.13, 0.12, 0.1, 0.09, 0.085, 0.08, 0.075, 0.07])],
         surface="fine_scales", size=0.8), 138, ("plesiosaur", "long neck", "reptile"))

head(39, "Armored Beast Head", "Rhino-like armoured beast with a nose horn, bony face plates and a spiked neck frill.",
     "beast", "scales", "#5a5550", organic_head, dict(
         cranium=(0.04, 0.27, 0.17, 0.18, 0.14),
         snout=dict(len=0.24, w0=0.13, h0=0.1, w1=0.09, h1=0.075, droop=0.05, z=0.24), jaw=dict(open=0.04),
         eyes=dict(pos=(0.12, -0.08, 0.3), r=0.018), brow=0.02,
         horns=[dict(base=(0, -0.33, 0.28), dir=(0, -0.4, 1), len=0.2, r=0.05, curl=0.5),
                dict(base=(0, -0.18, 0.36), dir=(0, -0.2, 1), len=0.1, r=0.03, curl=0.3)],
         add=[clip_plane(shell(ellipsoid((0, 0.16, 0.36), (0.25, 0.08, 0.2), (0.35, 0, 0)), 0.035), (0, 0.1, 0.3), (0, 0.6, 1), k=0.01),
              spike_row([(0.15, 0.17, 0.42), (0.0, 0.18, 0.5), (-0.15, 0.17, 0.42)], (0, 0.6, 1), [0.025] * 3, lean=(0, 0.4, 0)),
              *[mirror_x(ellipsoid((0.09, -0.15 + i * 0.07, 0.36 - i * 0.02), (0.05, 0.04, 0.02), (0.3, 0, 0))) for i in range(3)]],
         surface="plates", size=0.7), 139, ("rhino", "armored", "beast"))

head(40, "Split Jaw Monster Head", "Horror head whose lower jaw splits into four toothed mandible petals around a deep throat.",
     "aberration", "flesh", "#6a3a4a", organic_head, dict(
         cranium=(0.03, 0.32, 0.16, 0.17, 0.15),
         snout=dict(len=0.12, w0=0.12, h0=0.08, w1=0.1, h1=0.06, droop=0.0, z=0.27), jaw=dict(open=0.6, len=0.05),
         teeth=dict(count=6, size=0.012, lower=False, tongue=False),
         eyes=dict(positions=[(0.1, -0.08, 0.37)], r=0.022, lid=0.5), brow=0.02,
         add=[mirror_x(tube(bezier((0.06, -0.08, 0.2), (0.16, -0.18, 0.18), (0.18, -0.3, 0.1), (0.1, -0.34, 0.04), n=7), [0.04, 0.035, 0.03, 0.025, 0.02, 0.016, MIN_TIP])),
              mirror_x(tube(bezier((0.04, -0.1, 0.17), (0.06, -0.22, 0.08), (0.04, -0.3, 0.02), (0.0, -0.32, 0.03), n=6), [0.035, 0.03, 0.025, 0.02, 0.015, MIN_TIP]))],
         surface="skin", size=0.6), 140, ("split jaw", "horror"))
