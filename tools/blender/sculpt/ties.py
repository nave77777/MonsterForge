"""Finds loose pieces in exported print meshes and plans the struts kept in joins.json.

    import ties
    ties.plan("MF_ARM_064")   # {"struts": [[from, to, radius], ...], "gaps": [% of size], "bubbles": n, "off": alignment error}

A closed air bubble inside solid material is also a separate shell, but nothing is loose there, so it gets no strut.
"""
import os

import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
MM_PER_UNIT = 25.0
STL = np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])


def shells(aid):
    d = np.fromfile(os.path.join(ROOT, "MonsterForge", "Exports", aid + ".stl"), dtype=STL, offset=84)
    v, inv = np.unique(np.round(d["v"].reshape(-1, 3), 4), axis=0, return_inverse=True)
    f = inv.reshape(-1, 3)
    lab = np.arange(len(v))
    while True:
        m, n = lab[f].min(1), lab.copy()
        for k in range(3):
            np.minimum.at(n, f[:, k], m)
        n = n[n]
        if (n == lab).all():
            return v / MM_PER_UNIT, f, lab
        lab = n


def plan(aid, build):
    v, f, lab = shells(aid)
    u, c = np.unique(lab, return_counts=True)
    size = float(np.ptp(v, 0).max())
    out = {"struts": [], "gaps": [], "bubbles": 0, "off": 0.0}
    if len(u) < 2:
        return out
    shape, _ = build()
    field = lambda p: np.asarray(shape(np.asarray(p, np.float32)))
    out["off"] = round(float(np.median(np.abs(field(v[::max(1, len(v) // 300)])))), 4)
    main, todo, lf = u[c.argmax()], [], lab[f[:, 0]]
    for k in u:
        if k == main:
            continue
        t = v[f[lf == k]]
        t = t[::max(1, len(t) // 400)]
        n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
        n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
        mid = t.mean(1)
        # material lies on the side where the field is negative: outside the shell means a bubble
        inside, outside = np.median(field(mid - n * 0.003)), np.median(field(mid + n * 0.003))
        vol = np.einsum("ij,ij->i", v[f[lf == k]][:, 0], np.cross(v[f[lf == k]][:, 1], v[f[lf == k]][:, 2])).sum()
        if vol < 0 or inside > outside:
            out["bubbles"] += 1
        else:
            todo.append(k)
    pts, done = [Vector(p) for p in v.tolist()], [main]
    while todo:
        tree = BVHTree.FromPolygons(pts, f[np.isin(lf, done)].tolist())
        best = None
        for k in todo:
            s = v[lab == k]
            for p in s[::max(1, len(s) // 600)].tolist():
                h = tree.find_nearest(Vector(p))
                if best is None or h[3] < best[0]:
                    best = (h[3], k, Vector(p), h[0])
        g, k, p, q = best
        r = max(0.0035, 0.012 * size)
        d = (p - q).normalized() if g > 1e-6 else Vector((0, 0, 1))
        out["struts"].append([[round(x, 4) for x in p + d * r * 0.8], [round(x, 4) for x in q - d * r * 0.8], round(r, 4)])
        out["gaps"].append(round(100 * g / size, 2))
        done.append(k)
        todo.remove(k)
    return out
