"""Recover global arrow indicators and exclude degree or reachability failures.

The mathematical input is the cyclic-bimodule minimum formula, not an
assumption that arrow data restrict unchanged to idempotent corners.
"""

import argparse
from collections import Counter
from datetime import datetime
from itertools import permutations
import json
from pathlib import Path
import platform
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from lib.g_fan_source import PAIRS, labelled_data_from_fans, read_numerical_table, transform_numerical_data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path("references/items/arxiv/2508.18678v1/source"))
    parser.add_argument("--atlases", type=Path, default=Path("data/g-fan-classification/rank-four-corner-atlases.json"))
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    atlas_data = json.loads(args.atlases.read_text())
    products = json.loads(Path(atlas_data["input_rank_three"]).read_text())
    table = read_numerical_table(args.source)
    byfan = labelled_data_from_fans(products["rank_three_fans"], table)
    assert len(byfan) == 486
    # Match the independent 7^6 numerical reconstruction, including exclusions.
    census = json.loads(Path("data/g-fan-classification/rank-three-data.json").read_text())
    expected = {transform_numerical_data(tuple(r["data"]), p, s)
                for r in census["candidates"] if not r["excluded_by_gen_x"]
                for p in permutations(range(3)) for s in (-1, 1)}
    assert set(byfan.values()) == expected
    fans = [(tuple(map(tuple, r["rays"])), tuple(map(tuple, r["maximal_cones"]))) for r in atlas_data["fans"]]
    data3 = [byfan[f] for f in fans]
    pairs4 = tuple((i, j) for i in range(4) for j in range(4) if i != j)
    rows = []
    for row in atlas_data["orbits"]:
        if row["normal_obstruction"] is not None:
            continue
        corners = []
        for omitted, index in enumerate(row["corners"]):
            coordinates = [i for i in range(4) if i != omitted]
            corners.append({(coordinates[i], coordinates[j]): d for (i, j), d in zip(PAIRS, data3[index])})
        global_data = {}
        for i, j in pairs4:
            codes = [corners[k][i, j] for k in range(4) if k not in (i, j)]
            assert codes[0][:2] == codes[1][:2]
            global_data[i, j] = codes[0][:2] + str(min(int(d[2]) for d in codes))
        outgoing = [sum(int(global_data[i, j][2]) for j in range(4) if j != i) for i in range(4)]
        incoming = [sum(int(global_data[j, i][2]) for j in range(4) if j != i) for i in range(4)]
        witnesses = []
        for side, degrees in (("outgoing", outgoing), ("incoming", incoming)):
            for i, degree in enumerate(degrees):
                if degree > 2:
                    witnesses.append({"vertex": i, "side": side, "neighbours": [j for j in range(4) if j != i]})
        reachable = {(i, i) for i in range(4)} | {p for p, d in global_data.items() if d[2] == "1"}
        for k in range(4):
            reachable |= {(i, j) for i in range(4) for j in range(4) if (i, k) in reachable and (k, j) in reachable}
        unreachable = [p for p in pairs4 if global_data[p][:2] != "00" and p not in reachable]
        rows.append({"atlas": row["index"], "corners": row["corners"], "block_sizes": row["block_sizes"],
                     "global_data": [global_data[p] for p in pairs4], "outgoing": outgoing, "incoming": incoming,
                     "degree_obstruction": witnesses, "reachability_obstruction": unreachable,
                     "algebraic_obstruction": bool(witnesses or unreachable),
                     "full_support_candidates": row["full_support_candidates"]})
    result = {
        "date": datetime.now().astimezone().isoformat(), "command": [sys.executable, *sys.argv],
        "python": platform.python_version(), "source": "arXiv:2508.18678v1",
        "input_atlases": str(args.atlases), "status": "verified-computationally",
        "scope": "Exact source fan/numerical-data bijection and global-arrow degree/reachability tests on all 2105 normal-lift-passing corner collections",
        "pairs_zero_based": pairs4, "labelled_rank_three_bijection": len(byfan), "fan_numerical_data": data3,
        "excluded_by_degree": sum(bool(r["degree_obstruction"]) for r in rows),
        "excluded_by_reachability": sum(bool(r["reachability_obstruction"]) for r in rows),
        "excluded_connected": sum(r["algebraic_obstruction"] for r in rows if r["block_sizes"] == [4]),
        "passing_connected": sum(not r["algebraic_obstruction"] for r in rows if r["block_sizes"] == [4]),
        "passing_products": sum(not r["algebraic_obstruction"] for r in rows if r["block_sizes"] != [4]),
        "max_degree_histogram": dict(sorted(Counter(max(r["outgoing"]+r["incoming"]) for r in rows).items())),
        "rows": rows,
    }
    assert result["excluded_connected"] == 848 and result["passing_connected"] == 1169 and result["passing_products"] == 88
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ("rows", "fan_numerical_data")}, indent=2))


if __name__ == "__main__":
    main()
