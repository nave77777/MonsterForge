"""The 1,368-asset MonsterForge catalog, assembled from the per-category modules."""
import importlib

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

BY_ID = {a["id"]: a for a in ALL}


def get(aid):
    return BY_ID[aid]


def ids(prefix=""):
    return [a["id"] for a in ALL if a["id"].startswith(prefix)]
