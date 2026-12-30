#!/usr/bin/env python3
"""Certify the two omitted dimension-16 two-point c=5,6 ambient frontiers."""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import string
import time
from collections import Counter, defaultdict, deque
from importlib.metadata import version
from pathlib import Path

import qpa


THREE_BY_THREE_FORWARD_COUNT = 3
THREE_BY_THREE_BACKWARD_COUNT = 3
EXPECTED_SCOPES = {
    (2, 3): {
        "name": "2x3",
        "representative_mode": "source_stored_long_tip",
        "cell_distribution": {5: 29, 6: 31},
        "ambient_parameter_points": 2912,
        "presentation_groups": 1045,
        "presentation_multiplicities": {1: 987, 2: 48, 4: 10},
        "negative_dimension_distribution": {12: 157, 16: 966},
        "determinant_distribution": {
            -6: 2,
            -4: 85,
            -3: 98,
            -2: 226,
            -1: 1123,
            0: 388,
            1: 38,
            2: 180,
            3: 312,
            4: 152,
            6: 32,
        },
        "cycle_length_distribution": {1: 407, 2: 1579, 3: 187, 4: 73},
        "counts": {
            "cells": 60,
            "cells_represented_differently_from_source": 0,
            "ambient_parameter_points": 2912,
            "finite_dimension_points": 2912,
            "fixed_tip_points": 1145,
            "changed_tip_points": 1767,
            "nominally_inhomogeneous_points": 1749,
            "actual_reduced_basis_inhomogeneous_points": 487,
            "admissible_points": 2636,
            "nonadmissible_points": 276,
            "admissible_det_minus_one_points": 1123,
            "fixed_tip_admissible_det_minus_one_points": 966,
            "changed_tip_admissible_det_minus_one_points": 157,
            "nominally_inhomogeneous_admissible_det_minus_one_points": 254,
            "actual_inhomogeneous_admissible_det_minus_one_points": 105,
            "actual_homogeneous_admissible_det_minus_one_points": 1018,
            "direct_cycle_certificates": 1123,
            "opposite_cycle_certificates": 1123,
            "either_orientation_cycle_certificates": 1123,
            "both_orientation_cycle_certificates": 1123,
            "orientation_bound_hits": 0,
            "points_with_any_bound_hit": 0,
            "points_surviving_both_orientation_cycle_searches": 0,
        },
        "by_coordinate_count": {
            5: {
                "cells": 29,
                "ambient_parameter_points": 928,
                "admissible_points": 836,
                "nonadmissible_points": 92,
                "admissible_det_minus_one_points": 455,
                "fixed_tip_admissible_det_minus_one_points": 387,
                "changed_tip_admissible_det_minus_one_points": 68,
                "nominally_inhomogeneous_admissible_det_minus_one_points": 87,
                "actual_inhomogeneous_admissible_det_minus_one_points": 27,
                "both_orientation_cycle_certificates": 455,
                "points_with_any_bound_hit": 0,
            },
            6: {
                "cells": 31,
                "ambient_parameter_points": 1984,
                "admissible_points": 1800,
                "nonadmissible_points": 184,
                "admissible_det_minus_one_points": 668,
                "fixed_tip_admissible_det_minus_one_points": 579,
                "changed_tip_admissible_det_minus_one_points": 89,
                "nominally_inhomogeneous_admissible_det_minus_one_points": 167,
                "actual_inhomogeneous_admissible_det_minus_one_points": 78,
                "both_orientation_cycle_certificates": 668,
                "points_with_any_bound_hit": 0,
            },
        },
    },
    (3, 3): {
        "name": "3x3",
        "representative_mode": "minimum_all_tail",
        "cell_distribution": {5: 34, 6: 46},
        "ambient_parameter_points": 4032,
        "presentation_groups": 2616,
        "presentation_multiplicities": {1: 2600, 2: 16},
        "negative_dimension_distribution": {12: 46, 16: 2586},
        "determinant_distribution": {
            -6: 8,
            -4: 86,
            -2: 184,
            -1: 2632,
            0: 368,
            1: 106,
            3: 408,
        },
        "cycle_length_distribution": {1: 92, 2: 4667, 3: 449, 4: 56},
        "counts": {
            "cells": 80,
            "cells_represented_differently_from_source": 7,
            "ambient_parameter_points": 4032,
            "finite_dimension_points": 4032,
            "fixed_tip_points": 2826,
            "changed_tip_points": 1206,
            "nominally_inhomogeneous_points": 1059,
            "actual_reduced_basis_inhomogeneous_points": 437,
            "admissible_points": 3792,
            "nonadmissible_points": 240,
            "admissible_det_minus_one_points": 2632,
            "fixed_tip_admissible_det_minus_one_points": 2586,
            "changed_tip_admissible_det_minus_one_points": 46,
            "nominally_inhomogeneous_admissible_det_minus_one_points": 237,
            "actual_inhomogeneous_admissible_det_minus_one_points": 191,
            "actual_homogeneous_admissible_det_minus_one_points": 2441,
            "direct_cycle_certificates": 2632,
            "opposite_cycle_certificates": 2632,
            "either_orientation_cycle_certificates": 2632,
            "both_orientation_cycle_certificates": 2632,
            "orientation_bound_hits": 0,
            "points_with_any_bound_hit": 0,
            "points_surviving_both_orientation_cycle_searches": 0,
        },
        "by_coordinate_count": {
            5: {
                "cells": 34,
                "ambient_parameter_points": 1088,
                "admissible_points": 1016,
                "nonadmissible_points": 72,
                "admissible_det_minus_one_points": 768,
                "fixed_tip_admissible_det_minus_one_points": 768,
                "changed_tip_admissible_det_minus_one_points": 0,
                "nominally_inhomogeneous_admissible_det_minus_one_points": 44,
                "actual_inhomogeneous_admissible_det_minus_one_points": 44,
                "both_orientation_cycle_certificates": 768,
                "points_with_any_bound_hit": 0,
            },
            6: {
                "cells": 46,
                "ambient_parameter_points": 2944,
                "admissible_points": 2776,
                "nonadmissible_points": 168,
                "admissible_det_minus_one_points": 1864,
                "fixed_tip_admissible_det_minus_one_points": 1818,
                "changed_tip_admissible_det_minus_one_points": 46,
                "nominally_inhomogeneous_admissible_det_minus_one_points": 193,
                "actual_inhomogeneous_admissible_det_minus_one_points": 147,
                "both_orientation_cycle_certificates": 1864,
                "points_with_any_bound_hit": 0,
            },
        },
    },
}
EXPECTED_COMBINED = {
    "presentation_groups": 3661,
    "presentation_multiplicities": {1: 3587, 2: 64, 4: 10},
    "negative_dimension_distribution": {12: 203, 16: 3552},
    "determinant_distribution": {
        -6: 10,
        -4: 171,
        -3: 98,
        -2: 410,
        -1: 3755,
        0: 756,
        1: 144,
        2: 180,
        3: 720,
        4: 152,
        6: 32,
    },
    "cycle_length_distribution": {1: 499, 2: 6246, 3: 636, 4: 129},
    "counts": {
        "cells": 140,
        "cells_represented_differently_from_source": 7,
        "ambient_parameter_points": 6944,
        "finite_dimension_points": 6944,
        "fixed_tip_points": 3971,
        "changed_tip_points": 2973,
        "nominally_inhomogeneous_points": 2808,
        "actual_reduced_basis_inhomogeneous_points": 924,
        "admissible_points": 6428,
        "nonadmissible_points": 516,
        "admissible_det_minus_one_points": 3755,
        "fixed_tip_admissible_det_minus_one_points": 3552,
        "changed_tip_admissible_det_minus_one_points": 203,
        "nominally_inhomogeneous_admissible_det_minus_one_points": 491,
        "actual_inhomogeneous_admissible_det_minus_one_points": 296,
        "actual_homogeneous_admissible_det_minus_one_points": 3459,
        "direct_cycle_certificates": 3755,
        "opposite_cycle_certificates": 3755,
        "either_orientation_cycle_certificates": 3755,
        "both_orientation_cycle_certificates": 3755,
        "orientation_bound_hits": 0,
        "points_with_any_bound_hit": 0,
        "points_surviving_both_orientation_cycle_searches": 0,
    },
    "by_coordinate_count": {
        5: {
            "cells": 63,
            "ambient_parameter_points": 2016,
            "admissible_points": 1852,
            "nonadmissible_points": 164,
            "admissible_det_minus_one_points": 1223,
            "fixed_tip_admissible_det_minus_one_points": 1155,
            "changed_tip_admissible_det_minus_one_points": 68,
            "nominally_inhomogeneous_admissible_det_minus_one_points": 131,
            "actual_inhomogeneous_admissible_det_minus_one_points": 71,
            "both_orientation_cycle_certificates": 1223,
            "points_with_any_bound_hit": 0,
        },
        6: {
            "cells": 77,
            "ambient_parameter_points": 4928,
            "admissible_points": 4576,
            "nonadmissible_points": 352,
            "admissible_det_minus_one_points": 2532,
            "fixed_tip_admissible_det_minus_one_points": 2397,
            "changed_tip_admissible_det_minus_one_points": 135,
            "nominally_inhomogeneous_admissible_det_minus_one_points": 360,
            "actual_inhomogeneous_admissible_det_minus_one_points": 225,
            "both_orientation_cycle_certificates": 2532,
            "points_with_any_bound_hit": 0,
        },
    },
}
COUNT_FIELDS = (
    "cells",
    "cells_represented_differently_from_source",
    "ambient_parameter_points",
    "finite_dimension_points",
    "fixed_tip_points",
    "changed_tip_points",
    "nominally_inhomogeneous_points",
    "actual_reduced_basis_inhomogeneous_points",
    "admissible_points",
    "nonadmissible_points",
    "admissible_det_minus_one_points",
    "fixed_tip_admissible_det_minus_one_points",
    "changed_tip_admissible_det_minus_one_points",
    "nominally_inhomogeneous_admissible_det_minus_one_points",
    "actual_inhomogeneous_admissible_det_minus_one_points",
    "actual_homogeneous_admissible_det_minus_one_points",
    "direct_cycle_certificates",
    "opposite_cycle_certificates",
    "either_orientation_cycle_certificates",
    "both_orientation_cycle_certificates",
    "orientation_bound_hits",
    "points_with_any_bound_hit",
    "points_surviving_both_orientation_cycle_searches",
)


def determinant(matrix: list[list[int]]) -> int:
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def signature_digest(signature) -> str:
    encoded = json.dumps(signature, separators=(",", ":"))
    return hashlib.sha256(encoded.encode()).hexdigest()


def word_endpoints(word: tuple[int, ...]) -> tuple[int, int]:
    source = 0 if word[0] < THREE_BY_THREE_FORWARD_COUNT else 1
    target = 1 - source if len(word) % 2 else source
    return source, target


def word_extensions(previous) -> set[tuple[int, ...]]:
    return {
        left + (right[-1],)
        for left in previous
        for right in previous
        if left[1:] == right[:-1]
    }


def three_by_three_arrow_maps():
    for forward_values in itertools.permutations(range(THREE_BY_THREE_FORWARD_COUNT)):
        for backward_values in itertools.permutations(
            range(THREE_BY_THREE_BACKWARD_COUNT)
        ):
            yield {
                **{
                    index: forward_values[index]
                    for index in range(THREE_BY_THREE_FORWARD_COUNT)
                },
                **{
                    THREE_BY_THREE_FORWARD_COUNT + index: (
                        THREE_BY_THREE_FORWARD_COUNT + backward_values[index]
                    )
                    for index in range(THREE_BY_THREE_BACKWARD_COUNT)
                },
            }
    for forward_values in itertools.permutations(range(THREE_BY_THREE_FORWARD_COUNT)):
        for backward_values in itertools.permutations(
            range(THREE_BY_THREE_BACKWARD_COUNT)
        ):
            yield {
                **{
                    index: THREE_BY_THREE_FORWARD_COUNT + forward_values[index]
                    for index in range(THREE_BY_THREE_FORWARD_COUNT)
                },
                **{
                    THREE_BY_THREE_FORWARD_COUNT + index: backward_values[index]
                    for index in range(THREE_BY_THREE_BACKWARD_COUNT)
                },
            }


def transformed_signature(layers, arrow_map, *, opposite: bool) -> tuple:
    words = set().union(*layers)
    return tuple(
        sorted(
            tuple(arrow_map[index] for index in (reversed(word) if opposite else word))
            for word in words
        )
    )


def layers_and_tips_from_signature(signature: tuple) -> tuple[tuple, frozenset]:
    maximum_length = max(map(len, signature))
    layers = tuple(
        frozenset(word for word in signature if len(word) == length)
        for length in range(2, maximum_length + 1)
    )
    forward = tuple(range(THREE_BY_THREE_FORWARD_COUNT))
    backward = tuple(
        range(
            THREE_BY_THREE_FORWARD_COUNT,
            THREE_BY_THREE_FORWARD_COUNT + THREE_BY_THREE_BACKWARD_COUNT,
        )
    )
    candidates = {(left, right) for left in forward for right in backward}
    candidates |= {(left, right) for left in backward for right in forward}
    tips = set()
    for layer in layers:
        tips |= candidates - layer
        candidates = word_extensions(layer)
    tips |= candidates
    return layers, frozenset(tips)


def tail_table(layers, tips) -> dict:
    normal = set().union(*layers)
    answer = {}
    for tip in tips:
        options = {
            word
            for word in normal
            if len(word) >= 2
            and word_endpoints(word) == word_endpoints(tip)
            and (len(word), word) < (len(tip), tip)
        }
        if options:
            answer[tip] = frozenset(options)
    return answer


def minimum_all_tail_representative(canonical_signature: tuple) -> tuple[int, tuple]:
    layers, _ = layers_and_tips_from_signature(canonical_signature)
    candidates = []
    for arrow_map in three_by_three_arrow_maps():
        for opposite in (False, True):
            transformed = transformed_signature(layers, arrow_map, opposite=opposite)
            transformed_layers, transformed_tips = layers_and_tips_from_signature(
                transformed
            )
            coordinate_count = sum(
                map(len, tail_table(transformed_layers, transformed_tips).values())
            )
            candidates.append((coordinate_count, transformed))
    return min(candidates)


def cartan_matrix_from_layers(layers) -> list[list[int]]:
    matrix = [
        [1, THREE_BY_THREE_FORWARD_COUNT],
        [THREE_BY_THREE_BACKWARD_COUNT, 1],
    ]
    for layer in layers:
        for word in layer:
            source, target = word_endpoints(word)
            matrix[source][target] += 1
    return matrix


def word_string(names: tuple[str, ...], word: tuple[int, ...]) -> str:
    return "*".join(names[index] for index in word)


def minimum_three_by_three_seed(source_orbit: dict) -> dict:
    canonical = tuple(tuple(word) for word in source_orbit["canonical_signature"])
    coordinate_count, signature = minimum_all_tail_representative(canonical)
    assert coordinate_count == source_orbit["minimum_all_tail_coordinate_count"]
    layers, tips = layers_and_tips_from_signature(signature)
    tails = tail_table(layers, tips)
    coordinates = tuple(
        (tip, tail) for tip in sorted(tails) for tail in sorted(tails[tip])
    )
    assert len(coordinates) == coordinate_count
    names = tuple(
        string.ascii_lowercase[
            : THREE_BY_THREE_FORWARD_COUNT + THREE_BY_THREE_BACKWARD_COUNT
        ]
    )
    cartan = cartan_matrix_from_layers(layers)
    assert sum(map(sum, cartan)) == 16
    assert determinant(cartan) == -1
    return {
        "forward_arrow_count": THREE_BY_THREE_FORWARD_COUNT,
        "backward_arrow_count": THREE_BY_THREE_BACKWARD_COUNT,
        "coordinate_count": coordinate_count,
        "normal_signature": [word_string(names, word) for word in signature],
        "minimal_tips": [word_string(names, tip) for tip in sorted(tips)],
        "tail_coordinates": [
            {"tip": word_string(names, tip), "tail": word_string(names, tail)}
            for tip, tail in coordinates
        ],
        "source_representative_coordinate_count": len(source_orbit["tail_coordinates"]),
    }


def path_element(generators, path: str):
    arrows = path.split("*")
    answer = generators[arrows[0]]
    for arrow in arrows[1:]:
        answer = answer * generators[arrow]
    return answer


def build_coefficient_quotient(seed: dict, values: tuple[int, ...]):
    forward_count = seed["forward_arrow_count"]
    backward_count = seed["backward_arrow_count"]
    names = tuple(string.ascii_lowercase[: forward_count + backward_count])
    arrows = [("v0", "v1", names[index]) for index in range(forward_count)] + [
        ("v1", "v0", names[forward_count + index]) for index in range(backward_count)
    ]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(["v0", "v1"], arrows),
    )
    generators = {name: parent.generator(name) for name in names}
    active_tails = {tip: [] for tip in seed["minimal_tips"]}
    coordinates = seed["tail_coordinates"]
    assert len(values) == len(coordinates) == seed["coordinate_count"]
    for coefficient, coordinate in zip(values, coordinates, strict=True):
        if coefficient:
            active_tails[coordinate["tip"]].append(coordinate["tail"])

    relations = []
    for tip in seed["minimal_tips"]:
        relation = path_element(generators, tip)
        for tail in active_tails[tip]:
            relation = relation + path_element(generators, tail)
        relations.append(relation)
    return names, parent, parent.quotient(relations)


def completely_reduced_data(parent, quotient) -> dict:
    reduced = quotient.groebner_basis.completely_reduced_basis()
    basis = reduced.as_list
    return {
        "relations": [str(relation) for relation in basis],
        "tips": {
            str(parent.tip_monomial_and_coefficient_of_vector([relation])[1])
            for relation in basis
        },
        "nontips": {str(value) for value in reduced.nontips()},
        "inhomogeneous": any(
            len({int(path.length) for path, _coefficient in relation.terms}) > 1
            for relation in basis
        ),
    }


def directed_cycle(adjacency: list[set[int]]) -> list[int] | None:
    """Return a directed cycle with its initial vertex repeated."""
    state = [0] * len(adjacency)
    stack: list[int] = []
    positions: dict[int, int] = {}

    def visit(vertex: int) -> list[int] | None:
        state[vertex] = 1
        positions[vertex] = len(stack)
        stack.append(vertex)
        for target in sorted(adjacency[vertex]):
            if state[target] == 0:
                answer = visit(target)
                if answer is not None:
                    return answer
            elif state[target] == 1:
                return stack[positions[target] :] + [target]
        stack.pop()
        positions.pop(vertex)
        state[vertex] = 2
        return None

    for vertex in range(len(adjacency)):
        if state[vertex] == 0:
            answer = visit(vertex)
            if answer is not None:
                return answer
    return None


def access_path(parents: list[int | None], vertex: int) -> list[int]:
    answer = []
    while True:
        answer.append(vertex)
        parent = parents[vertex]
        if parent is None:
            return list(reversed(answer))
        vertex = parent


def syzygy_cycle_certificate(
    algebra,
    *,
    max_nodes: int,
    max_expansions: int,
) -> dict:
    """Explore reachable indecomposable syzygy summands to the first cycle."""
    modules = []
    dimension_buckets: dict[tuple[int, ...], list[int]] = {}
    adjacency: list[set[int]] = []
    edge_discovery_counts: Counter = Counter()
    parents: list[int | None] = []
    depths: list[int] = []
    root_simple_for_node: list[int] = []
    queue: deque[int] = deque()
    isomorphism_tests = 0
    syzygy_computations = 0
    decompositions = 0
    projective_summands_discarded = 0
    bound_reason = None

    def intern(
        module,
        *,
        parent: int | None,
        depth: int,
        root_simple: int,
    ) -> tuple[int, bool]:
        nonlocal isomorphism_tests, bound_reason
        dimension_vector = tuple(module.dimension_vector)
        for index in dimension_buckets.get(dimension_vector, []):
            isomorphism_tests += 1
            if module.isomorphic_to(modules[index]):
                return index, False
        if len(modules) >= max_nodes:
            bound_reason = "max_nodes"
            return -1, False
        index = len(modules)
        modules.append(module)
        dimension_buckets.setdefault(dimension_vector, []).append(index)
        adjacency.append(set())
        parents.append(parent)
        depths.append(depth)
        root_simple_for_node.append(root_simple)
        queue.append(index)
        return index, True

    for simple_index, simple in enumerate(algebra.simple_modules()):
        if simple.is_projective:
            continue
        node, is_new = intern(
            simple,
            parent=None,
            depth=0,
            root_simple=simple_index,
        )
        assert is_new and node >= 0

    cycle = directed_cycle(adjacency)
    expansions = 0
    while queue and cycle is None and bound_reason is None:
        if expansions >= max_expansions:
            bound_reason = "max_expansions"
            break
        source = queue.popleft()
        expansions += 1
        syzygy = modules[source].first_syzygy()
        syzygy_computations += 1
        if syzygy.is_zero or syzygy.is_projective:
            continue

        parts = syzygy.decompose()
        decompositions += 1
        assert all(part.is_indecomposable is True for part in parts)
        assert [
            sum(part.dimension_vector[index] for part in parts)
            for index in range(len(syzygy.dimension_vector))
        ] == list(syzygy.dimension_vector)

        for part in parts:
            if part.is_projective:
                projective_summands_discarded += 1
                continue
            target, _ = intern(
                part,
                parent=source,
                depth=depths[source] + 1,
                root_simple=root_simple_for_node[source],
            )
            if target < 0:
                break
            adjacency[source].add(target)
            edge_discovery_counts[(source, target)] += 1
        if bound_reason is None:
            cycle = directed_cycle(adjacency)

    access = access_path(parents, cycle[0]) if cycle is not None else None
    witness_pairs: list[tuple[int, int]] = []
    if cycle is not None:
        assert access is not None
        assert cycle[0] == cycle[-1] == access[-1]
        assert len(cycle) >= 2
        assert parents[access[0]] is None and depths[access[0]] == 0
        assert sum(modules[access[0]].dimension_vector) == 1
        assert root_simple_for_node[access[0]] == root_simple_for_node[cycle[0]]
        candidate_pairs = [
            *zip(access, access[1:]),
            *zip(cycle, cycle[1:]),
        ]
        for pair in candidate_pairs:
            if pair not in witness_pairs:
                witness_pairs.append(pair)
        assert all(target in adjacency[source] for source, target in witness_pairs)

    witness_edges_reverified = False
    if cycle is not None:
        recheck_syzygies = {}
        for source, target in witness_pairs:
            assert edge_discovery_counts[(source, target)] > 0
            assert not modules[target].is_projective
            if source not in recheck_syzygies:
                recheck_syzygies[source] = modules[source].first_syzygy()
            assert modules[target].is_direct_summand_of(recheck_syzygies[source])
        witness_edges_reverified = True

    witness_nodes = sorted(
        {node for edge in witness_pairs for node in edge}
        | ({cycle[0]} if cycle is not None else set())
    )
    edge_count = sum(map(len, adjacency))
    return {
        "status": (
            "cycle_certified"
            if cycle is not None
            else ("search_bound" if bound_reason is not None else "acyclic_exhausted")
        ),
        "bound_reason": bound_reason,
        "root_simple_index": (
            root_simple_for_node[cycle[0]] if cycle is not None else None
        ),
        "access_path_from_simple": access,
        "cycle": cycle,
        "cycle_length": len(cycle) - 1 if cycle is not None else None,
        "witness_node_dimensions": [
            [node, list(modules[node].dimension_vector)] for node in witness_nodes
        ],
        "witness_edges": [
            [source, target, edge_discovery_counts[(source, target)]]
            for source, target in witness_pairs
        ],
        "witness_edges_reverified_as_direct_summands": witness_edges_reverified,
        "statistics": {
            "node_count": len(modules),
            "edge_count": edge_count,
            "expansions": expansions,
            "maximum_discovery_depth": max(depths, default=0),
            "syzygy_computations": syzygy_computations,
            "decompositions": decompositions,
            "isomorphism_tests": isomorphism_tests,
            "projective_summands_discarded": projective_summands_discarded,
        },
    }


def update_count(counter: Counter, field: str, condition: bool = True) -> None:
    if condition:
        counter[field] += 1


def graph_statistics(graphs: list[dict]) -> dict:
    if not graphs:
        return {
            "cycle_length_distribution": {},
            "bound_reason_distribution": {},
            "maximum_nodes_before_certificate_or_bound": 0,
            "maximum_expansions_before_certificate_or_bound": 0,
            "maximum_discovery_depth_before_certificate_or_bound": 0,
        }
    return {
        "cycle_length_distribution": dict(
            sorted(
                Counter(
                    graph["cycle_length"]
                    for graph in graphs
                    if graph["cycle_length"] is not None
                ).items()
            )
        ),
        "bound_reason_distribution": dict(
            sorted(
                Counter(
                    graph["bound_reason"]
                    for graph in graphs
                    if graph["bound_reason"] is not None
                ).items()
            )
        ),
        "maximum_nodes_before_certificate_or_bound": max(
            graph["statistics"]["node_count"] for graph in graphs
        ),
        "maximum_expansions_before_certificate_or_bound": max(
            graph["statistics"]["expansions"] for graph in graphs
        ),
        "maximum_discovery_depth_before_certificate_or_bound": max(
            graph["statistics"]["maximum_discovery_depth"] for graph in graphs
        ),
    }


def complete_summary(counter: Counter, points: list[dict]) -> dict:
    answer = dict(counter)
    for field in COUNT_FIELDS:
        answer.setdefault(field, 0)
    graphs = [
        graph
        for point in points
        for graph in (point["direct_cycle"], point["opposite_cycle"])
    ]
    answer["admissible_det_minus_one_dimension_distribution"] = dict(
        sorted(Counter(point["dimension"] for point in points).items())
    )
    return {**answer, **graph_statistics(graphs)}


def determinant_distribution(summary: dict) -> dict[int, int]:
    prefix = "admissible_determinant_"
    suffix = "_points"
    return {
        int(field[len(prefix) : -len(suffix)]): count
        for field, count in summary.items()
        if field.startswith(prefix) and field.endswith(suffix) and count
    }


def assert_expected_summary(summary: dict, expected: dict) -> None:
    for field, expected_value in expected["counts"].items():
        assert summary[field] == expected_value, (
            field,
            summary[field],
            expected_value,
        )
    assert determinant_distribution(summary) == expected["determinant_distribution"]
    assert summary["cycle_length_distribution"] == expected["cycle_length_distribution"]
    assert (
        summary["admissible_det_minus_one_dimension_distribution"]
        == expected["negative_dimension_distribution"]
    )


def assert_expected_coordinate_summaries(
    summaries: list[dict], expected: dict[int, dict]
) -> None:
    by_coordinate = {row["coordinate_count"]: row for row in summaries}
    assert set(by_coordinate) == set(expected)
    for coordinate_count, expected_counts in expected.items():
        for field, expected_value in expected_counts.items():
            assert by_coordinate[coordinate_count][field] == expected_value, (
                coordinate_count,
                field,
                by_coordinate[coordinate_count][field],
                expected_value,
            )


def nominally_inhomogeneous(seed: dict, values: tuple[int, ...]) -> bool:
    return any(
        coefficient
        and len(coordinate["tip"].split("*")) != len(coordinate["tail"].split("*"))
        for coefficient, coordinate in zip(
            values, seed["tail_coordinates"], strict=True
        )
    )


def selected_cells(source: dict) -> list[dict]:
    strata = {
        (stratum["forward_arrow_count"], stratum["backward_arrow_count"]): (
            stratum_index,
            stratum,
        )
        for stratum_index, stratum in enumerate(source["strata"])
    }
    assert set(EXPECTED_SCOPES) <= set(strata)
    cells = []
    for quiver_type, scope in EXPECTED_SCOPES.items():
        stratum_index, stratum = strata[quiver_type]
        forward_count, backward_count = quiver_type
        quiver_cells = []
        for source_index, source_orbit in enumerate(stratum["orbits"]):
            assert source_orbit["orbit_index"] == source_index
            assert source_orbit["canonical_signature_sha256"] == signature_digest(
                source_orbit["canonical_signature"]
            )
            if source_orbit["dimension"] != 16:
                continue
            if quiver_type == (2, 3):
                coordinate_count = len(source_orbit["tail_coordinates"])
                if coordinate_count not in (5, 6):
                    continue
                seed = {
                    "forward_arrow_count": forward_count,
                    "backward_arrow_count": backward_count,
                    "coordinate_count": coordinate_count,
                    "normal_signature": source_orbit["normal_signature"],
                    "minimal_tips": source_orbit["minimal_tips"],
                    "tail_coordinates": source_orbit["tail_coordinates"],
                    "source_representative_coordinate_count": coordinate_count,
                }
            else:
                if source_orbit["minimum_all_tail_coordinate_count"] not in (5, 6):
                    continue
                seed = minimum_three_by_three_seed(source_orbit)

            quiver_cells.append(
                {
                    "quiver_type": scope["name"],
                    "quiver_counts": quiver_type,
                    "source_stratum_index": stratum_index,
                    "source_orbit_index": source_index,
                    "source_orbit": source_orbit,
                    "representative_mode": scope["representative_mode"],
                    "seed": seed,
                    "represented_differently": (
                        seed["source_representative_coordinate_count"]
                        != seed["coordinate_count"]
                    ),
                }
            )

        distribution = Counter(
            cell["seed"]["coordinate_count"] for cell in quiver_cells
        )
        assert dict(sorted(distribution.items())) == scope["cell_distribution"]
        assert (
            sum(2 ** cell["seed"]["coordinate_count"] for cell in quiver_cells)
            == scope["ambient_parameter_points"]
        )
        cells.extend(quiver_cells)
    return cells


def expected_nontips(cell: dict, names: tuple[str, ...]) -> set[str]:
    expected = {
        "v0",
        "v1",
        *names,
        *cell["seed"]["normal_signature"],
    }
    if cell["representative_mode"] == "source_stored_long_tip":
        assert expected == set(cell["source_orbit"]["nontips"])
    return expected


def public_cell_record(cell_index: int, cell: dict) -> dict:
    source_orbit = cell["source_orbit"]
    seed = cell["seed"]
    return {
        "cell_index": cell_index,
        "quiver_type": cell["quiver_type"],
        "forward_arrow_count": seed["forward_arrow_count"],
        "backward_arrow_count": seed["backward_arrow_count"],
        "source_stratum_index": cell["source_stratum_index"],
        "source_orbit_index": cell["source_orbit_index"],
        "source_orbit_recorded_index": source_orbit["orbit_index"],
        "source_canonical_signature_sha256": source_orbit["canonical_signature_sha256"],
        "source_minimum_all_tail_coordinate_count": source_orbit[
            "minimum_all_tail_coordinate_count"
        ],
        "source_minimum_long_tip_coordinate_count": source_orbit[
            "minimum_long_tip_coordinate_count"
        ],
        "source_representative_coordinate_count": seed[
            "source_representative_coordinate_count"
        ],
        "representative_mode": cell["representative_mode"],
        "represented_with_different_coordinate_count_from_source": cell[
            "represented_differently"
        ],
        "coordinate_count": seed["coordinate_count"],
        "representative_normal_signature": seed["normal_signature"],
        "representative_minimal_tips": seed["minimal_tips"],
        "representative_tail_coordinates": seed["tail_coordinates"],
    }


def coordinate_summaries(
    counters: dict[int, Counter], points: list[dict]
) -> list[dict]:
    return [
        {
            "coordinate_count": coordinate_count,
            **complete_summary(
                counter,
                [
                    point
                    for point in points
                    if point["coordinate_count"] == coordinate_count
                ],
            ),
        }
        for coordinate_count, counter in sorted(counters.items())
    ]


def presentation_statistics(points: list[dict]) -> tuple[int, dict[int, int]]:
    groups: dict[tuple, int] = Counter(
        (
            point["quiver_type"],
            *point["actual_completely_reduced_relations"],
        )
        for point in points
    )
    return len(groups), dict(sorted(Counter(groups.values()).items()))


def relative_program_path() -> str:
    program = Path(__file__).resolve()
    try:
        return str(program.relative_to(Path.cwd().resolve()))
    except ValueError:
        return str(program)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--max-nodes", default=256, type=int)
    parser.add_argument("--max-expansions", default=256, type=int)
    parser.add_argument("--limit-cells-per-quiver", type=int)
    args = parser.parse_args()
    assert args.max_nodes > 0 and args.max_expansions > 0
    if args.limit_cells_per_quiver is not None:
        assert args.limit_cells_per_quiver > 0

    input_bytes = args.input.read_bytes()
    source = json.loads(input_bytes)
    assert source["schema"] == "cartan-omitted-two-point-monomial-gf2-v1"
    assert source["field"] == "GF(2)"
    assert source["module_side"].startswith("right")
    cells = selected_cells(source)
    full_scope_requested = args.limit_cells_per_quiver is None
    if args.limit_cells_per_quiver is not None:
        retained: Counter = Counter()
        limited_cells = []
        for cell in cells:
            quiver_type = cell["quiver_counts"]
            if retained[quiver_type] >= args.limit_cells_per_quiver:
                continue
            retained[quiver_type] += 1
            limited_cells.append(cell)
        cells = limited_cells

    public_cells = [
        public_cell_record(cell_index, cell) for cell_index, cell in enumerate(cells)
    ]
    started = time.monotonic()
    totals: Counter = Counter()
    by_coordinate: dict[int, Counter] = defaultdict(Counter)
    by_quiver = {quiver_type: Counter() for quiver_type in EXPECTED_SCOPES}
    by_quiver_coordinate = {
        quiver_type: defaultdict(Counter) for quiver_type in EXPECTED_SCOPES
    }
    points = []
    stopped_at_bound = False

    for cell_index, cell in enumerate(cells):
        seed = cell["seed"]
        quiver_counts = cell["quiver_counts"]
        coordinate_count = seed["coordinate_count"]
        counters = (
            totals,
            by_coordinate[coordinate_count],
            by_quiver[quiver_counts],
            by_quiver_coordinate[quiver_counts][coordinate_count],
        )
        for counter in counters:
            counter["cells"] += 1
            update_count(
                counter,
                "cells_represented_differently_from_source",
                cell["represented_differently"],
            )
        cell_negative = 0

        for values in itertools.product((0, 1), repeat=coordinate_count):
            for counter in counters:
                counter["ambient_parameter_points"] += 1
            names, parent, quotient = build_coefficient_quotient(seed, values)
            reduced = completely_reduced_data(parent, quotient)
            fixed_tip = reduced["tips"] == set(seed["minimal_tips"]) and reduced[
                "nontips"
            ] == expected_nontips(cell, names)
            nominal_inhomogeneous = nominally_inhomogeneous(seed, values)
            dimension_value = quotient.dimension()
            dimension_value = (
                int(dimension_value) if dimension_value is not None else None
            )
            admissible = quotient.is_admissible
            if not any(values):
                assert fixed_tip
                assert dimension_value == 16
                assert admissible
            for counter in counters:
                update_count(counter, "fixed_tip_points", fixed_tip)
                update_count(counter, "changed_tip_points", not fixed_tip)
                update_count(
                    counter,
                    "nominally_inhomogeneous_points",
                    nominal_inhomogeneous,
                )
                update_count(
                    counter,
                    "actual_reduced_basis_inhomogeneous_points",
                    reduced["inhomogeneous"],
                )
                update_count(
                    counter,
                    "finite_dimension_points",
                    dimension_value is not None,
                )
                update_count(counter, "admissible_points", admissible)
                update_count(counter, "nonadmissible_points", not admissible)
            if not admissible:
                continue

            algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
            cartan = algebra.cartan_matrix()
            assert cartan is not None
            cartan_determinant = determinant(cartan)
            for counter in counters:
                counter[f"admissible_determinant_{cartan_determinant}_points"] += 1
            if cartan_determinant != -1:
                continue

            cell_negative += 1
            direct_cycle = syzygy_cycle_certificate(
                quotient,
                max_nodes=args.max_nodes,
                max_expansions=args.max_expansions,
            )
            opposite_cycle = syzygy_cycle_certificate(
                quotient.opposite(),
                max_nodes=args.max_nodes,
                max_expansions=args.max_expansions,
            )
            direct_certified = direct_cycle["status"] == "cycle_certified"
            opposite_certified = opposite_cycle["status"] == "cycle_certified"
            for counter in counters:
                counter["admissible_det_minus_one_points"] += 1
                update_count(
                    counter,
                    "fixed_tip_admissible_det_minus_one_points",
                    fixed_tip,
                )
                update_count(
                    counter,
                    "changed_tip_admissible_det_minus_one_points",
                    not fixed_tip,
                )
                update_count(
                    counter,
                    "nominally_inhomogeneous_admissible_det_minus_one_points",
                    nominal_inhomogeneous,
                )
                update_count(
                    counter,
                    "actual_inhomogeneous_admissible_det_minus_one_points",
                    reduced["inhomogeneous"],
                )
                update_count(
                    counter,
                    "actual_homogeneous_admissible_det_minus_one_points",
                    not reduced["inhomogeneous"],
                )
                update_count(counter, "direct_cycle_certificates", direct_certified)
                update_count(
                    counter,
                    "opposite_cycle_certificates",
                    opposite_certified,
                )
                update_count(
                    counter,
                    "either_orientation_cycle_certificates",
                    direct_certified or opposite_certified,
                )
                update_count(
                    counter,
                    "both_orientation_cycle_certificates",
                    direct_certified and opposite_certified,
                )
                update_count(counter, "orientation_bound_hits", not direct_certified)
                update_count(
                    counter,
                    "orientation_bound_hits",
                    not opposite_certified,
                )
                update_count(
                    counter,
                    "points_with_any_bound_hit",
                    not direct_certified or not opposite_certified,
                )
                update_count(
                    counter,
                    "points_surviving_both_orientation_cycle_searches",
                    not direct_certified and not opposite_certified,
                )

            point = {
                "point_index": len(points),
                "cell_index": cell_index,
                "quiver_type": cell["quiver_type"],
                "coordinate_count": coordinate_count,
                "parameter_values": list(values),
                "fixed_tip": fixed_tip,
                "nominally_inhomogeneous": nominal_inhomogeneous,
                "actual_reduced_basis_inhomogeneous": reduced["inhomogeneous"],
                "dimension": dimension_value,
                "loewy_length": quotient.loewy_length,
                "cartan_matrix": cartan,
                "cartan_determinant": cartan_determinant,
                "actual_completely_reduced_relations": reduced["relations"],
                "actual_completely_reduced_tips": sorted(reduced["tips"]),
                "actual_nontips": sorted(reduced["nontips"]),
                "direct_cycle": direct_cycle,
                "opposite_cycle": opposite_cycle,
            }
            points.append(point)
            if not direct_certified or not opposite_certified:
                print(
                    json.dumps({"BOUND_OR_SURVIVOR": point}, sort_keys=True),
                    flush=True,
                )
                stopped_at_bound = True
                break

        print(
            json.dumps(
                {
                    "cell": cell_index + 1,
                    "cells_total": len(cells),
                    "quiver_type": cell["quiver_type"],
                    "source_orbit_index": cell["source_orbit_index"],
                    "coordinate_count": coordinate_count,
                    "determinant_minus_one_points": cell_negative,
                    "elapsed_seconds": time.monotonic() - started,
                },
                sort_keys=True,
            ),
            flush=True,
        )
        if stopped_at_bound:
            break

    full_scope_completed = full_scope_requested and not stopped_at_bound
    presentation_groups: dict[tuple, list[int]] = defaultdict(list)
    for point in points:
        key = (
            point["quiver_type"],
            *point["actual_completely_reduced_relations"],
        )
        presentation_groups[key].append(point["point_index"])
    for group_index, indices in enumerate(presentation_groups.values()):
        for point_index in indices:
            points[point_index]["literal_reduced_presentation_group"] = group_index

    total_summary = complete_summary(totals, points)
    by_coordinate_count = coordinate_summaries(by_coordinate, points)
    by_quiver_results = []
    for quiver_counts, scope in EXPECTED_SCOPES.items():
        quiver_points = [
            point for point in points if point["quiver_type"] == scope["name"]
        ]
        by_quiver_results.append(
            {
                "quiver_type": scope["name"],
                "forward_arrow_count": quiver_counts[0],
                "backward_arrow_count": quiver_counts[1],
                "representative_mode": scope["representative_mode"],
                "totals": complete_summary(by_quiver[quiver_counts], quiver_points),
                "by_coordinate_count": coordinate_summaries(
                    by_quiver_coordinate[quiver_counts], quiver_points
                ),
                "literal_reduced_presentation_group_count": (
                    presentation_statistics(quiver_points)[0]
                ),
                "literal_reduced_presentation_multiplicity_distribution": (
                    presentation_statistics(quiver_points)[1]
                ),
            }
        )

    presentation_group_count, presentation_multiplicities = presentation_statistics(
        points
    )
    if full_scope_completed:
        assert_expected_summary(total_summary, EXPECTED_COMBINED)
        assert_expected_coordinate_summaries(
            by_coordinate_count,
            EXPECTED_COMBINED["by_coordinate_count"],
        )
        assert presentation_group_count == EXPECTED_COMBINED["presentation_groups"]
        assert (
            presentation_multiplicities
            == EXPECTED_COMBINED["presentation_multiplicities"]
        )
        for quiver_result in by_quiver_results:
            quiver_counts = (
                quiver_result["forward_arrow_count"],
                quiver_result["backward_arrow_count"],
            )
            expected = EXPECTED_SCOPES[quiver_counts]
            assert_expected_summary(quiver_result["totals"], expected)
            assert_expected_coordinate_summaries(
                quiver_result["by_coordinate_count"],
                expected["by_coordinate_count"],
            )
            assert (
                quiver_result["literal_reduced_presentation_group_count"]
                == expected["presentation_groups"]
            )
            assert (
                quiver_result["literal_reduced_presentation_multiplicity_distribution"]
                == expected["presentation_multiplicities"]
            )
        assert total_summary["maximum_nodes_before_certificate_or_bound"] == 12
        assert total_summary["maximum_expansions_before_certificate_or_bound"] == 8
        assert total_summary["maximum_discovery_depth_before_certificate_or_bound"] == 3

    program_bytes = Path(__file__).read_bytes()
    reproduction_command = (
        f"uv run python -u {relative_program_path()} "
        f"--input {args.input} --output {args.output} "
        f"--max-nodes {args.max_nodes} --max-expansions {args.max_expansions}"
    )
    if args.limit_cells_per_quiver is not None:
        reproduction_command += (
            f" --limit-cells-per-quiver {args.limit_cells_per_quiver}"
        )
    result = {
        "schema": (
            "cartan-two-point-dim16-ambient-c5-c6-gf2-v1"
            if full_scope_completed
            else "cartan-two-point-dim16-ambient-c5-c6-gf2-partial-v1"
        ),
        "source": str(args.input),
        "source_sha256": hashlib.sha256(input_bytes).hexdigest(),
        "program_sha256": hashlib.sha256(program_bytes).hexdigest(),
        "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"),
        "field": "GF(2)",
        "module_side": "right modules for A and A^op",
        "path_product_convention": "left to right",
        "path_order": source["path_order"],
        "scope": {
            "source_monomial_dimension": 16,
            "coordinate_counts": [5, 6],
            "expected_full_cell_count": 140,
            "expected_full_ambient_parameter_points": 6944,
            "full_scope_requested": full_scope_requested,
            "full_scope_completed": full_scope_completed,
            "max_nodes_per_orientation": args.max_nodes,
            "max_expansions_per_orientation": args.max_expansions,
            "quiver_scopes": [
                {
                    "quiver_type": scope["name"],
                    "forward_arrow_count": quiver_counts[0],
                    "backward_arrow_count": quiver_counts[1],
                    "representative_mode": scope["representative_mode"],
                    "cell_distribution": scope["cell_distribution"],
                    "expected_ambient_parameter_points": scope[
                        "ambient_parameter_points"
                    ],
                }
                for quiver_counts, scope in EXPECTED_SCOPES.items()
            ],
        },
        "representative_note": (
            "The requested 2x3 counts 29 at c=5 and 31 at c=6 use each "
            "source orbit's stored long-tip representative. The 3x3 counts "
            "34 at c=5 and 46 at c=6 re-normalize each canonical signature "
            "to a minimum-all-tail representative. Seven 3x3 cells thereby "
            "change coordinate count relative to the stored representative."
        ),
        "cycle_certificate_definition": (
            "An edge triple [source,target,discovered_multiplicity] records a "
            "reachable "
            "nonprojective indecomposable summand target of Omega(source). "
            "The retained edges are exactly the access path from a simple "
            "plus a directed cycle, and every retained edge is independently "
            "rechecked with QPA's direct-summand predicate. Node records are "
            "compact [node,dimension_vector] pairs; full module matrices are "
            "regenerated by the reproduction command rather than serialized."
        ),
        "inhomogeneity_definition": (
            "Actual inhomogeneity means that a relation in QPA's completely "
            "reduced Groebner basis has nonzero path terms of different "
            "lengths; nominal inhomogeneity only inspects selected source "
            "coordinates."
        ),
        "cells": public_cells,
        "totals": total_summary,
        "by_coordinate_count": by_coordinate_count,
        "by_quiver": by_quiver_results,
        "literal_reduced_presentation_group_count": presentation_group_count,
        "literal_reduced_presentation_multiplicity_distribution": (
            presentation_multiplicities
        ),
        "negative_points": points,
        "reproduction_command": reproduction_command,
        "full_scope_assertions_passed": full_scope_completed,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "elapsed_seconds": time.monotonic() - started,
                "output": str(args.output),
                **result["totals"],
            },
            sort_keys=True,
        ),
        flush=True,
    )
    if stopped_at_bound:
        raise RuntimeError("stopped at first cycle-search survivor or bound")


if __name__ == "__main__":
    main()
