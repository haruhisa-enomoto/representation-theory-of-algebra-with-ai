#!/usr/bin/env python3
"""Exact mixed triples involving rank four among all rank-at-most-four pools."""

from __future__ import annotations

import concurrent.futures
import argparse
import itertools
import json
import math
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EXPERIMENTS = ROOT / "experiments/boundedness-counterexample/tensor-word-capacity"
sys.path.insert(0, str(EXPERIMENTS))
from mixed_pool_scan import load_pools, solve_graph  # noqa: E402
from mixed_rank3_triple_scan import build_graph  # noqa: E402

DEFAULT_SOLVER = ROOT / ".research-scratch/boundedness-counterexample/tensor-word-capacity/MoMC"


def scan(arguments):
    pools, timeout, solver = arguments
    started = time.perf_counter()
    target = math.prod(pool["rank"] for pool in pools)
    words, edges = build_graph(pools, False)
    result = solve_graph(words, edges, timeout, solver)
    result["edges"] = len(edges)
    row = {
        "pools": [pool["name"] for pool in pools],
        "vertices": len(words),
        "rank_product": target,
        "unrestricted": result,
    }
    if result["status"] == "exact" and result["maximum"] > target:
        separated_words, separated_edges = build_graph(pools, True)
        separated = solve_graph(separated_words, separated_edges, timeout, solver)
        separated["edges"] = len(separated_edges)
        if separated["status"] == "exact" and separated["maximum"] > target:
            separated["clique_words"] = [
                list(separated_words[index]) for index in separated["clique"]
            ]
        separated.pop("clique", None)
        row["separated"] = separated
    else:
        result.pop("clique", None)
        row["separated"] = {
            "status": "implied",
            "maximum_upper_bound": result.get("maximum"),
        }
    row["seconds"] = round(time.perf_counter() - started, 3)
    return row


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solver", type=Path, default=DEFAULT_SOLVER)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--timeout", type=int, default=60)
    args = parser.parse_args()
    if not args.solver.is_file():
        raise FileNotFoundError(args.solver)
    if args.workers <= 0 or args.timeout <= 0:
        parser.error("--workers and --timeout must be positive")
    pools = load_pools()
    triples = [
        triple
        for triple in itertools.combinations(pools, 3)
        if all(pool["rank"] <= 4 for pool in triple)
        and not all(pool["rank"] == 3 for pool in triple)
    ]
    print(f"{len(triples)} rank-four-containing triples", flush=True)
    rows = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = [
            executor.submit(scan, (triple, args.timeout, args.solver))
            for triple in triples
        ]
        for future in concurrent.futures.as_completed(futures):
            row = future.result()
            rows.append(row)
            u = row["unrestricted"]
            s = row["separated"]
            flag = " CANDIDATE" if s.get("maximum", 0) > row["rank_product"] else ""
            print(
                f"{' x '.join(row['pools'])}: {row['vertices']}v rank {row['rank_product']} "
                f"unrestricted {u.get('maximum', u['status'])} "
                f"separated {s.get('maximum', s.get('maximum_upper_bound', s['status']))}"
                f"{flag} [{row['seconds']}s]",
                flush=True,
            )
    rows.sort(key=lambda row: row["pools"])
    args.output.write_text(
        json.dumps(
            {"field": "GF(2)", "module_side": "right", "rows": rows},
            indent=2,
            sort_keys=True,
        )
        + "\n"
    )
    candidates = [
        row
        for row in rows
        if row["separated"].get("maximum", 0) > row["rank_product"]
    ]
    print(f"finished; {len(candidates)} separated candidates", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
