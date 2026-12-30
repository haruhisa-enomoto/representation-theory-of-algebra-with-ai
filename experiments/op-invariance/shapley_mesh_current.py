#!/usr/bin/env python3
"""Canonical order-averaged weak-OP current on fixed AR controls.

At q=1 pair every bounded-harmonic Q gate with its S gate through the
extended translation permutation sigma.  The Shapley product identity
allocates the pointwise difference to the paired factors without choosing an
order.  This script computes the resulting exact rational current on each
sigma characteristic and tests two stronger candidate mechanisms.

This is a bounded mechanism discriminator, not a proof or a census.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import product
import importlib.util
import json
import math
import os
from pathlib import Path


ROOT = Path(
    os.environ.get("SUBCAT_RESEARCH_ROOT", Path(__file__).absolute().parents[2])
)
MESH_PATH = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
CONE_PATH = ROOT / "data/op-invariance/ar_principal_cone_probe.json"
DATA_PATH = ROOT / "data/op-invariance/shapley_mesh_current.json"
RESULT_PATH = ROOT / "results/op-invariance/shapley_mesh_current.md"
HELPER_PATH = ROOT / "experiments/op-invariance/bounded_harmonic_gate_telescope.py"

SPEC = importlib.util.spec_from_file_location("bounded_harmonic", HELPER_PATH)
HELPER = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(HELPER)


def shapley_weight(a_count: int, b_count: int) -> Fraction:
    """Integral of t^a (1-t)^b on the unit interval."""

    return Fraction(
        math.factorial(a_count) * math.factorial(b_count),
        math.factorial(a_count + b_count + 1),
    )


def polynomial_coefficients(types: Counter[tuple[int, int]]) -> list[int]:
    degree = max((a + b for a, b in types), default=0)
    coefficients = [0] * (degree + 1)
    for (a, b), count in types.items():
        for j in range(b + 1):
            coefficients[a + j] += count * (-1) ** j * math.comb(b, j)
    return coefficients


def substitute_one_minus_t(coefficients: list[int]) -> list[int]:
    answer = [0] * len(coefficients)
    for degree, count in enumerate(coefficients):
        for j in range(degree + 1):
            answer[j] += count * (-1) ** j * math.comb(degree, j)
    return answer


def analyze(tag: str, mesh: dict, cone: dict) -> dict:
    h = list(map(int, cone["height"]))
    n = len(h)
    k = HELPER.mesh_matrix(mesh)
    columns = HELPER.sparse_columns(k)
    rows = HELPER.sparse_rows(k)
    tau = {int(a): int(b) for a, b in mesh["tau"].items()}
    projectives = {int(i) for i, value in mesh["proj"].items() if value}
    injectives = {int(i) for i, value in mesh["inj"].items() if value}
    hom = [[int(x) for x in row] for row in HELPER.invert_matrix(k)]

    nu: dict[int, int] = {}
    for p in projectives:
        candidates = [
            i
            for i in injectives
            if hom[p] == [hom[x][i] for x in range(n)]
        ]
        assert len(candidates) == 1, (tag, p, candidates)
        nu[p] = candidates[0]
    sigma = {**tau, **nu}
    assert set(sigma) == set(range(n)) == set(sigma.values())
    cycles = HELPER.characteristic_cycles(sigma, projectives)
    order = [vertex for cycle in cycles for vertex in cycle]
    cycle_of = {
        vertex: cycle_index
        for cycle_index, cycle in enumerate(cycles)
        for vertex in cycle
    }

    cycle_current = [Fraction(0) for _ in cycles]
    vertex_current = {vertex: Fraction(0) for vertex in order}
    boundary_current = Fraction(0)
    interior_current = Fraction(0)
    hybrid_types: Counter[tuple[int, int]] = Counter()
    q_total = s_total = 0
    box_size = 0

    for delta in product(*(range(ceiling + 1) for ceiling in h)):
        box_size += 1
        q_relation = [
            sum(coefficient * delta[i] for i, coefficient in column) == 0
            for column in columns
        ]
        s_relation = [
            sum(coefficient * delta[j] for j, coefficient in row) == 0
            for row in rows
        ]
        a = [int(delta[y] == h[y] or q_relation[y]) for y in order]
        b = [
            int(
                delta[sigma[y]] == h[sigma[y]]
                or s_relation[sigma[y]]
            )
            for y in order
        ]
        q_total += math.prod(a)
        s_total += math.prod(b)

        neither = sum(x == y == 0 for x, y in zip(a, b))
        q_only = sum(x == 1 and y == 0 for x, y in zip(a, b))
        s_only = sum(x == 0 and y == 1 for x, y in zip(a, b))
        if not neither:
            hybrid_types[q_only, s_only] += 1

        allocated = Fraction(0)
        if not neither:
            for position, vertex in enumerate(order):
                if a[position] == b[position]:
                    continue
                if a[position]:
                    weight = shapley_weight(q_only - 1, s_only)
                    term = weight
                else:
                    weight = shapley_weight(q_only, s_only - 1)
                    term = -weight
                allocated += term
                cycle_current[cycle_of[vertex]] += term
                vertex_current[vertex] += term
                if vertex in projectives:
                    boundary_current += term
                else:
                    interior_current += term
        assert allocated == math.prod(a) - math.prod(b)

    expected_total = sum(map(int, cone["common_profile"]))
    assert q_total == s_total == expected_total
    assert sum(cycle_current) == 0
    assert interior_current + boundary_current == 0

    coefficients = polynomial_coefficients(hybrid_types)
    reflected = substitute_one_minus_t(coefficients)
    half_value = sum(
        Fraction(count, 2 ** (a + b))
        for (a, b), count in hybrid_types.items()
    )
    return {
        "tag": tag,
        "n": n,
        "height": h,
        "box_size": box_size,
        "weak_total": q_total,
        "cycles": cycles,
        "cycle_current": [str(value) for value in cycle_current],
        "vertex_order": order,
        "vertex_current": [str(vertex_current[y]) for y in order],
        "interior_current": str(interior_current),
        "boundary_current": str(boundary_current),
        "cyclewise_cancellation": all(value == 0 for value in cycle_current),
        "hybrid_interpolation_at_half": str(half_value),
        "hybrid_interpolation_constant": all(
            value == (q_total if degree == 0 else 0)
            for degree, value in enumerate(coefficients)
        ),
        "hybrid_interpolation_reflection_symmetric": coefficients == reflected,
    }


def write_results(payload: dict) -> None:
    rows = []
    for case in payload["cases"]:
        rows.append(
            "| {tag} | {n} | {box_size:,} | {weak_total} | `{cycles}` | "
            "`{cycle_current}` | {cyclewise_cancellation} | {constant} | {symmetric} |".format(
                tag=case["tag"],
                n=case["n"],
                box_size=case["box_size"],
                weak_total=case["weak_total"],
                cycles=case["cycles"],
                cycle_current=case["cycle_current"],
                cyclewise_cancellation=case["cyclewise_cancellation"],
                constant=case["hybrid_interpolation_constant"],
                symmetric=case["hybrid_interpolation_reflection_symmetric"],
            )
        )
    text = "\n".join(
        [
            "# Canonical Shapley mesh-current discriminator",
            "",
            "Date: `2026-07-17`",
            "",
            "Scope: all 13 fixed algebraic bounded-harmonic controls with retained heights; exact full-box enumeration; mechanism discriminator, not census.",
            "",
            "Conventions: pair the Q gate at `y` with the S gate at `sigma(y)`, where `sigma` extends `tau` by the Nakayama projective-injective pairing; take the Shapley order-average of the pointwise product-replacement identity at `q=1`; the hybrid interpolation is `sum_delta product_i((1-t)B_i+tA_i)`.",
            "",
            "Script: `experiments/op-invariance/shapley_mesh_current.py`",
            "",
            "Command: `SUBCAT_RESEARCH_ROOT=<local-path> bash tools/uv-run python experiments/op-invariance/shapley_mesh_current.py`.",
            "",
            "The order-averaged product current was computed exactly at `q=1` on the fixed bounded-harmonic algebra controls below.",
            "",
            "| case | n | box states | weak total | extended-translation cycles | cycle currents | all cycles zero | interpolation constant | `t -> 1-t` symmetric |",
            "|---|---:|---:|---:|---|---|---|---|---|",
            *rows,
            "",
            "Independent characteristic cancellation is false on inward `A3`, hereditary `D4`, and loop-two-exits.  On those controls the nonzero vectors have the Kirchhoff form `(-r a,a,...,a)` at the unique chiral branch (`r=1,3,2`).  The simpler claim that the hybrid Q/S interpolation is constant or reflection-symmetric is also false.",
            "",
            "This is a bounded mechanism discriminator, not a proof of weak OP.",
        ]
    )
    RESULT_PATH.write_text(text + "\n")


def main() -> None:
    meshes = json.loads(MESH_PATH.read_text())["mesh_data"]
    cones = json.loads(CONE_PATH.read_text())["battery"]
    cone_by_tag = {row["tag"]: row for row in cones}
    tags = [row["tag"] for row in cones if row["tag"] in meshes]
    cases = [analyze(tag, meshes[tag], cone_by_tag[tag]) for tag in tags]
    payload = {
        "date": "2026-07-17",
        "scope": "all 13 fixed algebraic bounded-harmonic controls with retained heights; exact full-box enumeration; mechanism discriminator, not census",
        "conventions": {
            "paired_factor": "Q gate at y paired with S gate at sigma(y), where sigma extends tau by the Nakayama projective-injective pairing",
            "current": "Shapley order-average of the pointwise product-replacement identity at q=1",
            "hybrid_interpolation": "sum_delta product_i((1-t)B_i+tA_i)",
        },
        "cases": cases,
    }
    DATA_PATH.write_text(json.dumps(payload, indent=2) + "\n")
    write_results(payload)


if __name__ == "__main__":
    main()
