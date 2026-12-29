"""The 1,368-asset MonsterForge catalog, assembled from the per-category modules."""
import importlib
import json
import os

ALL = []
for _name in ("catalog_heads", "catalog_bodies", "catalog_limbs", "catalog_wings_tails", "catalog_special",
              "catalog_armor", "catalog_accessories", "catalog_v3a", "catalog_v3b", "catalog_v4"):
    try:
        _m = importlib.import_module(_name)
    except ModuleNotFoundError:
        continue
    for _attr in ("H", "B", "L", "A", "W", "T", "S", "R", "X"):
        _v = getattr(_m, _attr, None)
        if isinstance(_v, list):
            ALL.extend(_v)

# Thin struts that tie loose pieces to the rest of the part (id -> [[from, to, radius], ...]).
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "joins.json"), encoding="utf-8") as _f:
    _JOINS = json.load(_f)


def _tied(build, struts):
    import forms
    import sdf

    def tied(*args):
        shape, info = build(*args)
        return sdf.union(shape, *[forms.TB([p, q], [r, r]) for p, q, r in struts]), info
    tied.untied = build
    return tied


for _a in ALL:
    if _a["id"] in _JOINS:
        _a["build"] = _tied(_a["build"], _JOINS[_a["id"]])

BY_ID = {a["id"]: a for a in ALL}


def get(aid):
    return BY_ID[aid]


def ids(prefix=""):
    return [a["id"] for a in ALL if a["id"].startswith(prefix)]
