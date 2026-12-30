#!/usr/bin/env python3
"""Recheck stored Coxeter-good survivors over another prime field in QPA."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

import qpa

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.ar_map_qpa import AuslanderGorenstein, classify  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, required=True)
    parser.add_argument("--sizes", type=int, nargs="+", default=[10, 11])
    args = parser.parse_args()
    counts = Counter()
    for size in args.sizes:
        source = REPOSITORY_ROOT / (
            "data/bounded-poset-coxeter-converse/"
            f"bounded-posets-size-{size}-gf2.json"
        )
        records = json.loads(source.read_text())["good_records"]
        for record in records:
            poset = qpa.Poset(
                list(range(1, size + 1)),
                [list(pair) for pair in record["relations"]],
            )
            result = classify(
                qpa.poset_algebra(qpa.Field.prime(args.prime), poset).algebra,
                2 * size + 2,
            )
            counts[(size, result.name)] += 1
            if not isinstance(result, AuslanderGorenstein):
                print(
                    json.dumps(
                        {
                            "size": size,
                            "id": record["id"],
                            "prime": args.prime,
                            "classification": result.name,
                            "detail": result.detail,
                            "relations": record["relations"],
                        },
                        indent=2,
                    )
                )
                raise SystemExit(1)
    print(
        json.dumps(
            {
                "prime": args.prime,
                "counts": {
                    f"size-{size}:{name}": count
                    for (size, name), count in sorted(counts.items())
                },
                "verified": True,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
