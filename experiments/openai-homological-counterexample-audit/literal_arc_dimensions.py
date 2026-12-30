"""Exact dimensions of the literal OpenAI ARC algebra Lambda and module Z.

Source: openai/math adc7f1241b42e322a6451854ab7e4b4c146bf78a,
preprints/An-explicit-counterexample-to-the-Auslander-Reiten-conjecture-
September-23-2026/build.  The recipe followed literally:

  C (03-algebra.tex, alg:C-corners), T = C ⋉ DC, A = T ⊗ T, R = A^e,
  P_n = T ⊗_I r^{⊗_I n} ⊗_I T (alg:bar), K = Cone(p) ⊗ Cone(p),
  C_1 = coker(K_2 -> K_1) (Lemma cone:finite, branch:Y),
  Sigma_R M = coker(M -> Hom_k(R,M)) (branch:finite-embedding),
  Y = Sigma_R^4 C_1, Q = R ⊗_k Y,
  0 -> F -> U_1 ⊕ U_2 ⊕ Q -> Y -> 0 (branch:finite-fiber),
  Lambda = [[A,0],[F,A]],
  Z = (X, (FX ⊕ Q_X)/X, iota) (conv:finite-module).

Only dimensions are computed; they do not depend on the lifts g_i, on p, or
on the map v_0.  The embedding X -> Q_X is not fixed by the paper; both the
injective envelope A(f⊗f) and the coinduction Hom_k(A,X) are reported.

For a bimodule M projective on the right, ev(M) = dim_k (M ⊗_A X), where
X = s ⊗ s is the simple at f⊗f.  Every sequence used splits on the right,
so ev is additive along it.

Run from the repository root:
  uv run python experiments/openai-homological-counterexample-audit/literal_arc_dimensions.py [out.json]
"""

from __future__ import annotations

import json
import sys
from itertools import product

V = ("e", "f")

# Basis of C by corner (left idempotent first), from alg:C-corners.
C_CORNERS = {
    ("e", "e"): ["e", "x", "y", "z"],
    ("e", "f"): ["u", "v"],
    ("f", "e"): ["t", "j"],
    ("f", "f"): ["f", "n"],
}
IDEMPOTENTS = {"e", "f"}


def letters_of_T():
    """The twenty letters of T with (left, right) vertices and radical flag.

    The dual of a corner iCj lies in jLi (proof of Lemma alg:T)."""
    out = []
    for (a, b), basis in C_CORNERS.items():
        for w in basis:
            out.append((w, a, b, w not in IDEMPOTENTS))
            out.append((w.upper(), b, a, True))
    return out


def corner_matrix(letters, radical_only):
    m = [[0, 0], [0, 0]]
    for _, a, b, rad in letters:
        if rad or not radical_only:
            m[V.index(a)][V.index(b)] += 1
    return m


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)]
            for i in range(2)]


def bar_dims(DT, M, nmax):
    """dim P_n and ev_T(P_n) = dim P_n ⊗_T s for 0 <= n <= nmax."""
    dims, evs = [], []
    W = DT  # T ⊗_I r^{⊗n}
    for _ in range(nmax + 1):
        full = matmul(W, DT)
        dims.append(sum(sum(row) for row in full))
        evs.append(sum(W[i][V.index("f")] for i in range(2)))
        W = matmul(W, M)
    return dims, evs


def bar_dims_by_words(letters, nmax):
    """Independent count: composable words a0[a1|...|an]a_{n+1}."""
    T = [(a, b) for _, a, b, _ in letters]
    r = [(a, b) for _, a, b, rad in letters if rad]
    dims, evs = [], []
    for n in range(nmax + 1):
        d = ev = 0
        for mid in product(r, repeat=n):
            ok = all(mid[i][1] == mid[i + 1][0] for i in range(n - 1))
            if not ok:
                continue
            for first in T:
                if n and first[1] != mid[0][0]:
                    continue
                link = mid[-1][1] if n else first[1]
                for last in T:
                    if last[0] == link:
                        d += 1
                if link == "f":
                    ev += 1
        dims.append(d)
        evs.append(ev)
    return dims, evs


def main():
    letters = letters_of_T()
    DT = corner_matrix(letters, radical_only=False)
    M = corner_matrix(letters, radical_only=True)
    assert len(letters) == 20 and sum(map(sum, DT)) == 20
    assert DT == [[8, 4], [4, 4]] and M == [[7, 4], [4, 3]]

    nmax = 6
    pdim, pev = bar_dims(DT, M, nmax)
    wdim, wev = bar_dims_by_words(letters, 3)
    assert pdim[:4] == wdim and pev[:4] == wev, (pdim, wdim, pev, wev)

    dimT = 20
    dimA = dimT ** 2
    dimR = dimA ** 2
    evA = 1

    # Tensor-product resolution P^tot of A over R.
    tot = [sum(pdim[i] * pdim[n - i] for i in range(n + 1)) for n in range(nmax + 1)]
    tot_ev = [sum(pev[i] * pev[n - i] for i in range(n + 1)) for n in range(nmax + 1)]

    # Omega_n = im(P^tot_n -> P^tot_{n-1}) = coker(P^tot_{n+1} -> P^tot_n), n >= 1.
    om, om_ev = [dimA], [evA]
    for n in range(1, nmax + 1):
        om.append(tot[n - 1] - om[n - 1])
        om_ev.append(tot_ev[n - 1] - om_ev[n - 1])
    assert all(x > 0 for x in om) and all(x > 0 for x in om_ev)

    # C_1 is filtered by Omega_1, Omega_3^2, Omega_5 (Lemma cone:finite, N=1).
    c1 = om[1] + 2 * om[3] + om[5]
    c1_ev = om_ev[1] + 2 * om_ev[3] + om_ev[5]
    k1 = tot[1] + 2 * tot[3] + tot[5]
    k2 = tot[2] + 2 * tot[4] + tot[6]

    # Four coinductions Sigma_R M = coker(M -> Hom_k(R,M)).
    sig, sig_ev = [c1], [c1_ev]
    for _ in range(4):
        d, e = sig[-1], sig_ev[-1]
        sig.append((dimR - 1) * d)
        sig_ev.append(dimA * d - e)  # ev(R) = dim A ⊗ X = 400
    y, y_ev = sig[-1], sig_ev[-1]
    assert y == (dimR - 1) ** 4 * c1

    # F = ker(U_1 ⊕ U_2 ⊕ R⊗Y -> Y).
    dimF = 2 * dimA + dimR * y - y
    evF = 2 * evA + dimA * y - y_ev
    dimLambda = 2 * dimA + dimF
    assert dimLambda == 4 * dimA + (dimR - 1) ** 5 * c1

    # Z = (X, Y_Z, iota), Y_Z = (FX ⊕ Q_X)/X.
    env = sum(DT[i][V.index("f")] for i in range(2)) ** 2  # A(f⊗f)
    assert env == 64
    dimZ_envelope = 1 + (evF + env - 1)
    dimZ_coind = 1 + (evF + dimA - 1)

    out = {
        "source": "openai/math adc7f1241b42e322a6451854ab7e4b4c146bf78a",
        "T_corners_eTe_eTf_fTe_fTf": [DT[0][0], DT[0][1], DT[1][0], DT[1][1]],
        "rad_T_corners": [M[0][0], M[0][1], M[1][0], M[1][1]],
        "dim_P_n": pdim,
        "dim_P_n_tensor_s": pev,
        "dim_Ptot_n": tot,
        "ev_Ptot_n": tot_ev,
        "dim_Omega_n": om,
        "ev_Omega_n": om_ev,
        "dim_K1": k1,
        "dim_K2": k2,
        "dim_C1": c1,
        "ev_C1": c1_ev,
        "dim_Sigma_R^i_C1": sig,
        "ev_Sigma_R^i_C1": sig_ev,
        "dim_Y": y,
        "dim_F": dimF,
        "dim_FX": evF,
        "dim_Lambda": dimLambda,
        "dim_Lambda_formula": "1600 + 159999^5 * %d" % c1,
        "dim_Z_with_injective_envelope_A(f⊗f)": dimZ_envelope,
        "dim_Z_with_Hom_k(A,X)": dimZ_coind,
    }
    text = json.dumps(out, indent=2, ensure_ascii=False)
    print(text)
    for key in ("dim_C1", "dim_Lambda", "dim_FX",
                "dim_Z_with_injective_envelope_A(f⊗f)"):
        print(f"{key}: {out[key]:.6e}  ({len(str(out[key]))} digits)")
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", encoding="utf-8") as fh:
            fh.write(text + "\n")


if __name__ == "__main__":
    main()
