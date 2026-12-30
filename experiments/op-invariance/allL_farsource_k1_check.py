"""Machine verification for Proposition FS-L (note
2026-07-13-0345-claude-farsource-allL-k1-bilinear-proved.md): the q=1
far-source bilinear identity for all-L overlaps, one-step direct extension,
against all inverse lines.  Verifies at e=4 (LLL overlap, fresh territory):
 - product-state structure |L_Q(overlap)| = 5! = 120... wait: (e+1)! = 120?
   e=4: prod_j (j+1) = 2*3*4*5 = 120. yes.
 - transfer-model prediction for f_dir vs machine;
 - bilinear identity vs one- and two-step inverse lines;
 - E[h] = e+1 = 5.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, "<local-path>")
from s2iprime_fiber_sweep import enumerate_line  # noqa: E402


def state_table(k, ext, e, ov, direct=True):
    nv = k + e
    senses = list(ext) + [direct] + list(ov)
    LQ_W, supp_W, _ = enumerate_line(nv, senses)
    LQ_l, supp_l, _ = enumerate_line(e, list(ov))
    ov_lo = k
    fibers = {}
    for C in LQ_W:
        E = frozenset(
            (supp_W[m][0] - ov_lo, supp_W[m][1] - ov_lo)
            for m in C
            if supp_W[m][0] >= ov_lo
        )
        fibers[E] = fibers.get(E, 0) + 1
    states = {frozenset(supp_l[m] for m in E) for E in LQ_l}
    return fibers, states


def thresholds(E, e):
    """t_j = min{i : [i,j] in E} (infinity -> 0 marker as None)."""
    t = {}
    for j in range(1, e + 1):
        present = [lo for (lo, hi) in E if hi == j - 1]
        t[j] = (min(present) + 1) if present else None  # 1-based or None=inf
    return t


def model_fdir_k1(E, e):
    """Transfer model: h_1 = 2; column j = 2..e:
    x_j = F if t_j == 1, A if t_j == 2, else U;
    h_j = 2*h_{j-1} if A; h_{j-1} if U; h_{j-1}+1 if F.
    f_dir = 1 + h_e."""
    t = thresholds(E, e)
    h = 2
    for j in range(2, e + 1):
        tj = t[j]
        if tj == 1:
            h = h + 1
        elif tj == 2:
            h = 2 * h
    return 1 + h


def main():
    e = 4
    ov = [False, False, False]  # LLL
    fib_d1, states = state_table(1, [], e, ov, direct=True)
    fib_i1, _ = state_table(1, [], e, ov, direct=False)
    fib_i2, _ = state_table(2, [True], e, ov, direct=False)
    assert len(states) == 120, len(states)

    # model check
    bad = 0
    for E in states:
        if fib_d1.get(E, 0) != model_fdir_k1(E, e):
            bad += 1
            print("MODEL MISMATCH", sorted(E), fib_d1.get(E, 0), model_fdir_k1(E, e))
    print(f"model check: {'PASS' if bad == 0 else f'{bad} FAILURES'} over {len(states)} states")

    # E[h] = e+1?
    tot_h = sum(fib_d1.get(E, 0) - 1 for E in states)
    print(f"E[h] = {tot_h/len(states)} (predicted {e+1})")

    # inverse factorization: f_i depends only on {j : t_j = 1}?
    from collections import defaultdict
    sig_map = defaultdict(set)
    for E in states:
        t = thresholds(E, e)
        sig = tuple(sorted(j for j in t if t[j] == 1))
        sig_map[sig].add((fib_i1.get(E, 0), fib_i2.get(E, 0)))
    inv_ok = all(len(v) == 1 for v in sig_map.values())
    print(f"inverse factorization: {'PASS' if inv_ok else 'FAIL'}")

    # bilinear identities
    P = len(states)
    for name, fi in (("i1", fib_i1), ("i2", fib_i2)):
        lhs = sum(fib_d1.get(E, 0) * fi.get(E, 0) for E in states)
        Nd = sum(fib_d1.get(E, 0) for E in states)
        Ni = sum(fi.get(E, 0) for E in states)
        ok = lhs * P == Nd * Ni
        print(f"pairing d1x{name}: {lhs} vs {Nd}*{Ni}/{P} = {Nd*Ni/P} {'OK' if ok else 'FAIL'}")
    print(f"N_d = {sum(fib_d1.get(E,0) for E in states)} (predicted (e+2)! = 720)")


def cov_check_k23():
    """Empirical support for the general-k conjecture (note, section 6.1):
    at e=3 'LL', the k=2 and k=3 direct fibers are uncorrelated with EVERY
    F-indicator product (not only the geometric weights)."""
    e = 3
    ov = [False, False]
    fib_d2, states = state_table(2, [True], e, ov, direct=True)
    fib_d3, _ = state_table(3, [True, True], e, ov, direct=True)

    def tvec(E):
        t = []
        for j in range(1, e + 1):
            present = [lo for (lo, hi) in E if hi == j - 1]
            t.append((min(present) + 1) if present else None)
        return t

    P = len(states)
    ok_all = True
    for name, fib in (("d2", fib_d2), ("d3", fib_d3)):
        Ed = sum(fib.get(E, 0) for E in states) / P
        for S in [(1,), (2,), (3,), (1, 2), (1, 3), (2, 3), (1, 2, 3)]:
            lhs = sum(fib.get(E, 0) * all(tvec(E)[j - 1] == 1 for j in S)
                      for E in states) / P
            rhs = Ed * sum(all(tvec(E)[j - 1] == 1 for j in S)
                           for E in states) / P
            if abs(lhs - rhs) > 1e-9:
                ok_all = False
                print(f"{name} S={S}: COV NONZERO {lhs} vs {rhs}")
        print(f"{name}: uncorrelated with all F-indicator products: {ok_all}")
    return ok_all


if __name__ == "__main__":
    main()
    cov_check_k23()
