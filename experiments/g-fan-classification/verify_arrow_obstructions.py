"""Check every saved arrow exclusion and all passing rows against corner data."""

import argparse
from datetime import datetime
from itertools import permutations
import json
from pathlib import Path
import platform
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("data/g-fan-classification/rank-four-arrow-obstructions.json"))
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    atlases = json.loads(Path(data["input_atlases"]).read_text())
    pairs3 = [(i, j) for i in range(3) for j in range(3) if i != j]
    pairs4 = list(map(tuple, data["pairs_zero_based"]))
    expected = {r["index"] for r in atlases["orbits"] if r["normal_obstruction"] is None}
    assert expected == {r["atlas"] for r in data["rows"]} and len(data["rows"]) == len(expected)
    degree_excluded = reachability_excluded = excluded = 0
    for row in data["rows"]:
        original = atlases["orbits"][row["atlas"]]
        assert row["corners"] == original["corners"] and row["block_sizes"] == original["block_sizes"]
        global_data = dict(zip(pairs4, row["global_data"]))
        for i, j in pairs4:
            corner_entries = []
            for omitted in set(range(4)) - {i, j}:
                coordinates = [k for k in range(4) if k != omitted]
                index = pairs3.index((coordinates.index(i), coordinates.index(j)))
                corner_entries.append(data["fan_numerical_data"][row["corners"][omitted]][index])
            assert all(d[:2] == global_data[i, j][:2] for d in corner_entries)
            assert (global_data[i, j][2] == "1") == all(d[2] == "1" for d in corner_entries)
        edges = {p for p, d in global_data.items() if d[2] == "1"}
        expected_degree = {(i, side) for i in range(4) for side, t in (("outgoing", 0), ("incoming", 1))
                           if sum(p[t] == i for p in edges) > 2}
        assert expected_degree == {(w["vertex"], w["side"]) for w in row["degree_obstruction"]}
        for witness in row["degree_obstruction"]:
            i = witness["vertex"]
            assert set(witness["neighbours"]) == set(range(4)) - {i}
            assert all(((i, j) if witness["side"] == "outgoing" else (j, i)) in edges for j in witness["neighbours"])
        missing = set()
        for i, j in pairs4:
            if global_data[i, j][:2] == "00":
                continue
            middle = sorted(set(range(4)) - {i, j})
            paths = [(i, *q, j) for length in range(3) for q in permutations(middle, length)]
            if not any(all((p[t], p[t+1]) in edges for t in range(len(p)-1)) for p in paths):
                missing.add((i, j))
        assert missing == set(map(tuple, row["reachability_obstruction"]))
        assert row["algebraic_obstruction"] == bool(expected_degree or missing)
        degree_excluded += bool(expected_degree)
        reachability_excluded += bool(missing)
        excluded += row["algebraic_obstruction"]
        if row["algebraic_obstruction"]:
            assert row["block_sizes"] == [4]
    assert degree_excluded == data["excluded_by_degree"] == 670
    assert reachability_excluded == data["excluded_by_reachability"] == 196
    assert excluded == data["excluded_connected"] == 848
    result = {"date": datetime.now().astimezone().isoformat(), "command": [sys.executable, *sys.argv],
              "python": platform.python_version(), "input": str(args.input), "status": "verified-computationally",
              "verified_rows": len(data["rows"]), "degree_exclusions": degree_excluded,
              "reachability_exclusions": reachability_excluded, "union_exclusions": excluded}
    args.out.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
