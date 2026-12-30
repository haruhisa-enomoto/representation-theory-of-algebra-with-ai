#!/usr/bin/env python3
"""Exact GF(2) sweep of all admissible ideals on simple forward n <= 4 quivers.

For each connected forward-arrow quiver, enumerate every subspace of the span
of paths of length at least two, retain precisely the subspaces stable under
left and right arrow multiplication, and test the resulting quotient with the
purity gate.  Thus this covers all admissible ideals for the displayed quiver,
not only monomial or principal-binomial ideals.  Isomorphic presentations are
not removed.
"""

from __future__ import annotations

import argparse
import importlib.util
import itertools
import json
import sys
from pathlib import Path

import qpa

SCRIPT_DIR = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location(
    "monomial_n4_sweep", SCRIPT_DIR / "monomial-n4-sweep.py"
)
assert _spec is not None and _spec.loader is not None
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)


def all_subspaces(dimension: int):
    """Yield unique RREF bases of all subspaces of GF(2)^dimension."""
    yield []
    columns = range(dimension)
    for rank in range(1, dimension + 1):
        for pivots in itertools.combinations(columns, rank):
            free_positions = [
                (row, column)
                for row, pivot in enumerate(pivots)
                for column in columns
                if column > pivot and column not in pivots
            ]
            for mask in range(1 << len(free_positions)):
                rows = [1 << pivot for pivot in pivots]
                for index, (row, column) in enumerate(free_positions):
                    if mask & (1 << index):
                        rows[row] |= 1 << column
                yield rows


def reduce(vector: int, basis: list[int]) -> int:
    answer = vector
    for row in basis:
        pivot = (row & -row).bit_length() - 1
        if answer & (1 << pivot):
            answer ^= row
    return answer


def stable_ideal_basis(
    arrows: tuple[tuple[int, int], ...],
    path_words: list[tuple[int, ...]],
    basis: list[int],
) -> bool:
    path_index = {path: index for index, path in enumerate(path_words)}
    endpoint_groups: dict[tuple[int, int], list[int]] = {}
    for index, path in enumerate(path_words):
        endpoints = (arrows[path[0]][0], arrows[path[-1]][1])
        endpoint_groups.setdefault(endpoints, []).append(index)
    for row in basis:
        support = [index for index in range(len(path_words)) if row & (1 << index)]
        # Stability under primitive idempotents forces uniform components to
        # remain in the subspace.
        for group in endpoint_groups.values():
            projection = sum(1 << index for index in group if index in support)
            if reduce(projection, basis):
                return False
        for arrow_index, (source, target) in enumerate(arrows):
            left = 0
            right = 0
            for index in support:
                path = path_words[index]
                if target == arrows[path[0]][0]:
                    left ^= 1 << path_index[(arrow_index,) + path]
                if arrows[path[-1]][1] == source:
                    right ^= 1 << path_index[path + (arrow_index,)]
            if reduce(left, basis) or reduce(right, basis):
                return False
    return True


def build(
    n: int,
    arrows: tuple[tuple[int, int], ...],
    path_words: list[tuple[int, ...]],
    basis: list[int],
):
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(
            [f"v{i}" for i in range(n)],
            [
                (f"v{source}", f"v{target}", f"a{index}")
                for index, (source, target) in enumerate(arrows)
            ],
        ),
    )

    def word(indices: tuple[int, ...]):
        value = parent.generator(f"a{indices[0]}")
        for index in indices[1:]:
            value = value * parent.generator(f"a{index}")
        return value

    if not basis:
        return parent
    relations = []
    for row in basis:
        terms = [word(path_words[index]) for index in range(len(path_words)) if row & (1 << index)]
        relation = terms[0]
        for term in terms[1:]:
            relation = relation + term
        relations.append(relation)
    return parent.quotient(relations)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vertices", type=int, default=4)
    parser.add_argument("--dimension-cap", type=int, default=18)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    n = args.vertices
    possible_arrows = tuple((source, target) for source in range(n) for target in range(source + 1, n))
    counts: dict[str, int] = {}
    tested = 0
    relation_subspaces = 0
    records = []
    for arrow_mask in range(1 << len(possible_arrows)):
        arrows = tuple(
            arrow for index, arrow in enumerate(possible_arrows) if arrow_mask & (1 << index)
        )
        if not base.connected(n, arrows):
            continue
        path_words = base.paths(n, arrows)
        for basis in all_subspaces(len(path_words)):
            if not stable_ideal_basis(arrows, path_words, basis):
                continue
            relation_subspaces += 1
            tested += 1
            try:
                status, detail = base.classify(
                    build(n, arrows, path_words, basis), args.dimension_cap
                )
            except Exception as error:
                status, detail = "ERROR", f"{type(error).__name__}: {error}"
            counts[status] = counts.get(status, 0) + 1
            records.append(
                {
                    "arrows": arrows,
                    "path_words": path_words,
                    "relation_rref_bitrows": basis,
                    "status": status,
                    "detail": detail,
                }
            )
            if status in {"COUNTEREXAMPLE", "UNENUMERATED", "ERROR"}:
                print(
                    f"{status} arrows={arrows} paths={path_words} basis={basis} {detail}",
                    flush=True,
                )
    print(
        f"TOTAL {tested} STABLE_RELATION_SUBSPACES {relation_subspaces} COUNTS {counts}",
        flush=True,
    )
    if args.output is not None:
        payload = {
            "schema_version": 1,
            "scope": "connected simple forward quivers and every admissible ideal",
            "vertices": n,
            "engine": "qpa-rust Python binding",
            "engine_commit": qpa.PORT_GIT_COMMIT,
            "field": "GF(2)",
            "module_side": "right",
            "dimension_cap": args.dimension_cap,
            "command": sys.argv,
            "stable_relation_subspaces": relation_subspaces,
            "counts": counts,
            "records": records,
        }
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        print(f"WROTE {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
