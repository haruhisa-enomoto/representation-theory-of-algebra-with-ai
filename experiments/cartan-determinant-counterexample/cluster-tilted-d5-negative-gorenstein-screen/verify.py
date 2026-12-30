#!/usr/bin/env python3
"""Exclude the negative D5 partial-generator rings as Gorenstein hosts.

For every partial generator of the cluster-tilted D5 host whose endomorphism
Cartan determinant is -1, construct the endomorphism algebra and exhibit an
indecomposable injective I with an exact syzygy-doubling recurrence

    Omega^(r+4)(I) ~= Omega^r(I)^2.

The recurrence proves that I has infinite projective dimension, so the
endomorphism algebra is not Iwanaga--Gorenstein.
"""

from __future__ import annotations

import json
import platform
from argparse import ArgumentParser
from itertools import combinations
from pathlib import Path

import qpa
from sympy import Matrix


PRIME = 3
EXPECTED_CATALOG_SIZE = 20
EXPECTED_NEGATIVE_SETS = 34
PROJECTIVE_INDICES = [4, 12, 13, 14, 18]
SYZYGY_BOUND = 8
GORENSTEIN_BOUND = 8
RELATION_BOUND = 24


def build_host():
    """Build the Jacobian algebra of the one-step-mutated D5 QP."""

    quiver = qpa.Quiver(
        ["c", "x", "y", "z", "t"],
        [
            ("c", "x", "a"),
            ("x", "z", "b"),
            ("c", "y", "d"),
            ("y", "z", "e"),
            ("z", "c", "f"),
            ("z", "t", "g"),
        ],
    )
    parent = qpa.PathAlgebra(qpa.Field.prime(PRIME), quiver)
    arrow = {name: parent.generator(name) for _, _, name in quiver.arrows}
    quotient = parent.quotient(
        [
            arrow["b"] * arrow["f"],
            arrow["f"] * arrow["a"],
            arrow["e"] * arrow["f"],
            arrow["f"] * arrow["d"],
            arrow["a"] * arrow["b"] + arrow["d"] * arrow["e"],
        ]
    )
    return quotient, qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def hom_matrix(modules) -> Matrix:
    return Matrix(
        [
            [len(source.hom_basis_to(target) or []) for target in modules]
            for source in modules
        ]
    )


def matrix_rows(matrix: Matrix) -> list[list[int]]:
    return [
        [int(matrix[row, column]) for column in range(matrix.cols)]
        for row in range(matrix.rows)
    ]


def doubled_recurrence(module) -> dict[str, object] | None:
    """Find Omega^(r+4)(module) ~= Omega^r(module)^2 through degree eight."""

    syzygies = [module]
    for degree in range(1, SYZYGY_BOUND + 1):
        syzygies.append(syzygies[-1].first_syzygy())
        if degree < 4:
            continue
        earlier = degree - 4
        previous = syzygies[earlier]
        current = syzygies[degree]
        if previous.is_zero or current.is_zero:
            continue
        doubled = qpa.MatrixModule.direct_sum([previous, previous])
        if (
            current.dimension_vector == doubled.dimension_vector
            and current.isomorphic_to(doubled)
        ):
            return {
                "earlier_degree": earlier,
                "later_degree": degree,
                "multiplicity": 2,
                "earlier_dimension": previous.dimension,
                "earlier_dimension_vector": list(previous.dimension_vector),
                "later_dimension": current.dimension,
                "later_dimension_vector": list(current.dimension_vector),
            }
    return None


def negative_omitted_sets(modules) -> tuple[Matrix, list[tuple[int, ...]]]:
    all_hom = hom_matrix(modules)
    assert int(all_hom.det(method="domain-ge")) == 1
    inverse = all_hom.inv()
    assert all(value.denominator == 1 for value in inverse)
    nonprojective = tuple(
        index for index, module in enumerate(modules) if not module.is_projective
    )
    negative = []
    for size in range(1, len(nonprojective) + 1):
        for omitted in combinations(nonprojective, size):
            determinant = int(inverse.extract(omitted, omitted).det(method="domain-ge"))
            if determinant == -1:
                negative.append(omitted)
    assert len(negative) == EXPECTED_NEGATIVE_SETS
    return all_hom, negative


def verify_record(modules, omitted: tuple[int, ...]) -> dict[str, object]:
    omitted_set = set(omitted)
    selected = [
        module for index, module in enumerate(modules) if index not in omitted_set
    ]
    converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
        selected, RELATION_BOUND
    )
    assert converted.quotient_algebra is not None
    assert converted.relations_may_be_incomplete is False
    endomorphism = converted.quotient_algebra
    assert endomorphism.gorenstein_dimension_bounded(GORENSTEIN_BOUND) is None

    witness = None
    for injective_index, injective in enumerate(
        endomorphism.indecomposable_injectives()
    ):
        recurrence = doubled_recurrence(injective)
        if recurrence is None:
            continue
        recurrence["injective_index"] = injective_index
        recurrence["injective_dimension_vector"] = list(injective.dimension_vector)
        witness = recurrence
        break
    assert witness is not None

    cartan = Matrix(
        [
            list(map(int, projective.dimension_vector))
            for projective in endomorphism.indecomposable_projectives()
        ]
    )
    assert int(cartan.det(method="domain-ge")) == -1
    return {
        "omitted_catalog_indices": list(omitted),
        "selected_rank": len(selected),
        "endomorphism_dimension": int(endomorphism.dimension()),
        "endomorphism_cartan": matrix_rows(cartan),
        "endomorphism_cartan_determinant": -1,
        "bounded_gorenstein_result_at_8": None,
        "right_injective_doubling_witness": witness,
        "conclusion": "one-sided self-injective dimension is infinite; not Iwanaga-Gorenstein",
    }


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    host_quotient, host = build_host()
    modules = host.all_indec_modules_of_length_at_most(6)
    assert len(modules) == EXPECTED_CATALOG_SIZE
    assert [
        index for index, module in enumerate(modules) if module.is_projective
    ] == PROJECTIVE_INDICES
    all_hom, negative = negative_omitted_sets(modules)
    records = [verify_record(modules, omitted) for omitted in negative]
    recurrence_counts: dict[str, int] = {}
    selected_rank_counts: dict[str, int] = {}
    for record in records:
        witness = record["right_injective_doubling_witness"]
        assert isinstance(witness, dict)
        key = f"{witness['earlier_degree']}->{witness['later_degree']}"
        recurrence_counts[key] = recurrence_counts.get(key, 0) + 1
        rank = str(record["selected_rank"])
        selected_rank_counts[rank] = selected_rank_counts.get(rank, 0) + 1

    result = {
        "schema": "cluster-tilted-d5-negative-gorenstein-screen-v1",
        "engine": {
            "api": "qpa Python binding (source-faithful Rust QPA port)",
            "qpa_port_commit": qpa.PORT_GIT_COMMIT,
            "python": platform.python_version(),
        },
        "field": f"GF({PRIME})",
        "module_side": "right modules",
        "host": {
            "presentation": "kQ/(bf,fa,ef,fd,ab+de), W=abf+def",
            "dimension": int(host_quotient.dimension()),
            "indecomposable_modules": len(modules),
            "projective_catalog_indices": PROJECTIVE_INDICES,
            "full_hom_determinant": int(all_hom.det(method="domain-ge")),
        },
        "negative_endomorphism_algebras": len(records),
        "selected_rank_distribution": selected_rank_counts,
        "endomorphism_dimension_range": [
            min(record["endomorphism_dimension"] for record in records),
            max(record["endomorphism_dimension"] for record in records),
        ],
        "doubling_recurrence_distribution": recurrence_counts,
        "all_have_cartan_determinant_minus_one": True,
        "all_have_right_injective_of_infinite_projective_dimension": True,
        "all_are_not_iwanaga_gorenstein": True,
        "records": records,
    }
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
