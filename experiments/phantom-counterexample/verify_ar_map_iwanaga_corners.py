#!/usr/bin/env python3
"""Verify the exhaustive AR-map census around Iwanaga's 2-IG example.

The seed is Iwanaga's 11-dimensional matrix algebra, written as the bound
quiver

    3 <-> 2 -> 1 -> {4,5},    cd=dc=ae=af=0.

For right modules, form the basic generator-cogenerator endomorphism algebra
and add S3, or S1 and S3.  These are 10- and 11-vertex near misses to the
converse AR-map characterization.  The verifier classifies every nonzero
vertex corner with the maintained Python/QPA classifier and checks the exact
census.
"""

from __future__ import annotations

import argparse
import itertools
import json
import platform
import sys
import time
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.ar_map_qpa import classify_with_summand_cycles  # noqa: E402


EXPECTED = {
    "ten": {
        "vertices": 10,
        "terminal": [7, 10, 1, 9, 8, 2, 3, 4, 5, 10],
        "counts": {
            "AUSLANDER_GORENSTEIN": 453,
            "INFINITE_PROJECTIVE_DIMENSION": 33,
            "NONBIJECTIVE": 53,
            "NOT_ONE_GORENSTEIN": 484,
        },
    },
    "eleven": {
        "vertices": 11,
        "terminal": [10, 11, 1, 9, 8, 2, 3, 4, 5, 7, 11],
        "counts": {
            "AUSLANDER_GORENSTEIN": 867,
            "INFINITE_PROJECTIVE_DIMENSION": 58,
            "NONBIJECTIVE": 114,
            "NOT_ONE_GORENSTEIN": 1008,
        },
    },
}


def build_iwanaga_seed() -> tuple[qpa.QuiverAlgebra, qpa.QuotientAlgebra]:
    """Return Iwanaga's matrix algebra over GF(2)."""

    quiver = qpa.Quiver.indexed(
        5,
        [
            (2, 1, "a"),
            (3, 2, "c"),
            (2, 3, "d"),
            (1, 4, "e"),
            (1, 5, "f"),
        ],
    )
    parent = qpa.PathAlgebra(qpa.Field.prime(2), quiver)
    a = parent.generator("a")
    c = parent.generator("c")
    d = parent.generator("d")
    e = parent.generator("e")
    f = parent.generator("f")
    quotient = parent.quotient([c * d, d * c, a * e, a * f])
    if int(quotient.dimension()) != 11:
        raise RuntimeError("Iwanaga seed must have dimension 11")
    return qpa.QuiverAlgebra.from_quotient_algebra(quotient), quotient


def append_isomorphism_class(
    representatives: list[qpa.MatrixModule], candidate: qpa.MatrixModule
) -> None:
    """Append ``candidate`` only if its isomorphism class is new."""

    if not any(
        representative.dimension_vector == candidate.dimension_vector
        and representative.isomorphic_to(candidate)
        for representative in representatives
    ):
        representatives.append(candidate)


def make_near_miss(include_simple_one: bool) -> qpa.QuiverAlgebra:
    """Build the 10- or 11-vertex generator-cogenerator near miss."""

    seed, quotient = build_iwanaga_seed()
    summands: list[qpa.MatrixModule] = []
    for module in quotient.indecomposable_projectives():
        append_isomorphism_class(summands, module)
    for module in quotient.indecomposable_injectives():
        append_isomorphism_class(summands, module)

    simples = seed.all_indec_modules_of_length_at_most(1)
    if include_simple_one:
        simple_one = next(
            module
            for module in simples
            if module.dimension_vector == [1, 0, 0, 0, 0]
        )
        append_isomorphism_class(summands, simple_one)
    simple_three = next(
        module
        for module in simples
        if module.dimension_vector == [0, 0, 1, 0, 0]
    )
    append_isomorphism_class(summands, simple_three)

    converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
        summands, 10
    )
    if converted.relations_may_be_incomplete:
        raise RuntimeError("near-miss relation conversion is incomplete")
    return converted.algebra


def vertex_corner(
    algebra: qpa.QuiverAlgebra, retained: tuple[int, ...]
) -> qpa.QuiverAlgebra:
    """Return eAe for the sum of the one-indexed retained vertices."""

    quotient = algebra.quotient_algebra
    if quotient is None:
        raise RuntimeError("expected a quotient presentation")
    vertex_names = algebra.quiver.vertices
    terms = [quotient.generator(vertex_names[index - 1]) for index in retained]
    idempotent = terms[0]
    for term in terms[1:]:
        idempotent = idempotent + term
    return algebra.quiver_algebra_of_eae(
        qpa.QuiverAlgebraElement.from_quotient_element(idempotent)
    )


def terminal_vector(detail: str) -> list[int]:
    prefix = "terminal="
    if not detail.startswith(prefix):
        raise RuntimeError(f"expected terminal detail, received {detail!r}")
    return json.loads(detail[len(prefix) :].replace("'", '"'))


def verify_case(case: str) -> dict[str, object]:
    expected = EXPECTED[case]
    algebra = make_near_miss(include_simple_one=(case == "eleven"))
    vertex_count = algebra.quiver.number_of_vertices
    if vertex_count != expected["vertices"]:
        raise RuntimeError(
            f"{case}: expected {expected['vertices']} vertices, found {vertex_count}"
        )

    near_miss = classify_with_summand_cycles(algebra, 24, 24, 256)
    if near_miss.name != "NONBIJECTIVE":
        raise RuntimeError(f"{case}: near miss classified as {near_miss.name}")
    terminal = terminal_vector(near_miss.detail)
    if terminal != expected["terminal"]:
        raise RuntimeError(
            f"{case}: terminal vector {terminal} != {expected['terminal']}"
        )

    counts: Counter[str] = Counter()
    checked = 0
    for size in range(1, vertex_count + 1):
        for retained in itertools.combinations(range(1, vertex_count + 1), size):
            result = classify_with_summand_cycles(
                vertex_corner(algebra, retained), 24, 24, 256
            )
            counts[result.name] += 1
            checked += 1
            if result.name in {"COUNTEREXAMPLE", "RESOLUTION_BOUND"}:
                raise RuntimeError(
                    f"{case}: unexpected {result.name} at corner {retained}: "
                    f"{result.detail}"
                )
    actual_counts = dict(sorted(counts.items()))
    if actual_counts != expected["counts"]:
        raise RuntimeError(
            f"{case}: census {actual_counts} != {expected['counts']}"
        )
    return {
        "case": case,
        "near_miss_vertices": vertex_count,
        "near_miss_arrows": algebra.quiver.number_of_arrows,
        "near_miss_status": near_miss.name,
        "terminal": terminal,
        "corners_checked": checked,
        "counts": actual_counts,
        "unresolved": 0,
        "counterexamples": 0,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--case", choices=("ten", "eleven", "all"), default="all"
    )
    args = parser.parse_args()
    selected = ("ten", "eleven") if args.case == "all" else (args.case,)
    started = time.perf_counter()
    cases = [verify_case(case) for case in selected]
    payload = {
        "schema_version": 1,
        "engine": {
            "name": "qpa Python binding to the source-faithful Rust QPA port",
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "python": platform.python_version(),
        },
        "conventions": {
            "field": "GF(2)",
            "module_side": "right",
            "path_products": "left to right",
            "seed_presentation": "3-c->2-d->3, 2-a->1-e->4, 1-f->5; cd=dc=ae=af=0",
            "endomorphism_relation_search_bound": 10,
            "classification_resolution_bound": 24,
            "classification_periodicity_bound": 24,
            "classification_summand_class_bound": 256,
        },
        "cases": cases,
        "total_corners_checked": sum(case["corners_checked"] for case in cases),
        "elapsed_seconds": round(time.perf_counter() - started, 3),
        "verified": True,
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
