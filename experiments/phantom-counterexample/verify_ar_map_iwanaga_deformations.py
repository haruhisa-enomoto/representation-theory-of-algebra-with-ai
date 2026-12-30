#!/usr/bin/env python3
"""Verify targeted deformations of the ten-vertex Iwanaga AR near miss.

The program checks the exact ten-vertex presentation, every nonzero pair of
diamond coefficients over GF(3) and GF(5), the useful monomial boundary, and
two minimal one-point repairs.  QPA performs all algebra and module
calculations; modules are right modules and products use traversal order.
"""

from __future__ import annotations

import json
import platform
import sys
from importlib.metadata import version
from pathlib import Path

import qpa


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.ar_map_qpa import classify_with_summand_cycles  # noqa: E402


BASE_ARROWS = [
    (1, 8, "a1"),
    (1, 9, "a2"),
    (2, 3, "a3"),
    (2, 7, "a4"),
    (3, 6, "a5"),
    (4, 1, "a6"),
    (5, 1, "a7"),
    (6, 10, "a8"),
    (7, 6, "a9"),
    (8, 2, "a10"),
    (9, 2, "a11"),
    (10, 2, "a12"),
]


def expect(label: str, actual: object, expected: object) -> None:
    if actual != expected:
        raise RuntimeError(f"{label}: {actual!r} != {expected!r}")


def build_base(
    field_order: int,
    first_coefficient: int = 1,
    second_coefficient: int | None = 1,
) -> qpa.QuiverAlgebra:
    field = qpa.Field.prime(field_order)
    quiver = qpa.Quiver.indexed(10, BASE_ARROWS)
    parent = qpa.PathAlgebra(field, quiver)
    a = {name: parent.generator(name) for _, _, name in BASE_ARROWS}
    first = a["a1"] * a["a10"] + (a["a2"] * a["a11"]).scale_left(
        field.element(first_coefficient)
    )
    if second_coefficient is None:
        second = a["a3"] * a["a5"]
    else:
        second = a["a3"] * a["a5"] + (a["a4"] * a["a9"]).scale_left(
            field.element(second_coefficient)
        )
    relations = [
        first,
        second,
        a["a6"] * a["a2"],
        a["a7"] * a["a1"],
        a["a9"] * a["a8"],
        a["a10"] * a["a4"],
        a["a11"] * a["a4"],
        a["a12"] * a["a3"],
    ]
    return qpa.QuiverAlgebra.from_quotient_algebra(parent.quotient(relations))


def build_sink_repair() -> qpa.QuiverAlgebra:
    arrows = [*BASE_ARROWS, (6, 11, "b")]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2), qpa.Quiver.indexed(11, arrows)
    )
    a = {name: parent.generator(name) for _, _, name in arrows}
    relations = [
        a["a1"] * a["a10"] + a["a2"] * a["a11"],
        a["a3"] * a["a5"] + a["a4"] * a["a9"],
        a["a6"] * a["a2"],
        a["a7"] * a["a1"],
        a["a9"] * a["a8"],
        a["a10"] * a["a4"],
        a["a11"] * a["a4"],
        a["a12"] * a["a3"],
        a["a5"] * a["b"],
    ]
    return qpa.QuiverAlgebra.from_quotient_algebra(parent.quotient(relations))


def build_simple_two_completion() -> qpa.QuiverAlgebra:
    arrows = [
        (1, 8, "a1"),
        (1, 9, "a2"),
        (2, 3, "a3"),
        (2, 7, "a4"),
        (3, 6, "a5"),
        (4, 1, "a6"),
        (5, 1, "a7"),
        (6, 10, "a8"),
        (7, 11, "a9"),
        (8, 2, "a10"),
        (9, 2, "a11"),
        (10, 2, "a12"),
        (11, 6, "a13"),
    ]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2), qpa.Quiver.indexed(11, arrows)
    )
    a = {name: parent.generator(name) for _, _, name in arrows}
    relations = [
        a["a1"] * a["a10"] + a["a2"] * a["a11"],
        a["a6"] * a["a2"],
        a["a7"] * a["a1"],
        a["a10"] * a["a4"],
        a["a11"] * a["a4"],
        a["a12"] * a["a3"],
        a["a13"] * a["a8"],
        a["a3"] * a["a5"] + a["a4"] * a["a9"] * a["a13"],
        a["a12"] * a["a4"] * a["a9"],
    ]
    return qpa.QuiverAlgebra.from_quotient_algebra(parent.quotient(relations))


def concrete(algebra: qpa.QuiverAlgebra):
    quotient = algebra.quotient_algebra
    if quotient is None:
        raise RuntimeError("expected a quotient presentation")
    return quotient


def top_indices(module: qpa.MatrixModule) -> list[int]:
    output: list[int] = []
    for index, multiplicity in enumerate(module.top().dimension_vector, start=1):
        output.extend([index] * int(multiplicity))
    return output


def resolution_tops(algebra: qpa.QuiverAlgebra, injective_index: int) -> list[list[int]]:
    quotient = concrete(algebra)
    injective = quotient.indecomposable_injectives()[injective_index - 1]
    projective_dimension = injective.projective_dimension(24)
    if projective_dimension is None:
        raise RuntimeError(f"injective {injective_index} did not resolve")
    resolution = injective.projective_resolution()
    return [
        top_indices(resolution.object(degree))
        for degree in range(projective_dimension + 1)
    ]


def first_gate_failures(algebra: qpa.QuiverAlgebra) -> list[int]:
    return [
        index
        for index, injective in enumerate(
            concrete(algebra).indecomposable_injectives(), start=1
        )
        if not injective.projective_cover().source.is_injective
    ]


def classification(algebra: qpa.QuiverAlgebra):
    return classify_with_summand_cycles(algebra, 24, 24, 256)


def verify_base() -> dict[str, object]:
    algebra = build_base(2)
    expect("base dimension", int(concrete(algebra).dimension()), 35)
    result = classification(algebra)
    expect("base status", result.name, "NONBIJECTIVE")
    expect("base terminal", result.detail, "terminal=[7, 10, 1, 9, 8, 2, 3, 4, 5, 10]")
    expect("base I2 tops", resolution_tops(algebra, 2), [[1, 3], [2], [6], [10]])
    expect("base I10 tops", resolution_tops(algebra, 10), [[3], [2], [3], [10]])
    projective_six = concrete(algebra).indecomposable_projectives()[5]
    expect("base idim(P6)", projective_six.injective_dimension(24), 3)
    return {
        "dimension": 35,
        "status": result.name,
        "terminal": [7, 10, 1, 9, 8, 2, 3, 4, 5, 10],
        "I2_resolution_tops": [[1, 3], [2], [6], [10]],
        "I10_resolution_tops": [[3], [2], [3], [10]],
        "injective_dimension_P6": 3,
    }


def verify_coefficients() -> dict[str, object]:
    checked = 0
    for field_order in (3, 5):
        for first in range(1, field_order):
            for second in range(1, field_order):
                algebra = build_base(field_order, first, second)
                expect("coefficient dimension", int(concrete(algebra).dimension()), 35)
                result = classification(algebra)
                expect("coefficient status", result.name, "NONBIJECTIVE")
                expect(
                    "coefficient terminal",
                    result.detail,
                    "terminal=[7, 10, 1, 9, 8, 2, 3, 4, 5, 10]",
                )
                checked += 1
    return {
        "fields": ["GF(3)", "GF(5)"],
        "nonzero_coefficient_pairs_checked": checked,
        "common_dimension": 35,
        "common_terminal": [7, 10, 1, 9, 8, 2, 3, 4, 5, 10],
    }


def verify_monomial_boundary() -> dict[str, object]:
    algebra = build_base(2, second_coefficient=None)
    result = classification(algebra)
    expect("monomial-boundary status", result.name, "NOT_ONE_GORENSTEIN")
    expect("monomial-boundary gate", first_gate_failures(algebra), [2, 6, 7, 10])
    expect("monomial-boundary I2", resolution_tops(algebra, 2), [[1, 3], [2]])
    expect(
        "monomial-boundary I10",
        resolution_tops(algebra, 10),
        [[3], [2], [3], [6]],
    )
    return {
        "status": result.name,
        "first_gate_failures": [2, 6, 7, 10],
        "I2_resolution_tops": [[1, 3], [2]],
        "I10_resolution_tops": [[3], [2], [3], [6]],
    }


def verify_sink_repair() -> dict[str, object]:
    algebra = build_sink_repair()
    expect("sink-repair dimension", int(concrete(algebra).dimension()), 38)
    expect("sink-repair gate", first_gate_failures(algebra), [])
    projective_dimensions = [
        module.projective_dimension(24)
        for module in concrete(algebra).indecomposable_injectives()
    ]
    expect(
        "sink-repair injective pds",
        projective_dimensions,
        [4, 3, 0, 2, 2, 0, 0, 0, 0, 3, 0],
    )
    result = classification(algebra)
    expect("sink-repair status", result.name, "NOT_WELL_DEFINED")
    tops = resolution_tops(algebra, 2)
    expect("sink-repair I2 terminal", tops[-1], [10, 11])
    return {
        "dimension": 38,
        "status": result.name,
        "injective_projective_dimensions": projective_dimensions,
        "I2_resolution_tops": tops,
    }


def verify_simple_two_completion() -> dict[str, object]:
    algebra = build_simple_two_completion()
    expect("S2-completion dimension", int(concrete(algebra).dimension()), 39)
    result = classification(algebra)
    expect("S2-completion status", result.name, "AUSLANDER_GORENSTEIN")
    expect(
        "S2-completion terminal",
        result.detail,
        "terminal=[7, 11, 1, 9, 8, 2, 3, 4, 5, 6, 10]",
    )
    expect("S2-completion I2", resolution_tops(algebra, 2), [[1, 3], [2], [11]])
    expect(
        "S2-completion I10",
        resolution_tops(algebra, 10),
        [[3], [2], [3, 11], [6]],
    )
    return {
        "dimension": 39,
        "status": result.name,
        "terminal": [7, 11, 1, 9, 8, 2, 3, 4, 5, 6, 10],
        "I2_resolution_tops": [[1, 3], [2], [11]],
        "I10_resolution_tops": [[3], [2], [3, 11], [6]],
    }


def main() -> int:
    payload = {
        "schema_version": 1,
        "engine": {
            "name": "qpa Python binding to the source-faithful Rust QPA port",
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "python": platform.python_version(),
        },
        "conventions": {
            "module_side": "right",
            "path_products": "left to right",
            "resolution_bound": 24,
            "periodicity_bound": 24,
            "summand_class_bound": 256,
        },
        "base": verify_base(),
        "nonzero_coefficient_sweep": verify_coefficients(),
        "monomial_boundary": verify_monomial_boundary(),
        "sink_repair": verify_sink_repair(),
        "simple_two_completion": verify_simple_two_completion(),
        "verified": True,
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
