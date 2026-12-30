#!/usr/bin/env python3
"""Exact rank-at-most-four triples containing a supplied new relation pool."""

from __future__ import annotations

import argparse
import concurrent.futures
import itertools
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EXPERIMENTS = ROOT / "experiments/boundedness-counterexample/tensor-word-capacity"
sys.path.insert(0, str(EXPERIMENTS))
from mixed_pool_scan import load_extra_pool, load_pools  # noqa: E402
from mixed_rank4_containing_triple_scan import scan  # noqa: E402

DEFAULT_SOLVER = ROOT / ".research-scratch/boundedness-counterexample/tensor-word-capacity/MoMC"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solver", type=Path, default=DEFAULT_SOLVER)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--timeout", type=int, default=120)
    parser.add_argument("--field", default="GF(2)")
    parser.add_argument(
        "--extra-pool",
        action="append",
        required=True,
        metavar="NAME:PATH",
    )
    parser.add_argument(
        "--require-all-extra",
        action="store_true",
        help="retain only triples containing every supplied extra pool",
    )
    args = parser.parse_args()
    if not args.solver.is_file():
        raise FileNotFoundError(args.solver)
    if args.workers <= 0 or args.timeout <= 0:
        parser.error("--workers and --timeout must be positive")

    base_pools = [pool for pool in load_pools() if pool["rank"] <= 4]
    extra_pools = [load_extra_pool(specification) for specification in args.extra_pool]
    if any(pool["rank"] > 4 for pool in extra_pools):
        parser.error("every extra pool must have rank at most four")
    pools = base_pools + extra_pools
    extra_ids = {id(pool) for pool in extra_pools}
    triples = []
    for triple in itertools.combinations(pools, 3):
        triple_ids = {id(pool) for pool in triple}
        if args.require_all_extra:
            keep = extra_ids.issubset(triple_ids)
        else:
            keep = bool(extra_ids & triple_ids)
        if keep:
            triples.append(triple)
    print(f"{len(triples)} triples containing a new pool", flush=True)

    rows = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = [
            executor.submit(scan, (triple, args.timeout, args.solver))
            for triple in triples
        ]
        for future in concurrent.futures.as_completed(futures):
            row = future.result()
            rows.append(row)
            unrestricted = row["unrestricted"]
            separated = row["separated"]
            flag = (
                " CANDIDATE"
                if separated.get("maximum", 0) > row["rank_product"]
                else ""
            )
            print(
                f"{' x '.join(row['pools'])}: {row['vertices']}v "
                f"rank {row['rank_product']} unrestricted "
                f"{unrestricted.get('maximum', unrestricted['status'])} separated "
                f"{separated.get('maximum', separated.get('maximum_upper_bound', separated['status']))}"
                f"{flag} [{row['seconds']}s]",
                flush=True,
            )

    rows.sort(key=lambda row: row["pools"])
    result = {
        "field": args.field,
        "module_side": "right",
        "base_pool_count": len(base_pools),
        "extra_pools": [pool["name"] for pool in extra_pools],
        "rows": rows,
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    candidates = [
        row
        for row in rows
        if row["separated"].get("maximum", 0) > row["rank_product"]
    ]
    timeouts = [row for row in rows if row["unrestricted"]["status"] == "timeout"]
    print(
        f"finished; {len(candidates)} separated candidates; {len(timeouts)} timeouts",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
