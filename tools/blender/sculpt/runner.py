"""
Entry point used from Blender MCP:

    import runner; runner.start(["MF_HEAD_001", ...], "A1")

Reloads all sculpt modules, then produces the given IDs on Blender's timer
queue (so the MCP call returns immediately). Progress is written to
MonsterForge/Reports/status_<label>.json.
"""
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))

MODULES = ["sdf", "kit", "heads", "bodies", "limbs", "appendages", "misc", "catalog_heads", "catalog_bodies",
           "catalog_limbs", "catalog_wings_tails", "catalog_special", "catalog_armor", "catalog_accessories",
           "organs", "catalog_v3a", "catalog_v3b", "forms", *[f"catalog_v4{c}" for c in "abcdefg"], "forms2", *[f"catalog_v4{c}" for c in "hijklmnopq"], "catalog_v4", "catalog", "pipeline"]


def reload_all():
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    for name in MODULES:
        if not os.path.exists(os.path.join(HERE, name + ".py")):
            continue
        if name in sys.modules:
            importlib.reload(sys.modules[name])
        else:
            importlib.import_module(name)


def start(ids, label):
    import bpy

    reload_all()
    catalog = sys.modules["catalog"]
    pipeline = sys.modules["pipeline"]
    assets = [catalog.get(i) for i in ids]
    status = os.path.join(ROOT, "MonsterForge", "Reports", f"status_{label}.json")
    os.makedirs(os.path.dirname(status), exist_ok=True)
    with open(status, "w", encoding="utf-8") as f:
        f.write('{"state": "queued"}')

    pipeline.run_batch_async(assets, ROOT, label, status)
    return status


def start_queue(batches):
    """Run several (label, ids) batches back to back; writes Reports/queue.json as it goes."""
    import json

    reload_all()
    catalog = sys.modules["catalog"]
    pipeline = sys.modules["pipeline"]
    qpath = os.path.join(ROOT, "MonsterForge", "Reports", "queue.json")
    state = {"i": 0}

    def write(extra):
        with open(qpath, "w", encoding="utf-8") as f:
            json.dump({"batches": [b[0] for b in batches], "current": state["i"], **extra}, f)

    def next_batch():
        if state["i"] >= len(batches):
            write({"state": "done"})
            return
        label, ids = batches[state["i"]]
        status = os.path.join(ROOT, "MonsterForge", "Reports", f"status_{label}.json")
        write({"state": "running", "label": label})
        state["i"] += 1
        pipeline.run_batch_async([catalog.get(i) for i in ids], ROOT, label, status, on_done=next_batch)

    next_batch()
    return qpath
