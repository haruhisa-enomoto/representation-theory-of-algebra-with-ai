"""Reconcile the old D4 classical-tilt certificate with the complete covering set.
Run both generation scripts first if their ignored data outputs are absent.
This checks stored exact data; it is not an independent module implementation.
"""
from pathlib import Path
from collections import Counter
import json

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/magnitude-module-categories"
old = json.loads((DATA / "tilting_magnitude_probe.json").read_text())["d4"]
new = json.loads((DATA / "dynkin_magnitude_extrema.json").read_text())
base = new["d4_base"]

def roots(dimensions, ids):
    return frozenset(tuple(dimensions[i]) for i in ids)

by_roots = {roots(base["dimensions"], row["tilt"]): row
            for row in new["d4_candidates"]}
assert len(by_roots) == len(new["d4_candidates"]) == 69
matches = []
for row in old["rows"]:
    selected = roots(old["dimensions"], row["tilt"])
    current = by_roots[selected]
    assert set(current["shifts"]) == {0}
    assert row["magnitude"] == current["magnitude"]
    old_objects = {(tuple(old["dimensions"][i]), 0) for i in row["torsion"]}
    old_objects |= {(tuple(old["dimensions"][i]), 1) for i in row["torsion_free"]}
    new_objects = {(tuple(base["dimensions"][i]), t) for i,t in current["objects"]}
    assert old_objects == new_objects
    matches.append(dict(roots=sorted(selected), magnitude=current["magnitude"],
                        global_dimension=current["global_dimension"],
                        heart_objects=sorted(old_objects)))
assert len(matches) == 20
assert len({tuple(map(tuple, r["roots"])) for r in matches}) == 20
counts = Counter((r["magnitude"], r["global_dimension"]) for r in matches)
assert counts == {("5", 1): 17, ("4", 2): 3}
assert sum(set(r["shifts"]) == {0} for r in new["d4_candidates"]) == 20
output = DATA / "d4_old_scan_reconciliation.json"
output.write_text(json.dumps(dict(matches=matches), indent=2)+"\n")
print(dict(matched=20, distribution=dict(counts), output=str(output)))
