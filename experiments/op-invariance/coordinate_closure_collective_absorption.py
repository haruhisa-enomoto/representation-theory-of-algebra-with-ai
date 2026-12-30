"""Test collective absorption and singleton induction for coordinate closures.

For a coordinate state R in Omega=ind B-Inj B, put

    c(R) = Fac(Inj B union R) intersect Omega,
    d(R) = tau(Sub(Proj B union tau^-R) minus Proj B).

Closure commutation is equivalent to the two cross-absorption laws

    c(R)=R  =>  c(d(R))=d(R),
    d(R)=R  =>  d(c(R))=c(R).

This script checks those laws on every faithful fixed state in the shared
23-algebra GF(2) oracle battery and the reversed lollipop control.  It also
tests the stronger coordinate-by-coordinate induction obtained by adding one
member of d(R)-R or c(R)-R at a time.  The latter is false: collective direct
sums/joint kernels are essential even in the lollipop.

Run from the repository root:

    uv run python experiments/op-invariance/coordinate_closure_collective_absorption.py
"""
from __future__ import annotations

from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import sys
import time


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.faithful_closure import TraceRejectClosureMachine  # noqa: E402
from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle  # noqa: E402
from subcat.nonsb_op_test import iter_bits  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


OUTPUT_JSON = ROOT / "data/op-invariance/coordinate_closure_collective_absorption.json"
OUTPUT_MD = ROOT / "results/op-invariance/coordinate_closure_collective_absorption.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/coordinate_closure_collective_absorption.py"
)
CONVENTIONS = (
    "right modules over GF(2); zero-based module masks; quotient closure uses "
    "traces from direct sums and submodule closure uses joint-kernel rejects; "
    "Omega=ind B-Inj B; c(R)=Fac(Inj B union R) intersect Omega; "
    "d(R)=tau(Sub(Proj B union tau^-R) minus Proj B)"
)
REVERSED_LOLLIPOP = {
    "vertices": ["1", "2"],
    "arrows": [("a", "2", "1"), ("x", "2", "2")],
    "mono": [["x", "a"], ["x", "x", "x"]],
    "bi": [],
}
CASES = dict(FL1_CASES)
CASES["lollipop_r3_op"] = REVERSED_LOLLIPOP
CASE_ORDER = list(CASES)
SOURCE_PATHS = (
    ROOT / "lib/python/subcat/faithful_closure.py",
    ROOT / "lib/python/subcat/faithful_oracle.py",
)


def mask(vertices) -> int:
    return sum(1 << vertex for vertex in vertices)


def members(value: int) -> list[int]:
    return list(iter_bits(value))


def translated_mask(value: int, translation: dict[int, int]) -> int:
    source = members(value)
    missing = [vertex for vertex in source if vertex not in translation]
    if missing:
        raise AssertionError(("translation undefined", missing))
    return mask(translation[vertex] for vertex in source)


def describe_mask(value: int) -> dict:
    return {"mask": value, "members": members(value), "size": value.bit_count()}


def q_singleton_certificate(
    closed: int,
    added: int,
    collective_coordinate: int,
    singleton_hull: int,
) -> dict:
    return {
        "starting_Q_wall": describe_mask(closed),
        "added_coordinate_module": added,
        "collective_d_coordinate": describe_mask(collective_coordinate),
        "singleton_wall": describe_mask(closed | (1 << added)),
        "singleton_Q_hull": describe_mask(singleton_hull),
        "extra_forced_coordinate_modules": members(
            singleton_hull & ~(closed | (1 << added))
        ),
    }


def s_singleton_certificate(
    closed: int,
    added_coordinate: int,
    added_s_module: int,
    collective_coordinate: int,
    singleton_hull: int,
) -> dict:
    return {
        "starting_S_wall": describe_mask(closed),
        "added_coordinate_module": added_coordinate,
        "added_S_wall_module": added_s_module,
        "collective_c_coordinate": describe_mask(collective_coordinate),
        "singleton_wall": describe_mask(closed | (1 << added_s_module)),
        "singleton_S_hull": describe_mask(singleton_hull),
        "extra_forced_S_wall_modules": members(
            singleton_hull & ~(closed | (1 << added_s_module))
        ),
    }


def analyze_case(name: str, config: dict) -> dict:
    started = time.perf_counter()
    status, output = run_gap_program(oracle_program(config), 700)
    if status != "ok":
        raise RuntimeError((name, status, output[-5000:]))
    parsed = parse_oracle(output)
    machine = TraceRejectClosureMachine(parsed)
    n = machine.n
    inj_mask = mask(parsed["injectives"])
    proj_mask = mask(parsed["projectives"])
    tau = parsed["tau"]
    tau_minus = parsed["tau_minus"]

    q_bottom = machine.quotient_close(inj_mask)
    s_bottom = machine.submodule_close(proj_mask)
    q_fixed = machine.closed_stratum(machine.quotient_close, q_bottom)
    s_fixed = machine.closed_stratum(machine.submodule_close, s_bottom)

    q_absorption_failures = []
    q_singleton_checks = 0
    q_singleton_failures = 0
    first_q_singleton_failure = None
    for q_wall in q_fixed:
        coordinate = q_wall & ~inj_mask
        p_seed = proj_mask | translated_mask(coordinate, tau_minus)
        p_hull = machine.submodule_close(p_seed)
        d_coordinate = translated_mask(p_hull & ~proj_mask, tau)
        cross_wall = inj_mask | d_coordinate
        cross_hull = machine.quotient_close(cross_wall)
        if cross_hull != cross_wall:
            q_absorption_failures.append(
                {
                    "starting_Q_wall": describe_mask(q_wall),
                    "d_coordinate": describe_mask(d_coordinate),
                    "cross_wall": describe_mask(cross_wall),
                    "cross_Q_hull": describe_mask(cross_hull),
                }
            )
        for added in members(d_coordinate & ~coordinate):
            q_singleton_checks += 1
            singleton_wall = q_wall | (1 << added)
            singleton_hull = machine.quotient_close(singleton_wall)
            if singleton_hull != singleton_wall:
                q_singleton_failures += 1
                if first_q_singleton_failure is None:
                    first_q_singleton_failure = q_singleton_certificate(
                        q_wall, added, d_coordinate, singleton_hull
                    )

    s_absorption_failures = []
    s_singleton_checks = 0
    s_singleton_failures = 0
    first_s_singleton_failure = None
    for s_wall in s_fixed:
        coordinate = translated_mask(s_wall & ~proj_mask, tau)
        i_seed = inj_mask | coordinate
        i_hull = machine.quotient_close(i_seed)
        c_coordinate = i_hull & ~inj_mask
        cross_wall = proj_mask | translated_mask(c_coordinate, tau_minus)
        cross_hull = machine.submodule_close(cross_wall)
        if cross_hull != cross_wall:
            s_absorption_failures.append(
                {
                    "starting_S_wall": describe_mask(s_wall),
                    "c_coordinate": describe_mask(c_coordinate),
                    "cross_wall": describe_mask(cross_wall),
                    "cross_S_hull": describe_mask(cross_hull),
                }
            )
        for added_coordinate in members(c_coordinate & ~coordinate):
            s_singleton_checks += 1
            added_s_module = tau_minus[added_coordinate]
            singleton_wall = s_wall | (1 << added_s_module)
            singleton_hull = machine.submodule_close(singleton_wall)
            if singleton_hull != singleton_wall:
                s_singleton_failures += 1
                if first_s_singleton_failure is None:
                    first_s_singleton_failure = s_singleton_certificate(
                        s_wall,
                        added_coordinate,
                        added_s_module,
                        c_coordinate,
                        singleton_hull,
                    )

    if q_absorption_failures or s_absorption_failures:
        raise AssertionError((name, q_absorption_failures[:1], s_absorption_failures[:1]))

    row = {
        "case": name,
        "module_count": n,
        "injectives": parsed["injectives"],
        "projectives": parsed["projectives"],
        "tau": {str(key): value for key, value in sorted(tau.items())},
        "tau_minus": {str(key): value for key, value in sorted(tau_minus.items())},
        "Q_faithful_fixed_count": len(q_fixed),
        "S_faithful_fixed_count": len(s_fixed),
        "Q_cross_absorption_checks": len(q_fixed),
        "S_cross_absorption_checks": len(s_fixed),
        "Q_cross_absorption_failure_count": len(q_absorption_failures),
        "S_cross_absorption_failure_count": len(s_absorption_failures),
        "Q_singleton_addition_checks": q_singleton_checks,
        "S_singleton_addition_checks": s_singleton_checks,
        "Q_singleton_addition_failure_count": q_singleton_failures,
        "S_singleton_addition_failure_count": s_singleton_failures,
        "first_Q_singleton_failure": first_q_singleton_failure,
        "first_S_singleton_failure": first_s_singleton_failure,
        "seconds": round(time.perf_counter() - started, 3),
    }
    print(
        f"{name}: fixed {len(q_fixed)}/{len(s_fixed)}, "
        f"absorption 0/0, singleton failures "
        f"{q_singleton_failures}/{s_singleton_failures}",
        flush=True,
    )
    return row


def markdown(payload: dict) -> str:
    rows = []
    for row in payload["cases"]:
        rows.append(
            f"| `{row['case']}` | {row['module_count']} | "
            f"{row['Q_faithful_fixed_count']}/{row['S_faithful_fixed_count']} | "
            f"{row['Q_cross_absorption_failure_count']}/"
            f"{row['S_cross_absorption_failure_count']} | "
            f"{row['Q_singleton_addition_failure_count']}/"
            f"{row['Q_singleton_addition_checks']} | "
            f"{row['S_singleton_addition_failure_count']}/"
            f"{row['S_singleton_addition_checks']} |"
        )
    lollipop = next(row for row in payload["cases"] if row["case"] == "lollipop_r3")
    witness = lollipop["first_Q_singleton_failure"]
    return "\n".join(
        [
            "# Collective coordinate-closure absorption discriminator",
            "",
            f"Date: {payload['date']}",
            f"Command: `{payload['command']}`",
            f"Conventions: {payload['conventions']}.",
            "Scope: the shared 23-algebra representation-finite GF(2) oracle "
            "battery plus the reversed lollipop; this is a fixed mechanism "
            "battery, not a census or a universal proof.",
            "",
            "## Outcome",
            "",
            "Every tested faithful `c`-fixed state satisfies `c(d(R))=d(R)`, "
            "and every tested faithful `d`-fixed state satisfies "
            "`d(c(R))=c(R)`. Thus `cd=dc` survives all "
            f"`{payload['summary']['total_Q_cross_absorption_checks'] + payload['summary']['total_S_cross_absorption_checks']}` "
            "fixed-state checks across all 24 configurations.",
            "",
            "The stronger singleton induction fails sharply. It is generally "
            "false that each individual member newly supplied by the opposite "
            "closure may be adjoined while retaining the original fixed-point "
            "property. The opposite closure must add its whole collective "
            "direct-sum/joint-kernel package.",
            "",
            "For the forward lollipop, the first Q-side witness is:",
            "",
            "```text",
            f"starting Q wall: {witness['starting_Q_wall']['mask']} "
            f"= {witness['starting_Q_wall']['members']}",
            f"collective d-coordinate: {witness['collective_d_coordinate']['mask']} "
            f"= {witness['collective_d_coordinate']['members']}",
            f"adjoin only coordinate {witness['added_coordinate_module']}",
            f"singleton Q hull: {witness['singleton_Q_hull']['mask']} "
            f"= {witness['singleton_Q_hull']['members']}",
            "```",
            "",
            "So a proof of universal cross absorption cannot induct on an "
            "arbitrary ordering of new coordinates. It needs a simultaneous "
            "matrix lemma, a block filtration whose entire layer is added at "
            "once, or an equivalent categorical saturation mechanism. This "
            "does not weaken the closure reformulation: it identifies the "
            "precise extra structure that the reformulation must expose.",
            "",
            "## Exact checks",
            "",
            "| case | n | faithful fixed Q/S | absorption failures Q/S | "
            "singleton failures/checks Q | singleton failures/checks S |",
            "|---|---:|---:|---:|---:|---:|",
            *rows,
            "",
            "## Source integrity",
            "",
            *[
                f"- `{path}`: `{digest}`"
                for path, digest in payload["source_artifacts"].items()
            ],
            "",
        ]
    )


def main() -> None:
    rows = [analyze_case(name, CASES[name]) for name in CASE_ORDER]
    lollipop = next(row for row in rows if row["case"] == "lollipop_r3")
    witness = lollipop["first_Q_singleton_failure"]
    assert witness is not None
    assert witness["starting_Q_wall"]["mask"] == 60
    assert witness["collective_d_coordinate"]["mask"] == 113
    assert witness["added_coordinate_module"] == 0
    assert witness["singleton_Q_hull"]["mask"] == 125

    summary = {
        "configuration_count": len(rows),
        "total_Q_cross_absorption_checks": sum(
            row["Q_cross_absorption_checks"] for row in rows
        ),
        "total_S_cross_absorption_checks": sum(
            row["S_cross_absorption_checks"] for row in rows
        ),
        "total_Q_cross_absorption_failures": sum(
            row["Q_cross_absorption_failure_count"] for row in rows
        ),
        "total_S_cross_absorption_failures": sum(
            row["S_cross_absorption_failure_count"] for row in rows
        ),
        "total_Q_singleton_addition_checks": sum(
            row["Q_singleton_addition_checks"] for row in rows
        ),
        "total_S_singleton_addition_checks": sum(
            row["S_singleton_addition_checks"] for row in rows
        ),
        "total_Q_singleton_addition_failures": sum(
            row["Q_singleton_addition_failure_count"] for row in rows
        ),
        "total_S_singleton_addition_failures": sum(
            row["S_singleton_addition_failure_count"] for row in rows
        ),
        "cases_with_Q_singleton_failure": [
            row["case"]
            for row in rows
            if row["Q_singleton_addition_failure_count"]
        ],
        "cases_with_S_singleton_failure": [
            row["case"]
            for row in rows
            if row["S_singleton_addition_failure_count"]
        ],
    }
    assert summary["configuration_count"] == 24
    assert summary["total_Q_cross_absorption_failures"] == 0
    assert summary["total_S_cross_absorption_failures"] == 0
    assert summary["total_Q_singleton_addition_failures"] > 0
    assert summary["total_S_singleton_addition_failures"] > 0

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "name": "coordinate closure collective absorption discriminator",
        "date": now,
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "all faithful fixed states in the shared 23-algebra GF(2) oracle "
            "battery and the reversed lollipop; targeted mechanism battery, "
            "not a census or universal proof"
        ),
        "source_artifacts": {
            str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest()
            for path in SOURCE_PATHS
        },
        "summary": summary,
        "checks": {
            "collective_cross_absorption_holds_in_fixed_scope": True,
            "coordinate_closures_commute_in_fixed_scope": True,
            "singleton_coordinate_induction_refuted_in_fixed_scope": True,
            "forward_lollipop_witness_reproduced": True,
        },
        "cases": rows,
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    OUTPUT_MD.write_text(markdown(payload).rstrip() + "\n")
    print(json.dumps({"date": now, "summary": summary}, indent=2))


if __name__ == "__main__":
    main()
