"""Machine verification of the CYCLIC capped realizability theorem
(cyclic capped T1) for cyclic Nakayama algebras Lambda(n,k) = kQ~_n/rad^k.

Statement under test (enumeration thread proof note of 2026-07-12
evening; the cyclic analogue of ledger row 6, proof = same window
adaptation — every comparison lives inside one arc window of length <= k):

  Arcs M(a,j), 1 <= j <= k, top a, socle e = a+j-1 (mod n).
  T <-> beta in {0..k}^n (top-prefix vectors, ledger row 5).
  Column d (= socle vertex d), window t = dist to d in {0..k-1},
  row of distance t is a_t = d - t (mod n):
    E_d = {t : beta_{a_t} >= t+1}          (arc from a_t reaches d),
    t_s(d) = max{t : beta_{a_t} = t}       (CAPPED stopper: the oldest
             premature death; t = 0 is the born-dead newborn; None if no t),
    Z0 column at d = {t in E_d : t < t_s}  (rows younger than the stopper).
  For additive summand-closed Z subset T:
    (T, F_Z) pretorsion with T cap F_Z = Z
       <=>  every Z-column is young-closed in E_d ({t in E_d : t <= t_z})
            and contains the Z0 column.
  Partner count |P_T| = prod_d (1 + c_d), c_d = #{t in E_d : t > t_s}
  (all of E_d if no stopper); #PT(Lambda(n,k)) = sum_beta prod_d (1+c_d).

Checks per (n,k) in SCOPE:
  V1 realizability equivalence for EVERY (T, Z), against the honest
     engine (Theorem A test with F_Z = {Y : t_T(Y) in add Z});
  V3 the box count prod(1+c_d) = engine partner count for every T;
  SUM the sum formula over all beta in {0..k}^n = engine #PT.

Conditional on pretorsion-partner row 1 exactly as the engine is.

Run from repo root:

    uv run python experiments/enumeration/cyclic_box_check.py

Writes data/enumeration/cyclic_box_check_v1.json and
results/enumeration/cyclic_box_check_v1.md.
"""

import json
from itertools import product
from pathlib import Path

from subcat.thinreps import ThinAlgebra, cyclic_nakayama

REPO = Path(__file__).resolve().parents[2]

SCOPE = [(3, 2), (3, 3), (4, 2), (4, 3), (4, 4), (5, 2), (5, 3)]

CONVENTIONS = (
    "GF(2); arcs M(a,j) with 0-based vertices in code, 1 <= j <= k; "
    "column d = socle vertex; t = cyclic distance to d; engine = "
    "subcat.thinreps (Theorem A, strict form)."
)


def analyze(n, k):
    A = ThinAlgebra(cyclic_nakayama(f"cyc{n}_{k}", n, k))
    # ind order from the builder: for a in 0..n-1, j in 1..k
    idx = {(a, j): a * k + (j - 1) for a in range(n) for j in range(1, k + 1)}

    def beta_of(T):
        return [max([j for j in range(1, k + 1) if (T >> idx[(a, j)]) & 1],
                    default=0) for a in range(n)]

    def cols(beta, d):
        E = [t for t in range(k) if beta[(d - t) % n] >= t + 1]
        ts = max([t for t in range(k) if beta[(d - t) % n] == t], default=None)
        z0 = [t for t in E if ts is not None and t < ts]
        return E, ts, z0

    LQ = A.enumerate_LQ()
    LS = A.enumerate_LS()
    pairs = A.pretorsion_pairs(LQ, LS)
    pair_set = set(pairs)
    partner_count = {}
    for T, F in pairs:
        partner_count[T] = partner_count.get(T, 0) + 1

    v1_checked = v1_fail = v3_fail = 0
    for T in LQ:
        beta = beta_of(T)
        members = [i for i in range(A.n) if (T >> i) & 1]
        tm = A.gen_masks(T)

        def F_of(Z):
            m = 0
            for yi in range(A.n):
                tr = tm[yi]
                comps = A.comps(yi, tr) if tr else ()
                if all((Z >> c) & 1 for c in comps):
                    m |= 1 << yi
            return m

        def rhs(Zset):
            for d in range(n):
                E, ts, z0 = cols(beta, d)
                zc = sorted(t for t in E
                            if idx[((d - t) % n, t + 1)] in Zset)
                if zc:
                    tz = max(zc)
                    if [t for t in E if t <= tz] != zc:
                        return False
                for t in z0:
                    if idx[((d - t) % n, t + 1)] not in Zset:
                        return False
            return True

        mm = len(members)
        for zmask in range(1 << mm):
            Z, Zset = 0, set()
            for i in range(mm):
                if (zmask >> i) & 1:
                    Z |= 1 << members[i]
                    Zset.add(members[i])
            F = F_of(Z)
            lhs = (T, F) in pair_set and (T & F) == Z
            if lhs != rhs(Zset):
                v1_fail += 1
            v1_checked += 1

        prod_c = 1
        for d in range(n):
            E, ts, _ = cols(beta, d)
            c = len([t for t in E if ts is None or t > ts])
            prod_c *= 1 + c
        if prod_c != partner_count.get(T, 0):
            v3_fail += 1

    # SUM formula over all beta
    total = 0
    for beta in product(range(k + 1), repeat=n):
        prod_c = 1
        for d in range(n):
            E, ts, _ = cols(list(beta), d)
            c = len([t for t in E if ts is None or t > ts])
            prod_c *= 1 + c
        total += prod_c
    return {"n": n, "k": k, "LQ": len(LQ), "PT": len(pairs),
            "V1_checked": v1_checked, "V1_fail": v1_fail,
            "V3_fail": v3_fail, "sum_formula": total,
            "sum_matches": total == len(pairs)}


def main():
    print(CONVENTIONS)
    recs, allok = [], True
    for n, k in SCOPE:
        r = analyze(n, k)
        ok = r["V1_fail"] == 0 and r["V3_fail"] == 0 and r["sum_matches"]
        allok &= ok
        recs.append(r)
        print(f"n={n} k={k}: V1 {r['V1_checked']} pairs, fails {r['V1_fail']}; "
              f"V3 fails {r['V3_fail']}; sum {r['sum_formula']} vs PT {r['PT']} "
              f"({'ok' if r['sum_matches'] else 'MISMATCH'})")
    out = {"name": "cyclic_box_check_v1", "date": "2026-07-12",
           "command": "uv run python experiments/enumeration/cyclic_box_check.py",
           "conventions": CONVENTIONS, "records": recs, "all_pass": allok}
    (REPO / "data/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "results/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "data/enumeration/cyclic_box_check_v1.json").write_text(
        json.dumps(out, indent=1))
    lines = ["# Cyclic capped box theorem check v1", "",
             f"- Command: `{out['command']}`",
             f"- Conventions: {CONVENTIONS}", "",
             "| n | k | (T,Z) checked | V1 fails | V3 fails | sum formula | #PT |",
             "|---|---|---|---|---|---|---|"]
    for r in recs:
        lines.append(f"| {r['n']} | {r['k']} | {r['V1_checked']} | {r['V1_fail']} "
                     f"| {r['V3_fail']} | {r['sum_formula']} | {r['PT']} |")
    lines += ["", f"All pass: **{allok}**"]
    (REPO / "results/enumeration/cyclic_box_check_v1.md").write_text(
        "\n".join(lines) + "\n")
    print(f"all_pass = {allok}")


if __name__ == "__main__":
    main()
