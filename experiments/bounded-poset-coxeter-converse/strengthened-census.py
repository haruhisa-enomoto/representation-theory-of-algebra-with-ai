#!/usr/bin/env python3
"""Exact terminal/pivot census, including every linear extension implicitly."""

from __future__ import annotations

import argparse
import json
import sys
import time
from functools import lru_cache
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.incidence_posets import (  # noqa: E402
    bounded_relations,
    coxeter_matrix,
    projective_terminal_support_gf2,
    relation_pairs,
    row_pivots,
)


def good_linear_extension(relation, matrix):
    """Return an extension making the row-support minima pairwise distinct.

    Construct the extension from left to right. When a vertex is selected, it
    becomes the row minimum in every still-unassigned row containing it. Thus
    exactly one such row must be hit at every step.
    """

    size = len(relation)
    row_support = tuple(
        sum(1 << column for column, value in enumerate(row) if value)
        for row in matrix
    )
    predecessor = tuple(
        sum(
            1 << lower
            for lower in range(size)
            if lower != vertex and relation[lower][vertex]
        )
        for vertex in range(size)
    )
    full = (1 << size) - 1

    @lru_cache(maxsize=None)
    def search(selected: int, assigned_rows: int):
        if selected == full:
            return ()
        for vertex in range(size):
            bit = 1 << vertex
            if selected & bit or predecessor[vertex] & ~selected:
                continue
            hit = sum(
                1 << row
                for row, support in enumerate(row_support)
                if not (assigned_rows >> row & 1) and support & bit
            )
            if hit.bit_count() != 1:
                continue
            suffix = search(selected | bit, assigned_rows | hit)
            if suffix is not None:
                return (vertex, *suffix)
        return None

    return search(0, 0)


def maximal_missing_failure_extension(relation, matrix, uncovered):
    """Return an extension violating the maximal-missing-label lemma, if any."""

    size = len(relation)
    row_support = tuple(
        sum(1 << column for column, value in enumerate(row) if value)
        for row in matrix
    )
    predecessor = tuple(
        sum(
            1 << lower
            for lower in range(size)
            if lower != vertex and relation[lower][vertex]
        )
        for vertex in range(size)
    )
    uncovered_mask = sum(1 << vertex for vertex in uncovered)
    full = (1 << size) - 1

    @lru_cache(maxsize=None)
    def search(selected: int, assigned_rows: int, last_uncovered_is_pivot: bool):
        if selected == full:
            return () if last_uncovered_is_pivot else None
        for vertex in range(size):
            bit = 1 << vertex
            if selected & bit or predecessor[vertex] & ~selected:
                continue
            hit = sum(
                1 << row
                for row, support in enumerate(row_support)
                if not (assigned_rows >> row & 1) and support & bit
            )
            new_last = (
                bool(hit) if uncovered_mask & bit else last_uncovered_is_pivot
            )
            suffix = search(selected | bit, assigned_rows | hit, new_last)
            if suffix is not None:
                return (vertex, *suffix)
        return None

    return search(0, 0, False)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--size", type=int, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    started = time.time()
    relations = bounded_relations(args.size)
    generated_seconds = time.time() - started
    counts = {
        "terminal_covered": 0,
        "terminal_uncovered": 0,
        "representative_coxeter_good": 0,
        "maximal_missing_failures": 0,
        "maximal_missing_failure_some_linear_extension": 0,
        "uncovered_with_some_coxeter_good_linear_extension": 0,
    }
    witnesses = []
    for identifier, relation in enumerate(relations, start=1):
        terminal = tuple(
            projective_terminal_support_gf2(relation, projective)[1]
            for projective in range(args.size)
        )
        terminal_union = set().union(*terminal)
        matrix = coxeter_matrix(relation)
        pivots = row_pivots(matrix)
        if len(set(pivots)) == args.size:
            counts["representative_coxeter_good"] += 1
        if len(terminal_union) == args.size:
            counts["terminal_covered"] += 1
            continue
        counts["terminal_uncovered"] += 1
        uncovered = set(range(args.size)) - terminal_union
        maximal_missing = max(uncovered)
        maximal_missing_failure = maximal_missing in pivots
        extension = good_linear_extension(relation, matrix)
        maximal_failure_extension = maximal_missing_failure_extension(
            relation, matrix, uncovered
        )
        if maximal_missing_failure:
            counts["maximal_missing_failures"] += 1
        if maximal_failure_extension is not None:
            counts["maximal_missing_failure_some_linear_extension"] += 1
        if extension is not None:
            counts["uncovered_with_some_coxeter_good_linear_extension"] += 1
        if (
            maximal_missing_failure
            or maximal_failure_extension is not None
            or extension is not None
        ):
            witnesses.append(
                {
                    "id": identifier,
                    "relations": relation_pairs(relation),
                    "pivots": tuple(value + 1 for value in pivots),
                    "terminal": tuple(
                        tuple(value + 1 for value in sorted(labels))
                        for labels in terminal
                    ),
                    "maximal_missing": maximal_missing + 1,
                    "good_linear_extension": (
                        tuple(value + 1 for value in extension)
                        if extension is not None
                        else None
                    ),
                    "maximal_missing_failure_extension": (
                        tuple(value + 1 for value in maximal_failure_extension)
                        if maximal_failure_extension is not None
                        else None
                    ),
                }
            )
    payload = {
        "schema": "bounded-poset-strengthened-coxeter-census-v1",
        "size": args.size,
        "field": "GF(2)",
        "module_side": "right",
        "bounded_posets_up_to_isomorphism": len(relations),
        "linear_extension_scope": "all, by exact support-minimum backtracking",
        "counts": counts,
        "witnesses": witnesses,
        "generated_seconds": generated_seconds,
        "elapsed_seconds": time.time() - started,
    }
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(payload, indent=2))
    if witnesses:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
