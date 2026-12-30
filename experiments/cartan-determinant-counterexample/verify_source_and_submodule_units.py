"""Verify the Euler determinants of two ordered five-site source/submodule profiles.

Historical matrix replay. The sixth leaf row used below was superseded.
For physical Euler determinants use verify_ordered_euler_corrections.py.
"""

import json
import sys

import sympy as sp


def certificate(
    name: str,
    source_counts: tuple[int, int],
    submodule_count: int,
    swaps: list[tuple[int, int]],
    connectors: list[list[int]],
    expected_last_three: list[int],
) -> dict:
    """Build the three determinant formulas using one-based sites in the input."""
    upper = sp.Matrix([[int(i < j) for j in range(5)] for i in range(5)])
    lower = upper.T
    identity = sp.eye(5)
    zero = sp.zeros(5)
    source_increasing, source_decreasing = source_counts
    source = source_increasing * upper + source_decreasing * lower
    submodule = submodule_count * upper
    j = sp.Matrix(connectors)

    # The P row and each old source row use one of the available middle paths.
    j_limits = (4 - 1 - source_increasing, 7 - 1 - source_decreasing)
    if 1 + source_increasing + submodule_count > 4:
        raise ValueError(f"{name}: the increasing products require more than four middles")
    for i in range(5):
        for k in range(5):
            if i == k:
                valid = j[i, k] == 2
            else:
                bound = j_limits[0] if i < k else j_limits[1]
                valid = 0 <= j[i, k] <= bound
            if not valid:
                raise ValueError(f"{name}: invalid J entry at ({i + 1}, {k + 1})")

    right = [upper + lower, upper, upper]
    left = [2 * upper + 4 * lower, 2 * upper + 4 * lower, 2 * upper + 3 * lower]
    decreasing_arcs = [(i, k) for i in range(2, 6) for k in range(1, i)]
    if len(set(swaps)) != len(swaps) or not set(swaps) <= set(decreasing_arcs):
        raise ValueError(f"{name}: label swaps must be on distinct decreasing arcs")
    for i, k in swaps:
        left[0][i - 1, k - 1] -= 1
        left[2][i - 1, k - 1] += 1
    swap_mask = sum(1 << decreasing_arcs.index(arc) for arc in swaps)

    # Columns are X, S, P_o, L_4, L_5, L_6. The seventh row contracts D I-bar.
    contractions = sp.Matrix([
        [-10, 3, 1, 2, 2, 2],
        [-5, 1, 0, 1, 1, 1],
        [1, 0, 0, 0, 0, 0],
        [-14, 3, 0, 3, 2, 2],
        [-14, 3, 0, 2, 3, 2],
        [-14, 3, 0, 2, 2, 3],
        [18, -4, 0, -3, -3, -3],
    ])
    incidences = sp.BlockMatrix([
        [2 * identity, zero, zero, *right, zero],
        [source, j, zero, zero, zero, zero, submodule],
        [zero, zero, zero, zero, zero, zero, zero],
        *[[leaf, zero, zero, zero, zero, zero, zero] for leaf in left],
    ]).as_explicit()
    full = sp.eye(30) + incidences * sp.kronecker_product(contractions, identity)
    determinant_30 = full.det(method="domain-ge")

    left_sum = sum(left, zero)
    right_sum = sum(right, zero)
    paired = sum((r * l for r, l in zip(right, left, strict=True)), zero)
    z = identity - 4 * right_sum
    w = 2 * identity + right_sum - paired
    reduced = sp.BlockMatrix([
        [z, zero, w],
        [-5 * j + 18 * submodule, identity + j - 4 * submodule,
         source - j * left_sum + 3 * submodule * left_sum],
        [10 * identity, -3 * identity, identity + 2 * left_sum],
    ]).as_explicit()
    minors = [int(reduced[:n, :n].det(method="domain-ge")) for n in range(1, 16)]

    g = z.inv() * w
    c = identity - left_sum + 5 * g
    c_submodule = left_sum - 4 * identity - 14 * g
    pencil = (j - 2 * identity) * c + 3 * (identity + source) + submodule * c_submodule
    pencil_prefactor = z.det(method="domain-ge")
    pencil_raw = pencil.det(method="domain-ge")
    determinant_5 = pencil_prefactor * pencil_raw

    if not (determinant_30 == minors[-1] == determinant_5 == -1):
        raise ArithmeticError(f"{name}: the three determinant evaluations did not give -1")
    if minors[-3:] != expected_last_three:
        raise ArithmeticError(f"{name}: the last three leading minors differ from the certificate")
    numerator, denominator = pencil_raw.as_numer_denom()
    return {
        "name": name,
        "h_diagonal": [0] * 5,
        "source_S_DX_counts": {"increasing": source_increasing, "decreasing": source_decreasing},
        "submodule_S_D_Ibar_counts": {"increasing": submodule_count, "decreasing": 0},
        "left_4_6_swap_arcs": swaps,
        "swap_mask": swap_mask,
        "j": connectors,
        "j_off_diagonal_bounds": {"increasing": j_limits[0], "decreasing": j_limits[1]},
        "determinants": {"order_30": int(determinant_30), "order_15": minors[-1],
                         "order_5_with_prefactor": int(determinant_5)},
        "order_5_prefactor": int(pencil_prefactor),
        "order_5_raw_determinant": {"numerator": int(numerator), "denominator": int(denominator)},
        "order_15_leading_minors": minors,
        "order_15_last_three_leading_minors": minors[-3:],
    }


def main() -> None:
    profiles = [
        certificate(
            "two_submodule_outputs_on_increasing_arcs", (1, 0), 2,
            [(2, 1), (4, 1), (4, 2)],
            [[2, 1, 1, 0, 0], [1, 2, 0, 1, 1], [0, 0, 2, 0, 1],
             [1, 0, 0, 2, 2], [5, 1, 6, 1, 2]],
            [-21473811897, -1950466399, -1],
        ),
        certificate(
            "two_source_outputs_on_decreasing_arcs", (1, 2), 2,
            [(2, 1), (3, 2)],
            [[2, 1, 2, 1, 0], [0, 2, 1, 0, 0], [1, 0, 2, 0, 1],
             [4, 2, 0, 2, 0], [2, 3, 3, 4, 2]],
            [-17479053405, -2520049089, -1],
        ),
    ]
    print(json.dumps({
        "python": sys.version.split()[0],
        "sympy": sp.__version__,
        "site_numbering": "1 through 5, increasing arcs have i < j",
        "leaf_labels": [4, 5, 6],
        "left_counts_before_swaps": {"increasing": [2, 2, 2], "decreasing": [4, 4, 3]},
        "right_counts": {"increasing": [1, 1, 1], "decreasing": [1, 0, 0]},
        "profiles": profiles,
    }, indent=2))


if __name__ == "__main__":
    print("Historical matrix only. Corrected Euler determinants: verify_ordered_euler_corrections.py", file=sys.stderr)
    main()
