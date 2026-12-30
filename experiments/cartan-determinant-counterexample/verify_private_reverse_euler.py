"""Check the rank-one private corrections and four signed determinants over Q.

Historical matrix replay. The sixth leaf row used below was superseded.
For physical Euler determinants use verify_ordered_euler_corrections.py.
"""

import json
import sympy as sp


def certificate(mask, j_rows, triples):
    identity = sp.eye(5)
    zero = sp.zeros(5)
    F = sp.Matrix(5, 5, lambda i, j: 1 if i < j else 0)
    A = 3 * F + 2 * F.T
    J = sp.Matrix(j_rows)
    assert all(J[i, i] == 2 for i in range(5))
    assert all(
        0 <= J[i, j] <= (3 if i < j else 6)
        for i in range(5)
        for j in range(5)
        if i != j
    )
    private = [
        (i, j, p) for i in range(5) for j in range(5) for p in range(int(A[i, j]))
    ]
    right = [F + F.T, F, F]
    left = [2 * F + 4 * F.T, 2 * F + 4 * F.T, 2 * F + 3 * F.T]
    swaps = []
    for bit, (i, j) in enumerate((i, j) for i in range(5) for j in range(i)):
        if (mask >> bit) & 1:
            left[0][i, j] -= 1
            left[2][i, j] += 1
            swaps.append([i + 1, j + 1])
    counts = {}
    D = sp.zeros(5)
    U = sp.zeros(5)
    for i1, j1, k1, n in triples:
        i, j, k = i1 - 1, j1 - 1, k1 - 1
        assert all(0 <= t < 5 for t in (i, j, k)) and len({i, j, k}) == 3
        assert (i, j, k) not in counts and 0 < n <= A[i, j]
        counts[i, j, k] = n
        D[i, k] += n
        U[j, k] += n
    # Each private input D B0 acts by +1; D K acts by -1 on all its exits.
    h = sp.zeros(30, len(private))
    exits = sp.zeros(len(private), 30)
    for t, (i, j, p) in enumerate(private):
        h[i, t] = 1
        h[15 + j, t] = -1
        h[20 + j, t] = -1
        exits[t, i] = 2
        exits[t, j] = -1
        for k in range(5):
            if p < counts.get((i, j, k), 0):
                exits[t, k] = 1
    contraction = sp.Matrix(
        [
            [-10, 3, 1, 2, 2, 2],
            [-5, 1, 0, 1, 1, 1],
            [1, 0, 0, 0, 0, 0],
            [-14, 3, 0, 3, 2, 2],
            [-14, 3, 0, 2, 3, 2],
            [-14, 3, 0, 2, 2, 3],
        ]
    )
    pairing = sp.kronecker_product(contraction, identity)

    def block_incidence(v, leaf_blocks):
        return sp.BlockMatrix(
            [
                [v, zero, zero, *right],
                [zero, J, zero, zero, zero, zero],
                [zero] * 6,
                *[[a] + [zero] * 5 for a in leaf_blocks],
            ]
        ).as_explicit()

    initial = block_incidence(2 * identity + A, left)
    row_sums = sp.diag(*[sum(A.row(i)) for i in range(5)])
    col_sums = sp.diag(*[sum(A.col(i)) for i in range(5)])
    v = 2 * identity + 2 * A - 2 * row_sums - D
    reverse = 2 * A.T - col_sums + U
    effective = [left[0] + reverse, left[1] + reverse, left[2]]
    old = block_incidence(v, effective)
    assert old == initial - h * exits
    large = sp.BlockMatrix(
        [[sp.eye(30) + initial * pairing, h], [exits * pairing, sp.eye(len(private))]]
    ).as_explicit()
    full = sp.eye(30) + old * pairing
    L = sum(effective, zero)
    R = sum(right, zero)
    z = identity - 4 * R
    w = v + R - sum((r * leaf for r, leaf in zip(right, effective, strict=True)), zero)
    reduced = sp.BlockMatrix(
        [
            [z, zero, w],
            [-5 * J, identity + J, -J * L],
            [10 * identity, -3 * identity, identity + 2 * L],
        ]
    ).as_explicit()
    minors = [int(reduced[:k, :k].det(method="domain-ge")) for k in range(1, 16)]
    c = identity - L + 5 * z.inv() * w
    small = (J - 2 * identity) * c + 3 * identity
    ds = [
        large.det(method="domain-ge"),
        full.det(method="domain-ge"),
        minors[-1],
        z.det() * small.det(method="domain-ge"),
    ]
    assert ds == [-1] * 4, ds
    return dict(
        mask=mask,
        leaf_swaps=swaps,
        J=J.tolist(),
        optional_arrows=triples,
        optional_arrow_total=sum(counts.values()),
        D=D.tolist(),
        U=U.tolist(),
        V00=v.tolist(),
        extra_per_L4_L5=reverse.tolist(),
        signed_determinants_80_30_15_5=list(map(int, ds)),
        order15_leading_minors=minors,
        order5_prefactor=int(z.det()),
        order5_raw=str(small.det(method="domain-ge")),
    )


if __name__ == "__main__":
    import sys
    print("Historical matrix only. Corrected Euler determinants: verify_ordered_euler_corrections.py", file=sys.stderr)
    connectors = [
        [2, 1, 0, 0, 0],
        [1, 2, 0, 1, 1],
        [0, 0, 2, 1, 0],
        [1, 2, 0, 2, 0],
        [1, 0, 1, 1, 2],
    ]
    optional = [
        [1, 2, 3, 1],
        [1, 2, 5, 1],
        [1, 3, 2, 1],
        [1, 3, 4, 1],
        [1, 3, 5, 1],
        [1, 4, 2, 1],
        [1, 4, 3, 1],
        [1, 4, 5, 1],
        [1, 5, 2, 1],
        [1, 5, 4, 2],
        [2, 1, 3, 1],
        [2, 1, 4, 1],
        [2, 4, 1, 2],
        [2, 5, 4, 2],
        [3, 1, 4, 2],
        [3, 4, 2, 1],
        [3, 5, 4, 2],
        [4, 1, 3, 1],
        [4, 2, 1, 1],
        [4, 2, 3, 2],
        [4, 2, 5, 2],
        [4, 5, 1, 1],
        [4, 5, 3, 1],
        [5, 1, 2, 1],
        [5, 1, 3, 1],
        [5, 1, 4, 2],
        [5, 2, 3, 1],
        [5, 2, 4, 1],
        [5, 3, 2, 1],
        [5, 4, 2, 1],
    ]
    result = certificate(16, connectors, optional)
    assert result["order15_leading_minors"][-3:] == [-4451195981, -4831427465, -1]
    print(json.dumps(result, default=int, indent=2))
