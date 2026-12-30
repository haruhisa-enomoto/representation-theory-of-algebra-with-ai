"""Mandatory-control obstruction to supportwise corank-five matching.

For four existing exact Horn controls, compute the localized curvature of
every five-support and the isomorphism type of its induced feasible family.
This is a mechanism discriminator, not a new census.
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime
from fractions import Fraction
from itertools import combinations, permutations
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from c5_basis_fiber_obstruction import closed_family, parse_horn
from subcat.nonsb_op_test import CASES, profiles


ROOT = Path(__file__).resolve().parents[2]
DATA_OUT = ROOT / "data/op-invariance/c5_support_kappa_multiset_obstruction.json"
RESULT_OUT = ROOT / "results/op-invariance/c5_support_kappa_multiset_obstruction.md"
CASES_TO_RUN = ("D4_hereditary", "comm_square", "loop_two_exits", "star_tail")
PERMS = tuple(permutations(range(5)))


def local_kappa(feasible: set[int], support: int) -> Fraction:
    counts: Counter[tuple[int, int]] = Counter()
    for base in feasible:
        if base & ~support:
            continue
        degree = sum(
            1
            for x in range(support.bit_length())
            if support >> x & 1
            and not (base >> x & 1)
            and base | (1 << x) in feasible
        )
        counts[base.bit_count(), degree] += 1
    return (
        counts[4, 1]
        + Fraction(counts[3, 1], 2)
        + Fraction(counts[2, 1], 6)
        - Fraction(counts[2, 2], 6)
        - Fraction(counts[1, 2], 6)
    )


def local_family_signature(feasible: set[int], vertices: tuple[int, ...]) -> int:
    support = sum(1 << x for x in vertices)
    local_sets = []
    for base in feasible:
        if base & ~support:
            continue
        local_sets.append(
            sum((base >> vertex & 1) << i for i, vertex in enumerate(vertices))
        )

    best = None
    for perm in PERMS:
        signature = 0
        for local in local_sets:
            image = sum((local >> i & 1) << perm[i] for i in range(5))
            signature |= 1 << image
        if best is None or signature < best:
            best = signature
    assert best is not None
    return best


def signature_stats(signature: int) -> tuple[list[int], Fraction]:
    feasible = {mask for mask in range(32) if signature >> mask & 1}
    f_vector = [sum(mask.bit_count() == e for mask in feasible) for e in range(6)]
    return f_vector, local_kappa(feasible, 31)


def fraction_key(value: Fraction) -> str:
    return str(value)


def analyze_side(n: int, feasible: set[int]) -> tuple[Counter[Fraction], Counter[int]]:
    values: Counter[Fraction] = Counter()
    types: Counter[int] = Counter()
    for vertices in combinations(range(n), 5):
        support = sum(1 << x for x in vertices)
        values[local_kappa(feasible, support)] += 1
        types[local_family_signature(feasible, vertices)] += 1
    return values, types


def run_case(case: str) -> dict:
    with TemporaryDirectory(prefix=f"c5-support-kappa-{case}-") as tmp:
        prefix = Path(tmp) / case
        old_prefix = os.environ.get("OP_PROFILE_DUMP_PREFIX")
        os.environ["OP_PROFILE_DUMP_PREFIX"] = str(prefix)
        try:
            q_profile, s_profile, error = profiles(CASES[case], want_sub=True)
        finally:
            if old_prefix is None:
                os.environ.pop("OP_PROFILE_DUMP_PREFIX", None)
            else:
                os.environ["OP_PROFILE_DUMP_PREFIX"] = old_prefix
        assert error is None, error
        assert q_profile == s_profile

        side_values: dict[str, Counter[Fraction]] = {}
        side_types: dict[str, Counter[int]] = {}
        n = None
        for label, side in (("FAC", "Q"), ("SUB", "S")):
            horn = next(Path(tmp).glob(f"{case}_{label}_n*.horn"))
            side_n, rules, _ = parse_horn(horn)
            if n is None:
                n = side_n
            assert n == side_n
            full = (1 << n) - 1
            feasible = {full ^ kept for kept in closed_family(n, rules)}
            side_values[side], side_types[side] = analyze_side(n, feasible)
    assert n is not None

    value_keys = sorted(set(side_values["Q"]) | set(side_values["S"]))
    value_rows = [
        {
            "kappa": fraction_key(value),
            "Q": side_values["Q"][value],
            "S": side_values["S"][value],
            "delta_Q_minus_S": side_values["Q"][value] - side_values["S"][value],
        }
        for value in value_keys
    ]
    type_keys = set(side_types["Q"]) | set(side_types["S"])
    type_rows = []
    for signature in type_keys:
        q_count = side_types["Q"][signature]
        s_count = side_types["S"][signature]
        if q_count == s_count:
            continue
        f_vector, value = signature_stats(signature)
        type_rows.append({
            "canonical_signature": hex(signature),
            "f_vector": f_vector,
            "kappa": fraction_key(value),
            "Q": q_count,
            "S": s_count,
            "delta_Q_minus_S": q_count - s_count,
        })
    type_rows.sort(
        key=lambda row: (-abs(row["delta_Q_minus_S"]), row["canonical_signature"])
    )

    totals = {
        side: sum(value * count for value, count in side_values[side].items())
        for side in ("Q", "S")
    }
    assert totals["Q"] == totals["S"]
    return {
        "case": case,
        "n": n,
        "profile": q_profile,
        "weighted_total_Q": fraction_key(totals["Q"]),
        "weighted_total_S": fraction_key(totals["S"]),
        "distinct_kappa_values_Q": len(side_values["Q"]),
        "distinct_kappa_values_S": len(side_values["S"]),
        "nonzero_kappa_multiset_differences": [
            row for row in value_rows if row["delta_Q_minus_S"]
        ],
        "induced_family_types_Q": len(side_types["Q"]),
        "induced_family_types_S": len(side_types["S"]),
        "nonzero_induced_family_type_differences": type_rows,
    }


def assert_controls(rows: list[dict]) -> None:
    by_case = {row["case"]: row for row in rows}

    def value_delta(case: str, value: str) -> int:
        return next(
            row["delta_Q_minus_S"]
            for row in by_case[case]["nonzero_kappa_multiset_differences"]
            if row["kappa"] == value
        )

    def type_delta(case: str, signature: str) -> int:
        return next(
            row["delta_Q_minus_S"]
            for row in by_case[case]["nonzero_induced_family_type_differences"]
            if row["canonical_signature"] == signature
        )

    assert by_case["D4_hereditary"]["weighted_total_Q"] == "196"
    assert value_delta("D4_hereditary", "2/3") == 9
    assert value_delta("D4_hereditary", "5/6") == -21
    assert type_delta("D4_hereditary", "0x8b") == -60
    assert type_delta("D4_hereditary", "0xaf") == 60
    assert not by_case["comm_square"]["nonzero_kappa_multiset_differences"]
    assert not by_case["comm_square"]["nonzero_induced_family_type_differences"]
    assert value_delta("loop_two_exits", "2/3") == 9
    assert value_delta("star_tail", "5/6") == -30


def render(payload: dict) -> str:
    lines = [
        "# Five-support curvature multiset obstruction",
        "",
        f"Date: `{payload['date']}`",
        "",
        "Command:",
        "",
        "```text",
        payload["command"],
        "```",
        "",
        "Conventions: right modules over `GF(2)`; FAC uses joint direct-sum "
        "traces and SUB uses joint kernels.  For each existing control, the "
        "script regenerates both exact Horn systems and evaluates every "
        "five-support.  This is a mechanism discriminator, not a census "
        "extension.",
        "",
        "| case | n | total Q=S | nonmatching kappa values | nonmatching induced-family types |",
        "|---|---:|---:|---:|---:|",
    ]
    for row in payload["cases"]:
        lines.append(
            f"| `{row['case']}` | {row['n']} | {row['weighted_total_Q']} | "
            f"{len(row['nonzero_kappa_multiset_differences'])} | "
            f"{len(row['nonzero_induced_family_type_differences'])} |"
        )

    d4 = next(row for row in payload["cases"] if row["case"] == "D4_hereditary")
    lines.extend([
        "",
        "The hereditary `D4` control already refutes supportwise scalar "
        "matching.  Its total curvature is `196` on both sides, but the "
        "nonzero value-count differences include:",
        "",
        "| local kappa | Q count | S count | Q-S |",
        "|---:|---:|---:|---:|",
    ])
    for row in d4["nonzero_kappa_multiset_differences"]:
        lines.append(
            f"| {row['kappa']} | {row['Q']} | {row['S']} | "
            f"{row['delta_Q_minus_S']} |"
        )
    lines.extend([
        "",
        "The multiset of induced five-ground antimatroids is finer still and "
        "also differs.  The largest `D4` mismatch exchanges the unique "
        "three-step feasible chain (canonical signature `0x8b`) against the "
        "branched root family `0xaf`; both have local curvature `1/6`, with "
        "differences `-60` and `+60`.  Thus even preserving the scalar seat "
        "does not preserve the local feasible-family type.",
        "",
        "Consequently neither a bijection of local curvature values nor a "
        "bijection of unmarked induced feasible families can prove corank "
        "five.  The equal totals require decorated occurrence-component "
        "transport (root, contact, and return provenance).  The commutative "
        "square happens to match and is not representative.",
    ])
    return "\n".join(lines) + "\n"


def main() -> None:
    rows = [run_case(case) for case in CASES_TO_RUN]
    assert_controls(rows)
    payload = {
        "name": "c5_support_kappa_multiset_obstruction",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": (
            "uv run python "
            "experiments/op-invariance/c5_support_kappa_multiset_obstruction.py"
        ),
        "scope": list(CASES_TO_RUN),
        "conventions": (
            "right modules over GF(2); exact FAC/SUB Horn closure; induced "
            "deleted antimatroid on each five-support"
        ),
        "cases": rows,
    }
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULT_OUT.write_text(render(payload), encoding="utf-8")
    print(json.dumps({
        "cases": len(rows),
        "weighted_totals": {
            row["case"]: row["weighted_total_Q"] for row in rows
        },
        "value_mismatches": {
            row["case"]: len(row["nonzero_kappa_multiset_differences"])
            for row in rows
        },
        "type_mismatches": {
            row["case"]: len(row["nonzero_induced_family_type_differences"])
            for row in rows
        },
        "data": str(DATA_OUT.relative_to(ROOT)),
        "result": str(RESULT_OUT.relative_to(ROOT)),
    }, indent=2))


if __name__ == "__main__":
    main()
