#!/usr/bin/env python3
"""Search all monomial radical-cube-zero masks on the two-by-two rank-two quiver."""

from __future__ import annotations

import argparse
import itertools
import json
import platform
import sys
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import mutually_orthogonal, self_orthogonal_closure  # noqa: E402


ARROWS = (
    ("v1", "v2", "a"),
    ("v1", "v2", "b"),
    ("v2", "v1", "c"),
    ("v2", "v1", "d"),
)
QUADRATICS = ("ac", "ad", "bc", "bd", "ca", "cb", "da", "db")
SYZYGY_TYPE_BOUND = 128
SYZYGY_DIMENSION_BOUND = 512


def paths(parent: qpa.PathAlgebra, length: int):
    current = [(label, target, parent.generator(label)) for _, target, label in ARROWS]
    for _ in range(1, length):
        current = [
            (word + label, next_target, element * parent.generator(label))
            for word, target, element in current
            for source, next_target, label in ARROWS
            if target == source
        ]
    return [(word, element) for word, _, element in current]


def build_algebra(mask: int) -> qpa.QuotientAlgebra:
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2), qpa.Quiver(["v1", "v2"], list(ARROWS))
    )
    quadratics = paths(parent, 2)
    if tuple(word for word, _ in quadratics) != QUADRATICS:
        raise RuntimeError("unexpected quadratic path order")
    relations = [
        element
        for index, (_, element) in enumerate(quadratics)
        if mask & (1 << index)
    ]
    relations.extend(element for _, element in paths(parent, 3))
    quotient = parent.quotient(relations)
    expected = 14 - mask.bit_count()
    if quotient.dimension() != str(expected):
        raise RuntimeError((mask, expected, quotient.dimension()))
    return quotient


def maximum_clique(vertices: list[int], edges: set[tuple[int, int]]) -> tuple[int, ...]:
    best: tuple[int, ...] = ()
    for size in range(1, len(vertices) + 1):
        found = next(
            (
                choice
                for choice in itertools.combinations(vertices, size)
                if all(
                    tuple(sorted(pair)) in edges
                    for pair in itertools.combinations(choice, 2)
                )
            ),
            None,
        )
        if found is None:
            break
        best = found
    return best


def run_case(mask: int, bound: int) -> dict[str, object]:
    quotient = build_algebra(mask)
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    modules = algebra.all_indec_modules_of_length_at_most(bound)
    closures = {}
    unresolved = 0
    for index, module in enumerate(modules):
        closure = self_orthogonal_closure(
            module, SYZYGY_TYPE_BOUND, SYZYGY_DIMENSION_BOUND
        )
        if closure.status == "certified":
            closures[index] = closure
        elif closure.status == "unresolved":
            unresolved += 1
    edges = set()
    certified = list(closures)
    for position, left in enumerate(certified):
        for right in certified[position + 1 :]:
            if mutually_orthogonal(
                modules[left], closures[left], modules[right], closures[right]
            ):
                edges.add((left, right))
    clique = maximum_clique(certified, edges)
    return {
        "mask": f"{mask:02x}",
        "relations": [
            word for index, word in enumerate(QUADRATICS) if mask & (1 << index)
        ],
        "algebra_dimension": int(quotient.dimension()),
        "module_dimension_bound": bound,
        "indecomposables": len(modules),
        "self_orthogonal": len(closures),
        "unresolved": unresolved,
        "compatible_pairs": len(edges),
        "maximum_clique_size": len(clique),
        "clique_dimension_vectors": [modules[index].dimension_vector for index in clique],
        "witness": len(clique) > 2,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT
        / "data/boundedness-counterexample/rank2-two-by-two-rad3-gf2.json",
    )
    parser.add_argument(
        "--skip-targeted",
        action="store_true",
        help="omit the selected dimension-six extension",
    )
    args = parser.parse_args()
    rows = [run_case(mask, 4) for mask in range(256)]
    targeted = [] if args.skip_targeted else [run_case(0x77, 6)]
    clique_sizes = sorted({int(row["maximum_clique_size"]) for row in rows})
    clique_distribution = {
        str(size): sum(int(row["maximum_clique_size"]) == size for row in rows)
        for size in clique_sizes
    }
    certificate = {
        "schema_version": 1,
        "experiment": "rank2-two-by-two-rad3",
        "field": "GF(2)",
        "module_side": "right",
        "qpa_rust_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "quiver": ["a,b:1->2", "c,d:2->1"],
        "quadratic_mask_order": list(QUADRATICS),
        "all_cubic_paths_zero": True,
        "syzygy_type_bound": SYZYGY_TYPE_BOUND,
        "syzygy_dimension_bound": SYZYGY_DIMENSION_BOUND,
        "rows_through_dimension_4": rows,
        "targeted_extensions": targeted,
        "totals_through_dimension_4": {
            "presentations": len(rows),
            "indecomposables": sum(int(row["indecomposables"]) for row in rows),
            "self_orthogonal": sum(int(row["self_orthogonal"]) for row in rows),
            "compatible_pairs": sum(int(row["compatible_pairs"]) for row in rows),
            "maximum_clique_distribution": clique_distribution,
            "witnesses": sum(bool(row["witness"]) for row in rows),
            "unresolved": sum(int(row["unresolved"]) for row in rows),
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(certificate, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps(certificate["totals_through_dimension_4"], sort_keys=True))
    print(json.dumps({"targeted_extensions": targeted}, sort_keys=True))
    print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
