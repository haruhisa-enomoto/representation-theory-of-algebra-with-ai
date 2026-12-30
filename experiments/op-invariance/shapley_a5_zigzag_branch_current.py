#!/usr/bin/env python3
"""Exact asymmetric branch-current discriminator on hereditary zigzag A5.

The bounded-harmonic box has 24,883,200 states, so this uses mixed-radix
NumPy chunks.  It computes the canonical q=1 Shapley current exactly and
checks its positive decomposition through the two projective radical cuts.
This is a mechanism discriminator, not a proof of weak OP.
"""

from __future__ import annotations

from fractions import Fraction
import importlib.util
import json
import math
import os
from pathlib import Path

import numpy as np


ROOT = Path(
    os.environ.get("SUBCAT_RESEARCH_ROOT", Path(__file__).absolute().parents[2])
)
MESH_PATH = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
HELPER_PATH = ROOT / "experiments/op-invariance/bounded_harmonic_gate_telescope.py"
DATA_PATH = ROOT / "data/op-invariance/shapley_a5_zigzag_branch_current.json"
RESULT_PATH = ROOT / "results/op-invariance/shapley_a5_zigzag_branch_current.md"

SPEC = importlib.util.spec_from_file_location("bounded_harmonic", HELPER_PATH)
HELPER = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(HELPER)


def shapley_weight(a_count: int, b_count: int) -> Fraction:
    return Fraction(
        math.factorial(a_count) * math.factorial(b_count),
        math.factorial(a_count + b_count + 1),
    )


def exact_current(mesh: dict) -> dict:
    k = np.array(HELPER.mesh_matrix(mesh), dtype=np.int16)
    n = len(k)
    hom = np.array(HELPER.invert_matrix(k.tolist()), dtype=np.int64)
    projectives = {int(i) for i, value in mesh["proj"].items() if value}
    injectives = {int(i) for i, value in mesh["inj"].items() if value}
    height = np.array(
        [sum(hom[p, y] for p in projectives) for y in range(n)],
        dtype=np.int16,
    )

    tau = {int(a): int(b) for a, b in mesh["tau"].items()}
    nakayama: dict[int, int] = {}
    for projective in projectives:
        candidates = [
            injective
            for injective in injectives
            if np.array_equal(hom[projective], hom[:, injective])
        ]
        assert len(candidates) == 1
        nakayama[projective] = candidates[0]
    sigma = {**tau, **nakayama}
    cycles = HELPER.characteristic_cycles(sigma, projectives)
    order = np.array([vertex for cycle in cycles for vertex in cycle], dtype=np.int16)
    sigma_order = np.array([sigma[int(vertex)] for vertex in order], dtype=np.int16)
    cycle_of = {
        vertex: cycle_index
        for cycle_index, cycle in enumerate(cycles)
        for vertex in cycle
    }

    bases = height.astype(np.int64) + 1
    strides = np.cumprod(np.r_[1, bases[:-1]])
    box_size = int(np.prod(bases))
    type_counts = np.zeros((n + 1, n + 1), dtype=np.int64)
    plus_counts = np.zeros((n, n + 1, n + 1), dtype=np.int64)
    minus_counts = np.zeros((n, n + 1, n + 1), dtype=np.int64)
    q_total = s_total = active_total = 0

    for start in range(0, box_size, 500_000):
        stop = min(box_size, start + 500_000)
        indices = np.arange(start, stop, dtype=np.int64)
        delta = ((indices[:, None] // strides) % bases).astype(np.int16)
        q_relation = delta @ k == 0
        s_relation = delta @ k.T == 0
        a_gate = (delta[:, order] == height[order]) | q_relation[:, order]
        b_gate = (
            (delta[:, sigma_order] == height[sigma_order])
            | s_relation[:, sigma_order]
        )
        q_total += int(np.all(a_gate, axis=1).sum())
        s_total += int(np.all(b_gate, axis=1).sum())

        active = np.all(a_gate | b_gate, axis=1)
        a_gate = a_gate[active]
        b_gate = b_gate[active]
        active_total += len(a_gate)
        q_only = (a_gate & ~b_gate).sum(axis=1)
        s_only = (~a_gate & b_gate).sum(axis=1)
        keys = q_only * (n + 1) + s_only
        type_counts += np.bincount(
            keys, minlength=(n + 1) ** 2
        ).reshape(n + 1, n + 1)
        for position in range(n):
            plus = a_gate[:, position] & ~b_gate[:, position]
            minus = ~a_gate[:, position] & b_gate[:, position]
            plus_counts[position] += np.bincount(
                keys[plus], minlength=(n + 1) ** 2
            ).reshape(n + 1, n + 1)
            minus_counts[position] += np.bincount(
                keys[minus], minlength=(n + 1) ** 2
            ).reshape(n + 1, n + 1)

    vertex_current = [Fraction(0) for _ in range(n)]
    for position in range(n):
        for a_count in range(n + 1):
            for b_count in range(n + 1):
                if a_count:
                    vertex_current[position] += (
                        int(plus_counts[position, a_count, b_count])
                        * shapley_weight(a_count - 1, b_count)
                    )
                if b_count:
                    vertex_current[position] -= (
                        int(minus_counts[position, a_count, b_count])
                        * shapley_weight(a_count, b_count - 1)
                    )

    position_of = {int(vertex): position for position, vertex in enumerate(order)}
    cycle_current = [
        sum((vertex_current[position_of[vertex]] for vertex in cycle), Fraction(0))
        for cycle in cycles
    ]
    assert sum(cycle_current) == q_total - s_total == 0

    def projective_radical_boundary(projective: int) -> list[int]:
        radical = list(map(int, mesh["radp"][str(projective)]))
        vector = [0] * len(cycles)
        vector[cycle_of[projective]] -= len(radical)
        for middle in radical:
            vector[cycle_of[middle]] += 1
        return vector

    first_boundary = projective_radical_boundary(0)
    second_boundary = projective_radical_boundary(2)
    assert first_boundary == [-1, 1, 0]
    assert second_boundary == [0, 2, -2]
    first_coefficient = -cycle_current[0]
    second_coefficient = -cycle_current[2] / 2
    assert first_coefficient > 0 and second_coefficient > 0
    reconstructed = [
        first_coefficient * first_boundary[i]
        + second_coefficient * second_boundary[i]
        for i in range(len(cycles))
    ]
    assert reconstructed == cycle_current

    return {
        "tag": "A5_zigzag",
        "n": n,
        "height": list(map(int, height)),
        "box_size": box_size,
        "active_hybrid_states": active_total,
        "weak_totals": {"Q": q_total, "S": s_total},
        "cycles": cycles,
        "vertex_order": list(map(int, order)),
        "vertex_current": [str(value) for value in vertex_current],
        "cycle_current": [str(value) for value in cycle_current],
        "positive_projective_radical_decomposition": [
            {
                "projective": 0,
                "radical": list(map(int, mesh["radp"]["0"])),
                "boundary": first_boundary,
                "coefficient": str(first_coefficient),
            },
            {
                "projective": 2,
                "radical": list(map(int, mesh["radp"]["2"])),
                "boundary": second_boundary,
                "coefficient": str(second_coefficient),
            },
        ],
        "hybrid_type_counts": {
            f"{a_count},{b_count}": int(type_counts[a_count, b_count])
            for a_count in range(n + 1)
            for b_count in range(n + 1)
            if type_counts[a_count, b_count]
        },
    }


def write_result(case: dict) -> None:
    first, second = case["positive_projective_radical_decomposition"]
    RESULT_PATH.write_text(
        "\n".join(
            [
                "# Exact asymmetric Shapley branch current on zigzag A5",
                "",
                "Date: `2026-07-17`",
                "",
                "Scope: exact full bounded-harmonic box on the fixed hereditary zigzag A5 control; mechanism discriminator, not census.",
                "",
                "Conventions: pair the Q factor at `y` with the S factor at `sigma(y)`, where `sigma` extends `tau` by the Nakayama projective-injective pairing; take the canonical Shapley order-average at `q=1`; a projective-radical boundary has coefficient `-r` at a projective with `r` radical summand occurrences and coefficient `+1` at each occurrence.",
                "",
                "Script: `experiments/op-invariance/shapley_a5_zigzag_branch_current.py`",
                "",
                "Command: `SUBCAT_RESEARCH_ROOT=<local-path> bash tools/uv-run python experiments/op-invariance/shapley_a5_zigzag_branch_current.py`.",
                "",
                f"The full `{case['box_size']:,}`-state bounded-harmonic box was enumerated exactly at `q=1`. The weak totals are `{case['weak_totals']['Q']} = {case['weak_totals']['S']}`.",
                "",
                f"On the three extended-translation cycles `{case['cycles']}`, the canonical cycle current is `{case['cycle_current']}`.",
                "",
                "It has the verified positive projective-radical decomposition",
                "",
                f"`{first['coefficient']} * {first['boundary']} + {second['coefficient']} * {second['boundary']}`.",
                "",
                "The two boundary vectors come respectively from `rad P_0 = [1]` and `rad P_2 = [3,1]`. This asymmetric two-branch control supports the local mesh-boundary target beyond the one-branch and symmetric D4 cases. It does not prove weak OP or the universal branch decomposition.",
            ]
        )
        + "\n"
    )


def main() -> None:
    mesh = json.loads(MESH_PATH.read_text())["mesh_data"]["A5_zigzag"]
    case = exact_current(mesh)
    payload = {
        "date": "2026-07-17",
        "scope": "exact full bounded-harmonic box on the fixed hereditary zigzag A5 control; mechanism discriminator, not census",
        "conventions": {
            "paired_factor": "Q at y paired with S at sigma(y), where sigma extends tau by the Nakayama projective-injective pairing",
            "current": "canonical Shapley order-average at q=1",
            "boundary": "-r on the characteristic of a projective with r radical summand occurrences, plus one on the characteristic of each radical occurrence",
        },
        "case": case,
    }
    DATA_PATH.write_text(json.dumps(payload, indent=2) + "\n")
    write_result(case)


if __name__ == "__main__":
    main()
