#!/usr/bin/env python3
"""Verify the finite module calculations in arXiv:2608.09777v1.

The paper composes paths right-to-left. QPA writes paths in traversal order, so
``a1 o b1`` in the paper is encoded below as ``b1 * a1``. All modules are
finite-dimensional right modules and QPA uses row-vector arrow actions.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import qpa


def coordinate_tuple(element: object) -> tuple[str, ...]:
    return tuple(str(value) for value in element.coordinates)


def hom_data(source: object, target: object) -> dict[str, int]:
    hom_dimension = len(source.hom_basis_to(target))
    projective_factor_dimension = len(
        source.hom_factoring_through_projectives_to(target)
    )
    return {
        "hom_dimension": hom_dimension,
        "projective_factor_dimension": projective_factor_dimension,
        "stable_hom_dimension": hom_dimension - projective_factor_dimension,
    }


def stable_end_data(module: object) -> tuple[dict[str, object], str]:
    quotient = module.stable_endomorphism_quotient().range
    basis = quotient.basis_elements
    one_coordinates = coordinate_tuple(quotient.one())
    basis_coordinates = [coordinate_tuple(item) for item in basis]
    assert one_coordinates in basis_coordinates

    radical_basis = [
        item for item in basis if coordinate_tuple(item) != one_coordinates
    ]
    for item in radical_basis:
        assert quotient.multiply(item, item).is_zero

    if quotient.dimension == 2:
        assert len(radical_basis) == 1
        algebra_type = "F2[rho]/(rho^2)"
    elif quotient.dimension == 4:
        assert len(radical_basis) == 3
        nonzero_products: list[tuple[str, ...]] = []
        for left_index, left in enumerate(radical_basis):
            for right_index, right in enumerate(radical_basis):
                product = quotient.multiply(left, right)
                reverse_product = quotient.multiply(right, left)
                assert coordinate_tuple(product) == coordinate_tuple(reverse_product)
                if left_index != right_index and not product.is_zero:
                    nonzero_products.append(coordinate_tuple(product))
        assert len(nonzero_products) == 2
        assert len(set(nonzero_products)) == 1
        socle_coordinates = nonzero_products[0]
        socle_element = next(
            item
            for item in radical_basis
            if coordinate_tuple(item) == socle_coordinates
        )
        for item in radical_basis:
            assert quotient.multiply(socle_element, item).is_zero
            assert quotient.multiply(item, socle_element).is_zero
        algebra_type = "F2[x,y]/(x^2,y^2)"
    else:
        raise AssertionError(f"unexpected stable endomorphism dimension {quotient.dimension}")

    table = [
        [
            list(coordinate_tuple(quotient.multiply(left, right)))
            for right in basis
        ]
        for left in basis
    ]
    return (
        {
            "dimension": quotient.dimension,
            "basis_coordinates": [list(item) for item in basis_coordinates],
            "one_coordinates": list(one_coordinates),
            "multiplication_table": table,
        },
        algebra_type,
    )


def verify() -> dict[str, object]:
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(
        [f"v{i}" for i in range(1, 6)],
        [
            ("v2", "v1", "a1"),
            ("v1", "v2", "b1"),
            ("v3", "v2", "a2"),
            ("v2", "v3", "b2"),
            ("v4", "v3", "a3"),
            ("v3", "v4", "b3"),
            ("v5", "v4", "a4"),
            ("v4", "v5", "b4"),
        ],
    )
    path_algebra = qpa.PathAlgebra(field, quiver)
    generators = {
        name: path_algebra.generator(name)
        for name in [f"a{i}" for i in range(1, 5)]
        + [f"b{i}" for i in range(1, 5)]
    }
    relations = [
        generators["b1"] * generators["a1"],
        *[
            generators[f"a{i}"] * generators[f"b{i}"]
            + generators[f"b{i + 1}"] * generators[f"a{i + 1}"]
            for i in range(1, 4)
        ],
        generators["a4"] * generators["b4"],
    ]
    algebra = path_algebra.quotient(relations)
    assert algebra.dimension() == "35"

    module_m = algebra.module_from_integer_matrices(
        [2, 2, 2, 1, 0],
        [
            ("a1", [[0, 1], [0, 1]]),
            ("b1", [[1, 1], [0, 0]]),
            ("a2", [[1, 0], [0, 0]]),
            ("b2", [[0, 1], [0, 0]]),
            ("a3", [[0, 1]]),
            ("b3", [[1], [0]]),
        ],
    )
    module_m_nu = algebra.module_from_integer_matrices(
        [0, 1, 2, 2, 2],
        [
            ("a2", [[1], [0]]),
            ("b2", [[0, 1]]),
            ("a3", [[0, 1], [0, 0]]),
            ("b3", [[1, 0], [0, 0]]),
            ("a4", [[1, 1], [0, 0]]),
            ("b4", [[0, 1], [0, 1]]),
        ],
    )
    omega_m = module_m.first_syzygy()
    omega2_m = omega_m.first_syzygy()
    assert module_m.is_indecomposable
    assert omega_m.isomorphic_to(module_m_nu)
    assert omega2_m.isomorphic_to(module_m)

    hom_m_m = hom_data(module_m, module_m)
    hom_omega_m = hom_data(omega_m, module_m)
    hom_m_omega = hom_data(module_m, omega_m)
    assert hom_m_m == {
        "hom_dimension": 3,
        "projective_factor_dimension": 1,
        "stable_hom_dimension": 2,
    }
    assert hom_omega_m["stable_hom_dimension"] == 0
    assert hom_m_omega["stable_hom_dimension"] == 0
    stable_end_m, stable_end_m_type = stable_end_data(module_m)
    assert stable_end_m_type == "F2[rho]/(rho^2)"

    ar_sequence = omega_m.almost_split_sequence()
    assert ar_sequence is not None
    ar_inclusion, ar_projection = ar_sequence
    module_a = ar_inclusion.range
    assert ar_inclusion.source.isomorphic_to(module_m)
    assert ar_projection.range.isomorphic_to(omega_m)

    ext_m_a = module_m.ext1(module_a)
    assert ext_m_a.dimension == 1
    pushout = ext_m_a.syzygy_inclusion.push_out_with(ext_m_a.basis[0])
    assert pushout is not None
    extension_inclusion = pushout[0]
    module_b = extension_inclusion.range
    assert extension_inclusion.is_injective
    assert extension_inclusion.cokernel().isomorphic_to(module_m)

    stable_hom_omega_a = hom_data(omega_m, module_a)
    stable_hom_omega_b = hom_data(omega_m, module_b)
    stable_hom_b_omega = hom_data(module_b, omega_m)
    assert stable_hom_omega_a["stable_hom_dimension"] == 1
    assert stable_hom_omega_b["stable_hom_dimension"] == 0
    assert stable_hom_b_omega["stable_hom_dimension"] == 0

    stable_end_a, stable_end_a_type = stable_end_data(module_a)
    stable_end_b, stable_end_b_type = stable_end_data(module_b)
    assert stable_end_a_type == "F2[rho]/(rho^2)"
    assert stable_end_b_type == "F2[x,y]/(x^2,y^2)"
    assert module_a.is_indecomposable
    assert module_b.is_indecomposable
    assert module_a.first_syzygy().first_syzygy().isomorphic_to(module_a)
    assert module_b.first_syzygy().first_syzygy().isomorphic_to(module_b)

    return {
        "status": "verified-computationally",
        "field": "GF(2)",
        "module_side": "right",
        "path_convention": "QPA traversal order; paper composites reversed",
        "algebra_dimension": 35,
        "M": {
            "dimension_vector": module_m.dimension_vector,
            "indecomposable": True,
            "omega_dimension_vector": omega_m.dimension_vector,
            "omega_is_M_nu": True,
            "omega2_is_M": True,
            "hom_M_M": hom_m_m,
            "hom_omega_M": hom_omega_m,
            "hom_M_omega": hom_m_omega,
            "stable_endomorphism_type": stable_end_m_type,
            "stable_endomorphism_data": stable_end_m,
        },
        "A": {
            "dimension_vector": module_a.dimension_vector,
            "indecomposable": True,
            "omega2_is_A": True,
            "stable_hom_omega_A": stable_hom_omega_a,
            "stable_endomorphism_type": stable_end_a_type,
            "stable_endomorphism_data": stable_end_a,
        },
        "B": {
            "dimension_vector": module_b.dimension_vector,
            "indecomposable": True,
            "omega2_is_B": True,
            "ext1_M_A_dimension": ext_m_a.dimension,
            "stable_hom_omega_B": stable_hom_omega_b,
            "stable_hom_B_omega": stable_hom_b_omega,
            "stable_endomorphism_type": stable_end_b_type,
            "stable_endomorphism_data": stable_end_b,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    result = verify()
    serialized = json.dumps(result, indent=2) + "\n"
    if args.output is None:
        print(serialized, end="")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(serialized, encoding="utf-8")
        print(f"verified: {args.output}")


if __name__ == "__main__":
    main()
