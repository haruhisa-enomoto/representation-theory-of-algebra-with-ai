"""Check the corner census by tensor contraction and explicit exclusion witnesses.

Does not call the atlas generator or its facet-lift filter. Orbit expansion
and a separate six-plane tensor count certify coverage of the finite input.
"""

import argparse
from collections import Counter
from datetime import datetime
from itertools import combinations, permutations
import json
from pathlib import Path
import platform
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import numpy as np
from lib.g_fan_geometry import coordinate_subfan, facet_normals, transform


def decode(row):
    return tuple(map(tuple, row["rays"])), tuple(map(tuple, row["maximal_cones"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("data/g-fan-classification/rank-four-corner-atlases.json"))
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    products = json.loads(Path(data["input_rank_three"]).read_text())
    sources = {r["source_table_number"]: decode(r) for r in products["rank_three_fans"]}
    fans = tuple(decode(r) for r in data["fans"])
    fan_index = {f: i for i, f in enumerate(fans)}
    assert len(fans) == len(fan_index) == 486
    for i, row in enumerate(data["fans"]):
        assert row["index"] == i
        assert transform(sources[row["source_table_number"]], row["permutation"], row["sign"]) == fans[i]
    expected = {transform(f, p, s) for f in sources.values()
                for p in permutations(range(3)) for s in (-1, 1)}
    assert expected == set(fans)
    profiles = [tuple(coordinate_subfan(f, p) for p in combinations(range(3), 2)) for f in fans]
    planes = sorted({p for profile in profiles for p in profile})
    assert len(planes) == 16
    plane_index = {p: i for i, p in enumerate(planes)}
    weights = np.zeros((16, 16, 16), dtype=np.int64)
    for profile in profiles:
        weights[tuple(plane_index[p] for p in profile)] += 1
    # Coordinates a,b,c,d,e,f stand for the planes 01,02,03,12,13,23.
    tensor_count = int(np.einsum("abd,ace,bcf,def->", weights, weights, weights, weights, optimize=True))
    assert tensor_count == data["labelled_atlases"] == 557779
    maps = []
    for p in permutations(range(4)):
        for s in (-1, 1):
            image = []
            for j in range(4):
                old_coordinates = [k for k in range(4) if k != p[j]]
                q = tuple(old_coordinates.index(p[k]) for k in range(4) if k != j)
                image.append((p[j], [fan_index[transform(f, q, s)] for f in fans]))
            maps.append(image)
    seen = set()
    obstruction_witnesses = []
    passed = set()
    for number, row in enumerate(data["orbits"]):
        assert row["index"] == number
        a = tuple(row["corners"])
        for i, j in combinations(range(4), 2):
            keep_i = [k for k, coordinate in enumerate(k for k in range(4) if k != i) if coordinate != j]
            keep_j = [k for k, coordinate in enumerate(k for k in range(4) if k != j) if coordinate != i]
            assert coordinate_subfan(fans[a[i]], keep_i) == coordinate_subfan(fans[a[j]], keep_j)
        orbit = {tuple(action[a[j]] for j, action in image) for image in maps}
        assert a == min(orbit) and len(orbit) == row["orbit_size"]
        assert not seen.intersection(orbit)
        seen.update(orbit)
        boundary = {v[:j] + (0,) + v[j:] for j in range(4) for v in fans[a[j]][0]}
        obstruction = row["normal_obstruction"]
        if obstruction is not None:
            j = obstruction["omitted_coordinate"]
            normal = tuple(obstruction["corner_facet_normal"])
            assert normal in facet_normals(fans[a[j]])
            witnesses = []
            for t in (-1, 0, 1):
                lift = normal[:j] + (t,) + normal[j:]
                violating = next((v for v in sorted(boundary) if sum(x*y for x, y in zip(lift, v)) > 1), None)
                assert violating is not None
                witnesses.append({"lift": lift, "violating_ray": violating})
            obstruction_witnesses.append({"atlas": number, "witnesses": witnesses})
        else:
            passed.add(a)
            for j in range(4):
                for normal in facet_normals(fans[a[j]]):
                    assert any(all(sum(x*y for x, y in zip(normal[:j] + (t,) + normal[j:], v)) <= 1
                                       for v in boundary) for t in (-1, 0, 1))
    assert len(seen) == tensor_count
    assert len(obstruction_witnesses) == data["excluded_by_normal_lift"] == 10314
    assert len(passed) == data["passing_normal_lift"] == 2105
    product_atlases = set()
    for row in products["classes"]:
        fan = decode(row)
        a = tuple(fan_index[coordinate_subfan(fan, [i for i in range(4) if i != j])] for j in range(4))
        product_atlases.add(min(tuple(action[a[j]] for j, action in image) for image in maps))
    recorded_products = {tuple(r["corners"]) for r in data["orbits"]
                         if r["normal_obstruction"] is None and r["block_sizes"] != [4]}
    assert product_atlases == recorded_products and len(product_atlases) == 88
    result = {
        "date": datetime.now().astimezone().isoformat(), "command": [sys.executable, *sys.argv],
        "python": platform.python_version(), "numpy": np.__version__, "input": str(args.input),
        "status": "verified-computationally", "labelled_rank_three_fans": len(fans),
        "tensor_count": tensor_count, "disjoint_orbits": len(data["orbits"]),
        "orbit_size_histogram": dict(sorted(Counter(r["orbit_size"] for r in data["orbits"]).items())),
        "excluded": len(obstruction_witnesses), "passing": len(passed),
        "known_product_atlases": len(product_atlases), "obstruction_witnesses": obstruction_witnesses,
    }
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "obstruction_witnesses"}, indent=2))


if __name__ == "__main__":
    main()
