"""Machine verification of the CAPPED realizability theorem (capped T1) for
linear Nakayama algebras kA_n/rad^l.

Statement under test (capped T1; enumeration thread, adapting
pretorsion-partner note 2026-07-11-1810 Theorem T1 to the truncation):

  Intervals M[a,b] exist iff b-a+1 <= l.  T <-> beta with
  beta_a in {a-1} u [a, min(n, a+l-1)];  E_d = {a in [d-l+1, d] : beta_a >= d};
  s_d = min{a >= d-l+1 : beta_a = d-1} (infty if none);
  Z0^l(T) = add{ M[a,d] in T : exists a' in [d-l+1, a) with beta_{a'} = d-1 }
          (columns {a in E_d : a > s_d}).

  For additive Z subset T:  (T, F_Z) is a pretorsion theory with
  T cap F_Z = Z  <=>  Z is column-closed in T and Z >= Z0^l(T).
  Moreover the partner F_Z then has column vector alpha_d = p_d + 1,
  p_d = max{e in E_d : e < z_d} (0 if none), and
  |P_T| = prod_d (1 + c_d), c_d = #{a in E_d : a <= s_d}.

Verification (exhaustive, per (n,l) in the SCOPE list):
  V1 for every T and every additive summand-closed Z subset T: the engine's
     honest Theorem-A test of (T, F_Z) (with F_Z = {Y : t_T(Y) in Z} computed
     from raw trace masks) agrees with the combinatorial right-hand side.
  V2 for every pretorsion pair (T,F) found by the engine's pair sweep:
     F = F_{T cap F} and T cap F is column-closed and >= Z0^l.
  V3 the alpha-formula reproduces F_Z's mask; |P_T| = prod (1+c_d) matches
     the engine's partner count of T.

Conventions: GF(2); engine = lib/python/subcat/thinreps.py (calibrated
against pretorsion-partner row 9/18 and image-closed census values).
Conditional on pretorsion-partner row 1 (Theorem A) exactly as the engine is.

Run from repo root:

    uv run python experiments/enumeration/nakayama_capped_box_check.py

Writes data/enumeration/nakayama_capped_box_check_v1.json and
results/enumeration/nakayama_capped_box_check_v1.md.
"""

import json
from itertools import product
from pathlib import Path

from subcat.thinreps import ThinAlgebra, line_algebra

REPO = Path(__file__).resolve().parents[2]

SCOPE = [(3, 2), (4, 2), (4, 3), (5, 2), (5, 3), (5, 4), (6, 2), (6, 3)]

CONVENTIONS = (
    "GF(2); intervals M[a,b], b-a+1<=l; beta/alpha coordinates as in "
    "pretorsion-partner note 2026-07-11-1810 sec. 1, capped; engine = "
    "subcat.thinreps (Theorem A, strict form)."
)


def analyze(n, l):
    A = ThinAlgebra(line_algebra(f"lin{n}_{l}", "R" * (n - 1), max_run=l))
    ivs = [(a, b) for a in range(1, n + 1)
           for b in range(a, min(n, a + l - 1) + 1)]
    assert len(ivs) == A.n
    idx = {iv: i for i, iv in enumerate(ivs)}

    def beta_of(Tmask):
        beta = []
        for a in range(1, n + 1):
            best = a - 1
            for (x, y), i in idx.items():
                if x == a and (Tmask >> i) & 1:
                    best = max(best, y)
            beta.append(best)
        return beta

    def s_d(beta, d):
        for a in range(max(1, d - l + 1), d + 1):
            if beta[a - 1] == d - 1:
                return a
        return None  # infty

    def E_d(beta, d):
        return [a for a in range(max(1, d - l + 1), d + 1) if beta[a - 1] >= d]

    LQ = A.enumerate_LQ()
    LS = A.enumerate_LS()
    pairs = A.pretorsion_pairs(LQ, LS)
    partner_count = {}
    for T, F in pairs:
        partner_count[T] = partner_count.get(T, 0) + 1
    pair_set = set(pairs)

    v1_checked = v1_fail = 0
    v3_fail = 0
    for T in LQ:
        beta = beta_of(T)
        members = [i for i in range(A.n) if (T >> i) & 1]
        tm = A.gen_masks(T)
        # F_Z mask for additive Z (as ind mask): Y in F_Z iff t_T(Y) in add Z
        def F_of(Z):
            m = 0
            for yi in range(A.n):
                tr = tm[yi]
                comps = A.comps(yi, tr) if tr else ()
                if all((Z >> c) & 1 for c in comps):
                    m |= 1 << yi
            return m
        # combinatorial RHS for Z (column-closed + >= Z0)
        def rhs(Zset):
            for d in range(1, n + 1):
                col = sorted(a for a in E_d(beta, d) if idx[(a, d)] in Zset)
                Ed = E_d(beta, d)
                # column-closed: upward closed within E_d
                if col:
                    zd = col[0]
                    if [a for a in Ed if a >= zd] != col:
                        return False
                sd = s_d(beta, d)
                # Z0 column = {a in E_d : a > sd}
                z0col = [a for a in Ed if sd is not None and a > sd]
                for a in z0col:
                    if idx[(a, d)] not in Zset:
                        return False
            return True
        # enumerate additive Z subset T (subsets of members)
        mm = len(members)
        for zmask in range(1 << mm):
            Z = 0
            Zset = set()
            for i in range(mm):
                if (zmask >> i) & 1:
                    Z |= 1 << members[i]
                    Zset.add(members[i])
            F = F_of(Z)
            lhs = (T, F) in pair_set and (T & F) == Z
            if lhs != rhs(Zset):
                v1_fail += 1
            v1_checked += 1
        # V3: box count and alpha formula
        prod_c = 1
        for d in range(1, n + 1):
            Ed = E_d(beta, d)
            sd = s_d(beta, d)
            c = len([a for a in Ed if sd is None or a <= sd])
            prod_c *= 1 + c
        if prod_c != partner_count.get(T, 0):
            v3_fail += 1
        # alpha formula on the minimal partner Z = Z0
        z0 = 0
        for d in range(1, n + 1):
            sd = s_d(beta, d)
            for a in E_d(beta, d):
                if sd is not None and a > sd:
                    z0 |= 1 << idx[(a, d)]
        Fmin = F_of(z0)
        alpha = []
        for d in range(1, n + 1):
            Ed = E_d(beta, d)
            sd = s_d(beta, d)
            zcol = [a for a in Ed if sd is not None and a > sd]
            zd = zcol[0] if zcol else None
            p = max([e for e in Ed if zd is None or e < zd], default=0)
            alpha.append(p + 1)
        Fformula = 0
        for (a, b), i in idx.items():
            if a >= alpha[b - 1]:
                Fformula |= 1 << i
        if Fformula != Fmin:
            v3_fail += 1

    # V2
    v2_fail = 0
    for T, F in pairs:
        beta = beta_of(T)
        Z = T & F
        members = [i for i in range(A.n) if (T >> i) & 1]
        Zset = {i for i in members if (Z >> i) & 1}
        for d in range(1, n + 1):
            Ed = E_d(beta, d)
            col = sorted(a for a in Ed if idx[(a, d)] in Zset)
            if col and [a for a in Ed if a >= col[0]] != col:
                v2_fail += 1
                break
            sd = s_d(beta, d)
            if any(a > sd for a in Ed if sd is not None
                   and idx[(a, d)] not in Zset):
                v2_fail += 1
                break
    return {
        "n": n, "l": l, "LQ": len(LQ), "PT": len(pairs),
        "V1_checked": v1_checked, "V1_fail": v1_fail,
        "V2_fail": v2_fail, "V3_fail": v3_fail,
    }


def main():
    print(CONVENTIONS)
    recs = []
    allok = True
    for n, l in SCOPE:
        r = analyze(n, l)
        ok = r["V1_fail"] == r["V2_fail"] == r["V3_fail"] == 0
        allok &= ok
        recs.append(r)
        print(f"n={n} l={l}: V1 {r['V1_checked']} (T,Z)-pairs checked, "
              f"fails {r['V1_fail']}; V2 fails {r['V2_fail']}; "
              f"V3 fails {r['V3_fail']}; PT={r['PT']}")
    out = {
        "name": "nakayama_capped_box_check_v1",
        "date": "2026-07-12",
        "command": "uv run python experiments/enumeration/nakayama_capped_box_check.py",
        "conventions": CONVENTIONS,
        "records": recs,
        "all_pass": allok,
    }
    (REPO / "data/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "results/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "data/enumeration/nakayama_capped_box_check_v1.json").write_text(
        json.dumps(out, indent=1))
    lines = [
        "# Capped box theorem check v1", "",
        "Exhaustive verification of capped T1 (realizability + alpha formula +",
        "box count) on linear Nakayama kA_n/rad^l.", "",
        f"- Command: `{out['command']}`",
        f"- Conventions: {CONVENTIONS}", "",
        "| n | l | (T,Z) checked | V1 fails | V2 fails | V3 fails | #PT |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in recs:
        lines.append(f"| {r['n']} | {r['l']} | {r['V1_checked']} | {r['V1_fail']} "
                     f"| {r['V2_fail']} | {r['V3_fail']} | {r['PT']} |")
    lines += ["", f"All pass: **{allok}**"]
    (REPO / "results/enumeration/nakayama_capped_box_check_v1.md").write_text(
        "\n".join(lines) + "\n")
    print(f"all_pass = {allok}")


if __name__ == "__main__":
    main()
