"""Match verified algebra constructions to the complete rank-four candidate list.

The input verification records supply algebraic evidence. This aggregation
checks their scopes, deduplicates full fans, and records coordinate symmetries.
It does not replace the module-certificate verifiers.
"""

import argparse
from collections import Counter
from datetime import datetime
import hashlib
from itertools import permutations
import json
from pathlib import Path
import platform
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from lib.finite_gentle_presentations import finite_quadratic_string_presentations
from lib.g_fan_geometry import block_sizes, canonical, transform


def fan_of(row):
    return tuple(map(tuple, row["rays"])), tuple(map(tuple, row["maximal_cones"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificates", nargs="+", type=Path, required=True)
    parser.add_argument("--require-quadratic-family", action="store_true")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    root = Path("data/g-fan-classification")
    frontier_path = root / "rank-four-frontier.json"
    products_path = root / "rank-four-products.json"
    frontier = json.loads(frontier_path.read_text())
    products = json.loads(products_path.read_text())
    assert frontier["status"] == "verified-computationally"
    assert not frontier["uncompleted_atlases"]
    targets, target_keys = {}, {}
    for row in frontier["candidates"]:
        label = f"connected-atlas-{row['atlas']}"
        targets[label] = {"kind": "connected", "atlas": row["atlas"],
                          "rays": row["rays"], "maximal_cones": row["maximal_cones"]}
        key = canonical(fan_of(row))
        assert key not in target_keys
        target_keys[key] = label
    for row in products["classes"]:
        label = f"product-{row['number']}"
        targets[label] = {"kind": "decomposable", "product_number": row["number"],
                          "rays": row["rays"], "maximal_cones": row["maximal_cones"]}
        key = canonical(fan_of(row))
        assert key not in target_keys
        target_keys[key] = label
    inputs = {frontier_path, products_path}
    matched, scope, presentation_keys = {}, [], set()
    for path in args.certificates:
        data = json.loads(path.read_text())
        verification_path = path.with_name(path.stem + "-verification.json")
        verification = json.loads(verification_path.read_text())
        assert data["status"] == "complete"
        assert verification["status"] == "verified-computationally"
        assert verification["certificate"] == str(path)
        assert verification["verified_presentations"] == len(data["cases"])
        assert verification["convex_classes"] == data["convex_fan_classes"]
        assert data["field"] == "GF(5)" and data["side"] == "right"
        inputs.update((path, verification_path))
        local_classes = {}
        counts = Counter()
        for row in data["cases"]:
            pkey = tuple(map(tuple, row["arrows"])), tuple(map(tuple, row["relations"]))
            if args.require_quadratic_family:
                assert pkey not in presentation_keys
                presentation_keys.add(pkey)
            counts[row["status"]] += 1
            if row["status"] != "convex":
                assert row["status"] == "nonconvex"
                continue
            class_id = row["fan_class"]
            if class_id in local_classes:
                continue
            fan = fan_of(row)
            key = canonical(fan)
            assert key in target_keys, (str(path), row["index"], "fan outside necessary list")
            label = target_keys[key]
            local_classes[class_id] = label
            target_fan = fan_of(targets[label])
            symmetry = next((p, s) for p in permutations(range(4)) for s in (1, -1)
                            if transform(target_fan, p, s) == fan)
            witness = {"certificate": str(path), "case": row["index"],
                       "local_fan_class": class_id, "arrows": row["arrows"],
                       "relations": row["relations"],
                       "algebra_dimension": row["algebra_dimension"],
                       "target_to_algebra_permutation": symmetry[0],
                       "target_to_algebra_sign": symmetry[1]}
            matched.setdefault(label, []).append(witness)
        assert len(local_classes) == len(set(local_classes.values())) == data["convex_fan_classes"]
        assert dict(counts) == data["status_counts"]
        scope.append({"certificate": str(path), "presentations": len(data["cases"]),
                      "status_counts": dict(counts), "fan_classes": len(local_classes),
                      "verification_scope": verification["scope"]})
    if args.require_quadratic_family:
        expected = finite_quadratic_string_presentations(4)["finite"]
        assert presentation_keys == {(tuple(map(tuple, r["arrows"])), tuple(map(tuple, r["relations"])))
                                     for r in expected}
    connected = sum(targets[k]["kind"] == "connected" for k in matched)
    rows = []
    for label, witnesses in sorted(matched.items()):
        witnesses.sort(key=lambda r: (r["algebra_dimension"], len(r["arrows"]), r["certificate"], r["case"]))
        rows.append({"target": label, **targets[label], "realizations": witnesses})
    missing = [row["atlas"] for label, row in targets.items()
               if row["kind"] == "connected" and label not in matched]
    result = {"date": datetime.now().astimezone().isoformat(),
              "command": [sys.executable, *sys.argv], "python": platform.python_version(),
              "status": "verified-computationally",
              "scope": "Exact matching of the supplied verified construction families to all geometric candidates; field transfer is supplied separately by the string-presentation proof",
              "whole_rep_finite_quadratic_string_family": args.require_quadratic_family,
              "inputs": {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(inputs)},
              "input_scopes": scope, "realized_family_classes": len(matched),
              "realized_family_connected": connected,
              "realized_family_decomposable": len(matched) - connected,
              "realized_including_all_products": connected + len(products["classes"]),
              "unrealized_connected_atlases": sorted(missing), "classes": rows}
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ("inputs", "classes")}, indent=2))


if __name__ == "__main__":
    main()
