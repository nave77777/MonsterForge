"""
Ogre Head — quality-gate sculpt (pass 3).

Blender Z-up, metres, faces -Y. Origin = centre of the flat neck cut (the
point that sits on the body's neck socket).

Build order mirrors a traditional sculpt: primary masses → secondary forms
(brow, cheekbones, nose, lips, jaw, ears, neck muscles) → tertiary detail
(wrinkles, folds, warts, skin texture).

Ogre proportions: small sloped cranium, heavy overhanging brow, small deep-set
eyes, broad flattened nose, jaw wider than the skull, underbite with lower
tusks rising in front of the upper lip, bull neck.
"""
import math

import numpy as np

from sdf import (
    above,
    blend,
    capsule,
    carve,
    clip_plane,
    displace,
    ellipsoid,
    mirror_x,
    project_to_surface,
    round_cone,
    sphere,
    tube,
    wave_noise,
)

EYE = (0.086, -0.222, 0.372)
EYE_R = 0.027


def primary():
    neck = blend(
        0.06,
        round_cone((0, 0.05, 0.0), (0, 0.03, 0.25), 0.19, 0.165),
        ellipsoid((0, 0.1, 0.05), (0.25, 0.16, 0.09)),  # trapezius root
    )
    cranium = blend(
        0.07,
        ellipsoid((0, 0.06, 0.42), (0.2, 0.24, 0.19)),
        ellipsoid((0, 0.14, 0.37), (0.185, 0.16, 0.17)),  # occiput
        mirror_x(ellipsoid((0.12, -0.03, 0.34), (0.11, 0.14, 0.12))),  # temples
    )
    jaw = blend(
        0.05,
        ellipsoid((0, -0.145, 0.175), (0.255, 0.2, 0.11)),  # mandible, wider than the skull
        ellipsoid((0, -0.28, 0.15), (0.13, 0.08, 0.07)),  # chin, jutting forward
        mirror_x(ellipsoid((0.205, -0.04, 0.225), (0.07, 0.1, 0.1))),  # masseters
        mirror_x(ellipsoid((0.17, -0.17, 0.205), (0.065, 0.06, 0.05))),  # jowls
    )
    return blend(0.06, neck, cranium, jaw)


def secondary(base):
    brow = mirror_x(capsule((0.0, -0.222, 0.402), (0.15, -0.165, 0.44), 0.052))
    cheekbones = mirror_x(ellipsoid((0.13, -0.165, 0.33), (0.075, 0.055, 0.045), (0, 0, 0.45)))
    under_eye = mirror_x(ellipsoid((0.095, -0.2, 0.338), (0.045, 0.028, 0.02)))
    nose = blend(
        0.022,
        round_cone((0, -0.232, 0.385), (0, -0.282, 0.31), 0.034, 0.046),  # bridge
        ellipsoid((0, -0.294, 0.29), (0.076, 0.05, 0.046)),  # bulb
        mirror_x(ellipsoid((0.06, -0.268, 0.284), (0.04, 0.036, 0.032))),  # alae
    )
    muzzle = blend(
        0.03,
        ellipsoid((0, -0.2, 0.255), (0.17, 0.11, 0.08)),  # maxilla
        ellipsoid((0, -0.258, 0.236), (0.13, 0.045, 0.028)),  # upper lip
    )
    lower_lip = ellipsoid((0, -0.312, 0.198), (0.165, 0.06, 0.036))  # underbite
    ears = mirror_x(
        blend(
            0.02,
            ellipsoid((0.2, 0.06, 0.37), (0.032, 0.068, 0.092), (0.35, 0.4, 0)),
            round_cone((0.205, 0.08, 0.4), (0.3, 0.16, 0.48), 0.03, 0.006),  # pointed tip
        )
    )
    neck_muscles = mirror_x(round_cone((0.17, 0.06, 0.28), (0.06, -0.14, 0.03), 0.04, 0.05))  # SCM
    throat = blend(
        0.03,
        ellipsoid((0, -0.17, 0.08), (0.035, 0.03, 0.04)),  # larynx
        ellipsoid((0, -0.2, 0.105), (0.14, 0.08, 0.05)),  # dewlap
    )
    head = blend(0.045, base, brow, cheekbones, under_eye, muzzle, neck_muscles, throat)
    head = blend(0.02, head, lower_lip)
    head = blend(0.018, head, nose)
    head = blend(0.03, head, ears)

    # Shallow eye sockets under the brow, nostrils, ear bowls, mouth line.
    head = carve(head, 0.012, mirror_x(sphere((EYE[0], EYE[1] - 0.006, EYE[2] + 0.002), 0.034)))
    head = carve(
        head,
        0.007,
        mirror_x(ellipsoid((0.036, -0.31, 0.266), (0.011, 0.01, 0.008), (0.6, 0, 0))),  # nostrils
        mirror_x(ellipsoid((0.226, 0.05, 0.37), (0.012, 0.038, 0.05), (0.35, 0.4, 0))),  # ear bowl
        mirror_x(
            tube(
                [(0, -0.302, 0.214), (0.07, -0.293, 0.213), (0.125, -0.262, 0.222), (0.158, -0.222, 0.235)],
                [0.007, 0.007, 0.006, 0.003],
            )
        ),
    )

    # Eyes: eyeball + lids built as shells around it (heavy, half-closed upper lid).
    ex, ey, ez = EYE
    eyeball = sphere(EYE, EYE_R)
    upper_lid = clip_plane(sphere(EYE, EYE_R * 1.18), (ex, ey, ez + 0.002), (0, -0.25, 1), k=0.004)
    lower_lid = clip_plane(sphere(EYE, EYE_R * 1.12), (ex, ey, ez - 0.013), (0, -0.2, -1), k=0.004)
    head = blend(0.004, head, mirror_x(eyeball))
    head = blend(0.008, head, mirror_x(upper_lid), mirror_x(lower_lid))

    # Lower tusks rising from the underbite in front of the upper lip.
    tusks = mirror_x(
        tube(
            [(0.1, -0.322, 0.205), (0.126, -0.352, 0.25), (0.14, -0.356, 0.3), (0.128, -0.332, 0.345)],
            [0.03, 0.023, 0.014, 0.004],
        )
    )
    return blend(0.01, head, tusks)


def on_forehead(x, z):
    """Point on the forehead surface at (x, z) (cranium front)."""
    cy, ry, rx, rz, cz = 0.06, 0.24, 0.2, 0.19, 0.42
    t = 1 - (x / rx) ** 2 - ((z - cz) / rz) ** 2
    return (x, cy - ry * math.sqrt(max(t, 0.0)), z)


def tertiary(head, seed=7):
    cuts = []
    # Forehead furrows following the skull curvature, slightly wavy.
    for i, z in enumerate((0.475, 0.5, 0.525)):
        xs = np.linspace(-0.11 + i * 0.01, 0.11 - i * 0.01, 9)
        pts = [on_forehead(x, z + 0.004 * math.sin(x * 38 + i)) for x in xs]
        cuts.append(tube(pts, [0.002, 0.0035, 0.004, 0.0045, 0.0045, 0.0045, 0.004, 0.0035, 0.002]))
    # Crow's feet fanning from the outer eye corner.
    for a in (-0.4, 0.0, 0.4):
        o = np.array([0.122, -0.19, 0.372])
        d = np.array([math.cos(a) * 0.03, 0.018, math.sin(a) * 0.03])
        cuts.append(mirror_x(round_cone(tuple(o), tuple(o + d), 0.003, 0.0015)))
    # Nasolabial folds (groove) with the cheek rolling over them.
    fold = [(0.082, -0.262, 0.305), (0.112, -0.255, 0.268), (0.14, -0.236, 0.238), (0.162, -0.208, 0.215)]
    cuts.append(mirror_x(tube(fold, [0.003, 0.0045, 0.0045, 0.003])))
    roll = mirror_x(tube([(p[0] + 0.012, p[1] + 0.008, p[2] + 0.004) for p in fold], [0.01, 0.014, 0.013, 0.008]))
    # Neck folds under the jaw.
    for z in (0.075, 0.115):
        ring = [(math.sin(t) * 0.17, -math.cos(t) * 0.17 + 0.02, z + 0.012 * math.cos(t)) for t in np.linspace(-1.0, 1.0, 9)]
        cuts.append(tube(ring, [0.002] + [0.004] * 7 + [0.002]))

    head = blend(0.012, head, roll)
    head = carve(head, 0.003, *cuts)

    # Warts scattered on scalp, cheeks and nose.
    rng = np.random.default_rng(seed)
    regions = [((0.0, 0.05, 0.6), (0.15, 0.17, 0.02), 12), ((0.15, -0.15, 0.29), (0.04, 0.04, 0.04), 4),
               ((-0.15, -0.15, 0.29), (0.04, 0.04, 0.04), 3), ((0.0, -0.3, 0.3), (0.03, 0.01, 0.015), 2),
               ((0.0, 0.2, 0.4), (0.15, 0.04, 0.1), 6)]
    seeds = np.concatenate([np.array(c) + rng.uniform(-1, 1, (n, 3)) * np.array(s) for c, s, n in regions]).astype(np.float32)
    on_surf, normals = project_to_surface(head, seeds)
    radii = rng.uniform(0.004, 0.009, len(on_surf))
    warts = [sphere(tuple(p - n * r * 0.4), float(r)) for p, n, r in zip(on_surf, normals, radii)]
    head = blend(0.005, head, *warts)

    # Leathery skin undulation, kept off the tusks and eyeballs.
    keep_off = mirror_x(
        blend(
            0.01,
            tube([(0.1, -0.322, 0.205), (0.14, -0.356, 0.3), (0.128, -0.332, 0.345)], [0.038, 0.027, 0.012]),
            sphere(EYE, EYE_R * 1.3),
        )
    )

    def mask(P):
        return np.clip(keep_off(P) / 0.012, 0, 1)

    return displace(head, 0.0014, wave_noise(seed, 60.0, octaves=3), mask=mask)


def build():
    return above(tertiary(secondary(primary())), 0.0)


BOUNDS = ((-0.34, -0.4, -0.01), (0.34, 0.33, 0.66))
