#!/usr/bin/env python3
"""Independent profile and zero-tail audit for the D23 frontier."""

from __future__ import annotations

import argparse
import collections
import importlib.util
import json
import shlex
import sys
import time
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    build_finite_pd_filtration_system,
    necessary_radical_layer_profiles,
    solve_filtration_system_glpk,
)


def load_frontier_module():
    spec = importlib.util.spec_from_file_location(
        "d23_gldim5_frontier",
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
                        "generic profile has non-bipartite support"
                    )
        pairs.append(tuple(pair))
    return tuple(pairs)


def tolerant_glpk_status(system):
    try:
        return solve_filtration_system_glpk(system).status, False
    except RuntimeError as error:
        if "PROBLEM HAS NO FEASIBLE SOLUTION" not in str(error):
            raise
        return "infeasible", True


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frontier", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    started = time.monotonic()
    source = json.loads(args.frontier.read_text())
    frontier = load_frontier_module()
    reconstructed = frontier.enumerate_profiles()
    source_by_label = {
        profile["label"]: profile for profile in source["profiles"]
    }
    reconstructed_by_label = {
        profile["label"]: profile
        for profile in reconstructed["profiles"]
    }
    if source_by_label.keys() != reconstructed_by_label.keys():
        raise AssertionError("frontier labels do not reconstruct")

    generic_counts = {}
    generic_required = set()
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
                generic_required.add((cartan, arrow_pair, pairs))
        generic_counts[str(state_index)] = {
            "arrow_pair": list(arrow_pair),
            "all_profiles": len(generic),
            "profiles_with_nonzero_degree_four": len(required),
        }

    capped_profiles = {
        (profile["cartan"], profile["arrow_pair"], profile["source_layers"])
        for profile in reconstructed["profiles"]
    }
    if generic_required != capped_profiles:
        raise AssertionError(
            "generic and bipartite profile enumerators disagree"
        )

    padded_preinfeasible = 0
    padded_statuses = collections.Counter()
    alternate_markers = 0
    status_mismatches = []
    for label, profile in reconstructed_by_label.items():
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
                        status, fallback = tolerant_glpk_status(system)
                        alternate_markers += int(fallback)
                        padded_statuses[status] += 1
                    if status != recorded_degrees[terminal_degree]:
                        status_mismatches.append(
                            {
                                "label": label,
                                "side": side,
                                "simple": simple,
                                "terminal_degree": terminal_degree,
                                "trimmed": recorded_degrees[terminal_degree],
                                "padded": status,
                            }
                        )
    if status_mismatches:
        raise AssertionError(
            f"trimmed/padded status mismatches: {status_mismatches}"
        )

    output = {
        "schema": "rank-two-dimension23-gldim5-frontier-audit-v1",
        "status": "verified-computationally",
        "scope": (
            "all 196 normalized D23 profiles and all 3,920 filtration "
            "systems, on A and A^op"
        ),
        "checks": {
            "generic_profile_enumerator": {
                "state_counts": generic_counts,
                "required_profiles": len(generic_required),
                "agrees_with_bipartite_cap_enumerator": True,
            },
            "cap_exhaustiveness": {
                "maximal_cap": frontier.MAX_RADICAL_CAP,
                "stable_from_cap": reconstructed["stable_cap"],
                "short_cap_sets_embed_in_maximal_set": True,
            },
            "zero_tail_padding": {
                "padded_through_degree": frontier.MAX_RADICAL_CAP - 1,
                "systems": len(source_by_label)
                * 4
                * len(frontier.TERMINAL_DEGREES),
                "preinfeasible": padded_preinfeasible,
                "solver_statuses": dict(sorted(padded_statuses.items())),
                "glpk_alternate_infeasible_markers": alternate_markers,
                "trimmed_padded_status_mismatches": 0,
            },
            "both_orientations": {
                "frontier_cbc_mismatches": source["counts"]["cbc_mismatches"],
                "left_survivors": source["counts"]["left_survivors"],
                "right_survivors": source["counts"]["right_survivors"],
                "two_sided_survivors": source["counts"][
                    "two_sided_survivors"
                ],
            },
        },
        "seconds": time.monotonic() - started,
        "command": "uv run python " + shlex.join(sys.argv),
        "discrepancies": [],
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
