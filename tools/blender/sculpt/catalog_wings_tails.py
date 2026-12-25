"""Category D — Wings (20) and Category E — Tails (20)."""
import math

from appendages import (bone_wing, crystal_cluster, crystal_wing, elytra_wing, feather_wing, fin_wing, insect_wing,
                        membrane_wing, plated_wing, segmented_tail, tail)
from kit import MIN_TIP, horn, spike_row
from sdf import blend, box, cylinder, ellipsoid, mirror_x, polygon_slab, round_cone, sphere, torus, transform, tube, union

W = []
T = []


def wing(n, name, desc, sub, material, color, builder, params, seed, tags=()):
    W.append(dict(id=f"MF_WING_{n:03d}", name=name, desc=desc, sub=sub, material=material, color=color, web_category="wings",
                  tags=list(tags), mirrorable=True, variants=["L (authored)", "R (mirror X in editor)"],
                  build=lambda b=builder, p=params, s=seed: b(p, s)))


def tl(n, name, desc, sub, material, color, builder, params, seed, tags=()):
    T.append(dict(id=f"MF_TAIL_{n:03d}", name=name, desc=desc, sub=sub, material=material, color=color, web_category="tail",
                  tags=list(tags), build=lambda b=builder, p=params, s=seed: b(p, s)))


# --------------------------------- wings ---------------------------------
wing(1, "Large Dragon Wing", "Vast dragon wing: heavy arm bones, five finger spars, scalloped membrane and a thumb claw.",
     "dragon", "scales", "#56683a", membrane_wing, dict(span=1.5, tips=[(1.0, 0.3), (1.0, 0.0), (0.88, -0.28), (0.62, -0.42), (0.35, -0.38)], surface="skin"), 501, ("dragon",))
wing(2, "Small Dragon Wing", "Compact juvenile dragon wing with rounded membrane panels.",
     "dragon", "scales", "#7a5a9a", membrane_wing, dict(span=0.9, tips=[(0.95, 0.15), (0.85, -0.15), (0.6, -0.35)], scallop=0.25), 502, ("dragon", "juvenile"))
wing(3, "Bat Wing", "Leathery bat wing with long finger bones and deeply scalloped trailing edge.",
     "mammal", "flesh", "#3d3230", membrane_wing, dict(span=1.1, tips=[(1.0, 0.2), (0.98, -0.1), (0.8, -0.38), (0.5, -0.45)], scallop=0.45), 503, ("bat",))
wing(4, "Damaged Bat Wing", "Battle-torn bat wing with ragged holes and split membrane panels.",
     "mammal", "flesh", "#4a3a36", membrane_wing, dict(span=1.1, tips=[(1.0, 0.2), (0.98, -0.1), (0.8, -0.38), (0.5, -0.45)], scallop=0.5, tears=6), 504, ("bat", "damaged"))
wing(5, "Raven Wing", "Black raven wing with long fingered primaries and layered coverts.",
     "bird", "obsidian", "#26272c", feather_wing, dict(span=1.1, feather_len=1.1), 505, ("raven", "feathers"))
wing(6, "Eagle Wing", "Broad eagle wing with slotted primaries and overlapping secondary feathers.",
     "bird", "flesh", "#6b4a2f", feather_wing, dict(span=1.3, feather_len=1.0), 506, ("eagle", "feathers"))
wing(7, "Transparent Insect Wing", "Single veined insect wing with a crisp cell pattern.",
     "insect", "glow", "#bfe3e8", insect_wing, dict(span=1.0, lobes=[dict(c=(0.5, 0, 0.0), r=(0.5, 0.15), rot=8)], veins=6, cross=7), 507, ("insect",))
wing(8, "Dragonfly Wing", "Dragonfly fore- and hindwing pair joined at the hinge, densely veined.",
     "insect", "glow", "#9fd3c8", insect_wing, dict(span=1.0, lobes=[dict(c=(0.55, 0, 0.06), r=(0.55, 0.09), rot=10), dict(c=(0.5, 0, -0.06), r=(0.5, 0.11), rot=-12)], veins=5, cross=9), 508, ("dragonfly",))
wing(9, "Butterfly Wing", "Broad butterfly wing with fore and hind lobes and raised eyespot rings.",
     "insect", "flesh", "#d4813a", insect_wing, dict(span=0.9, lobes=[dict(c=(0.45, 0, 0.2), r=(0.45, 0.32), rot=25), dict(c=(0.35, 0, -0.2), r=(0.35, 0.28), rot=-35)], veins=6, cross=3,
                                                       add=[torus((0.5, 0.0, 0.3), 0.08, 0.016, (math.pi / 2, 0, 0)), torus((0.35, 0.0, -0.25), 0.06, 0.014, (math.pi / 2, 0, 0))]), 509, ("butterfly",))
wing(10, "Beetle Wing", "Hard ridged elytron shell with the folded membranous hindwing beneath.",
     "insect", "chitin", "#2d3b2a", elytra_wing, dict(span=0.9), 510, ("beetle",))
wing(11, "Dark Angel Wing", "Great feathered wing with long sweeping primaries, in a dark fallen-angel style.",
     "celestial", "obsidian", "#2a2530", feather_wing, dict(span=1.6, feather_len=1.25), 511, ("angel", "feathers"))
wing(12, "Demon Wing", "Membrane demon wing with spiked knuckles and hooked finger tips.",
     "demon", "flesh", "#6a1f1a", membrane_wing, dict(span=1.3, tips=[(1.0, 0.35), (1.02, 0.0), (0.85, -0.3), (0.55, -0.42)], scallop=0.4,
                                                      spikes=[(0.5, (0.3, 0.0, 1), 0.12, 0.03), (2, (0.6, 0.0, 1), 0.18, 0.035)]), 512, ("demon",))
wing(13, "Bone Wing", "Bare skeletal wing of bones and knuckles with spurred tips and rag remnants.",
     "undead", "bone", "#d9cfb6", bone_wing, dict(span=1.3, membrane_rags=True), 513, ("bone", "undead"))
wing(14, "Crystal Wing", "Wing of jagged crystal prisms growing from a slender arm bone.",
     "crystal", "glow", "#7fd6ff", crystal_wing, dict(span=1.2), 514, ("crystal",))
wing(15, "Stone Wing", "Heavy gargoyle-style wing of carved stone feather slabs.",
     "construct", "bone", "#77716a", plated_wing, dict(span=1.2, plates=7, surface="stone"), 515, ("stone", "gargoyle"))
wing(16, "Mechanical Wing", "Hinged steel wing of overlapping plates on a hydraulic spar.",
     "construct", "metal", "#6d6f73", plated_wing, dict(span=1.3, plates=8, wear=True), 516, ("mech",))
wing(17, "Robot Wing", "Sleek robot wing with swept panels and an underslung thruster pod.",
     "construct", "metal", "#b8bcc2", plated_wing, dict(span=1.2, plates=5, thrusters=True), 517, ("robot", "thruster"))
wing(18, "Alien Wing", "Translucent alien membrane with bioluminescent veins and organic holes.",
     "alien", "glow", "#8de07a", membrane_wing, dict(span=1.2, tips=[(0.95, 0.4), (1.05, 0.05), (0.7, -0.4)], scallop=0.2, tears=3, surface="slime"), 518, ("alien",))
wing(19, "Spiked Wing", "Membrane wing with a row of bone spikes along the leading edge.",
     "monster", "scales", "#5a3a3a", membrane_wing, dict(span=1.2, tips=[(1.0, 0.25), (0.95, -0.05), (0.75, -0.32), (0.5, -0.4)],
                                                        spikes=[(0.3, (0.0, 0.0, 1), 0.1, 0.025), (0.6, (0.2, 0.0, 1), 0.12, 0.028), (0.85, (0.4, 0.0, 1), 0.12, 0.028)]), 519, ("spikes",))
wing(20, "Fin-Like Wing", "Ribbed aquatic fin that doubles as a gliding wing.",
     "aquatic", "scales", "#2f6f7a", fin_wing, dict(span=1.1), 520, ("fin", "aquatic"))

# --------------------------------- tails ---------------------------------
tl(1, "Dragon Tail", "Long muscular dragon tail with dorsal spines and a spade-shaped tip.",
   "dragon", "scales", "#56683a", tail, dict(len=1.4, r0=0.15, r1=0.03, tip="spade", spikes=dict(start=1, every=2, size=0.09), surface="scales"), 601, ("dragon",))
tl(2, "Lizard Tail", "Tapering lizard tail with fine scales and a gentle S-curve.",
   "reptile", "scales", "#6b7a3a", tail, dict(len=1.2, r0=0.11, r1=0.015, curve=[(0, 0, 0), (0.1, 0.35, -0.1), (-0.1, 0.7, -0.12), (0.05, 1.0, -0.1)], tip="point", surface="fine_scales"), 602, ("lizard",))
tl(3, "Crocodile Tail", "Heavy crocodilian tail with twin rows of raised scute crests.",
   "reptile", "scales", "#4b5a3a", tail, dict(len=1.4, r0=0.16, r1=0.03, plates=True, spikes=dict(start=2, every=1, size=0.05, sides=True), surface="plates"), 603, ("crocodile",))
tl(4, "Serpent Tail", "Thick serpentine tail coiling into a loose spiral with ventral scutes.",
   "reptile", "scales", "#6b5b2a", tail, dict(len=1.3, r0=0.15, r1=0.02, curve=[(0, 0, 0), (0.4, 0.5, -0.1), (-0.4, 0.8, -0.05), (0.1, 0.6, 0.1)], tip="point", rings=0.035, surface="fine_scales"), 604, ("snake",))
tl(5, "Scorpion Stinger Tail", "Arching segmented scorpion metasoma ending in a venom bulb and curved stinger.",
   "arachnid", "chitin", "#7a5a2a", segmented_tail, dict(len=1.1, r0=0.09, tip="stinger", surface="chitin"), 605, ("scorpion",))
tl(6, "Armored Scorpion Tail", "Heavy plated scorpion tail with spiked segments and a broad barbed stinger.",
   "arachnid", "chitin", "#3a2a22", segmented_tail, dict(len=1.2, r0=0.12, n=7, tip="stinger", surface="plates"), 606, ("scorpion", "armored"))
tl(7, "Spiked Tail", "Muscular tail ringed with spikes along the top and sides.",
   "monster", "scales", "#5a3a3a", tail, dict(len=1.2, r0=0.14, r1=0.04, tip="point", spikes=dict(start=1, every=1, size=0.08, sides=True), surface="warty"), 607, ("spikes",))
tl(8, "Blade Tail", "Whip tail ending in a long flattened bone blade.",
   "monster", "bone", "#cfc3a3", tail, dict(len=1.3, r0=0.12, r1=0.035, tip="blade", surface="skin"), 608, ("blade",))
tl(9, "Hammer Tail", "Armoured tail ending in a transverse hammer of fused bone.",
   "beast", "bone", "#8a7a6a", tail, dict(len=1.1, r0=0.15, r1=0.07, tip="hammer", plates=True, surface="plates"), 609, ("hammer",))
tl(10, "Club Tail", "Ankylosaur-style tail with a spiked bony club.",
   "beast", "bone", "#8a7a6a", tail, dict(len=1.2, r0=0.16, r1=0.08, tip="club", plates=True, surface="plates"), 610, ("club", "ankylosaur"))
tl(11, "Fish Tail", "Scaled fish tail with a forked caudal fin and fin rays.",
   "aquatic", "scales", "#3f7a8a", tail, dict(len=0.9, r0=0.13, r1=0.04, curve=[(0, 0, 0), (0, 0.3, 0), (0, 0.6, 0), (0, 0.9, 0.0)], tip="fish", surface="fine_scales"), 611, ("fish",))
tl(12, "Shark Tail", "Muscular shark tail with an asymmetric heterocercal fin.",
   "aquatic", "scales", "#5d6f7c", tail, dict(len=1.0, r0=0.15, r1=0.05, curve=[(0, 0, 0), (0, 0.35, 0), (0, 0.7, 0.02), (0, 1.0, 0.05)], tip="shark", surface="fine_scales", amp=0.5), 612, ("shark",))
tl(13, "Whale Tail", "Broad leviathan tail with horizontal flukes and a notched trailing edge.",
   "aquatic", "flesh", "#4a5560", tail, dict(len=1.2, r0=0.2, r1=0.06, curve=[(0, 0, 0), (0, 0.35, -0.02), (0, 0.7, 0.0), (0, 1.0, 0.05)], tip="whale", surface="skin"), 613, ("whale",))
tl(14, "Octopus Tail", "Single thick tentacle tail curling at the tip, with paired suckers.",
   "cephalopod", "flesh", "#8a4a4a", tail, dict(len=1.2, r0=0.14, r1=0.015, curve=[(0, 0, 0), (0.1, 0.5, -0.2), (0.3, 0.9, 0.0), (0.1, 0.7, 0.15)], tip="point", surface="slime",
                                                  rings=0.06), 614, ("octopus", "tentacle"))
tl(15, "Triple Tentacle Tail", "Three intertwining tentacles sprouting from one fleshy root.",
   "aberration", "slime", "#6a4a6a", tail, dict(len=1.0, r0=0.13, r1=0.04, curve=[(0, 0, 0), (0, 0.15, 0), (0, 0.25, 0), (0, 0.3, 0)],
                                                  add=[tube([(0, 0.3, 0), (0.25, 0.6, -0.1), (0.3, 0.9, 0.1), (0.2, 1.05, 0.25)], [0.08, 0.06, 0.035, MIN_TIP]),
                                                       tube([(0, 0.3, 0), (-0.2, 0.65, 0.05), (-0.35, 0.85, -0.1), (-0.3, 1.0, -0.25)], [0.08, 0.06, 0.035, MIN_TIP]),
                                                       tube([(0, 0.3, 0), (0.05, 0.7, -0.25), (0.0, 0.95, -0.35), (-0.05, 1.15, -0.3)], [0.08, 0.06, 0.035, MIN_TIP])],
                                                  k=0.06, surface="slime"), 615, ("tentacles",))
tl(16, "Insect Tail", "Segmented insect abdomen tip with an ovipositor spike.",
   "insect", "chitin", "#8a6a2a", segmented_tail, dict(len=0.8, r0=0.09, n=6, curve=[(0, 0, 0), (0, 0.4, -0.05), (0, 0.7, -0.1), (0, 0.95, -0.2)], tip="ovipositor", surface="chitin"), 616, ("insect",))
tl(17, "Mechanical Tail", "Articulated steel tail of cylinder segments, joint rings and an underslung cable.",
   "construct", "metal", "#6d6f73", segmented_tail, dict(len=1.2, r0=0.08, n=9, style="mech", curve=[(0, 0, 0), (0, 0.4, -0.08), (0, 0.8, -0.05), (0.05, 1.05, 0.1)], wear=True), 617, ("mech",))
tl(18, "Robot Tail", "Slim robot tail of tapering segments ending in a blade emitter.",
   "construct", "metal", "#b8bcc2", segmented_tail, dict(len=1.1, r0=0.065, n=8, style="mech", tip="blade", curve=[(0, 0, 0), (0, 0.45, 0.0), (0, 0.8, 0.05), (0, 1.05, 0.15)]), 618, ("robot",))
tl(19, "Bone Tail", "Skeletal tail of caudal vertebrae with dorsal and lateral processes.",
   "undead", "bone", "#d9cfb6", segmented_tail, dict(len=1.2, r0=0.09, n=11, style="bone", curve=[(0, 0, 0), (0, 0.4, -0.08), (0, 0.8, -0.1), (0.05, 1.05, 0.0)], surface="bone"), 619, ("bone", "undead"))
tl(20, "Crystal Tail", "Tail encrusted with crystal growths and ending in a cluster of prisms.",
   "crystal", "glow", "#7fd6ff", tail, dict(len=1.1, r0=0.12, r1=0.05, tip="crystal",
                                             add=[crystal_cluster((0, 0.35, 0.1), (0, 0.3, 1), 3, 0.18, 0.035, 7), crystal_cluster((0, 0.7, 0.06), (0, 0.4, 1), 3, 0.15, 0.03, 8)],
                                             surface="stone", amp=0.5), 620, ("crystal",))
