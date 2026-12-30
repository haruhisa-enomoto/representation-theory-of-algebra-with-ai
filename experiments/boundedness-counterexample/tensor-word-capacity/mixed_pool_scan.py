#!/usr/bin/env python3
"""Exact mixed tensor-square scan across durable GF(2) relation pools."""

from __future__ import annotations

import concurrent.futures
import argparse
import itertools
import json
import subprocess
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_SOLVER = ROOT / ".research-scratch/boundedness-counterexample/tensor-word-capacity/MoMC"


def normalized_pool(name, rank, letters, positive, strong, modules, source):
    dimensions = [None] * letters
    for module in modules:
        dimensions[module["position"]] = tuple(module["dimension_vector"])
    if any(dimension is None for dimension in dimensions):
        raise ValueError(f"{name}: missing module dimension")
    return {
        "name": name,
        "rank": rank,
        "letters": letters,
        "positive": {tuple(edge) for edge in positive},
        "strong": {tuple(edge) for edge in strong},
        "dimensions": dimensions,
        "source": source,
    }


def load_pools():
    pools = []
    hereditary = {}
    for path in (
        ROOT / "data/boundedness-counterexample/hereditary-rank3-tensor-gf2-d4.json",
        ROOT
        / "data/boundedness-counterexample/hereditary-rank3-tensor-gf2-selected-d5.json",
    ):
        for row in json.loads(path.read_text()):
            profile = tuple(row["arrow_multiplicities_12_13_23"])
            hereditary[profile] = normalized_pool(
                "H" + "".join(map(str, profile)) + f"-d{row['module_dimension_bound']}",
                row["rank"],
                row["elementary_types"],
                row["positive_edges"],
                row["strong_edges_list"],
                row["elementary_modules"],
                str(path.relative_to(ROOT)),
            )
    pools.extend(hereditary.values())
    for stem in ("k566", "k3444", "k3434", "k565666"):
        path = ROOT / f"data/boundedness-counterexample/nakayama-tensor-{stem}-gf2.json"
        row = json.loads(path.read_text())
        pools.append(
            normalized_pool(
                f"N-{stem}",
                row["rank"],
                row["certified_elementary_types"],
                row["positive_edges"],
                row["strong_edges_list"],
                row["modules"],
                str(path.relative_to(ROOT)),
            )
        )
    path = (
        ROOT
        / "data/boundedness-counterexample/exact-tensor-square-coil-4-5-relations-gf2.json"
    )
    row = json.loads(path.read_text())
    pools.append(
        normalized_pool(
            "coil45",
            row["target_rank"],
            row["certified_elementary_types"],
            row["positive_edges"],
            row["strong_edges_list"],
            row["modules"],
            str(path.relative_to(ROOT)),
        )
    )
    return pools


def load_extra_pool(specification):
    try:
        name, path_text = specification.split(":", 1)
    except ValueError as error:
        raise ValueError("extra pool must have the form NAME:PATH") from error
    path = Path(path_text)
    if not path.is_absolute():
        path = ROOT / path
    row = json.loads(path.read_text())
    return normalized_pool(
        name,
        row["rank"],
        row["certified_elementary_types"],
        row["positive_edges"],
        row["strong_edges_list"],
        row["modules"],
        str(path.relative_to(ROOT)),
    )


def tensor_dimension(left, right):
    return tuple(a * b for a in left for b in right)


def direction_vanishes(left, right, first, second):
    a, b = left
    c, d = right
    return (
        (a, c) in first["strong"]
        or (b, d) in second["strong"]
        or (
            (a, c) in first["positive"]
            and (b, d) in second["positive"]
        )
    )


def build_graph(first, second, separated):
    words = list(itertools.product(range(first["letters"]), range(second["letters"])))
    dimensions = [
        tensor_dimension(first["dimensions"][a], second["dimensions"][b])
        for a, b in words
    ]
    edges = []
    for left_index, left in enumerate(words):
        for right_index in range(left_index + 1, len(words)):
            right = words[right_index]
            if not (
                direction_vanishes(left, right, first, second)
                and direction_vanishes(right, left, first, second)
            ):
                continue
            if separated:
                a, b = left
                c, d = right
                known_distinct = (
                    dimensions[left_index] != dimensions[right_index]
                    or (a, c) in first["strong"]
                    or (c, a) in first["strong"]
                    or (b, d) in second["strong"]
                    or (d, b) in second["strong"]
                )
                if not known_distinct:
                    continue
            edges.append((left_index + 1, right_index + 1))
    return words, edges


def solve_graph(words, edges, timeout, solver):
    with tempfile.NamedTemporaryFile(mode="w", suffix=".clq", delete=False) as stream:
        path = Path(stream.name)
        stream.write(f"p edge {len(words)} {len(edges)}\n")
        for left, right in edges:
            stream.write(f"e {left} {right}\n")
    try:
        completed = subprocess.run(
            ["nice", "-n", "15", str(solver), str(path)],
            text=True,
            capture_output=True,
            timeout=timeout,
            check=True,
        )
        maximum = None
        clique = None
        for line in completed.stdout.splitlines():
            if line.startswith("M "):
                clique = [int(entry) - 1 for entry in line.split()[1:]]
            if line.startswith("s Instance"):
                fields = line.split()
                maximum = int(fields[fields.index("Max_CLQ") + 1])
        if maximum is None or clique is None or len(clique) != maximum:
            raise ValueError("could not parse exact solver output")
        return {"status": "exact", "maximum": maximum, "clique": clique}
    except subprocess.TimeoutExpired:
        return {"status": "timeout"}
    finally:
        path.unlink(missing_ok=True)


def scan_pair(arguments):
    first, second, timeout, solver = arguments
    started = time.perf_counter()
    row = {
        "first": first["name"],
        "second": second["name"],
        "rank_product": first["rank"] * second["rank"],
        "vertices": first["letters"] * second["letters"],
    }
    for label, separated in (("unrestricted", False), ("separated", True)):
        words, edges = build_graph(first, second, separated)
        result = solve_graph(words, edges, timeout, solver)
        result["edges"] = len(edges)
        if result["status"] == "exact" and result["maximum"] > row["rank_product"]:
            result["clique_words"] = [
                [words[index][0], words[index][1]] for index in result.pop("clique")
            ]
        else:
            result.pop("clique", None)
        row[label] = result
        if label == "unrestricted" and (
            result["status"] == "exact"
            and result["maximum"] <= row["rank_product"]
        ):
            row["separated"] = {
                "status": "implied",
                "maximum_upper_bound": result["maximum"],
            }
            break
    row["seconds"] = round(time.perf_counter() - started, 3)
    return row


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solver", type=Path, default=DEFAULT_SOLVER)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--timeout", type=int, default=180)
    parser.add_argument("--field", default="GF(2)")
    parser.add_argument(
        "--extra-pool",
        action="append",
        default=[],
        metavar="NAME:PATH",
        help="append a pool using the standard relation-table JSON schema",
    )
    parser.add_argument(
        "--only-extra-pairs",
        action="store_true",
        help="scan only pairs containing at least one --extra-pool",
    )
    parser.add_argument(
        "--require-all-extra",
        action="store_true",
        help="with --only-extra-pairs, retain only pairs containing every extra pool",
    )
    args = parser.parse_args()
    if not args.solver.is_file():
        raise FileNotFoundError(args.solver)
    if args.workers <= 0 or args.timeout <= 0:
        parser.error("--workers and --timeout must be positive")
    pools = load_pools()
    extra_pools = [
        load_extra_pool(specification) for specification in args.extra_pool
    ]
    pools.extend(extra_pools)
    pairs = list(itertools.combinations(pools, 2))
    if args.only_extra_pairs:
        if not extra_pools:
            parser.error("--only-extra-pairs requires --extra-pool")
        extra_ids = {id(pool) for pool in extra_pools}
        pairs = [
            pair for pair in pairs if id(pair[0]) in extra_ids or id(pair[1]) in extra_ids
        ]
        if args.require_all_extra:
            pairs = [
                pair
                for pair in pairs
                if extra_ids.issubset({id(pair[0]), id(pair[1])})
            ]
    elif args.require_all_extra:
        parser.error("--require-all-extra requires --only-extra-pairs")
    print(f"{len(pools)} pools, {len(pairs)} mixed products", flush=True)
    rows = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = [
            executor.submit(scan_pair, (left, right, args.timeout, args.solver))
            for left, right in pairs
        ]
        for future in concurrent.futures.as_completed(futures):
            row = future.result()
            rows.append(row)
            flag = " CANDIDATE" if (
                row.get("separated", {}).get("maximum", 0) > row["rank_product"]
            ) else ""
            print(
                f"{row['first']} x {row['second']}: rank {row['rank_product']} "
                f"unrestricted {row['unrestricted'].get('maximum', row['unrestricted']['status'])} "
                f"separated {row['separated'].get('maximum', row['separated'].get('maximum_upper_bound', row['separated']['status']))}"
                f"{flag} [{row['seconds']}s]",
                flush=True,
            )
    rows.sort(key=lambda row: (row["first"], row["second"]))
    output = {
        "field": args.field,
        "module_side": "right",
        "pools": [
            {
                key: pool[key]
                for key in ("name", "rank", "letters", "source")
            }
            for pool in pools
        ],
        "rows": rows,
    }
    args.output.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")
    candidates = [
        row
        for row in rows
        if row.get("separated", {}).get("maximum", 0) > row["rank_product"]
    ]
    print(f"finished; {len(candidates)} separated oversized rows", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
