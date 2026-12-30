#!/usr/bin/env python3
"""Exact GF(2) all-relation sweep for three vertices with <= 2 parallel arrows."""

from __future__ import annotations

import argparse
import importlib.util
import itertools
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location(
    "all_relations_n4", SCRIPT_DIR / "all-relations-n4-sweep.py"
)
assert _spec is not None and _spec.loader is not None
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-parallel", type=int, default=2)
    parser.add_argument("--dimension-cap", type=int, default=18)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()
    pairs = [(0, 1), (0, 2), (1, 2)]
    counts: dict[str, int] = {}
    tested = 0
    records = []
    for multiplicities in itertools.product(range(args.max_parallel + 1), repeat=len(pairs)):
        arrows = tuple(pair for pair, multiplicity in zip(pairs, multiplicities, strict=True) for _ in range(multiplicity))
        if not base.base.connected(3, arrows):
            continue
        path_words = base.base.paths(3, arrows)
        for basis in base.all_subspaces(len(path_words)):
            if not base.stable_ideal_basis(arrows, path_words, basis):
                continue
            tested += 1
            if args.verbose:
                print(
                    f"TEST {tested} multiplicities={multiplicities} basis={basis}",
                    flush=True,
                )
            try:
                status, detail = base.base.classify(
                    base.build(3, arrows, path_words, basis), args.dimension_cap
                )
            except Exception as error:
                status, detail = "ERROR", f"{type(error).__name__}: {error}"
            counts[status] = counts.get(status, 0) + 1
            records.append(
                {
                    "multiplicities": multiplicities,
                    "arrows": arrows,
                    "path_words": path_words,
                    "relation_rref_bitrows": basis,
                    "status": status,
                    "detail": detail,
                }
            )
            if status in {"COUNTEREXAMPLE", "UNENUMERATED", "ERROR"}:
                print(
                    f"{status} multiplicities={multiplicities} arrows={arrows} "
                    f"paths={path_words} basis={basis} {detail}",
                    flush=True,
                )
    print(f"TOTAL {tested} COUNTS {counts}", flush=True)
    if args.output is not None:
        payload = {
            "schema_version": 1,
            "scope": "three forward vertices, bounded parallel arrows, every admissible ideal",
            "max_parallel": args.max_parallel,
            "engine": "qpa-rust Python binding",
            "engine_commit": base.qpa.PORT_GIT_COMMIT,
            "field": "GF(2)",
            "module_side": "right",
            "dimension_cap": args.dimension_cap,
            "command": sys.argv,
            "counts": counts,
            "records": records,
        }
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        print(f"WROTE {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
