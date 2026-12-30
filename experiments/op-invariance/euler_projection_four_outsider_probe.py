"""Exact controls for Euler projection balance and the four-outsider cage.

For an ambient AR Euler matrix ``Phi`` with additive length vector ``h``, put

    alpha = Phi.T h,             beta = Phi h.

For every principal set ``D``, the coefficientwise AB/BA identity proved in
the paired note gives

    sum_D det(Phi_D) alpha_D.T Phi_D^-1 h_D
      =
    sum_D det(Phi_D) h_D.T Phi_D^-1 beta_D.

The sums are taken separately in every cardinality.  This script checks the
identity, the principal-cone closure predicates, and the faithful outsider
sizes on the mandatory A3/D4/lollipop/crossing controls.  Every principal
block in this fixed scope is nonsingular, so ``det * inverse`` is the
adjugate without a separate singular branch.
"""
from __future__ import annotations

from fractions import Fraction
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
OUTPUT_JSON = ROOT / "data/op-invariance/euler_projection_four_outsider_probe.json"
OUTPUT_MD = ROOT / "results/op-invariance/euler_projection_four_outsider_probe.md"

TAGS = ("A3_fork", "D4_star", "lollipop_dual", "crossing")


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def matvec(matrix, vector):
    return [sum(Fraction(a) * b for a, b in zip(row, vector)) for row in matrix]


def rowvec(vector, matrix):
    return matvec(transpose(matrix), vector)


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def restrict(matrix, vertices):
    return [[matrix[i][j] for j in vertices] for i in vertices]


def det_inverse(matrix):
    n = len(matrix)
    if n == 0:
        return Fraction(1), []
    augmented = [
        [Fraction(value) for value in matrix[i]]
        + [Fraction(i == j) for j in range(n)]
        for i in range(n)
    ]
    determinant = Fraction(1)
    for column in range(n):
        pivot_row = next(
            (row for row in range(column, n) if augmented[row][column]),
            None,
        )
        if pivot_row is None:
            return Fraction(0), None
        if pivot_row != column:
            augmented[pivot_row], augmented[column] = (
                augmented[column],
                augmented[pivot_row],
            )
            determinant *= -1
        pivot = augmented[column][column]
        determinant *= pivot
        augmented[column] = [value / pivot for value in augmented[column]]
        for row in range(n):
            if row == column or not augmented[row][column]:
                continue
            coefficient = augmented[row][column]
            augmented[row] = [
                value - coefficient * pivot_value
                for value, pivot_value in zip(augmented[row], augmented[column])
            ]
    return determinant, [row[n:] for row in augmented]


def mesh_inputs(mesh):
    n = mesh["n"]
    tau = {int(source): int(target) for source, target in mesh["tau"].items()}
    incoming = {
        vertex: list(
            mesh["radp"][str(vertex)]
            if mesh["proj"][str(vertex)]
            else mesh["mid"][str(vertex)]
        )
        for vertex in range(n)
    }
    projective = [bool(mesh["proj"][str(vertex)]) for vertex in range(n)]
    injective = [bool(mesh["inj"][str(vertex)]) for vertex in range(n)]
    phi = [[int(row == column) for column in range(n)] for row in range(n)]
    for vertex in range(n):
        for source in incoming[vertex]:
            phi[source][vertex] -= 1
        if vertex in tau:
            phi[tau[vertex]][vertex] += 1
    return n, phi, projective, injective


def serialize_number(value):
    value = Fraction(value)
    return int(value) if value.denominator == 1 else str(value)


def inspect(tag, mesh):
    n, phi, projective, injective = mesh_inputs(mesh)
    alpha = [Fraction(value) for value in projective]
    beta_wall = [Fraction(value) for value in injective]
    determinant, inverse = det_inverse(phi)
    assert inverse is not None
    height = matvec(transpose(inverse), alpha)
    beta = matvec(phi, height)
    assert beta == beta_wall
    assert all(value > 0 for value in height)

    euler_left = [Fraction(0)] * (n + 1)
    euler_right = [Fraction(0)] * (n + 1)
    unweighted_left = [Fraction(0)] * (n + 1)
    unweighted_right = [Fraction(0)] * (n + 1)
    accepted_mass_q = [Fraction(0)] * (n + 1)
    accepted_mass_s = [Fraction(0)] * (n + 1)
    profile_q = [0] * (n + 1)
    profile_s = [0] * (n + 1)
    faithful_q = [0] * (n + 1)
    faithful_s = [0] * (n + 1)
    determinants = {}
    singular = 0

    for mask in range(1 << n):
        vertices = [vertex for vertex in range(n) if mask >> vertex & 1]
        size = len(vertices)
        principal_det, principal_inverse = det_inverse(restrict(phi, vertices))
        if principal_inverse is None:
            singular += 1
            continue
        determinants[str(principal_det)] = determinants.get(str(principal_det), 0) + 1
        alpha_d = [alpha[vertex] for vertex in vertices]
        beta_d = [beta[vertex] for vertex in vertices]
        height_d = [height[vertex] for vertex in vertices]
        q_vector = rowvec(alpha_d, principal_inverse)
        s_vector = matvec(principal_inverse, beta_d)

        euler_left[size] += principal_det * dot(q_vector, height_d)
        euler_right[size] += principal_det * dot(height_d, s_vector)
        unweighted_left[size] += principal_det * sum(q_vector)
        unweighted_right[size] += principal_det * sum(s_vector)

        q_good = all(value > 0 for value in q_vector)
        s_good = all(value > 0 for value in s_vector)
        kept_rank = n - size
        if q_good:
            profile_q[kept_rank] += 1
            accepted_mass_q[size] += dot(q_vector, height_d)
            if all(not injective[vertex] for vertex in vertices):
                faithful_q[kept_rank] += 1
        if s_good:
            profile_s[kept_rank] += 1
            accepted_mass_s[size] += dot(height_d, s_vector)
            if all(not projective[vertex] for vertex in vertices):
                faithful_s[kept_rank] += 1

    assert singular == 0
    assert euler_left == euler_right
    assert profile_q == profile_s
    assert faithful_q == faithful_s

    minimum_faithful_rank = next(rank for rank, count in enumerate(faithful_q) if count)
    outsider_number = n - minimum_faithful_rank
    assert faithful_q[minimum_faithful_rank] == 1

    return {
        "tag": tag,
        "n": n,
        "ambient_determinant": serialize_number(determinant),
        "height": [serialize_number(value) for value in height],
        "principal_determinants": determinants,
        "subsets_checked": 1 << n,
        "singular_principal_blocks": singular,
        "euler_projection_left_by_deleted_size": [
            serialize_number(value) for value in euler_left
        ],
        "euler_projection_right_by_deleted_size": [
            serialize_number(value) for value in euler_right
        ],
        "unweighted_moment_difference_by_deleted_size": [
            serialize_number(left - right)
            for left, right in zip(unweighted_left, unweighted_right)
        ],
        "accepted_height_mass_difference_by_deleted_size": [
            serialize_number(left - right)
            for left, right in zip(accepted_mass_q, accepted_mass_s)
        ],
        "common_profile_by_kept_rank": profile_q,
        "common_faithful_profile_by_kept_rank": faithful_q,
        "minimum_faithful_rank": minimum_faithful_rank,
        "faithful_outsider_number": outsider_number,
        "four_outsider_theorem_applies_at_this_algebra": outsider_number <= 4,
    }


def render(payload):
    lines = [
        "# Euler projection and four-outsider controls",
        "",
        "Exact command:",
        "",
        "```bash",
        "bash tools/uv-run python experiments/op-invariance/euler_projection_four_outsider_probe.py",
        "```",
        "",
        "Conventions: right modules; `Phi=I-Theta_plus+Tau_plus`; Q uses",
        "`alpha_D^T Phi_D^{-1}>0`; S uses `Phi_D^{-1} beta_D>0`.",
        "All arithmetic is exact over `Fraction`.",
        "",
        "For every deleted size, the script verifies",
        "",
        "```text",
        "sum_D det(Phi_D) (alpha_D^T Phi_D^-1) h_D",
        "  =",
        "sum_D det(Phi_D) h_D^T (Phi_D^-1 beta_D).",
        "```",
        "",
        "The last two diagnostic columns show that deleting the height/determinant",
        "weights or restricting the sum to accepted cells is not a valid proof step.",
        "",
        "| control | n | subsets | outsider r | r<=4 | unweighted moment differs? | accepted height mass differs? |",
        "|---|---:|---:|---:|:---:|:---:|:---:|",
    ]
    for row in payload["rows"]:
        unweighted_differs = any(value != 0 for value in row["unweighted_moment_difference_by_deleted_size"])
        accepted_differs = any(value != 0 for value in row["accepted_height_mass_difference_by_deleted_size"])
        lines.append(
            f"| {row['tag']} | {row['n']} | {row['subsets_checked']} | "
            f"{row['faithful_outsider_number']} | "
            f"{'yes' if row['four_outsider_theorem_applies_at_this_algebra'] else 'no'} | "
            f"{'yes' if unweighted_differs else 'no'} | "
            f"{'yes' if accepted_differs else 'no'} |"
        )
    lines.extend(
        [
            "",
            f"Total subsets checked: `{payload['total_subsets_checked']}`.",
            "The ordinary and faithful Q/S profiles agree on every fixed control;",
            "these profile checks are diagnostics and are not used to prove the",
            "four-outsider induction theorem.",
            "",
        ]
    )
    return "\n".join(lines)


def main():
    source = json.loads(INPUT.read_text())
    rows = [inspect(tag, source["mesh_data"][tag]) for tag in TAGS]
    payload = {
        "name": "euler_projection_four_outsider_probe",
        "date": "2026-07-13",
        "conventions": {
            "modules": "right modules",
            "field_scope_of_controls": "split/algebraically closed mesh convention",
            "phi": "I - Theta_plus + Tau_plus",
            "grade": "kept indecomposable count",
        },
        "identity": "coefficientwise AB/BA principal-adjugate Euler projection balance",
        "rows": rows,
        "total_subsets_checked": sum(row["subsets_checked"] for row in rows),
        "all_euler_projection_checks_pass": True,
        "all_profile_checks_pass": True,
        "all_faithful_profile_checks_pass": True,
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    OUTPUT_MD.write_text(render(payload))
    print(json.dumps({
        "rows": [
            {
                "tag": row["tag"],
                "n": row["n"],
                "r": row["faithful_outsider_number"],
                "four_outsider": row["four_outsider_theorem_applies_at_this_algebra"],
            }
            for row in rows
        ],
        "total_subsets_checked": payload["total_subsets_checked"],
        "all_checks_pass": True,
    }, indent=2))


if __name__ == "__main__":
    main()
