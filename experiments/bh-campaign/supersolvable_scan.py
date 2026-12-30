"""Supersolvability scan of L_Q over the mesh battery algebras.

L_Q is a graded lattice (convex geometry, graded by size), so by
McNamara-Thomas it is SUPERSOLVABLE iff it has a maximal chain of
left-modular elements — tested exactly via subcat.hornlat.

Owner questions (2026-07-12 conversation): is there a clean
characterization of supersolvable L_Q? does "representation-directed
imply supersolvable" hold? Known prior point: the lollipop family is
NON-supersolvable for r >= 3 (trace-top-peck ledger row 16) yet Peck.

Scope: the 16 ladder-battery algebras (Horn closure families recomputed
live). Run from repo root:

    uv run python experiments/bh-campaign/supersolvable_scan.py [tags...]

Writes data/bh-campaign/supersolvable_scan_v1.json; summary in
results/bh-campaign/supersolvable_scan_v1.md.
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "lib" / "python"))

from subcat.hornlat import (horn_closed_family, left_modular_elements,
                            has_left_modular_maximal_chain)  # noqa: E402

DATA = REPO / "data/op-invariance/ladder_law_full_verification_v1.json"


def main():
    data = json.loads(DATA.read_text())
    tags = sys.argv[1:] or list(data["algebra_configs"].keys())
    records = {}
    with tempfile.TemporaryDirectory() as workdir:
        for tag in tags:
            cfg = {k: [tuple(x) if isinstance(x, list) else x for x in v]
                   for k, v in data["algebra_configs"][tag].items()}
            try:
                n, fac, sub = horn_closed_family(cfg, tag, workdir)
            except Exception as exc:  # noqa: BLE001
                print(f"{tag:16s} ERROR {exc}")
                continue
            if len(fac) > 400:
                print(f"{tag:16s} |L|={len(fac)} SKIPPED (size)")
                continue
            lm = left_modular_elements(fac)
            ss = has_left_modular_maximal_chain(fac)
            records[tag] = {"n": n, "L_size": len(fac),
                            "n_left_modular": len(lm),
                            "supersolvable": ss}
            print(f"{tag:16s} n={n:3d} |L|={len(fac):4d} "
                  f"LM={len(lm):4d} supersolvable={ss}")
    out = REPO / "data/bh-campaign/supersolvable_scan_v1.json"
    out.write_text(json.dumps(
        {"name": "supersolvable_scan_v1",
         "script": "experiments/bh-campaign/supersolvable_scan.py",
         "conventions": "L_Q graded by size; supersolvable = maximal chain "
                        "of left-modular elements (McNamara-Thomas for "
                        "graded lattices); closed families from Horn dumps",
         "records": records}, indent=1))
    print("wrote", out)


if __name__ == "__main__":
    main()
