#!/usr/bin/env python3
"""Audit the recorded two-point c<=4 coefficient cells over GF(3)."""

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


FIELD_ORDER = 3
MAXIMUM_COORDINATE_COUNT = 4
EXPECTED_CELL_DISTRIBUTION = {1: 4, 2: 4, 3: 4, 4: 11}
EXPECTED_AMBIENT_PARAMETER_POINTS = 1_047
EXPECTED_RESULT_TOTALS = {
    "cells": 23,
    "ambient_parameter_points": 1_047,
    "finite_dimension_points": 1_047,
    "admissible_points": 847,
    "nonadmissible_points": 200,
    "admissible_determinant_-4_points": 2,
    "admissible_determinant_-2_points": 36,
    "admissible_determinant_-1_points": 283,
    "admissible_determinant_0_points": 220,
    "admissible_determinant_1_points": 54,
    "admissible_determinant_2_points": 150,
    "admissible_determinant_3_points": 102,
    "admissible_det_minus_one_points": 283,
    "fixed_tip_admissible_det_minus_one_points": 157,
    "changed_tip_admissible_det_minus_one_points": 126,
    "actual_inhomogeneous_admissible_det_minus_one_points": 36,
    "direct_cycle_certificates": 283,
    "opposite_cycle_certificates": 283,
    "both_orientation_cycle_certificates": 283,
    "unresolved_orientation_tests": 0,
}
QUIVER_TYPES = ((1, 2), (1, 3), (1, 4), (2, 2))
SUMMARY_FIELDS = (
    "cells",
    "ambient_parameter_points",
    "finite_dimension_points",
    "admissible_points",
    "nonadmissible_points",
    "fixed_tip_points",
    "changed_tip_points",
    "nominally_inhomogeneous_points",
    "actual_reduced_basis_inhomogeneous_points",
    "admissible_det_minus_one_points",
    "fixed_tip_admissible_det_minus_one_points",
    "changed_tip_admissible_det_minus_one_points",
    "nominally_inhomogeneous_admissible_det_minus_one_points",
    "actual_inhomogeneous_admissible_det_minus_one_points",
    "direct_cycle_certificates",
    "opposite_cycle_certificates",
    "both_orientation_cycle_certificates",
    "unresolved_orientation_tests",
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
    field = qpa.Field.prime(FIELD_ORDER)
    parent = qpa.PathAlgebra(field, qpa.Quiver(["v0", "v1"], arrows))
    generators = {name: parent.generator(name) for name in names}
    active_tails: dict[str, list[tuple[int, str]]] = {
        tip: [] for tip in seed["minimal_tips"]
    }
    coordinates = seed["tail_coordinates"]
    assert len(values) == len(coordinates) == seed["coordinate_count"]
    for coefficient, coordinate in zip(values, coordinates, strict=True):
        assert coefficient in (0, 1, 2)
        scalar = field.element(coefficient)
        assert scalar.representative == coefficient
        if coefficient:
            active_tails[coordinate["tip"]].append((coefficient, coordinate["tail"]))

    relations = []
    for tip in seed["minimal_tips"]:
        relation = path_element(generators, tip)
        for coefficient, tail in active_tails[tip]:
            tail_element = path_element(generators, tail)
            relation = relation + tail_element.scale_left(field.element(coefficient))
        relations.append(relation)
    return names, parent, parent.quotient(relations)


def corner_dimension_matrix(
    nontips: set[str],
    names: tuple[str, ...],
    forward_count: int,
) -> list[list[int]]:
    endpoints = {
        name: ((0, 1) if index < forward_count else (1, 0))
        for index, name in enumerate(names)
    }
    matrix = [[0, 0], [0, 0]]
    for path in nontips:
        if path == "v0":
            source = target = 0
        elif path == "v1":
            source = target = 1
        else:
            arrows = path.split("*")
            assert all(arrow in endpoints for arrow in arrows)
            for left, right in zip(arrows, arrows[1:]):
                assert endpoints[left][1] == endpoints[right][0]
            source = endpoints[arrows[0]][0]
            target = endpoints[arrows[-1]][1]
        matrix[source][target] += 1
    return matrix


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

    access = access_path(parents, cycle[0]) if cycle is not None else None
    witness_edges_reverified = False
    if cycle is not None:
        witness_pairs: list[tuple[int, int]] = []
        for pair in [*zip(access, access[1:]), *zip(cycle, cycle[1:])]:
            if pair not in witness_pairs:
                witness_pairs.append(pair)
        recheck_syzygies = {}
        for source, target in witness_pairs:
            assert target in adjacency[source]
            assert not modules[target].is_projective
            if source not in recheck_syzygies:
                recheck_syzygies[source] = modules[source].first_syzygy()
            assert modules[target].is_direct_summand_of(recheck_syzygies[source])
        witness_edges_reverified = True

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
        "status": (
            "cycle_certified"
            if cycle is not None
            else ("search_bound" if bound_reason is not None else "acyclic_exhausted")
        ),
        "bound_reason": bound_reason,
        "root_simple_nodes": root_simple_nodes,
        "nodes": nodes,
        "edges": edges,
        "cycle": cycle,
        "cycle_length": len(cycle) - 1 if cycle is not None else None,
        "access_path_from_simple": access,
        "cycle_edges_reverified_as_direct_summands": witness_edges_reverified,
        "access_and_cycle_edges_reverified_as_direct_summands": (
            witness_edges_reverified
        ),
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


def update(counter: Counter, field: str, condition: bool = True) -> None:
    if condition:
        counter[field] += 1


def cycle_summary(graphs: list[dict]) -> dict:
    certified = [graph for graph in graphs if graph["status"] == "cycle_certified"]
    return {
        "cycle_length_distribution": dict(
            sorted(Counter(graph["cycle_length"] for graph in certified).items())
        ),
        "bound_reason_distribution": dict(
            sorted(
                Counter(
                    graph["bound_reason"]
                    for graph in graphs
                    if graph["status"] != "cycle_certified"
                ).items(),
                key=lambda item: str(item[0]),
            )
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


def final_summary(counter: Counter, negative_points: list[dict]) -> dict:
    answer = dict(counter)
    for field in SUMMARY_FIELDS:
        answer.setdefault(field, 0)
    graphs = [
        graph
        for point in negative_points
        for graph in (point["direct_cycle"], point["opposite_cycle"])
    ]
    answer.update(cycle_summary(graphs))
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
    assert [
        (row["forward_arrows"], row["backward_arrows"])
        for row in source["quiver_types"]
    ] == list(QUIVER_TYPES)
    seeds = [
        (seed_index, seed)
        for seed_index, seed in enumerate(source["seed_orbits"])
        if seed["coordinate_count"] <= MAXIMUM_COORDINATE_COUNT
    ]
    cell_distribution = Counter(seed["coordinate_count"] for _, seed in seeds)
    assert dict(sorted(cell_distribution.items())) == EXPECTED_CELL_DISTRIBUTION
    assert len(seeds) == 23
    assert sum(FIELD_ORDER ** seed["coordinate_count"] for _, seed in seeds) == (
        EXPECTED_AMBIENT_PARAMETER_POINTS
    )

    started = time.monotonic()
    all_counts: Counter = Counter()
    coordinate_counts: dict[int, Counter] = defaultdict(Counter)
    quiver_counts: dict[tuple[int, int], Counter] = defaultdict(Counter)
    all_points: list[dict] = []
    negative_points: list[dict] = []

    for cell_index, (seed_index, seed) in enumerate(seeds):
        coordinate_count = seed["coordinate_count"]
        quiver_type = (
            seed["forward_arrow_count"],
            seed["backward_arrow_count"],
        )
        assert quiver_type in QUIVER_TYPES
        counters = (
            all_counts,
            coordinate_counts[coordinate_count],
            quiver_counts[quiver_type],
        )
        for counter in counters:
            counter["cells"] += 1

        cell_negative_points = 0
        for values in itertools.product(range(FIELD_ORDER), repeat=coordinate_count):
            for counter in counters:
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
            nominally_inhomogeneous = any(
                coefficient
                and len(coordinate["tip"].split("*"))
                != len(coordinate["tail"].split("*"))
                for coefficient, coordinate in zip(
                    values, seed["tail_coordinates"], strict=True
                )
            )
            dimension_value = quotient.dimension()
            assert dimension_value is not None
            dimension_value = int(dimension_value)
            assert dimension_value == len(actual_nontips)
            cartan = corner_dimension_matrix(
                actual_nontips,
                names,
                seed["forward_arrow_count"],
            )
            assert sum(map(sum, cartan)) == dimension_value
            cartan_determinant = determinant(cartan)
            admissible = quotient.is_admissible
            assert isinstance(admissible, bool)
            qpa_cartan_verified = False
            loewy_length = None
            if admissible:
                algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
                qpa_cartan = algebra.cartan_matrix()
                assert qpa_cartan is not None
                assert qpa_cartan == cartan
                qpa_cartan_verified = True
                loewy_length = quotient.loewy_length
            if not any(values):
                assert fixed_tip
                assert dimension_value == seed["dimension"]

            for counter in counters:
                counter["finite_dimension_points"] += 1
                update(counter, "admissible_points", admissible)
                update(counter, "nonadmissible_points", not admissible)
                update(counter, "fixed_tip_points", fixed_tip)
                update(counter, "changed_tip_points", not fixed_tip)
                update(
                    counter,
                    "nominally_inhomogeneous_points",
                    nominally_inhomogeneous,
                )
                update(
                    counter,
                    "actual_reduced_basis_inhomogeneous_points",
                    actual_inhomogeneous,
                )
                counter[f"dimension_{dimension_value}_points"] += 1
                if admissible:
                    counter[f"admissible_determinant_{cartan_determinant}_points"] += 1

            point_index = len(all_points)
            point = {
                "point_index": point_index,
                "source_seed_orbit_index": seed_index,
                "source_cell_index_within_c_leq_4": cell_index,
                "forward_arrow_count": seed["forward_arrow_count"],
                "backward_arrow_count": seed["backward_arrow_count"],
                "coordinate_count": coordinate_count,
                "parameter_values": list(values),
                "fixed_tip": fixed_tip,
                "nominally_inhomogeneous": nominally_inhomogeneous,
                "actual_reduced_basis_inhomogeneous": actual_inhomogeneous,
                "finite_dimension": True,
                "dimension": dimension_value,
                "admissible": admissible,
                "loewy_length": loewy_length,
                "cartan_matrix": cartan,
                "cartan_determinant": cartan_determinant,
                "qpa_cartan_matrix_verified": qpa_cartan_verified,
                "actual_completely_reduced_relations": reduced_relations,
                "actual_completely_reduced_tips": sorted(actual_tips),
                "actual_nontips": sorted(actual_nontips),
            }
            all_points.append(point)

            if not admissible or cartan_determinant != -1:
                continue

            cell_negative_points += 1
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
                update(
                    counter,
                    "fixed_tip_admissible_det_minus_one_points",
                    fixed_tip,
                )
                update(
                    counter,
                    "changed_tip_admissible_det_minus_one_points",
                    not fixed_tip,
                )
                update(
                    counter,
                    "nominally_inhomogeneous_admissible_det_minus_one_points",
                    nominally_inhomogeneous,
                )
                update(
                    counter,
                    "actual_inhomogeneous_admissible_det_minus_one_points",
                    actual_inhomogeneous,
                )
                update(counter, "direct_cycle_certificates", direct_certified)
                update(counter, "opposite_cycle_certificates", opposite_certified)
                update(
                    counter,
                    "both_orientation_cycle_certificates",
                    direct_certified and opposite_certified,
                )
                update(
                    counter,
                    "unresolved_orientation_tests",
                    not direct_certified or not opposite_certified,
                )
            negative_point = {
                "negative_point_index": len(negative_points),
                "point_index": point_index,
                "source_seed_orbit_index": seed_index,
                "source_cell_index_within_c_leq_4": cell_index,
                "parameter_values": list(values),
                "direct_cycle": direct_cycle,
                "opposite_cycle": opposite_cycle,
            }
            negative_points.append(negative_point)
            if not direct_certified or not opposite_certified:
                print(
                    json.dumps(
                        {
                            "alert": "unresolved_admissible_det_minus_one_point",
                            "point_index": point_index,
                            "source_seed_orbit_index": seed_index,
                            "parameter_values": values,
                            "direct_status": direct_cycle["status"],
                            "direct_bound_reason": direct_cycle["bound_reason"],
                            "opposite_status": opposite_cycle["status"],
                            "opposite_bound_reason": opposite_cycle["bound_reason"],
                        },
                        sort_keys=True,
                    ),
                    flush=True,
                )

        print(
            json.dumps(
                {
                    "cell": cell_index + 1,
                    "cells_total": len(seeds),
                    "source_seed_orbit_index": seed_index,
                    "quiver_type": f"{quiver_type[0]}x{quiver_type[1]}",
                    "coordinate_count": coordinate_count,
                    "assignments": FIELD_ORDER**coordinate_count,
                    "determinant_minus_one_points": cell_negative_points,
                    "elapsed_seconds": time.monotonic() - started,
                },
                sort_keys=True,
            ),
            flush=True,
        )

    assert len(all_points) == EXPECTED_AMBIENT_PARAMETER_POINTS
    assert all_counts["ambient_parameter_points"] == EXPECTED_AMBIENT_PARAMETER_POINTS
    assert all_counts["finite_dimension_points"] == EXPECTED_AMBIENT_PARAMETER_POINTS
    assert (
        all_counts["admissible_points"] + all_counts["nonadmissible_points"]
        == EXPECTED_AMBIENT_PARAMETER_POINTS
    )
    assert (
        all_counts["fixed_tip_points"] + all_counts["changed_tip_points"]
        == EXPECTED_AMBIENT_PARAMETER_POINTS
    )
    assert len(negative_points) == all_counts["admissible_det_minus_one_points"]
    assert (
        sum(
            count
            for field, count in all_counts.items()
            if field.startswith("admissible_determinant_")
        )
        == all_counts["admissible_points"]
    )

    total_summary = final_summary(all_counts, negative_points)
    for field, expected in EXPECTED_RESULT_TOTALS.items():
        assert total_summary[field] == expected
    assert total_summary["bound_reason_distribution"] == {}
    assert total_summary["cycle_length_distribution"] == {
        1: 52,
        2: 484,
        3: 21,
        4: 9,
    }
    by_coordinate_count = [
        {
            "coordinate_count": coordinate_count,
            **final_summary(
                coordinate_counts[coordinate_count],
                [
                    point
                    for point in negative_points
                    if all_points[point["point_index"]]["coordinate_count"]
                    == coordinate_count
                ],
            ),
        }
        for coordinate_count in sorted(EXPECTED_CELL_DISTRIBUTION)
    ]
    by_quiver = [
        {
            "quiver_type": f"{forward_count}x{backward_count}",
            **final_summary(
                quiver_counts[(forward_count, backward_count)],
                [
                    point
                    for point in negative_points
                    if (
                        all_points[point["point_index"]]["forward_arrow_count"],
                        all_points[point["point_index"]]["backward_arrow_count"],
                    )
                    == (forward_count, backward_count)
                ],
            ),
        }
        for forward_count, backward_count in QUIVER_TYPES
    ]

    program_bytes = Path(__file__).read_bytes()
    reproduction_command = (
        f"uv run python -u {relative_program_path()} "
        f"--input {args.input} --output {args.output} "
        f"--max-nodes {args.max_nodes} --max-expansions {args.max_expansions}"
    )
    result = {
        "schema": "cartan-two-point-ambient-c1-c4-gf3-v1",
        "source_frontier": str(args.input),
        "source_frontier_sha256": hashlib.sha256(input_bytes).hexdigest(),
        "source_frontier_role": (
            "The tracked GF(2) frontier supplies only the recorded combinatorial "
            "cell presentations; every coefficient point here is rebuilt and "
            "computed over GF(3)."
        ),
        "program_sha256": hashlib.sha256(program_bytes).hexdigest(),
        "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"),
        "field": "GF(3)",
        "coefficient_representatives": [0, 1, 2],
        "module_side": "right modules for A and A^op",
        "path_product_convention": "left to right",
        "path_order": source["path_order"],
        "inhomogeneity_definition": (
            "Actual inhomogeneity means that a relation in QPA's completely "
            "reduced Groebner basis has nonzero path terms of different lengths; "
            "nominal inhomogeneity only inspects nonzero selected source "
            "coordinates."
        ),
        "cartan_matrix_definition": (
            "At every point the displayed matrix counts completely reduced "
            "nontip paths by starting and ending vertex. At every admissible "
            "point it was asserted equal to QPA's QuiverAlgebra.cartan_matrix(). "
            "Only admissible determinant -1 points enter the syzygy filter."
        ),
        "cycle_certificate_definition": (
            "An edge M->N means QPA decomposed Omega(M) and returned a "
            "nonprojective indecomposable summand isomorphic to N. Every edge "
            "on the displayed access path and reachable cycle was rechecked "
            "with QPA's direct-summand predicate."
        ),
        "scope": {
            "quiver_types": [
                f"{forward}x{backward}" for forward, backward in QUIVER_TYPES
            ],
            "maximum_coordinate_count": MAXIMUM_COORDINATE_COUNT,
            "cell_distribution": EXPECTED_CELL_DISTRIBUTION,
            "ambient_parameter_points": EXPECTED_AMBIENT_PARAMETER_POINTS,
            "max_nodes_per_orientation": args.max_nodes,
            "max_expansions_per_orientation": args.max_expansions,
        },
        "totals": total_summary,
        "by_coordinate_count": by_coordinate_count,
        "by_quiver": by_quiver,
        "all_points": all_points,
        "negative_points": negative_points,
        "reproduction_command": reproduction_command,
        "assertions_passed": True,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "elapsed_seconds": time.monotonic() - started,
                "output": str(args.output),
                "output_bytes": args.output.stat().st_size,
                **total_summary,
            },
            sort_keys=True,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
