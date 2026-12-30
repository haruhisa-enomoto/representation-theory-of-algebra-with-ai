#!/usr/bin/env python3
"""Exact bounded-poset Coxeter/terminal census, with optional QPA audit."""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from pathlib import Path

import qpa

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.ar_map_qpa import AuslanderGorenstein, classify  # noqa: E402
from lib.incidence_posets import (  # noqa: E402
    bounded_relations,
    coxeter_matrix,
    projective_terminal_support_gf2,
    relation_pairs,
    row_pivots,
)


def qpa_classification(relation):
    size = len(relation)
    poset = qpa.Poset(
        list(range(1, size + 1)),
        [list(pair) for pair in relation_pairs(relation)],
    )
    return classify(
        qpa.poset_algebra(qpa.Field.prime(2), poset).algebra,
        2 * size + 2,
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--size", type=int, required=True)
    parser.add_argument("--qpa", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    started = time.time()
    relations = bounded_relations(args.size)
    generated_seconds = time.time() - started
    counts = Counter()
    good_records = []
    for identifier, relation in enumerate(relations, start=1):
        pivots = row_pivots(coxeter_matrix(relation))
        if len(set(pivots)) != args.size:
            counts["coxeter_bad"] += 1
            continue
        counts["coxeter_good"] += 1
        terminal = tuple(
            sorted(projective_terminal_support_gf2(relation, projective)[1])
            for projective in range(args.size)
        )
        terminal_union = set().union(*(set(labels) for labels in terminal))
        pointwise = all(pivots[row] in terminal[row] for row in range(args.size))
        covered = len(terminal_union) == args.size
        if pointwise:
            counts["pointwise_terminal"] += 1
        if covered:
            counts["terminal_covered"] += 1
        qpa_result = None
        if args.qpa:
            result = qpa_classification(relation)
            qpa_result = {"name": result.name, "detail": result.detail}
            counts[f"qpa_{result.name.lower()}"] += 1
            if not isinstance(result, AuslanderGorenstein):
                raise RuntimeError(
                    f"candidate {identifier} is not Auslander--Gorenstein: {result}"
                )
        good_records.append(
            {
                "id": identifier,
                "relations": relation_pairs(relation),
                "pivots": tuple(value + 1 for value in pivots),
                "terminal": tuple(
                    tuple(value + 1 for value in labels) for labels in terminal
                ),
                "pointwise_terminal": pointwise,
                "terminal_covered": covered,
                "qpa": qpa_result,
            }
        )
    elapsed = time.time() - started
    summary = {
        "schema": "bounded-poset-coxeter-census-v1",
        "size": args.size,
        "field": "GF(2)",
        "module_side": "right",
        "bounded_posets": len(relations),
        "counts": dict(counts),
        "generated_seconds": generated_seconds,
        "elapsed_seconds": elapsed,
        "qpa_enabled": args.qpa,
        "good_records": good_records,
    }
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({key: value for key, value in summary.items() if key != "good_records"}, indent=2))


if __name__ == "__main__":
    main()
