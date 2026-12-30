#!/usr/bin/env python3
"""Verify a cyclic-Nakayama counterexample to the KMT Bruhat question.

The certificate supplies one monomial presentation, expected homological
invariants over three fields, and an explicit Coxeter factorization.  QPA
reconstructs the right-module category and computes the projective and
injective resolutions.  Exact host-language integer linear algebra translates
QPA's Cartan convention to the convention in Klász--Marczinzik--Thomas.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path
from typing import Any

import qpa


DEFAULT_CERTIFICATE = Path(
    "data/paper-conjecture-resolutions/kmt-bruhat-counterexample.json"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def field_from_record(record: dict[str, Any]):
    if record["kind"] == "rational":
        return qpa.Field.rational()
    if record["kind"] == "prime":
        return qpa.Field.prime(int(record["characteristic"]))
    raise ValueError(f"unsupported field record: {record}")


def build_algebra(field: object, presentation: dict[str, Any]):
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            presentation["vertices"],
            [tuple(arrow) for arrow in presentation["arrows"]],
        ),
    )
    relations = []
    for word in presentation["monomial_relations"]:
        relation = parent.generator(word[0])
        for arrow_name in word[1:]:
            relation = relation * parent.generator(arrow_name)
        relations.append(relation)
    quotient = parent.quotient(relations)
    return quotient, qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def integer(entry: object) -> int:
    return int(str(entry))


def integral_global_dimension(quotient: object, bound: int) -> int:
    value = quotient.global_dimension_bounded(bound)
    require(value is not None and str(value).isdigit(), "global dimension exceeded bound")
    return int(str(value))


def simple_resolution(simple: object, bound: int) -> list[list[int]]:
    projective_dimension = simple.projective_dimension(bound)
    require(projective_dimension is not None, "simple projective dimension exceeded bound")
    terms = []
    current = simple
    for _degree in range(projective_dimension + 1):
        terms.append(list(current.projective_cover().source.projective_description()))
        current = current.first_syzygy()
    require(current.is_zero, "simple resolution did not terminate at reported dimension")
    return terms


def injective_index(module: object) -> int:
    socle = [int(value) for value in module.socle().dimension_vector]
    support = [index for index, value in enumerate(socle) if value]
    require(len(support) == 1 and socle[support[0]] == 1, "non-simple injective socle")
    return support[0]


def injective_term_counts(module: object, rank: int) -> list[int]:
    # Every indecomposable injective has a simple socle, so the socle
    # dimension vector of an injective term is exactly its multiplicity vector.
    # This also works over Q, where QPA intentionally does not expose general
    # module decomposition.
    counts = [int(value) for value in module.socle().dimension_vector]
    require(len(counts) == rank, "injective term has the wrong rank")
    return counts


def regular_injective_coresolution(quotient: object, bound: int) -> dict[str, Any]:
    projectives = quotient.indecomposable_projectives()
    current = qpa.MatrixModule.direct_sum(projectives)
    require(current is not None, "regular module direct sum failed")
    terms = []
    term_projectivity = []
    for _degree in range(bound + 1):
        envelope = current.injective_envelope()
        terms.append(injective_term_counts(envelope.range, len(projectives)))
        term_projectivity.append(bool(envelope.range.is_projective))
        current = envelope.cokernel()
        if current.is_zero:
            break
    require(current.is_zero, "regular injective coresolution exceeded bound")
    grades = []
    for vertex in range(len(projectives)):
        grades.append(next(degree for degree, term in enumerate(terms) if term[vertex]))
    return {
        "terms_injective_multiplicities": terms,
        "term_is_projective": term_projectivity,
        "simple_grades": grades,
    }


def transpose(matrix: list[list[int]]) -> list[list[int]]:
    return [list(row) for row in zip(*matrix)]


def matmul(left: list[list[int]], right: list[list[int]]) -> list[list[int]]:
    return [
        [sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0]))]
        for i in range(len(left))
    ]


def inverse(matrix: list[list[int]]) -> list[list[int]]:
    size = len(matrix)
    augmented = [
        [*(Fraction(value) for value in matrix[i]), *(Fraction(int(i == j)) for j in range(size))]
        for i in range(size)
    ]
    for column in range(size):
        pivot = next(row for row in range(column, size) if augmented[row][column])
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        scale = augmented[column][column]
        augmented[column] = [entry / scale for entry in augmented[column]]
        for row in range(size):
            if row == column:
                continue
            scale = augmented[row][column]
            if scale:
                augmented[row] = [
                    entry - scale * pivot_entry
                    for entry, pivot_entry in zip(augmented[row], augmented[column])
                ]
    answer = [row[size:] for row in augmented]
    require(
        all(entry.denominator == 1 for row in answer for entry in row),
        "Cartan inverse is not integral",
    )
    return [[int(entry) for entry in row] for row in answer]


def paper_coxeter(qpa_cartan: list[list[int]]) -> list[list[int]]:
    # The paper has omega_ij=dim(e_j A e_i), while QPA's rows are the
    # dimension vectors of e_i A.  Thus omega=QPA_Cartan^T and
    # C_paper=-omega^T omega^-1=-W W^-T.
    product = matmul(qpa_cartan, transpose(inverse(qpa_cartan)))
    return [[-entry for entry in row] for row in product]


def reorder(matrix: list[list[int]], order: list[int]) -> list[list[int]]:
    return [[matrix[i][j] for j in order] for i in order]


def left_pivots(matrix: list[list[int]]) -> list[int]:
    return [next(column for column, value in enumerate(row) if value) for row in matrix]


def is_upper_triangular(matrix: list[list[int]]) -> bool:
    return all(matrix[i][j] == 0 for i in range(len(matrix)) for j in range(i))


def verify_field(certificate: dict[str, Any], field_record: dict[str, Any]) -> dict[str, Any]:
    name = field_record["name"]
    expected = certificate["expected"]
    quotient, algebra = build_algebra(
        field_from_record(field_record), certificate["presentation"]
    )

    basis = quotient.canonical_basis()
    require(basis is not None and len(basis) == expected["dimension"], f"{name}: dimension")
    projectives = quotient.indecomposable_projectives()
    require(
        [projective.dimension for projective in projectives] == expected["kupisch_series"],
        f"{name}: Kupisch series",
    )
    global_dimension = integral_global_dimension(quotient, 12)
    require(global_dimension == expected["global_dimension"], f"{name}: global dimension")

    resolutions = {
        f"S{index + 1}": simple_resolution(simple, 12)
        for index, simple in enumerate(quotient.simple_modules())
    }
    require(resolutions == expected["simple_projective_resolutions"], f"{name}: simple resolutions")

    injectives = sorted(quotient.indecomposable_injectives(), key=injective_index)
    injective_vectors = [
        [int(value) for value in injective.dimension_vector] for injective in injectives
    ]
    injective_pds = [injective.projective_dimension(12) for injective in injectives]
    require(injective_vectors == expected["injective_dimension_vectors"], f"{name}: injectives")
    require(injective_pds == expected["injective_projective_dimensions"], f"{name}: injective pds")

    coresolution = regular_injective_coresolution(quotient, 12)
    require(coresolution == expected["regular_injective_coresolution"], f"{name}: coresolution")
    require(coresolution["term_is_projective"][0], f"{name}: not 1-Gorenstein")
    require(
        coresolution["terms_injective_multiplicities"][1][5] == 1
        and injective_pds[5] == 6,
        f"{name}: missing Auslander obstruction",
    )
    require(
        coresolution["simple_grades"] != injective_pds,
        f"{name}: unexpectedly satisfies the Auslander-regular criterion",
    )

    cartan = [[integer(entry) for entry in row] for row in algebra.cartan_matrix()]
    require(cartan == expected["cartan_qpa_convention"], f"{name}: Cartan matrix")
    require(
        cartan
        == [[int(value) for value in projective.dimension_vector] for projective in projectives],
        f"{name}: QPA Cartan rows are not the right-projective dimension vectors",
    )
    coxeter = paper_coxeter(cartan)
    require(coxeter == expected["coxeter_paper_convention"], f"{name}: Coxeter matrix")

    order = [index - 1 for index in certificate["admissible_order_one_based"]]
    ordered_grades = [coresolution["simple_grades"][index] for index in order]
    require(
        ordered_grades == sorted(ordered_grades, reverse=True),
        f"{name}: order is not non-increasing by grade",
    )
    ordered_coxeter = reorder(coxeter, order)
    require(ordered_coxeter == expected["ordered_coxeter"], f"{name}: ordered Coxeter")
    pivots = left_pivots(ordered_coxeter)
    require([pivot + 1 for pivot in pivots] == expected["left_pivots_one_based"], f"{name}: pivots")
    require(len(set(pivots)) == len(pivots), f"{name}: repeated row pivot")

    permutation = expected["bruhat_permutation_matrix"]
    upper = expected["bruhat_upper_matrix"]
    require(is_upper_triangular(upper), f"{name}: U is not upper triangular")
    require(matmul(permutation, upper) == ordered_coxeter, f"{name}: C != P U")

    return {
        "field": name,
        "dimension": len(basis),
        "global_dimension": global_dimension,
        "simple_grades": coresolution["simple_grades"],
        "injective_projective_dimensions": injective_pds,
        "one_gorenstein": True,
        "auslander_regular": False,
        "bruhat_left_factor_identity": True,
        "left_pivots_one_based": [pivot + 1 for pivot in pivots],
    }


def verify(certificate: dict[str, Any]) -> dict[str, Any]:
    require(certificate.get("schema_version") == 1, "unsupported certificate schema")
    require(certificate.get("module_side") == "right", "module-side mismatch")
    require(certificate.get("path_multiplication") == "left-to-right", "path convention mismatch")
    return {
        "status": "verified",
        "target": certificate["target"],
        "fields": [verify_field(certificate, record) for record in certificate["fields"]],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate", nargs="?", type=Path, default=DEFAULT_CERTIFICATE)
    args = parser.parse_args()
    certificate = json.loads(args.certificate.read_text(encoding="utf-8"))
    print(json.dumps(verify(certificate), indent=2))


if __name__ == "__main__":
    main()
