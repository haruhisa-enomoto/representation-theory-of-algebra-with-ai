#!/usr/bin/env python3
"""Certify that a positive E6 root-basis cone need not be an inversion set."""

from __future__ import annotations

from collections import Counter, deque
import json
import os
from pathlib import Path

import numpy as np


ROOT = Path(
    os.environ.get("SUBCAT_RESEARCH_ROOT", Path(__file__).absolute().parents[2])
)
DATA = ROOT / "data/op-invariance/e6_root_basis_inversion_counterexample.json"
RESULT = ROOT / "results/op-invariance/e6_root_basis_inversion_counterexample.md"

CARTAN = np.array(
    [
        [2, -1, 0, 0, 0, 0],
        [-1, 2, -1, 0, 0, 0],
        [0, -1, 2, -1, 0, -1],
        [0, 0, -1, 2, -1, 0],
        [0, 0, 0, -1, 2, 0],
        [0, 0, -1, 0, 0, 2],
    ],
    dtype=int,
)

BASIS = (
    (1, 2, 2, 1, 1, 1),
    (0, 0, 0, 1, 0, 0),
    (1, 1, 1, 1, 1, 1),
    (1, 1, 1, 1, 0, 0),
    (1, 2, 3, 2, 1, 1),
    (1, 1, 2, 1, 0, 1),
)


def simple_reflections() -> tuple[np.ndarray, ...]:
    answer = []
    for i in range(6):
        reflection = np.eye(6, dtype=int)
        reflection[i, :] -= CARTAN[:, i]
        answer.append(reflection)
    return tuple(answer)


def weyl_group() -> tuple[np.ndarray, ...]:
    identity = np.eye(6, dtype=int)
    matrices = {tuple(identity.flat): identity}
    queue = deque([identity])
    while queue:
        matrix = queue.popleft()
        for reflection in simple_reflections():
            nxt = matrix @ reflection
            key = tuple(int(value) for value in nxt.flat)
            if key not in matrices:
                matrices[key] = nxt
                queue.append(nxt)
    return tuple(matrices.values())


def vector(matrix: np.ndarray) -> tuple[int, ...]:
    return tuple(int(value) for value in matrix)


def root_system(group: tuple[np.ndarray, ...]) -> set[tuple[int, ...]]:
    return {
        vector(matrix[:, i])
        for matrix in group
        for i in range(6)
    }


def cone_roots(roots: set[tuple[int, ...]]) -> set[tuple[int, ...]]:
    basis = np.array(BASIS, dtype=int).T
    inverse = np.rint(np.linalg.inv(basis)).astype(int)
    assert np.array_equal(basis @ inverse, np.eye(6, dtype=int))
    return {
        root
        for root in roots
        if np.all(inverse @ np.array(root, dtype=int) >= 0)
    }


def closure_violations(
    positive: set[tuple[int, ...]],
    cone: set[tuple[int, ...]],
) -> set[tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]]:
    complement = positive - cone
    violations = set()
    for alpha in complement:
        for beta in complement:
            gamma = vector(np.array(alpha) + np.array(beta))
            if gamma in cone:
                ordered = tuple(sorted((alpha, beta)))
                violations.add((ordered[0], ordered[1], gamma))
    return violations


def main() -> None:
    group = weyl_group()
    roots = root_system(group)
    standard_positive = {root for root in roots if min(root) >= 0}
    basis_matrix = np.array(BASIS, dtype=int).T
    determinant = int(round(np.linalg.det(basis_matrix)))
    norms = [
        int(basis_matrix[:, i] @ CARTAN @ basis_matrix[:, i])
        for i in range(6)
    ]
    cone = cone_roots(roots)

    assert len(group) == 51_840
    assert len(roots) == 72
    assert len(standard_positive) == 36
    assert determinant == -1
    assert norms == [2] * 6
    assert len(cone) == 7

    containing = 0
    violation_counts = Counter()
    smallest_witness = None
    for matrix in group:
        positive = {
            vector(matrix @ np.array(root, dtype=int))
            for root in standard_positive
        }
        if not cone <= positive:
            continue
        containing += 1
        violations = closure_violations(positive, cone)
        assert violations
        violation_counts[len(violations)] += 1
        witness = min(violations)
        if smallest_witness is None or witness < smallest_witness:
            smallest_witness = witness

    assert containing == 2_578
    assert smallest_witness is not None

    payload = {
        "date": "2026-07-17",
        "scope": "all 51,840 E6 Weyl chambers for the displayed six-root lattice basis; exact counterexample certificate, not an OP census",
        "conventions": {
            "root_coordinates": "standard E6 simple-root coordinates",
            "E6_edges": [[1, 2], [2, 3], [3, 4], [4, 5], [3, 6]],
            "inversion_test": (
                "For every Weyl chamber whose positive system contains P, "
                "test closure of the complement under root sums."
            ),
        },
        "weyl_group_order": len(group),
        "root_count": len(roots),
        "positive_root_count": len(standard_positive),
        "basis": [list(root) for root in BASIS],
        "basis_determinant": determinant,
        "basis_squared_norms": norms,
        "basis_gram_matrix": (basis_matrix.T @ CARTAN @ basis_matrix).tolist(),
        "cone_roots": [list(root) for root in sorted(cone)],
        "positive_systems_containing_cone": containing,
        "complement_closure_violation_count_distribution": {
            str(key): value for key, value in sorted(violation_counts.items())
        },
        "lexicographically_smallest_violation": [
            list(root) for root in smallest_witness
        ],
        "conclusion": (
            "The seven cone roots are not the inversion set of a Weyl-group "
            "element relative to any positive system of E6."
        ),
    }
    DATA.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    RESULT.write_text(
        "\n".join(
            [
                "# E6 root-basis cone inversion counterexample",
                "",
                "Date: `2026-07-17`",
                "",
                "Scope: all 51,840 E6 Weyl chambers for the displayed six-root lattice basis; exact counterexample certificate, not an OP census.",
                "",
                "Conventions: roots use the stored standard E6 simple-root coordinates; for every Weyl chamber whose positive system contains the cone roots, test closure of the complement under root sums.",
                "",
                "Script: `experiments/op-invariance/e6_root_basis_inversion_counterexample.py`",
                "",
                "Command:",
                "",
                "```text",
                "SUBCAT_RESEARCH_ROOT=<local-path> bash tools/uv-run python experiments/op-invariance/e6_root_basis_inversion_counterexample.py",
                "```",
                "",
                "The six displayed positive E6 roots form a lattice basis "
                f"(determinant {determinant}). Their nonnegative cone contains "
                f"exactly {len(cone)} roots. Exactly {containing} of the "
                "51,840 Weyl chambers make all seven cone roots positive, and "
                "for every one of those positive systems the complement is "
                "not closed under root addition. Hence the cone-root set is "
                "not an inversion set relative to any positive system.",
                "",
                "This refutes the unrestricted root-basis-cone lemma; it is "
                "not a counterexample to OP or to an algebra-realizable "
                "version of the lemma.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
