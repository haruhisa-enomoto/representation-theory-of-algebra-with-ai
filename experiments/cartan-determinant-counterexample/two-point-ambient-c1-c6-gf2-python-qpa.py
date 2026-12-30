#!/usr/bin/env python3
"""Certify all determinant-negative points in the two-point c<=6 boxes."""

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


MAXIMUM_COORDINATE_COUNT = 6
EXPECTED_CELL_DISTRIBUTION = {1: 4, 2: 4, 3: 4, 4: 11, 5: 10, 6: 9}
EXPECTED_TOTALS = {
    "cells": 42,
    "ambient_parameter_points": 1128,
    "admissible_points": 952,
    "admissible_det_minus_one_points": 306,
    "fixed_tip_admissible_det_minus_one_points": 178,
    "changed_tip_admissible_det_minus_one_points": 128,
    "actual_inhomogeneous_det_minus_one_points": 55,
    "direct_cycle_certificates": 306,
    "opposite_cycle_certificates": 306,
    "both_orientation_cycle_certificates": 306,
    "bound_hits": 0,
}
EXPECTED_BY_COORDINATE_COUNT = {
    1: (4, 8, 6, 6, 6, 0, 0),
    2: (4, 16, 10, 7, 6, 1, 1),
    3: (4, 32, 28, 16, 16, 0, 0),
    4: (11, 176, 144, 57, 42, 15, 13),
    5: (10, 320, 280, 88, 58, 30, 27),
    6: (9, 576, 484, 132, 50, 82, 14),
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
    args = parser.parse_args()

    input_bytes = args.input.read_bytes()
    source = json.loads(input_bytes)
    assert source["schema"] == "cartan-two-point-monomial-seed-frontier-gf2-v1"
    assert source["field"] == "GF(2)"
    assert source["module_side"] == "right"
    seeds = [
        (seed_index, seed)
        for seed_index, seed in enumerate(source["seed_orbits"])
        if seed["coordinate_count"] <= MAXIMUM_COORDINATE_COUNT
    ]
    cell_distribution = Counter(seed["coordinate_count"] for _, seed in seeds)
    assert dict(sorted(cell_distribution.items())) == EXPECTED_CELL_DISTRIBUTION

    started = time.monotonic()
    all_counts: Counter = Counter()
    coordinate_counts: dict[int, Counter] = defaultdict(Counter)
    quiver_counts: dict[str, Counter] = defaultdict(Counter)
    negative_points = []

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
                    "source_cell_index_within_c_leq_6": cell_index,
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

        print(
            json.dumps(
                {
                    "cell": cell_index + 1,
                    "cells_total": len(seeds),
                    "source_seed_orbit_index": seed_index,
                    "coordinate_count": coordinate_count,
                    "determinant_minus_one_points": cell_negative_points,
                },
                sort_keys=True,
            ),
            flush=True,
        )

    total_summary = final_summary(all_counts, negative_points)
    for field, expected in EXPECTED_TOTALS.items():
        assert total_summary[field] == expected
    for coordinate_count, expected in EXPECTED_BY_COORDINATE_COUNT.items():
        counter = coordinate_counts[coordinate_count]
        observed = (
            counter["cells"],
            counter["ambient_parameter_points"],
            counter["admissible_points"],
            counter["admissible_det_minus_one_points"],
            counter["fixed_tip_admissible_det_minus_one_points"],
            counter["changed_tip_admissible_det_minus_one_points"],
            counter["actual_inhomogeneous_det_minus_one_points"],
        )
        assert observed == expected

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
        f"--max-nodes {args.max_nodes} --max-expansions {args.max_expansions}"
    )
    result = {
        "schema": "cartan-two-point-ambient-c1-c6-gf2-v1",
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
            "maximum_coordinate_count": MAXIMUM_COORDINATE_COUNT,
            "cell_distribution": EXPECTED_CELL_DISTRIBUTION,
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
        "literal_reduced_presentation_group_count": len(presentation_groups),
        "literal_reduced_presentation_multiplicity_distribution": dict(
            sorted(
                Counter(
                    len(indices) for indices in presentation_groups.values()
                ).items()
            )
        ),
        "negative_points": negative_points,
        "reproduction_command": reproduction_command,
    }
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
