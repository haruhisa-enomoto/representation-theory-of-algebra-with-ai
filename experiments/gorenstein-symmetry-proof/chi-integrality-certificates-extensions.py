#!/usr/bin/env python3
"""P-39: chi-integrality certificates over the extension censuses.

Completes P-38 (claim 45): the same Cartan-arithmetic certificate,
applied to every row of the single-line degree-3 extension files
(GS-1E/2E, GS-5E, GS-6E, GS-7E, GS-8E, GS-9 — extension1..9; the
Loewy-5 extension files are empty). An extension row's ideal is the
anchor ideal with one independent line added to one degree-3
component, so its Cartan matrix is the anchor's with that component's
rank bumped by one — the line is independent of the generated space
by construction. Validation per row: the Cartan entries must sum to
the stored algebra dimension; every Gorenstein extension row must
pass both systems.

Output: data/gorenstein-symmetry-proof/chi-integrality-certificates-extensions.json
"""

from __future__ import annotations

import importlib.util
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CX = ROOT / "data/gorenstein-symmetry-counterexample"
OUT_FILE = ROOT / "data/gorenstein-symmetry-proof/chi-integrality-certificates-extensions.json"

_spec = importlib.util.spec_from_file_location(
    "p38census",
    ROOT / "experiments/gorenstein-symmetry-proof/chi-integrality-certificates-census.py",
)
p38 = importlib.util.module_from_spec(_spec)
sys.modules["p38census"] = p38
_spec.loader.exec_module(p38)

FILES = sorted(p.name for p in CX.glob("extension*.json"))


def quiver_arrow_map():
    mapping = {}
    for p in CX.glob("stratum*.json"):
        d = json.loads(p.read_text())
        arrows = tuple(tuple(a) for a in d["arrows"])
        name = d["quiver"]
        if name in mapping:
            assert mapping[name] == arrows, name
        else:
            mapping[name] = arrows
    return mapping


def cartan_extended(arrows, nverts, key, field, component, ):
    """Cartan of the anchor with the extended component's rank + 1."""
    C = p38.cartan_from_key(arrows, nverts, 4, key, field)
    s, t = component
    C[s - 1][t - 1] -= 1  # one more relation line in that component
    assert C[s - 1][t - 1] >= 0
    return C


def main() -> None:
    t0 = time.time()
    arrows_of = quiver_arrow_map()
    summary = []
    targets = []
    for name in FILES:
        data = json.loads((CX / name).read_text())
        rows = data.get("rows", [])
        if not rows:
            summary.append({"file": name, "rows": 0})
            print(name, "EMPTY", flush=True)
            continue
        field = "GF(3)" if "gf3" in name or "-gf3-" in name else data.get("field", "GF(2)")
        assert field == data.get("field", field), (name, field)
        counts = {
            "rows": 0,
            "certified_both_infinite": 0,
            "left_only_infinite": 0,
            "right_only_infinite": 0,
            "no_information": 0,
            "gorenstein_checked": 0,
        }
        for idx, row in enumerate(rows):
            counts["rows"] += 1
            arrows = arrows_of[row["quiver"]]
            nverts = max(max(s, t) for _, s, t in arrows)
            C = cartan_extended(
                arrows, nverts, row["anchor_key"], field,
                tuple(row["extension_component"]),
            )
            assert sum(map(sum, C)) == row["algebra_dimension"], (
                name, idx, C, row["algebra_dimension"]
            )
            Ct = [[C[j][i] for j in range(nverts)] for i in range(nverts)]
            row_sums = [sum(C[i]) for i in range(nverts)]
            col_sums = [sum(C[j][i] for j in range(nverts)) for i in range(nverts)]
            left_ok = p38._solvable_check(Ct, row_sums)
            right_ok = p38._solvable_check(C, col_sums)
            if row["status"] == "gorenstein":
                counts["gorenstein_checked"] += 1
                assert left_ok and right_ok, (name, idx, C)
                continue
            if not left_ok and not right_ok:
                counts["certified_both_infinite"] += 1
            elif not left_ok:
                counts["left_only_infinite"] += 1
                targets.append({"file": name, "row_index": idx, "side_open": "right", "cartan": C})
            elif not right_ok:
                counts["right_only_infinite"] += 1
                targets.append({"file": name, "row_index": idx, "side_open": "left", "cartan": C})
            else:
                counts["no_information"] += 1
        summary.append({"file": name, "field": field, **counts})
        print(name, counts, flush=True)
    totals = {}
    for s in summary:
        for k in ("rows", "certified_both_infinite", "left_only_infinite",
                  "right_only_infinite", "no_information", "gorenstein_checked"):
            totals[k] = totals.get(k, 0) + s.get(k, 0)
    print("TOTALS:", totals)
    OUT_FILE.write_text(
        json.dumps(
            {
                "schema": "chi-integrality-certificates-extensions-v1",
                "scope": (
                    "every row of every single-line degree-3 extension "
                    f"census file ({len(FILES)} files); Cartan = anchor "
                    "Cartan with the extended component's rank + 1; "
                    "validated per row against the stored dimension and "
                    "on every Gorenstein extension row"
                ),
                "files": summary,
                "totals": totals,
                "one_sided_targets": targets,
                "total_seconds": round(time.time() - t0, 2),
            },
            indent=1,
        )
    )
    print("wrote", OUT_FILE)


if __name__ == "__main__":
    main()
