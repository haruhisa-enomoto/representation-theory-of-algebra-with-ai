"""Assemble certified closed strata and check all remaining wall normals.

The output separates possible g-fans, excluded collections, and uncompleted
collections. It makes no algebraic realization assertion.
"""

import argparse
from collections import Counter
from datetime import datetime
import hashlib
import json
from pathlib import Path
import platform
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import sympy
from lib.g_fan_geometry import canonical


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reductions", nargs="+", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    root = Path("data/g-fan-classification")
    arrow_path = root / "rank-four-arrow-obstructions.json"
    atlas_path = root / "rank-four-corner-atlases.json"
    arrow = json.loads(arrow_path.read_text())
    atlases = json.loads(atlas_path.read_text())
    allowed = {r["atlas"] for r in arrow["rows"] if not r["algebraic_obstruction"]
               and atlases["orbits"][r["atlas"]]["block_sizes"] == [4]}
    inputs = {arrow_path, atlas_path}
    reductions = {}
    completions = {}
    for path in args.reductions:
        certificate = json.loads(path.read_text())
        verification_path = path.with_name(path.stem + "-verification.json")
        verification = json.loads(verification_path.read_text())
        assert verification["status"] == "verified-computationally"
        assert verification["fans_checked"] == certificate["fans_checked"]
        assert verification["reductions_checked"] == certificate["reductions_checked"]
        assert verification["excluded_fans"] == certificate["excluded_fans"]
        inputs.update((path, verification_path))
        for name, digest in certificate["inputs"].items():
            source_path = Path(name)
            assert hashlib.sha256(source_path.read_bytes()).hexdigest() == digest
            inputs.add(source_path)
            if source_path.name.startswith("rank-four-corner-completions-"):
                completions[name] = json.loads(source_path.read_text())
        for row in certificate["rows"]:
            key = (row["input"], row["atlas"], row["completion"])
            assert key not in reductions
            reductions[key] = row
    completed = {}
    candidates = []
    wall_checks = 0
    wall_failures = []
    fan_keys = set()
    for name, data in sorted(completions.items()):
        assert data["status"] == "complete"
        verification_path = Path(name).with_name(Path(name).stem + "-verification.json")
        verification = json.loads(verification_path.read_text())
        assert verification["status"] == "verified-computationally"
        assert verification["atlases"] == data["selected_atlases"]
        assert verification["verified_fans"] == data["total_completions"]
        inputs.add(verification_path)
        for case in data["cases"]:
            atlas = case["atlas"]
            if atlas not in allowed:
                continue
            assert atlas not in completed and case["exhausted"]
            surviving = []
            for index, fan_row in enumerate(case["completions"]):
                row = reductions[name, atlas, index]
                if row["excluded"]:
                    continue
                fan = tuple(map(tuple, fan_row["rays"])), tuple(map(tuple, fan_row["maximal_cones"]))
                bad = []
                for cone in fan[1]:
                    inverse = sympy.Matrix.hstack(*(sympy.Matrix(fan[0][i]) for i in cone)).inv()
                    for i in range(4):
                        normal = tuple(map(int, inverse.row(i)))
                        wall_checks += 1
                        if min(normal) < 0 < max(normal):
                            bad.append({"cone": cone, "row": i, "normal": normal})
                if bad:
                    wall_failures.append({"input": name, "atlas": atlas, "completion": index, "walls": bad})
                    continue
                key = canonical(fan)
                assert key not in fan_keys
                fan_keys.add(key)
                surviving.append(index)
                candidates.append({"atlas": atlas, "input": name, "completion": index,
                                   "rays": fan[0], "maximal_cones": fan[1]})
            completed[atlas] = surviving
    result = {"date": datetime.now().astimezone().isoformat(), "command": [sys.executable, *sys.argv],
              "python": platform.python_version(), "sympy": sympy.__version__,
              "status": "verified-computationally",
              "scope": "All supplied closed strata after certified global-arrow and rank-three reduction exclusions, with all inverse-cone rows checked for sign coherence; no realization assertion",
              "inputs": {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(inputs)},
              "necessary_connected_collections": len(allowed), "completed_collections": len(completed),
              "surviving_count_histogram": dict(Counter(len(v) for v in completed.values())),
              "possible_fans": len(candidates), "wall_rows_checked": wall_checks,
              "wall_exclusions": wall_failures, "uncompleted_atlases": sorted(allowed - completed.keys()),
              "completed_atlases": [{"atlas": k, "surviving_completions": v} for k, v in sorted(completed.items())],
              "candidates": candidates}
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ("inputs", "candidates", "completed_atlases", "uncompleted_atlases")}, indent=2))
    print("uncompleted collections:", len(result["uncompleted_atlases"]))


if __name__ == "__main__":
    main()
