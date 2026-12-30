#!/usr/bin/env python3
"""Build and verify the Laurent certificate for the D20 P4 normal family."""

from __future__ import annotations

import argparse
import importlib.metadata
import importlib.util
import itertools
import json
import platform
from pathlib import Path
from typing import Any

import sympy


HERE = Path(__file__).resolve().parent
QPA_SCRIPT = HERE / "python_cycles.py"
ARROWS = ("a", "b", "c", "d")
ARROW_ENDPOINTS = ((0, 1), (0, 1), (1, 0), (1, 0))
PROJECTIVE_PATHS = {
    0: {
        0: ("", "ac", "acac", "acacac"),
        1: ("a", "b", "aca", "acaca", "acacaca"),
    },
    1: {
        0: ("c", "d", "cac", "dac", "cacac"),
        1: ("", "ca", "da", "caca", "daca", "cacaca"),
    },
}
GENERIC_SAMPLES = (-3, -2, -1, 1, 2, 3, 4, 5)
INTERPOLATION_EXPONENTS = (-1, 0, 1, 2)


def load_qpa_driver():
    spec = importlib.util.spec_from_file_location("d20_p4_qpa_cycles", QPA_SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import {QPA_SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def parse_rational(value: int | str) -> sympy.Rational:
    if isinstance(value, int):
        return sympy.Rational(value)
    return sympy.Rational(value)


def encode_expression(expression: sympy.Expr) -> int | str:
    expression = sympy.cancel(expression)
    if expression.is_Integer:
        return int(expression)
    return str(expression)


def integral_tree(tree: Any) -> Any:
    if isinstance(tree, list):
        return [integral_tree(value) for value in tree]
    value = parse_rational(tree)
    if value.q != 1:
        raise RuntimeError(f"support certificate is not integral: {value}")
    return int(value)


def interpolate_scalar(
    values: list[int | str],
    sample_values: tuple[int, ...],
    parameter: sympy.Symbol,
) -> int | str:
    exact_values = [parse_rational(value) for value in values]
    design = sympy.Matrix(
        [
            [sympy.Rational(sample) ** exponent for exponent in INTERPOLATION_EXPONENTS]
            for sample in sample_values[: len(INTERPOLATION_EXPONENTS)]
        ]
    )
    coefficients = design.inv() * sympy.Matrix(
        exact_values[: len(INTERPOLATION_EXPONENTS)]
    )
    expression = sympy.cancel(
        sum(
            (
                coefficient * parameter**exponent
                for coefficient, exponent in zip(
                    coefficients,
                    INTERPOLATION_EXPONENTS,
                    strict=True,
                )
            ),
            sympy.Integer(0),
        )
    )
    for sample, expected in zip(sample_values, exact_values, strict=True):
        if sympy.cancel(expression.subs(parameter, sample) - expected) != 0:
            raise RuntimeError(
                f"Laurent interpolation failed at {sample}: "
                f"{expression} != {expected}"
            )
    return encode_expression(expression)


def interpolate_tree(
    trees: list[Any],
    sample_values: tuple[int, ...],
    parameter: sympy.Symbol,
) -> Any:
    first = trees[0]
    if isinstance(first, list):
        if not all(isinstance(tree, list) and len(tree) == len(first) for tree in trees):
            raise RuntimeError("generic QPA matrix shapes changed between samples")
        return [
            interpolate_tree(
                [tree[index] for tree in trees],
                sample_values,
                parameter,
            )
            for index in range(len(first))
        ]
    return interpolate_scalar(trees, sample_values, parameter)


def compact_qpa_row(row: dict[str, Any]) -> dict[str, Any]:
    return {
        "parameters": row["parameters"],
        "recurrence_degree": row["recurrence_degree"],
        "syzygy_dimension_vectors": row["syzygy_dimension_vectors"],
        "module_arrow_matrices": integral_tree(row["module_arrow_matrices"]),
        "indecomposable_projective_arrow_matrices": integral_tree(
            row["indecomposable_projective_arrow_matrices"]
        ),
        "exact_steps": [
            {
                "projective_description": step["projective_description"],
                "cover_vertex_matrices": integral_tree(
                    step["cover_vertex_matrices"]
                ),
                "kernel_inclusion_vertex_matrices": integral_tree(
                    step["kernel_inclusion_vertex_matrices"]
                ),
            }
            for step in row["exact_steps"]
        ],
        "split_inclusion_vertex_matrices": integral_tree(
            row["split_inclusion_vertex_matrices"]
        ),
        "split_retraction_vertex_matrices": integral_tree(
            row["split_retraction_vertex_matrices"]
        ),
    }


def interpolate_generic_rows(
    rows: list[dict[str, Any]],
    parameter: sympy.Symbol,
) -> dict[str, Any]:
    if [row["parameters"][0] for row in rows] != list(GENERIC_SAMPLES):
        raise RuntimeError("generic sample order changed")
    fields = (
        "module_arrow_matrices",
        "indecomposable_projective_arrow_matrices",
        "split_inclusion_vertex_matrices",
        "split_retraction_vertex_matrices",
    )
    output = {
        "parameters": ["t", 1, 1, 1],
        "parameter_domain": "t is invertible",
        "recurrence_degree": 4,
        "syzygy_dimension_vectors": rows[0]["syzygy_dimension_vectors"],
    }
    for field in fields:
        output[field] = interpolate_tree(
            [row[field] for row in rows],
            GENERIC_SAMPLES,
            parameter,
        )
    output["exact_steps"] = []
    for index, first_step in enumerate(rows[0]["exact_steps"]):
        descriptions = [
            row["exact_steps"][index]["projective_description"] for row in rows
        ]
        if any(description != descriptions[0] for description in descriptions):
            raise RuntimeError("generic projective descriptions changed")
        output["exact_steps"].append(
            {
                "projective_description": descriptions[0],
                "cover_vertex_matrices": interpolate_tree(
                    [
                        row["exact_steps"][index]["cover_vertex_matrices"]
                        for row in rows
                    ],
                    GENERIC_SAMPLES,
                    parameter,
                ),
                "kernel_inclusion_vertex_matrices": interpolate_tree(
                    [
                        row["exact_steps"][index][
                            "kernel_inclusion_vertex_matrices"
                        ]
                        for row in rows
                    ],
                    GENERIC_SAMPLES,
                    parameter,
                ),
            }
        )
    return output


def matrix(data: list[list[int | str]], parameter: sympy.Symbol) -> sympy.Matrix:
    return sympy.Matrix(
        [
            [
                sympy.sympify(value, locals={"t": parameter})
                if isinstance(value, str)
                else sympy.Integer(value)
                for value in row
            ]
            for row in data
        ]
    )


def matrix_list(data: list[list[list[int | str]]], parameter: sympy.Symbol):
    return [matrix(value, parameter) for value in data]


def zero_matrix(rows: int, columns: int) -> sympy.Matrix:
    return sympy.zeros(rows, columns)


def is_zero_matrix(value: sympy.Matrix) -> bool:
    return all(sympy.cancel(entry) == 0 for entry in value)


def module_dimensions(arrow_matrices: list[sympy.Matrix]) -> tuple[int, int]:
    a_matrix, b_matrix, c_matrix, d_matrix = arrow_matrices
    dimensions = (a_matrix.rows, a_matrix.cols)
    expected_shapes = (
        dimensions,
        dimensions,
        (dimensions[1], dimensions[0]),
        (dimensions[1], dimensions[0]),
    )
    actual_shapes = tuple((value.rows, value.cols) for value in arrow_matrices)
    if actual_shapes != expected_shapes:
        raise RuntimeError(
            f"inconsistent representation shapes: {actual_shapes} != "
            f"{expected_shapes}"
        )
    return dimensions


def path_matrix(
    word: str,
    arrow_matrices: list[sympy.Matrix],
) -> sympy.Matrix:
    if not word:
        raise ValueError("the empty path needs an explicit vertex")
    indices = {name: index for index, name in enumerate(ARROWS)}
    value = arrow_matrices[indices[word[0]]]
    for letter in word[1:]:
        value = value * arrow_matrices[indices[letter]]
    return value


def verify_relations(
    arrow_matrices: list[sympy.Matrix],
    parameters: tuple[sympy.Expr, sympy.Expr, sympy.Expr, sympy.Expr],
) -> None:
    c0, q_value, pi, sigma = parameters
    relations = (
        path_matrix("ad", arrow_matrices),
        path_matrix("bc", arrow_matrices),
        path_matrix("bd", arrow_matrices)
        - c0 * path_matrix("acacac", arrow_matrices),
        path_matrix("cb", arrow_matrices)
        - q_value * path_matrix("daca", arrow_matrices)
        - pi * path_matrix("cacaca", arrow_matrices),
        path_matrix("db", arrow_matrices)
        - sigma * path_matrix("daca", arrow_matrices),
        path_matrix("dacac", arrow_matrices),
        path_matrix("cacacac", arrow_matrices),
    )
    if not all(is_zero_matrix(relation) for relation in relations):
        raise RuntimeError("a displayed module does not satisfy the presentation")


def direct_sum_matrices(matrices: list[sympy.Matrix]) -> sympy.Matrix:
    total_rows = sum(value.rows for value in matrices)
    total_columns = sum(value.cols for value in matrices)
    output = sympy.zeros(total_rows, total_columns)
    row_offset = 0
    column_offset = 0
    for value in matrices:
        output[
            row_offset : row_offset + value.rows,
            column_offset : column_offset + value.cols,
        ] = value
        row_offset += value.rows
        column_offset += value.cols
    return output


def projective_sum_actions(
    projectives: list[list[sympy.Matrix]],
    description: list[int],
) -> list[sympy.Matrix]:
    return [
        direct_sum_matrices(
            [projectives[index - 1][arrow_index] for index in description]
        )
        for arrow_index in range(len(ARROWS))
    ]


def verify_homomorphism(
    source_actions: list[sympy.Matrix],
    target_actions: list[sympy.Matrix],
    vertex_matrices: list[sympy.Matrix],
) -> None:
    source_dimensions = module_dimensions(source_actions)
    target_dimensions = module_dimensions(target_actions)
    expected_shapes = tuple(
        zip(source_dimensions, target_dimensions, strict=True)
    )
    actual_shapes = tuple(
        (value.rows, value.cols) for value in vertex_matrices
    )
    if actual_shapes != expected_shapes:
        raise RuntimeError(
            f"homomorphism shapes changed: {actual_shapes} != "
            f"{expected_shapes}"
        )
    for arrow_index, (source_vertex, target_vertex) in enumerate(ARROW_ENDPOINTS):
        difference = (
            source_actions[arrow_index] * vertex_matrices[target_vertex]
            - vertex_matrices[source_vertex] * target_actions[arrow_index]
        )
        if not is_zero_matrix(difference):
            raise RuntimeError("a displayed map is not a module homomorphism")


def is_laurent_unit(value: sympy.Expr, parameter: sympy.Symbol) -> bool:
    value = sympy.cancel(value)
    if value == 0:
        return False
    exponent = value.as_powers_dict().get(parameter, sympy.Integer(0))
    if not exponent.is_Integer:
        return False
    coefficient = sympy.cancel(value / parameter**exponent)
    return coefficient in (sympy.Integer(1), sympy.Integer(-1))


def is_laurent_integer(value: sympy.Expr, parameter: sympy.Symbol) -> bool:
    numerator, denominator = sympy.fraction(sympy.cancel(value))
    exponent = denominator.as_powers_dict().get(
        parameter,
        sympy.Integer(0),
    )
    if not exponent.is_Integer:
        return False
    coefficient = sympy.cancel(denominator / parameter**exponent)
    if coefficient not in (sympy.Integer(1), sympy.Integer(-1)):
        return False
    try:
        sympy.Poly(numerator, parameter, domain=sympy.ZZ)
    except sympy.PolynomialError:
        return False
    return True


def verify_laurent_entries(
    matrices: list[sympy.Matrix],
    parameter: sympy.Symbol,
) -> None:
    if not all(
        is_laurent_integer(entry, parameter)
        for value in matrices
        for entry in value
    ):
        raise RuntimeError("a displayed matrix leaves Z[t,t^-1]")


def unit_minor(
    value: sympy.Matrix,
    full_row_rank: bool,
    parameter: sympy.Symbol,
) -> dict[str, Any]:
    working = value if full_row_rank else value.T
    row_count, column_count = working.shape
    if row_count > column_count:
        raise RuntimeError("requested rank exceeds the matrix dimensions")
    _, pivot_columns = working.subs(parameter, 2).rref()

    def candidate_columns():
        pivot_candidate = (
            tuple(pivot_columns)
            if len(pivot_columns) == row_count
            else None
        )
        if pivot_candidate is not None:
            yield pivot_candidate
        yield from (
            candidate
            for candidate in itertools.combinations(
                range(column_count),
                row_count,
            )
            if candidate != pivot_candidate
        )

    for columns in candidate_columns():
        determinant = sympy.cancel(working[:, list(columns)].det())
        if is_laurent_unit(determinant, parameter):
            return {
                "indices": list(columns),
                "determinant": encode_expression(determinant),
            }
    raise RuntimeError("no characteristic-independent full-rank minor exists")


def projective_generator_witness(
    projective_index: int,
    actions: list[sympy.Matrix],
    parameter: sympy.Symbol,
) -> dict[str, Any]:
    dimensions = module_dimensions(actions)
    source_vertex = projective_index
    for generator_index in range(dimensions[source_vertex]):
        generator = sympy.zeros(1, dimensions[source_vertex])
        generator[0, generator_index] = 1
        determinants = []
        for target_vertex in (0, 1):
            images = []
            for word in PROJECTIVE_PATHS[projective_index][target_vertex]:
                image = generator if not word else generator * path_matrix(word, actions)
                images.append(list(image))
            orbit_matrix = sympy.Matrix(images)
            determinant = sympy.cancel(orbit_matrix.det())
            determinants.append(determinant)
        if all(is_laurent_unit(value, parameter) for value in determinants):
            return {
                "generator_vertex": source_vertex,
                "generator_index": generator_index,
                "orbit_determinants": [
                    encode_expression(value) for value in determinants
                ],
            }
    raise RuntimeError("the displayed projective has no certified path generator")


def row_parameters(
    row: dict[str, Any],
    parameter: sympy.Symbol,
) -> tuple[sympy.Expr, sympy.Expr, sympy.Expr, sympy.Expr]:
    return tuple(
        parameter
        if value == "t"
        else sympy.Integer(value)
        for value in row["parameters"]
    )


def verify_row(row: dict[str, Any], parameter: sympy.Symbol) -> dict[str, Any]:
    parameters = row_parameters(row, parameter)
    c0, q_value, _pi, sigma = row["parameters"]
    expected_recurrence = (
        4
        if c0 == "t"
        else (
            1
            if c0 == 0 and sigma == 0
            else (
                2
                if c0 == 0
                else (
                    4
                    if sigma == 1
                    else (3 if q_value == 0 else 5)
                )
            )
        )
    )
    if row["recurrence_degree"] != expected_recurrence:
        raise RuntimeError("the normalized recurrence table changed")
    modules = [
        matrix_list(module, parameter) for module in row["module_arrow_matrices"]
    ]
    projectives = [
        matrix_list(projective, parameter)
        for projective in row["indecomposable_projective_arrow_matrices"]
    ]
    for actions in (*modules, *projectives):
        verify_laurent_entries(actions, parameter)
    expected_vectors = [
        tuple(vector) for vector in row["syzygy_dimension_vectors"]
    ]
    if [module_dimensions(module) for module in modules] != expected_vectors:
        raise RuntimeError("syzygy dimension vectors changed")
    if [module_dimensions(projective) for projective in projectives] != [
        (4, 5),
        (5, 6),
    ]:
        raise RuntimeError("indecomposable projective dimensions changed")
    for module in modules:
        verify_relations(module, parameters)
    for projective in projectives:
        verify_relations(projective, parameters)
    projective_witnesses = [
        projective_generator_witness(index, projective, parameter)
        for index, projective in enumerate(projectives)
    ]

    exact_witnesses = []
    if len(row["exact_steps"]) != row["recurrence_degree"]:
        raise RuntimeError("recurrence degree and exact-step count disagree")
    if len(modules) != len(row["exact_steps"]) + 1:
        raise RuntimeError("syzygy and exact-step counts disagree")
    for index, step in enumerate(row["exact_steps"]):
        source = projective_sum_actions(
            projectives,
            step["projective_description"],
        )
        cover = matrix_list(step["cover_vertex_matrices"], parameter)
        inclusion = matrix_list(
            step["kernel_inclusion_vertex_matrices"],
            parameter,
        )
        verify_laurent_entries([*cover, *inclusion], parameter)
        verify_relations(source, parameters)
        verify_homomorphism(source, modules[index], cover)
        verify_homomorphism(modules[index + 1], source, inclusion)
        if any(
            not is_zero_matrix(inclusion_at_vertex * cover_at_vertex)
            for inclusion_at_vertex, cover_at_vertex in zip(
                inclusion,
                cover,
                strict=True,
            )
        ):
            raise RuntimeError("an exact-step composite is nonzero")
        source_dimensions = module_dimensions(source)
        if any(
            source_dimension != old_dimension + new_dimension
            for source_dimension, old_dimension, new_dimension in zip(
                source_dimensions,
                module_dimensions(modules[index]),
                module_dimensions(modules[index + 1]),
                strict=True,
            )
        ):
            raise RuntimeError("an exact-step dimension identity failed")
        exact_witnesses.append(
            {
                "cover_full_column_rank": [
                    unit_minor(value, False, parameter) for value in cover
                ],
                "kernel_full_row_rank": [
                    unit_minor(value, True, parameter) for value in inclusion
                ],
            }
        )

    split_inclusion = matrix_list(
        row["split_inclusion_vertex_matrices"],
        parameter,
    )
    split_retraction = matrix_list(
        row["split_retraction_vertex_matrices"],
        parameter,
    )
    verify_laurent_entries(
        [*split_inclusion, *split_retraction],
        parameter,
    )
    verify_homomorphism(modules[0], modules[-1], split_inclusion)
    verify_homomorphism(modules[-1], modules[0], split_retraction)
    for vertex, (inclusion, retraction) in enumerate(
        zip(split_inclusion, split_retraction, strict=True)
    ):
        if not is_zero_matrix(
            inclusion * retraction - sympy.eye(expected_vectors[0][vertex])
        ):
            raise RuntimeError("the displayed recurrence does not split")
    if expected_vectors[0] != (2, 2):
        raise RuntimeError("the recurrent module dimension changed")

    return {
        "parameters": row["parameters"],
        "recurrence_degree": row["recurrence_degree"],
        "projective_generator_witnesses": projective_witnesses,
        "exact_rank_witnesses": exact_witnesses,
        "split_composite": "identity",
    }


def verify_normalization(certificate: dict[str, Any]) -> None:
    weights = sympy.Matrix(certificate["normalization"]["weight_matrix"])
    if weights.rank() != 3:
        raise RuntimeError("normalization weight rank changed")
    if weights.T.nullspace() != [
        sympy.Matrix([-1, -1, 1, 1])
    ]:
        raise RuntimeError("normalization invariant changed")
    for rows in itertools.combinations(range(4), 3):
        for columns in itertools.combinations(range(4), 3):
            if weights.extract(rows, columns).det() not in (-1, 1):
                raise RuntimeError("a normalization minor is not unimodular")


def verify_certificate(certificate: dict[str, Any]) -> dict[str, Any]:
    parameter = sympy.Symbol("t", nonzero=True)
    verify_normalization(certificate)
    rows = certificate["rows"]
    expected_supports = [
        list(values)
        for values in itertools.product((0, 1), repeat=4)
        if values != (1, 1, 1, 1)
    ]
    if [row["parameters"] for row in rows[:-1]] != expected_supports:
        raise RuntimeError("proper-support cover changed")
    if rows[-1]["parameters"] != ["t", 1, 1, 1]:
        raise RuntimeError("generic torus row is missing")
    witnesses = [verify_row(row, parameter) for row in rows]
    return {
        "verified_rows": len(rows),
        "proper_support_rows": len(rows) - 1,
        "generic_rows": 1,
        "maximum_recurrence_degree": max(
            row["recurrence_degree"] for row in rows
        ),
        "witnesses": witnesses,
    }


def build_certificate() -> dict[str, Any]:
    driver = load_qpa_driver()
    support_rows = [
        driver.run_case(values, driver.recurrence_degree(values))
        for values in itertools.product((0, 1), repeat=4)
        if values != (1, 1, 1, 1)
    ]
    generic_rows = [
        driver.run_case((sample, 1, 1, 1), 4)
        for sample in GENERIC_SAMPLES
    ]
    parameter = sympy.Symbol("t", nonzero=True)
    rows = [compact_qpa_row(row) for row in support_rows]
    rows.append(interpolate_generic_rows(generic_rows, parameter))
    certificate = {
        "schema": "rank2-d20-p4-arbitrary-field-laurent-cycles-v1",
        "status": (
            "proved/agent by integral and Laurent exact-sequence certificate; "
            "QPA-generated over QQ"
        ),
        "engine": {
            "package": "qpa-rust",
            "version": importlib.metadata.version("qpa-rust"),
            "python": platform.python_version(),
            "sympy": sympy.__version__,
            "generation_field": "QQ",
            "module_side": "right",
            "path_convention": "repository left-to-right",
        },
        "presentation": {
            "arrows": ["a:0->1", "b:0->1", "c:1->0", "d:1->0"],
            "relations": [
                "ad",
                "bc",
                "bd-c0*acacac",
                "cb-q*daca-pi*cacaca",
                "db-sigma*daca",
                "dacac",
                "cacacac",
            ],
            "parameter_order": ["c0", "q", "pi", "sigma"],
            "cartan_matrix": [[4, 5], [5, 6]],
            "dimension": 20,
            "loewy_length": 8,
        },
        "normalization": {
            "weight_variable_order": ["A", "B", "C", "D"],
            "coefficient_order": ["c0", "q", "pi", "sigma"],
            "weight_matrix": [
                [-3, 1, -3, 1],
                [-2, 1, 0, -1],
                [-3, 1, -2, 0],
                [-2, 1, -1, 0],
            ],
            "primitive_relation": "w_c0+w_q=w_pi+w_sigma",
            "all_nonzero_invariant": "t=c0*q/(pi*sigma)",
            "normal_all_nonzero_form": ["t", 1, 1, 1],
        },
        "projective_normal_path_bases": PROJECTIVE_PATHS,
        "generation": {
            "proper_support_qpa_cases": 15,
            "generic_qpa_samples": list(GENERIC_SAMPLES),
            "generic_interpolation_exponents": list(
                INTERPOLATION_EXPONENTS
            ),
            "generic_proof_gate": (
                "symbolic relation, exactness, unit-minor, and split-map "
                "verification over Z[t,t^-1]"
            ),
        },
        "rows": rows,
    }
    certificate["verification_summary"] = verify_certificate(certificate)
    return certificate


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--generate", type=Path)
    group.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if args.generate is not None:
        certificate = build_certificate()
        args.generate.write_text(json.dumps(certificate, indent=2) + "\n")
        summary = certificate["verification_summary"]
        print(
            json.dumps(
                {
                    "output": str(args.generate),
                    **{
                        key: summary[key]
                        for key in (
                            "verified_rows",
                            "proper_support_rows",
                            "generic_rows",
                            "maximum_recurrence_degree",
                        )
                    },
                },
                indent=2,
            )
        )
        return
    certificate = json.loads(args.verify.read_text())
    summary = verify_certificate(certificate)
    if summary != certificate["verification_summary"]:
        raise RuntimeError("stored and recomputed verification summaries differ")
    print(
        json.dumps(
            {
                key: summary[key]
                for key in (
                    "verified_rows",
                    "proper_support_rows",
                    "generic_rows",
                    "maximum_recurrence_degree",
                )
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
