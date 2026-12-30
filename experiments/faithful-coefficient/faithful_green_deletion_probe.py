"""Exact faithful-core Green deletion test and hostile label probe.

For the ambient AR Euler matrix Phi and a closed complement D, the principal
Green matrix G=Phi[D,D]^{-1} gives a one-inverse test for deleting one vertex
from D.  This fixed experiment verifies that Schur-complement formula against
the canonical direct-sum trace/joint-kernel closures on the mandatory FL1
controls, and tests the resulting natural pointwise Green signature.

Conventions: right modules over GF(2); quotient closure means Fac(add C), not
quotients of single objects.  Run from repository root:

  bash tools/uv-run python \
    experiments/faithful-coefficient/faithful_green_deletion_probe.py
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib" / "python"))

from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle  # noqa: E402
from subcat.qpa_closure import _row_space_gf2  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


CASES = [
    "A3_zigzag",
    "D4_hereditary",
    "lollipop_r3",
    "bowtie",
    "Auslander_kx3",
]
OUT_JSON = ROOT / "data" / "faithful-coefficient" / "faithful_green_deletion_probe.json"
OUT_MD = ROOT / "results" / "faithful-coefficient" / "faithful_green_deletion_probe.md"


def exact_oracle(config):
    """Add exact radical-summand indices to the shared faithful oracle."""
    program = oracle_program(config)
    marker = "\nQUIT;"
    extra = r'''
for m in [1..Length(mods)] do
  if IsProjectiveModule(mods[m]) then
    rr := RadicalOfModule(mods[m]);
    if Dimension(rr) > 0 then
      for N in DecomposeModule(rr) do
        Print("RADPIDX ", findidx(N), " ", m, "\n");
      od;
    fi;
  fi;
od;
'''
    status, output = run_gap_program(program.replace(marker, extra + marker), 600)
    if status != "ok":
        raise RuntimeError(output[-1000:])
    parsed = parse_oracle(output)
    parsed["radp_arrows"] = []
    for line in output.splitlines():
        parts = line.split()
        if parts and parts[0] == "RADPIDX":
            parsed["radp_arrows"].append(
                (int(parts[1]) - 1, int(parts[2]) - 1)
            )
    return parsed


def close_q(parsed, initial):
    n = len(parsed["dimensions"])
    closed = set(initial)
    changed = True
    while changed:
        changed = False
        for target in range(n):
            if target in closed:
                continue
            rows = []
            for source in closed:
                rows.extend(parsed["images"].get((source, target), []))
            if len(_row_space_gf2(rows)) == parsed["dimensions"][target]:
                closed.add(target)
                changed = True
    return closed


def close_s(parsed, initial):
    n = len(parsed["dimensions"])
    closed = set(initial)
    changed = True
    while changed:
        changed = False
        for source in range(n):
            if source in closed:
                continue
            matrices = []
            for target in closed:
                rows = parsed["images"].get((source, target), [])
                nhom = len(rows) // parsed["dimensions"][source]
                for h in range(nhom):
                    start = h * parsed["dimensions"][source]
                    matrices.append(
                        rows[start:start + parsed["dimensions"][source]]
                    )
            stacked_columns = []
            for row_index in range(parsed["dimensions"][source]):
                row = []
                for matrix in matrices:
                    row.extend(matrix[row_index])
                stacked_columns.append(row)
            if matrices and len(_row_space_gf2(stacked_columns)) == parsed["dimensions"][source]:
                closed.add(source)
                changed = True
    return closed


def inverse(matrix):
    n = len(matrix)
    augmented = [
        [Fraction(value) for value in matrix[i]]
        + [Fraction(i == j) for j in range(n)]
        for i in range(n)
    ]
    for column in range(n):
        pivot = next(
            (row for row in range(column, n) if augmented[row][column]),
            None,
        )
        if pivot is None:
            raise AssertionError("faithful core principal block is singular")
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        scale = augmented[column][column]
        augmented[column] = [value / scale for value in augmented[column]]
        for row in range(n):
            if row == column or not augmented[row][column]:
                continue
            scale = augmented[row][column]
            augmented[row] = [
                x - scale * y
                for x, y in zip(augmented[row], augmented[column])
            ]
    return [row[n:] for row in augmented]


def matvec(matrix, vector):
    return [
        sum(Fraction(a) * b for a, b in zip(row, vector))
        for row in matrix
    ]


def rowvec(vector, matrix):
    return [
        sum(Fraction(vector[i]) * matrix[i][j] for i in range(len(vector)))
        for j in range(len(matrix))
    ]


def fraction_value(value):
    return int(value) if value.denominator == 1 else str(value)


def inspect_case(name):
    parsed = exact_oracle(FL1_CASES[name])
    n = len(parsed["dimensions"])

    incoming = {target: [] for target in range(n)}
    for source, target in parsed["ar_arrows"]:
        incoming[target].append(source)
    for source, target in parsed["radp_arrows"]:
        incoming[target].append(source)

    phi = [[int(i == j) for j in range(n)] for i in range(n)]
    for target in range(n):
        for source in incoming[target]:
            phi[source][target] -= 1
        if target in parsed["tau"]:
            phi[parsed["tau"][target]][target] += 1

    height = [Fraction(dimension) for dimension in parsed["dimensions"]]
    alpha = rowvec(height, phi)
    beta = matvec(phi, height)
    assert [value > 0 for value in alpha] == [
        i in set(parsed["projectives"]) for i in range(n)
    ]
    assert [value > 0 for value in beta] == [
        i in set(parsed["injectives"]) for i in range(n)
    ]

    core_q = close_q(parsed, parsed["injectives"])
    core_s = close_s(parsed, parsed["projectives"])
    assert len(core_q) == len(core_s)

    sides = {}
    for side, core, wall, closure in (
        ("Q", core_q, alpha, close_q),
        ("S", core_s, beta, close_s),
    ):
        deleted = sorted(set(range(n)) - core)
        principal = [[phi[i][j] for j in deleted] for i in deleted]
        green = inverse(principal)
        defect = (
            rowvec([wall[i] for i in deleted], green)
            if side == "Q"
            else matvec(green, [wall[i] for i in deleted])
        )
        assert all(value > 0 for value in defect)

        points = []
        for ix, vertex in enumerate(deleted):
            margins = []
            for jx, other in enumerate(deleted):
                if ix == jx:
                    continue
                if side == "Q":
                    margin = (
                        green[ix][ix] * defect[jx]
                        - defect[ix] * green[ix][jx]
                    )
                else:
                    margin = (
                        green[ix][ix] * defect[jx]
                        - green[jx][ix] * defect[ix]
                    )
                margins.append(margin)
            predicted_addable = all(value > 0 for value in margins)
            actual_addable = closure(parsed, core | {vertex}) == core | {vertex}
            if predicted_addable != actual_addable:
                raise AssertionError(f"{name} {side} vertex {vertex + 1}: mismatch")
            points.append(
                {
                    "index": vertex + 1,
                    "green_diagonal": fraction_value(green[ix][ix]),
                    "wall_defect": fraction_value(defect[ix]),
                    "nonpositive_margin_count": sum(value <= 0 for value in margins),
                    "minimum_margin": fraction_value(min(margins) if margins else Fraction(1)),
                    "addable": actual_addable,
                }
            )
        sides[side] = {
            "core_indices": [vertex + 1 for vertex in sorted(core)],
            "outsider_indices": [vertex + 1 for vertex in deleted],
            "f1": sum(point["addable"] for point in points),
            "points": points,
        }

    def signature(point):
        return (
            str(point["green_diagonal"]),
            str(point["wall_defect"]),
            point["nonpositive_margin_count"],
            str(point["minimum_margin"]),
            point["addable"],
        )

    q_signature = Counter(signature(point) for point in sides["Q"]["points"])
    s_signature = Counter(signature(point) for point in sides["S"]["points"])
    return {
        "case": name,
        "module_count": n,
        "common_core_size": len(core_q),
        "Q": sides["Q"],
        "S": sides["S"],
        "fl1_match": sides["Q"]["f1"] == sides["S"]["f1"],
        "green_point_signature_match": q_signature == s_signature,
    }


def write_results(payload):
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    lines = [
        "# Faithful Green deletion probe",
        "",
        "- Date: 2026-07-13",
        "- Field/conventions: right modules over `GF(2)`; full trace and joint-kernel closures",
        "- Script: `experiments/faithful-coefficient/faithful_green_deletion_probe.py`",
        "- Data: `data/faithful-coefficient/faithful_green_deletion_probe.json`",
        "- Command: `bash tools/uv-run python experiments/faithful-coefficient/faithful_green_deletion_probe.py`",
        "",
        "For each side, the script forms the faithful-core principal block, inverts it exactly over the rationals, and checks the Schur-complement deletion margins against the canonical closure oracle for every outsider.",
        "",
        "| case | n | m | f1 Q/S | Green point-signature multiset |",
        "|---|---:|---:|---:|---|",
    ]
    for row in payload["rows"]:
        lines.append(
            f"| {row['case']} | {row['module_count']} | {row['common_core_size']} "
            f"| {row['Q']['f1']}/{row['S']['f1']} "
            f"| {'MATCH' if row['green_point_signature_match'] else 'DIFFER'} |"
        )
    lines += [
        "",
        f"All `{payload['total_outsider_checks']}` outsider-side deletion predictions match the direct closure calculation.  The natural point signature `(Green diagonal, wall defect, number of nonpositive deletion margins, minimum margin, addability)` already differs on A3, D4, and the lollipop.  Bowtie and Auslander `k[x]/x^3` happen to match; they do not repair the earlier failures.",
        "",
        "This is a fixed hostile test and theorem check, not a census or proof of FL1.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n")


def main():
    rows = []
    for name in CASES:
        print(f"[probe] {name}", flush=True)
        rows.append(inspect_case(name))
    payload = {
        "date": "2026-07-13",
        "field": "GF(2)",
        "conventions": (
            "right modules; quotient closure is Fac(add C); submodule closure "
            "uses the full joint-kernel criterion"
        ),
        "formula": {
            "Q": "G_xx*u_j-u_x*G_xj > 0 for every j != x",
            "S": "G_xx*v_j-G_jx*v_x > 0 for every j != x",
        },
        "rows": rows,
        "total_outsider_checks": sum(
            len(row[side]["points"]) for row in rows for side in ("Q", "S")
        ),
        "all_deletion_checks_pass": all(row["fl1_match"] for row in rows),
    }
    write_results(payload)
    print(json.dumps({
        "total_outsider_checks": payload["total_outsider_checks"],
        "all_deletion_checks_pass": payload["all_deletion_checks_pass"],
        "signature_failures": [
            row["case"] for row in rows if not row["green_point_signature_match"]
        ],
    }, indent=2))


if __name__ == "__main__":
    main()
