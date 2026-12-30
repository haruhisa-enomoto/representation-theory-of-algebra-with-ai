"""Exact OP test for an asymmetric seven-point E8-grid deletion.

Start with the product poset ``[2] x [4]`` and delete ``(0, 2)``.  The
parent incidence Tits Gram matrix is positive definite (its displayed
leading principal minors are all positive), so it is of finite
representation type; Loupias subtraction then certifies the deletion.

The bound-quiver presentation below is generated directly from the order.
For every comparable pair, all saturated paths are identified.  This emits
five (partly redundant) binomial relations and therefore does not depend on
a hand-picked minimal relation basis.

Run at repository root:

    bash tools/uv-run python \
      experiments/incidence-op/asymmetric_e8_grid_deletion_certificate.py

Field/backend: GF(2), QPA AR knitting and exact FAC/SUB Horn enumeration via
``subcat.nonsb_op_test``.  FAC includes quotients of arbitrary direct sums.
"""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

from subcat.nonsb_op_test import op_cfg, profiles


ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = ROOT / "data/incidence-op/asymmetric_e8_grid_deletion_certificate.json"
OUT_MD = ROOT / "results/incidence-op/asymmetric_e8_grid_deletion_certificate.md"


def determinant(matrix: list[list[int]]) -> int:
    """Exact Bareiss determinant."""
    work = [row[:] for row in matrix]
    n = len(work)
    if n == 0:
        return 1
    sign = 1
    previous = 1
    for pivot_index in range(n - 1):
        if work[pivot_index][pivot_index] == 0:
            swap = next(
                (row for row in range(pivot_index + 1, n)
                 if work[row][pivot_index] != 0),
                None,
            )
            if swap is None:
                return 0
            work[pivot_index], work[swap] = work[swap], work[pivot_index]
            sign *= -1
        pivot = work[pivot_index][pivot_index]
        for row in range(pivot_index + 1, n):
            for column in range(pivot_index + 1, n):
                numerator = (
                    work[row][column] * pivot
                    - work[row][pivot_index] * work[pivot_index][column]
                )
                if numerator % previous:
                    raise AssertionError("Bareiss exact-division regression")
                work[row][column] = numerator // previous
        previous = pivot
    return sign * work[-1][-1]


def less(left: tuple[int, int], right: tuple[int, int]) -> bool:
    return left != right and all(a <= b for a, b in zip(left, right))


def incidence_cfg(points: list[tuple[int, int]]) -> tuple[dict, list[list[int]]]:
    vertices = [f"v{i}" for i in range(len(points))]
    index = {point: i for i, point in enumerate(points)}
    covers = []
    for left in points:
        for right in points:
            if not less(left, right):
                continue
            if any(less(left, middle) and less(middle, right) for middle in points):
                continue
            covers.append((left, right))
    covers.sort(key=lambda pair: (index[pair[0]], index[pair[1]]))

    arrows = []
    adjacency: dict[tuple[int, int], list[tuple[tuple[int, int], str]]] = {
        point: [] for point in points
    }
    for arrow_index, (left, right) in enumerate(covers):
        label = f"a{arrow_index}"
        arrows.append((label, vertices[index[left]], vertices[index[right]]))
        adjacency[left].append((right, label))

    def paths(left: tuple[int, int], right: tuple[int, int]) -> list[list[str]]:
        found: list[list[str]] = []

        def visit(point: tuple[int, int], word: list[str]) -> None:
            if point == right:
                found.append(word)
                return
            for successor, label in adjacency[point]:
                if successor == right or less(successor, right):
                    visit(successor, word + [label])

        visit(left, [])
        return sorted(found)

    relations = []
    relation_intervals = []
    for left in points:
        for right in points:
            if not less(left, right):
                continue
            saturated = paths(left, right)
            if len(saturated) <= 1:
                continue
            for other in saturated[1:]:
                relations.append((saturated[0], other))
                relation_intervals.append([index[left], index[right]])

    return {
        "vertices": vertices,
        "arrows": arrows,
        "mono": [],
        "bi": relations,
    }, relation_intervals


def parent_grid_gram() -> tuple[list[list[int]], list[int]]:
    """Symmetric Gram ``G`` with q(x)=x^T G x/2 for [2] x [4]."""
    points = [(row, column) for row in range(2) for column in range(4)]
    index = {point: i for i, point in enumerate(points)}
    gram = [[0] * 8 for _ in range(8)]
    for i in range(8):
        gram[i][i] = 2
    for row, column in points:
        for step in ((1, 0), (0, 1)):
            target = (row + step[0], column + step[1])
            if target not in index:
                continue
            left, right = index[(row, column)], index[target]
            gram[left][right] = gram[right][left] = -1
    # The three minimal commutativity relations, one for each square.
    for column in range(3):
        left = index[(0, column)]
        right = index[(1, column + 1)]
        gram[left][right] = gram[right][left] = 1
    minors = [determinant([row[:size] for row in gram[:size]])
              for size in range(1, 9)]
    return gram, minors


def main() -> None:
    points = [
        (0, 0), (0, 1), (0, 3),
        (1, 0), (1, 1), (1, 2), (1, 3),
    ]
    cfg, relation_intervals = incidence_cfg(points)
    if len(cfg["arrows"]) != 8 or len(cfg["bi"]) != 5:
        raise AssertionError("seven-point presentation regression")

    gram, leading_minors = parent_grid_gram()
    if leading_minors != [2, 3, 4, 5, 6, 4, 2, 1]:
        raise AssertionError("parent E8 Gram regression")

    q_profile, s_profile, error = profiles(cfg, want_sub=True, timeout=300)
    if error or q_profile is None or s_profile is None:
        raise RuntimeError(f"original algebra failed: {error}")
    op_profile, _, error = profiles(op_cfg(cfg), want_sub=False, timeout=300)
    if error or op_profile is None:
        raise RuntimeError(f"opposite algebra failed: {error}")
    if not q_profile == s_profile == op_profile:
        raise AssertionError("OP counterexample found: inspect profiles immediately")
    if len(q_profile) - 1 != 47 or sum(q_profile) != 1_059_840:
        raise AssertionError("known hard-specimen profile regression")

    payload = {
        "schema": "asymmetric_e8_grid_deletion_certificate_v1",
        "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "command": (
            "bash tools/uv-run python experiments/incidence-op/"
            "asymmetric_e8_grid_deletion_certificate.py"
        ),
        "conventions": (
            "right modules; FAC uses quotients of arbitrary finite direct sums; "
            "SUB uses complete joint kernels; opposite reverses all arrows and paths"
        ),
        "parent_finite_type_certificate": {
            "poset": "[2] x [4] product poset",
            "point_order": [list(point) for point in
                            [(row, column) for row in range(2) for column in range(4)]],
            "tits_gram": gram,
            "leading_principal_minors": leading_minors,
            "sylvester_positive_definite": True,
            "determinant": leading_minors[-1],
            "interpretation": (
                "The parent incidence Tits form is positive definite (the even "
                "unimodular rank-eight E8 lattice). It is crown-free, hence its "
                "incidence algebra is representation finite; deleting a point "
                "preserves finite type by Loupias subtraction."
            ),
        },
        "deleted_point": [0, 2],
        "points": [list(point) for point in points],
        "presentation": cfg,
        "relation_intervals_by_vertex_index": relation_intervals,
        "relation_note": (
            "All saturated paths in every interval are equated; five emitted "
            "binomials include consequences of the three minimal square relations."
        ),
        "non_self_dual_witness": {
            "unique_minimum_vertex": 0,
            "unique_maximum_vertex": 6,
            "undirected_hasse_degrees": [2, 3, 2, 2, 3, 2, 2],
            "degrees_of_upper_covers_of_minimum": [3, 2],
            "degrees_of_lower_covers_of_maximum": [2, 2],
            "reason": (
                "Any order anti-isomorphism sends the unique minimum to the "
                "unique maximum and preserves undirected Hasse degrees, but "
                "their adjacent-cover degree multisets differ."
            ),
        },
        "indecomposable_count": len(q_profile) - 1,
        "closed_state_count": sum(q_profile),
        "Q_profile_A": q_profile,
        "S_profile_A": s_profile,
        "Q_profile_A_op": op_profile,
        "triple_profile_equal": True,
        "profile_palindromic": q_profile == list(reversed(q_profile)),
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Asymmetric seven-point E8-grid deletion certificate",
        "",
        f"Date: {payload['created_at']}",
        "",
        f"Command: `{payload['command']}`",
        "",
        "The specimen is the induced subposet of `[2] x [4]` obtained by",
        "deleting `(0,2)`. It is not self-dual: the Hasse degrees of the two",
        "upper covers of its unique minimum are `{3,2}`, whereas those of the",
        "two lower covers of its unique maximum are `{2,2}`. The parent Tits",
        "Gram matrix has leading principal",
        f"minors `{leading_minors}`, hence is positive definite with determinant",
        "one; Loupias subtraction certifies finite type for the deletion.",
        "",
        f"The generated incidence presentation has `{len(cfg['arrows'])}` Hasse",
        f"arrows and `{len(cfg['bi'])}` path-equality relations. QPA over `GF(2)`",
        f"finds `{len(q_profile) - 1}` indecomposables. Exact Horn enumeration gives",
        f"`{sum(q_profile):,}` closed states and verifies coefficientwise",
        "",
        "```text",
        "R_Q(A;q) = R_S(A;q) = R_Q(A^op;q).",
        "```",
        "",
        f"The common coefficient list is `{q_profile}`.",
        "",
        "It is not palindromic. Thus this hard positive test cannot be explained",
        "by rank reversal inside one closure lattice. It is evidence only, not a",
        "proof of Incidence OP.",
    ]
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
