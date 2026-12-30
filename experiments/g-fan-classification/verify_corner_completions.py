"""Verify saved completion fans, without rerunning completion discovery.

Checks exact orthant volumes, flagness, convexity, mutation relations, corner
agreement, and cone intersections by rational linear feasibility. This checks
the emitted fan certificates; search exhaustion still uses the recorded
enumerator's complete finite formulation and its final UNSAT result.
"""

import argparse
from collections import Counter, defaultdict
from datetime import datetime
from fractions import Fraction
import hashlib
from itertools import combinations, product
import json
from math import prod
from pathlib import Path
import platform
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import z3
from sympy import Matrix
from lib.g_fan_completion import _cone_weak_masks, _separation_masks
from lib.g_fan_geometry import check_geometry, coordinate_subfan


def decode(row):
    return tuple(map(tuple, row["rays"])), tuple(map(tuple, row["maximal_cones"]))


def verify_fan(fan, separation_method):
    rays, cones = fan
    check_geometry(fan)
    assert set().union(*map(set, cones)) == set(range(len(rays)))
    volumes = defaultdict(Fraction)
    orthants = defaultdict(list)
    faces = {face for c in cones for size in range(1, 5) for face in combinations(c, size)}
    for c in cones:
        sign = []
        for j in range(4):
            nonzero_signs = {1 if rays[i][j] > 0 else -1 for i in c if rays[i][j]}
            assert len(nonzero_signs) == 1
            sign.append(nonzero_signs.pop())
        sign = tuple(sign)
        volumes[sign] += Fraction(1, prod(sum(abs(x) for x in rays[i]) for i in c))
        orthants[sign].append(set(c))
    assert set(volumes) == set(product((-1, 1), repeat=4))
    assert set(volumes.values()) == {Fraction(1)}
    for size in range(3, 6):
        for clique in combinations(range(len(rays)), size):
            if all(edge in faces for edge in combinations(clique, 2)):
                assert clique in faces
    if separation_method == "linear":
        solver = z3.SolverFor("QF_LRA")
        a = z3.Reals("a0 a1 a2 a3")
        values = [z3.Sum([a[j]*v[j] for j in range(4)]) for v in rays]
    else:
        positive, negative, all_normals = _separation_masks(rays)
        masks = {frozenset(c): _cone_weak_masks(c, positive, negative, all_normals) for c in cones}
    pairs = 0
    for members in orthants.values():
        for c, d in combinations(members, 2):
            if separation_method == "linear":
                solver.push()
                for i in c | d:
                    solver.add(values[i] == 0 if i in c & d else values[i] >= 1 if i in c else values[i] <= -1)
                assert solver.check() == z3.sat, "Cones do not intersect in their common face"
                solver.pop()
            else:
                allowed = masks[frozenset(c)][0] & masks[frozenset(d)][1]
                assert all(allowed & positive[i] for i in c-d) and all(allowed & negative[i] for i in d-c)
            pairs += 1
    return pairs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--separation-method", choices=("linear", "normals"), default="linear")
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    assert data["status"] == "complete"
    for path, digest in data["inputs"].items():
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == digest
    atlas_path = next(p for p in data["inputs"] if "atlases" in p)
    atlas_data = json.loads(Path(atlas_path).read_text())
    fans = tuple(decode(r) for r in atlas_data["fans"])
    selection = data["selection"]
    chosen = {r["index"]: r for r in atlas_data["orbits"]
              if r["normal_obstruction"] is None and r["block_sizes"] == [4]
              and selection["min_interior_rays"] <= r["full_support_candidates"] <= selection["max_interior_rays"]}
    if "arrow_obstructions" in selection:
        obstruction_data = json.loads(Path(selection["arrow_obstructions"]).read_text())
        excluded = {r["atlas"] for r in obstruction_data["rows"] if r["algebraic_obstruction"]}
        assert len(set(chosen) & excluded) == data["excluded_by_arrow_filter"]
        chosen = {i: r for i, r in chosen.items() if i not in excluded}
    assert len(chosen) == len(data["cases"]) == data["selected_atlases"]
    assert set(chosen) == {r["atlas"] for r in data["cases"]}
    checked, pairs = 0, 0
    for row in data["cases"]:
        expected = chosen[row["atlas"]]
        assert row["exhausted"] is True and row["corners"] == expected["corners"]
        assert row["completion_count"] == len(row["completions"])
        distinct = set()
        for completion in row["completions"]:
            fan = decode(completion)
            assert fan not in distinct
            distinct.add(fan)
            pairs += verify_fan(fan, args.separation_method)
            if selection.get("sign_coherent_wall_normals"):
                for c in fan[1]:
                    inverse=Matrix.hstack(*(Matrix(fan[0][i]) for i in c)).inv()
                    assert all(all(x>=0 for x in inverse.row(j)) or all(x<=0 for x in inverse.row(j)) for j in range(4))
            assert tuple(coordinate_subfan(fan, [i for i in range(4) if i != j]) for j in range(4)) == tuple(fans[i] for i in expected["corners"])
            checked += 1
    assert checked == data["total_completions"]
    result = {
        "date": datetime.now().astimezone().isoformat(), "command": [sys.executable, *sys.argv],
        "python": platform.python_version(), "z3": z3.get_version_string(), "input": str(args.input),
        "status": "verified-computationally", "selection": selection,
        "scope": "Geometry and exact corner agreement of all emitted fans; finite case coverage checked, solver exhaustion is inherited from the recorded search",
        "atlases": len(chosen), "verified_fans": checked, "separation_method": args.separation_method,
        "exact_separation_checks": pairs,
        "completion_count_histogram": dict(sorted(Counter(r["completion_count"] for r in data["cases"]).items())),
    }
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
