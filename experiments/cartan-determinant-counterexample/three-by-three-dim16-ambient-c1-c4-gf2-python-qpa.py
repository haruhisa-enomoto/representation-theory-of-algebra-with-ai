#!/usr/bin/env python3
"""Audit all ambient GF(2) points in the 3x3 dimension-16 c<=4 cells."""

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


FORWARD_ARROW_COUNT = 3
BACKWARD_ARROW_COUNT = 3
EXPECTED_CELL_DISTRIBUTION = {1: 1, 2: 4, 3: 15, 4: 28}
EXPECTED_AMBIENT_PARAMETER_POINTS = 586
EXPECTED_TOTALS = {
    "cells": 48,
    "cells_represented_differently_from_source": 5,
    "ambient_parameter_points": 586,
    "finite_dimension_points": 586,
    "fixed_tip_points": 478,
    "changed_tip_points": 108,
    "nominally_inhomogeneous_points": 111,
    "actual_reduced_basis_inhomogeneous_points": 67,
    "admissible_points": 541,
    "nonadmissible_points": 45,
    "admissible_determinant_-4_points": 38,
    "admissible_determinant_-2_points": 20,
    "admissible_determinant_-1_points": 433,
    "admissible_determinant_0_points": 40,
    "admissible_determinant_1_points": 10,
    "admissible_det_minus_one_points": 433,
    "fixed_tip_admissible_det_minus_one_points": 433,
    "changed_tip_admissible_det_minus_one_points": 0,
    "nominally_inhomogeneous_admissible_det_minus_one_points": 22,
    "actual_inhomogeneous_admissible_det_minus_one_points": 22,
    "actual_homogeneous_admissible_det_minus_one_points": 411,
    "direct_cycle_certificates": 433,
    "opposite_cycle_certificates": 433,
    "either_orientation_cycle_certificates": 433,
    "both_orientation_cycle_certificates": 433,
    "orientation_bound_hits": 0,
    "points_with_any_bound_hit": 0,
    "points_surviving_both_orientation_cycle_searches": 0,
}
EXPECTED_CYCLE_LENGTH_DISTRIBUTION = {1: 12, 2: 807, 3: 47}
EXPECTED_NEGATIVE_BY_COORDINATE_COUNT = {1: 2, 2: 11, 3: 94, 4: 326}
EXPECTED_ACTUAL_INHOMOGENEOUS_NEGATIVE_BY_COORDINATE_COUNT = {
    1: 0,
    2: 1,
    3: 2,
    4: 19,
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


def endpoints(word: tuple[int, ...]) -> tuple[int, int]:
    source = 0 if word[0] < FORWARD_ARROW_COUNT else 1
    target = 1 - source if len(word) % 2 else source
    return source, target


def extensions(previous) -> set[tuple[int, ...]]:
    return {
        left + (right[-1],)
        for left in previous
        for right in previous
        if left[1:] == right[:-1]
    }


def arrow_maps():
    for forward_values in itertools.permutations(range(FORWARD_ARROW_COUNT)):
        for backward_values in itertools.permutations(range(BACKWARD_ARROW_COUNT)):
            yield {
                **{
                    index: forward_values[index] for index in range(FORWARD_ARROW_COUNT)
                },
                **{
                    FORWARD_ARROW_COUNT + index: (
                        FORWARD_ARROW_COUNT + backward_values[index]
                    )
                    for index in range(BACKWARD_ARROW_COUNT)
                },
            }
    for forward_values in itertools.permutations(range(FORWARD_ARROW_COUNT)):
        for backward_values in itertools.permutations(range(BACKWARD_ARROW_COUNT)):
            yield {
                **{
                    index: FORWARD_ARROW_COUNT + forward_values[index]
                    for index in range(FORWARD_ARROW_COUNT)
                },
                **{
                    FORWARD_ARROW_COUNT + index: backward_values[index]
                    for index in range(BACKWARD_ARROW_COUNT)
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
    forward = tuple(range(FORWARD_ARROW_COUNT))
    backward = tuple(
        range(FORWARD_ARROW_COUNT, FORWARD_ARROW_COUNT + BACKWARD_ARROW_COUNT)
    )
    candidates = {(left, right) for left in forward for right in backward}
    candidates |= {(left, right) for left in backward for right in forward}
    tips = set()
    for layer in layers:
        tips |= candidates - layer
        candidates = extensions(layer)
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
            and endpoints(word) == endpoints(tip)
            and (len(word), word) < (len(tip), tip)
        }
        if options:
            answer[tip] = frozenset(options)
    return answer


def minimum_all_tail_representative(canonical_signature: tuple) -> tuple[int, tuple]:
    layers, _ = layers_and_tips_from_signature(canonical_signature)
    candidates = []
    for arrow_map in arrow_maps():
        for opposite in (False, True):
            transformed = transformed_signature(
                layers,
                arrow_map,
                opposite=opposite,
            )
            transformed_layers, transformed_tips = layers_and_tips_from_signature(
                transformed
            )
            coordinate_count = sum(
                map(len, tail_table(transformed_layers, transformed_tips).values())
            )
            candidates.append((coordinate_count, transformed))
    return min(candidates)


def cartan_matrix(layers) -> list[list[int]]:
    matrix = [[1, FORWARD_ARROW_COUNT], [BACKWARD_ARROW_COUNT, 1]]
    for layer in layers:
        for word in layer:
            source, target = endpoints(word)
            matrix[source][target] += 1
    return matrix


def path_string(names: tuple[str, ...], word: tuple[int, ...]) -> str:
    return "*".join(names[index] for index in word)


def minimum_seed(source_orbit: dict) -> dict:
    canonical = tuple(tuple(word) for word in source_orbit["canonical_signature"])
    coordinate_count, signature = minimum_all_tail_representative(canonical)
    assert coordinate_count == source_orbit["minimum_all_tail_coordinate_count"]
    layers, tips = layers_and_tips_from_signature(signature)
    tails = tail_table(layers, tips)
    coordinates = tuple(
        (tip, tail) for tip in sorted(tails) for tail in sorted(tails[tip])
    )
    assert len(coordinates) == coordinate_count
    names = tuple(string.ascii_lowercase[: FORWARD_ARROW_COUNT + BACKWARD_ARROW_COUNT])
    cartan = cartan_matrix(layers)
    assert sum(map(sum, cartan)) == 16
    assert determinant(cartan) == -1
    return {
        "names": names,
        "signature": signature,
        "tips": tips,
        "coordinates": coordinates,
        "coordinate_count": coordinate_count,
        "normal_signature": [path_string(names, word) for word in signature],
        "minimal_tips": [path_string(names, tip) for tip in sorted(tips)],
        "tail_coordinates": [
            {
                "tip": path_string(names, tip),
                "tail": path_string(names, tail),
            }
            for tip, tail in coordinates
        ],
        "cartan_matrix": cartan,
        "source_representative_coordinate_count": len(source_orbit["tail_coordinates"]),
    }


def path_element(generators, word: tuple[int, ...]):
    answer = generators[word[0]]
    for arrow in word[1:]:
        answer = answer * generators[arrow]
    return answer


def build_coefficient_quotient(seed: dict, values: tuple[int, ...]):
    names = seed["names"]
    arrows = [("v0", "v1", names[index]) for index in range(FORWARD_ARROW_COUNT)] + [
        ("v1", "v0", names[FORWARD_ARROW_COUNT + index])
        for index in range(BACKWARD_ARROW_COUNT)
    ]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(["v0", "v1"], arrows),
    )
    generators = tuple(parent.generator(name) for name in names)
    active_tails = {tip: [] for tip in seed["tips"]}
    assert len(values) == len(seed["coordinates"])
    for coefficient, (tip, tail) in zip(values, seed["coordinates"], strict=True):
        if coefficient:
            active_tails[tip].append(tail)

    relations = []
    for tip in sorted(seed["tips"]):
        relation = path_element(generators, tip)
        for tail in active_tails[tip]:
            relation = relation + path_element(generators, tail)
        relations.append(relation)
    return parent, parent.quotient(relations)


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


def scalar_representative(value) -> int:
    representative = value.representative
    assert isinstance(representative, int)
    return representative


def module_arrow_matrices(module) -> list[list[list[int]]]:
    return [
        [[scalar_representative(value) for value in row] for row in arrow_matrix]
        for arrow_matrix in module.arrow_matrices
    ]


def syzygy_cycle_certificate(
    algebra,
    *,
    max_nodes: int,
    max_expansions: int,
) -> dict:
    modules = []
    dimension_buckets: dict[tuple[int, ...], list[int]] = {}
    adjacency: list[set[int]] = []
    edge_multiplicities: dict[tuple[int, int], int] = Counter()
    parents: list[int | None] = []
    depths: list[int] = []
    root_simple_for_node: list[int] = []
    root_simple_nodes = []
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
        root_simple_nodes.append({"simple_index": simple_index, "node": node})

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
            edge_multiplicities[(source, target)] += 1
        if bound_reason is None:
            cycle = directed_cycle(adjacency)

    cycle_edges_reverified = False
    if cycle is not None:
        for source, target in zip(cycle, cycle[1:]):
            assert not modules[target].is_projective
            assert modules[target].is_direct_summand_of(modules[source].first_syzygy())
        cycle_edges_reverified = True

    nodes = [
        {
            "node": index,
            "dimension_vector": list(module.dimension_vector),
            "radical_series": module.radical_series(),
            "arrow_matrices": module_arrow_matrices(module),
            "depth": depths[index],
            "parent": parents[index],
            "root_simple_index": root_simple_for_node[index],
        }
        for index, module in enumerate(modules)
    ]
    edges = [
        {
            "source": source,
            "target": target,
            "multiplicity": edge_multiplicities[(source, target)],
        }
        for source in range(len(adjacency))
        for target in sorted(adjacency[source])
    ]
    return {
        "status": "cycle_certified" if cycle is not None else "bounded_no_cycle",
        "bound_reason": bound_reason,
        "root_simple_nodes": root_simple_nodes,
        "nodes": nodes,
        "edges": edges,
        "cycle": cycle,
        "cycle_length": len(cycle) - 1 if cycle is not None else None,
        "access_path_from_simple": (
            access_path(parents, cycle[0]) if cycle is not None else None
        ),
        "cycle_edges_reverified_as_direct_summands": cycle_edges_reverified,
        "statistics": {
            "node_count": len(modules),
            "edge_count": len(edges),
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
    return {**answer, **graph_statistics(graphs)}


def nominally_inhomogeneous(seed: dict, values: tuple[int, ...]) -> bool:
    return any(
        coefficient and len(tip) != len(tail)
        for coefficient, (tip, tail) in zip(values, seed["coordinates"], strict=True)
    )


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
    parser.add_argument("--limit-cells", type=int)
    args = parser.parse_args()

    input_bytes = args.input.read_bytes()
    source = json.loads(input_bytes)
    if source.get("schema") == "cartan-omitted-two-point-monomial-gf2-v1":
        source = {
            **source,
            **next(
                stratum
                for stratum in source["strata"]
                if stratum["forward_arrow_count"] == FORWARD_ARROW_COUNT
                and stratum["backward_arrow_count"] == BACKWARD_ARROW_COUNT
            ),
        }
    assert isinstance(source.get("schema"), str) and source["schema"].startswith(
        "cartan-"
    )
    assert source["field"] == "GF(2)"
    assert source["forward_arrow_count"] == FORWARD_ARROW_COUNT
    assert source["backward_arrow_count"] == BACKWARD_ARROW_COUNT
    assert source["module_side"].startswith("right")
    selected_source_orbits = [
        (source_index, orbit)
        for source_index, orbit in enumerate(source["orbits"])
        if orbit["dimension"] == 16 and orbit["minimum_all_tail_coordinate_count"] <= 4
    ]
    seeds = [
        (source_index, source_orbit, minimum_seed(source_orbit))
        for source_index, source_orbit in selected_source_orbits
    ]
    distribution = Counter(seed["coordinate_count"] for _, _, seed in seeds)
    assert dict(sorted(distribution.items())) == EXPECTED_CELL_DISTRIBUTION
    assert sum(2 ** seed["coordinate_count"] for _, _, seed in seeds) == (
        EXPECTED_AMBIENT_PARAMETER_POINTS
    )
    full_scope = args.limit_cells is None
    if args.limit_cells is not None:
        seeds = seeds[: args.limit_cells]

    started = time.monotonic()
    totals: Counter = Counter()
    by_coordinate: dict[int, Counter] = defaultdict(Counter)
    points = []

    for cell_index, (source_index, source_orbit, seed) in enumerate(seeds):
        coordinate_count = seed["coordinate_count"]
        counters = (totals, by_coordinate[coordinate_count])
        represented_differently = (
            seed["source_representative_coordinate_count"] != coordinate_count
        )
        for counter in counters:
            counter["cells"] += 1
            update_count(
                counter,
                "cells_represented_differently_from_source",
                represented_differently,
            )

        cell_negative = 0
        for values in itertools.product((0, 1), repeat=coordinate_count):
            for counter in counters:
                counter["ambient_parameter_points"] += 1

            parent, quotient = build_coefficient_quotient(seed, values)
            reduced = completely_reduced_data(parent, quotient)
            expected_tips = set(seed["minimal_tips"])
            expected_nontips = {
                "v0",
                "v1",
                *seed["names"],
                *seed["normal_signature"],
            }
            fixed_tip = (
                reduced["tips"] == expected_tips
                and reduced["nontips"] == expected_nontips
            )
            nominal_inhomogeneous = nominally_inhomogeneous(seed, values)
            dimension_value = quotient.dimension()
            dimension_value = (
                int(dimension_value) if dimension_value is not None else None
            )
            admissible = quotient.is_admissible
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

            points.append(
                {
                    "point_index": len(points),
                    "source_orbit_index": source_index,
                    "source_orbit_recorded_index": source_orbit["orbit_index"],
                    "source_cell_index": cell_index,
                    "coordinate_count": coordinate_count,
                    "source_representative_coordinate_count": seed[
                        "source_representative_coordinate_count"
                    ],
                    "parameter_values": list(values),
                    "representative_normal_signature": seed["normal_signature"],
                    "representative_minimal_tips": seed["minimal_tips"],
                    "representative_tail_coordinates": seed["tail_coordinates"],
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
            )

        print(
            json.dumps(
                {
                    "cell": cell_index + 1,
                    "cells_total": len(seeds),
                    "source_orbit_index": source_index,
                    "coordinate_count": coordinate_count,
                    "determinant_minus_one_points": cell_negative,
                    "elapsed_seconds": time.monotonic() - started,
                },
                sort_keys=True,
            ),
            flush=True,
        )

    total_summary = complete_summary(totals, points)
    if full_scope:
        assert totals["cells"] == sum(EXPECTED_CELL_DISTRIBUTION.values())
        assert totals["ambient_parameter_points"] == EXPECTED_AMBIENT_PARAMETER_POINTS
        assert (
            dict(
                sorted(
                    (coordinate_count, counter["cells"])
                    for coordinate_count, counter in by_coordinate.items()
                )
            )
            == EXPECTED_CELL_DISTRIBUTION
        )
        for field, expected in EXPECTED_TOTALS.items():
            assert total_summary[field] == expected
        assert {
            int(length): count
            for length, count in total_summary["cycle_length_distribution"].items()
        } == EXPECTED_CYCLE_LENGTH_DISTRIBUTION
        assert {
            coordinate_count: counter["admissible_det_minus_one_points"]
            for coordinate_count, counter in by_coordinate.items()
        } == EXPECTED_NEGATIVE_BY_COORDINATE_COUNT
        assert {
            coordinate_count: counter[
                "actual_inhomogeneous_admissible_det_minus_one_points"
            ]
            for coordinate_count, counter in by_coordinate.items()
        } == EXPECTED_ACTUAL_INHOMOGENEOUS_NEGATIVE_BY_COORDINATE_COUNT

    presentation_groups: dict[tuple, list[int]] = defaultdict(list)
    for point in points:
        key = tuple(point["actual_completely_reduced_relations"])
        presentation_groups[key].append(point["point_index"])
    for group_index, indices in enumerate(presentation_groups.values()):
        for point_index in indices:
            points[point_index]["literal_reduced_presentation_group"] = group_index
    if full_scope:
        assert len(presentation_groups) == 433

    by_coordinate_count = [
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
        for coordinate_count, counter in sorted(by_coordinate.items())
    ]
    reproduction_command = (
        f"uv run python -u {relative_program_path()} "
        f"--input {args.input} --output {args.output} "
        f"--max-nodes {args.max_nodes} --max-expansions {args.max_expansions}"
    )
    if args.limit_cells is not None:
        reproduction_command += f" --limit-cells {args.limit_cells}"
    result = {
        "schema": "cartan-3x3-dim16-ambient-c1-c4-gf2-v1",
        "source": str(args.input),
        "source_sha256": hashlib.sha256(input_bytes).hexdigest(),
        "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"),
        "field": "GF(2)",
        "module_side": "right modules for A and A^op",
        "path_product_convention": "left to right",
        "path_order": source["path_order"],
        "scope": {
            "dimension": 16,
            "forward_arrow_count": FORWARD_ARROW_COUNT,
            "backward_arrow_count": BACKWARD_ARROW_COUNT,
            "maximum_minimum_all_tail_coordinate_count": 4,
            "cell_distribution": EXPECTED_CELL_DISTRIBUTION,
            "expected_full_ambient_parameter_points": (
                EXPECTED_AMBIENT_PARAMETER_POINTS
            ),
            "full_scope": full_scope,
            "max_nodes_per_orientation": args.max_nodes,
            "max_expansions_per_orientation": args.max_expansions,
        },
        "representative_note": (
            "Each source canonical signature is re-normalized to minimize all "
            "tail coordinates, including five cases where the source file's "
            "long-tip-oriented representative is not the minimum-all-tail "
            "representative."
        ),
        "cycle_certificate_definition": (
            "An edge M->N means QPA decomposed Omega(M), returned a "
            "nonprojective indecomposable summand isomorphic to N, and every "
            "edge on the displayed reachable directed cycle was rechecked "
            "with QPA's direct-summand predicate."
        ),
        "inhomogeneity_definition": (
            "Actual inhomogeneity means that a relation in QPA's completely "
            "reduced Groebner basis has nonzero path terms of different lengths; "
            "nominal inhomogeneity only inspects selected source coordinates."
        ),
        "totals": total_summary,
        "by_coordinate_count": by_coordinate_count,
        "literal_reduced_presentation_group_count": len(presentation_groups),
        "literal_reduced_presentation_multiplicity_distribution": dict(
            sorted(
                Counter(
                    len(indices) for indices in presentation_groups.values()
                ).items()
            )
        ),
        "negative_points": points,
        "reproduction_command": reproduction_command,
    }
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


if __name__ == "__main__":
    main()
