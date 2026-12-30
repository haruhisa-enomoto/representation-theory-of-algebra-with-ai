#!/usr/bin/env python3
"""Extract exact QPA self-syzygy data for the two residual P49 families."""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

import qpa


ARROWS = ("a", "b", "c", "d")


def scalar_record(value):
    numerator = value.numerator
    denominator = value.denominator
    if denominator == "1":
        return int(numerator)
    return f"{numerator}/{denominator}"


def matrix_record(matrices):
    return [
        [[scalar_record(value) for value in row] for row in matrix]
        for matrix in matrices
    ]


def word(generators, names):
    answer = generators[names[0]]
    for name in names[1:]:
        answer = answer * generators[name]
    return answer


def scaled(field, coefficient, element):
    if coefficient == 1:
        return element
    return element.scale_left(field.element(coefficient, 1))


def build_quotient(family: int, x_value: int, y_value: int):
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
    generators = {name: parent.generator(name) for name in ARROWS}

    def path(names):
        return word(generators, names)

    if family == 4:
        relations = [
            path("ac"),
            path("ca") + scaled(field, x_value, path("dbdb")),
            path("cb") - path("da") + scaled(field, y_value, path("dbdb")),
            path("adbc"),
            path("adbd"),
            path("bcbd"),
            path("bdbc"),
            path("bdbd"),
        ]
    elif family == 5:
        relations = [
            path("ac"),
            path("cb") + scaled(field, x_value, path("dbca")),
            path("da") + scaled(field, y_value, path("cadb")),
            path("adbc"),
            path("adbd"),
            path("bcad"),
            path("bdbc"),
            path("bdbd"),
        ]
    else:
        raise ValueError("family must be 4 or 5")
    return parent.quotient(relations)


def build_module(quotient, family: int):
    if family == 4:
        dimensions = [2, 2]
        matrices = [
            ("a", [[0, 0], [1, 0]]),
            ("b", [[1, 0], [0, 1]]),
            ("c", [[0, 0], [0, 0]]),
            ("d", [[0, 0], [0, 0]]),
        ]
    else:
        dimensions = [1, 1]
        matrices = [
            ("a", [[0]]),
            ("b", [[1]]),
            ("c", [[0]]),
            ("d", [[0]]),
        ]
    return quotient.module_from_integer_matrices(dimensions, matrices)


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


def run_case(family: int, x_value: int, y_value: int):
    quotient = build_quotient(family, x_value, y_value)
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    module = build_module(quotient, family)
    cover = module.projective_cover()
    omega = cover.kernel()
    kernel_inclusion = cover.kernel_inclusion()
    inclusion, retraction = normalized_split_maps(module, omega)
    if not kernel_inclusion.compose(cover).is_zero:
        raise RuntimeError("kernel inclusion does not compose to zero")
    if inclusion.compose(retraction) != module.identity():
        raise RuntimeError("split maps do not compose to the identity")
    if module.is_projective:
        raise RuntimeError("the recurrent module unexpectedly became projective")
    return {
        "family": family,
        "parameters": [x_value, y_value],
        "structure": {
            "dimension": int(quotient.dimension()),
            "loewy_length": int(quotient.loewy_length),
            "admissible": bool(quotient.is_admissible),
            "repository_cartan": [
                list(row)
                for row in zip(*algebra.cartan_matrix(), strict=True)
            ],
        },
        "module_dimension_vector": list(module.dimension_vector),
        "module_arrow_matrices": matrix_record(module.arrow_matrices),
        "projective_description": cover.source.projective_description(),
        "projective_dimension_vector": list(cover.source.dimension_vector),
        "projective_arrow_matrices": matrix_record(cover.source.arrow_matrices),
        "cover_vertex_matrices": matrix_record(cover.vertex_matrices),
        "omega_dimension_vector": list(omega.dimension_vector),
        "omega_arrow_matrices": matrix_record(omega.arrow_matrices),
        "kernel_inclusion_vertex_matrices": matrix_record(
            kernel_inclusion.vertex_matrices
        ),
        "split_inclusion_vertex_matrices": matrix_record(
            inclusion.vertex_matrices
        ),
        "split_retraction_vertex_matrices": matrix_record(
            retraction.vertex_matrices
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    samples = (-3, -2, -1, 1, 2, 3)
    rows = [
        run_case(family, x_value, y_value)
        for family in (4, 5)
        for x_value, y_value in itertools.product(samples, repeat=2)
    ]
    expected = {
        "dimension": 20,
        "loewy_length": 5,
        "admissible": True,
        "repository_cartan": [[4, 5], [5, 6]],
    }
    if not all(row["structure"] == expected for row in rows):
        raise RuntimeError("a residual presentation had unexpected structure")
    args.output.write_text(json.dumps(rows, indent=2) + "\n")
    print(
        json.dumps(
            [
                {
                    "family": row["family"],
                    "parameters": row["parameters"],
                    "projective_description": row["projective_description"],
                    "module_dimension_vector": row["module_dimension_vector"],
                    "omega_dimension_vector": row["omega_dimension_vector"],
                    "split_inclusion_vertex_matrices": (
                        row["split_inclusion_vertex_matrices"]
                    ),
                    "split_retraction_vertex_matrices": (
                        row["split_retraction_vertex_matrices"]
                    ),
                }
                for row in rows
            ],
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
