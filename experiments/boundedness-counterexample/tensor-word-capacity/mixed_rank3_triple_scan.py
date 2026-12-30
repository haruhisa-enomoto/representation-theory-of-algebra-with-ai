#!/usr/bin/env python3
"""Search the 84 mixed triples of the nine recorded rank-three pools."""

from __future__ import annotations

import concurrent.futures
import argparse
import itertools
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(
    0,
    str(
        ROOT
        / "experiments/boundedness-counterexample/tensor-word-capacity"
    ),
)

from mixed_pool_scan import load_pools, solve_graph  # noqa: E402

DEFAULT_SOLVER = (
    ROOT
    / ".research-scratch/boundedness-counterexample/tensor-word-capacity/MoMC"
)


def tensor_dimension(factors):
    result = (1,)
    for factor in factors:
        result = tuple(old * new for old in result for new in factor)
    return result


def direction_vanishes(left, right, pools):
    pairs = list(zip(left, right))
    return any(
        pair in pool["strong"] for pair, pool in zip(pairs, pools)
    ) or all(pair in pool["positive"] for pair, pool in zip(pairs, pools))


def build_graph(pools, separated):
    words = list(
        itertools.product(*(range(pool["letters"]) for pool in pools))
    )
    dimensions = [
        tensor_dimension(
            [pool["dimensions"][letter] for pool, letter in zip(pools, word)]
        )
        for word in words
    ]
    edges = []
    for left_index, left in enumerate(words):
        for right_index in range(left_index + 1, len(words)):
            right = words[right_index]
            if not (
                direction_vanishes(left, right, pools)
                and direction_vanishes(right, left, pools)
            ):
                continue
            if separated and dimensions[left_index] == dimensions[right_index]:
                if not any(
                    (a, b) in pool["strong"] or (b, a) in pool["strong"]
                    for a, b, pool in zip(left, right, pools)
                ):
                    continue
            edges.append((left_index + 1, right_index + 1))
    return words, edges


def scan_triple(arguments):
    pools, timeout, solver = arguments
    started = time.perf_counter()
    words, edges = build_graph(pools, False)
    result = solve_graph(words, edges, timeout, solver)
    result["edges"] = len(edges)
    row = {
        "pools": [pool["name"] for pool in pools],
        "vertices": len(words),
        "rank_product": 27,
        "unrestricted": result,
    }
    if result["status"] == "exact" and result["maximum"] > 27:
        separated_words, separated_edges = build_graph(pools, True)
        separated = solve_graph(
            separated_words, separated_edges, timeout, solver
        )
        separated["edges"] = len(separated_edges)
        if separated["status"] == "exact" and separated["maximum"] > 27:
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
    parser.add_argument("--timeout", type=int, default=240)
    args = parser.parse_args()
    if not args.solver.is_file():
        raise FileNotFoundError(args.solver)
    if args.workers <= 0 or args.timeout <= 0:
        parser.error("--workers and --timeout must be positive")
    pools = [pool for pool in load_pools() if pool["rank"] == 3]
    triples = list(itertools.combinations(pools, 3))
    print(f"{len(pools)} rank-three pools, {len(triples)} triples", flush=True)
    rows = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = [
            executor.submit(scan_triple, (triple, args.timeout, args.solver))
            for triple in triples
        ]
        for future in concurrent.futures.as_completed(futures):
            row = future.result()
            rows.append(row)
            unrestricted = row["unrestricted"]
            separated = row["separated"]
            flag = " CANDIDATE" if separated.get("maximum", 0) > 27 else ""
            print(
                f"{' x '.join(row['pools'])}: {row['vertices']}v "
                f"unrestricted {unrestricted.get('maximum', unrestricted['status'])} "
                f"separated {separated.get('maximum', separated.get('maximum_upper_bound', separated['status']))}"
                f"{flag} [{row['seconds']}s]",
                flush=True,
            )
    rows.sort(key=lambda row: row["pools"])
    output = {
        "field": "GF(2)",
        "module_side": "right",
        "pools": [pool["name"] for pool in pools],
        "rows": rows,
    }
    args.output.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")
    candidates = [
        row for row in rows if row["separated"].get("maximum", 0) > 27
    ]
    print(f"finished; {len(candidates)} separated candidates", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
