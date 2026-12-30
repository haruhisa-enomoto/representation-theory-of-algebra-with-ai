#!/usr/bin/env python3
"""Verify a radical-square-zero obstruction to the fixed tau phase table.

The algebra is the radical-square-zero algebra of the bidirected three-star.
Its separated quiver is a disjoint union of two D4 diagrams, so the algebra is
representation-finite.  The terminal AR category satisfies the transport
interval inequalities but contains a shift not accepted by the fixed
25-state phase table of Claim 47.
"""

from __future__ import annotations

import argparse
from collections import Counter
import importlib.util
import json
from pathlib import Path
import sys

import qpa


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


balance = load("rsz_phase_balance_source", BALANCE_SOURCE)


def make_algebra():
    arrows = (
        ("0", "1", "a01"),
        ("0", "2", "a02"),
        ("0", "3", "a03"),
        ("1", "0", "a10"),
        ("2", "0", "a20"),
        ("3", "0", "a30"),
    )
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(["0", "1", "2", "3"], arrows),
    )
    relations = []
    for left_source, left_target, left_name in arrows:
        for right_source, _right_target, right_name in arrows:
            if left_target == right_source:
                relations.append(
                    parent.generator(left_name) * parent.generator(right_name)
                )
    return parent.quotient(relations)


def active_vertex_count(state):
    vertices = set(state.projectives) | set(state.injectives)
    vertices.update(vertex for pair in state.arrows for vertex in pair)
    vertices.update(vertex for pair in state.tau for vertex in pair)
    return len(vertices)


def verify():
    algebra = make_algebra()
    modules, lengths, vectors, initial = (
        balance.source.incidence.terminal.initial_state(
            algebra,
            starting_maps=balance.source.incidence.starting_maps,
        )
    )
    records = balance.source.incidence.map_records(modules)
    states = list(balance.source.incidence.terminal_states(initial, lengths))
    rows = []
    for state_number, state in enumerate(states):
        types = balance.mesh_types(state, records)
        monic_graph = balance.incidence_graph(state, records, "mono")
        epic_graph = balance.incidence_graph(state, records, "epi")
        component_orbit_hall = balance.component_orbit_hall_profile(
            state,
            records,
            {
                "mono": monic_graph["component_of"],
                "epi": epic_graph["component_of"],
            },
            types,
        )
        block_rows = []
        for cyclic, vertices in balance.tau_orbits(state):
            ordered = [types.get(vertex) for vertex in vertices]
            blocks = (
                balance.cyclic_blocks(ordered)
                if cyclic
                else balance.linear_blocks(ordered)
            )
            for block in blocks:
                if cyclic and len(block) == len(ordered):
                    continue
                simple = tuple((item[1], item[2]) for item in block)
                gaps = tuple(
                    simple[index][1] - simple[index + 1][0]
                    for index in range(len(simple) - 1)
                )
                interval_failures = [
                    (start, stop)
                    for start in range(len(gaps))
                    for stop in range(start + 1, len(gaps) + 1)
                    if sum(gaps[start:stop]) < stop - start - 1
                ]
                phase_shift_failures = []
                for index in range(len(simple) - 3):
                    source = simple[index : index + 3]
                    target = simple[index + 1 : index + 4]
                    source_phase = int(source in balance.PHASE_ONE_STATES)
                    target_phase = int(target in balance.PHASE_ONE_STATES)
                    if gaps[index + 2] < 1 + target_phase - source_phase:
                        phase_shift_failures.append(
                            {
                                "index": index,
                                "source": source,
                                "target": target,
                                "source_phase": source_phase,
                                "target_phase": target_phase,
                                "new_gap": gaps[index + 2],
                            }
                        )
                block_rows.append(
                    {
                        "types": simple,
                        "gaps": gaps,
                        "surplus": sum(item[1] - item[0] - 1 for item in simple),
                        "interval_failures": interval_failures,
                        "phase_shift_failures": phase_shift_failures,
                    }
                )
        vertex_count = active_vertex_count(state)
        arrow_count = len(state.arrows)
        mesh_count = len(state.tau)
        rows.append(
            {
                "state_number": state_number,
                "vertices": vertex_count,
                "arrows": arrow_count,
                "meshes": mesh_count,
                "chi": vertex_count - arrow_count + mesh_count,
                "rank": 4,
                "surplus": 2 * mesh_count - arrow_count,
                "projective_injective": sorted(
                    set(state.projectives) & set(state.injectives)
                ),
                "monic_incidence_component_profile": (monic_graph["profile"]),
                "epic_incidence_component_profile": epic_graph["profile"],
                "component_orbit_hall": component_orbit_hall,
                "blocks": block_rows,
            }
        )
    assert len(modules) == 20
    assert len(states) == 1
    assert len(rows) == 1
    row = rows[0]
    assert {
        key: row[key]
        for key in ("vertices", "arrows", "meshes", "chi", "rank", "surplus")
    } == {
        "vertices": 20,
        "arrows": 30,
        "meshes": 16,
        "chi": 6,
        "rank": 4,
        "surplus": 2,
    }
    assert row["projective_injective"] == []
    assert row["monic_incidence_component_profile"] == (
        (1, 0, 0),
        (1, 0, 0),
        (1, 0, 0),
        (4, 3, 0),
        (4, 3, 0),
        (7, 6, 0),
    )
    assert (
        row["epic_incidence_component_profile"]
        == row["monic_incidence_component_profile"]
    )
    assert row["component_orbit_hall"] == {
        "demands": 12,
        "resources": 14,
        "minimum_degree": 5,
        "matching": 12,
        "component_profile": ((6, 7, 30, 18), (6, 7, 30, 18)),
    }
    assert len(row["blocks"]) == 1
    block = row["blocks"][0]
    assert block["types"] == ((0, 3), (3, 3), (0, 0), (0, 3))
    assert block["gaps"] == (0, 3, 0)
    assert block["surplus"] == 2
    assert block["interval_failures"] == []
    assert block["phase_shift_failures"] == [
        {
            "index": 0,
            "source": ((0, 3), (3, 3), (0, 0)),
            "target": ((3, 3), (0, 0), (0, 3)),
            "source_phase": 0,
            "target_phase": 0,
            "new_gap": 0,
        }
    ]
    return {
        "schema_version": 2,
        "engine": "qpa Python binding (source-faithful Rust port)",
        "field": "GF(2)",
        "module_side": "right",
        "path_composition": "left-to-right",
        "presentation": {
            "vertices": ["0", "1", "2", "3"],
            "arrows": ["0->1", "0->2", "0->3", "1->0", "2->0", "3->0"],
            "relations": "all paths of length two",
            "separated_quiver": "D4 disjoint union D4",
        },
        "knitted_modules": len(modules),
        "dimension_vector_profile": {
            str(key): value
            for key, value in sorted(
                Counter(
                    tuple(int(entry) for entry in vector) for vector in vectors
                ).items(),
                key=lambda item: str(item[0]),
            )
        },
        "terminal_state_count": len(states),
        "states": rows,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = verify()
    text = json.dumps(result, indent=2, sort_keys=True)
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
