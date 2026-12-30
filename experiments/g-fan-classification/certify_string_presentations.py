"""Generate or verify full g-fan witnesses for the explicit string presentations in a manifest.

The manifest contains one JSON block of records: atlas, arrows, relations,
permutation, and sign. Vertex-path strings use digits 0 through 3. The
permutation and sign transport the stored candidate to algebra coordinates.
"""

import argparse
from datetime import datetime
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import platform
import re
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import qpa
from lib.g_fan_geometry import transform
from lib.g_fan_realization_qpa import verify_convex_fan_realization
from lib.string_fan_realization_qpa import find_string_fan_realization


def algebra_from_spec(spec):
    arrows = [tuple(map(int, path)) for path in spec["arrows"]]
    relations = [tuple(map(int, path)) for path in spec["relations"]]
    assert len(arrows) == len(set(arrows))
    assert all(len(a) == 2 and all(0 <= v < 4 for v in a) for a in arrows)
    assert all(len(r) >= 3 and all(0 <= v < 4 for v in r) for r in relations)
    assert all(sum(a == v for a, b in arrows) <= 2 and sum(b == v for a, b in arrows) <= 2
               for v in range(4))
    quadratic = {r for r in relations if len(r) == 3}
    for a, b in arrows:
        assert sum((a, b, d) not in quadratic for c, d in arrows if c == b) <= 1
        assert sum((c, a, b) not in quadratic for c, d in arrows if d == a) <= 1
    named = [(i, j, f"a{i}{j}") for i, j in arrows]
    path_algebra = qpa.PathAlgebra(qpa.Field.prime(5), qpa.Quiver(
        [str(i) for i in range(4)], [(str(i), str(j), name) for i, j, name in named]))
    index = {a: i for i, a in enumerate(arrows)}
    rel_indices, zero_paths = [], []
    for vertices in relations:
        word = tuple(index[a, b] for a, b in zip(vertices, vertices[1:]))
        path = path_algebra.generator(named[word[0]][2])
        for i in word[1:]:
            path *= path_algebra.generator(named[i][2])
        rel_indices.append(word)
        zero_paths.append(path)
    algebra = path_algebra.quotient(zero_paths)
    assert int(algebra.dimension()) > 0
    return algebra, named, rel_indices, arrows, relations


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("generate", "verify"))
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--manifest", type=Path, required=True)
    args = parser.parse_args()
    blocks = re.findall(r"```json\s*\n(.*?)\n```", args.manifest.read_text(), re.S)
    assert len(blocks) == 1
    specs = json.loads(blocks[0])
    assert len({r["atlas"] for r in specs}) == len(specs)
    frontier_path = Path("data/g-fan-classification/rank-four-frontier.json")
    frontier = json.loads(frontier_path.read_text())
    by_atlas = {r["atlas"]: r for r in frontier["candidates"]}
    metadata = {"date": datetime.now().astimezone().isoformat(),
                "command": [sys.executable, *sys.argv], "python": platform.python_version(),
                "engine": "qpa-rust", "engine_version": version("qpa-rust"),
                "field": "GF(5)", "side": "right", "path_product": "left to right",
                "relation_encoding": "zero-based vertex sequences"}
    start = time.monotonic()
    if args.mode == "generate":
        result = {**metadata, "status": "running", "cases": [], "presentation_scope": specs,
                  "scope": "Explicit listed string presentations and their complete convex g-fans; no exhaustive presentation-family assertion",
                  "inputs": {str(frontier_path): hashlib.sha256(frontier_path.read_bytes()).hexdigest()}}
    else:
        result = json.loads(args.certificate.read_text())
        assert result["status"] == "complete" and result["presentation_scope"] == specs
        assert len(result["cases"]) == len(specs)
    for index, spec in enumerate(specs):
        target = by_atlas[spec["atlas"]]
        fan = transform((tuple(map(tuple, target["rays"])), tuple(map(tuple, target["maximal_cones"]))),
                        spec["permutation"], spec["sign"])
        algebra, named, relations, arrows, vertex_relations = algebra_from_spec(spec)
        if args.mode == "generate":
            found = find_string_fan_realization(algebra, named, relations, [fan])
            assert found["status"] == "realized", spec
            row = {"index": index, "atlas": spec["atlas"], "arrows": arrows,
                   "relations": vertex_relations, "status": "convex", "fan_class": index + 1,
                   "algebra_dimension": int(algebra.dimension()), "rays": fan[0],
                   "maximal_cones": fan[1], "witnesses": found["witnesses"],
                   "search_statistics": {k: found[k] for k in ("word_bound", "strings_tested", "prefixes_pruned")},
                   "verification": found["verification"]}
            result["cases"].append(row)
            args.certificate.write_text(json.dumps(result, indent=2) + "\n")
        else:
            row = result["cases"][index]
            assert row["index"] == index and row["atlas"] == spec["atlas"]
            assert tuple(map(tuple, row["arrows"])) == tuple(arrows)
            assert tuple(map(tuple, row["relations"])) == tuple(vertex_relations)
            assert row["algebra_dimension"] == int(algebra.dimension())
            assert (tuple(map(tuple, row["rays"])), tuple(map(tuple, row["maximal_cones"]))) == fan
            witnesses = {int(i): record for i, record in row["witnesses"].items()}
            assert verify_convex_fan_realization(algebra, fan, witnesses) == row["verification"]
        print(json.dumps({"case": index, "atlas": spec["atlas"], "mode": args.mode}), flush=True)
    if args.mode == "generate":
        result.update(status="complete", convex_fan_classes=len(specs), status_counts={"convex": len(specs)},
                      elapsed_seconds=time.monotonic() - start)
        args.certificate.write_text(json.dumps(result, indent=2) + "\n")
    else:
        verification = {**metadata, "status": "verified-computationally", "certificate": str(args.certificate),
                        "verified_presentations": len(specs), "convex_classes": len(specs),
                        "scope": "Every explicit string presentation and its complete fan, by QPA module witnesses and exact orthant coverage; coordinate transport to the necessary candidate list",
                        "elapsed_seconds": time.monotonic() - start}
        args.certificate.with_name(args.certificate.stem + "-verification.json").write_text(json.dumps(verification, indent=2) + "\n")
        print(json.dumps(verification, indent=2))


if __name__ == "__main__":
    main()
