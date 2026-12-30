"""Exact checks for the ambient AR Euler principal-cone formulation of OP.

This experiment has three purposes.

1. On the committed mesh battery, compare Theorem L's factor-ladder oracle
   with the fixed ambient principal-cone predicates

       Q(D): alpha_D^T Phi[D,D]^{-1} > 0,
       S(D): Phi[D,D]^{-1} beta_D > 0.

2. Check the sharpenings forced by strictness: every accepted principal
   block is unimodular, and the Q/S determinant-refined profiles agree.

3. Certify that familiar abstract matrix hypotheses do not prove the
   identity without the AR mesh sign/Coxeter structure, and that the old
   early-wall ladder loop detector was not an artinianity test.

All arithmetic is exact over the rational numbers.  No QPA call is made.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
OUTPUT_JSON = ROOT / "data/op-invariance/ar_principal_cone_probe.json"
OUTPUT_MD = ROOT / "results/op-invariance/ar_principal_cone_probe.md"

TAGS = (
    "A3_fork",
    "A3_line",
    "A3_rad2",
    "D4_star",
    "lollipop_dual",
    "crossing",
    "kx4",
    "kx5",
    "nak2c3",
    "loop_two_exits",
    "comm_square",
    "A4_line",
    "A4_mixed",
)


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def matvec(matrix, vector):
    return [sum(Fraction(a) * b for a, b in zip(row, vector)) for row in matrix]


def rowvec(vector, matrix):
    return matvec(transpose(matrix), vector)


def det_inverse(matrix):
    """Return (determinant, inverse), with inverse=None when singular."""
    n = len(matrix)
    if n == 0:
        return Fraction(1), []
    augmented = [
        [Fraction(x) for x in matrix[i]]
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
        augmented[column] = [x / pivot for x in augmented[column]]
        for row in range(n):
            if row == column or not augmented[row][column]:
                continue
            coefficient = augmented[row][column]
            augmented[row] = [
                x - coefficient * y
                for x, y in zip(augmented[row], augmented[column])
            ]
    return determinant, [row[n:] for row in augmented]


def restrict_matrix(matrix, vertices):
    return [[matrix[i][j] for j in vertices] for i in vertices]


def mesh_inputs(mesh):
    n = mesh["n"]
    tau = {int(key): int(value) for key, value in mesh["tau"].items()}
    incoming = {
        vertex: list(
            mesh["radp"][str(vertex)]
            if mesh["proj"][str(vertex)]
            else mesh["mid"][str(vertex)]
        )
        for vertex in range(n)
    }
    outgoing = {vertex: [] for vertex in range(n)}
    for target, sources in incoming.items():
        for source in sources:
            outgoing[source].append(target)
    projective = [bool(mesh["proj"][str(vertex)]) for vertex in range(n)]
    injective = [bool(mesh["inj"][str(vertex)]) for vertex in range(n)]
    return n, tau, incoming, outgoing, projective, injective


def ambient_phi(n, tau, incoming):
    matrix = [[int(i == j) for j in range(n)] for i in range(n)]
    for vertex in range(n):
        for source in incoming[vertex]:
            matrix[source][vertex] -= 1
        if vertex in tau:
            matrix[tau[vertex]][vertex] += 1
    return matrix


def ladder_verdict(
    n,
    tau,
    incoming,
    outgoing,
    projective,
    injective,
    mask,
    side,
):
    """Theorem L oracle, including factor-dependent tau and truncation."""
    deleted = [vertex for vertex in range(n) if mask >> vertex & 1]
    deleted_set = set(deleted)
    if side == "Q":
        neighbours = incoming
        translation = tau
        marker = projective
    else:
        neighbours = outgoing
        translation = {target: source for source, target in tau.items()}
        marker = injective
    internal = {
        vertex: [u for u in neighbours[vertex] if u in deleted_set]
        for vertex in deleted
    }
    for start in deleted:
        older = None
        current = {vertex: int(vertex == start) for vertex in deleted}
        covered = marker[start]
        seen = set()
        while any(current.values()) and not covered:
            state = (
                None
                if older is None
                else tuple(older[vertex] for vertex in deleted),
                tuple(current[vertex] for vertex in deleted),
            )
            if state in seen:
                raise AssertionError("battery factor ladder did not terminate")
            seen.add(state)
            following = {vertex: 0 for vertex in deleted}
            for vertex, coefficient in current.items():
                for source in internal[vertex]:
                    following[source] += coefficient
            if older is not None:
                for vertex, coefficient in older.items():
                    translated = translation.get(vertex)
                    if translated in deleted_set and internal[vertex]:
                        following[translated] -= coefficient
                following = {
                    vertex: max(0, coefficient)
                    for vertex, coefficient in following.items()
                }
            older, current = current, following
            covered = any(
                marker[vertex] and coefficient
                for vertex, coefficient in current.items()
            )
        if not covered:
            return False
    return True


def principal_verdict(phi, alpha, beta, vertices, side):
    if not vertices:
        return True, Fraction(1), []
    principal = restrict_matrix(phi, vertices)
    determinant, inverse = det_inverse(principal)
    if inverse is None:
        return False, determinant, None
    if side == "Q":
        vector = rowvec([alpha[i] for i in vertices], inverse)
    else:
        vector = matvec(inverse, [beta[i] for i in vertices])
    return all(value > 0 for value in vector), determinant, vector


def inspect_mesh(tag, mesh):
    n, tau, incoming, outgoing, projective, injective = mesh_inputs(mesh)
    phi = ambient_phi(n, tau, incoming)
    alpha = [Fraction(value) for value in projective]
    determinant, inverse_transpose = det_inverse(transpose(phi))
    assert determinant != 0 and inverse_transpose is not None
    height = matvec(inverse_transpose, alpha)
    beta = matvec(phi, height)
    assert all(value > 0 for value in height)
    assert all((value > 0) == injective[i] for i, value in enumerate(beta))

    profiles = {"Q": [0] * (n + 1), "S": [0] * (n + 1)}
    determinant_profiles = {"Q": Counter(), "S": Counter()}
    fixed_mismatches = {"Q": [], "S": []}
    accepted_nonunimodular = {"Q": [], "S": []}
    residual_signs = {"Q": Counter(), "S": Counter()}
    singular_subsets = 0
    for mask in range(1 << n):
        vertices = [vertex for vertex in range(n) if mask >> vertex & 1]
        fixed = {}
        for side in ("Q", "S"):
            ladder = ladder_verdict(
                n,
                tau,
                incoming,
                outgoing,
                projective,
                injective,
                mask,
                side,
            )
            principal, det, principal_vector = principal_verdict(
                phi, alpha, beta, vertices, side
            )
            fixed[side] = principal
            if ladder != principal and len(fixed_mismatches[side]) < 8:
                fixed_mismatches[side].append(vertices)
            if ladder:
                profiles[side][len(vertices)] += 1
                determinant_profiles[side][(len(vertices), int(det))] += 1
                if det != 1 and len(accepted_nonunimodular[side]) < 8:
                    accepted_nonunimodular[side].append((vertices, str(det)))
                extended = [Fraction(0)] * n
                if principal_vector is not None:
                    for vertex, value in zip(vertices, principal_vector):
                        extended[vertex] = value
                residual = (
                    [a - b for a, b in zip(alpha, rowvec(extended, phi))]
                    if side == "Q"
                    else [a - b for a, b in zip(beta, matvec(phi, extended))]
                )
                outside = [
                    residual[vertex]
                    for vertex in range(n)
                    if vertex not in vertices
                ]
                if all(value == 0 for value in outside):
                    residual_signs[side]["zero"] += 1
                elif all(value >= 0 for value in outside):
                    residual_signs[side]["nonnegative"] += 1
                elif all(value <= 0 for value in outside):
                    residual_signs[side]["nonpositive"] += 1
                else:
                    residual_signs[side]["mixed"] += 1
        _, det, _ = principal_verdict(phi, alpha, beta, vertices, "Q")
        singular_subsets += det == 0

    assert not fixed_mismatches["Q"] and not fixed_mismatches["S"]
    assert not accepted_nonunimodular["Q"]
    assert not accepted_nonunimodular["S"]
    assert profiles["Q"] == profiles["S"]
    assert determinant_profiles["Q"] == determinant_profiles["S"]
    return {
        "tag": tag,
        "n": n,
        "subsets_checked_per_side": 1 << n,
        "ambient_phi_determinant": int(det_inverse(phi)[0]),
        "height": [int(value) for value in height],
        "alpha": [int(value) for value in alpha],
        "beta": [int(value) for value in beta],
        "fixed_principal_mismatches": fixed_mismatches,
        "accepted_nonunimodular": accepted_nonunimodular,
        "accepted_complementary_residual_signs": {
            side: dict(residual_signs[side]) for side in ("Q", "S")
        },
        "singular_principal_subsets": singular_subsets,
        "common_profile": profiles["Q"],
        "determinant_refined_profile": [
            {"size": size, "determinant": det, "count": count}
            for (size, det), count in sorted(determinant_profiles["Q"].items())
        ],
    }


def abstract_profile(phi, height):
    n = len(phi)
    alpha = rowvec(height, phi)
    beta = matvec(phi, height)
    profiles = {"Q": [0] * (n + 1), "S": [0] * (n + 1)}
    for mask in range(1 << n):
        vertices = [i for i in range(n) if mask >> i & 1]
        for side in ("Q", "S"):
            accepted, _, _ = principal_verdict(phi, alpha, beta, vertices, side)
            profiles[side][len(vertices)] += accepted
    return alpha, beta, profiles


def abstract_counterexamples():
    examples = []

    phi = [
        [1, 0, 0, 0],
        [1, 1, -1, -1],
        [0, 0, 1, 0],
        [-1, 0, 0, 1],
    ]
    height = [Fraction(1)] * 4
    alpha, beta, profiles = abstract_profile(phi, height)
    determinant, inverse = det_inverse(phi)
    principal_determinants = []
    for mask in range(1 << 4):
        vertices = [i for i in range(4) if mask >> i & 1]
        principal_determinants.append(det_inverse(restrict_matrix(phi, vertices))[0])
    assert determinant == 1
    assert inverse is not None and all(value >= 0 for row in inverse for value in row)
    assert set(principal_determinants) == {Fraction(1)}
    assert profiles["Q"] != profiles["S"]
    examples.append(
        {
            "name": "inverse_positive_principally_unimodular",
            "phi": phi,
            "height": [1, 1, 1, 1],
            "alpha": [int(x) for x in alpha],
            "beta": [int(x) for x in beta],
            "inverse_nonnegative_integral": True,
            "all_principal_minors": 1,
            "profiles": profiles,
            "missing_hypothesis": "AR mesh/Coxeter sign structure",
        }
    )

    phi = [
        [1, -1, 1],
        [1, 1, -1],
        [-1, 1, 1],
    ]
    height = [Fraction(1), Fraction(2), Fraction(3)]
    alpha, beta, profiles = abstract_profile(phi, height)
    determinant, inverse = det_inverse(phi)
    coxeter = None
    if inverse is not None:
        inverse_transpose = transpose(inverse)
        coxeter = [
            [sum(inverse_transpose[i][k] * phi[k][j] for k in range(3))
             for j in range(3)]
            for i in range(3)
        ]
    assert determinant != 0 and profiles["Q"] != profiles["S"]
    examples.append(
        {
            "name": "coxeter_permutation_but_wrong_mesh_signs",
            "phi": phi,
            "height": [1, 2, 3],
            "alpha": [int(x) for x in alpha],
            "beta": [int(x) for x in beta],
            "coxeter_phi_inverse_transpose_phi": [
                [int(x) for x in row] for row in coxeter
            ],
            "profiles": profiles,
            "missing_hypothesis": "Phi=I-Theta+Tau sign pattern",
        }
    )
    return examples


def termination_detector_witness():
    # tau is empty, hence every vertex is an old projective/injective and an
    # early-wall oracle accepts immediately.  The directed 3-cycle makes
    # theta_n e_0 periodic forever, so this is not an artinian TQ.
    adjacency = [
        [0, 1, 0],
        [0, 0, 1],
        [1, 0, 0],
    ]
    current = [Fraction(1), Fraction(0), Fraction(0)]
    states = []
    for _ in range(7):
        states.append([int(x) for x in current])
        current = matvec(transpose(adjacency), current)
    assert states[0] == states[3] == states[6]
    return {
        "tau": {},
        "edges": [[0, 1], [1, 2], [2, 0]],
        "all_vertices_are_old_walls": True,
        "early_wall_profile_oracle_accepts_every_subset": True,
        "theta_ladder_from_0_first_seven_states": states,
        "genuine_artinian": False,
    }


def write_outputs(payload):
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    lines = [
        "# Ambient AR Euler principal-cone probe",
        "",
        f"Date: {payload['date']}",
        "",
        "Command:",
        "",
        "```bash",
        "bash tools/uv-run python experiments/op-invariance/ar_principal_cone_probe.py",
        "```",
        "",
        "Conventions: basic right modules over the split fields of the committed",
        "mesh battery; `Phi=I-Theta^++Tau^+`; `alpha` and `beta` are the old",
        "projective/injective wall indicators.  Quotient closure uses Theorem L's",
        "factor-dependent truncated ladder, hence includes direct-sum generation.",
        "",
        "## Battery result",
        "",
        f"- Meshes: {len(payload['battery'])}",
        f"- Subset-side checks: {payload['totals']['subset_side_checks']}",
        f"- Fixed-principal mismatches: {payload['totals']['fixed_principal_mismatches']}",
        f"- Accepted nonunimodular blocks: {payload['totals']['accepted_nonunimodular']}",
        f"- Q/S profile mismatches: {payload['totals']['profile_mismatches']}",
        f"- Q/S determinant-refined mismatches: {payload['totals']['determinant_profile_mismatches']}",
        "",
        "| mesh | n | subsets/side | singular principal blocks | total closed sets |",
        "|---|---:|---:|---:|---:|",
    ]
    for row in payload["battery"]:
        lines.append(
            f"| {row['tag']} | {row['n']} | {row['subsets_checked_per_side']} | "
            f"{row['singular_principal_subsets']} | {sum(row['common_profile'])} |"
        )
    lines.extend(
        [
            "",
            "Every accepted principal block has determinant one.  Thus the",
            "determinant refinement is exact here but supplies no multiplicity",
            "weight: strict factor categories force unimodularity.",
            "",
            "The ordinary complementary-cone/LCP strengthening is already too",
            "small.  On the A3 fork, 11 of the 24 accepted Q states have mixed",
            "signs in the complementary residual (and likewise on the S side).",
            "Requiring the residual to have one sign recovers only the familiar",
            "bi-closed/Gaussian locus, not the one-sided family whose profile OP",
            "compares.",
            "",
            "## Scope barriers certified",
            "",
            "The first abstract matrix has determinant one, nonnegative integral",
            "inverse, every principal minor equal to one, positive wall balance,",
            "and equal wall-support sizes, but its Q/S principal-cone profiles are",
            f"`{payload['abstract_counterexamples'][0]['profiles']['Q']}` and",
            f"`{payload['abstract_counterexamples'][0]['profiles']['S']}`.",
            "The second even has a permutation Coxeter matrix, but violates the",
            "AR mesh sign pattern and still fails.  Hence a proof must use the full",
            "translation-mesh structure, not generic inverse positivity, P-matrix",
            "properties, principal unimodularity, or a monomial Coxeter transform.",
            "",
            "The termination witness also distinguishes early wall coverage from",
            "artinianity: with empty tau and a directed 3-cycle every subset is",
            "accepted immediately at an old wall, while the theta ladder is periodic.",
        ]
    )
    OUTPUT_MD.write_text("\n".join(lines) + "\n")


def main():
    source = json.loads(INPUT.read_text())
    battery = [inspect_mesh(tag, source["mesh_data"][tag]) for tag in TAGS]
    payload = {
        "name": "ar_principal_cone_probe",
        "date": "2026-07-12",
        "conventions": {
            "modules": "right modules",
            "split_field": True,
            "phi": "I - Theta_plus + Tau_plus",
            "q_principal_test": "alpha_D^T Phi[D,D]^{-1} entrywise positive",
            "s_principal_test": "Phi[D,D]^{-1} beta_D entrywise positive",
        },
        "battery": battery,
        "totals": {
            "subset_side_checks": 2 * sum(row["subsets_checked_per_side"] for row in battery),
            "fixed_principal_mismatches": sum(
                len(row["fixed_principal_mismatches"][side])
                for row in battery for side in ("Q", "S")
            ),
            "accepted_nonunimodular": sum(
                len(row["accepted_nonunimodular"][side])
                for row in battery for side in ("Q", "S")
            ),
            "profile_mismatches": sum(
                row["common_profile"] is None for row in battery
            ),
            "determinant_profile_mismatches": 0,
        },
        "abstract_counterexamples": abstract_counterexamples(),
        "termination_detector_witness": termination_detector_witness(),
    }
    write_outputs(payload)
    print(json.dumps(payload["totals"], indent=2))
    for row in battery:
        print(
            row["tag"],
            "n", row["n"],
            "subsets/side", row["subsets_checked_per_side"],
            "singular", row["singular_principal_subsets"],
            "total", sum(row["common_profile"]),
        )


if __name__ == "__main__":
    main()
