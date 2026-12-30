#!/usr/bin/env python3
"""Certify one nonempty c=7,...,21 layer of the original two-point GF(2) boxes."""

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


EXPECTED_CELL_COUNTS = {
    7: 14,
    8: 15,
    9: 17,
    10: 15,
    11: 5,
    12: 9,
    13: 10,
    14: 11,
    15: 4,
    16: 2,
    18: 2,
    19: 1,
    21: 1,
}
EXPECTED_TOTALS = {
    7: {
        "ambient_parameter_points": 1792,
        "admissible_points": 1602,
        "admissible_det_minus_one_points": 376,
        "fixed_tip_admissible_det_minus_one_points": 118,
        "changed_tip_admissible_det_minus_one_points": 258,
        "nominally_inhomogeneous_det_minus_one_points": 269,
        "actual_inhomogeneous_det_minus_one_points": 23,
        "both_orientation_cycle_certificates": 376,
        "bound_hits": 0,
    },
    8: {
        "ambient_parameter_points": 3840,
        "admissible_points": 3396,
        "admissible_det_minus_one_points": 813,
        "fixed_tip_admissible_det_minus_one_points": 129,
        "changed_tip_admissible_det_minus_one_points": 684,
        "nominally_inhomogeneous_det_minus_one_points": 712,
        "actual_inhomogeneous_det_minus_one_points": 88,
        "both_orientation_cycle_certificates": 813,
        "bound_hits": 0,
    },
    9: {
        "ambient_parameter_points": 8704,
        "admissible_points": 7648,
        "admissible_det_minus_one_points": 1614,
        "fixed_tip_admissible_det_minus_one_points": 216,
        "changed_tip_admissible_det_minus_one_points": 1398,
        "nominally_inhomogeneous_det_minus_one_points": 1450,
        "actual_inhomogeneous_det_minus_one_points": 230,
        "both_orientation_cycle_certificates": 1614,
        "bound_hits": 0,
    },
    10: {
        "ambient_parameter_points": 15360,
        "admissible_points": 14116,
        "admissible_det_minus_one_points": 3876,
        "fixed_tip_admissible_det_minus_one_points": 232,
        "changed_tip_admissible_det_minus_one_points": 3644,
        "nominally_inhomogeneous_det_minus_one_points": 3736,
        "actual_inhomogeneous_det_minus_one_points": 434,
        "both_orientation_cycle_certificates": 3876,
        "bound_hits": 0,
    },
    11: {
        "ambient_parameter_points": 10240,
        "admissible_points": 9672,
        "admissible_det_minus_one_points": 2292,
        "fixed_tip_admissible_det_minus_one_points": 100,
        "changed_tip_admissible_det_minus_one_points": 2192,
        "nominally_inhomogeneous_det_minus_one_points": 2244,
        "actual_inhomogeneous_det_minus_one_points": 224,
        "both_orientation_cycle_certificates": 2292,
        "bound_hits": 0,
    },
    12: {
        "ambient_parameter_points": 36864,
        "admissible_points": 34504,
        "admissible_det_minus_one_points": 4888,
        "fixed_tip_admissible_det_minus_one_points": 148,
        "changed_tip_admissible_det_minus_one_points": 4740,
        "nominally_inhomogeneous_det_minus_one_points": 4819,
        "actual_inhomogeneous_det_minus_one_points": 421,
        "both_orientation_cycle_certificates": 4888,
        "bound_hits": 0,
    },
    13: {
        "ambient_parameter_points": 81920,
        "admissible_points": 78080,
        "admissible_det_minus_one_points": 6448,
        "fixed_tip_admissible_det_minus_one_points": 244,
        "changed_tip_admissible_det_minus_one_points": 6204,
        "nominally_inhomogeneous_det_minus_one_points": 6343,
        "actual_inhomogeneous_det_minus_one_points": 751,
        "both_orientation_cycle_certificates": 6448,
        "bound_hits": 0,
    },
    14: {
        "ambient_parameter_points": 180224,
        "admissible_points": 169984,
        "admissible_det_minus_one_points": 14584,
        "fixed_tip_admissible_det_minus_one_points": 520,
        "changed_tip_admissible_det_minus_one_points": 14064,
        "nominally_inhomogeneous_det_minus_one_points": 14404,
        "actual_inhomogeneous_det_minus_one_points": 1708,
        "both_orientation_cycle_certificates": 14584,
        "bound_hits": 0,
        "cycle_length_distribution": {1: 8, 2: 29124, 3: 8, 4: 24, 5: 4},
        "maximum_nodes_before_certificate_or_bound": 10,
        "maximum_expansions_before_certificate_or_bound": 8,
        "maximum_discovery_depth_before_certificate_or_bound": 3,
    },
    15: {
        "ambient_parameter_points": 131072,
        "admissible_points": 125472,
        "admissible_det_minus_one_points": 26264,
        "fixed_tip_admissible_det_minus_one_points": 168,
        "changed_tip_admissible_det_minus_one_points": 26096,
        "nominally_inhomogeneous_det_minus_one_points": 26236,
        "actual_inhomogeneous_det_minus_one_points": 1236,
        "both_orientation_cycle_certificates": 26264,
        "bound_hits": 0,
        "cycle_length_distribution": {1: 21, 2: 52489, 3: 2, 4: 16},
        "maximum_nodes_before_certificate_or_bound": 12,
        "maximum_expansions_before_certificate_or_bound": 8,
        "maximum_discovery_depth_before_certificate_or_bound": 3,
    },
    16: {
        "ambient_parameter_points": 131072,
        "admissible_points": 124928,
        "admissible_det_minus_one_points": 5836,
        "fixed_tip_admissible_det_minus_one_points": 44,
        "changed_tip_admissible_det_minus_one_points": 5792,
        "nominally_inhomogeneous_det_minus_one_points": 5827,
        "actual_inhomogeneous_det_minus_one_points": 227,
        "both_orientation_cycle_certificates": 5836,
        "bound_hits": 0,
        "cycle_length_distribution": {2: 11672},
        "maximum_nodes_before_certificate_or_bound": 7,
        "maximum_expansions_before_certificate_or_bound": 6,
        "maximum_discovery_depth_before_certificate_or_bound": 3,
    },
    18: {
        "ambient_parameter_points": 524288,
        "admissible_points": 506944,
        "admissible_det_minus_one_points": 165032,
        "fixed_tip_admissible_det_minus_one_points": 376,
        "changed_tip_admissible_det_minus_one_points": 164656,
        "nominally_inhomogeneous_det_minus_one_points": 164904,
        "actual_inhomogeneous_det_minus_one_points": 7496,
        "both_orientation_cycle_certificates": 165032,
        "bound_hits": 0,
        "cycle_length_distribution": {2: 329996, 4: 60, 6: 8},
        "maximum_nodes_before_certificate_or_bound": 13,
        "maximum_expansions_before_certificate_or_bound": 10,
        "maximum_discovery_depth_before_certificate_or_bound": 4,
    },
    19: {
        "ambient_parameter_points": 524288,
        "admissible_points": 507904,
        "admissible_det_minus_one_points": 40640,
        "fixed_tip_admissible_det_minus_one_points": 40,
        "changed_tip_admissible_det_minus_one_points": 40600,
        "nominally_inhomogeneous_det_minus_one_points": 40638,
        "actual_inhomogeneous_det_minus_one_points": 206,
        "both_orientation_cycle_certificates": 40640,
        "bound_hits": 0,
        "cycle_length_distribution": {2: 81280},
        "maximum_nodes_before_certificate_or_bound": 6,
        "maximum_expansions_before_certificate_or_bound": 4,
        "maximum_discovery_depth_before_certificate_or_bound": 2,
    },
    21: {
        "ambient_parameter_points": 2097152,
        "admissible_points": 2064384,
        "admissible_det_minus_one_points": 163372,
        "fixed_tip_admissible_det_minus_one_points": 132,
        "changed_tip_admissible_det_minus_one_points": 163240,
        "nominally_inhomogeneous_det_minus_one_points": 163364,
        "actual_inhomogeneous_det_minus_one_points": 1300,
        "both_orientation_cycle_certificates": 163372,
        "bound_hits": 0,
        "cycle_length_distribution": {2: 326744},
        "maximum_nodes_before_certificate_or_bound": 7,
        "maximum_expansions_before_certificate_or_bound": 4,
        "maximum_discovery_depth_before_certificate_or_bound": 2,
    },
}
EXPECTED_PER_CELL_DET_MINUS_ONE = {
    14: (64, 40, 144, 520, 368, 112, 336, 5008, 5248, 1376, 1368),
    15: (10192, 2728, 10584, 2760),
    16: (5544, 292),
    18: (81216, 83816),
    19: (40640,),
    21: (163372,),
}
EXPECTED_PRESENTATION_GROUPS = {
    14: {
        "count": 782,
        "multiplicity_distribution": {
            1: 584,
            2: 40,
            4: 36,
            10: 4,
            16: 40,
            26: 20,
            32: 22,
            256: 28,
            288: 3,
            624: 4,
            1344: 1,
        },
    },
    15: {
        "count": 352,
        "multiplicity_distribution": {
            1: 168,
            2: 16,
            3: 32,
            4: 24,
            6: 12,
            7: 8,
            12: 12,
            24: 12,
            30: 16,
            32: 12,
            538: 16,
            540: 12,
            568: 6,
            576: 1,
            672: 4,
            2688: 1,
        },
    },
    16: {
        "count": 88,
        "multiplicity_distribution": {
            1: 44,
            2: 12,
            4: 4,
            13: 16,
            14: 4,
            28: 4,
            1344: 4,
        },
    },
    18: {
        "count": 691,
        "multiplicity_distribution": {
            1: 376,
            3: 64,
            4: 48,
            5: 64,
            6: 24,
            24: 28,
            96: 24,
            252: 4,
            254: 24,
            4338: 6,
            4340: 4,
            4342: 12,
            4346: 6,
            4592: 3,
            4596: 4,
        },
    },
    19: {
        "count": 61,
        "multiplicity_distribution": {1: 40, 14: 20, 40320: 1},
    },
    21: {
        "count": 186,
        "multiplicity_distribution": {1: 132, 28: 30, 56: 20, 40320: 4},
    },
}
COUNT_FIELDS = (
    "cells",
    "ambient_parameter_points",
    "admissible_points",
    "admissible_det_minus_one_points",
    "fixed_tip_admissible_det_minus_one_points",
    "changed_tip_admissible_det_minus_one_points",
    "nominally_inhomogeneous_det_minus_one_points",
    "actual_inhomogeneous_det_minus_one_points",
    "direct_cycle_certificates",
    "opposite_cycle_certificates",
    "both_orientation_cycle_certificates",
    "bound_hits",
)


def determinant(matrix: list[list[int]]) -> int:
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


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


def completely_reduced_data(
    parent, quotient
) -> tuple[list[str], set[str], set[str], bool]:
    reduced = quotient.groebner_basis.completely_reduced_basis()
    basis = reduced.as_list
    relations = [str(relation) for relation in basis]
    tips = {
        str(parent.tip_monomial_and_coefficient_of_vector([relation])[1])
        for relation in basis
    }
    nontips = {str(value) for value in reduced.nontips()}
    inhomogeneous = any(
        len({int(path.length) for path, _coefficient in relation.terms}) > 1
        for relation in basis
    )
    return relations, tips, nontips, inhomogeneous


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
    """Explore reachable indecomposable syzygy summands until the first cycle."""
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


def final_summary(counter: Counter, negative_points: list[dict]) -> dict:
    graphs = [
        graph
        for point in negative_points
        for graph in (point["direct_cycle"], point["opposite_cycle"])
    ]
    answer = dict(counter)
    for field in COUNT_FIELDS:
        answer.setdefault(field, 0)
    answer.update(
        {
            "cycle_length_distribution": dict(
                sorted(Counter(graph["cycle_length"] for graph in graphs).items())
            ),
            "maximum_nodes_before_certificate_or_bound": max(
                (graph["statistics"]["node_count"] for graph in graphs), default=0
            ),
            "maximum_expansions_before_certificate_or_bound": max(
                (graph["statistics"]["expansions"] for graph in graphs), default=0
            ),
            "maximum_discovery_depth_before_certificate_or_bound": max(
                (graph["statistics"]["maximum_discovery_depth"] for graph in graphs),
                default=0,
            ),
        }
    )
    return answer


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
    parser.add_argument("--max-nodes", default=64, type=int)
    parser.add_argument("--max-expansions", default=64, type=int)
    parser.add_argument("--coordinate-count", default=7, type=int)
    parser.add_argument(
        "--compact",
        action="store_true",
        help="omit per-point certificates after checking and aggregating them",
    )
    args = parser.parse_args()

    input_bytes = args.input.read_bytes()
    source = json.loads(input_bytes)
    assert source["schema"] == "cartan-two-point-monomial-seed-frontier-gf2-v1"
    assert source["field"] == "GF(2)"
    assert source["module_side"] == "right"
    seeds = [
        (seed_index, seed)
        for seed_index, seed in enumerate(source["seed_orbits"])
        if seed["coordinate_count"] == args.coordinate_count
    ]
    cell_distribution = Counter(seed["coordinate_count"] for _, seed in seeds)
    expected_cells = EXPECTED_CELL_COUNTS[args.coordinate_count]
    assert dict(sorted(cell_distribution.items())) == {
        args.coordinate_count: expected_cells
    }

    started = time.monotonic()
    all_counts: Counter = Counter()
    coordinate_counts: dict[int, Counter] = defaultdict(Counter)
    quiver_counts: dict[str, Counter] = defaultdict(Counter)
    negative_points = []
    cell_summaries = []

    for cell_index, (seed_index, seed) in enumerate(seeds):
        coordinate_count = seed["coordinate_count"]
        quiver_type = f"{seed['forward_arrow_count']}x{seed['backward_arrow_count']}"
        group_counters = (
            all_counts,
            coordinate_counts[coordinate_count],
            quiver_counts[quiver_type],
        )
        for counter in group_counters:
            counter["cells"] += 1

        cell_negative_points = 0
        for values in itertools.product((0, 1), repeat=coordinate_count):
            for counter in group_counters:
                counter["ambient_parameter_points"] += 1

            names, parent, quotient = build_coefficient_quotient(seed, values)
            (
                reduced_relations,
                actual_tips,
                actual_nontips,
                actual_inhomogeneous,
            ) = completely_reduced_data(parent, quotient)
            expected_tips = set(seed["minimal_tips"])
            expected_nontips = {
                "v0",
                "v1",
                *names,
                *seed["normal_signature"],
            }
            fixed_tip = (
                actual_tips == expected_tips and actual_nontips == expected_nontips
            )
            dimension_value = quotient.dimension()
            assert dimension_value is not None
            dimension_value = int(dimension_value)
            admissible = quotient.is_admissible
            for counter in group_counters:
                update_count(counter, "admissible_points", admissible)
            if not admissible:
                continue

            algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
            cartan = algebra.cartan_matrix()
            assert cartan is not None
            cartan_determinant = determinant(cartan)
            if cartan_determinant != -1:
                continue

            cell_negative_points += 1
            nominally_inhomogeneous = any(
                coefficient
                and len(coordinate["tip"].split("*"))
                != len(coordinate["tail"].split("*"))
                for coefficient, coordinate in zip(
                    values, seed["tail_coordinates"], strict=True
                )
            )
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
            for counter in group_counters:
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
                    "nominally_inhomogeneous_det_minus_one_points",
                    nominally_inhomogeneous,
                )
                update_count(
                    counter,
                    "actual_inhomogeneous_det_minus_one_points",
                    actual_inhomogeneous,
                )
                update_count(counter, "direct_cycle_certificates", direct_certified)
                update_count(counter, "opposite_cycle_certificates", opposite_certified)
                update_count(
                    counter,
                    "both_orientation_cycle_certificates",
                    direct_certified and opposite_certified,
                )
                update_count(
                    counter,
                    "bound_hits",
                    not direct_certified or not opposite_certified,
                )

            negative_points.append(
                {
                    "point_index": len(negative_points),
                    "source_seed_orbit_index": seed_index,
                    "source_cell_index_within_selected_coordinate_count": cell_index,
                    "forward_arrow_count": seed["forward_arrow_count"],
                    "backward_arrow_count": seed["backward_arrow_count"],
                    "coordinate_count": coordinate_count,
                    "parameter_values": list(values),
                    "fixed_tip": fixed_tip,
                    "nominally_inhomogeneous": nominally_inhomogeneous,
                    "actual_reduced_basis_inhomogeneous": actual_inhomogeneous,
                    "dimension": dimension_value,
                    "loewy_length": quotient.loewy_length,
                    "cartan_matrix": cartan,
                    "cartan_determinant": cartan_determinant,
                    "actual_completely_reduced_relations": reduced_relations,
                    "actual_completely_reduced_tips": sorted(actual_tips),
                    "actual_nontips": sorted(actual_nontips),
                    "direct_cycle": direct_cycle,
                    "opposite_cycle": opposite_cycle,
                }
            )
            if not direct_certified or not opposite_certified:
                print(
                    json.dumps(
                        {"ALERT_UNRESOLVED_POINT": negative_points[-1]},
                        sort_keys=True,
                    ),
                    flush=True,
                )

        cell_summary = {
            "cell": cell_index + 1,
            "cells_total": len(seeds),
            "source_seed_orbit_index": seed_index,
            "coordinate_count": coordinate_count,
            "determinant_minus_one_points": cell_negative_points,
        }
        cell_summaries.append(cell_summary)
        print(json.dumps(cell_summary, sort_keys=True), flush=True)

    total_summary = final_summary(all_counts, negative_points)
    assert total_summary["cells"] == expected_cells
    assert total_summary["ambient_parameter_points"] == (
        expected_cells * 2**args.coordinate_count
    )
    for field, expected in EXPECTED_TOTALS[args.coordinate_count].items():
        assert total_summary[field] == expected
    if args.coordinate_count in EXPECTED_PER_CELL_DET_MINUS_ONE:
        assert tuple(
            cell["determinant_minus_one_points"] for cell in cell_summaries
        ) == EXPECTED_PER_CELL_DET_MINUS_ONE[args.coordinate_count]

    presentation_groups: dict[tuple, list[int]] = defaultdict(list)
    for point in negative_points:
        key = (
            point["forward_arrow_count"],
            point["backward_arrow_count"],
            tuple(point["actual_completely_reduced_relations"]),
        )
        presentation_groups[key].append(point["point_index"])
    for group_index, indices in enumerate(presentation_groups.values()):
        for point_index in indices:
            negative_points[point_index]["literal_reduced_presentation_group"] = (
                group_index
            )
    multiplicity_distribution = dict(
        sorted(Counter(len(indices) for indices in presentation_groups.values()).items())
    )
    if args.coordinate_count in EXPECTED_PRESENTATION_GROUPS:
        expected_groups = EXPECTED_PRESENTATION_GROUPS[args.coordinate_count]
        assert len(presentation_groups) == expected_groups["count"]
        assert (
            multiplicity_distribution
            == expected_groups["multiplicity_distribution"]
        )

    by_coordinate_count = [
        {
            "coordinate_count": coordinate_count,
            **final_summary(
                counter,
                [
                    point
                    for point in negative_points
                    if point["coordinate_count"] == coordinate_count
                ],
            ),
        }
        for coordinate_count, counter in sorted(coordinate_counts.items())
    ]
    by_quiver = [
        {
            "quiver_type": quiver_type,
            **final_summary(
                counter,
                [
                    point
                    for point in negative_points
                    if (
                        f"{point['forward_arrow_count']}x"
                        f"{point['backward_arrow_count']}"
                    )
                    == quiver_type
                ],
            ),
        }
        for quiver_type, counter in sorted(quiver_counts.items())
    ]

    reproduction_command = (
        f"uv run python -u {relative_program_path()} "
        f"--input {args.input} --output {args.output} "
        f"--max-nodes {args.max_nodes} --max-expansions {args.max_expansions} "
        f"--coordinate-count {args.coordinate_count}"
    )
    if args.compact:
        reproduction_command += " --compact"
    result = {
        "schema": "cartan-two-point-original-single-c-ambient-gf2-v1",
        "source_frontier": str(args.input),
        "source_frontier_sha256": hashlib.sha256(input_bytes).hexdigest(),
        "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"),
        "field": "GF(2)",
        "module_side": "right modules for A and A^op",
        "path_product_convention": "left to right",
        "path_order": source["path_order"],
        "inhomogeneity_definition": (
            "Actual inhomogeneity means that a relation in QPA's completely "
            "reduced Groebner basis has nonzero path terms of different lengths; "
            "nominal inhomogeneity only inspects the selected source coordinates."
        ),
        "scope": {
            "coordinate_count": args.coordinate_count,
            "cell_distribution": dict(sorted(cell_distribution.items())),
            "max_nodes_per_orientation": args.max_nodes,
            "max_expansions_per_orientation": args.max_expansions,
        },
        "cycle_certificate_definition": (
            "An edge M->N means QPA decomposed Omega(M), returned a "
            "nonprojective indecomposable summand isomorphic to N, and every "
            "edge on the displayed reachable directed cycle was rechecked "
            "with QPA's direct-summand predicate."
        ),
        "totals": total_summary,
        "by_coordinate_count": by_coordinate_count,
        "by_quiver": by_quiver,
        "cell_summaries": cell_summaries,
        "literal_reduced_presentation_group_count": len(presentation_groups),
        "literal_reduced_presentation_multiplicity_distribution": (
            multiplicity_distribution
        ),
        "negative_point_count": len(negative_points),
        "negative_points": [] if args.compact else negative_points,
        "point_certificates_omitted_after_verification": args.compact,
        "reproduction_command": reproduction_command,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "elapsed_seconds": time.monotonic() - started,
                "output": str(args.output),
                "literal_reduced_presentation_group_count": len(presentation_groups),
                **total_summary,
            },
            sort_keys=True,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
