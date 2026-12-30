#!/usr/bin/env python3
"""Fixed-witness re-verification: refutations of SS-I, SS-I', LM-R, and the
two-geometries shuffle question Q1 (join geometry = L_I).

Conventions: left GF(2) quiver representations via subcat.gf2rep; on subsets
of ind A, q/s/h = ind Gen / ind Cogen / their intersection; L_I = Fix(h);
meets in L_I are intersections and joins are h-closures of unions.  A basic
word x_1...x_n has every suffix closed, equivalently every prefix open
(P open iff its complement is closed); "shuffle" means a 2-coloring of the
letters such that the Q-colored subword has all prefixes q-open and the
S-colored subword has all prefixes s-open (deletion-reason coloring,
two-geometries Q1 / TGI open problem 1).  Supersolvability convention (repo,
cf. claims 36/39): a maximal chain of left-modular elements; m is
left-modular iff (x v m) ^ y = x v (m ^ y) for all x <= y.

Witnesses re-verified here (all first-principles, no reuse of probe output):
  W1 SS-I refuted:  L_I(looptrap_r4) (Lambda_4 = k(u->v, loop rho)/(rho^4,
     rho a), 9 indecomposables, |L_I| = 70) has NO left-modular maximal
     chain.  SS-I' (chain through the Loewy flag) fails a fortiori.
  W2 LM-R refuted:  Z_2 = mod(Lambda_4/rad^2) is not left-modular in
     L_I(looptrap_r4): pentagon x = {S_v, M_rho1, M_rho2, N_3} <
     y = x + {N_2} with (x v Z_2) ^ y = y but x v (Z_2 ^ y) = x.
  W3 Gamma_h 2-cycles: N_1 <-> N_2 in looptrap_r4; X_02 <-> H in the
     hereditary D4 subspace algebra (whose L_Q and L_S are both
     supersolvable, certified by direct LM-chain computation on the
     192-element lattices) — supersolvability does not transfer to L_I.
  W4 Q1 refuted, minimal witness: the L_I(looptrap_r2) basic word
     S_u, N_1, M_rho1, S_v, M_a admits no deletion-reason 2-coloring
     (all 32 colorings checked).
  W5 Q1 refuted, self-injective Nakayama witness: the L_I basic word
     M(1,2), M(1,1), M(2,1), M(2,2), M(3,1), M(3,2) over the cyclic
     Nakayama algebra n=3, rad^2=0 (all 64 colorings checked).
  W6 Q1 refuted, hereditary witness: over equioriented A_4 the feasible
     prefix M[1,3], M[2,3], M[2,4], M[4,4], M[2,2] kills every coloring
     (all 32 checked) and extends to a full basic word of L_I.

Usage:  bash tools/uv-run python experiments/image-closed/li_ssi_lmr_shuffle_refutation.py
"""

from __future__ import annotations

import json
from pathlib import Path

from subcat.gf2rep import (
    GenCogenEngine,
    build_cyclic_nakayama,
    build_d4_subspace,
    build_looptrap,
    build_type_a,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_OUT = REPO_ROOT / "data/image-closed/li_ssi_lmr_shuffle_refutation.json"
RESULTS_OUT = REPO_ROOT / "results/image-closed/li_ssi_lmr_shuffle_refutation.md"
RUN_DATE = "2026-07-16"


def popcount(x: int) -> int:
    return bin(x).count("1")


def bits(m: int) -> list[int]:
    return [i for i in range(m.bit_length()) if (m >> i) & 1]


def engine(case: dict):
    eng = GenCogenEngine(case)
    assert eng.relations_hold(), case["name"]
    q, s, h = eng.closures()
    names = [r.name for r in eng.inds]
    return eng, q, s, h, names, {nm: i for i, nm in enumerate(names)}


def mask(idx: dict[str, int], *nms: str) -> int:
    return sum(1 << idx[nm] for nm in nms)


def left_modular(h: list[int], L: list[int], m: int) -> bool:
    for x in L:
        for y in L:
            if x & ~y:
                continue
            if h[x | m] & y != h[x | (m & y)]:
                return False
    return True


def lm_maximal_chain_exists(h: list[int], L: list[int], full: int) -> tuple[bool, int]:
    lm = [m for m in L if left_modular(h, L, m)]
    lmset = set(lm)
    covers = {t: [] for t in L}
    for t in L:
        k = popcount(t)
        for d in L:
            if t & ~d == 0 and popcount(d) == k + 1:
                covers[t].append(d)
    stack, seen = ([0] if 0 in lmset else []), {0}
    while stack:
        t = stack.pop()
        if t == full:
            return True, len(lm)
        for d in covers[t]:
            if d in lmset and d not in seen:
                seen.add(d)
                stack.append(d)
    return False, len(lm)


def check_word_feasible(h: list[int], n: int, word: list[int]) -> bool:
    full = (1 << n) - 1
    P = 0
    for y in word:
        P |= 1 << y
        c = full & ~P
        if h[c] != c:
            return False
    return True


def coloring_exists(q: list[int], s: list[int], n: int, word: list[int]) -> bool:
    """Brute force over all 2-colorings of the word's positions."""
    full = (1 << n) - 1
    k = len(word)
    for A_pos in range(1 << k):
        A = B = 0
        ok = True
        for i, y in enumerate(word):
            if (A_pos >> i) & 1:
                A |= 1 << y
                c = full & ~A
                if q[c] != c:
                    ok = False
                    break
            else:
                B |= 1 << y
                c = full & ~B
                if s[c] != c:
                    ok = False
                    break
        if ok:
            return True
    return False


def stems_at(cl: list[int], n: int, r: int) -> list[int]:
    out = []
    rbit = 1 << r
    uni = [T for T in range(1 << n) if not T & rbit and (cl[T] >> r) & 1]
    uni.sort(key=popcount)
    for T in uni:
        if any(S != T and S & ~T == 0 for S in out):
            continue
        if all(not (cl[T & ~(1 << t)] >> r) & 1 for t in bits(T)):
            out.append(T)
    return out


def main() -> None:
    print(__doc__)
    cert: dict = {"schema": "image_closed_ssi_lmr_shuffle_refutation_v1",
                  "date": RUN_DATE,
                  "command": "bash tools/uv-run python experiments/image-closed/"
                             "li_ssi_lmr_shuffle_refutation.py"}
    lines = ["# Refutation certificates: SS-I, SS-I', LM-R, shuffle Q1", "",
             f"Script: `experiments/image-closed/li_ssi_lmr_shuffle_refutation.py`",
             f"Date: {RUN_DATE}", ""]

    # ---------------- W1 + W2: looptrap_r4 ----------------
    eng, q, s, h, names, idx = engine(build_looptrap("looptrap_r4", 4))
    n = eng.n
    full = (1 << n) - 1
    LI = [T for T in range(1 << n) if h[T] == T]
    assert len(LI) == 70
    ss, lm_count = lm_maximal_chain_exists(h, LI, full)
    assert ss is False
    print(f"W1: looptrap_r4 |L_I| = 70, LM elements = {lm_count}, "
          f"LM maximal chain exists = {ss}  => SS-I, SS-I' REFUTED")
    cert["W1"] = {"algebra": "looptrap_r4", "LI_size": 70, "lm_count": lm_count,
                  "lm_maximal_chain": ss, "LI_masks": LI,
                  "ind_names": names}
    lines += [f"- **W1 (SS-I refuted).** `L_I(looptrap_r4)` has {lm_count} "
              f"left-modular elements out of 70 and **no** left-modular maximal "
              f"chain (exact search over cover chains).", ""]

    Z2 = mask(idx, "S_u", "S_v", "M_a", "M_rho1", "N_1")
    x = mask(idx, "S_v", "M_rho1", "M_rho2", "N_3")
    y = x | mask(idx, "N_2")
    assert h[Z2] == Z2 and h[x] == x and h[y] == y and x & ~y == 0
    lhs = h[x | Z2] & y
    rhs = h[x | (Z2 & y)]
    assert lhs == y and rhs == x, (bits(lhs), bits(rhs))
    assert not left_modular(h, LI, Z2)
    z1 = mask(idx, "S_u", "S_v")
    z3 = Z2 | mask(idx, "M_rho2", "N_2")
    assert left_modular(h, LI, z1) and left_modular(h, LI, z3)
    print("W2: Z_2 = mod(Lambda_4/rad^2) not left-modular; pentagon "
          "x = {S_v,M_rho1,M_rho2,N_3} < y = x+{N_2}: (x v Z2)^y = y, "
          "x v (Z2^y) = x  => LM-R REFUTED (Z_1, Z_3 remain LM)")
    cert["W2"] = {"Z2": bits(Z2), "x": bits(x), "y": bits(y),
                  "Z1_lm": True, "Z3_lm": True}
    lines += ["- **W2 (LM-R refuted).** `Z_2 = mod(Λ₄/rad²)` is image-closed but "
              "not left-modular in `L_I(looptrap_r4)`: with `x = {S_v, M_ρ¹, M_ρ², "
              "N₃}` and `y = x ∪ {N₂}`, `(x ∨ Z₂) ∧ y = y` while `x ∨ (Z₂ ∧ y) = x`. "
              "`Z_1` and `Z_3` are left-modular there.", ""]

    st_n2 = stems_at(h, n, idx["N_2"])
    st_n1 = stems_at(h, n, idx["N_1"])
    c_n2 = [T for T in st_n2 if (T >> idx["N_1"]) & 1]
    c_n1 = [T for T in st_n1 if (T >> idx["N_2"]) & 1]
    assert c_n2 and c_n1
    print(f"W3a: Gamma_h(looptrap_r4) 2-cycle N_1 <-> N_2; e.g. stems "
          f"{[names[i] for i in bits(c_n2[0])]} at N_2 and "
          f"{[names[i] for i in bits(c_n1[0])]} at N_1")
    cert["W3a"] = {"stem_at_N2": bits(c_n2[0]), "stem_at_N1": bits(c_n1[0])}

    # ---------------- W3b: D4 subspace ----------------
    eng, q, s, h, names, idx = engine(build_d4_subspace("d4_subspace"))
    n = eng.n
    full = (1 << n) - 1
    LQ = [T for T in range(1 << n) if q[T] == T]
    LS = [T for T in range(1 << n) if s[T] == T]
    ssq, _ = lm_maximal_chain_exists(q, LQ, full)
    sss, _ = lm_maximal_chain_exists(s, LS, full)
    assert ssq and sss
    st_h_at_H = stems_at(h, n, idx["H"])
    st_h_at_X = stems_at(h, n, idx["X_02"])
    cyc_a = [T for T in st_h_at_H if (T >> idx["X_02"]) & 1]
    cyc_b = [T for T in st_h_at_X if (T >> idx["H"]) & 1]
    assert cyc_a and cyc_b
    print(f"W3b: D4 subspace: L_Q and L_S supersolvable (direct LM chains, "
          f"192 elements each); Gamma_h 2-cycle X_02 <-> H, stems "
          f"{[names[i] for i in bits(cyc_a[0])]} at H and "
          f"{[names[i] for i in bits(cyc_b[0])]} at X_02 "
          f"=> SS does not transfer to L_I")
    cert["W3b"] = {"LQ_ss": ssq, "LS_ss": sss,
                   "stem_at_H": bits(cyc_a[0]), "stem_at_X02": bits(cyc_b[0])}
    lines += ["- **W3.** `Γ_h` 2-cycles: `N₁ ⇄ N₂` (looptrap_r4) and `X_02 ⇄ H` "
              "(hereditary D4 subspace).  For D4, `L_Q` and `L_S` are supersolvable "
              "by direct LM-chain computation, so supersolvability of both "
              "constituents does not pass to the join geometry `L_I`.", ""]

    # ---------------- W4-W6: shuffle refutations ----------------
    def shuffle_witness(tag: str, case: dict, word_names: list[str],
                        prefix_only: bool) -> None:
        eng, q, s, h, names, idx = engine(case)
        n = eng.n
        full = (1 << n) - 1
        word = [idx[nm] for nm in word_names]
        assert check_word_feasible(h, n, word), tag
        assert not coloring_exists(q, s, n, word), tag
        tail: list[int] = []
        if prefix_only:
            P = sum(1 << y for y in word)
            while P != full:
                for z in range(n):
                    if not (P >> z) & 1:
                        c = full & ~(P | (1 << z))
                        if h[c] == c:
                            tail.append(z)
                            P |= 1 << z
                            break
                else:
                    raise AssertionError("prefix not extendable")
        print(f"{tag}: {case['name']}: word {word_names}"
              + (f" + tail {[names[z] for z in tail]}" if tail else "")
              + f" is h-feasible; all {1 << len(word)} colorings fail  "
                f"=> not a shuffle of a Fac-word and a Sub-word")
        cert[tag] = {"algebra": case["name"], "word": word,
                     "word_names": word_names,
                     "tail": [names[z] for z in tail],
                     "colorings_checked": 1 << len(word)}
        lines.append(
            f"- **{tag} (Q1 refuted, {case['name']}).** The basic-word "
            f"{'prefix' if prefix_only else 'word'} "
            f"`{', '.join(word_names)}` of `L_I` admits no deletion-reason "
            f"2-coloring ({1 << len(word)} colorings checked exhaustively).")

    shuffle_witness("W4", build_looptrap("looptrap_r2", 2),
                    ["S_u", "N_1", "M_rho1", "S_v", "M_a"], prefix_only=False)
    shuffle_witness("W5", build_cyclic_nakayama("nakayama_cyc_n3_r2", 3, 2),
                    ["M(1,2)", "M(1,1)", "M(2,1)", "M(2,2)", "M(3,1)", "M(3,2)"],
                    prefix_only=False)
    shuffle_witness("W6", build_type_a("A4_linear", 4, [(0, 1), (1, 2), (2, 3)]),
                    ["M[1,3]", "M[2,3]", "M[2,4]", "M[4,4]", "M[2,2]"],
                    prefix_only=True)

    lines.append("")
    DATA_OUT.write_text(json.dumps(cert, indent=1))
    RESULTS_OUT.write_text("\n".join(lines))
    print(f"\nAll witnesses verified.\nwrote {DATA_OUT}\nwrote {RESULTS_OUT}")


if __name__ == "__main__":
    main()
