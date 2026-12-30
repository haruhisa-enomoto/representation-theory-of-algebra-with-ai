#!/usr/bin/env python3
"""Verify the first Xi-style Extension-Conjecture funnel near-miss.

Products use traversal order and modules are right modules.  Both algebras
are defined with all paths of length five as relations.  The Q case uses the
Xi--Zhang corner for F(T)=T^2 at lambda=2.  The GF(2) case uses lambda=1,
where F'(T)=0 and h_lambda=h_(F(lambda)).
"""

from __future__ import annotations

import argparse
import importlib.metadata
import json
from pathlib import Path

import qpa


EDGES = (
    (1, 1, "a"),
    (1, 2, "b"),
    (2, 1, "c"),
    (2, 2, "x0"),
    (2, 2, "x1"),
    (2, 2, "x2"),
)
EXPECTED = {
    "Q": {
        "dimension": 26,
        "tops": ((1, 0), (1, 1), (1, 2), (1, 3), (4, 4)),
        "syzygy_dimensions": ((1, 0), (5, 3), (12, 6), (16, 9), (23, 12)),
    },
    "GF(2)": {
        "dimension": 28,
        "tops": ((1, 0), (1, 1), (1, 2), (1, 3), (2, 4)),
        "syzygy_dimensions": ((1, 0), (6, 3), (13, 6), (18, 9), (25, 12)),
    },
}


def serialized(element):
    names = {3: "a", 4: "b", 5: "c", 6: "x0", 7: "x1", 8: "x2"}
    rows = []
    for indices, coefficient in element.external_representation:
        if len(indices) == 1 and indices[0] <= 2:
            word = f"e{indices[0]}"
        else:
            word = " ".join(names[index] for index in indices)
        rows.append([str(coefficient), word])
    return rows


def projective_vertices(projective):
    summands = projective.direct_sum_summands() or [projective]
    vertices = []
    for summand in summands:
        top = tuple(int(str(entry)) for entry in summand.top().dimension_vector)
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
    coefficients = component.basis_coefficients
    assert len(coefficients) == len(ordered_basis)
    result = algebra.zero()
    for coefficient, basis_vector in zip(coefficients, ordered_basis):
        result = result + basis_vector.components[0].scale_left(coefficient)
    return result


def minimal_kernel_block(algebra, syzygy_degree):
    module = list(algebra.simple_modules())[0].nth_syzygy(syzygy_degree)
    cover = module.projective_cover()
    inclusion = cover.kernel_inclusion()
    kernel = inclusion.source
    vertices = projective_vertices(cover.source)
    projections = cover.source.direct_sum_projections()
    rows = []
    for generator in kernel.minimal_generating_set():
        image = inclusion.image(generator)
        rows.append({
            "support": generator.support_vertices,
            "components": [
                serialized(
                    component_as_quotient_element(
                        algebra, projection.image(image), vertex
                    )
                )
                for vertex, projection in zip(vertices, projections)
            ],
        })
    return {"cover_vertices": vertices, "minimal_generators": rows}


def omega4_marked_generators(algebra):
    block = minimal_kernel_block(algebra, 3)
    assert block["cover_vertices"] == [1, 2, 2, 2]
    return [
        generator["components"]
        for generator in block["minimal_generators"]
        if generator["support"] == [1]
    ]


def paths(parent, length):
    generators = {name: parent.generator(name) for _, _, name in EDGES}
    rows = [(start, end, generators[name]) for start, end, name in EDGES]
    for _ in range(1, length):
        rows = [
            (start, edge_end, element * generators[name])
            for start, end, element in rows
            for edge_start, edge_end, name in EDGES
            if end == edge_start
        ]
    return [element for _, _, element in rows]


def dim_vec(module):
    return tuple(int(str(entry)) for entry in module.dimension_vector)


def verify(field, field_name):
    parent = qpa.PathAlgebra(field, qpa.Quiver.indexed(2, list(EDGES)))
    g = {name: parent.generator(name) for _, _, name in EDGES}
    a, b, c, x0, x1, x2 = (
        g[name] for name in ("a", "b", "c", "x0", "x1", "x2")
    )
    corner_relations = [
        x1 * x0,
        x1 * x1,
        x1 * x2,
        x2 * x2,
        x0 * x0,
        x0 * x1 + x2 * x0,
        x0 * x2 + x2 * x1,
    ]
    if field_name == "Q":
        w = (
            x0
            + x1.scale_left(field.element(2))
            + x2.scale_left(field.element(4))
        )
        w_next = (
            x0
            + x1.scale_left(field.element(4))
            + x2.scale_left(field.element(16))
        )
    else:
        w = x0 + x1 + x2
        w_next = w
    relations = corner_relations + [
        a * a + b * c,
        a * b + b * w,
        c * b + w * w,
        b * w_next,
    ]
    relations.extend(paths(parent, 5))
    algebra = parent.quotient(relations)
    module = list(algebra.simple_modules())[0]
    tops = []
    dimensions = []
    for _ in range(5):
        tops.append(dim_vec(module.top()))
        dimensions.append(dim_vec(module))
        module = module.first_syzygy()
    row = {
        "field": field_name,
        "algebra_dimension": int(algebra.dimension()),
        "projective_multiplicities_0_to_4": tops,
        "marked_self_ext_dimensions_0_to_4": [top[0] for top in tops],
        "syzygy_dimension_vectors_0_to_4": dimensions,
        "marked_minimal_omega4_generators_in_degree_three_cover": (
            omega4_marked_generators(algebra)
        ),
    }
    if field_name == "GF(2)":
        row["minimal_kernel_blocks_for_omega2_through_omega4"] = [
            minimal_kernel_block(algebra, degree) for degree in range(1, 4)
        ]
    expected = EXPECTED[field_name]
    assert row["algebra_dimension"] == expected["dimension"]
    assert tuple(tops) == expected["tops"]
    assert tuple(dimensions) == expected["syzygy_dimensions"]
    assert len(row["marked_minimal_omega4_generators_in_degree_three_cover"]) == tops[4][0]
    if field_name == "GF(2)":
        w_component = [
            ['1 mod 2', 'x0'],
            ['1 mod 2', 'x1'],
            ['1 mod 2', 'x2'],
        ]
        assert row["marked_minimal_omega4_generators_in_degree_three_cover"] == [
            [[['1 mod 2', 'a']], [], [], []],
            [[], [['1 mod 2', 'c a']], [], []],
        ]
        assert row["minimal_kernel_blocks_for_omega2_through_omega4"] == [
            {
                "cover_vertices": [1, 2],
                "minimal_generators": [
                    {"support": [1], "components": [[["1 mod 2", "a"]], [["1 mod 2", "c"]]]},
                    {"support": [2], "components": [[["1 mod 2", "b"]], []]},
                    {"support": [2], "components": [[], w_component]},
                ],
            },
            {
                "cover_vertices": [1, 2, 2],
                "minimal_generators": [
                    {"support": [1], "components": [[], [["1 mod 2", "c a"]], []]},
                    {"support": [2], "components": [[["1 mod 2", "b"]], [], []]},
                    {"support": [2], "components": [[], w_component, []]},
                    {"support": [2], "components": [[], [], w_component]},
                ],
            },
            {
                "cover_vertices": [1, 2, 2, 2],
                "minimal_generators": [
                    {"support": [1], "components": [[["1 mod 2", "a"]], [], [], []]},
                    {"support": [1], "components": [[], [["1 mod 2", "c a"]], [], []]},
                    {"support": [2], "components": [[["1 mod 2", "b"]], [], [], []]},
                    {"support": [2], "components": [[], w_component, [], []]},
                    {"support": [2], "components": [[], [], w_component, []]},
                    {"support": [2], "components": [[], [], [], w_component]},
                ],
            },
        ]
    return row


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(
            "data/syzygy-dynamics-counterexamples/xi-funnel-near-miss.json"
        ),
    )
    args = parser.parse_args()
    payload = {
        "engine": "qpa Python binding backed by qpa-rust",
        "qpa_version": importlib.metadata.version("qpa-rust"),
        "module_side": "right",
        "path_convention": "traversal order",
        "truncation_relation": "all paths of length five",
        "checks": [
            verify(qpa.Field.rational(), "Q"),
            verify(qpa.Field.prime(2), "GF(2)"),
        ],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
