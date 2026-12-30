#!/usr/bin/env python3
"""Exhaust the GF(4) embedding cell P2 -> P1 on v2-transport."""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    isomorphism_type_index,
    mutually_orthogonal,
    self_orthogonal_closure,
)


M2_MATRICES = [
    [
        [0, 1, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 1],
        [0, 0, 0, 0, 0, 0],
    ],
    [[0, 0], [1, 0], [0, 1], [0, 1], [0, 0], [0, 0]],
    [[0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0]],
]


def build():
    field = qpa.Field.extension(2, 2)
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["v1", "v2"],
            [("v1", "v1", "a"), ("v1", "v2", "c"), ("v2", "v1", "d")],
        ),
    )
    a, c, d = (parent.generator(name) for name in "acd")
    algebra = parent.quotient([a * a, d * c * d * c, d * c - d * a * c])
    return field, algebra


def end_data(module):
    end = module.endomorphism_algebra()
    radical = len(end.radical_basis_matrices)
    return [end.dimension, radical, end.dimension - radical]


def linear_combination(zero, basis, coefficients):
    result = zero
    for mapping, coefficient in zip(basis, coefficients):
        result = result.add(mapping.scale(coefficient))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    field, algebra = build()
    scalars = [
        field.element(0),
        field.element(1),
        field.primitive_element(),
        field.element_from_coefficients([1, 1]),
    ]
    m1 = algebra.module_from_integer_matrices(
        [2, 0], [("a", [[0, 1], [0, 0]])]
    )
    m2 = algebra.module_from_integer_matrices(
        [6, 2], list(zip("acd", M2_MATRICES))
    )
    m1_closure = self_orthogonal_closure(m1, 100, 600)
    m2_closure = self_orthogonal_closure(m2, 100, 600)
    if m1_closure.status != "certified" or m2_closure.status != "certified":
        raise RuntimeError("the explicit pair did not certify over GF(4)")
    if not mutually_orthogonal(m1, m1_closure, m2, m2_closure):
        raise RuntimeError("the explicit pair lost mutual orthogonality over GF(4)")

    p1, p2 = algebra.indecomposable_projectives()
    hom_basis = p2.hom_basis_to(p1)
    if len(hom_basis) != 4:
        raise RuntimeError("unexpected Hom(P2,P1) dimension")
    zero = p2.zero_map_to(p1)
    cokernels = []
    representatives = []
    injective_maps = 0
    for coefficients in itertools.product(scalars, repeat=len(hom_basis)):
        mapping = linear_combination(zero, hom_basis, coefficients)
        if not mapping.is_injective:
            continue
        injective_maps += 1
        module = mapping.cokernel()
        if isomorphism_type_index(cokernels, module) is not None:
            continue
        cokernels.append(module)
        representatives.append(
            [coefficient.coefficients for coefficient in coefficients]
        )
    if injective_maps != 240 or len(cokernels) != 2:
        raise RuntimeError("unexpected embedding-cell orbit counts")
    known_index = isomorphism_type_index(cokernels, m2)
    if known_index is None:
        raise RuntimeError("the known M2 cokernel is missing")

    rows = []
    for index, module in enumerate(cokernels):
        ext1 = module.ext1(module).dimension
        row = {
            "position": index,
            "representative_coefficients": representatives[index],
            "dimension_vector": module.dimension_vector,
            "indecomposable": module.is_indecomposable,
            "projective_dimension": module.projective_dimension(3),
            "endomorphism": end_data(module) if module.is_indecomposable else None,
            "self_ext1": ext1,
            "mutually_ext_orthogonal_with_M1": module.ext1(m1).dimension == 0
            and m1.ext1(module).dimension == 0,
            "mutually_ext_orthogonal_with_M2": module.ext1(m2).dimension == 0
            and m2.ext1(module).dimension == 0,
            "is_M2": index == known_index,
        }
        rows.append(row)
    rigid = [row for row in rows if row["indecomposable"] and row["self_ext1"] == 0]
    if len(rigid) != 1 or not rigid[0]["is_M2"]:
        raise RuntimeError("the rigid embedding-cell type is not uniquely M2")

    result = {
        "field": "GF(4)",
        "module_side": "right",
        "rank": 2,
        "algebra_dimension": int(algebra.dimension()),
        "presentation": {
            "arrows": ["a:v1->v1", "c:v1->v2", "d:v2->v1"],
            "relations": ["aa", "dcdc", "dc-dac"],
        },
        "explicit_pair": {
            "dimension_vectors": [m1.dimension_vector, m2.dimension_vector],
            "closure_statuses": [m1_closure.status, m2_closure.status],
            "mutually_orthogonal_all_degrees": True,
            "endomorphisms": [end_data(m1), end_data(m2)],
        },
        "presentation_cell": {
            "source": "P2",
            "target": "P1",
            "hom_dimension": len(hom_basis),
            "maps": len(scalars) ** len(hom_basis),
            "injective_maps": injective_maps,
            "cokernel_isomorphism_types": len(cokernels),
            "indecomposable_rigid_types": len(rigid),
            "known_M2_index": known_index,
            "rows": rows,
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
