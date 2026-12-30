#!/usr/bin/env python3
"""Screen the three-vertex cyclic one-binomial stratum for CDC witnesses.

Ordinary Python enumerates and canonicalizes presentations.  QPA constructs
every quotient algebra and computes its Cartan matrix and, only when the
determinant is -1, the simple-module resolutions.
"""

from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa


VERTEX_COUNT = 3
TRUNCATIONS = (3, 4)


def permutations():
    return tuple(itertools.permutations(range(VERTEX_COUNT)))


PERMUTATIONS = permutations()


def connected(arrows):
    seen = {0}
    stack = [0]
    while stack:
        vertex = stack.pop()
        for source, target in arrows:
            if source == vertex:
                neighbor = target
            elif target == vertex:
                neighbor = source
            else:
                continue
            if neighbor not in seen:
                seen.add(neighbor)
                stack.append(neighbor)
    return len(seen) == VERTEX_COUNT


def has_directed_cycle(arrows):
    adjacency = [[] for _ in range(VERTEX_COUNT)]
    for source, target in arrows:
        adjacency[source].append(target)
    state = [0] * VERTEX_COUNT

    def visit(vertex):
        state[vertex] = 1
        for target in adjacency[vertex]:
            if state[target] == 1:
                return True
            if state[target] == 0 and visit(target):
                return True
        state[vertex] = 2
        return False

    return any(
        state[vertex] == 0 and visit(vertex)
        for vertex in range(VERTEX_COUNT)
    )


def paths_of_length(arrows, length):
    paths = [tuple(arrow) for arrow in arrows]
    for _ in range(1, length):
        paths = [
            path + (target,)
            for path in paths
            for source, target in arrows
            if path[-1] == source
        ]
    return paths


def relation_pairs(arrows, truncation):
    paths = list(
        itertools.chain.from_iterable(
            paths_of_length(arrows, length)
            for length in range(2, truncation)
        )
    )
    return [
        (left, right)
        for index, left in enumerate(paths)
        for right in paths[index + 1 :]
        if (left[0], left[-1]) == (right[0], right[-1])
    ]


def transformed_signature(arrows, left, right, permutation, opposite):
    if opposite:
        arrows = [(target, source) for source, target in arrows]
        left = tuple(reversed(left))
        right = tuple(reversed(right))
    transformed_arrows = tuple(
        sorted((permutation[source], permutation[target]) for source, target in arrows)
    )
    transformed_paths = sorted(
        tuple(permutation[vertex] for vertex in path)
        for path in (left, right)
    )
    return transformed_arrows, transformed_paths[0], transformed_paths[1]


def canonical_signature(arrows, left, right, include_opposite):
    return min(
        transformed_signature(
            arrows,
            left,
            right,
            permutation,
            opposite,
        )
        for opposite in ((False, True) if include_opposite else (False,))
        for permutation in PERMUTATIONS
    )


def presentations(truncation, include_opposite):
    possible_arrows = tuple(
        (source, target)
        for source in range(VERTEX_COUNT)
        for target in range(VERTEX_COUNT)
        if source != target
    )
    signatures = set()
    raw = 0
    for mask in range(1, 1 << len(possible_arrows)):
        arrows = tuple(
            arrow
            for index, arrow in enumerate(possible_arrows)
            if mask >> index & 1
        )
        if not connected(arrows) or not has_directed_cycle(arrows):
            continue
        for left, right in relation_pairs(arrows, truncation):
            raw += 1
            signatures.add(
                canonical_signature(
                    arrows,
                    left,
                    right,
                    include_opposite,
                )
            )
    return raw, sorted(signatures)


def path_element(parent, arrow_generators, vertex_path):
    answer = arrow_generators[(vertex_path[0], vertex_path[1])]
    for source, target in itertools.pairwise(vertex_path[1:]):
        answer = answer * arrow_generators[(source, target)]
    return answer


def build(signature, truncation):
    arrows, left, right = signature
    named_arrows = [
        (f"v{source}", f"v{target}", f"a{index}")
        for index, (source, target) in enumerate(arrows)
    ]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(
            [f"v{vertex}" for vertex in range(VERTEX_COUNT)],
            named_arrows,
        ),
    )
    arrow_generators = {
        arrow: parent.generator(f"a{index}")
        for index, arrow in enumerate(arrows)
    }
    relations = [
        path_element(parent, arrow_generators, left)
        + path_element(parent, arrow_generators, right)
    ]
    relations.extend(
        path_element(parent, arrow_generators, path)
        for path in paths_of_length(arrows, truncation)
    )
    return parent.quotient(relations)


def determinant(matrix):
    assert len(matrix) == 3 and all(len(row) == 3 for row in matrix)
    return (
        matrix[0][0]
        * (matrix[1][1] * matrix[2][2] - matrix[1][2] * matrix[2][1])
        - matrix[0][1]
        * (matrix[1][0] * matrix[2][2] - matrix[1][2] * matrix[2][0])
        + matrix[0][2]
        * (matrix[1][0] * matrix[2][1] - matrix[1][1] * matrix[2][0])
    )


def arrow_word(arrows, vertex_path):
    positions = {arrow: index for index, arrow in enumerate(arrows)}
    return [positions[arrow] for arrow in itertools.pairwise(vertex_path)]


def recurrence_certificate(simple, maximum_degree=6):
    if simple.is_projective:
        return None
    for degree in range(1, maximum_degree + 1):
        syzygy = simple.nth_syzygy(degree)
        if syzygy.is_zero or syzygy.is_projective:
            return None
        parts = syzygy.decompose()
        multiplicity = sum(part.isomorphic_to(simple) for part in parts)
        if multiplicity:
            return {
                "degree": degree,
                "simple_dimension_vector": list(simple.dimension_vector),
                "syzygy_dimension_vector": list(syzygy.dimension_vector),
                "summand_dimension_vectors": [
                    list(part.dimension_vector) for part in parts
                ],
                "simple_summand_multiplicity": multiplicity,
            }
    return None


def analyze(signature, truncation, projective_dimension_bound):
    arrows, left, right = signature
    quotient = build(signature, truncation)
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    cartan = algebra.cartan_matrix()
    assert cartan is not None
    cartan_determinant = determinant(cartan)
    row = {
        "arrows": [list(arrow) for arrow in arrows],
        "first_path_arrow_indices": arrow_word(arrows, left),
        "second_path_arrow_indices": arrow_word(arrows, right),
        "first_path_vertices": list(left),
        "second_path_vertices": list(right),
        "path_lengths": [len(left) - 1, len(right) - 1],
        "homogeneous_relation": len(left) == len(right),
        "algebra_dimension": int(quotient.dimension()),
        "cartan_matrix": cartan,
        "cartan_determinant": cartan_determinant,
    }
    if cartan_determinant != -1:
        return row

    simples = quotient.simple_modules()
    projective_dimensions = [
        simple.projective_dimension(projective_dimension_bound)
        for simple in simples
    ]
    recurrences = [recurrence_certificate(simple) for simple in simples]
    row.update(
        {
            "projective_dimension_bound": projective_dimension_bound,
            "simple_projective_dimensions_with_bound": projective_dimensions,
            "simple_syzygy_recurrences": recurrences,
            "finite_global_dimension": (
                all(isinstance(value, int) for value in projective_dimensions)
            ),
            "certified_infinite_global_dimension": any(recurrences),
            "unresolved_global_dimension": (
                not all(isinstance(value, int) for value in projective_dimensions)
                and not any(recurrences)
            ),
        }
    )
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--projective-dimension-bound", type=int, default=12)
    args = parser.parse_args()

    strata = []
    all_rows = []
    expected = {
        3: {"raw": 12, "isomorphism": 3, "opposite": 3},
        4: {"raw": 195, "isomorphism": 34, "opposite": 21},
    }
    for truncation in TRUNCATIONS:
        raw, isomorphism_signatures = presentations(
            truncation, include_opposite=False
        )
        opposite_raw, signatures = presentations(
            truncation, include_opposite=True
        )
        assert raw == opposite_raw
        assert {
            "raw": raw,
            "isomorphism": len(isomorphism_signatures),
            "opposite": len(signatures),
        } == expected[truncation]
        rows = [
            analyze(signature, truncation, args.projective_dimension_bound)
            for signature in signatures
        ]
        all_rows.extend(rows)
        distribution = Counter(row["cartan_determinant"] for row in rows)
        strata.append(
            {
                "truncation": truncation,
                "raw_labeled_presentations": raw,
                "presentation_orbits_under_vertex_isomorphism": len(
                    isomorphism_signatures
                ),
                "classes_after_opposite_reduction": len(signatures),
                "homogeneous_classes": sum(
                    row["homogeneous_relation"] for row in rows
                ),
                "inhomogeneous_classes": sum(
                    not row["homogeneous_relation"] for row in rows
                ),
                "cartan_determinant_distribution": {
                    str(key): value for key, value in sorted(distribution.items())
                },
                "determinant_minus_one_classes": sum(
                    row["cartan_determinant"] == -1 for row in rows
                ),
                "finite_global_dimension_counterexamples": sum(
                    row.get("finite_global_dimension") is True for row in rows
                ),
                "certified_infinite_global_dimension_minus_one_classes": sum(
                    row.get("certified_infinite_global_dimension") is True
                    for row in rows
                ),
                "unresolved_minus_one_classes": sum(
                    row.get("unresolved_global_dimension") is True
                    for row in rows
                ),
                "rows": rows,
            }
        )
        print(json.dumps(strata[-1], sort_keys=True), flush=True)

    result = {
        "schema": "cartan-three-vertex-one-binomial-v1",
        "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"),
        "field": "GF(2)",
        "module_side": "right",
        "vertex_count": VERTEX_COUNT,
        "presentation": "GF(2)Q/(J^L,p+q)",
        "quiver_scope": (
            "connected simple directed quivers with an oriented cycle"
        ),
        "relation_scope": (
            "one pair of distinct parallel paths of lengths 2 through L-1"
        ),
        "equivalence": (
            "vertex isomorphisms, quiver automorphisms, unordered p/q, "
            "and opposite algebra"
        ),
        "projective_dimension_bound": args.projective_dimension_bound,
        "strata": strata,
        "totals": {
            "raw_labeled_presentations": sum(
                stratum["raw_labeled_presentations"] for stratum in strata
            ),
            "presentation_orbits_under_vertex_isomorphism": sum(
                stratum["presentation_orbits_under_vertex_isomorphism"]
                for stratum in strata
            ),
            "classes_after_opposite_reduction": len(all_rows),
            "determinant_minus_one_classes": sum(
                row["cartan_determinant"] == -1 for row in all_rows
            ),
            "finite_global_dimension_counterexamples": sum(
                row.get("finite_global_dimension") is True for row in all_rows
            ),
            "certified_infinite_global_dimension_minus_one_classes": sum(
                row.get("certified_infinite_global_dimension") is True
                for row in all_rows
            ),
            "unresolved_minus_one_classes": sum(
                row.get("unresolved_global_dimension") is True
                for row in all_rows
            ),
        },
        "reproduction_command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "three-vertex-one-binomial-python-qpa.py "
            "--projective-dimension-bound "
            f"{args.projective_dimension_bound} --output {args.output}"
        ),
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result["totals"], sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
