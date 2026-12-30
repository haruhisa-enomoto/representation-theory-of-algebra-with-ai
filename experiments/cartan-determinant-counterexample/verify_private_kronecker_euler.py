"""Verify a five-component Euler determinant with four or three parallel old uppers.

Historical matrix replay. The sixth leaf row used below was superseded.
For physical Euler determinants use verify_ordered_euler_corrections.py.
"""

import json

import sympy as s


def verify(connector_rows, outgoing_rows):
    eye = s.eye(5)
    zero = s.zeros(5)
    upper = s.Matrix(5, 5, lambda row, column: 1 if row < column else 0)
    lower = upper.T
    right = [upper + lower, upper, upper]
    left = [2 * upper + 4 * lower, 2 * upper + 4 * lower, 2 * upper + 3 * lower]
    connectors = s.Matrix(connector_rows)
    outgoing = s.Matrix(outgoing_rows)
    assert all(
        0 <= connectors[i, j] <= (3 if i < j else 6)
        for i in range(5)
        for j in range(5)
        if i != j
    )
    assert all(connectors[i, i] == 2 for i in range(5))

    # One private middle for every upper brick beyond the first.
    private = 3 * upper + 2 * lower
    row_sums = [sum(private.row(i)) for i in range(5)]
    extra = 2 * private - 2 * s.diag(*row_sums) - outgoing
    assert all(
        0 <= outgoing[i, k] <= row_sums[i] - private[i, k]
        for i in range(5)
        for k in range(5)
        if k != i
    )
    assert all(outgoing[i, i] == 0 for i in range(5))
    # Packet-reduced pairings: columns X, S, P_o, L4, L5, L6;
    # rows DX, DT, DZ, DL4, DL5, DL6.
    contraction = s.Matrix(
        [
            [-10, 3, 1, 2, 2, 2],
            [-5, 1, 0, 1, 1, 1],
            [1, 0, 0, 0, 0, 0],
            [-14, 3, 0, 3, 2, 2],
            [-14, 3, 0, 2, 3, 2],
            [-14, 3, 0, 2, 2, 3],
        ]
    )
    incidence = s.BlockMatrix(
        [
            [2 * eye + extra, zero, zero, *right],
            [zero, connectors, zero, zero, zero, zero],
            [zero] * 6,
            *[[leaf] + [zero] * 5 for leaf in left],
        ]
    ).as_explicit()
    # The three reductions have orders 30, 15 and 5, respectively.
    full = s.eye(30) + incidence * s.kronecker_product(contraction, eye)
    right_sum = sum(right, zero)
    left_sum = sum(left, zero)
    matched_leaves = sum((x * y for x, y in zip(right, left, strict=True)), zero)
    z = eye - 4 * right_sum
    w = 2 * eye + right_sum - matched_leaves + extra
    c = eye - left_sum + 5 * z.inv() * w
    reduced = s.BlockMatrix(
        [
            [z, zero, w],
            [-5 * connectors, eye + connectors, -connectors * left_sum],
            [10 * eye, -3 * eye, eye + 2 * left_sum],
        ]
    ).as_explicit()
    pencil = (connectors - 2 * eye) * c + 3 * eye
    prefactor = z.det()
    raw_det = pencil.det(method="domain-ge")
    det30 = full.det(method="domain-ge")
    minors = [int(reduced[:n, :n].det(method="domain-ge")) for n in range(1, 16)]
    det5 = s.factor(prefactor * raw_det)
    assert det30 == det5 == minors[-1]
    return dict(
        third_old_upper_counts=outgoing.tolist(),
        left_4_6_swaps=[],
        parallel_increasing=4,
        parallel_decreasing=3,
        private_row_sums=row_sums,
        effective_V00=(2 * eye + extra).tolist(),
        H=0,
        N=0,
        K=0,
        M=0,
        J=connectors.tolist(),
        determinant30=det30,
        determinant15=minors[-1],
        determinant5_with_prefactor=det5,
        prefactor5=prefactor,
        raw5=str(raw_det),
        leading15=minors,
    )


if __name__ == "__main__":
    import sys
    print("Historical matrix only. Corrected Euler determinants: verify_ordered_euler_corrections.py", file=sys.stderr)
    connectors = [
        [2, 1, 0, 1, 0],
        [0, 2, 0, 2, 0],
        [0, 0, 2, 1, 1],
        [1, 0, 0, 2, 1],
        [1, 3, 1, 0, 2],
    ]
    outgoing = [
        [0, 1, 1, 0, 0],
        [0, 0, 1, 1, 1],
        [1, 0, 0, 0, 1],
        [2, 2, 3, 0, 5],
        [4, 4, 0, 1, 0],
    ]
    result = verify(connectors, outgoing)
    assert result["determinant30"] == -1
    assert result["leading15"][-3:] == [869344141, 6225660894, -1]
    print(json.dumps(result, default=int, indent=2))
