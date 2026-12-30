#!/usr/bin/env python3
"""Certify the complete GF(2) ambient layer for 2x3, dim-16, c<=4 seeds."""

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


EXPECTED_CELL_DISTRIBUTION = {1: 3, 2: 4, 3: 11, 4: 23}
EXPECTED_TOTALS = {
    "cells": 41,
    "ambient_parameter_points": 478,
    "finite_dimension_points": 478,
    "admissible_points": 416,
    "nonadmissible_points": 62,
    "fixed_tip_points": 341,
    "changed_tip_points": 137,
    "nominally_inhomogeneous_points": 160,
    "actual_reduced_basis_inhomogeneous_points": 84,
    "admissible_determinant_-4_points": 6,
    "admissible_determinant_-2_points": 26,
    "admissible_det_minus_one_points": 316,
    "admissible_determinant_0_points": 18,
    "admissible_determinant_2_points": 12,
    "admissible_determinant_3_points": 28,
    "admissible_determinant_4_points": 10,
    "fixed_tip_admissible_det_minus_one_points": 290,
    "changed_tip_admissible_det_minus_one_points": 26,
    "nominally_inhomogeneous_admissible_det_minus_one_points": 44,
    "actual_inhomogeneous_admissible_det_minus_one_points": 18,
    "actual_homogeneous_admissible_det_minus_one_points": 298,
    "direct_cycle_certificates": 316,
    "opposite_cycle_certificates": 316,
    "both_orientation_cycle_certificates": 316,
    "points_with_any_bound_hit": 0,
    "points_surviving_both_orientation_cycle_searches": 0,
}
EXPECTED_BY_COORDINATE_COUNT = {
    1: (3, 6, 4, 4, 4, 0, 0),
    2: (4, 16, 12, 12, 12, 0, 1),
    3: (11, 88, 76, 66, 66, 0, 4),
    4: (23, 368, 324, 234, 208, 26, 13),
}
EXPECTED_NEGATIVE_DIMENSIONS = {12: 26, 16: 290}
EXPECTED_NEGATIVE_LOEWY_LENGTHS = {4: 92, 5: 195, 6: 29}
EXPECTED_CYCLE_LENGTHS = {1: 154, 2: 434, 3: 36, 4: 8}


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
    assert len(values) == len(coordinates)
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
    """Find and compactly serialize a reachable indecomposable-summand cycle."""
    modules = []
    dimension_buckets: dict[tuple[int, ...], list[int]] = {}
    adjacency: list[set[int]] = []
    edge_multiplicities: Counter = Counter()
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
            target, _is_new = intern(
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

    statistics = {
        "node_count_explored": len(modules),
        "edge_count_explored": sum(map(len, adjacency)),
        "expansions": expansions,
        "maximum_discovery_depth": max(depths, default=0),
        "syzygy_computations": syzygy_computations,
        "decompositions": decompositions,
        "isomorphism_tests": isomorphism_tests,
        "projective_summands_discarded": projective_summands_discarded,
    }
    if cycle is None:
        return {
            "status": "bounded_no_cycle",
            "bound_reason": bound_reason,
            "statistics": statistics,
        }

    access = access_path(parents, cycle[0])
    access_edges = set(zip(access, access[1:]))
    cycle_edges = set(zip(cycle, cycle[1:]))
    certificate_edges = access_edges | cycle_edges
    for source, target in certificate_edges:
        assert not modules[target].is_projective
        assert modules[target].is_direct_summand_of(modules[source].first_syzygy())

    certificate_nodes = sorted(set(access) | set(cycle))
    nodes = [
        {
            "node": index,
            "dimension_vector": list(modules[index].dimension_vector),
            "radical_series": modules[index].radical_series(),
            "arrow_matrices": module_arrow_matrices(modules[index]),
        }
        for index in certificate_nodes
    ]
    edges = [
        {
            "source": source,
            "target": target,
            "multiplicity": edge_multiplicities[(source, target)],
            "access_edge": (source, target) in access_edges,
            "cycle_edge": (source, target) in cycle_edges,
        }
        for source, target in sorted(certificate_edges)
    ]
    return {
        "status": "cycle_certified",
        "root_simple_index": root_simple_for_node[access[0]],
        "access_path_from_simple": access,
        "cycle": cycle,
        "cycle_length": len(cycle) - 1,
        "nodes": nodes,
        "edges": edges,
        "all_certificate_edges_reverified_as_direct_summands": True,
        "statistics": statistics,
    }


def update_count(counter: Counter, field: str, condition: bool = True) -> None:
    if condition:
        counter[field] += 1


def selected_cells(source: dict) -> list[tuple[int, dict]]:
    cells = [
        (orbit_index, orbit)
        for orbit_index, orbit in enumerate(source["orbits"])
        if orbit["dimension"] == 16 and len(orbit["tail_coordinates"]) <= 4
    ]
    distribution = Counter(len(orbit["tail_coordinates"]) for _, orbit in cells)
    assert dict(sorted(distribution.items())) == EXPECTED_CELL_DISTRIBUTION
    assert sum(2 ** len(orbit["tail_coordinates"]) for _, orbit in cells) == 478
    return cells


def nominally_inhomogeneous(seed: dict, values: tuple[int, ...]) -> bool:
    return any(
        coefficient
        and len(coordinate["tip"].split("*")) != len(coordinate["tail"].split("*"))
        for coefficient, coordinate in zip(
            values, seed["tail_coordinates"], strict=True
        )
    )


def relative_program_path() -> str:
    program = Path(__file__).resolve()
    try:
        return str(program.relative_to(Path.cwd().resolve()))
    except ValueError:
        return str(program)


def assert_regression_totals(
    totals: Counter,
    by_coordinate: dict[int, Counter],
    negative_points: list[dict],
) -> None:
    for field, expected in EXPECTED_TOTALS.items():
        assert totals[field] == expected, (field, totals[field], expected)
    for coordinate_count, expected in EXPECTED_BY_COORDINATE_COUNT.items():
        counter = by_coordinate[coordinate_count]
        observed = (
            counter["cells"],
            counter["ambient_parameter_points"],
            counter["admissible_points"],
            counter["admissible_det_minus_one_points"],
            counter["fixed_tip_admissible_det_minus_one_points"],
            counter["changed_tip_admissible_det_minus_one_points"],
            counter["actual_inhomogeneous_admissible_det_minus_one_points"],
        )
        assert observed == expected, (coordinate_count, observed, expected)
    assert dict(
        sorted(Counter(point["dimension"] for point in negative_points).items())
    ) == (EXPECTED_NEGATIVE_DIMENSIONS)
    assert (
        dict(
            sorted(Counter(point["loewy_length"] for point in negative_points).items())
        )
        == EXPECTED_NEGATIVE_LOEWY_LENGTHS
    )
    cycle_lengths = Counter(
        graph["cycle_length"]
        for point in negative_points
        for graph in (point["direct_cycle"], point["opposite_cycle"])
    )
    assert dict(sorted(cycle_lengths.items())) == EXPECTED_CYCLE_LENGTHS


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--max-nodes", default=64, type=int)
    parser.add_argument("--max-expansions", default=64, type=int)
    args = parser.parse_args()

    input_bytes = args.input.read_bytes()
    source = json.loads(input_bytes)
    if source.get("schema") == "cartan-omitted-two-point-monomial-gf2-v1":
        source = {
            **source,
            **next(
                stratum
                for stratum in source["strata"]
                if stratum["forward_arrow_count"] == 2
                and stratum["backward_arrow_count"] == 3
            ),
        }
    assert isinstance(source.get("schema"), str) and source["schema"].startswith(
        "cartan-"
    )
    assert source["field"] == "GF(2)"
    assert source["dimension_bound"] == 16
    assert source["forward_arrow_count"] == 2
    assert source["backward_arrow_count"] == 3
    assert source["module_side"].startswith("right")
    assert isinstance(source["orbits"], list)
    cells = selected_cells(source)

    started = time.monotonic()
    totals: Counter = Counter()
    by_coordinate: dict[int, Counter] = defaultdict(Counter)
    negative_points: list[dict] = []

    for cell_index, (orbit_index, source_orbit) in enumerate(cells):
        coordinate_count = len(source_orbit["tail_coordinates"])
        counters = (totals, by_coordinate[coordinate_count])
        for counter in counters:
            counter["cells"] += 1
        seed = {
            **source_orbit,
            "forward_arrow_count": source["forward_arrow_count"],
            "backward_arrow_count": source["backward_arrow_count"],
        }

        for values in itertools.product((0, 1), repeat=coordinate_count):
            for counter in counters:
                counter["ambient_parameter_points"] += 1
            names, parent, quotient = build_coefficient_quotient(seed, values)
            reduced = completely_reduced_data(parent, quotient)
            expected_tips = set(seed["minimal_tips"])
            expected_nontips = set(seed["nontips"])
            assert expected_nontips == {
                "v0",
                "v1",
                *names,
                *seed["normal_signature"],
            }
            fixed_tip = (
                reduced["tips"] == expected_tips
                and reduced["nontips"] == expected_nontips
            )
            nominal_inhomogeneous = nominally_inhomogeneous(seed, values)
            dimension = quotient.dimension()
            dimension = int(dimension) if dimension is not None else None
            admissible = quotient.is_admissible
            for counter in counters:
                update_count(counter, "fixed_tip_points", fixed_tip)
                update_count(counter, "changed_tip_points", not fixed_tip)
                update_count(
                    counter, "nominally_inhomogeneous_points", nominal_inhomogeneous
                )
                update_count(
                    counter,
                    "actual_reduced_basis_inhomogeneous_points",
                    reduced["inhomogeneous"],
                )
                update_count(counter, "admissible_points", admissible)
                update_count(counter, "nonadmissible_points", not admissible)
                update_count(counter, "finite_dimension_points", dimension is not None)
                if dimension is not None:
                    counter[f"dimension_{dimension}_points"] += 1
            if not admissible:
                continue

            algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
            cartan = algebra.cartan_matrix()
            assert cartan is not None
            cartan_determinant = determinant(cartan)
            if cartan_determinant != -1:
                for counter in counters:
                    counter[f"admissible_determinant_{cartan_determinant}_points"] += 1
                continue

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
                    counter, "fixed_tip_admissible_det_minus_one_points", fixed_tip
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
                update_count(counter, "opposite_cycle_certificates", opposite_certified)
                update_count(
                    counter,
                    "both_orientation_cycle_certificates",
                    direct_certified and opposite_certified,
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

            negative_points.append(
                {
                    "point_index": len(negative_points),
                    "source_orbit_index": orbit_index,
                    "source_cell_index": cell_index,
                    "coordinate_count": coordinate_count,
                    "parameter_values": list(values),
                    "fixed_tip": fixed_tip,
                    "nominally_inhomogeneous": nominal_inhomogeneous,
                    "actual_reduced_basis_inhomogeneous": reduced["inhomogeneous"],
                    "dimension": dimension,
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
                    "cells_complete": cell_index + 1,
                    "cells_total": len(cells),
                    "source_orbit_index": orbit_index,
                    "elapsed_seconds": time.monotonic() - started,
                },
                sort_keys=True,
            ),
            flush=True,
        )

    assert_regression_totals(totals, by_coordinate, negative_points)

    presentation_groups: dict[tuple, list[int]] = defaultdict(list)
    for point in negative_points:
        key = tuple(point["actual_completely_reduced_relations"])
        presentation_groups[key].append(point["point_index"])
    assert len(presentation_groups) == 299
    for group_index, indices in enumerate(presentation_groups.values()):
        for point_index in indices:
            negative_points[point_index]["literal_reduced_presentation_group"] = (
                group_index
            )

    cycle_graphs = [
        graph
        for point in negative_points
        for graph in (point["direct_cycle"], point["opposite_cycle"])
    ]
    totals_summary = {
        **dict(totals),
        "cycle_length_distribution": EXPECTED_CYCLE_LENGTHS,
        "negative_dimension_distribution": EXPECTED_NEGATIVE_DIMENSIONS,
        "negative_loewy_length_distribution": EXPECTED_NEGATIVE_LOEWY_LENGTHS,
        "maximum_nodes_explored": max(
            graph["statistics"]["node_count_explored"] for graph in cycle_graphs
        ),
        "maximum_expansions": max(
            graph["statistics"]["expansions"] for graph in cycle_graphs
        ),
        "maximum_discovery_depth": max(
            graph["statistics"]["maximum_discovery_depth"] for graph in cycle_graphs
        ),
    }
    program_bytes = Path(__file__).read_bytes()
    presentation_digest = hashlib.sha256(
        json.dumps(
            [
                {
                    key: point[key]
                    for key in (
                        "source_orbit_index",
                        "parameter_values",
                        "actual_completely_reduced_relations",
                        "cartan_matrix",
                    )
                }
                for point in negative_points
            ],
            separators=(",", ":"),
            sort_keys=True,
        ).encode()
    ).hexdigest()
    result = {
        "schema": "cartan-2x3-dim16-ambient-c1-c4-gf2-v2",
        "source": str(args.input),
        "source_sha256": hashlib.sha256(input_bytes).hexdigest(),
        "program_sha256": hashlib.sha256(program_bytes).hexdigest(),
        "negative_presentation_list_sha256": presentation_digest,
        "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"),
        "field": "GF(2)",
        "module_side": "right modules for A and A^op",
        "path_product_convention": "left to right",
        "path_order": source["path_order"],
        "scope": {
            "dimension_of_source_monomial_orbits": 16,
            "forward_arrow_count": 2,
            "backward_arrow_count": 3,
            "maximum_coordinate_count": 4,
            "cell_distribution": EXPECTED_CELL_DISTRIBUTION,
            "max_nodes_per_orientation": args.max_nodes,
            "max_expansions_per_orientation": args.max_expansions,
        },
        "cycle_certificate_definition": (
            "Each displayed access or cycle edge M->N was independently "
            "rechecked with QPA to assert that N is a nonprojective direct "
            "summand of Omega(M). Nodes retain dimension vectors, radical "
            "series, and all arrow matrices over GF(2)."
        ),
        "inhomogeneity_definition": (
            "Actual inhomogeneity means that a relation in QPA's completely "
            "reduced Groebner basis has nonzero path terms of different lengths."
        ),
        "regression_assertions_passed": True,
        "totals": totals_summary,
        "by_coordinate_count": [
            {"coordinate_count": coordinate_count, **dict(counter)}
            for coordinate_count, counter in sorted(by_coordinate.items())
        ],
        "literal_reduced_presentation_group_count": len(presentation_groups),
        "literal_reduced_presentation_multiplicity_distribution": dict(
            sorted(
                Counter(
                    len(indices) for indices in presentation_groups.values()
                ).items()
            )
        ),
        "negative_points": negative_points,
        "reproduction_command": (
            f"uv run python -u {relative_program_path()} "
            f"--input {args.input} --output {args.output} "
            f"--max-nodes {args.max_nodes} --max-expansions {args.max_expansions}"
        ),
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "elapsed_seconds": time.monotonic() - started,
                "output": str(args.output),
                "output_bytes": args.output.stat().st_size,
                **totals_summary,
            },
            sort_keys=True,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
