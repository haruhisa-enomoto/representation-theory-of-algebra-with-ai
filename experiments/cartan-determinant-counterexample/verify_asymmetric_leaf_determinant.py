"""Compute the integral Euler determinant for the ordered five-site leaf profile.

Historical matrix replay. The sixth leaf row used below was superseded.
For physical Euler determinants use verify_ordered_euler_corrections.py.
"""

import json
import sys

import sympy as sp


def certificate(
    projective_counts: list[int],
    connectors: list[list[int]],
    *,
    source_on_increasing_edges: bool = False,
    extra_brick_on_increasing_edges: bool = False,
) -> dict:
    upper = sp.Matrix([[int(i < j) for j in range(5)] for i in range(5)])
    lower = upper.T
    identity = sp.eye(5)
    zero = sp.zeros(5)
    source = upper if source_on_increasing_edges else zero
    h = sp.diag(*projective_counts)
    j = sp.Matrix(connectors)
    assert all(0 <= value <= 4 for value in projective_counts)
    assert all(j[i, i] == 2 for i in range(5))
    assert all(0 <= j[i, k] <= 3 for i in range(5) for k in range(5) if i != k)
    right = [upper + lower, upper, upper]
    left = [2 * upper + 4 * lower, 2 * upper + 4 * lower, 2 * upper + 3 * lower]
    extra_brick = upper if extra_brick_on_increasing_edges else zero
    if extra_brick_on_increasing_edges:
        right = [upper, upper, upper]
        left = [2 * upper + 3 * lower, 2 * upper + 3 * lower, 2 * upper + 4 * lower]
    contractions = sp.Matrix([
        [-10, 3, 1, 2, 2, 2],
        [-5, 1, 0, 1, 1, 1],
        [1, 0, 0, 0, 0, 0],
        [-14, 3, 0, 3, 2, 2],
        [-14, 3, 0, 2, 3, 2],
        [-14, 3, 0, 2, 2, 3],
    ])
    multiplicities = sp.BlockMatrix([
        [2 * identity + extra_brick, zero, zero, *right],
        [source, j, zero, zero, zero, zero],
        [zero, zero, h, zero, zero, zero],
        *[[leaf, zero, zero, zero, zero, zero] for leaf in left],
    ]).as_explicit()
    euler = sp.eye(30) + sp.kronecker_product(contractions, identity) * multiplicities
    left_sum = sum(left, zero)
    right_sum = sum(right, zero)
    paired = sum((r * l for r, l in zip(right, left, strict=True)), zero)
    reduced = sp.BlockMatrix([
        [identity + 2 * left_sum + 3 * source, 3 * j, -10 * identity - h],
        [left_sum + source, identity + j, -5 * identity],
        [right_sum * (2 * left_sum + 3 * source) + paired - 2 * identity - extra_brick, 3 * right_sum * j,
         identity - 14 * right_sum],
    ]).as_explicit()
    determinant = int(euler.det(method="domain-ge"))
    minors = [int(reduced[:n, :n].det(method="domain-ge")) for n in range(1, 16)]
    assert determinant == minors[-1] == -1
    record = {
        "source_on_increasing_edges": source_on_increasing_edges,
        "extra_brick_on_increasing_edges": extra_brick_on_increasing_edges,
        "h_diagonal": projective_counts,
        "j": connectors,
        "right_upper_lower_counts": [[int(m[0, 1]), int(m[1, 0])] for m in right],
        "left_upper_lower_counts": [[int(m[0, 1]), int(m[1, 0])] for m in left],
        "matrix_order": euler.rows,
        "determinant": determinant,
        "reduced_leading_minors": minors,
    }
    if extra_brick_on_increasing_edges:
        pivot = identity - 4 * right_sum + right_sum * h
        t = -pivot.inv() * (paired - 2 * identity - extra_brick - right_sum)
        c = identity - left_sum + (5 * identity - h) * t
        small = (identity + j) * c + 3 * (left_sum - 5 * t)
        record["order_five_leading_minors"] = [int(small[:n, :n].det()) for n in range(1, 6)]
        assert record["order_five_leading_minors"][-1] == determinant
    return record


def main() -> None:
    original = certificate([1, 2, 3, 2, 3], [
        [2, 3, 3, 0, 1], [0, 2, 1, 2, 3], [0, 3, 2, 1, 3],
        [1, 1, 0, 2, 1], [1, 2, 0, 0, 2],
    ])
    with_source = certificate([3, 0, 3, 3, 4], [
        [2, 1, 1, 0, 1], [1, 2, 1, 1, 0], [1, 0, 2, 0, 0],
        [1, 0, 1, 2, 2], [1, 0, 0, 1, 2],
    ], source_on_increasing_edges=True)
    extra_brick = certificate([1, 2, 2, 0, 3], [
        [2, 2, 1, 2, 0], [3, 2, 2, 3, 2], [1, 0, 2, 2, 3],
        [1, 2, 2, 2, 2], [1, 3, 2, 0, 2],
    ], extra_brick_on_increasing_edges=True)
    print(json.dumps({
        "python": sys.version.split()[0],
        "sympy": sp.__version__,
        "profiles": [original, with_source, extra_brick],
    }, indent=2))


if __name__ == "__main__":
    print("Historical matrix only. Corrected Euler determinants: verify_ordered_euler_corrections.py", file=sys.stderr)
    main()
