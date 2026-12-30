"""All inter-block orbits on (2,L)|(): exact all-length formula.

The mathematical proof is recorded in the accompanying note.  This artifact
checks its exact all-fail profile classification and closed door polynomial
on every length 3 <= L <= 10.  Runs use exact integer arithmetic.  A run
stops only at exit, death, exact state repetition, or after touching every
selected nonprojective when no projective is selected; the last condition
already certifies the complete shadow and non-exit status.

Run from the repository root:

    uv run python \
      experiments/op-invariance/tq_problem_c_all_interblock_theorem.py

Outputs:

    data/op-invariance/tq_problem_c_all_interblock_theorem.json
    results/op-invariance/tq_problem_c_all_interblock_theorem.md
"""
from __future__ import annotations

import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

from subcat.tq_exact_allfail import (
    exact_allfail_until_repeat,
    minimal_shadow_profile,
    selected_orbit_arrows,
)

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "op-invariance"))

from tq_core_reduction_theorem import build_model

DATA_OUT = ROOT / "data" / "op-invariance" / (
    "tq_problem_c_all_interblock_theorem.json"
)
RESULT_OUT = ROOT / "results" / "op-invariance" / (
    "tq_problem_c_all_interblock_theorem.md"
)
MAX_LENGTH = 10


def all_interblock_mask(length):
    return (1 << length) - 1


def predicted_profile(length, deleted):
    """Minimal non-exiting shadow profile from the closed classification."""
    projective_a = deleted >> 0 & 1
    central = deleted >> 1 & 1
    projective_c = deleted >> 2 & 1
    occupied_c = [
        j for j in range(1, length) if deleted >> (2 + j) & 1
    ]
    count_c = len(occupied_c)

    if not central:
        if projective_a:
            return ()
        return tuple(1 << j for j in occupied_c)
    if projective_a and projective_c:
        return ()
    if projective_a:
        if count_c == 0:
            return (1,)
        if count_c == 1:
            return (1 | 1 << occupied_c[0],)
        return ()
    if projective_c:
        return (3,) if occupied_c == [1] else ()

    if count_c == 0:
        return (1,)
    if count_c == 1:
        return (1 | 1 << occupied_c[0],)
    if count_c == 2 and occupied_c[1] == occupied_c[0] + 1:
        return (1 | 1 << occupied_c[1],)
    return (1 | sum(1 << j for j in occupied_c),)


def add_polynomial(target, source, shift=0, scale=1):
    for degree, coefficient in enumerate(source):
        target[degree + shift] += scale * coefficient


def binomial_polynomial(power):
    return [math.comb(power, degree) for degree in range(power + 1)]


def closed_polynomial(length, door):
    """Coefficient list for the formula in the proof note."""
    n = length - 1
    u0 = door & 1
    bits = [(door >> j) & 1 for j in range(1, length)]
    open_count = sum(bits)
    hits = sum(bool(u0 or bit) for bit in bits)
    h1 = bool(u0 or bits[0])
    descents = (
        sum(bits[j] == 1 and bits[j + 1] == 0 for j in range(n - 1))
        if not u0
        else 0
    )
    full = binomial_polynomial(n)
    out = [0] * (length + 3)

    # central vertex absent; the c_0 projective is free.
    central_absent = [0] * (length + 2)
    add_polynomial(central_absent, full, shift=1)
    add_polynomial(central_absent, binomial_polynomial(open_count))
    add_polynomial(out, central_absent)
    add_polynomial(out, central_absent, shift=1)

    # central and both projectives selected.
    add_polynomial(out, full, shift=3)

    # central + a_0, but not c_0.
    one_projective_a = full[:]
    one_projective_a[0] += -1 + u0
    one_projective_a[1] += -n + hits
    add_polynomial(out, one_projective_a, shift=2)

    # central + c_0, but not a_0.
    one_projective_c = full[:]
    one_projective_c[1] -= int(not h1)
    add_polynomial(out, one_projective_c, shift=2)

    # central selected and no projective selected.
    if u0:
        no_projective = full[:]
    else:
        closed = binomial_polynomial(n - open_count)
        no_projective = full + [0] * (len(closed) - len(full))
        for degree, coefficient in enumerate(closed):
            no_projective[degree] -= coefficient
    no_projective += [0] * max(0, 3 - len(no_projective))
    no_projective[2] -= descents
    add_polynomial(out, no_projective, shift=1)
    assert all(coefficient >= 0 for coefficient in out)
    return out


def reflected_door(length, door):
    reflected = door & 1
    for j in range(1, length):
        if door >> j & 1:
            reflected |= 1 << (length - j)
    return reflected


def exact_profiles(length):
    model = build_model((2, length), ())
    bmask = all_interblock_mask(length)
    arrows = selected_orbit_arrows(model, bmask)
    assert len(model["borbs"]) == 2 * length - 2
    assert all(
        any(vertex < 2 for arrow in orbit for vertex in arrow)
        and any(vertex >= 2 for arrow in orbit for vertex in arrow)
        for orbit in model["borbs"][:length]
    )
    assert all(
        all(vertex >= 2 for arrow in orbit for vertex in arrow)
        for orbit in model["borbs"][length:]
    )

    sigma = {0: 1, 1: 0}
    sigma.update(
        {2 + j: 2 + length - 1 - j for j in range(length)}
    )
    reflected_reverse = {
        (sigma[end], sigma[start]) for start, end in arrows
    }
    assert reflected_reverse == set(arrows)

    profiles = defaultdict(Counter)
    statuses = Counter()
    trajectory_count = 0
    max_step = 0
    periods = set()
    for deleted in range(1 << model["ncw"]):
        shadows = []
        for source in model["Z"]:
            if not (deleted >> source & 1):
                continue
            outcome, shadow, step, period = exact_allfail_until_repeat(
                model,
                arrows,
                deleted,
                source,
                stop_on_complete_shadow=True,
            )
            trajectory_count += 1
            statuses[outcome] += 1
            max_step = max(max_step, step)
            if period:
                periods.add(period)
            if outcome != "exit":
                shadows.append(shadow)
        profile = minimal_shadow_profile(shadows)
        assert profile == predicted_profile(length, deleted)
        profiles[deleted.bit_count()][profile] += 1

    formula_checks = reflection_checks = 0
    for door in range(1 << length):
        direct = [0] * (model["ncw"] + 1)
        for occupancy in range(model["ncw"] + 1):
            direct[occupancy] = sum(
                multiplicity
                for profile, multiplicity in profiles[occupancy].items()
                if all(shadow & door for shadow in profile)
            )
        formula = closed_polynomial(length, door)
        assert direct == formula
        formula_checks += len(direct)
        assert formula == closed_polynomial(
            length, reflected_door(length, door)
        )
        reflection_checks += len(direct)

    return {
        "length": length,
        "core_occupancies": 1 << model["ncw"],
        "trajectories": trajectory_count,
        "statuses": dict(sorted(statuses.items())),
        "maximum_certificate_step": max_step,
        "periods": sorted(periods),
        "profile_rows": sum(len(counter) for counter in profiles.values()),
        "formula_coefficient_door_checks": formula_checks,
        "reflection_coefficient_door_checks": reflection_checks,
    }


def main():
    rows = [exact_profiles(length) for length in range(3, MAX_LENGTH + 1)]
    payload = {
        "scope": {
            "shape": "(2,L)|()",
            "selected_orbits": "all L inter-block orbits and no intra-block orbit",
            "lengths": [3, MAX_LENGTH],
            "arithmetic": "exact integers",
            "trajectory_closure": [
                "projective exit",
                "death",
                "exact repeated state",
                "complete shadow with no selected projective",
            ],
        },
        "rows": rows,
        "totals": {
            "core_occupancies": sum(row["core_occupancies"] for row in rows),
            "trajectories": sum(row["trajectories"] for row in rows),
            "formula_coefficient_door_checks": sum(
                row["formula_coefficient_door_checks"] for row in rows
            ),
            "reflection_coefficient_door_checks": sum(
                row["reflection_coefficient_door_checks"] for row in rows
            ),
        },
        "verdict": "EXACT PROFILE CLASSIFICATION AND FORMULA VERIFIED",
    }
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# All inter-block orbits on `(2,L)|()`",
        "",
        "The exact profile classification and closed door polynomial were",
        f"verified for every `3<=L<={MAX_LENGTH}`. There is no iteration cap.",
        "",
        "| L | occupancies | trajectories | statuses | max step | formula checks |",
        "|---:|---:|---:|---|---:|---:|",
    ]
    for row in rows:
        lines.append(
            f"| {row['length']} | {row['core_occupancies']} | "
            f"{row['trajectories']} | `{row['statuses']}` | "
            f"{row['maximum_certificate_step']} | "
            f"{row['formula_coefficient_door_checks']} |"
        )
    lines += [
        "",
        "Every closed polynomial is invariant under reversal of the long-chain",
        "door word. Together with the exact formula proved in the note, this",
        "gives Problem C for this family at every `L>=3`.",
    ]
    RESULT_OUT.write_text("\n".join(lines) + "\n")
    print(payload["verdict"])


if __name__ == "__main__":
    main()
