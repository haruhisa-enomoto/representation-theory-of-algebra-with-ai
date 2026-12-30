#!/usr/bin/env python3
"""Generate exact Python-QPA cycles for normalized D20 P4 strata."""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from pathlib import Path

import qpa


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
)
sys.path.insert(0, str(ROOT))


def scalar_record(value):
    numerator = value.numerator
    denominator = value.denominator
    if denominator == "1":
        return int(numerator)
    return f"{numerator}/{denominator}"


def matrix_record(matrices):
    return [
        [
            [scalar_record(value) for value in row]
            for row in matrix
        ]
        for matrix in matrices
    ]


def build_quotient(values: tuple[int, int, int, int]):
    c0, q_value, pi, sigma = values
    field = qpa.Field.rational()
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["v0", "v1"],
            [
                ("v0", "v1", "a"),
                ("v0", "v1", "b"),
                ("v1", "v0", "c"),
                ("v1", "v0", "d"),
            ],
        ),
    )
    a, b, c, d = (parent.generator(name) for name in "abcd")

    def tail(tip, coefficient: int, value):
        return tip - value.scale_left(field.element(coefficient, 1))

    acacac = a * c * a * c * a * c
    daca = d * a * c * a
    cacaca = c * a * c * a * c * a
    relations = [
        a * d,
        b * c,
        tail(b * d, c0, acacac),
        tail(tail(c * b, q_value, daca), pi, cacaca),
        tail(d * b, sigma, daca),
        d * a * c * a * c,
        c * a * c * a * c * a * c,
    ]
    return parent.quotient(relations)


def principal_d_ideal(quotient):
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    generators = dict(algebra.generator_variable_assignments())
    element = algebra.element_as_indec_projective(generators["d"])
    projective = quotient.indecomposable_projectives()[1]
    return projective.subrepresentation_inclusion([element]).source


def normalized_split_maps(source, target):
    for inclusion in source.hom_basis_to(target):
        for retraction in target.hom_basis_to(source):
            composite = inclusion.compose(retraction)
            if not composite.is_isomorphism:
                continue
            normalized = retraction.compose(composite.inverse())
            if inclusion.compose(normalized) != source.identity():
                raise RuntimeError("split-map normalization failed")
            return inclusion, normalized
    raise RuntimeError("no split recurrence was found")


def run_case(
    values: tuple[int, int, int, int],
    recurrence_degree: int,
) -> dict[str, object]:
    quotient = build_quotient(values)
    raw_cartan = qpa.QuiverAlgebra.from_quotient_algebra(
        quotient
    ).cartan_matrix()
    repository_cartan = [
        list(row) for row in zip(*raw_cartan, strict=True)
    ]
    structure = {
        "dimension": int(quotient.dimension()),
        "admissible": bool(quotient.is_admissible),
        "loewy_length": int(quotient.loewy_length),
        "repository_cartan": repository_cartan,
    }
    if structure != {
        "dimension": 20,
        "admissible": True,
        "loewy_length": 8,
        "repository_cartan": [[4, 5], [5, 6]],
    }:
        raise RuntimeError(f"normal-family structure changed: {structure}")

    initial = principal_d_ideal(quotient)
    indecomposable_projectives = quotient.indecomposable_projectives()
    modules = [initial]
    exact_steps = []
    current = initial
    for _degree in range(1, recurrence_degree + 1):
        cover = current.projective_cover()
        kernel = cover.kernel()
        kernel_inclusion = cover.kernel_inclusion()
        if not kernel_inclusion.compose(cover).is_zero:
            raise RuntimeError("kernel inclusion no longer composes to zero")
        if any(
            source != kernel_value + target
            for source, kernel_value, target in zip(
                cover.source.dimension_vector,
                kernel.dimension_vector,
                current.dimension_vector,
                strict=True,
            )
        ):
            raise RuntimeError("kernel dimension identity changed")
        exact_steps.append(
            {
                "projective_description": (
                    cover.source.projective_description()
                ),
                "projective_arrow_matrices": matrix_record(
                    cover.source.arrow_matrices
                ),
                "cover_vertex_matrices": matrix_record(
                    cover.vertex_matrices
                ),
                "kernel_inclusion_vertex_matrices": matrix_record(
                    kernel_inclusion.vertex_matrices
                ),
            }
        )
        modules.append(kernel)
        current = kernel

    inclusion, retraction = normalized_split_maps(initial, current)
    return {
        "parameters": list(values),
        "recurrence_degree": recurrence_degree,
        "structure": structure,
        "syzygy_dimension_vectors": [
            list(module.dimension_vector) for module in modules
        ],
        "module_arrow_matrices": [
            matrix_record(module.arrow_matrices) for module in modules
        ],
        "indecomposable_projective_arrow_matrices": [
            matrix_record(projective.arrow_matrices)
            for projective in indecomposable_projectives
        ],
        "exact_steps": exact_steps,
        "split_inclusion_vertex_matrices": matrix_record(
            inclusion.vertex_matrices
        ),
        "split_retraction_vertex_matrices": matrix_record(
            retraction.vertex_matrices
        ),
        "split_composite_vertex_matrices": matrix_record(
            inclusion.compose(retraction).vertex_matrices
        ),
    }


def recurrence_degree(values: tuple[int, int, int, int]) -> int:
    c0, q_value, _pi, sigma = values
    if c0 == 0 and sigma == 0:
        return 1
    if c0 == 0:
        return 2
    if sigma == 1:
        return 4
    if q_value == 0:
        return 3
    return 5


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rows = [
        run_case(values, recurrence_degree(values))
        for values in itertools.product((0, 1), repeat=4)
    ]
    output = {
        "schema": "rank2-d20-p4-support-cycles-qpa-v1",
        "status": "verified-computationally",
        "engine": {
            "package": "qpa",
            "version": "0.1.0",
            "field": "QQ",
            "module_side": "right",
            "path_convention": "repository left-to-right",
        },
        "scope": (
            "all 15 proper-support normal forms and the lambda=1 point "
            "of the all-nonzero D20 P4 four-parameter family"
        ),
        "rows": rows,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            [
                {
                    "parameters": row["parameters"],
                    "recurrence_degree": row["recurrence_degree"],
                    "syzygy_dimension_vectors": (
                        row["syzygy_dimension_vectors"]
                    ),
                }
                for row in rows
            ],
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
