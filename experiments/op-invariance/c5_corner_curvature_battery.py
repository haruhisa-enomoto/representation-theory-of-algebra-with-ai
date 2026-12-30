"""First-contact battery for the corank-five corner-curvature formula.

Only four existing mandatory/control algebras are used.  For each, regenerate
the exact FAC/SUB Horn closures, evaluate the six spectator-subtracted corner
moments, and split them into death-persistence and genuine activation parts.
"""
from __future__ import annotations

from datetime import datetime
from fractions import Fraction
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from subcat.nonsb_op_test import CASES, profiles

from c5_basis_fiber_obstruction import closed_family, parse_horn, side_data


ROOT = Path(__file__).resolve().parents[2]
DATA_OUT = ROOT / "data/op-invariance/c5_corner_curvature_battery.json"
RESULT_OUT = ROOT / "results/op-invariance/c5_corner_curvature_battery.md"
CASES_TO_RUN = ("D4_hereditary", "comm_square", "loop_two_exits", "star_tail")
CORNER_KEYS = ("E_4_0", "E_3_1", "E_2_2", "E_1_3", "E_1_2", "E_2_1")


def weighted(delta: dict[str, int], n: int) -> Fraction:
    return (
        Fraction(delta["E_4_0"])
        + Fraction(delta["E_3_1"], 2)
        + Fraction(delta["E_2_2"], 3)
        + Fraction(delta["E_1_3"], 4)
        - Fraction(n - 4, 12) * (delta["E_1_2"] + delta["E_2_1"])
    )


def run_case(case: str) -> dict:
    with TemporaryDirectory(prefix=f"c5-corner-{case}-") as tmp:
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

        sides = {}
        n = None
        for label, side in (("FAC", "Q"), ("SUB", "S")):
            horn = next(Path(tmp).glob(f"{case}_{label}_n*.horn"))
            side_n, rules, certificate = parse_horn(horn)
            if n is None:
                n = side_n
            assert n == side_n
            sides[side] = side_data(n, closed_family(n, rules), certificate)
    assert n is not None

    component_deltas = {}
    component_weighted = {}
    for component in ("incoming", "activation", "total"):
        delta = {
            key: sides["Q"]["five_diagonal_corner_terms"][key][component]
            - sides["S"]["five_diagonal_corner_terms"][key][component]
            for key in CORNER_KEYS
        }
        component_deltas[component] = delta
        component_weighted[component] = str(weighted(delta, n))

    q_basis = sides["Q"]["basis_size_distribution_on_five_subsets"]
    s_basis = sides["S"]["basis_size_distribution_on_five_subsets"]
    g5_difference = q_basis[5] - s_basis[5]
    assert weighted(component_deltas["total"], n) == g5_difference
    assert (
        weighted(component_deltas["incoming"], n)
        + weighted(component_deltas["activation"], n)
        == g5_difference
    )
    return {
        "case": case,
        "n": n,
        "profile": q_profile,
        "g5_difference_Q_minus_S": g5_difference,
        "component_corner_deltas_Q_minus_S": component_deltas,
        "component_weighted_Q_minus_S": component_weighted,
    }


def render(payload: dict) -> str:
    lines = [
        "# Corank-five corner-curvature first-contact battery",
        "",
        f"Date: `{payload['date']}`",
        "",
        "Command:",
        "",
        "```text",
        payload["command"],
        "```",
        "",
        "Conventions: right modules over `GF(2)`; FAC is computed by joint "
        "direct-sum traces and SUB by the joint-kernel criterion.  These are "
        "four existing mandatory/control algebras, not a census extension.",
        "",
        "For `X[e,k] = sum_D a(D) binom(b(D),k)`, the tested curvature is",
        "",
        "```text",
        "X[4,0] + X[3,1]/2 + X[2,2]/3 + X[1,3]/4",
        "  - (n-4)(X[1,2]+X[2,1])/12.",
        "```",
        "",
        "`incoming` is the death-persistence part `I`; `activation` is the "
        "genuine repair part `J`.",
        "",
        "| case | n | persistence defect | activation defect | total | g5 Q-S |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for row in payload["cases"]:
        w = row["component_weighted_Q_minus_S"]
        lines.append(
            f"| `{row['case']}` | {row['n']} | {w['incoming']} | "
            f"{w['activation']} | {w['total']} | "
            f"{row['g5_difference_Q_minus_S']} |"
        )
    lines.extend([
        "",
        "The formula agrees with the exact fifth coefficient in every case.  "
        "More importantly, persistence and activation are separately nonzero "
        "on all three asymmetric controls and cancel only after being combined. "
        "Thus separate Q/S invariance of either sector is refuted.",
    ])
    return "\n".join(lines) + "\n"


def main() -> None:
    rows = [run_case(case) for case in CASES_TO_RUN]
    expected = {
        "D4_hereditary": ("10", "-10", "0"),
        "comm_square": ("0", "0", "0"),
        "loop_two_exits": ("6", "-6", "0"),
        "star_tail": ("17", "-17", "0"),
    }
    for row in rows:
        weights = row["component_weighted_Q_minus_S"]
        assert (
            weights["incoming"], weights["activation"], weights["total"]
        ) == expected[row["case"]]

    payload = {
        "name": "c5_corner_curvature_battery",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": "uv run python experiments/op-invariance/c5_corner_curvature_battery.py",
        "scope": list(CASES_TO_RUN),
        "conventions": (
            "right modules over GF(2); exact QPA FAC/SUB Horn closures; "
            "deleted antimatroid corner moments"
        ),
        "cases": rows,
    }
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULT_OUT.write_text(render(payload), encoding="utf-8")
    print(json.dumps({
        "cases": len(rows),
        "weighted": {
            row["case"]: row["component_weighted_Q_minus_S"] for row in rows
        },
        "data": str(DATA_OUT.relative_to(ROOT)),
        "result": str(RESULT_OUT.relative_to(ROOT)),
    }, indent=2))


if __name__ == "__main__":
    main()
