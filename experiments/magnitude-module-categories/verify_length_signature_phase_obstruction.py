#!/usr/bin/env python3
"""Verify that one-mesh length data cannot determine the tau reserve phase."""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
BALANCE_SOURCE = (
    ROOT
    / "experiments/magnitude-module-categories/verify_tau_orbit_branch_balance_diagnostics.py"
)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


balance = load("length_signature_phase_balance", BALANCE_SOURCE)
D5_EDGES = [(0, 2), (1, 2), (2, 3), (3, 4)]
CONFLICT_SIGNATURE = ((0, 2), 7, 5, (3, 3, 6))


def three_arm_blocks(vertices, types):
    blocks = []
    current = []
    for vertex in vertices:
        if types.get(vertex, (0,))[0] == 3:
            current.append(vertex)
        elif current:
            blocks.append(tuple(current))
            current = []
    if current:
        blocks.append(tuple(current))
    return blocks


def feature(vertex, state, types, lengths):
    tau_vertex = dict(state.tau)[vertex]
    incoming = sorted(pair for pair in state.arrows if pair[1] == vertex)
    return (
        (types[vertex][1], types[vertex][2]),
        lengths[tau_vertex],
        lengths[vertex],
        tuple(sorted(lengths[source] for source, _target in incoming)),
    )


def analyze(mask):
    algebra = balance.oriented_dynkin_algebra(D5_EDGES, mask)
    modules, lengths, _vectors, initial = balance.source.incidence.terminal.initial_state(
        algebra,
        starting_maps=balance.source.incidence.starting_maps,
    )
    records = balance.source.incidence.map_records(modules)
    states = list(balance.source.incidence.terminal_states(initial, lengths))
    assert len(states) == 1
    state = states[0]
    rows = []
    for cyclic, vertices in balance.tau_orbits(state):
        if cyclic:
            continue
        for block in three_arm_blocks(vertices, balance.mesh_types(state, records)):
            types = balance.mesh_types(state, records)
            simple = tuple((types[vertex][1], types[vertex][2]) for vertex in block)
            features = tuple(feature(vertex, state, types, lengths) for vertex in block)
            gaps = tuple(
                simple[index][1] - simple[index + 1][0]
                for index in range(len(simple) - 1)
            )
            rows.append(
                {
                    "vertices": block,
                    "types": simple,
                    "features": features,
                    "gaps": gaps,
                    "interval_failures": [
                        (start, stop)
                        for start in range(len(gaps))
                        for stop in range(start + 1, len(gaps) + 1)
                        if sum(gaps[start:stop]) < stop - start - 1
                    ],
                }
            )
    return len(modules), rows


def verify():
    modules_zero, blocks_zero = analyze(0)
    modules_three, blocks_three = analyze(3)
    force_zero = [
        (block_number, index, block)
        for block_number, block in enumerate(blocks_zero)
        for index, gap in enumerate(block["gaps"])
        if gap == 0 and block["features"][index] == CONFLICT_SIGNATURE
    ]
    force_one = [
        (block_number, index, block)
        for block_number, block in enumerate(blocks_three)
        for index, gap in enumerate(block["gaps"])
        if gap == 0 and block["features"][index + 1] == CONFLICT_SIGNATURE
    ]
    assert modules_zero == 20
    assert modules_three == 20
    assert len(blocks_zero) == 1
    assert blocks_zero[0]["types"] == ((0, 2), (0, 2), (2, 3))
    assert blocks_zero[0]["gaps"] == (2, 0)
    assert blocks_zero[0]["features"][1] == CONFLICT_SIGNATURE
    assert len(blocks_three) == 1
    assert blocks_three[0]["types"] == ((0, 0), (0, 2), (0, 3))
    assert blocks_three[0]["gaps"] == (0, 2)
    assert blocks_three[0]["features"][1] == CONFLICT_SIGNATURE
    assert len(force_zero) == 1
    assert len(force_one) == 1
    assert all(
        not block["interval_failures"]
        for block in blocks_zero + blocks_three
    )
    return {
        "schema_version": 1,
        "engine": "qpa Python binding (source-faithful Rust port)",
        "field": "GF(2)",
        "module_side": "right",
        "path_composition": "left-to-right",
        "dynkin_type": "D5",
        "underlying_edges": D5_EDGES,
        "orientation_masks": [0, 3],
        "knitted_modules": {"mask_0": modules_zero, "mask_3": modules_three},
        "conflict_signature": CONFLICT_SIGNATURE,
        "force_phase_zero": force_zero,
        "force_phase_one": force_one,
        "all_blocks": {"mask_0": blocks_zero, "mask_3": blocks_three},
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = verify()
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
