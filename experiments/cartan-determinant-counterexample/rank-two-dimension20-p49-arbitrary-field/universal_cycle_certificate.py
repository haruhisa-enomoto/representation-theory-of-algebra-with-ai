#!/usr/bin/env python3
"""Verify the integral self-syzygy certificates over every coefficient field."""

from __future__ import annotations

import argparse
import importlib.metadata
import itertools
import json
import platform
from pathlib import Path

import sympy


ARROWS = ("a", "b", "c", "d")
ENDPOINTS = {"a": (0, 1), "b": (0, 1), "c": (1, 0), "d": (1, 0)}
PATH_BASES = {
    4: {
        0: ("e0", "ad", "bc", "bd"),
        1: ("a", "b", "adb", "bcb", "bdb"),
    },
    5: {
        0: ("e0", "ad", "bc", "bd"),
        1: ("a", "b", "adb", "bca", "bdb"),
    },
}
KERNEL_BASES = {
    4: {
        0: ("ad_1", "bc_1", "bd_1", "ad_2", "bc_2", "bd_2"),
        1: (
            "a_1",
            "adb_1",
            "bcb_1",
            "bdb_1",
            "a_2-b_1",
            "adb_2",
            "bcb_2",
            "bdb_2",
        ),
    },
    5: {
        0: ("ad", "bc", "bd"),
        1: ("a", "adb", "bca", "bdb"),
    },
}
RECURRENT_BASIS_INDICES = {
    4: {0: (4, 5), 1: (6, 7)},
    5: {0: (2,), 1: (3,)},
}


def integer_tree(value):
    if isinstance(value, list):
        return [integer_tree(entry) for entry in value]
    if not isinstance(value, int):
        raise RuntimeError(f"certificate entry is not integral: {value!r}")
    return value


def matrices(value):
    return [sympy.Matrix(matrix) for matrix in integer_tree(value)]


def path_matrix(word: str, arrow_matrices):
    value = arrow_matrices[ARROWS.index(word[0])]
    for letter in word[1:]:
        value = value * arrow_matrices[ARROWS.index(letter)]
    return value


def module_dimensions(arrow_matrices):
    a_matrix, b_matrix, c_matrix, d_matrix = arrow_matrices
    dimensions = (a_matrix.rows, a_matrix.cols)
    expected = (
        dimensions,
        dimensions,
        (dimensions[1], dimensions[0]),
        (dimensions[1], dimensions[0]),
    )
    actual = tuple(matrix.shape for matrix in (a_matrix, b_matrix, c_matrix, d_matrix))
    if actual != expected:
        raise RuntimeError(f"inconsistent representation shapes: {actual}")
    return dimensions


def relation_matrices(family: int, arrow_matrices):
    x_value, y_value = sympy.symbols("x y")

    def path(word):
        return path_matrix(word, arrow_matrices)

    if family == 4:
        return (
            path("ac"),
            path("ca") + x_value * path("dbdb"),
            path("cb") - path("da") + y_value * path("dbdb"),
            path("adbc"),
            path("adbd"),
            path("bcbd"),
            path("bdbc"),
            path("bdbd"),
        )
    return (
        path("ac"),
        path("cb") + x_value * path("dbca"),
        path("da") + y_value * path("cadb"),
        path("adbc"),
        path("adbd"),
        path("bcad"),
        path("bdbc"),
        path("bdbd"),
    )


def assert_zero(matrix, label: str):
    if any(sympy.expand(entry) != 0 for entry in matrix):
        raise RuntimeError(f"{label} is not zero: {matrix}")


def verify_representation(family: int, arrow_matrices, label: str):
    for index, relation in enumerate(
        relation_matrices(family, arrow_matrices),
        start=1,
    ):
        assert_zero(relation, f"{label} relation {index}")


def verify_morphism(source, target, vertex_matrices, label: str):
    for arrow_index, arrow in enumerate(ARROWS):
        start, end = ENDPOINTS[arrow]
        lhs = source[arrow_index] * vertex_matrices[end]
        rhs = vertex_matrices[start] * target[arrow_index]
        assert_zero(lhs - rhs, f"{label}, arrow {arrow}")


def unit_full_rank_minor(matrix: sympy.Matrix, full_row_rank: bool):
    if full_row_rank:
        size = matrix.rows
        for columns in itertools.combinations(range(matrix.cols), size):
            determinant = matrix[:, columns].det()
            if determinant in (-1, 1):
                return {"columns": list(columns), "determinant": int(determinant)}
    else:
        size = matrix.cols
        for rows in itertools.combinations(range(matrix.rows), size):
            determinant = matrix[rows, :].det()
            if determinant in (-1, 1):
                return {"rows": list(rows), "determinant": int(determinant)}
    raise RuntimeError("no unit full-rank minor exists")


def recurrent_dimension_not_projective(family: int):
    dimension = (2, 2) if family == 4 else (1, 1)
    for copies_0 in range(3):
        for copies_1 in range(3):
            projective_dimension = (
                4 * copies_0 + 5 * copies_1,
                5 * copies_0 + 6 * copies_1,
            )
            if projective_dimension == dimension:
                return False
    return True


def projective_generator_witness(family: int, projective):
    dimensions = module_dimensions(projective)
    copies = 2 if family == 4 else 1
    expected = (4 * copies, 5 * copies)
    if dimensions != expected:
        raise RuntimeError(
            f"projective dimension changed: {dimensions} != {expected}"
        )
    generator_indices = tuple(4 * index for index in range(copies))
    witnesses = {}
    for target_vertex in (0, 1):
        rows = []
        for generator_index in generator_indices:
            generator = sympy.zeros(1, dimensions[0])
            generator[0, generator_index] = 1
            for path in PATH_BASES[family][target_vertex]:
                image = (
                    generator
                    if path == "e0"
                    else generator * path_matrix(path, projective)
                )
                rows.append(image)
        orbit = sympy.Matrix.vstack(*rows)
        determinant = sympy.expand(orbit.det())
        if determinant not in (-1, 1):
            raise RuntimeError(
                "the displayed projective path orbit has no unit determinant"
            )
        witnesses[str(target_vertex)] = {
            "generator_indices_at_vertex_0": list(generator_indices),
            "path_orbit_determinant": int(determinant),
        }
    return witnesses


def verify_row(family: int, row):
    module = matrices(row["module_arrow_matrices"])
    projective = matrices(row["projective_arrow_matrices"])
    kernel = matrices(row["omega_arrow_matrices"])
    cover = matrices(row["cover_vertex_matrices"])
    kernel_inclusion = matrices(row["kernel_inclusion_vertex_matrices"])
    split_inclusion = matrices(row["split_inclusion_vertex_matrices"])
    split_retraction = matrices(row["split_retraction_vertex_matrices"])

    verify_representation(family, module, "M")
    verify_representation(family, projective, "P")
    verify_representation(family, kernel, "K")
    verify_morphism(projective, module, cover, "P -> M")
    verify_morphism(kernel, projective, kernel_inclusion, "K -> P")
    verify_morphism(module, kernel, split_inclusion, "M -> K")
    verify_morphism(kernel, module, split_retraction, "K -> M")
    projective_witness = projective_generator_witness(family, projective)

    exactness = []
    splitting = []
    for vertex in (0, 1):
        assert_zero(
            kernel_inclusion[vertex] * cover[vertex],
            f"K -> P -> M at vertex {vertex}",
        )
        identity = sympy.eye(split_inclusion[vertex].rows)
        if split_inclusion[vertex] * split_retraction[vertex] != identity:
            raise RuntimeError(f"the recurrence does not split at vertex {vertex}")
        if (
            kernel_inclusion[vertex].rows + cover[vertex].cols
            != cover[vertex].rows
        ):
            raise RuntimeError(f"dimension identity fails at vertex {vertex}")
        exactness.append(
            {
                "vertex": vertex,
                "kernel_inclusion_unit_minor": unit_full_rank_minor(
                    kernel_inclusion[vertex],
                    full_row_rank=True,
                ),
                "cover_unit_minor": unit_full_rank_minor(
                    cover[vertex],
                    full_row_rank=False,
                ),
            }
        )
        splitting.append(
            {
                "vertex": vertex,
                "identity_size": identity.rows,
            }
        )

    if not recurrent_dimension_not_projective(family):
        raise RuntimeError("the recurrent module could be projective")

    return {
        "family": family,
        "normal_form": (
            [
                "ac",
                "ca + x dbdb",
                "cb - da + y dbdb",
                "adbc",
                "adbd",
                "bcbd",
                "bdbc",
                "bdbd",
            ]
            if family == 4
            else [
                "ac",
                "cb + x dbca",
                "da + y cadb",
                "adbc",
                "adbd",
                "bcad",
                "bdbc",
                "bdbd",
            ]
        ),
        "parameter_domain": "x and y arbitrary central scalars",
        "projective": {
            "description": "(e0 A)^2" if family == 4 else "e0 A",
            "single_copy_path_bases": {
                str(vertex): list(paths)
                for vertex, paths in PATH_BASES[family].items()
            },
            "arrow_matrices": integer_tree(row["projective_arrow_matrices"]),
            "field_independent_generator_witness": projective_witness,
        },
        "module": {
            "dimension_vector": integer_tree(row["module_dimension_vector"]),
            "arrow_matrices": integer_tree(row["module_arrow_matrices"]),
            "nonprojective_dimension_argument": (
                "its dimension vector is not a nonnegative integral "
                "combination of (4,5) and (5,6)"
            ),
        },
        "exact_sequence": {
            "kernel_dimension_vector": integer_tree(row["omega_dimension_vector"]),
            "kernel_bases": {
                str(vertex): list(paths)
                for vertex, paths in KERNEL_BASES[family].items()
            },
            "kernel_arrow_matrices": integer_tree(row["omega_arrow_matrices"]),
            "cover_vertex_matrices": integer_tree(row["cover_vertex_matrices"]),
            "kernel_inclusion_vertex_matrices": integer_tree(
                row["kernel_inclusion_vertex_matrices"]
            ),
            "field_independent_exactness": exactness,
        },
        "recurrence": {
            "basis_indices_in_kernel": {
                str(vertex): list(indices)
                for vertex, indices in RECURRENT_BASIS_INDICES[family].items()
            },
            "split_inclusion_vertex_matrices": integer_tree(
                row["split_inclusion_vertex_matrices"]
            ),
            "split_retraction_vertex_matrices": integer_tree(
                row["split_retraction_vertex_matrices"]
            ),
            "field_independent_splitting": splitting,
        },
        "conclusion": (
            "M is a nonprojective direct summand of the kernel of a "
            "projective epimorphism P -> M, so pd(M) is infinite"
        ),
    }


def build_certificate(qpa_data: Path):
    rows = json.loads(qpa_data.read_text())
    certificates = []
    ignored = {"family", "parameters"}
    expected_structure = {
        "dimension": 20,
        "loewy_length": 5,
        "admissible": True,
        "repository_cartan": [[4, 5], [5, 6]],
    }
    for family in (4, 5):
        family_rows = [row for row in rows if int(row["family"]) == family]
        if not family_rows:
            raise RuntimeError(f"no QPA rows for family {family}")
        if any(row["structure"] != expected_structure for row in family_rows):
            raise RuntimeError(
                f"a QPA generation row for family {family} has wrong structure"
            )
        reference = {
            key: value
            for key, value in family_rows[0].items()
            if key not in ignored
        }
        for row in family_rows[1:]:
            candidate = {
                key: value for key, value in row.items() if key not in ignored
            }
            if candidate != reference:
                raise RuntimeError(
                    f"QPA certificate matrices vary in family {family}"
                )
        certificates.append(verify_row(family, family_rows[0]))
    return {
        "schema": "d20-p49-two-residual-universal-self-syzygy-v1",
        "status": (
            "proved/agent by integral exact-sequence and split-recurrence "
            "certificate; matrices generated through QPA over QQ"
        ),
        "coefficient_scope": (
            "all fields; every matrix identity is over Z[x,y], and every "
            "rank or splitting witness uses a unit minor"
        ),
        "path_convention": "left-to-right",
        "module_side": "right",
        "software": {
            "python": platform.python_version(),
            "sympy": sympy.__version__,
            "qpa_engine": (
                f"qpa-rust {importlib.metadata.version('qpa-rust')}"
            ),
            "generation_field": "QQ",
        },
        "generation": {
            "qpa_generation_driver": (
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension20-p49-arbitrary-field/"
                "python_qpa_cycles.py"
            ),
            "qpa_parameter_sample_grid": [-3, -2, -1, 1, 2, 3],
            "sample_count_per_family": len(rows) // 2,
            "proof_gate": (
                "symbolic relations, projective path generators, exactness, "
                "unit minors, and split maps over Z[x,y]"
            ),
        },
        "families": certificates,
    }


def certificate_row(family):
    return {
        "module_dimension_vector": family["module"]["dimension_vector"],
        "module_arrow_matrices": family["module"]["arrow_matrices"],
        "projective_arrow_matrices": family["projective"]["arrow_matrices"],
        "cover_vertex_matrices": family["exact_sequence"][
            "cover_vertex_matrices"
        ],
        "omega_dimension_vector": family["exact_sequence"][
            "kernel_dimension_vector"
        ],
        "omega_arrow_matrices": family["exact_sequence"][
            "kernel_arrow_matrices"
        ],
        "kernel_inclusion_vertex_matrices": family["exact_sequence"][
            "kernel_inclusion_vertex_matrices"
        ],
        "split_inclusion_vertex_matrices": family["recurrence"][
            "split_inclusion_vertex_matrices"
        ],
        "split_retraction_vertex_matrices": family["recurrence"][
            "split_retraction_vertex_matrices"
        ],
    }


def verify_certificate(certificate):
    if certificate["schema"] != (
        "d20-p49-two-residual-universal-self-syzygy-v1"
    ):
        raise RuntimeError("unexpected certificate schema")
    families = certificate["families"]
    if [int(family["family"]) for family in families] != [4, 5]:
        raise RuntimeError("the two residual families are not present")
    verified = []
    for family in families:
        family_index = int(family["family"])
        rebuilt = verify_row(family_index, certificate_row(family))
        if rebuilt != family:
            raise RuntimeError(
                f"stored family-{family_index} witnesses changed"
            )
        verified.append(
            {
                "family": family_index,
                "module_dimension_vector": family["module"][
                    "dimension_vector"
                ],
                "kernel_dimension_vector": family["exact_sequence"][
                    "kernel_dimension_vector"
                ],
            }
        )
    return verified


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--generate-from-qpa", type=Path)
    group.add_argument("--verify", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.generate_from_qpa is not None:
        if args.output is None:
            parser.error("--generate-from-qpa requires --output")
        output = build_certificate(args.generate_from_qpa)
        verify_certificate(output)
        args.output.write_text(json.dumps(output, indent=2) + "\n")
    else:
        if args.output is not None:
            parser.error("--output is only valid with --generate-from-qpa")
        output = json.loads(args.verify.read_text())
    verified = verify_certificate(output)
    print(
        json.dumps(
            {
                "status": "verified",
                "coefficient_scope": "all fields",
                "families": verified,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
