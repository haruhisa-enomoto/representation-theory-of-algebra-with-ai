"""Test the positive-root hyperplane-arrangement weak-OP mechanism.

For a representation-directed algebra the indecomposable dimension vectors are
the positive roots of its Tits form.  A tempting extension of the hereditary
Weyl-chamber proof is

    |L_Q(A)| = number of chambers of {dim(M)^perp : M indecomposable}.

This script computes that chamber number exactly for the commutative diamond
and the two fixed five-element incidence-algebra battery cases.  It also keeps
the radical-square-zero A3 control, where the tempting formula does hold.

The chamber number is obtained from the characteristic polynomial of the
central arrangement using the subset formula and Zaslavsky's theorem.  Ranks
are computed modulo a prime larger than a certified Leibniz bound for every
integer minor, so the modular ranks equal the rational ranks exactly.

Run at repository root:

    bash tools/uv-run python \
      experiments/incidence-op/root_arrangement_obstruction.py
"""
from __future__ import annotations

import json
import math
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/incidence-op/extremal_deletion_probe.json"
OUT_JSON = ROOT / "data/incidence-op/root_arrangement_obstruction.json"
OUT_MD = ROOT / "results/incidence-op/root_arrangement_obstruction.md"
PRIME = 1_000_003


def add_to_rref(
    basis: tuple[tuple[int, tuple[int, ...]], ...],
    vector: list[int] | tuple[int, ...],
) -> tuple[tuple[int, tuple[int, ...]], ...]:
    """Return the canonical row-reduced basis after adjoining ``vector``."""
    row = [entry % PRIME for entry in vector]
    for pivot, old in basis:
        if row[pivot]:
            scalar = row[pivot]
            row = [(a - scalar * b) % PRIME for a, b in zip(row, old)]
    for pivot, entry in enumerate(row):
        if not entry:
            continue
        inverse = pow(entry, -1, PRIME)
        row = [(inverse * value) % PRIME for value in row]
        updated = []
        for old_pivot, old_tuple in basis:
            old = list(old_tuple)
            if old[pivot]:
                scalar = old[pivot]
                old = [(a - scalar * b) % PRIME for a, b in zip(old, row)]
            updated.append((old_pivot, tuple(old)))
        updated.append((pivot, tuple(row)))
        updated.sort()
        return tuple(updated)
    return basis


def arrangement_record(vectors: list[list[int]], q_closed_count: int) -> dict:
    n = len(vectors)
    ambient_dimension = len(vectors[0])
    max_entry = max(abs(entry) for vector in vectors for entry in vector)
    minor_bound = max(
        math.factorial(size) * max_entry**size
        for size in range(1, ambient_dimension + 1)
    )
    if not minor_bound < PRIME:
        raise AssertionError("chosen prime does not certify rational ranks")

    bases: list[tuple[tuple[int, tuple[int, ...]], ...]] = [()] * (1 << n)
    characteristic = [0] * (ambient_dimension + 1)
    full_rank = 0
    for mask in range(1 << n):
        if mask:
            bit = mask & -mask
            index = bit.bit_length() - 1
            bases[mask] = add_to_rref(bases[mask ^ bit], vectors[index])
        rank = len(bases[mask])
        full_rank = max(full_rank, rank)
        characteristic[ambient_dimension - rank] += (-1) ** mask.bit_count()

    if full_rank != ambient_dimension:
        raise AssertionError("the tested central arrangement is not essential")
    chi_minus_one = sum(
        coefficient * (-1) ** exponent
        for exponent, coefficient in enumerate(characteristic)
    )
    chamber_count = (-1) ** ambient_dimension * chi_minus_one
    if chamber_count <= 0:
        raise AssertionError("Zaslavsky chamber count has the wrong sign")
    return {
        "ambient_dimension": ambient_dimension,
        "hyperplane_count": n,
        "maximum_vector_entry": max_entry,
        "leibniz_minor_bound": minor_bound,
        "rank_prime": PRIME,
        "rational_rank_certified": True,
        "characteristic_coefficients_in_increasing_degree": characteristic,
        "characteristic_at_minus_one": chi_minus_one,
        "chamber_count": chamber_count,
        "q_closed_count": q_closed_count,
        "difference_q_closed_minus_chambers": q_closed_count - chamber_count,
        "root_arrangement_formula_holds": q_closed_count == chamber_count,
    }


def main() -> None:
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    rows = []

    # A non-incidence mechanism control: the five positive roots of
    # k(1->2->3)/(path of length two), whose exact Q-closed count is 18.
    controls = [{
        "case": "radical_square_zero_A3_control",
        "source": "hand dimension vectors; OP ledger row 4",
        "vectors": [
            [1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 0], [0, 1, 1]
        ],
        "q_closed_count": 18,
    }]
    for control in controls:
        record = arrangement_record(control.pop("vectors"), control.pop("q_closed_count"))
        rows.append({**control, **record})

    for row in source["rows"]:
        rows.append({
            "case": row["case"],
            "source": str(SOURCE.relative_to(ROOT)),
            **arrangement_record(
                row["dimension_vectors_1based_modules"],
                row["FAC"]["state_count"],
            ),
        })

    payload = {
        "schema": "incidence_root_arrangement_obstruction_v1",
        "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": (
            "bash tools/uv-run python "
            "experiments/incidence-op/root_arrangement_obstruction.py"
        ),
        "method": (
            "central arrangement on indecomposable dimension-vector normals; "
            "characteristic polynomial by the subset-rank formula; chamber "
            "count by Zaslavsky; ranks modulo a prime exceeding the displayed "
            "Leibniz bound for every integer minor"
        ),
        "rows": rows,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Positive-root arrangement obstruction",
        "",
        f"Date: {payload['created_at']}",
        "",
        f"Command: `{payload['command']}`",
        "",
        "The hyperplanes are perpendicular to the indecomposable dimension",
        "vectors. The displayed modular ranks are exact rational ranks: every",
        "integer minor has absolute value below the chosen prime. Chamber counts",
        "then follow from the characteristic polynomial and Zaslavsky's theorem.",
        "",
        "| case | roots | Q-closed sets | arrangement chambers | difference | formula |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for row in rows:
        lines.append(
            f"| {row['case']} | {row['hyperplane_count']} | "
            f"{row['q_closed_count']} | {row['chamber_count']} | "
            f"{row['difference_q_closed_minus_chambers']} | "
            f"{row['root_arrangement_formula_holds']} |"
        )
    lines += [
        "",
        "The radical-square-zero control agrees, as do hereditary Dynkin controls",
        "by the usual Coxeter arrangement. The commutative diamond is already a",
        "counterexample: 168 quotient-closed subcategories versus 160 chambers.",
        "Thus representation-directedness, positive-root uniqueness, and the Tits",
        "form do not turn weak OP into ordinary root-hyperplane chamber counting.",
        "Any fixed invertible change from dimension coordinates to K0/projective",
        "coordinates leaves the arrangement matroid unchanged, so that repair does",
        "not alter the obstruction.",
    ]
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT_JSON.relative_to(ROOT)}")
    print(f"wrote {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
