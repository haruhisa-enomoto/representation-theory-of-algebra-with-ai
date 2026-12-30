#!/usr/bin/env python3
"""Enumerate the exact homogeneous flags and full P79 tail capacity."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import shlex
import sys
import time
from dataclasses import asdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_bipartite_arrow_change_order,
    gf2_bipartite_flag_orbit_stage,
    gf2_initial_bipartite_flag_orbit,
    gf2_minimal_bipartite_relation_layers,
    gf2_same_parity_tail_slots,
)


SOURCE = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "rank-two-dimension25-gldim5-frontier.json"
)
LABEL = "D25-S15-(3,2)-P79"
ARROWS = (3, 2)
LAYERS = ((3, 2), (2, 4), (4, 1), (1, 2), (2, 1), (1, 0))
EXPECTED_RAW_FLAGS = 72_513
EXPECTED_ORBITS = 200
EXPECTED_COVER = 34_631_680


def serialize_signature(signature) -> list[dict[str, list[int]]]:
    return [
        {
            "h0_basis": list(layer[0]),
            "h1_basis": list(layer[1]),
        }
        for layer in signature
    ]


def serialize_element(element) -> list[list[int]]:
    return [list(element[0]), list(element[1])]


def counter_dict(values) -> dict[str, int]:
    return {
        str(key): value
        for key, value in sorted(collections.Counter(values).items())
    }


def selected_profile() -> dict[str, object]:
    source = json.loads(SOURCE.read_text())
    matches = [
        {**row["profile"], "label": row["label"]}
        for row in source["sample"]["coupled_rows"]
        if row["status"] == "numerical_survivor"
        and row["label"] == LABEL
    ]
    if len(matches) != 1:
        raise RuntimeError("the Claim-171 source has no unique P79 profile")
    profile = matches[0]
    if (
        tuple(profile["arrow_pair"]) != ARROWS
        or tuple(tuple(layer) for layer in profile["source_layers"])
        != LAYERS
    ):
        raise RuntimeError("the canonical P79 profile changed")
    return profile


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.perf_counter()
    profile = selected_profile()

    initial = gf2_initial_bipartite_flag_orbit(ARROWS)
    states = (initial,)
    stages = [
        {
            "degree": 1,
            "target_dimensions": list(ARROWS),
            "input_orbit_count": 1,
            "input_raw_flag_count": 1,
            "representative_extension_count": 1,
            "raw_output_flag_count": 1,
            "output_orbit_count": 1,
            "seconds": 0.0,
        }
    ]
    for degree, target in enumerate(LAYERS[1:], start=2):
        stage_started = time.perf_counter()
        stage = gf2_bipartite_flag_orbit_stage(
            states,
            ARROWS,
            degree=degree,
            target_dimensions=target,
        )
        states = stage.orbits
        row = {
            **stage.summary_dict(),
            "seconds": time.perf_counter() - stage_started,
        }
        stages.append(row)
        print(
            json.dumps(
                {
                    "phase": "homogeneous_stage",
                    "degree": degree,
                    "raw_flags": stage.raw_output_flag_count,
                    "orbits": len(states),
                    "representative_extensions": (
                        stage.representative_extension_count
                    ),
                    "seconds": row["seconds"],
                }
            ),
            flush=True,
        )

    if (
        sum(state.raw_weight for state in states) != EXPECTED_RAW_FLAGS
        or len(states) != EXPECTED_ORBITS
    ):
        raise RuntimeError("the exact P79 homogeneous census changed")

    orbit_rows = []
    for orbit_index, state in enumerate(states, start=1):
        signature = (*state.signature, ((), ()))
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = gf2_same_parity_tail_slots(signature, minimal, ARROWS)
        orbit_rows.append(
            {
                "homogeneous_orbit": orbit_index,
                "raw_flag_weight": state.raw_weight,
                "homogeneous_stabilizer_order": state.stabilizer_order,
                "homogeneous_stabilizer_generator_count": len(
                    state.stabilizer_generators
                ),
                "homogeneous_stabilizer_generators": [
                    serialize_element(element)
                    for element in state.stabilizer_generators
                ],
                "signature": serialize_signature(state.signature),
                "minimal_relation_layers": [
                    [list(layer[0]), list(layer[1])] for layer in minimal
                ],
                "minimal_relation_dimensions": [
                    [len(layer[0]), len(layer[1])] for layer in minimal
                ],
                "full_multi_jump": {
                    "tail_slot_count": len(slots),
                    "raw_tail_assignment_count": 1 << len(slots),
                    "tail_slot_count_by_target_degree": counter_dict(
                        slot.target_degree for slot in slots
                    ),
                    "tail_slot_count_by_degree_jump": counter_dict(
                        slot.target_degree - slot.degree for slot in slots
                    ),
                    "tail_slots": [asdict(slot) for slot in slots],
                },
            }
        )
    cover = sum(
        row["full_multi_jump"]["raw_tail_assignment_count"]
        for row in orbit_rows
    )
    if cover != EXPECTED_COVER:
        raise RuntimeError("the exact P79 tail capacity changed")

    output = {
        "schema": "rank-two-dimension25-p79-gf2-capacity-v1",
        "status": "verified-computationally",
        "complete": True,
        "scope": {
            "label": LABEL,
            "field": "GF(2)",
            "question": (
                "all homogeneous quotient-dual flags modulo arrow change "
                "and every reduced same-parity multi-jump tail coordinate"
            ),
        },
        "source": str(SOURCE.relative_to(ROOT)),
        "profile": {
            "cartan": profile["cartan"],
            "arrow_pair": list(ARROWS),
            "source_layers": [list(layer) for layer in LAYERS],
        },
        "counts": {
            "arrow_change_group_order": (
                gf2_bipartite_arrow_change_order(ARROWS)
            ),
            "raw_homogeneous_flags": EXPECTED_RAW_FLAGS,
            "homogeneous_arrow_change_orbits": EXPECTED_ORBITS,
            "tail_slot_count_distribution": counter_dict(
                row["full_multi_jump"]["tail_slot_count"]
                for row in orbit_rows
            ),
            "complete_representative_multi_jump_cover": cover,
        },
        "stages": stages,
        "orbits": orbit_rows,
        "conventions": {
            "homogeneous_action": (
                "recursive orbit-stabilizer reduction at every layer"
            ),
            "stabilizers": (
                "Schreier generators compressed in the faithful action "
                "on nonzero arrow vectors"
            ),
            "tail_cover": (
                "all later nonzero same-parity quotient coordinates on "
                "minimal homogeneous relations"
            ),
        },
        "software": {
            "python": platform.python_version(),
            "sympy": __import__("sympy").__version__,
        },
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2), flush=True)


if __name__ == "__main__":
    main()
