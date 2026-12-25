"""v0.4 catalog: 500 more parts, written in catalog_v4a ... catalog_v4h (this order fixes the ids)."""
import importlib
import os

import forms

for _m in ("a", "b", "c", "d", "e", "f", "g", "h"):
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"catalog_v4{_m}.py")):
        importlib.import_module(f"catalog_v4{_m}")

X = forms.X
