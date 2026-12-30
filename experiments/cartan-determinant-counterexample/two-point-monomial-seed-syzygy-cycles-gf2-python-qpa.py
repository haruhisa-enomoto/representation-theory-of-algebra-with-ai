#!/usr/bin/env python3
"""Certify syzygy-summand cycles for all 148 tracked monomial seeds."""

from __future__ import annotations

import argparse
import hashlib
import json
import string
import time
from collections import Counter, deque
from importlib.metadata import version
from pathlib import Path

import qpa


EXPECTED_SEEDS_BY_QUIVER = {"1x2": 3, "1x3": 10, "1x4": 8, "2x2": 127}
EXPECTED_TOTALS = {
    "seeds": 148,
    "old_same_simple_omega2_direct": 146,
    "old_same_simple_omega2_opposite": 143,
    "old_same_simple_omega2_either": 146,
    "old_same_simple_omega2_both": 143,
    "direct_cycle_certificates": 148,
    "opposite_cycle_certificates": 148,
    "both_orientation_cycle_certificates": 148,
    "bound_hits": 0,
}
EXPECTED_CYCLE_LENGTH_DISTRIBUTION = {1: 10, 2: 279, 3: 4, 4: 3}
EXPECTED_OLD_OMEGA2_SURVIVORS = (21, 33)


def determinant(matrix: list[list[int]]) -> int:
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def path_element(generators, path: str):
    arrows = path.split("*")
    answer = generators[arrows[0]]
    for arrow in arrows[1:]:
        answer = answer * generators[arrow]
    return answer


def build_seed_quotient(seed: dict):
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
    quotient = parent.quotient(
        [path_element(generators, tip) for tip in seed["minimal_tips"]]
    )
    return names, parent, quotient


def completely_reduced_data(parent, quotient) -> tuple[list[str], set[str], set[str]]:
    reduced = quotient.groebner_basis.completely_reduced_basis()
    relations = [str(relation) for relation in reduced.as_list]
    tips = {
        str(parent.tip_monomial_and_coefficient_of_vector([relation])[1])
        for relation in reduced.as_list
    }
    nontips = {str(value) for value in reduced.nontips()}
    return relations, tips, nontips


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


def aggregate(rows: list[dict]) -> dict:
    graphs = [
        graph for row in rows for graph in (row["direct_cycle"], row["opposite_cycle"])
    ]
    return {
        "seeds": len(rows),
        "old_same_simple_omega2_direct": sum(
            row["old_same_simple_omega2_direct"] for row in rows
        ),
        "old_same_simple_omega2_opposite": sum(
            row["old_same_simple_omega2_opposite"] for row in rows
        ),
        "old_same_simple_omega2_either": sum(
            row["old_same_simple_omega2_direct"]
            or row["old_same_simple_omega2_opposite"]
            for row in rows
        ),
        "old_same_simple_omega2_both": sum(
            row["old_same_simple_omega2_direct"]
            and row["old_same_simple_omega2_opposite"]
            for row in rows
        ),
        "direct_cycle_certificates": sum(
            row["direct_cycle"]["status"] == "cycle_certified" for row in rows
        ),
        "opposite_cycle_certificates": sum(
            row["opposite_cycle"]["status"] == "cycle_certified" for row in rows
        ),
        "both_orientation_cycle_certificates": sum(
            row["direct_cycle"]["status"] == "cycle_certified"
            and row["opposite_cycle"]["status"] == "cycle_certified"
            for row in rows
        ),
        "bound_hits": sum(
            row["direct_cycle"]["status"] != "cycle_certified"
            or row["opposite_cycle"]["status"] != "cycle_certified"
            for row in rows
        ),
        "cycle_length_distribution": dict(
            sorted(Counter(graph["cycle_length"] for graph in graphs).items())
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


def cycle_summary(certificate: dict) -> dict:
    cycle = certificate["cycle"]
    assert cycle is not None
    nodes = certificate["nodes"]
    return {
        "cycle": cycle,
        "cycle_length": certificate["cycle_length"],
        "cycle_dimension_vectors": [nodes[node]["dimension_vector"] for node in cycle],
        "access_path_from_simple": certificate["access_path_from_simple"],
    }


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
    assert len(source["seed_orbits"]) == 148

    started = time.monotonic()
    rows = []
    for seed_index, seed in enumerate(source["seed_orbits"]):
        names, parent, quotient = build_seed_quotient(seed)
        reduced_relations, actual_tips, actual_nontips = completely_reduced_data(
            parent, quotient
        )
        expected_nontips = {
            "v0",
            "v1",
            *names,
            *seed["normal_signature"],
        }
        assert actual_tips == set(seed["minimal_tips"])
        assert actual_nontips == expected_nontips
        assert quotient.is_admissible
        assert int(quotient.dimension()) == seed["dimension"]
        assert quotient.loewy_length == seed["loewy_length"]
        algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
        cartan = algebra.cartan_matrix()
        assert cartan == seed["cartan_matrix"]
        assert cartan is not None and determinant(cartan) == -1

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
        rows.append(
            {
                "seed_orbit_index": seed_index,
                "forward_arrow_count": seed["forward_arrow_count"],
                "backward_arrow_count": seed["backward_arrow_count"],
                "dimension": seed["dimension"],
                "loewy_length": seed["loewy_length"],
                "cartan_matrix": cartan,
                "cartan_determinant": determinant(cartan),
                "minimal_tips": seed["minimal_tips"],
                "normal_signature": seed["normal_signature"],
                "actual_completely_reduced_relations": reduced_relations,
                "old_same_simple_omega2_direct": bool(
                    seed["direct_omega2_certificates"]
                ),
                "old_same_simple_omega2_opposite": bool(
                    seed["opposite_omega2_certificates"]
                ),
                "direct_cycle": direct_cycle,
                "opposite_cycle": opposite_cycle,
            }
        )

    totals = aggregate(rows)
    for field, expected in EXPECTED_TOTALS.items():
        assert totals[field] == expected
    observed_cycle_lengths = {
        int(length): count
        for length, count in totals["cycle_length_distribution"].items()
    }
    assert observed_cycle_lengths == EXPECTED_CYCLE_LENGTH_DISTRIBUTION
    by_quiver = []
    for quiver_type, expected_seed_count in EXPECTED_SEEDS_BY_QUIVER.items():
        selected = [
            row
            for row in rows
            if f"{row['forward_arrow_count']}x{row['backward_arrow_count']}"
            == quiver_type
        ]
        assert len(selected) == expected_seed_count
        by_quiver.append({"quiver_type": quiver_type, **aggregate(selected)})

    old_survivor_indices = tuple(
        row["seed_orbit_index"]
        for row in rows
        if not row["old_same_simple_omega2_direct"]
        and not row["old_same_simple_omega2_opposite"]
    )
    assert old_survivor_indices == EXPECTED_OLD_OMEGA2_SURVIVORS
    old_survivors = [
        {
            "seed_orbit_index": seed_index,
            "minimal_tips": rows[seed_index]["minimal_tips"],
            "normal_signature": rows[seed_index]["normal_signature"],
            "direct_cycle": cycle_summary(rows[seed_index]["direct_cycle"]),
            "opposite_cycle": cycle_summary(rows[seed_index]["opposite_cycle"]),
        }
        for seed_index in old_survivor_indices
    ]
    assert old_survivors[0]["direct_cycle"]["cycle_length"] == 2
    assert old_survivors[0]["opposite_cycle"]["cycle_length"] == 2
    assert old_survivors[1]["direct_cycle"]["cycle_length"] == 4
    assert old_survivors[1]["opposite_cycle"]["cycle_length"] == 4

    reproduction_command = (
        f"uv run python -u {relative_program_path()} "
        f"--input {args.input} --output {args.output} "
        f"--max-nodes {args.max_nodes} --max-expansions {args.max_expansions}"
    )
    result = {
        "schema": "cartan-two-point-monomial-seed-syzygy-cycles-gf2-v1",
        "source_frontier": str(args.input),
        "source_frontier_sha256": hashlib.sha256(input_bytes).hexdigest(),
        "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"),
        "field": "GF(2)",
        "module_side": "right modules for A and A^op",
        "path_product_convention": "left to right",
        "limits": {
            "max_nodes_per_orientation": args.max_nodes,
            "max_expansions_per_orientation": args.max_expansions,
        },
        "cycle_certificate_definition": (
            "An edge M->N means QPA decomposed Omega(M), returned a "
            "nonprojective indecomposable summand isomorphic to N, and every "
            "edge on the displayed reachable directed cycle was rechecked "
            "with QPA's direct-summand predicate."
        ),
        "totals": totals,
        "by_quiver": by_quiver,
        "old_same_simple_omega2_survivors": old_survivors,
        "seed_certificates": rows,
        "reproduction_command": reproduction_command,
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "elapsed_seconds": time.monotonic() - started,
                "output": str(args.output),
                **totals,
            },
            sort_keys=True,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
