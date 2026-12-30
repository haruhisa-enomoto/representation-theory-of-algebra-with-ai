#!/usr/bin/env python3
"""Verify full factor-order extremality at type-33 and type-00 mesh ports."""

from __future__ import annotations

from collections import Counter, defaultdict
import importlib.util
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


tau = load(
    "monochromatic_extremality_tau",
    ROOT
    / "experiments/magnitude-module-categories/verify_tau_orbit_branch_balance_diagnostics.py",
)
factor = load(
    "monochromatic_extremality_factor",
    ROOT
    / "experiments/magnitude-module-categories/verify_charge_factor_order_boundary_exception.py",
)
incidence = tau.source.incidence


def occurrence_maps(modules):
    answer = defaultdict(list)
    for source, module in enumerate(modules):
        for mapping in incidence.starting_maps(module):
            target = incidence.isomorphism_class_index(modules, mapping.range)
            assert target is not None
            answer[(source, target)].append(mapping)
    return answer


def state_occurrences(state, records, modules, maps_by_pair):
    active = tau.active_records(state, records)

    def canonical_map(mapping, source, target):
        source_iso = modules[source].isomorphism_to(mapping.source)
        target_iso = mapping.range.isomorphism_to(modules[target])
        assert source_iso is not None and target_iso is not None
        return source_iso.compose(mapping).compose(target_iso)

    occurrences = {}
    cursors = Counter()
    for source, target in state.arrows:
        occurrence = cursors[(source, target)]
        cursors[(source, target)] += 1
        node = (source, target, occurrence)
        mapping = canonical_map(
            maps_by_pair[(source, target)][occurrence], source, target
        )
        record = active[(source, target)][occurrence]
        charge_index = record["charge"]
        if record["kind"] == "mono":
            projection = mapping.cokernel_projection()
            identification = projection.range.isomorphism_to(modules[charge_index])
            assert identification is not None
            charge_map = projection.compose(identification)
            middle = modules[target]
        else:
            inclusion = mapping.kernel_inclusion()
            identification = modules[charge_index].isomorphism_to(inclusion.source)
            assert identification is not None
            charge_map = identification.compose(inclusion)
            middle = modules[source]
        occurrences[node] = {
            "node": node,
            "pair": (source, target),
            "kind": record["kind"],
            "charge_index": charge_index,
            "charge": modules[charge_index],
            "charge_map": charge_map,
            "middle": middle,
            "mapping": mapping,
        }
    return occurrences


def ordered_group(group):
    relation = factor.mono_factors if group[0]["kind"] == "mono" else factor.epi_factors
    predecessor_count = Counter()
    for left_index, left in enumerate(group):
        for right_index in range(left_index + 1, len(group)):
            right = group[right_index]
            left_right = relation(left, right)
            right_left = relation(right, left)
            assert left_right != right_left, (
                left["kind"],
                left["charge_index"],
                left["node"],
                right["node"],
            )
            if left_right:
                predecessor_count[right_index] += 1
            else:
                predecessor_count[left_index] += 1
    return tuple(
        row
        for _index, row in sorted(
            enumerate(group), key=lambda item: predecessor_count[item[0]]
        )
    )


def analyze_state(name, state, records, modules, maps_by_pair, summary):
    occurrences = state_occurrences(state, records, modules, maps_by_pair)
    types = tau.mesh_types(state, records)
    critical = []
    for target, tau_target in state.tau:
        mesh_type = types[target]
        if mesh_type not in {(3, 0, 0), (3, 3, 3)}:
            continue
        incoming = sorted(
            (node for node in occurrences if node[1] == target), key=repr
        )
        upper = [(tau_target, node[0], node[2]) for node in incoming]
        if mesh_type == (3, 3, 3):
            critical.extend((target, "33", node) for node in incoming)
        else:
            critical.extend((target, "00", node) for node in upper)

    groups = defaultdict(list)
    for row in occurrences.values():
        groups[(row["kind"], row["charge_index"])].append(row)
    order_cache = {}
    critical_by_group = defaultdict(list)
    for target, mesh_kind, node in critical:
        row = occurrences[node]
        critical_by_group[(row["kind"], row["charge_index"])].append(
            (target, mesh_kind, node)
        )
    for key, marked in critical_by_group.items():
        order = order_cache.setdefault(key, ordered_group(groups[key]))
        positions = {row["node"]: position for position, row in enumerate(order)}
        marked_positions = [positions[node] for _target, _kind, node in marked]
        summary["critical_occurrences"] += len(marked)
        summary["order_length_profile"][len(order)] += len(marked)
        summary["critical_multiplicity_profile"][len(marked)] += 1
        for target, mesh_kind, node in marked:
            position = positions[node]
            extremal = position in {0, len(order) - 1}
            summary["extremality_profile"][(mesh_kind, extremal)] += 1
            if not extremal:
                failure = {
                    "name": name,
                    "mesh": target,
                    "mesh_kind": mesh_kind,
                    "node": node,
                    "position": position,
                    "order": tuple(row["node"] for row in order),
                    "charge": key,
                }
                summary["failures"].append(failure)
                print("FAIL", failure, flush=True)
        if len(set(marked_positions)) != len(marked_positions):
            raise AssertionError((name, key, marked))


def analyze_algebra(name, algebra, starting_maps, summary):
    modules, lengths, _vectors, initial = incidence.terminal.initial_state(
        algebra, starting_maps=starting_maps
    )
    records = incidence.map_records(modules)
    maps_by_pair = occurrence_maps(modules)
    for state_number, state in enumerate(incidence.terminal_states(initial, lengths)):
        analyze_state(
            f"{name}_terminal_{state_number}",
            state,
            records,
            modules,
            maps_by_pair,
            summary,
        )


def main():
    summary = {
        "critical_occurrences": 0,
        "order_length_profile": Counter(),
        "critical_multiplicity_profile": Counter(),
        "extremality_profile": Counter(),
        "failures": [],
    }
    for size in (5, 6):
        number = 0
        for relation in incidence.connected_posets(size):
            if not incidence.positive_definite_tits(size, relation):
                continue
            analyze_algebra(
                f"incidence_{size}_{number}",
                incidence.incidence_algebra(size, relation),
                incidence.starting_maps,
                summary,
            )
            number += 1
    corpus = load(
        "monochromatic_extremality_corpus",
        ROOT
        / ".research-scratch/paper-conjecture-resolutions/magnitude-realizable-corpus.py",
    )
    for case in corpus.load_cases():
        analyze_algebra(
            f"corpus_{case.name}",
            corpus.algebra_from_config(case.config),
            corpus.starting_maps,
            summary,
        )

    layer = load(
        "monochromatic_extremality_s5_layer",
        ROOT
        / ".research-scratch/magnitude-module-categories/claude-layer-hammock/layer_hammock.py",
    )
    payload = json.loads(
        (
            ROOT
            / ".research-scratch/magnitude-module-categories/claude-layer-hammock/s5_census.json"
        ).read_text()
    )
    for item in payload["algebras"]:
        if item["status_class"] != "tested":
            continue
        analyze_algebra(
            f"s5_{item['name']}",
            layer.algebra_from_spec(
                {
                    "name": item["name"],
                    "vertices": ["1", "2", "3"],
                    "arrows": item["arrows"],
                    "mono": item["mono"],
                    "bi": [],
                }
            ),
            incidence.starting_maps,
            summary,
        )

    dynkin_edges = {
        **{
            f"D{size}": [(0, 2), (1, 2)]
            + [(vertex, vertex + 1) for vertex in range(2, size - 1)]
            for size in range(4, 9)
        },
        "E6": [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5)],
        "E7": [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (2, 6)],
        "E8": [
            (0, 1),
            (1, 2),
            (2, 3),
            (3, 4),
            (4, 5),
            (5, 6),
            (2, 7),
        ],
    }
    for name, edges in dynkin_edges.items():
        for orientation_mask in range(1 << len(edges)):
            analyze_algebra(
                f"dynkin_{name}_{orientation_mask}",
                tau.oriented_dynkin_algebra(edges, orientation_mask),
                incidence.starting_maps,
                summary,
            )
    print("critical_occurrences", summary["critical_occurrences"])
    print("order_length_profile", dict(sorted(summary["order_length_profile"].items())))
    print(
        "critical_multiplicity_profile",
        dict(sorted(summary["critical_multiplicity_profile"].items())),
    )
    print("extremality_profile", dict(sorted(summary["extremality_profile"].items())))
    print("failures", len(summary["failures"]))


if __name__ == "__main__":
    main()
