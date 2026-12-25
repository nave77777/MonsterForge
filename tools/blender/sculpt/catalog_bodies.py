"""Category B — Bodies and torsos (30)."""
import math

from bodies import (arachnid_body, biped_torso, blob_torso, fish_body, golem_torso, insect_body, machine_torso,
                    plant_body, quadruped_torso, serpent_body, shell_body, skeleton_torso)
from kit import MIN_TIP, horn, spike_row
from sdf import blend, box, capsule, cylinder, ellipsoid, mirror_x, polygon_slab, round_cone, sphere, torus, transform, tube, union

B = []


def body(n, name, desc, sub, material, color, builder, params, seed, tags=()):
    B.append(dict(id=f"MF_BODY_{n:03d}", name=name, desc=desc, sub=sub, material=material, color=color,
                  web_category="body", tags=list(tags), build=lambda b=builder, p=params, s=seed: b(p, s)))


def plates_row(n, y0, y1, z, w, h, tilt=0.4):
    return union(*[box((0, y0 + (y1 - y0) * i / (n - 1), z), (w, 0.05, h), (tilt, 0, 0), round_r=0.02) for i in range(n)])


body(1, "Dragon Body", "Deep-chested dragon trunk with shoulder muscle, ribbed flanks, keeled belly and a spined back.",
     "dragon", "scales", "#56683a", quadruped_torso, dict(
         len=1.1, h=1.0, w=1.0, surface="scales",
         spines=dict(**{"from": (0, -0.55, 0.36), "to": (0, 0.55, 0.22)}, n=7, size=0.045, lean=(0, 0.6, 0)),
         add=[ellipsoid((0, -0.25, -0.26), (0.18, 0.4, 0.07))]), 201, ("dragon",))
body(2, "Reptile Body", "Low-slung lizard trunk with wide hips, sagging belly folds and pebbled scales.",
     "reptile", "scales", "#6b7a3a", quadruped_torso, dict(len=1.15, h=0.7, w=1.1, belly=1.1, ridge=False, surface="fine_scales"), 202, ("lizard",))
body(3, "Wolf Body", "Lean wolf ribcage with a deep chest, tucked waist and thick neck ruff.",
     "mammal", "flesh", "#6e6a66", quadruped_torso, dict(
         len=1.0, h=0.95, w=0.85, belly=0.8, ridge=False, surface="fur",
         add=[ellipsoid((0, -0.5, 0.2), (0.24, 0.18, 0.26))]), 203, ("wolf",))
body(4, "Bear Body", "Heavy bear trunk with a shoulder hump, broad back and thick fur.",
     "mammal", "flesh", "#4e3a2a", quadruped_torso, dict(len=1.05, h=1.15, w=1.2, belly=1.15, hump=1.4, ridge=False, surface="fur"), 204, ("bear",))
body(5, "Lion Body", "Muscular feline trunk with a narrow waist and a mane draped over the shoulders.",
     "mammal", "flesh", "#b08a4f", quadruped_torso, dict(
         len=1.05, h=0.95, w=0.9, belly=0.85, ridge=False, surface="fur",
         add=[ellipsoid((0, -0.52, 0.12), (0.32, 0.22, 0.36))]), 205, ("lion",))
body(6, "Gorilla Body", "Massive knuckle-walker torso: huge shoulders and traps, barrel chest and pot belly.",
     "mammal", "flesh", "#3a3634", biped_torso, dict(w=1.25, d=1.15, muscle=1.35, waist=1.2, surface="fur",
                                                    add=[ellipsoid((0, 0.05, 0.5), (0.36, 0.2, 0.14))]), 206, ("gorilla", "ape"))
body(7, "Spider Body", "Hairy spider with a ridged cephalothorax and bulbous patterned abdomen.",
     "arachnid", "chitin", "#3a2e28", arachnid_body, dict(surface="fur", amp=0.8), 207, ("spider",))
body(8, "Insect Body", "Wasp-like thorax with a pinched waist and a banded, tapering abdomen.",
     "insect", "chitin", "#8a6a2a", insect_body, dict(segments=6, ab_r=0.2, abdomen_len=0.75, surface="chitin"), 208, ("insect", "wasp"))
body(9, "Beetle Body", "Armoured beetle body with a domed pronotum shield and broad abdomen.",
     "insect", "chitin", "#2d3b2a", insect_body, dict(segments=4, ab_r=0.3, ab_w=1.2, abdomen_len=0.55, pronotum=True, sag=0.3, surface="chitin",
                                                     add=[ellipsoid((0, 0.35, 0.12), (0.34, 0.42, 0.2))]), 209, ("beetle",))
body(10, "Scorpion Body", "Flattened scorpion mesosoma of overlapping tergite plates with a raised tail mount.",
     "arachnid", "chitin", "#7a5a2a", insect_body, dict(segments=7, ab_r=0.22, ab_w=1.3, abdomen_len=0.8, sag=0.0, ab_lift=0.1, surface="plates",
                                                       add=[plates_row(6, 0.15, 0.8, 0.18, 0.24, 0.03, 0.15)]), 210, ("scorpion",))
body(11, "Serpent Body", "Thick coiled serpent body rising into a striking posture, with belly scutes.",
     "reptile", "scales", "#6b5b2a", serpent_body, dict(surface="scales"), 211, ("snake", "serpent"))
def octopus_body(p, seed=0):
    from heads import cephalopod_head
    from bodies import S, pair, LIMB_SLOTS
    shape, _ = cephalopod_head(dict(mantle=(0.2, 0.26, 0.3), eye=dict(pos=(0.15, -0.09, 0.22), r=0.04), arms=8), seed)
    shape = transform(shape, (0, 0, -0.45), (0, 0, 0), 2.1)
    sockets = [S("neck", (0, 0.1, 0.55), ["head", "special"]), *pair("arm", (0.35, -0.05, -0.2), ["arms", "special"], (0, 0, 0.6)),
               S("spine", (0, 0.3, 0.3), LIMB_SLOTS)]
    return shape, {"sockets": sockets, "attach": "Mantle body with eight arm roots"}


body(12, "Octopus Body", "Soft cephalopod mantle with lateral eyes, siphon and a ring of sucker-lined arm roots.",
     "cephalopod", "flesh", "#8a4a4a", octopus_body, dict(), 212, ("octopus",))
body(13, "Deep Sea Fish Body", "Abyssal fish body with photophore bumps, long dorsal fin ray and lateral line.",
     "aquatic", "flesh", "#3a3f46", fish_body, dict(len=1.2, h=0.36, w=0.24, fin=1.3, surface="warty",
                                                  add=[union(*[sphere((0.22, -0.4 + i * 0.12, -0.18), 0.022) for i in range(7)]),
                                                       union(*[sphere((-0.22, -0.4 + i * 0.12, -0.18), 0.022) for i in range(7)])]), 213, ("deep sea", "fish"))
body(14, "Whale Monster Body", "Huge barrel-shaped leviathan body with throat grooves, barnacle clusters and flippers.",
     "aquatic", "flesh", "#4a5560", fish_body, dict(len=1.6, h=0.45, w=0.42, fin=0.4, ventral=False, surface="skin",
                                                  add=[union(*[sphere((0.3 + (i % 3) * 0.03, -0.1 + i * 0.05, 0.3), 0.03) for i in range(6)])]), 214, ("whale", "leviathan"))
body(15, "Turtle Body", "Domed turtle shell with carved scutes, serrated rim and plastron.",
     "reptile", "scales", "#6b6a45", shell_body, dict(surface="plates", amp=0.6), 215, ("turtle", "shell"))
body(16, "Bat Creature Body", "Compact furred bat torso with a deep keel chest for powerful wing muscles.",
     "mammal", "flesh", "#3d3230", biped_torso, dict(w=0.85, d=1.1, muscle=1.1, surface="fur",
                                                   add=[ellipsoid((0, -0.2, 0.15), (0.12, 0.12, 0.3))]), 216, ("bat",))
body(17, "Multi-Armed Body", "Broad humanoid torso with a second pair of shoulder sockets and stacked muscle.",
     "humanoid", "flesh", "#8a5a4a", biped_torso, dict(w=1.15, muscle=1.15, extra_arms=True, surface="skin",
                                                     add=[mirror_x(sphere((0.38, -0.02, 0.08), 0.1))]), 217, ("multi-arm",))
body(18, "Stone Golem Torso", "Torso of stacked hewn stone blocks with cracks and a glowing rune core.",
     "construct", "bone", "#77716a", golem_torso, dict(), 218, ("golem", "stone"))
body(19, "Skeleton Torso", "Full skeletal torso: vertebral column, ribcage, sternum, clavicles and pelvis.",
     "undead", "bone", "#d9cfb6", skeleton_torso, dict(surface="bone"), 219, ("skeleton", "undead"))
body(20, "Zombie Torso", "Rotting humanoid torso with exposed ribs on one side and sagging flesh.",
     "undead", "flesh", "#7a8a6a", biped_torso, dict(w=0.95, muscle=0.8, ribs=True, surface="rot",
                                                   cut=[ellipsoid((0.18, -0.2, 0.15), (0.12, 0.08, 0.16))]), 220, ("zombie", "undead"))
body(21, "Mechanical Torso", "Armoured robotic chassis with a reactor core, rib vents, pistons and bolted plates.",
     "construct", "metal", "#6d6f73", machine_torso, dict(), 221, ("mech", "robot"))
body(22, "Cyborg Torso", "Muscled organic torso fused with a bolted steel chest plate and spinal conduit.",
     "construct", "flesh", "#9a7a6a", biped_torso, dict(surface="skin",
                                                      add=[box((-0.14, -0.22, 0.25), (0.16, 0.06, 0.2), (0.0, -0.2, 0), round_r=0.03),
                                                           tube([(0, 0.22, 0.5), (0, 0.26, 0.1), (0, 0.24, -0.35)], [0.04, 0.045, 0.04])]), 222, ("cyborg",))
body(23, "Alien Torso", "Elongated alien torso with an exposed keel ribcage and segmented abdominal plates.",
     "alien", "flesh", "#8a9a8a", biped_torso, dict(w=0.8, d=0.9, muscle=0.7, waist=0.7, ribs=True, surface="skin",
                                                  add=[ellipsoid((0, -0.22, 0.25), (0.05, 0.06, 0.25)), *[ellipsoid((0, -0.17, -0.1 - i * 0.09), (0.15, 0.04, 0.035)) for i in range(4)]]), 223, ("alien",))
body(24, "Amorphous Torso", "Shapeless ooze mass with scattered eyes and a drooling mouth.",
     "aberration", "slime", "#6a8a4a", blob_torso, dict(), 224, ("ooze", "blob"))
body(25, "Carnivorous Plant Body", "Swollen bulb with a fanged flytrap mouth, splayed leaves and gripping roots.",
     "plant", "flesh", "#4f7a3a", plant_body, dict(), 225, ("plant", "carnivorous"))
body(26, "Natural Armor Torso", "Beast trunk covered in overlapping bony scutes like natural plate armour.",
     "beast", "scales", "#5a5550", quadruped_torso, dict(len=1.05, h=0.9, w=1.0, surface="plates", amp=1.2,
                                                       add=[mirror_x(plates_row(5, -0.45, 0.45, 0.3, 0.12, 0.03, 0.2))]), 226, ("armored",))
body(27, "Spiked Monster Torso", "Hulking humanoid torso bristling with bone spikes along shoulders and spine.",
     "monster", "flesh", "#6a3a3a", biped_torso, dict(w=1.1, muscle=1.2, surface="warty",
                                                    spines=dict(**{"from": (0, 0.24, 0.45), "to": (0, 0.24, -0.3)}, n=6, size=0.04, normal=(0, 1, 0.2), lean=(0, 0.2, -0.4)),
                                                    add=[mirror_x(spike_row([(0.4, 0.05, 0.5), (0.45, 0.1, 0.42)], (1, 0.3, 0.6), [0.04, 0.035], lean=(0, 0.3, 0)))]), 227, ("spikes",))
body(28, "Armored Reptile Torso", "Crocodilian trunk with rows of raised osteoderm plates along the back.",
     "reptile", "scales", "#4b5a3a", quadruped_torso, dict(len=1.2, h=0.75, w=1.05, ridge=False, surface="plates",
                                                         add=[mirror_x(union(*[box((0.08 + 0.07 * j, -0.5 + i * 0.12, 0.25 - 0.02 * j), (0.025, 0.04, 0.025), (0.2, 0, 0), round_r=0.01)
                                                                               for i in range(9) for j in range(2)]))]), 228, ("crocodile", "armored"))
body(29, "Long-Necked Creature Body", "Sauropod-like trunk with a long upward neck base and heavy hips.",
     "beast", "scales", "#5a7a5a", quadruped_torso, dict(len=1.1, h=1.0, w=1.0, ridge=False, surface="fine_scales",
                                                       add=[tube([(0, -0.5, 0.2), (0, -0.7, 0.45), (0, -0.78, 0.7)], [0.2, 0.15, 0.12])]), 229, ("sauropod", "long neck"))
body(30, "Heavy Beast Torso", "Enormous hunched beast torso with a towering shoulder hump and thick hide folds.",
     "beast", "flesh", "#5a4a3a", quadruped_torso, dict(len=1.0, h=1.2, w=1.3, belly=1.2, hump=2.0, ridge=False, surface="warty",
                                                      cut=[mirror_x(torus((0.0, -0.4, 0.0), 0.33, 0.01, (math.pi / 2, 0.3, 0)))]), 230, ("beast", "heavy"))
