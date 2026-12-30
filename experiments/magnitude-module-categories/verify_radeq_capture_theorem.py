#!/usr/bin/env python3
"""Audit of the 2026-09-02 capture theorem and its two lemmas.

(A) Injective-middle lemma: every almost split sequence with an
    indecomposable INJECTIVE middle term has a simple end term
    (dually: indecomposable projective middle => simple start term).
    Checked over every one-mesh of every algebra in the strata.
(B) For every (3,3) mesh with >= 2 radeq columns and every pair of
    columns whose lines are both thin (H1): synchronized death,
    death-socle rule, and CAPTURE: gamma in {U_j, U'_j : 1<=j<=m},
    same for gamma'; plus the s-identity s(I)-s(I') = +-1 and
    s(P) = s(P') with s = dim Hom(gamma, -) = socle multiplicity.
(C) Degenerate check: R never lies on the forward tau-orbit of P.
Strata flags: --hered --inc4 --inc5 A B --inc6 A B."""
from __future__ import annotations
import sys, itertools
from collections import Counter, defaultdict
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib")); sys.path.insert(0, str(ROOT / "experiments/magnitude-module-categories"))
import importlib.util
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m; spec.loader.exec_module(m); return m
import qpa
from ar_knitting_qpa import knit_indecomposables
from verify_nonstandard_magnitude import build, value
from verify_twist3_crown import build_crown, mesh_arms
exceptional = load("exc4", ROOT / "experiments/magnitude-module-categories/verify_exceptional_support_hall_diagnostics.py")
audit = load("audit4", ROOT / "experiments/magnitude-module-categories/verify_double_radeq_slotfree_audit.py")

def dv(m): return tuple(int(x) for x in m.dimension_vector)
def socdv(m): return tuple(int(x) for x in value(m.socle).dimension_vector)

def scan(tag, algebra, counts, bad, cap=800):
    result = knit_indecomposables(algebra, cap=cap)
    if not result.exhausted: bad.append((tag, "not exhausted")); return
    mods = list(result.modules)
    by_dimvec = defaultdict(list)
    for idx, mod in enumerate(mods): by_dimvec[dv(mod)].append(idx)
    def identify(module):
        for idx in by_dimvec[dv(module)]:
            if module.isomorphism_to(mods[idx]) is not None: return idx
        raise RuntimeError("unidentified")
    proj = {i for i,m in enumerate(mods) if bool(value(m.is_projective))}
    inj = {i for i,m in enumerate(mods) if bool(value(m.is_injective))}
    meshinfo, alpha, tauinv, tau, middles = {}, {}, {}, {}, {}
    for i, mod in enumerate(mods):
        if i in proj: continue
        left, right = value(mod.almost_split_sequence)
        meshinfo[i] = (left, right)
        summ = value(right.source).decompose()
        alpha[i] = len(summ); middles[i] = [identify(s) for s in summ]
        t = identify(value(left.source)); tauinv[t] = i; tau[i] = t
    slots = Counter()
    for z in proj:
        radz = value(mods[z].radical)
        if not value(radz.is_zero):
            for s in radz.decompose(): slots[identify(s)] += 1
    # (A)
    for i in meshinfo:
        if alpha[i] == 1:
            e = middles[i][0]
            counts["one_meshes"] += 1
            if e in inj:
                counts["A_inj_middle"] += 1
                if sum(dv(mods[i])) != 1: bad.append((tag, "A-inj", i)); counts["A_inj_BAD"] += 1
            if e in proj:
                counts["A_proj_middle"] += 1
                if sum(dv(mods[tau[i]])) != 1: bad.append((tag, "A-proj", i)); counts["A_proj_BAD"] += 1
    # (B), (C)
    def line(pid):
        seq = [pid]; cur = pid
        while cur not in inj:
            if slots.get(cur, 0) != 0: return seq, False
            j = tauinv.get(cur)
            if j is None: return seq, False
            cur = j; seq.append(cur)
            if len(seq) > 200: return seq, False
        return seq, True
    for i, (left, right) in meshinfo.items():
        if alpha[i] != 3: continue
        lowers, uppers = mesh_arms(left, right)
        p = sum(1 for a in uppers if value(a.is_injective)); q = sum(1 for b in lowers if value(b.is_injective))
        if (p, q) != (3, 3): continue
        R = identify(value(left.source))
        cols = []
        for b, a in zip(lowers, uppers):
            midid = identify(value(b.source)); cok = value(a.cokernel_projection().range)
            if midid in proj and int(value(cok.dimension)) == 1:
                cols.append((midid, identify(cok)))
        if len(cols) < 2: continue
        # (C)
        for (P, g) in cols:
            cur = P
            while cur in tauinv:
                cur = tauinv[cur]
                if cur == R: bad.append((tag, "C-R-on-orbit", i, P)); counts["C_BAD"] += 1; break
        for (P, g), (P2, g2) in itertools.combinations(cols, 2):
            L1, t1 = line(P); L2, t2 = line(P2)
            if not (t1 and t2): counts["B_pairs_not_both_thin"] += 1; continue
            counts["B_pairs_both_thin"] += 1
            m, m2 = len(L1)-1, len(L2)-1
            if m != m2: bad.append((tag, "B-unsync", i, P, P2)); counts["B_BAD"] += 1; continue
            gdv, g2dv = dv(mods[g]), dv(mods[g2])
            sI, sI2 = socdv(mods[L1[m]]), socdv(mods[L2[m]])
            pred = (gdv, g2dv) if m % 2 == 0 else (g2dv, gdv)
            if (sI, sI2) != pred: bad.append((tag, "B-socle", i, P, P2)); counts["B_BAD"] += 1
            def s(x, gam): return socdv(mods[x])[gam.index(1)]
            if s(P, gdv) != s(P2, gdv) or s(P, g2dv) != s(P2, g2dv):
                bad.append((tag, "B-sP", i, P, P2)); counts["B_BAD"] += 1
            if abs(s(L1[m], gdv) - s(L2[m], gdv)) != 1: bad.append((tag, "B-sI", i, P, P2)); counts["B_BAD"] += 1
            ladder = set(L1[1:]) | set(L2[1:])
            for gam in (g, g2):
                if gam in ladder:
                    counts["B_captured"] += 1
                    # one-mesh below gamma exhibits gamma as cokernel of monic upper arm
                    if alpha.get(gam) != 1: bad.append((tag, "B-alpha", i, gam)); counts["B_BAD"] += 1
                else:
                    bad.append((tag, "B-NOT-CAPTURED", i, P, P2, gam)); counts["B_BAD"] += 1

def main():
    counts, bad = Counter(), []; algebras = 0
    if "--hered" in sys.argv:
        fx = {
            "D4": audit.hereditary(["0","1","2","3"], [("1","0","a1"),("2","0","a2"),("3","0","a3")]),
            "D4src": audit.hereditary(["0","1","2","3"], [("0","1","a1"),("0","2","a2"),("0","3","a3")]),
            "D5": audit.hereditary(["0","1","2","3","4"], [("1","0","a1"),("2","0","a2"),("3","0","a3"),("4","3","a4")]),
            "D6": audit.hereditary(list("123456"), [("1","3","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","5","a5")]),
            "E6": audit.hereditary(list("123456"), [("1","2","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","3","a5")]),
            "E7": audit.hereditary(list("1234567"), [("1","2","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","5","a5"),("7","3","a6")]),
            "E8": audit.hereditary(list("12345678"), [("1","2","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","5","a5"),("7","6","a6"),("8","3","a7")]),
            "D7": audit.hereditary(list("1234567"), [("1","3","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","5","a5"),("7","6","a6")]),
            "D8": audit.hereditary(list("12345678"), [("1","3","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","5","a5"),("7","6","a6"),("8","7","a7")]),
            "crown1": build_crown(1), "crown2": build_crown(2), "nonstd3": build(3, True), "nonstd4": build(4, True)}
        for tag, alg in fx.items(): scan(tag, alg, counts, bad); algebras += 1
    if "--inc4" in sys.argv:
        for number, relation in enumerate(exceptional.connected_posets(4)):
            if exceptional.positive_definite_tits(4, relation):
                scan(f"inc4_{number}", exceptional.incidence_algebra(4, relation), counts, bad); algebras += 1
    for size in (5, 6):
        flag = f"--inc{size}"
        if flag not in sys.argv: continue
        pos = sys.argv.index(flag); lo, hi = int(sys.argv[pos+1]), int(sys.argv[pos+2])
        posets = [r for r in exceptional.connected_posets(size) if exceptional.positive_definite_tits(size, r)]
        for number in range(lo, min(hi, len(posets))):
            scan(f"inc{size}_{number}", exceptional.incidence_algebra(size, posets[number]), counts, bad); algebras += 1
    print(f"algebras={algebras}")
    for k, c in sorted(counts.items(), key=str): print(f"  {k}: {c}")
    for b in bad: print("BAD", b)
    print("ALL OK" if not bad else "VIOLATIONS PRESENT")
    return 0 if not bad else 1
if __name__ == "__main__": raise SystemExit(main())
