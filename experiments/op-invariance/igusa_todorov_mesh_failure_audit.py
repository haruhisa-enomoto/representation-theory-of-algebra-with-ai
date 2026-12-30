"""Audit synthetic mesh-pivot failures against Igusa--Todorov A/B/C.

This is a mechanism discriminator, not a search by the number of
indecomposables.  The input is the failure list produced by
``mesh_pivot_reciprocity_sweep.py``.  For each unit-valued translation-quiver
specimen we compute the radical-depth Euler matrices

    X_0 = I,
    X_i = X_{i-1} D - X_{i-2} C,

where ``D[z,y]`` is the number of arrows ``z -> y`` and ``C[tau(y),y]=1``.
We then test conditions A, B, and the weak form of C from Igusa--Todorov,
Main Theorem 2.1.  Condition D is not asserted for the synthetic specimens;
it is unnecessary once B or C already fails.

Run at repository root:

    uv run python experiments/op-invariance/igusa_todorov_mesh_failure_audit.py
"""

from __future__ import annotations

from collections import Counter
from datetime import datetime
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "data/op-invariance/mesh_pivot_reciprocity_sweep.json"
OUT_JSON = ROOT / "data/op-invariance/igusa_todorov_mesh_failure_audit.json"
OUT_MD = ROOT / "results/op-invariance/igusa_todorov_mesh_failure_audit.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/igusa_todorov_mesh_failure_audit.py"
)
SOURCE = (
    "K. Igusa and G. Todorov, A numerical characterization of finite "
    "Auslander-Reiten quivers, Main Theorem 2.1 and Definition 1.14; "
    "references/derived/text/"
    "igusa-todorov-numerical-characterization-finite-ar-quivers.txt, "
    "lines 229-404 and 647-789"
)


def matmul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    n = len(a)
    return [
        [sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)]
        for i in range(n)
    ]


def matsub(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    return [[x - y for x, y in zip(arow, brow)] for arow, brow in zip(a, b)]


def is_zero(a: list[list[int]]) -> bool:
    return all(value == 0 for row in a for value in row)


def euler_matrices(tq: dict) -> list[list[list[int]]]:
    n = tq["n"]
    arrows = [[0] * n for _ in range(n)]
    for source, target in tq["arrows"]:
        arrows[source][target] += 1

    tau = {int(target): source for target, source in tq["tau"].items()}
    translate = [[0] * n for _ in range(n)]
    for target, source in tau.items():
        translate[source][target] = 1

    zero = [[0] * n for _ in range(n)]
    identity = [[int(i == j) for j in range(n)] for i in range(n)]
    matrices = [identity]
    previous_two = zero
    previous = identity
    for _depth in range(1, 4 * n + 1):
        current = matsub(
            matmul(previous, arrows), matmul(previous_two, translate)
        )
        matrices.append(current)
        previous_two, previous = previous, current
        if is_zero(previous_two) and is_zero(previous):
            break
    return matrices


def condition_c_weak(tq: dict, matrices: list[list[list[int]]]) -> tuple[bool, dict]:
    n = tq["n"]
    tau = {int(target): source for target, source in tq["tau"].items()}
    injectives = [vertex for vertex in range(n) if vertex not in set(tau.values())]
    certificates: dict[str, list[list[int]]] = {}

    for q in injectives:
        candidates: list[list[int]] = []
        for source in range(n):
            vanishes_at_other_injectives = all(
                matrices[depth][source][other] == 0
                for other in injectives
                if other != q
                for depth in range(len(matrices))
            )
            q_depths = [
                depth
                for depth in range(len(matrices))
                if matrices[depth][source][q] != 0
            ]
            if not vanishes_at_other_injectives or len(q_depths) != 1:
                continue
            j = q_depths[0]
            if j <= 0:
                continue

            separates = True
            for other_source in range(n):
                if other_source == source:
                    continue
                other_injectives_vanish = all(
                    matrices[depth][other_source][other] == 0
                    for other in injectives
                    if other != q
                    for depth in range(len(matrices))
                )
                if other_injectives_vanish and not any(
                    matrices[depth][other_source][q] != 0
                    for depth in range(j, len(matrices))
                ):
                    separates = False
                    break
            if separates:
                candidates.append([source, j])
        certificates[str(q)] = candidates

    return all(certificates[str(q)] for q in injectives), {
        "injectives": injectives,
        "socle_depth_candidates": certificates,
    }


def analyze_failure(failure: dict) -> dict:
    matrices = euler_matrices(failure["tq"])
    zero_pair_depth = next(
        (
            depth - 1
            for depth in range(1, len(matrices))
            if is_zero(matrices[depth - 1]) and is_zero(matrices[depth])
        ),
        None,
    )
    first_negative = next(
        (
            [depth, source, target, value]
            for depth, matrix in enumerate(matrices)
            for source, row in enumerate(matrix)
            for target, value in enumerate(row)
            if value < 0
        ),
        None,
    )
    condition_c, c_data = condition_c_weak(failure["tq"], matrices)
    return {
        "n": failure["n"],
        "all_sweep_proxies": all(failure["axioms"].values()),
        "hom_like_total_matrix": failure["hom_like"],
        "condition_A": zero_pair_depth is not None,
        "condition_A_zero_pair_depth": zero_pair_depth,
        "condition_B": first_negative is None,
        "condition_B_first_negative": first_negative,
        "condition_C_weak": condition_c,
        "condition_C_data": c_data,
        "tq": failure["tq"],
    }


def main() -> None:
    payload = json.loads(INPUT.read_text())
    rows = [analyze_failure(failure) for failure in payload["failures"]]
    strata = Counter(
        (
            row["all_sweep_proxies"],
            row["hom_like_total_matrix"],
            row["condition_A"],
            row["condition_B"],
            row["condition_C_weak"],
        )
        for row in rows
    )
    date = datetime.now().astimezone().isoformat(timespec="seconds")
    output = {
        "script": "experiments/op-invariance/igusa_todorov_mesh_failure_audit.py",
        "command": COMMAND,
        "input": "data/op-invariance/mesh_pivot_reciprocity_sweep.json",
        "date": date,
        "source": SOURCE,
        "conventions": (
            "unit vertex valuations; X_0=I and "
            "X_i=X_(i-1)D-X_(i-2)C; weak condition C uses k>=j; "
            "the scope is exactly the 25 reciprocity failures recorded by "
            "the input synthetic sweep"
        ),
        "summary": {
            "failures_audited": len(rows),
            "failures_satisfying_A": sum(row["condition_A"] for row in rows),
            "failures_satisfying_B": sum(row["condition_B"] for row in rows),
            "failures_satisfying_C_weak": sum(
                row["condition_C_weak"] for row in rows
            ),
            "failures_satisfying_B_and_C_weak": sum(
                row["condition_B"] and row["condition_C_weak"] for row in rows
            ),
            "all_proxy_hom_like_failures": sum(
                row["all_sweep_proxies"] and row["hom_like_total_matrix"]
                for row in rows
            ),
            "all_proxy_hom_like_failures_failing_C_weak": sum(
                row["all_sweep_proxies"]
                and row["hom_like_total_matrix"]
                and not row["condition_C_weak"]
                for row in rows
            ),
        },
        "strata": {
            str(key): count for key, count in sorted(strata.items())
        },
        "failures": rows,
    }
    OUT_JSON.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")

    summary = output["summary"]
    lines = [
        "# Igusa--Todorov audit of synthetic mesh-pivot failures",
        "",
        f"Script: `{output['script']}`  ",
        f"Command: `{COMMAND}`  ",
        f"Input: `{output['input']}`  ",
        f"Date: {date}",
        "",
        "This is a mechanism audit, not an indecomposable-count search.  The",
        "radical-depth Euler recursion and weak boundary condition C are the",
        "number-free realizability conditions of Igusa--Todorov, specialized",
        "to the unit-valued synthetic specimens.",
        "",
        f"- reciprocity failures audited: {summary['failures_audited']}",
        f"- satisfying A: {summary['failures_satisfying_A']}",
        f"- satisfying B: {summary['failures_satisfying_B']}",
        f"- satisfying weak C: {summary['failures_satisfying_C_weak']}",
        "- satisfying both B and weak C: "
        f"{summary['failures_satisfying_B_and_C_weak']}",
        "- all-proxy, Hom-like failures: "
        f"{summary['all_proxy_hom_like_failures']}; all fail weak C: "
        f"{summary['all_proxy_hom_like_failures_failing_C_weak']}",
        "",
        "Thus none of the 25 synthetic reciprocity failures passes the",
        "Igusa--Todorov interior-plus-boundary realizability gate.  In",
        "particular, the twelve failures that pass every earlier sweep proxy",
        "and have an entrywise nonnegative total Hom-like matrix are rejected",
        "by the injective-socle hammock separation condition C, not by total",
        "Hom positivity.  This does not prove reciprocity for realizable AR",
        "quivers; it identifies the missing structural input.",
        "",
        f"Exact literature source: {SOURCE}.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n")

    assert summary["failures_audited"] == 25
    assert summary["failures_satisfying_B_and_C_weak"] == 0
    assert summary["all_proxy_hom_like_failures"] == 12
    assert summary["all_proxy_hom_like_failures_failing_C_weak"] == 12
    print(json.dumps(output["summary"], indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
