"""v0.4 catalog: 500 more parts in catalog_v4a ... catalog_v4g, and the v0.5 parts in catalog_v4h onwards (this order fixes the ids)."""
import importlib
import json
import os

import forms
import sdf

for _m in "abcdefghijklmnopq":
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"catalog_v4{_m}.py")):
        importlib.import_module(f"catalog_v4{_m}")

X = forms.X

# Thin struts that tie loose pieces to the rest of the part (id -> [[from, to, radius], ...]).
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "joins.json"), encoding="utf-8") as _f:
    _JOINS = json.load(_f)


def _tied(build, struts):
    def tied(*args):
        shape, info = build(*args)
        return sdf.union(shape, *[forms.TB([p, q], [r, r]) for p, q, r in struts]), info
    return tied


for _a in X:
    if _a["id"] in _JOINS:
        _a["build"] = _tied(_a["build"], _JOINS[_a["id"]])
