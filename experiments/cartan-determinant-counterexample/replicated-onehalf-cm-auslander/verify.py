#!/usr/bin/env python3
"""Verify the CM-Auslander orientation of a four-layer replicated algebra."""

from __future__ import annotations

import json
from argparse import ArgumentParser
from pathlib import Path

import qpa
from sympy import Matrix


CHARACTERISTIC = 3
EXPECTED_GORENSTEIN_DIMENSIONS = (1, 2, 4, 5)


def build_replicated(m: int):
    """Build the m-replicate of k(loop -> sink)/(loop^2)."""

    vertices = [name for i in range(m + 1) for name in (f"u{i}", f"v{i}")]
    arrows = []
    for i in range(m + 1):
        arrows.extend(
            [
                (f"u{i}", f"u{i}", f"x{i}"),
                (f"u{i}", f"v{i}", f"y{i}"),
            ]
        )
    for i in range(m):
        arrows.append((f"v{i}", f"u{i + 1}", f"z{i}"))

    quiver = qpa.Quiver(vertices, arrows)
    parent = qpa.PathAlgebra(qpa.Field.prime(CHARACTERISTIC), quiver)
    x = [parent.generator(f"x{i}") for i in range(m + 1)]
    y = [parent.generator(f"y{i}") for i in range(m + 1)]
    z = [parent.generator(f"z{i}") for i in range(m)]
    relations = [arrow * arrow for arrow in x]
    for i in range(m):
        relations.extend(
            [
                z[i] * y[i + 1],
                y[i] * z[i] * x[i + 1] - x[i] * y[i] * z[i],
            ]
        )
    for i in range(m - 1):
        relations.append(z[i] * x[i + 1] * y[i + 1] * z[i + 1])

    quotient = parent.quotient(relations)
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    return quotient, algebra


def is_in_add(modules, candidate) -> bool:
    if candidate.is_zero:
        return True
    parts = [candidate] if candidate.is_indecomposable else candidate.decompose()
    return all(
        part.is_projective or any(part.isomorphic_to(old) for old in modules)
        for part in parts
    )


def add_new_indecomposable(modules, candidate) -> bool:
    if candidate.is_zero or candidate.is_projective:
        return False
    assert candidate.is_indecomposable
    if any(candidate.isomorphic_to(old) for old in modules):
        return False
    modules.append(candidate)
    return True


def extension_middle(quotient_module, submodule, representative):
    extension = quotient_module.ext1(submodule)
    pushout = extension.syzygy_inclusion.push_out_with(representative)
    assert pushout is not None
    return pushout[0].range


def extension_closure(modules, gorenstein_dimension: int):
    changed = True
    while changed:
        changed = False
        old = list(modules)
        for quotient_module in old:
            for submodule in old:
                extension = quotient_module.ext1(submodule)
                assert extension.dimension <= 1
                for representative in extension.basis:
                    middle = extension_middle(
                        quotient_module, submodule, representative
                    )
                    parts = [middle] if middle.is_indecomposable else middle.decompose()
                    for part in parts:
                        if part.is_projective:
                            continue
                        assert part.is_nth_syzygy(gorenstein_dimension)
                        changed |= add_new_indecomposable(modules, part)
    return modules


def hom_matrix(modules) -> Matrix:
    return Matrix(
        [
            [len(source.hom_basis_to(target) or []) for target in modules]
            for source in modules
        ]
    )


def stable_hom_matrix(modules) -> Matrix:
    return Matrix(
        [
            [
                len(source.hom_basis_to(target) or [])
                - len(source.hom_factoring_through_projectives_to(target))
                for target in modules
            ]
            for source in modules
        ]
    )


def integer_rows(matrix: Matrix) -> list[list[int]]:
    return [[int(value) for value in matrix.row(index)] for index in range(matrix.rows)]


def cm_candidates(quotient, m: int, gorenstein_dimension: int):
    seeds = []
    for layer in range(m + 1):
        dimension_vector = [0] * (2 * (m + 1))
        dimension_vector[2 * layer] = 1
        dimension_vector[2 * layer + 1] = 1
        stalk = quotient.module_from_integer_matrices(
            dimension_vector, [(f"y{layer}", [[1]])]
        )
        candidate = stalk.nth_syzygy(m + 3)
        assert candidate.is_indecomposable
        assert candidate.is_nth_syzygy(gorenstein_dimension)
        assert candidate.first_syzygy().isomorphic_to(candidate)
        add_new_indecomposable(seeds, candidate)

    candidates = extension_closure(seeds, gorenstein_dimension)
    for candidate in candidates:
        assert candidate.is_nth_syzygy(gorenstein_dimension)
        assert candidate.first_syzygy().isomorphic_to(candidate)

    # Recheck closure after the catalog has stabilized.
    for quotient_module in candidates:
        for submodule in candidates:
            extension = quotient_module.ext1(submodule)
            assert extension.dimension <= 1
            for representative in extension.basis:
                assert is_in_add(
                    candidates,
                    extension_middle(quotient_module, submodule, representative),
                )
    return candidates


def simple_projective_dimensions(base, hom: Matrix) -> list[int]:
    dimensions = []
    for simple in range(1, len(base) + 1):
        index = simple - 1
        if all(
            hom[source, index] == (1 if source == index else 0)
            for source in range(len(base))
        ):
            dimensions.append(0)
            continue
        resolution = qpa.MatrixModule.projective_resolution_of_simple_module_over_endo(
            base, simple, 7
        )
        assert isinstance(resolution.projective_dimension, int)
        dimensions.append(resolution.projective_dimension)
    return dimensions


def verify_layer(m: int) -> tuple[dict[str, object], list]:
    quotient, algebra = build_replicated(m)
    dimension = int(quotient.dimension())
    cartan = algebra.cartan_matrix()
    cartan_determinant = int(Matrix(cartan).det(method="domain-ge"))
    gorenstein_dimension = quotient.gorenstein_dimension_bounded(8)
    assert dimension == 10 * m + 5
    assert cartan_determinant == 2 ** (m + 1)
    assert gorenstein_dimension == EXPECTED_GORENSTEIN_DIMENSIONS[m]

    candidates = cm_candidates(quotient, m, gorenstein_dimension)
    assert len(candidates) == (m + 1) * (m + 2) // 2
    projectives = list(quotient.indecomposable_projectives())
    base = [*projectives, *candidates]
    hom = hom_matrix(base)
    stable_hom = stable_hom_matrix(candidates)
    ext_dimensions = [
        [source.ext1(target).dimension for target in candidates]
        for source in candidates
    ]
    assert max(max(row) for row in ext_dimensions) <= 1
    assert int(hom.det(method="domain-ge")) == 1

    return (
        {
            "replication_index": m,
            "host_dimension": dimension,
            "host_cartan_matrix": cartan,
            "host_cartan_determinant": cartan_determinant,
            "gorenstein_dimension": gorenstein_dimension,
            "indecomposable_projectives": len(projectives),
            "nonprojective_cm_candidates": len(candidates),
            "nonprojective_cm_dimension_vectors": [
                list(module.dimension_vector) for module in candidates
            ],
            "stable_hom_matrix": integer_rows(stable_hom),
            "ext1_dimension_matrix": ext_dimensions,
            "cm_generator_hom_matrix": integer_rows(hom),
            "cm_auslander_cartan_determinant": int(
                hom.det(method="domain-ge")
            ),
        },
        base,
    )


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    layers = []
    final_base = None
    for m in range(4):
        layer, base = verify_layer(m)
        layers.append(layer)
        final_base = base

    assert final_base is not None
    final_hom = Matrix(layers[-1]["cm_generator_hom_matrix"])
    projective_dimensions = simple_projective_dimensions(final_base, final_hom)
    assert projective_dimensions == [5, 5, 4, 3, 2, 2, 2, 0] + [2] * 10

    result = {
        "schema": "replicated-onehalf-cm-auslander-v1",
        "qpa_port_commit": qpa.PORT_GIT_COMMIT,
        "field": f"GF({CHARACTERISTIC})",
        "module_side": "right modules",
        "presentation_convention": "QPA left-to-right path multiplication",
        "base_algebra": "k(loop x at u, arrow y:u->v)/(x^2)",
        "layers": layers,
        "four_layer_cm_auslander_simple_projective_dimensions": (
            projective_dimensions
        ),
        "four_layer_cm_auslander_global_dimension": max(projective_dimensions),
    }
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
