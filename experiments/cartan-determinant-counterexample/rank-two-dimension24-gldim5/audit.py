#!/usr/bin/env python3
"""Independent profile and targeted zero-tail audit for the D24 frontier."""

from __future__ import annotations

import argparse
import importlib.util
import json
import shlex
import sys
import time
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    build_finite_pd_filtration_system,
    necessary_radical_layer_profiles,
    solve_filtration_system_cbc,
    solve_filtration_system_glpk,
)
from lib.cartan_rank_two import (  # noqa: E402
    all_relation_overlap_product_capacity_terms,
    bipartite_window_overlap_violations,
    canonical_rank_two_profile,
    odd_relation_overlap_product_capacity_terms,
    opposite_bipartite_layers,
)


def load_frontier_module():
    spec = importlib.util.spec_from_file_location(
        "d24_gldim5_frontier",
        HERE / "frontier.py",
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load frontier module")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def generic_profile_to_pairs(layers):
    pairs = []
    for degree, layer in enumerate(layers, start=1):
        pair = []
        for source in range(2):
            expected_target = (source + degree) % 2
            pair.append(layer[expected_target][source])
            for target in range(2):
                if target != expected_target and layer[target][source]:
                    raise AssertionError(
                        "generic profile has support outside bipartite parity"
                    )
        pairs.append(tuple(pair))
    return tuple(pairs)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frontier", type=Path, required=True)
    parser.add_argument("--overlap", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    started = time.monotonic()
    source = json.loads(args.frontier.read_text())
    overlap_source = json.loads(args.overlap.read_text())
    frontier = load_frontier_module()
    reconstructed = frontier.enumerate_profiles()
    source_by_label = {row["label"]: row for row in source["profiles"]}
    reconstructed_by_label = {
        row["label"]: row for row in reconstructed["profiles"]
    }
    if source_by_label.keys() != reconstructed_by_label.keys():
        raise AssertionError("frontier labels do not reconstruct")

    generic_counts = {}
    raw_required_profiles = 0
    canonicalization_changes = Counter()
    generic_required_profiles = set()
    for state_index, (cartan, arrow_pair) in enumerate(
        reconstructed["normalized_states"],
        start=1,
    ):
        arrows = ((0, arrow_pair[0]), (arrow_pair[1], 0))
        generic = necessary_radical_layer_profiles(cartan, arrows)
        required = []
        for layers in generic:
            pairs = generic_profile_to_pairs(layers)
            if len(pairs) >= 4 and any(pairs[3]):
                required.append(pairs)
                raw_required_profiles += 1
                raw_profile = (cartan, arrow_pair, pairs)
                canonical = canonical_rank_two_profile(*raw_profile)
                if canonical != raw_profile:
                    canonicalization_changes[state_index] += 1
                generic_required_profiles.add(canonical)
        generic_counts[
            f"S{state_index:02d}-({arrow_pair[0]},{arrow_pair[1]})"
        ] = {
            "all_profiles": len(generic),
            "profiles_with_nonzero_degree_four": len(required),
            "canonicalization_changes": canonicalization_changes[state_index],
        }

    capped_profiles = {
        (row["cartan"], row["arrow_pair"], row["source_layers"])
        for row in reconstructed["profiles"]
    }
    if generic_required_profiles != capped_profiles:
        raise AssertionError(
            "generic and bipartite profile enumerators disagree"
        )

    base_labels = {
        row["label"] for row in source["profiles"]
        if row["two_sided_survivor"]
    }
    overlap_base_labels = {
        row["label"] for row in overlap_source["profiles"]
    }
    if overlap_base_labels != base_labels:
        raise AssertionError("overlap input labels disagree with frontier")

    stage_label_checks = {
        "odd": {
            row["label"] for row in overlap_source["profiles"]
            if row["odd_overlap"]["two_sided_survivor"]
        },
        "all_degree": {
            row["label"] for row in overlap_source["profiles"]
            if row["all_degree_overlap"] is not None
            and row["all_degree_overlap"]["two_sided_survivor"]
        },
        "final": {
            row["label"] for row in overlap_source["profiles"]
            if row["final_survivor"]
        },
    }
    recorded_stage_labels = {
        "odd": set(overlap_source["odd_overlap_survivor_labels"]),
        "all_degree": set(
            overlap_source["all_degree_overlap_survivor_labels"]
        ),
        "final": set(overlap_source["final_survivor_labels"]),
    }
    if stage_label_checks != recorded_stage_labels:
        raise AssertionError("recorded overlap survivor labels disagree")

    overlap_recomputation_checks = 0
    for row in overlap_source["profiles"]:
        left_layers = tuple(tuple(pair) for pair in row["source_layers"])
        side_layers = {
            "left": left_layers,
            "right": opposite_bipartite_layers(left_layers),
        }
        for side, layers in side_layers.items():
            odd_terms = odd_relation_overlap_product_capacity_terms(layers)
            odd_upper = [
                sum(term.upper_bounds[source_index] for term in odd_terms)
                for source_index in range(2)
            ]
            recorded_upper = row["odd_overlap"][f"{side}_upper"]
            if odd_upper != recorded_upper:
                raise AssertionError(
                    f"{row['label']} {side} odd capacity changed"
                )
            overlap_recomputation_checks += 1

        all_row = row["all_degree_overlap"]
        if all_row is not None:
            for side, layers in side_layers.items():
                terms = all_relation_overlap_product_capacity_terms(layers)
                capacity = [[0, 0], [0, 0]]
                for term in terms:
                    for source_index in range(2):
                        target = (
                            source_index + term.relation_degree
                        ) % 2
                        value = term.upper_bounds[source_index]
                        if value >= 0:
                            capacity[source_index][target] += value
                if capacity != all_row[f"{side}_capacity"]:
                    raise AssertionError(
                        f"{row['label']} {side} all-degree capacity changed"
                    )
                overlap_recomputation_checks += 1
        window_row = row["window_overlap"]
        if window_row is not None:
            any_violations = False
            for side, layers in side_layers.items():
                violations = [
                    violation.to_dict()
                    for violation in bipartite_window_overlap_violations(
                        layers
                    )
                ]
                if violations != window_row[f"{side}_violations"]:
                    raise AssertionError(
                        f"{row['label']} {side} window screen changed"
                    )
                any_violations = any_violations or bool(violations)
                overlap_recomputation_checks += 1
            if row["final_survivor"] == any_violations:
                raise AssertionError(
                    f"{row['label']} final window status is inconsistent"
                )

    first_label_by_state = {}
    for profile in reconstructed["profiles"]:
        first_label_by_state.setdefault(
            profile["state_index"],
            profile["label"],
        )
    padding_labels = set(overlap_source["final_survivor_labels"])
    padding_labels.update(first_label_by_state.values())

    padded_statuses = Counter()
    padded_preinfeasible = 0
    solver_mismatches = 0
    glpk_alternate_infeasible_markers = 0
    recorded_mismatches = []
    for label in sorted(padding_labels):
        profile = reconstructed_by_label[label]
        padded = dict(profile)
        padded["source_layers"] = (
            profile["source_layers"]
            + ((0, 0),)
            * (
                frontier.MAX_RADICAL_CAP
                - 1
                - len(profile["source_layers"])
            )
        )
        padded["layers"] = frontier.pair_layers_to_matrices(
            padded["source_layers"]
        )
        recorded_simple = {
            (row["side"], row["simple"]): row
            for row in source_by_label[label]["simple_screens"]
        }
        for side in ("left", "right"):
            cartan, arrows, layers = frontier.side_data(padded, side)
            for simple in range(2):
                recorded_degrees = {
                    row["terminal_degree"]: row["status"]
                    for row in recorded_simple[side, simple]["degrees"]
                }
                for terminal_degree in frontier.TERMINAL_DEGREES:
                    system = build_finite_pd_filtration_system(
                        cartan=cartan,
                        arrows=arrows,
                        layers=layers,
                        simple=simple,
                        terminal_degree=terminal_degree,
                    )
                    if system is None:
                        status = "preinfeasible"
                        padded_preinfeasible += 1
                    else:
                        try:
                            glpk = solve_filtration_system_glpk(system)
                            status = glpk.status
                        except RuntimeError as error:
                            if (
                                "PROBLEM HAS NO FEASIBLE SOLUTION"
                                not in str(error)
                            ):
                                raise
                            glpk_alternate_infeasible_markers += 1
                            status = "infeasible"
                        cbc = solve_filtration_system_cbc(system)
                        padded_statuses[status] += 1
                        if cbc.status != status:
                            solver_mismatches += 1
                    if status != recorded_degrees[terminal_degree]:
                        recorded_mismatches.append(
                            {
                                "label": label,
                                "side": side,
                                "simple": simple,
                                "terminal_degree": terminal_degree,
                                "trimmed_status": recorded_degrees[
                                    terminal_degree
                                ],
                                "padded_status": status,
                            }
                        )

    if solver_mismatches:
        raise AssertionError(
            f"padded GLPK/CBC mismatches: {solver_mismatches}"
        )
    if recorded_mismatches:
        raise AssertionError(
            f"trimmed/padded status mismatches: {recorded_mismatches}"
        )

    output = {
        "schema": "rank-two-dimension24-gldim5-frontier-audit-v1",
        "status": "verified-computationally",
        "scope": (
            "all exact normalized D24 profiles under an independent generic "
            "enumerator, all overlap-capacity rows, and a deterministic "
            "zero-tail sample containing every final survivor and one "
            "profile from every normalized Cartan/arrow state"
        ),
        "source": str(args.frontier),
        "overlap_source": str(args.overlap),
        "checks": {
            "generic_profile_enumerator": {
                "counts": generic_counts,
                "raw_required_profiles": raw_required_profiles,
                "required_profiles": len(generic_required_profiles),
                "canonicalization_changes": dict(
                    sorted(canonicalization_changes.items())
                ),
                "agrees_with_bipartite_cap_enumerator": True,
            },
            "overlap_recomputation": {
                "base_profiles": len(base_labels),
                "capacity_and_window_checks": overlap_recomputation_checks,
                "recorded_survivor_labels_agree": True,
            },
            "zero_tail_padding": {
                "profile_labels": sorted(padding_labels),
                "profiles": len(padding_labels),
                "padded_through_degree": frontier.MAX_RADICAL_CAP - 1,
                "systems": len(padding_labels)
                * 4
                * len(frontier.TERMINAL_DEGREES),
                "preinfeasible": padded_preinfeasible,
                "solver_statuses": dict(padded_statuses),
                "glpk_alternate_infeasible_markers": (
                    glpk_alternate_infeasible_markers
                ),
                "glpk_cbc_mismatches": solver_mismatches,
                "trimmed_padded_status_mismatches": len(
                    recorded_mismatches
                ),
            },
        },
        "seconds": time.monotonic() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
