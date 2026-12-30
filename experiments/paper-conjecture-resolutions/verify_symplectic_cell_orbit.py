"""Verify the explicit X(2,6) cell/orbit discrepancy by polynomial identities.

This checks supplied matrices, not a search or a module-category implementation.
The argument excluding every symplectic automorphism is in the linked note.
"""

import argparse
import json
import platform
from itertools import combinations
from datetime import datetime, timezone
from pathlib import Path

import sympy as s


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--write-example", action="store_true")
    args = parser.parse_args()
    if args.write_example:
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps({
            "N": 6, "k": 2,
            "K": [[5, 6], [5, 6], [5, 6], [4, 6], [5, 6], [4, 6]],
            "J": [[5, 6], [5, 6], [5, 6], [5, 6], [5, 6], [4, 6]],
            "chain_sources": [5, 1],
        }, indent=2) + "\n")
    cert = json.loads(args.certificate.read_text())
    assert (cert["N"], cert["k"]) == (6, 2)
    assert cert["chain_sources"] == [5, 1]
    n = 6
    eye = s.eye(n)
    zero = s.zeros(n)
    T = s.zeros(n)
    omega = s.zeros(n)
    for j in range(n):
        omega[j, n - 1 - j] = (-1) ** j
        if j < n - 1:
            T[j + 1, j] = 1

    def vanishes(matrix):
        return all(s.expand(x) == 0 for x in matrix)

    def basis(pattern):
        assert len(pattern) == n
        for pair in pattern:
            assert len(pair) == 2 and len(set(pair)) == 2
            assert all(1 <= j <= n for j in pair)
        return [eye[:, [j - 1 for j in pair]] for pair in pattern]

    K, J = basis(cert["K"]), basis(cert["J"])
    for pattern in (cert["K"], cert["J"]):
        for i, pair in enumerate(pattern):
            assert all(j == n or j + 1 in pattern[(i + 1) % n] for j in pair)
    for point in (K, J):
        assert all(vanishes(point[i].T * omega * point[-i % n]) for i in range(n))

    def shift(p):
        matrices = [s.zeros(n) for _ in range(n)]
        for i in range(n):
            for j in range(1, n):
                if (i - j) % n == p:
                    matrices[i][j, j - 1] = 1
        return matrices

    X, Y = map(shift, cert["chain_sources"])
    a, b, t = s.symbols("a b t")
    g = [eye + a * X[i] + b * Y[i] for i in range(n)]
    for i in range(n):
        assert g[i].det() == 1
        assert vanishes(g[(i + 1) % n] * T - T * g[i])
        assert vanishes((g[i] - eye) ** 2)
        assert vanishes((g[i].T * omega * g[-i % n] - omega).subs(b, a))
    V = list(K)
    V[3] = s.Matrix.hstack(eye[:, 3] + a * eye[:, 4], eye[:, 5])
    V[5] = s.Matrix.hstack(eye[:, 3] + b * eye[:, 4], eye[:, 5])
    assert all(s.expand((g[i] * K[i])[list(rows), :].det()
                        - V[i][list(rows), :].det()) == 0
               for i in range(n) for rows in combinations(range(n), 2))
    assert all(vanishes(V[i].T * omega * V[-i % n]) for i in range(n))

    # Universal lower-triangular arrow-compatible matrices. Column j is
    # the shifted first column at vertex i-j+1 (indices j here are zero-based).
    z = [[s.Symbol(f"z_{i}_{r}") for r in range(n)] for i in range(n)]
    A = [s.Matrix(n, n, lambda r, j: z[(i - j) % n][r - j]
                  if r >= j else 0) for i in range(n)]
    assert all(vanishes(A[(i + 1) % n] * T - T * A[i]) for i in range(n))
    obstruction = (A[3][:, 3].T * omega * A[3][:, 1])[0]
    assert s.expand(obstruction - (A[3][4, 3] * A[5][3, 3]
                                  - A[3][3, 3] * A[5][4, 3])) == 0
    # With nonzero diagonal entries, obstruction=0 forces a=b.
    assert s.expand((g[3][:, 3].T * omega * g[3][:, 1])[0]) == a - b

    curve = list(K)
    curve[3] = s.Matrix.hstack(t * eye[:, 3] + eye[:, 4], eye[:, 5])
    assert all(curve[i].subs(t, 0) == J[i] for i in range(n))
    assert all(vanishes(curve[i].T * omega * curve[-i % n]) for i in range(n))
    assert curve[3][[4, 5], :].det() == 1  # rank two at every parameter
    for i in range(n):
        assert curve[(i + 1) % n].row_join(T * curve[i]).rank() == 2
    assert curve[3] == (g[3] * K[3]).subs({a: 1 / t, b: 0}) * s.diag(t, 1)
    assert J[3].row_join(J[5]).rank() == 3  # J is outside V_3=V_5

    print(json.dumps({
        "status": "passed",
        "date": datetime.now(timezone.utc).isoformat(),
        "agent": "/root", "python": platform.python_version(), "sympy": s.__version__,
        "certificate": str(args.certificate),
        "scope": "Exact polynomial identities over Q[a,b,t], interpreted over C; N=6,k=2",
        "cell_dimension": 2, "coordinate_symplectic_orbit_dimension": 1,
        "orbit_identification_refuted": True,
        "formal_cell_closure_conjecture_refuted": False,
    }, indent=2))


if __name__ == "__main__":
    main()
