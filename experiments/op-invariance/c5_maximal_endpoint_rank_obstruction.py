"""Refute same-base and same-rank matching after maximal-endpoint reduction.

For four mandatory exact Horn controls, reduce each five-support's localized
curvature to the unique maximal good base of its induced feasible family.
Compare the resulting Q/S endpoint-charge distributions by base and by base
cardinality.  This is a mechanism discriminator, not a census extension.
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime
from fractions import Fraction
from itertools import combinations
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from c5_basis_fiber_obstruction import closed_family, parse_horn
from c5_support_kappa_multiset_obstruction import local_kappa
from subcat.nonsb_op_test import CASES, profiles


ROOT = Path(__file__).resolve().parents[2]
DATA_OUT = ROOT / "data/op-invariance/c5_maximal_endpoint_rank_obstruction.json"
RESULT_OUT = ROOT / "results/op-invariance/c5_maximal_endpoint_rank_obstruction.md"
CASES_TO_RUN = ("D4_hereditary", "comm_square", "loop_two_exits", "star_tail")
WEIGHT = {
    (4, 1): Fraction(1),
    (3, 1): Fraction(1, 2),
    (2, 1): Fraction(1, 6),
    (2, 2): Fraction(-1, 6),
    (1, 2): Fraction(-1, 6),
}


def fraction(value: Fraction) -> str:
    return str(value)


def endpoint_charges(
    feasible: set[int], n: int
) -> tuple[Counter[int], Counter[int]]:
    """Return charge by maximal base mask and by maximal-base cardinality."""
    by_base: Counter[int] = Counter()
    by_rank: Counter[int] = Counter()
    for vertices in combinations(range(n), 5):
        support = sum(1 << vertex for vertex in vertices)
        local = [base for base in feasible if not base & ~support]
        maximal = 0
        for base in local:
            maximal |= base
        assert maximal in feasible and not maximal & ~support
        assert all(not base & ~maximal for base in local)
        charge = local_kappa(feasible, support)
        by_base[maximal] += charge
        by_rank[maximal.bit_count()] += charge
    return by_base, by_rank


def raw_current_charges(
    feasible: set[int], n: int
) -> tuple[Counter[int], Counter[int]]:
    """Return the unreduced localized current by base mask and cardinality."""
    by_base: Counter[int] = Counter()
    by_rank: Counter[int] = Counter()
    for vertices in combinations(range(n), 5):
        support = sum(1 << vertex for vertex in vertices)
        for base in feasible:
            if base & ~support:
                continue
            degree = sum(
                1
                for vertex in vertices
                if not (base >> vertex & 1)
                and base | (1 << vertex) in feasible
            )
            charge = WEIGHT.get((base.bit_count(), degree), Fraction())
            by_base[base] += charge
            by_rank[base.bit_count()] += charge
    return by_base, by_rank


def analyze_side(n: int, feasible: set[int]) -> dict[str, Counter[int]]:
    endpoint_base, endpoint_rank = endpoint_charges(feasible, n)
    raw_base, raw_rank = raw_current_charges(feasible, n)
    return {
        "endpoint_base": endpoint_base,
        "endpoint_rank": endpoint_rank,
        "raw_base": raw_base,
        "raw_rank": raw_rank,
    }


def run_case(case: str) -> dict:
    with TemporaryDirectory(prefix=f"c5-max-endpoint-{case}-") as tmp:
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

        sides: dict[str, dict[str, Counter[int]]] = {}
        n = None
        for label, side in (("FAC", "Q"), ("SUB", "S")):
            horn = next(Path(tmp).glob(f"{case}_{label}_n*.horn"))
            side_n, rules, _ = parse_horn(horn)
            if n is None:
                n = side_n
            assert n == side_n
            full = (1 << n) - 1
            feasible = {full ^ kept for kept in closed_family(n, rules)}
            sides[side] = analyze_side(n, feasible)
    assert n is not None

    base_rows = []
    for base in sorted(
        set(sides["Q"]["endpoint_base"]) | set(sides["S"]["endpoint_base"])
    ):
        q_value = sides["Q"]["endpoint_base"][base]
        s_value = sides["S"]["endpoint_base"][base]
        if q_value == s_value:
            continue
        base_rows.append({
            "base_mask": base,
            "base_vertices": [vertex for vertex in range(n) if base >> vertex & 1],
            "base_size": base.bit_count(),
            "Q": fraction(q_value),
            "S": fraction(s_value),
            "delta_Q_minus_S": fraction(q_value - s_value),
        })

    rank_rows = []
    for rank in range(n + 1):
        q_value = sides["Q"]["endpoint_rank"][rank]
        s_value = sides["S"]["endpoint_rank"][rank]
        rank_rows.append({
            "maximal_base_size": rank,
            "Q": fraction(q_value),
            "S": fraction(s_value),
            "delta_Q_minus_S": fraction(q_value - s_value),
        })

    raw_base_rows = []
    for base in sorted(set(sides["Q"]["raw_base"]) | set(sides["S"]["raw_base"])):
        q_value = sides["Q"]["raw_base"][base]
        s_value = sides["S"]["raw_base"][base]
        if q_value == s_value:
            continue
        raw_base_rows.append({
            "base_mask": base,
            "base_vertices": [vertex for vertex in range(n) if base >> vertex & 1],
            "base_size": base.bit_count(),
            "Q": fraction(q_value),
            "S": fraction(s_value),
            "delta_Q_minus_S": fraction(q_value - s_value),
        })

    raw_rank_rows = []
    for rank in range(n + 1):
        q_value = sides["Q"]["raw_rank"][rank]
        s_value = sides["S"]["raw_rank"][rank]
        raw_rank_rows.append({
            "base_size": rank,
            "Q": fraction(q_value),
            "S": fraction(s_value),
            "delta_Q_minus_S": fraction(q_value - s_value),
        })

    total_q = sum(sides["Q"]["endpoint_rank"].values(), Fraction())
    total_s = sum(sides["S"]["endpoint_rank"].values(), Fraction())
    raw_total_q = sum(sides["Q"]["raw_rank"].values(), Fraction())
    raw_total_s = sum(sides["S"]["raw_rank"].values(), Fraction())
    assert total_q == total_s
    assert raw_total_q == total_q and raw_total_s == total_s
    return {
        "case": case,
        "n": n,
        "profile": q_profile,
        "total_Q": fraction(total_q),
        "total_S": fraction(total_s),
        "nonmatching_maximal_bases": len(base_rows),
        "maximal_base_differences": base_rows,
        "rank_distribution": rank_rows,
        "nonmatching_raw_bases": len(raw_base_rows),
        "raw_base_differences": raw_base_rows,
        "raw_rank_distribution": raw_rank_rows,
    }


def endpoint_rank_delta(row: dict, rank: int) -> str:
    return next(
        item["delta_Q_minus_S"]
        for item in row["rank_distribution"]
        if item["maximal_base_size"] == rank
    )


def raw_rank_delta(row: dict, rank: int) -> str:
    return next(
        item["delta_Q_minus_S"]
        for item in row["raw_rank_distribution"]
        if item["base_size"] == rank
    )


def assert_controls(rows: list[dict]) -> None:
    by_case = {row["case"]: row for row in rows}
    assert by_case["D4_hereditary"]["nonmatching_maximal_bases"] == 123
    assert endpoint_rank_delta(by_case["D4_hereditary"], 4) == "-3/2"
    assert endpoint_rank_delta(by_case["D4_hereditary"], 5) == "3/2"
    assert all(
        item["delta_Q_minus_S"] == "0"
        for item in by_case["comm_square"]["rank_distribution"]
    )
    assert endpoint_rank_delta(by_case["loop_two_exits"], 4) == "1/2"
    assert endpoint_rank_delta(by_case["loop_two_exits"], 5) == "-1/2"
    assert endpoint_rank_delta(by_case["star_tail"], 3) == "1/2"
    assert endpoint_rank_delta(by_case["star_tail"], 4) == "-9"
    assert endpoint_rank_delta(by_case["star_tail"], 5) == "17/2"
    assert raw_rank_delta(by_case["D4_hereditary"], 1) == "10"
    assert raw_rank_delta(by_case["D4_hereditary"], 2) == "-18"
    assert raw_rank_delta(by_case["D4_hereditary"], 3) == "6"
    assert raw_rank_delta(by_case["D4_hereditary"], 4) == "2"
    assert raw_rank_delta(by_case["loop_two_exits"], 1) == "11/2"
    assert raw_rank_delta(by_case["loop_two_exits"], 2) == "-19/2"
    assert raw_rank_delta(by_case["loop_two_exits"], 3) == "4"
    assert raw_rank_delta(by_case["star_tail"], 1) == "31/2"
    assert raw_rank_delta(by_case["star_tail"], 2) == "-51/2"
    assert raw_rank_delta(by_case["star_tail"], 4) == "10"


def render(payload: dict) -> str:
    lines = [
        "# Raw-current and maximal-endpoint rank obstruction at corank five",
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
        "traces and SUB uses joint kernels. For each five-support, the "
        "script records both its unreduced localized current and its total "
        "curvature placed at the unique maximal good base of the induced "
        "deleted-set antimatroid. This is a mechanism discriminator on "
        "existing controls, not a census extension.",
        "",
        "| case | n | total Q=S | unequal maximal bases | maximal-endpoint rank deltas | raw-current rank deltas |",
        "|---|---:|---:|---:|---|---|",
    ]
    for row in payload["cases"]:
        nonzero = [
            f"{item['maximal_base_size']}:{item['delta_Q_minus_S']}"
            for item in row["rank_distribution"]
            if item["delta_Q_minus_S"] != "0"
        ]
        raw_nonzero = [
            f"{item['base_size']}:{item['delta_Q_minus_S']}"
            for item in row["raw_rank_distribution"]
            if item["delta_Q_minus_S"] != "0"
        ]
        lines.append(
            f"| `{row['case']}` | {row['n']} | {row['total_Q']} | "
            f"{row['nonmatching_maximal_bases']} | "
            f"{', '.join(nonzero) if nonzero else 'none'} | "
            f"{', '.join(raw_nonzero) if raw_nonzero else 'none'} |"
        )
    lines.extend([
        "",
        "Within each of the last two columns, `r:d` means Q-minus-S charge "
        "`d` at the indicated base cardinality `r`. Hereditary `D4` already "
        "moves `3/2` of maximal-endpoint charge "
        "from rank four to rank five; `loop_two_exits` and `star_tail` give "
        "independent rank-mixing controls. Equal total curvature is retained "
        "in every case.",
        "",
        "The unreduced localized current also fails to match by base rank in "
        "the same three controls. Thus merely avoiding maximal-endpoint "
        "reduction does not permit a same-rank cross-support matching. The "
        "global claimant complex must retain rank-changing Hasse/contact "
        "incidence together with the support-labelled bridges.",
    ])
    return "\n".join(lines) + "\n"


def main() -> None:
    rows = [run_case(case) for case in CASES_TO_RUN]
    assert_controls(rows)
    payload = {
        "name": "c5_maximal_endpoint_rank_obstruction",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": (
            "uv run python "
            "experiments/op-invariance/c5_maximal_endpoint_rank_obstruction.py"
        ),
        "scope": list(CASES_TO_RUN),
        "conventions": (
            "right modules over GF(2); exact FAC/SUB Horn closure; localized "
            "five-support curvature reduced to the unique maximal good base"
        ),
        "cases": rows,
    }
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULT_OUT.write_text(render(payload), encoding="utf-8")
    print(json.dumps({
        "cases": len(rows),
        "rank_deltas": {
            row["case"]: {
                "maximal_endpoint": {
                    str(item["maximal_base_size"]): item["delta_Q_minus_S"]
                    for item in row["rank_distribution"]
                    if item["delta_Q_minus_S"] != "0"
                },
                "raw_current": {
                    str(item["base_size"]): item["delta_Q_minus_S"]
                    for item in row["raw_rank_distribution"]
                    if item["delta_Q_minus_S"] != "0"
                },
            }
            for row in rows
        },
        "peak_rss_expected": "< 1 GiB on the recorded controls",
        "data": str(DATA_OUT.relative_to(ROOT)),
        "result": str(RESULT_OUT.relative_to(ROOT)),
    }, indent=2))


if __name__ == "__main__":
    main()
