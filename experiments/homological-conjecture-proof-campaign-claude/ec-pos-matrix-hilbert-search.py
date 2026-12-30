"""Bounded search for the numerical statement (POS) behind (EC-Koszul).

P(t) = I + sum_{k>=1} (-1)^k P_k t^k, P_k >= 0 entrywise integer matrices,
(P_1)_{00} >= 1 (loop at vertex 0).  Q = P^{-1} = sum Q_n t^n.
Look for cases with Q_n >= 0 for all n <= N and (Q_n)_{00} = 0 for
n0 < n <= N (corner polynomial of degree n0 <= N - MARGIN).

Usage: python pos_search.py r deg maxentry N
"""
import itertools
import sys


def search(r, deg, maxentry, N, margin=8):
    vals = range(maxentry + 1)
    nent = r * r
    found = []
    total = 0
    # enumerate P_1..P_deg as flat tuples
    for flat in itertools.product(vals, repeat=nent * deg):
        Pk = []
        for k in range(deg):
            m = [list(flat[k * nent + i * r:(k * nent) + (i + 1) * r]) for i in range(r)]
            Pk.append(m)
        if Pk[0][0][0] < 1:
            continue
        total += 1
        # Q_0 = I
        Q = [[[1 if i == j else 0 for j in range(r)] for i in range(r)]]
        ok = True
        for n in range(1, N + 1):
            Qn = [[0] * r for _ in range(r)]
            for k in range(1, min(deg, n) + 1):
                sign = 1 if (k % 2 == 1) else -1  # (-1)^{k+1}
                Pm = Pk[k - 1]
                Qprev = Q[n - k]
                for i in range(r):
                    for j in range(r):
                        s = 0
                        for l in range(r):
                            s += Pm[i][l] * Qprev[l][j]
                        Qn[i][j] += sign * s
            for i in range(r):
                for j in range(r):
                    if Qn[i][j] < 0:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                break
            Q.append(Qn)
        if not ok:
            continue
        corner = [Q[n][0][0] for n in range(N + 1)]
        # last nonzero index
        last = max(i for i, c in enumerate(corner) if c != 0)
        if last <= N - margin:
            found.append((Pk, corner[: last + 1]))
    return total, found


if __name__ == "__main__":
    r, deg, maxentry, N = (int(x) for x in sys.argv[1:5])
    total, found = search(r, deg, maxentry, N)
    print(f"r={r} deg={deg} maxentry={maxentry} N={N}: tested {total} cases, "
          f"{len(found)} with nonneg inverse and polynomial corner")
    for Pk, corner in found[:50]:
        print("P_k =", Pk, " corner Q_00 coeffs =", corner)
