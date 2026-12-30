#!/usr/bin/env python3
"""Search the complete small cyclic rank-two radical-square-zero stratum."""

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


def weak_compositions(total: int, parts: int):
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in weak_compositions(total - first, parts - 1):
            yield (first,) + tail


def eligible(multiplicities: tuple[int, int, int, int]) -> bool:
    loop1, loop2, forward, backward = multiplicities
    connected = forward + backward > 0
    cyclic = loop1 + loop2 > 0 or (forward > 0 and backward > 0)
    separated_rep_infinite = max(multiplicities) >= 2 or all(
        value > 0 for value in multiplicities
    )
    return connected and cyclic and separated_rep_infinite


def build_algebra(multiplicities: tuple[int, int, int, int]) -> qpa.QuotientAlgebra:
    arrows = []
    for kind, (source, target), count in zip(
        ("x", "y", "a", "b"),
        (("v1", "v1"), ("v2", "v2"), ("v1", "v2"), ("v2", "v1")),
        multiplicities,
        strict=True,
    ):
        arrows.extend((source, target, f"{kind}{index}") for index in range(count))
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2), qpa.Quiver(["v1", "v2"], arrows)
    )
    relations = [
        parent.generator(left_label) * parent.generator(right_label)
        for _, left_target, left_label in arrows
        for right_source, _, right_label in arrows
        if left_target == right_source
    ]
    quotient = parent.quotient(relations)
    expected = 2 + sum(multiplicities)
    if quotient.dimension() != str(expected):
        raise RuntimeError((multiplicities, expected, quotient.dimension()))
    return quotient


def maximum_clique(vertices: list[int], edges: set[tuple[int, int]]) -> tuple[int, ...]:
    best: tuple[int, ...] = ()
    for size in range(1, len(vertices) + 1):
        found = next(
            (
                choice
                for choice in itertools.combinations(vertices, size)
                if all(tuple(sorted(pair)) in edges for pair in itertools.combinations(choice, 2))
            ),
            None,
        )
        if found is None:
            break
        best = found
    return best


def run_case(multiplicities: tuple[int, int, int, int], bound: int) -> dict[str, object]:
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(build_algebra(multiplicities))
    modules = algebra.all_indec_modules_of_length_at_most(bound)
    closures = {}
    unresolved = 0
    for index, module in enumerate(modules):
        closure = self_orthogonal_closure(module, 8)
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
        "multiplicities_l1_l2_12_21": list(multiplicities),
        "algebra_dimension": 2 + sum(multiplicities),
        "module_dimension_bound": bound,
        "indecomposables": len(modules),
        "self_orthogonal": len(closures),
        "unresolved": unresolved,
        "compatible_pairs": len(edges),
        "maximum_clique_size": len(clique),
        "witness": len(clique) > 2,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "data/boundedness-counterexample/rank2-small-radical-square-zero-gf2.json",
    )
    args = parser.parse_args()
    cases = [
        multiplicities
        for total in range(2, 5)
        for multiplicities in weak_compositions(total, 4)
        if eligible(multiplicities)
    ]
    rows = [run_case(multiplicities, 4) for multiplicities in cases]
    extended = run_case((0, 2, 1, 0), 6)
    certificate = {
        "schema_version": 1,
        "experiment": "rank2-small-radical-square-zero",
        "field": "GF(2)",
        "module_side": "right",
        "qpa_rust_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "presentation_scope": {
            "multiplicity_order": ["loops_at_1", "loops_at_2", "arrows_1_to_2", "arrows_2_to_1"],
            "total_arrows": [2, 3, 4],
            "filters": ["connected", "has_an_oriented_cycle", "separated_quiver_non_Dynkin"],
            "case_count": len(rows),
        },
        "rows": rows,
        "extended_row": extended,
        "totals_through_dimension_4": {
            "indecomposables": sum(int(row["indecomposables"]) for row in rows),
            "self_orthogonal": sum(int(row["self_orthogonal"]) for row in rows),
            "compatible_pairs": sum(int(row["compatible_pairs"]) for row in rows),
            "witnesses": sum(bool(row["witness"]) for row in rows),
            "unresolved": sum(int(row["unresolved"]) for row in rows),
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(certificate["totals_through_dimension_4"], sort_keys=True))
    print(json.dumps({"extended_row": extended}, sort_keys=True))
    print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
