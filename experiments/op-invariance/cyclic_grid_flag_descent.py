"""The flag-descent telescope for claim 23's cyclic grid identity (claim 137).

The identity (op_theorem.tex, "Open problems" item 1; the k >= 2 residue of
claim 23): grids `[0..m_t] x [0..n_t]`, `t in Z/k`, sum over tuples `(C_t)` of
join-closed subsets with cyclic forcing

    i in P_1(C_t), i >= 1  ==>  (i-1, 0) in C_{t+1},

of `prod_t q^{|C_t|} prod_{j in P_2(C_t), j>=1} q^j/[j+1]`, equals
`prod_t Gauss(m_t+n_t+2, m_t+1)`.

Architecture verified here (see the note for proofs):

  transfer:  A_g[alpha, gamma] over P_1-states, Z = tr(prod A),
  w-line:    A_g w = G_g w with w(gamma) = prod_{i in gamma, i>=1} q^i/[i+1]
             (= claim 2-FORCED, proved),
  flag:      W_j = {x : x_{alpha u {l}} = c_l x_alpha for all l < j},
             c_l = q^l/[l+1];  W_0 = V,  W_{m+1} = Q.w  exactly,
  descent:   row_{alpha u {l}}(A) - c_l row_alpha(A)  lies in
             span{ psi_{gamma, l'} : 0 <= l' <= l-1 },
             psi_{gamma, l'} = e*_{gamma u {l'}} - c_{l'} e*_gamma,
  telescope: descent ==> A(W_j) <= W_{j+1} ==> any cyclic product T has
             T^N of rank one on Q.w, spectrum {prod G, 0, ..., 0},
             tr T = prod G  -- the identity.

The descent lemma is the sole unproved input; everything after it is proved
linear algebra.  This script pins, with exact arithmetic at q = 2 and q = 3:

  1. the identity itself on 8 systems (brute force),
  2. spectrum purity of single and mixed transfer products,
  3. the flag description against the joint image chain (dims 2^{m+1-j} - 1),
  4. the descent lemma for all (l, alpha) on grids up to (3, 1),
     WITHOUT the w-functional,
  5. an end-to-end control on a real open-class algebra: the 2-cycle with
     exit tree (n = 15 indecomposables), engine profiles vs prod Gauss.

Usage:
    bash tools/uv-run python experiments/op-invariance/cyclic_grid_flag_descent.py
"""
from __future__ import annotations

import itertools
import json
import time
from fractions import Fraction
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]


# ----------------------------------------------------------------- q-helpers

def qint(k, q):
    return sum(q**i for i in range(k))


def qfact(k, q):
    out = Fraction(1)
    for i in range(1, k + 1):
        out *= qint(i, q)
    return out


def gauss(a_plus_b, a, q):
    return qfact(a_plus_b, q) / (qfact(a, q) * qfact(a_plus_b - a, q))


def cost(l, q):
    return q**l / qint(l + 1, q)


# ------------------------------------------------------------------- model

def join_closed_subsets(m, n):
    points = [(i, j) for i in range(m + 1) for j in range(n + 1)]
    out = []
    for mask in range(1 << len(points)):
        chosen = frozenset(p for b, p in enumerate(points) if mask >> b & 1)
        if all((max(x[0], y[0]), max(x[1], y[1])) in chosen
               for x in chosen for y in chosen):
            out.append(chosen)
    return out


def weight(C, q):
    w = q ** len(C)
    for j in {p[1] for p in C}:
        if j >= 1:
            w *= q**j / qint(j + 1, q)
    return w


def proj1(C):
    return frozenset(p[0] for p in C)


def shift(s):
    return frozenset(i - 1 for i in s if i >= 1)


def subsets(m):
    base = list(range(m + 1))
    return [frozenset(c) for r in range(len(base) + 1)
            for c in itertools.combinations(base, r)]


def w_vec(state, q):
    out = Fraction(1)
    for i in state:
        if i >= 1:
            out *= q**i / qint(i + 1, q)
    return out


def brute_force_z(grids, q):
    k = len(grids)
    families = [join_closed_subsets(m, n) for m, n in grids]
    total = Fraction(0)
    for tup in itertools.product(*families):
        ok = all((i < 1 or (i - 1, 0) in tup[(t + 1) % k])
                 for t in range(k) for i in proj1(tup[t]))
        if ok:
            w = Fraction(1)
            for C in tup:
                w *= weight(C, q)
            total += w
    return total


def transfer_matrix(m_prev, grid, q):
    m, n = grid
    rows, cols = subsets(m_prev), subsets(m)
    idx = {g: c for c, g in enumerate(cols)}
    A = [[Fraction(0)] * len(cols) for _ in rows]
    jc = join_closed_subsets(m, n)
    for r, alpha in enumerate(rows):
        forced = {(i, 0) for i in shift(alpha)}
        if any(i > m for i, _ in forced):
            continue
        for C in jc:
            if forced <= C:
                A[r][idx[proj1(C)]] += weight(C, q)
    return rows, cols, A


# ------------------------------------------------------------ linear algebra

def matmul(A, B):
    n, k, m = len(A), len(B), len(B[0])
    out = [[Fraction(0)] * m for _ in range(n)]
    for i in range(n):
        for t in range(k):
            a = A[i][t]
            if a:
                Bt = B[t]
                for j in range(m):
                    out[i][j] += a * Bt[j]
    return out


def char_poly(A):
    N = len(A)
    coeffs = [Fraction(1)]
    M = [[Fraction(0)] * N for _ in range(N)]
    for k in range(1, N + 1):
        for i in range(N):
            M[i][i] += coeffs[-1]
        M = matmul(A, M)
        coeffs.append(-Fraction(sum(M[i][i] for i in range(N)), k))
    return coeffs


def in_row_span(target, rows):
    basis = []
    for row in rows:
        r = row[:]
        for b in basis:
            piv = next(i for i, x in enumerate(b) if x != 0)
            if r[piv] != 0:
                f = r[piv] / b[piv]
                r = [a - f * c for a, c in zip(r, b)]
        if any(x != 0 for x in r):
            basis.append(r)
    r = target[:]
    for b in basis:
        piv = next(i for i, x in enumerate(b) if x != 0)
        if r[piv] != 0:
            f = r[piv] / b[piv]
            r = [a - f * c for a, c in zip(r, b)]
    return all(x == 0 for x in r)


# ----------------------------------------------------------------- checks

def check_identity(q):
    systems = [[(1, 1)], [(2, 1)], [(1, 1), (1, 1)], [(2, 1), (1, 1)],
               [(2, 2), (1, 1)], [(2, 1), (2, 1)],
               [(1, 1), (1, 1), (1, 1)], [(2, 1), (1, 1), (1, 0)]]
    out = []
    for grids in systems:
        z = brute_force_z(grids, q)
        target = Fraction(1)
        for m, n in grids:
            target *= gauss(m + n + 2, m + 1, q)
        out.append({"grids": grids, "ok": z == target})
    return out


def check_purity(q):
    out = []
    for grid in [(1, 1), (2, 1), (1, 2), (2, 2)]:
        m, n = grid
        G = gauss(m + n + 2, m + 1, q)
        rows, cols, A = transfer_matrix(m, grid, q)
        cp = char_poly(A)
        pure = cp[1] == -G and all(c == 0 for c in cp[2:])
        # w-eigen
        w = [w_vec(g, q) for g in cols]
        eig = all(sum(A[r][c] * w[c] for c in range(len(cols)))
                  == G * w_vec(alpha, q) for r, alpha in enumerate(rows))
        out.append({"grid": grid, "charpoly_pure": pure, "w_eigen": eig})
    for pair in [((1, 1), (2, 1)), ((2, 1), (1, 1)), ((2, 2), (1, 1))]:
        (m1, n1), (m2, n2) = pair
        G1 = gauss(m1 + n1 + 2, m1 + 1, q)
        G2 = gauss(m2 + n2 + 2, m2 + 1, q)
        _, _, A1 = transfer_matrix(m2, (m1, n1), q)
        _, _, A2 = transfer_matrix(m1, (m2, n2), q)
        P = matmul(A1, A2)
        cp = char_poly(P)
        pure = cp[1] == -G1 * G2 and all(c == 0 for c in cp[2:])
        out.append({"grids": pair, "charpoly_pure": pure})
    return out


def check_descent(q, grids):
    out = []
    for grid in grids:
        m, n = grid
        m_prev = m + 1
        rows, cols, A = transfer_matrix(m_prev, grid, q)
        ridx = {s: i for i, s in enumerate(rows)}
        cidx = {s: i for i, s in enumerate(cols)}

        deg0 = all(A[ridx[s | {0}]] == A[ridx[s]] for s in rows if 0 not in s)

        def psi(l):
            vecs = []
            for g in cols:
                if l in g:
                    continue
                v = [Fraction(0)] * len(cols)
                v[cidx[g | {l}]] = Fraction(1)
                v[cidx[g]] = -cost(l, q)
                vecs.append(v)
            return vecs

        ok = True
        for l in range(1, m_prev + 1):
            span = [v for l2 in range(0, l) for v in psi(l2)]
            for alpha in rows:
                if l in alpha:
                    continue
                phiA = [A[ridx[alpha | {l}]][c] - cost(l, q) * A[ridx[alpha]][c]
                        for c in range(len(cols))]
                if not in_row_span(phiA, span):
                    ok = False
                    break
            if not ok:
                break
        out.append({"grid": grid, "level0_exact": deg0, "descent": ok})
    return out


def check_flag_dims(q, max_m, max_n):
    """Joint image chain over all admissible quotient operators."""
    grids = [(m, n) for m in range(1, max_m + 1) for n in range(max_n + 1)]
    ops = {}
    for m_in in range(1, max_m + 1):
        for g in grids:
            rows, cols, A = transfer_matrix(m_in, g, q)
            win = [w_vec(s, q) for s in rows]
            e0 = rows.index(frozenset())
            nzr = [i for i, s in enumerate(rows) if s]
            nzc = [j for j, s in enumerate(cols) if s]
            C = [[A[i][j] - win[i] / win[e0] * A[e0][j] for j in nzc]
                 for i in nzr]
            ops[(m_in, g)] = C
    dims = {m: 2 ** (m + 1) - 1 for m in range(1, max_m + 1)}
    W = {m: [[Fraction(1) if i == j else Fraction(0) for j in range(dims[m])]
             for i in range(dims[m])] for m in dims}
    chain = []
    for level in range(1, max_m + 3):
        nxt = {m: [] for m in dims}
        for (m_in, g), C in ops.items():
            for vec in W[g[0]]:
                nxt[m_in].append([
                    sum(C[i][j] * vec[j] for j in range(len(vec)))
                    for i in range(len(C))])
        W = {}
        for m in nxt:
            basis = []
            for row in nxt[m]:
                r = row[:]
                for b in basis:
                    piv = next(i for i, x in enumerate(b) if x != 0)
                    if r[piv] != 0:
                        f = r[piv] / b[piv]
                        r = [a - f * c for a, c in zip(r, b)]
                if any(x != 0 for x in r):
                    basis.append(r)
            W[m] = basis
        chain.append({m: len(W[m]) for m in sorted(W)})
        if all(len(W[m]) == 0 for m in W):
            break
    predicted = [{m: max(2 ** (m + 1 - j) - 1, 0)
                  for m in range(1, max_m + 1)}
                 for j in range(1, len(chain) + 1)]
    return chain, chain == predicted


def psi_low_window(level, alphabet, omega, forced, q, memo):
    """The low-window sum of the F3 proof (note 2026-07-25-141304)."""
    if level < 0:
        return Fraction(1)
    key = (level, alphabet, omega, forced & ((1 << (level + 1)) - 1))
    if key in memo:
        return memo[key]
    total = Fraction(0)
    n = len(alphabet)
    need_zero = bool(forced >> level & 1)
    for mask in range(1 << n):
        G = [i for i in range(n) if mask >> i & 1]
        if need_zero and (not G or alphabet[G[0]] != 0):
            continue
        if not G:
            total += psi_low_window(level - 1, alphabet, omega, forced, q,
                                    memo)
            continue
        gmin = G[0]
        factor = q ** len(G) * cost(level, q)
        for i in G:
            factor *= omega[i]
        new_alpha = tuple([alphabet[i] for i in range(gmin)]
                          + [alphabet[i] for i in G])
        new_omega = tuple([omega[i] for i in range(gmin)]
                          + [Fraction(1)] * len(G))
        total += factor * psi_low_window(level - 1, new_alpha, new_omega,
                                         forced, q, memo)
    memo[key] = total
    return total


def check_f3_product_formula(q, max_lambda=4, trials=5, seed=11):
    """The product formula that proves F3:
    Psi = prod_{j != 0} (1 + q[lambda+1] omega_j)
          . prod_{i in D} q c_i . prod_{i notin D} (1 + q c_i)."""
    import random
    rng = random.Random(seed)
    for lam in range(max_lambda + 1):
        for _ in range(trials):
            size = rng.randint(1, 4)
            labels = (tuple([0] + sorted(rng.sample(range(1, 9), size - 1)))
                      if size > 1 else (0,))
            omega = tuple([Fraction(1)]
                          + [Fraction(rng.randint(1, 9), rng.randint(1, 9))
                             for _ in range(size - 1)])
            for forced in range(1 << (lam + 1)):
                got = psi_low_window(lam, labels, omega, forced, q, {})
                want = Fraction(1)
                for j, wj in zip(labels, omega):
                    if j != 0:
                        want *= 1 + q * qint(lam + 1, q) * wj
                for i in range(lam + 1):
                    want *= (q * cost(i, q) if forced >> i & 1
                             else 1 + q * cost(i, q))
                if got != want:
                    return False
    return True


def check_algebra_control():
    import qpa
    from subcat.qpa_horn import profiles
    from subcat.qpa_lattice import Closure, enumerate_ind_by_knitting

    P = 3
    quiver = qpa.Quiver(
        ["c0", "c1", "e0", "e1"],
        [("c0", "c1", "a"), ("c1", "c0", "b"), ("c0", "e0", "e"),
         ("e0", "e1", "f")])
    path_algebra = qpa.PathAlgebra(qpa.Field.prime(P), quiver)
    g = path_algebra.generator
    algebra = path_algebra.quotient(
        [g("b") * g("e"), g("a") * g("b") * g("a"), g("b") * g("a") * g("b")])
    inds, complete = enumerate_ind_by_knitting(algebra)
    closure = Closure(inds, P)
    rq, rs = profiles(closure)
    checks = {}
    for qv in (Fraction(2), Fraction(3)):
        target = (gauss(6, 3, qv) * gauss(4, 3, qv) * gauss(3, 2, qv)
                  * gauss(2, 1, qv))
        got_q = sum(c * qv**i for i, c in enumerate(rq))
        got_s = sum(c * qv**i for i, c in enumerate(rs))
        checks[str(qv)] = (got_q == target and got_s == target)
    return {
        "algebra": "2-cycle + exit tree: a: c0->c1, b: c1->c0, e: c0->e0, "
                   "f: e0->e1; I = (be, aba, bab)",
        "ind": len(inds),
        "complete": complete,
        "R_Q": rq,
        "R_S": rs,
        "op_holds": rq == rs,
        "matches_gauss_product": all(checks.values()),
    }


def main() -> None:
    started = time.time()
    payload = {
        "script": "experiments/op-invariance/cyclic_grid_flag_descent.py",
        "claim": "op-invariance:137",
        "per_q": {},
    }
    for q in (Fraction(2), Fraction(3)):
        ident = check_identity(q)
        purity = check_purity(q)
        descent = check_descent(
            q, [(1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2), (3, 1)])
        flag_chain, flag_matches = check_flag_dims(q, max_m=3, max_n=2)
        f3_product = check_f3_product_formula(q)
        payload["per_q"][str(q)] = {
            "f3_product_formula": f3_product,
            "identity_ok": all(r["ok"] for r in ident),
            "identity_scope": [r["grids"] for r in ident],
            "purity": purity,
            "descent": descent,
            "flag_chain_dims": [{str(k): v for k, v in lvl.items()}
                                for lvl in flag_chain],
            "flag_dims_match_2^{m+1-j}-1": flag_matches,
        }
        print(json.dumps({"q": str(q),
                          "identity": all(r["ok"] for r in ident),
                          "purity": all(r.get("charpoly_pure") for r in purity),
                          "w_eigen": all(r.get("w_eigen", True)
                                         for r in purity),
                          "descent": all(r["descent"] and r["level0_exact"]
                                         for r in descent),
                          "flag": flag_matches,
                          "f3_product": f3_product}), flush=True)

    payload["algebra_control"] = check_algebra_control()
    print(json.dumps(payload["algebra_control"]), flush=True)
    payload["seconds"] = round(time.time() - started, 2)

    out = REPO / "data" / "op-invariance" / "cyclic_grid_flag_descent.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2, default=str) + "\n")
    print(json.dumps({"seconds": payload["seconds"], "written": str(out)}))


if __name__ == "__main__":
    main()
