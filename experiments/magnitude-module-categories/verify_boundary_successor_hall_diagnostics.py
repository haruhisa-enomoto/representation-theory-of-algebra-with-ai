#!/usr/bin/env python3
"""Verify the two-sided boundary-successor Hall diagnostic.

For a finite arrow-translation orbit, the endpoint-only Hall graph uses the
normalized charge labels at its injective and projective ends.  This verifier
adds three classical one-arm sources:

* labels of irreducible arrows between projectives starting at the terminal
  projective;
* the module tau^- P when its almost-split sequence has one middle summand;
* the dual labels of irreducible arrows between injectives ending at the
  initial injective, together with the initial injective itself when its
  almost-split sequence has one middle summand.

The three-arm neighborhoods are unchanged.  The computation exhausts the
positive-definite incidence algebras of connected unlabelled posets on five
and six points, after every possible terminal rejection, and also checks the
two previously recorded boundary counterexamples.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from itertools import combinations
import importlib.util
import json
from pathlib import Path
import sys

import qpa


ROOT = Path(__file__).resolve().parents[2]


def load(name, source):
    spec = importlib.util.spec_from_file_location(name, source)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


incidence = load(
    "boundary_successor_incidence",
    ROOT
    / "experiments/magnitude-module-categories/verify_exceptional_support_hall_diagnostics.py",
)
normalization = load(
    "boundary_successor_normalization",
    ROOT
    / "experiments/magnitude-module-categories/verify_boundary_normalization_counterexample.py",
)
obstruction = load(
    "boundary_successor_obstruction",
    ROOT
    / "experiments/magnitude-module-categories/verify_exceptional_boundary_hall_obstruction.py",
)


def active_records(state, records):
    cursors = Counter()
    result = defaultdict(list)
    for source, target in state.arrows:
        occurrence = cursors[(source, target)]
        cursors[(source, target)] += 1
        result[(source, target)].append(records[(source, target)][occurrence])
    return result


def maximum_matching(edges):
    right_to_left = {}

    def augment(left, seen):
        for right in sorted(edges[left]):
            if right in seen:
                continue
            seen.add(right)
            incumbent = right_to_left.get(right)
            if incumbent is None or augment(incumbent, seen):
                right_to_left[right] = left
                return True
        return False

    return sum(augment(left, set()) for left in edges)


def hall_minimums(edges):
    lefts = list(edges)
    values = []
    mixed = []
    for size in range(1, len(lefts) + 1):
        for subset in combinations(lefts, size):
            neighbors = set().union(*(edges[left] for left in subset))
            slack = len(neighbors) - size
            values.append(slack)
            if any(left[0] == "mesh" for left in subset):
                mixed.append(slack)
    return min(values, default=None), min(mixed, default=None)


def successor_graph(state, records):
    tau = dict(state.tau)
    inverse_tau = {source: target for target, source in state.tau}
    indegrees = Counter(target for _source, target in state.arrows)
    alpha_one = {target for target in tau if indegrees[target] == 1}
    active = active_records(state, records)

    def endpoint(record):
        if record["kind"] == "mono":
            return record["charge"]
        return inverse_tau.get(record["charge"])

    projective_successors = defaultdict(set)
    injective_predecessors = defaultdict(set)
    projective_violations = []
    injective_violations = []
    for pair, pair_records in active.items():
        source, target = pair
        if source in state.projectives and target in state.projectives:
            for record in pair_records:
                label = endpoint(record)
                projective_successors[source].add(label)
                if label not in alpha_one:
                    projective_violations.append((pair, label))
        if source in state.injectives and target in state.injectives:
            for record in pair_records:
                label = endpoint(record)
                injective_predecessors[target].add(label)
                if label not in alpha_one:
                    injective_violations.append((pair, label))

    edges = {}
    endpoint_edges = {}
    projective_edges = {}
    injective_edges = {}
    boundary_number = 0
    for cyclic, orbit in incidence.arrow_orbits(state):
        if cyclic:
            continue
        first_source, _first_target = orbit[0]
        _last_source, last_target = orbit[-1]
        injective_candidates = {
            label
            for record in active[orbit[0]]
            if (label := endpoint(record)) in alpha_one
        }
        projective_candidates = {
            label
            for record in active[orbit[-1]]
            if (label := endpoint(record)) in alpha_one
        }
        if not projective_candidates:
            projective_candidates.update(projective_successors[last_target])
            terminal_projective = inverse_tau.get(last_target)
            if terminal_projective in alpha_one:
                projective_candidates.add(terminal_projective)
        if not injective_candidates:
            injective_candidates.update(injective_predecessors[first_source])
            if first_source in alpha_one:
                injective_candidates.add(first_source)
        endpoint_candidates = {
            label
            for pair in (orbit[0], orbit[-1])
            for record in active[pair]
            if (label := endpoint(record)) in alpha_one
        }
        candidates = projective_candidates | injective_candidates
        left = ("boundary", boundary_number)
        edges[left] = candidates
        endpoint_edges[left] = endpoint_candidates
        projective_edges[left] = projective_candidates
        injective_edges[left] = injective_candidates
        boundary_number += 1

    for target in tau:
        if indegrees[target] != 3:
            continue
        candidates = set()
        for source, right in state.arrows:
            if right != target:
                continue
            for pair in ((source, target), (tau[target], source)):
                candidates.update(
                    label
                    for record in active[pair]
                    if (label := endpoint(record)) in alpha_one
                )
        edges[("mesh", target)] = candidates
        endpoint_edges[("mesh", target)] = set(candidates)

    return {
        "edges": edges,
        "endpoint_edges": endpoint_edges,
        "projective_edges": projective_edges,
        "injective_edges": injective_edges,
        "boundary_demands": boundary_number,
        "mesh_demands": sum(left[0] == "mesh" for left in edges),
        "projective_successor_violations": projective_violations,
        "injective_predecessor_violations": injective_violations,
    }


def analyze_state(name, state, records):
    graph = successor_graph(state, records)
    edges = graph["edges"]
    endpoint_edges = graph["endpoint_edges"]
    graph.update(
        {
            "name": name,
            "demands": len(edges),
            "successor_matching": maximum_matching(edges),
            "endpoint_matching": maximum_matching(endpoint_edges),
            "projective_matching": maximum_matching(graph["projective_edges"]),
            "injective_matching": maximum_matching(graph["injective_edges"]),
            "hall_minimums": hall_minimums(edges),
            "minimum_left_degree": min(map(len, edges.values()), default=None),
        }
    )
    return graph


def incidence_rows(n):
    presentations = incidence.connected_posets(n)
    positive = [
        relation
        for relation in presentations
        if incidence.positive_definite_tits(n, relation)
    ]
    rows = []
    for number, relation in enumerate(positive):
        algebra = incidence.incidence_algebra(n, relation)
        modules, lengths, _vectors, initial = incidence.terminal.initial_state(
            algebra, starting_maps=incidence.starting_maps
        )
        records = incidence.map_records(modules)
        for terminal_number, state in enumerate(
            incidence.terminal_states(initial, lengths)
        ):
            rows.append(
                analyze_state(
                    f"incidence_{n}_{number}_{terminal_number}", state, records
                )
            )
    return presentations, positive, rows


def special_row(name, algebra):
    modules, lengths, _vectors, initial = incidence.terminal.initial_state(
        algebra, starting_maps=incidence.starting_maps
    )
    records = incidence.map_records(modules)
    states = incidence.terminal_states(initial, lengths)
    assert len(states) == 1
    return analyze_state(name, next(iter(states)), records)


def summarize_rows(rows):
    return {
        "states": len(rows),
        "successor_hall_failures": [
            row["name"]
            for row in rows
            if row["successor_matching"] != row["demands"]
        ],
        "projective_successor_label_violations": [
            row["name"]
            for row in rows
            if row["projective_successor_violations"]
        ],
        "injective_predecessor_label_violations": [
            row["name"]
            for row in rows
            if row["injective_predecessor_violations"]
        ],
        "projective_only_boundary_failures": [
            row["name"]
            for row in rows
            if row["projective_matching"] != row["boundary_demands"]
        ],
        "injective_only_boundary_failures": [
            row["name"]
            for row in rows
            if row["injective_matching"] != row["boundary_demands"]
        ],
        "hall_minimum_profiles": {
            str(key): value
            for key, value in sorted(
                Counter(row["hall_minimums"] for row in rows).items(), key=str
            )
        },
        "minimum_left_degree_profiles": {
            str(key): value
            for key, value in sorted(
                Counter(row["minimum_left_degree"] for row in rows).items(),
                key=str,
            )
        },
    }


def verify():
    size_rows = []
    all_incidence_rows = []
    for n in (5, 6):
        presentations, positive, rows = incidence_rows(n)
        all_incidence_rows.extend(rows)
        size_rows.append(
            {
                "vertices": n,
                "connected_unlabelled_posets": len(presentations),
                "positive_definite_tits": len(positive),
                **summarize_rows(rows),
            }
        )

    field = qpa.Field.prime(2)
    special_rows = [
        special_row(
            "boundary_normalization_counterexample",
            normalization.diamond_with_extra_predecessor(field),
        ),
        special_row(
            "exceptional_boundary_hall_obstruction",
            obstruction.algebra_over(field),
        ),
    ]
    all_rows = [*all_incidence_rows, *special_rows]

    assert [
        (row["connected_unlabelled_posets"], row["positive_definite_tits"])
        for row in size_rows
    ] == [(44, 29), (238, 102)]
    assert len(all_incidence_rows) == 131
    assert not summarize_rows(all_rows)["successor_hall_failures"]
    assert not summarize_rows(all_rows)["projective_successor_label_violations"]
    assert not summarize_rows(all_rows)["injective_predecessor_label_violations"]
    incidence_summary = summarize_rows(all_incidence_rows)
    assert incidence_summary["projective_only_boundary_failures"] == [
        "incidence_5_18_0",
        "incidence_6_28_0",
        "incidence_6_72_0",
        "incidence_6_73_0",
        "incidence_6_75_0",
        "incidence_6_77_0",
        "incidence_6_90_0",
    ]
    assert incidence_summary["injective_only_boundary_failures"] == [
        "incidence_5_6_0",
        "incidence_6_27_0",
        "incidence_6_30_0",
        "incidence_6_35_0",
        "incidence_6_36_0",
        "incidence_6_60_0",
        "incidence_6_90_0",
    ]
    obstruction_row = special_rows[1]
    assert obstruction_row["demands"] == 9
    assert obstruction_row["endpoint_matching"] == 8
    assert obstruction_row["successor_matching"] == 9
    assert all(
        row["hall_minimums"][1] is None or row["hall_minimums"][1] >= 1
        for row in all_incidence_rows
    )

    return {
        "field": "GF(2)",
        "module_side": "right",
        "path_composition": "left-to-right",
        "uncapped_knitting": True,
        "incidence_census": size_rows,
        "special_cases": [
            {
                "name": row["name"],
                "boundary_demands": row["boundary_demands"],
                "mesh_demands": row["mesh_demands"],
                "demands": row["demands"],
                "endpoint_matching": row["endpoint_matching"],
                "projective_matching": row["projective_matching"],
                "injective_matching": row["injective_matching"],
                "successor_matching": row["successor_matching"],
                "hall_minimums": row["hall_minimums"],
            }
            for row in special_rows
        ],
        "combined_summary": summarize_rows(all_rows),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rendered = json.dumps(verify(), indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
