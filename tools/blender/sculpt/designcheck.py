"""
Quick design check: builds every new part and reports broken ones, duplicate names
and paint/shape pieces that float away from the rest.

It imports a private copy of the sculpt modules, so it is safe to run while a
batch is being produced in the same Blender.
"""
import importlib
import os
import sys
import time
import traceback

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def _fresh():
    names = [f[:-3] for f in os.listdir(HERE) if f.endswith(".py") and f[:-3] not in ("designcheck",)]
    saved = {n: sys.modules.pop(n) for n in names if n in sys.modules}
    try:
        catalog = importlib.import_module("catalog")
        forms = importlib.import_module("forms")
    finally:
        for n in names:
            sys.modules.pop(n, None)
        sys.modules.update(saved)
    return catalog, forms


def loose(shape, n=44):
    """Number of separate pieces on a coarse grid (union-find by flood fill)."""
    lo, hi = np.asarray(shape.lo, float) - 0.01, np.asarray(shape.hi, float) + 0.01
    h = (hi - lo).max() / n
    dims = np.maximum(np.ceil((hi - lo) / h).astype(int) + 1, 2)
    g = np.stack(np.meshgrid(*[lo[i] + h * np.arange(dims[i]) for i in range(3)], indexing="ij"), -1).reshape(-1, 3).astype(np.float32)
    inside = (shape(g) < h * 0.62).reshape(dims)
    left, sizes = inside.copy(), []
    while left.any():
        seed = np.zeros_like(left)
        seed[tuple(np.argwhere(left)[0])] = True
        while True:
            s = seed.copy()
            for ax in range(3):
                a, b = [slice(None)] * 3, [slice(None)] * 3
                a[ax], b[ax] = slice(1, None), slice(None, -1)
                s[tuple(a)] |= seed[tuple(b)]
                s[tuple(b)] |= seed[tuple(a)]
            s &= left
            if (s == seed).all():
                break
            seed = s
        sizes.append(int(seed.sum()))
        left &= ~seed
    return sorted(sizes, reverse=True)


def check(prefixes, start=0, budget=40, pieces=True):
    t0 = time.time()
    catalog, forms = _fresh()
    bad, floating = [], []
    items = [a for a in forms.X if a["id"].split("_")[1] in prefixes]
    nxt = None
    for i, a in enumerate(items[start:], start):
        if time.time() - t0 > budget:
            nxt = i
            break
        try:
            sh, info = a["build"]()
            ext = (np.asarray(sh.hi) - np.asarray(sh.lo)).max()
            if ext > 6 or not np.isfinite(ext):
                bad.append([a["id"], a["name"], f"extent {ext:.1f}"])
            sh(np.zeros((4, 3), np.float32))
            for q, c in info["paint"]:
                assert isinstance(c, str) and c.startswith("#"), "colour"
                q(np.zeros((4, 3), np.float32))
            if pieces:
                sz = loose(sh)
                if len(sz) > 1:
                    floating.append([a["id"], a["name"], sz[:5]])
        except Exception:
            bad.append([a["id"], a["name"], traceback.format_exc()[-330:]])
    names, dup = {}, []
    for a in catalog.ALL:
        if names.setdefault(a["name"], a["id"]) != a["id"]:
            dup.append(a["name"])
    return {"next": nxt, "of": len(items), "bad": bad, "floating": floating, "duplicate_names": dup, "total": len(forms.X), "sec": round(time.time() - t0, 1)}
