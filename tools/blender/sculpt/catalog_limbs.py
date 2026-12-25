"""Category C — Legs (25) and arms (20). Authored as left limbs; right = X-mirror variant."""
import math

from limbs import bone_limb, insect_limb, machine_limb, organic_limb, stone_limb, tentacle_limb
from kit import MIN_TIP, blade_path, horn
from sdf import blend, box, ellipsoid, polygon_slab, round_cone, sphere, transform, tube, union

L = []


def limb(kind, n, name, desc, sub, material, color, builder, params, seed, tags=()):
    pre = "MF_LEG" if kind == "legs" else "MF_ARM"
    L.append(dict(id=f"{pre}_{n:03d}", name=name, desc=desc, sub=sub, material=material, color=color,
                  web_category=kind, tags=list(tags), mirrorable=True, variants=["L (authored)", "R (mirror X in editor)"],
                  build=lambda b=builder, p=params, s=seed: b(p, s)))


DIGI = [((0, 0, 0), 0.11), ((0, -0.12, -0.35), 0.075), ((0, 0.08, -0.68), 0.05), ((0, 0.0, -0.9), 0.042)]
PLANT = [((0, 0, 0), 0.14), ((0, -0.06, -0.42), 0.1), ((0, 0.02, -0.8), 0.085)]
SPRAWL = [((0, 0, 0), 0.1), ((0.25, -0.05, -0.18), 0.07), ((0.3, -0.06, -0.6), 0.055)]
BIRD = [((0, 0, 0), 0.12), ((0, -0.15, -0.33), 0.07), ((0, 0.12, -0.68), 0.04), ((0, 0.02, -0.93), 0.034)]
HOOF = [((0, 0, 0), 0.1), ((0, -0.08, -0.3), 0.065), ((0, 0.07, -0.6), 0.04), ((0, 0.0, -0.9), 0.034)]
ARM = [((0, 0, 0), 0.11), ((0, 0.05, -0.42), 0.08), ((0, -0.05, -0.78), 0.06)]
INSECT = [(0, 0, 0), (0.25, -0.05, 0.12), (0.45, -0.08, -0.35), (0.5, -0.1, -0.78)]
SPIDER = [(0, 0, 0), (0.28, 0, 0.22), (0.52, 0, 0.2), (0.72, 0, -0.3), (0.78, 0, -0.85)]

# ------------------------------- legs ------------------------------------
limb("legs", 1, "Dragon Leg", "Powerful digitigrade dragon leg with armoured scales, heavy thigh and taloned four-toed foot.",
     "dragon", "scales", "#56683a", organic_limb, dict(joints=DIGI, scale=1.15, muscle=[1.35, 1.15], end=dict(type="talon", toes=3, claw_len=1.1),
                                                      spikes=[((0, 0.1, -0.67), (0, 1, 0.2), 0.08, 0.02)], surface="scales"), 301, ("dragon",))
limb("legs", 2, "Lizard Leg", "Sprawling lizard leg bent outward at the knee with a five-toed clawed foot.",
     "reptile", "scales", "#6b7a3a", organic_limb, dict(joints=SPRAWL, end=dict(type="reptile", toes=5), surface="fine_scales"), 302, ("lizard",))
limb("legs", 3, "Wolf Leg", "Lean canine hind leg with sharp hock, furred thigh and padded clawed paw.",
     "mammal", "flesh", "#6e6a66", organic_limb, dict(joints=DIGI, end=dict(type="paw", toes=4), surface="fur"), 303, ("wolf",))
limb("legs", 4, "Lion Leg", "Muscular feline leg with a broad paw and partly sheathed claws.",
     "mammal", "flesh", "#b08a4f", organic_limb, dict(joints=DIGI, scale=1.05, muscle=[1.4, 1.2], end=dict(type="paw", toes=4, claw_len=0.4), end_scale=1.2, surface="fur"), 304, ("lion",))
limb("legs", 5, "Bear Leg", "Thick plantigrade bear leg with a heavy flat paw and long digging claws.",
     "mammal", "flesh", "#4e3a2a", organic_limb, dict(joints=PLANT, muscle=[1.3, 1.15], end=dict(type="paw", toes=5, claw_len=1.2, splay=0.8), end_scale=1.4, surface="fur"), 305, ("bear",))
limb("legs", 6, "Raptor Leg", "Theropod raptor leg with a sickle claw raised on the second toe.",
     "dinosaur", "scales", "#7a6a4a", organic_limb, dict(joints=BIRD, end=dict(type="talon", toes=3, claw_len=1.2), surface="fine_scales",
                                                      spikes=[((0.05, -0.05, -0.97), (0.3, -0.4, 1), 0.12, 0.025, 1.6)]), 306, ("raptor", "dinosaur"))
limb("legs", 7, "Clawed Bird Leg", "Scaly bird-of-prey leg with ringed scutes and four hooked talons.",
     "bird", "scales", "#c9a64a", organic_limb, dict(joints=BIRD, muscle=[1.4], end=dict(type="talon", toes=3, back=True, claw_len=1.3), surface="plates", amp=0.7,
                                                    add=[ellipsoid((0, -0.05, -0.15), (0.14, 0.14, 0.2))]), 307, ("bird", "eagle"))
limb("legs", 8, "Stag Leg", "Slender deer hind leg with a long cannon bone and cloven hoof with dewclaws.",
     "mammal", "flesh", "#7a5a3a", organic_limb, dict(joints=HOOF, end=dict(type="hoof", cloven=True), surface="fur", amp=0.6), 308, ("stag", "hoof"))
limb("legs", 9, "Goat Leg", "Wiry goat leg with knobbly joints, shaggy shank and a split hoof.",
     "mammal", "flesh", "#8a7e6a", organic_limb, dict(joints=HOOF, scale=0.95, end=dict(type="hoof", cloven=True), surface="fur",
                                                    add=[ellipsoid((0, 0.06, -0.62), (0.06, 0.06, 0.12))]), 309, ("goat", "satyr"))
limb("legs", 10, "Boar Leg", "Short stocky boar leg with bristles and a hard cloven trotter.",
     "mammal", "flesh", "#4a3b30", organic_limb, dict(joints=[((0, 0, 0), 0.13), ((0, -0.08, -0.3), 0.08), ((0, 0.05, -0.55), 0.05), ((0, 0.0, -0.75), 0.045)],
                                                    end=dict(type="hoof", cloven=True), end_scale=1.1, surface="fur"), 310, ("boar",))
limb("legs", 11, "Insect Leg", "Three-jointed insect leg with spined tibia and paired tarsal hooks.",
     "insect", "chitin", "#8a6a2a", insect_limb, dict(joints=INSECT, r=0.035), 311, ("insect",))
limb("legs", 12, "Spider Leg", "Long hairy spider leg with high-arched knee and fine tarsal claws.",
     "arachnid", "chitin", "#3a2e28", insect_limb, dict(joints=SPIDER, r=0.034, surface="fur", n_spines=7), 312, ("spider",))
limb("legs", 13, "Beetle Leg", "Stout beetle leg with a flattened digging tibia edged in teeth.",
     "insect", "chitin", "#2d3b2a", insect_limb, dict(joints=[(0, 0, 0), (0.2, -0.04, 0.06), (0.36, -0.06, -0.3), (0.42, -0.08, -0.62)], r=0.045, swell=1.4, n_spines=6), 313, ("beetle",))
limb("legs", 14, "Mantis Leg", "Thin stilt-like mantis walking leg with a long femur and delicate tarsus.",
     "insect", "chitin", "#7a9a4a", insect_limb, dict(joints=[(0, 0, 0), (0.3, -0.05, 0.18), (0.55, -0.06, -0.4), (0.6, -0.05, -0.85)], r=0.028, spines=False), 314, ("mantis",))
limb("legs", 15, "Scorpion Leg", "Segmented scorpion walking leg with ringed joints and hooked tip.",
     "arachnid", "chitin", "#7a5a2a", insect_limb, dict(joints=[(0, 0, 0), (0.22, 0, 0.1), (0.42, 0, -0.1), (0.52, 0, -0.45), (0.56, 0, -0.62)], r=0.034, bands=True), 315, ("scorpion",))
limb("legs", 16, "Mechanical Leg", "Reverse-joint mech leg with hydraulic pistons, axle joints and a toed foot plate.",
     "construct", "metal", "#6d6f73", machine_limb, dict(joints=[(0, 0, 0), (0, -0.15, -0.35), (0, 0.1, -0.7), (0, 0.0, -0.9)], w=0.065, wear=True), 316, ("mech",))
limb("legs", 17, "Robot Leg", "Straight servo robot leg with armoured shin and flat stabiliser foot.",
     "construct", "metal", "#b8bcc2", machine_limb, dict(joints=[(0, 0, 0), (0, -0.02, -0.45), (0, 0.0, -0.88)], w=0.07, pistons=False), 317, ("robot",))
limb("legs", 18, "Stone Golem Leg", "Pillar of fitted stone blocks with a cracked knee and a slab foot.",
     "construct", "bone", "#77716a", stone_limb, dict(joints=[(0, 0, 0), (0, -0.04, -0.42), (0, 0.0, -0.82)], r=0.13), 318, ("golem", "stone"))
limb("legs", 19, "Zombie Leg", "Rotting humanoid leg with torn flesh exposing the shin bone and a bare foot.",
     "undead", "flesh", "#7a8a6a", organic_limb, dict(joints=[((0, 0, 0), 0.1), ((0, -0.04, -0.45), 0.07), ((0, 0.02, -0.86), 0.05)], muscle=[1.1, 1.0],
                                                     end=dict(type="reptile", toes=5), cut=[ellipsoid((0.04, -0.06, -0.6), (0.05, 0.05, 0.12))],
                                                     add=[round_cone((0, -0.04, -0.48), (0, 0.0, -0.8), 0.02, 0.018)], surface="rot"), 319, ("zombie", "undead"))
limb("legs", 20, "Skeleton Leg", "Skeletal leg: femur, tibia and fibula with knobbed joints and bony foot.",
     "undead", "bone", "#d9cfb6", bone_limb, dict(joints=[(0, 0, 0), (0, -0.04, -0.45), (0, 0.02, -0.86)], r=0.04, pair_bones=True, end="reptile"), 320, ("skeleton",))
limb("legs", 21, "Alien Jointed Leg", "Smooth alien leg with an extra reversed joint and a three-pronged foot.",
     "alien", "flesh", "#8a9a8a", organic_limb, dict(joints=[((0, 0, 0), 0.08), ((0, -0.12, -0.25), 0.055), ((0, 0.08, -0.5), 0.045), ((0, -0.06, -0.72), 0.038), ((0, 0.0, -0.92), 0.032)],
                                                    muscle=[1.15], end=dict(type="talon", toes=3, back=False, claw_len=0.5), surface="skin"), 321, ("alien",))
limb("legs", 22, "Long Alien Leg", "Extremely long, thin alien stilt-leg with bulbous joints and a pointed tip.",
     "alien", "flesh", "#6a7a8a", insect_limb, dict(joints=[(0, 0, 0), (0.1, -0.05, -0.4), (0.05, 0.05, -0.85), (0.08, -0.05, -1.3)], r=0.03, spines=False, end="point", surface="skin"), 322, ("alien", "stilt"))
limb("legs", 23, "Hoofed Monster Leg", "Heavily muscled monster leg ending in a massive solid hoof with feathered fetlock.",
     "monster", "flesh", "#5a3a2a", organic_limb, dict(joints=HOOF, scale=1.15, muscle=[1.45, 1.25], end=dict(type="hoof", cloven=False, dewclaws=False), end_scale=1.5, surface="fur",
                                                      add=[ellipsoid((0, 0.0, -0.95), (0.08, 0.08, 0.05))]), 323, ("minotaur", "hoof"))
limb("legs", 24, "Kangaroo Monster Leg", "Spring-loaded hopping leg with a huge thigh and very long padded foot.",
     "monster", "flesh", "#9a7a5a", organic_limb, dict(joints=[((0, 0, 0), 0.15), ((0, -0.2, -0.3), 0.08), ((0, 0.15, -0.6), 0.05), ((0, 0.12, -0.82), 0.045)], muscle=[1.6, 1.2],
                                                      add=[round_cone((0, 0.12, -0.84), (0, -0.25, -0.88), 0.05, 0.035)],
                                                      end=dict(type="paw", toes=3, claw_len=0.8), surface="fur"), 324, ("kangaroo",))
limb("legs", 25, "Aquatic Creature Leg", "Amphibian leg with a webbed paddle foot and smooth wet skin.",
     "aquatic", "slime", "#4a7a6a", organic_limb, dict(joints=SPRAWL, end=dict(type="reptile", toes=4), surface="slime",
                                                     add=[transform(polygon_slab([(-0.12, 0), (0.12, 0), (0.2, -0.16), (-0.2, -0.16)], 0.012, 0.004), (0.3, -0.12, -0.64), (math.pi / 2, 0, 0))]), 325, ("frog", "aquatic"))

# ------------------------------- arms ------------------------------------
limb("arms", 1, "Dragon Claw Arm", "Scaled dragon foreleg-arm with a four-fingered grasping claw and spur.",
     "dragon", "scales", "#56683a", organic_limb, dict(joints=ARM, scale=1.1, muscle=[1.35, 1.2], end=dict(type="hand", fingers=4, claw_len=1.4, curl=0.8),
                                                      spikes=[((0, 0.1, -0.42), (0, 1, 0.3), 0.1, 0.022)], surface="scales"), 401, ("dragon",))
limb("arms", 2, "Lizard Arm", "Sprawling lizard forelimb with splayed clawed toes.",
     "reptile", "scales", "#6b7a3a", organic_limb, dict(joints=SPRAWL, scale=0.9, end=dict(type="reptile", toes=5), surface="fine_scales"), 402, ("lizard",))
limb("arms", 3, "Muscular Demon Arm", "Hulking demon arm with bulging biceps, veined forearm and black talons.",
     "demon", "flesh", "#8a2a22", organic_limb, dict(joints=ARM, scale=1.15, muscle=[1.6, 1.4], end=dict(type="hand", fingers=4, claw_len=1.0), end_scale=1.15, surface="warty",
                                                    add=[tube([(0.05, -0.05, -0.5), (0.07, -0.08, -0.65), (0.04, -0.07, -0.8)], [0.012, 0.012, 0.01])]), 403, ("demon",))
limb("arms", 4, "Skeleton Arm", "Skeletal arm: humerus, radius and ulna with a bony five-fingered hand.",
     "undead", "bone", "#d9cfb6", bone_limb, dict(joints=[(0, 0, 0), (0, 0.04, -0.42), (0, -0.04, -0.78)], r=0.035, pair_bones=True, end="hand"), 404, ("skeleton",))
limb("arms", 5, "Zombie Arm", "Decaying arm with peeled skin, exposed radius and grasping fingers.",
     "undead", "flesh", "#7a8a6a", organic_limb, dict(joints=ARM, scale=0.95, muscle=[1.0, 0.95], end=dict(type="hand", fingers=4, claw_len=0.3, curl=1.0),
                                                     cut=[ellipsoid((0.04, -0.06, -0.6), (0.045, 0.05, 0.1))], add=[round_cone((0, -0.03, -0.46), (0, -0.05, -0.74), 0.018, 0.016)], surface="rot"), 405, ("zombie",))
limb("arms", 6, "Gorilla Arm", "Enormously thick ape arm with heavy forearm and knuckle-walking fist.",
     "mammal", "flesh", "#3a3634", organic_limb, dict(joints=[((0, 0, 0), 0.14), ((0, 0.05, -0.45), 0.11), ((0, -0.04, -0.88), 0.085)], muscle=[1.5, 1.45],
                                                     end=dict(type="hand", fingers=4, claw_len=0, curl=1.6, finger_len=0.9), end_scale=1.4, surface="fur"), 406, ("gorilla",))
limb("arms", 7, "Long Claw Arm", "Gaunt arm with elongated fingers ending in scythe-like claws.",
     "monster", "flesh", "#5a5a6a", organic_limb, dict(joints=ARM, scale=1.05, muscle=[1.0, 0.95], end=dict(type="hand", fingers=4, claw_len=2.6, finger_len=1.6, curl=0.4), surface="skin"), 407, ("claw",))
limb("arms", 8, "Two-Finger Monster Arm", "Brutish arm ending in two huge hooked digits.",
     "monster", "flesh", "#6a4a3a", organic_limb, dict(joints=ARM, muscle=[1.3, 1.2], end=dict(type="hand", fingers=2, thumb=False, claw_len=2.0, spread=0.9), end_scale=1.4, surface="warty"), 408, ("monster",))
limb("arms", 9, "Six-Finger Monster Arm", "Strange arm with a wide six-fingered hand and opposable thumb.",
     "aberration", "flesh", "#7a6a8a", organic_limb, dict(joints=ARM, end=dict(type="hand", fingers=6, claw_len=0.5, spread=1.1), end_scale=1.15, surface="skin"), 409, ("aberration",))
limb("arms", 10, "Crab Pincer Arm", "Armoured crab arm with spiny segments and a massive crushing pincer.",
     "crustacean", "chitin", "#b4552f", insect_limb, dict(joints=[(0, 0, 0), (0.12, -0.05, -0.2), (0.15, -0.08, -0.45)], r=0.06, end="pincer", pincer=1.6, surface="plates"), 410, ("crab",))
limb("arms", 11, "Scorpion Pincer Arm", "Long scorpion pedipalp with a slender, toothed chela.",
     "arachnid", "chitin", "#7a5a2a", insect_limb, dict(joints=[(0, 0, 0), (0.18, -0.1, -0.1), (0.25, -0.2, -0.35)], r=0.045, end="pincer", pincer=1.2, bands=True), 411, ("scorpion",))
limb("arms", 12, "Octopus Tentacle Arm", "Muscular curling tentacle with paired sucker rows.",
     "cephalopod", "flesh", "#8a4a4a", tentacle_limb, dict(path=[(0, 0, 0), (0.08, -0.05, -0.25), (0.02, -0.12, -0.5), (-0.08, -0.1, -0.7), (-0.05, -0.02, -0.88), (0.05, 0.02, -0.95)], r0=0.1), 412, ("octopus",))
limb("arms", 13, "Spiked Tentacle Arm", "Barbed tentacle with suckers on one side and hooked spines on the other.",
     "aberration", "slime", "#4a5a3a", tentacle_limb, dict(path=[(0, 0, 0), (0.1, -0.02, -0.3), (0.05, -0.1, -0.6), (-0.06, -0.08, -0.85), (-0.02, 0.02, -1.0)], r0=0.1, spikes=True), 413, ("tentacle", "spikes"))
limb("arms", 14, "Insect Articulated Arm", "Multi-jointed insect raptorial arm with spined segments and a hooked tip.",
     "insect", "chitin", "#8a6a2a", insect_limb, dict(joints=[(0, 0, 0), (0.1, -0.12, -0.15), (0.14, -0.1, -0.45), (0.12, -0.18, -0.7)], r=0.04, end="point", n_spines=6), 414, ("insect",))
limb("arms", 15, "Mantis Blade Arm", "Folded mantis raptorial arm with a serrated scything blade.",
     "insect", "chitin", "#7a9a4a", insect_limb, dict(joints=[(0, 0, 0), (0.05, -0.15, -0.2), (0.08, -0.12, -0.5)], r=0.045, end="blade",
                                                     blade=dict(pts=[(0.08, -0.12, -0.5), (0.08, -0.25, -0.42), (0.08, -0.36, -0.3), (0.08, -0.42, -0.16)], w=[0.05, 0.04, 0.03, 0.012], t=0.016)), 415, ("mantis", "blade"))
limb("arms", 16, "Mechanical Arm", "Industrial robot arm with hydraulic pistons, axle joints and a three-finger gripper.",
     "construct", "metal", "#6d6f73", machine_limb, dict(joints=[(0, 0, 0), (0, 0.05, -0.42), (0, -0.05, -0.75)], w=0.065, end="claw", wear=True), 416, ("mech", "robot"))
limb("arms", 17, "Robot Blade Arm", "Sleek robot arm whose forearm ends in a long monomolecular blade.",
     "construct", "metal", "#b8bcc2", machine_limb, dict(joints=[(0, 0, 0), (0, 0.04, -0.4), (0, -0.02, -0.7)], w=0.06, end="blade", pistons=False), 417, ("robot", "blade"))
limb("arms", 18, "Alien Arm", "Slender alien arm with an extra wrist joint and three long suckered fingers.",
     "alien", "flesh", "#8a9a8a", organic_limb, dict(joints=[((0, 0, 0), 0.08), ((0, 0.04, -0.4), 0.055), ((0, -0.03, -0.72), 0.045), ((0, -0.05, -0.85), 0.04)], muscle=[1.0],
                                                    end=dict(type="hand", fingers=3, thumb=False, claw_len=0, finger_len=1.8, spread=0.7), surface="skin"), 418, ("alien",))
limb("arms", 19, "Spiked Monster Arm", "Massive arm studded with bone spikes along the forearm and knuckles.",
     "monster", "flesh", "#6a3a3a", organic_limb, dict(joints=ARM, scale=1.1, muscle=[1.45, 1.3], end=dict(type="hand", fingers=4, claw_len=0.9), surface="warty",
                                                      spikes=[((0, 0.08, -0.5), (0.2, 1, 0.3), 0.1, 0.02), ((0, 0.07, -0.6), (0.2, 1, 0.2), 0.11, 0.022), ((0, 0.06, -0.7), (0.2, 1, 0.1), 0.09, 0.02),
                                                              ((0.1, 0.0, 0.05), (1, 0.2, 0.6), 0.12, 0.025)]), 419, ("spikes",))
limb("arms", 20, "Stone Golem Arm", "Boulder arm of fitted stone blocks ending in a cracked granite fist.",
     "construct", "bone", "#77716a", stone_limb, dict(joints=[(0, 0, 0), (0, 0.04, -0.42), (0, -0.02, -0.78)], r=0.14, end="fist"), 420, ("golem",))
