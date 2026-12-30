#!/usr/bin/env python3
"""Verify the complete GF(2) quadratic two-column construction stratum."""

from __future__ import annotations

import argparse
from collections import Counter
import importlib.metadata
import json
from pathlib import Path

import qpa


EDGES = ((1, 1, "x"), (1, 2, "a"), (2, 1, "b"), (2, 2, "y"), (2, 2, "u"))
EXPECTED_ESCAPE_PROFILE = (1, 1, 1, 0, 1, 1, 1, 0, 1)
EXPECTED_ESCAPE_CORNER_SPACES = (
    (0, 1, 2, 3, 4, 5, 6, 7),
    (0, 1, 4, 5),
    (0, 1, 6, 7),
)


def all_subspaces(dimension: int):
    subspaces = {frozenset({0})}
    for mask in range(1, 1 << (1 << dimension)):
        selected = [vector for vector in range(1, 1 << dimension) if mask & (1 << vector)]
        span = {0}
        for vector in selected:
            span |= {entry ^ vector for entry in tuple(span)}
        subspaces.add(frozenset(span))
    return sorted(subspaces, key=lambda space: (-len(space), tuple(sorted(space))))


def basis_of(space):
    basis = []
    span = {0}
    for vector in sorted(space):
        if vector not in span:
            basis.append(vector)
            span |= {entry ^ vector for entry in tuple(span)}
    return basis


def combination(terms, bits):
    selected = [term for index, term in enumerate(terms) if bits & (1 << index)]
    result = selected[0]
    for term in selected[1:]:
        result = result + term
    return result


def dim_vec(module):
    return tuple(int(str(entry)) for entry in module.dimension_vector)


def serialized(element):
    names = {3: "x", 4: "a", 5: "b", 6: "y", 7: "u"}
    return [
        [str(coefficient), " ".join(names[index] for index in indices)]
        for indices, coefficient in element.external_representation
    ]


def projective_vertices(projective):
    summands = projective.direct_sum_summands() or [projective]
    vertices = []
    for summand in summands:
        top = dim_vec(summand.top())
        assert sum(top) == 1
        vertices.append(top.index(1) + 1)
    return vertices


def component_as_quotient_element(algebra, component, vertex):
    raw_basis = algebra.right_projective_module([vertex]).canonical_basis()
    assert raw_basis is not None
    ordered_basis = [
        basis_vector
        for target in ("v1", "v2")
        for basis_vector in raw_basis
        if basis_vector.target_vertex.target == target
    ]
    result = algebra.zero()
    for coefficient, basis_vector in zip(component.basis_coefficients, ordered_basis):
        result = result + basis_vector.components[0].scale_left(coefficient)
    return result


def kernel_block(algebra, syzygy_degree):
    module = algebra.simple_modules()[0].nth_syzygy(syzygy_degree)
    cover = module.projective_cover()
    inclusion = cover.kernel_inclusion()
    vertices = projective_vertices(cover.source)
    projections = cover.source.direct_sum_projections()
    generators = []
    for generator in inclusion.source.minimal_generating_set():
        image = inclusion.image(generator)
        generators.append({
            "support": generator.support_vertices,
            "components": [
                serialized(component_as_quotient_element(algebra, projection.image(image), vertex))
                for vertex, projection in zip(vertices, projections)
            ],
        })
    return {"cover_vertices": vertices, "minimal_generators": generators}


def verify():
    field = qpa.Field.prime(2)
    parent = qpa.PathAlgebra(field, qpa.Quiver.indexed(2, list(EDGES)))
    g = {name: parent.generator(name) for _, _, name in EDGES}
    x, a, b, y, u = (g[name] for name in ("x", "a", "b", "y", "u"))
    core = [x*x+a*b, x*a+a*y, x*a+a*u, b*a+y*y, b*a+y*u]
    reverse_terms = [b*x, y*b, u*b]
    corner_terms = [b*a, u*y, u*u]
    subspaces = all_subspaces(3)
    assert len(subspaces) == 16

    profiles = Counter()
    finite_cases = 0
    escapes = []
    for reverse_space in subspaces:
        for corner_space in subspaces:
            relations = list(core)
            relations += [combination(reverse_terms, bits) for bits in basis_of(reverse_space)]
            relations += [combination(corner_terms, bits) for bits in basis_of(corner_space)]
            algebra = parent.quotient(relations)
            if not algebra.is_finite_dimensional:
                continue
            finite_cases += 1
            module = algebra.simple_modules()[0]
            marked = []
            tops = []
            dimensions = []
            for _ in range(9):
                top = dim_vec(module.top())
                marked.append(top[0])
                tops.append(top)
                dimensions.append(dim_vec(module))
                if sum(top) > 200:
                    break
                module = module.first_syzygy()
            profile = tuple(marked)
            profiles[profile] += 1
            if 0 in marked[3:]:
                escapes.append({
                    "reverse_space": sorted(reverse_space),
                    "corner_space": sorted(corner_space),
                    "algebra_dimension": int(algebra.dimension()),
                    "marked_profile": marked,
                    "projective_multiplicities": tops,
                    "syzygy_dimensions": dimensions,
                })

    assert finite_cases == 161
    assert len(escapes) == 3
    assert all(tuple(row["reverse_space"]) == (0,) for row in escapes)
    assert all(tuple(row["marked_profile"]) == EXPECTED_ESCAPE_PROFILE for row in escapes)
    assert tuple(sorted(tuple(row["corner_space"]) for row in escapes)) == tuple(sorted(EXPECTED_ESCAPE_CORNER_SPACES))

    representative = parent.quotient([
        x*x+a*b, x*a+a*y, x*a+a*u, b*a, y*y, y*u, u*y, u*u,
    ])
    omega_three = kernel_block(representative, 2)
    omega_four = kernel_block(representative, 3)
    marked_omega_four = [
        generator for generator in omega_four["minimal_generators"]
        if generator["support"] == [1]
    ]
    assert omega_three["cover_vertices"] == [1, 2, 2]
    assert len(omega_three["minimal_generators"]) == 4
    assert all(generator["support"] == [2] for generator in omega_three["minimal_generators"])
    assert marked_omega_four == [{
        "support": [1],
        "components": [[['1 mod 2', 'y b x']], [], [], []],
    }]

    corrected = parent.quotient([
        x*x+a*b, x*a+a*y, x*a+a*u, b*a, y*y, y*u, u*y, u*u, u*b*x,
    ])
    corrected_omega_three = kernel_block(corrected, 2)
    marked_corrected = [
        generator for generator in corrected_omega_three["minimal_generators"]
        if generator["support"] == [1]
    ]
    assert marked_corrected == [{
        "support": [1],
        "components": [[['1 mod 2', 'x x']], [], [['1 mod 2', 'b x']]],
    }]
    return {
        "total_quadratic_relation_subspace_cases": len(subspaces) ** 2,
        "finite_dimensional_cases": finite_cases,
        "cases_with_a_marked_zero_through_degree_8": len(escapes),
        "escape_cases": escapes,
        "representative_matrix_blocks": {
            "omega_three": omega_three,
            "omega_four_marked_generators": marked_omega_four,
            "omega_three_after_adding_u_b_x": corrected_omega_three,
        },
        "marked_profile_histogram": [
            {"profile": list(profile), "count": count}
            for profile, count in sorted(profiles.items())
        ],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/syzygy-dynamics-counterexamples/two-column-matrix-strata.json"),
    )
    args = parser.parse_args()
    payload = {
        "engine": "qpa Python binding backed by qpa-rust",
        "qpa_version": importlib.metadata.version("qpa-rust"),
        "field": "GF(2)",
        "module_side": "right",
        "path_convention": "traversal order",
        "stratum": verify(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
