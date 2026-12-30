#!/usr/bin/env python3
"""Occurrence-chain census.  For every 3-middle mesh column (A -> B) with monic upper arm and
simple cokernel S_x and B nonprojective: walk the chain N_0=B, M_0=A; at N_k take mesh
0 -> M_{k+1} -> M_k (+) E -> N_k -> 0; record alpha(N_k) (branched if != 2), whether M_{k+1}
is simple (simple rung), whether E/M_{k+1} ~ S_x, and stop at a projective N_m (check = P_x).
Also check the TOP-TRANSFER identity h_c(A) - h_c(B) = #arrows(x -> c) for all c != x, where
h_c = multiplicity of S_c in the top.  Flags: --hered --inc4 --inc5 A B --inc6 A B --poset7 A B --corpus"""
from __future__ import annotations
import sys, json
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
exceptional = load("exc15", ROOT / "experiments/magnitude-module-categories/verify_exceptional_support_hall_diagnostics.py")
audit = load("audit15", ROOT / "experiments/magnitude-module-categories/verify_double_radeq_slotfree_audit.py")
def dv(m): return tuple(int(x) for x in m.dimension_vector)
def scan(tag, algebra, counts, rows, cap=1500):
    result = knit_indecomposables(algebra, cap=cap)
    if not result.exhausted: counts["not_exhausted"] += 1; return
    mods = list(result.modules)
    by_dimvec = defaultdict(list)
    for idx, mod in enumerate(mods): by_dimvec[dv(mod)].append(idx)
    def identify(module):
        for idx in by_dimvec[dv(module)]:
            if module.isomorphism_to(mods[idx]) is not None: return idx
        raise RuntimeError("unidentified")
    proj = {i for i,m in enumerate(mods) if bool(value(m.is_projective))}
    simple = {i for i,m in enumerate(mods) if sum(dv(m)) == 1}
    meshinfo, alpha, tau, middles = {}, {}, {}, {}
    for i, mod in enumerate(mods):
        if i in proj: continue
        left, right = value(mod.almost_split_sequence)
        meshinfo[i] = (left, right); summ = value(right.source).decompose()
        alpha[i] = len(summ); middles[i] = [identify(s) for s in summ]; tau[i] = identify(value(left.source))
    def topdv(z): return tuple(a-b for a,b in zip(dv(mods[z]), dv(value(mods[z].radical))))
    cover = {}
    for z in proj:
        t = topdv(z)
        for s in simple:
            if dv(mods[s]) == t: cover[s] = z
    for i, (left, right) in meshinfo.items():
        if alpha[i] != 3: continue
        lowers, uppers = mesh_arms(left, right)
        p = sum(1 for a in uppers if value(a.is_injective)); q = sum(1 for b in lowers if value(b.is_injective))
        A = tau[i]
        for b, a in zip(lowers, uppers):
            if not value(a.is_injective): continue
            cok = value(a.cokernel_projection().range)
            if int(value(cok.dimension)) != 1: continue
            g = identify(cok); gi = dv(mods[g]).index(1); B = identify(value(b.source))
            P = cover[g]; radP = value(mods[P].radical); n_vec = tuple(a2-b2 for a2,b2 in zip(dv(radP), dv(value(radP.radical))))
            # top transfer identity
            tA, tB = topdv(A), topdv(B)
            transfer_ok = all((tA[c] - tB[c]) == n_vec[c] for c in range(len(tA)) if c != gi)
            if B in proj:
                counts[(f"type=({p},{q})", "B=P_x", f"transfer_ok={transfer_ok}")] += 1
                if not transfer_ok: rows.append((tag, i, "transfer-fail-proj", tA, tB, n_vec))
                continue
            # walk the chain
            Mk, Nk = A, B; m = 0; branched = False; simple_rung = False; ok_cok = True; reached = None
            seen = set()
            while True:
                if Nk in proj:
                    reached = (Nk == P); break
                if Nk in seen: reached = "cycle"; break
                seen.add(Nk)
                lo2, up2 = mesh_arms(*meshinfo[Nk]); Mnext = tau[Nk]
                if alpha[Nk] != 2: branched = True; break
                others = [identify(value(bb.source)) for bb in lo2 if identify(value(bb.source)) != Mk]
                if len(others) != 1: branched = True; break
                E = others[0]
                # cokernel of M_{k+1} -> E
                for bb, aa in zip(lo2, up2):
                    if identify(value(bb.source)) == E:
                        ck = value(aa.cokernel_projection().range)
                        if not (value(aa.is_injective) and int(value(ck.dimension)) == 1 and identify(ck) == g): ok_cok = False
                if sum(dv(mods[Mnext])) == 1: simple_rung = True
                Mk, Nk = Mnext, E; m += 1
                if m > 60: reached = "long"; break
            n = sum(n_vec)
            key = (f"n={n}", f"alpha(Sx)={alpha[g]}", f"type=({p},{q})", f"m={m}", f"branched={branched}", f"simple_rung={simple_rung}", f"cok_ok={ok_cok}", f"reached_Px={reached}", f"transfer_ok={transfer_ok}")
            counts[key] += 1
            if branched or not ok_cok or reached is not True or (n >= 2 and (simple_rung or not transfer_ok)):
                rows.append((tag, i, key, dv(mods[g])))
def main():
    counts, rows = Counter(), []
    if "--hered" in sys.argv:
        fx = {"D4": audit.hereditary(["0","1","2","3"], [("1","0","a1"),("2","0","a2"),("3","0","a3")]),
              "D5": audit.hereditary(["0","1","2","3","4"], [("1","0","a1"),("2","0","a2"),("3","0","a3"),("4","3","a4")]),
              "D6": audit.hereditary(list("123456"), [("1","3","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","5","a5")]),
              "E6": audit.hereditary(list("123456"), [("1","2","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","3","a5")]),
              "E7": audit.hereditary(list("1234567"), [("1","2","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","5","a5"),("7","3","a6")]),
              "E8": audit.hereditary(list("12345678"), [("1","2","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","5","a5"),("7","6","a6"),("8","3","a7")]),
              "D7": audit.hereditary(list("1234567"), [("1","3","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","5","a5"),("7","6","a6")]),
              "D8": audit.hereditary(list("12345678"), [("1","3","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","5","a5"),("7","6","a6"),("8","7","a7")]),
              "crown1": build_crown(1), "crown2": build_crown(2), "nonstd3": build(3, True), "nonstd4": build(4, True)}
        for tag, alg in fx.items(): scan(tag, alg, counts, rows)
    if "--inc4" in sys.argv:
        for number, relation in enumerate(exceptional.connected_posets(4)):
            if exceptional.positive_definite_tits(4, relation): scan(f"inc4_{number}", exceptional.incidence_algebra(4, relation), counts, rows)
    for size in (5, 6):
        flag = f"--inc{size}"
        if flag not in sys.argv: continue
        pos = sys.argv.index(flag); lo, hi = int(sys.argv[pos+1]), int(sys.argv[pos+2])
        posets = [r for r in exceptional.connected_posets(size) if exceptional.positive_definite_tits(size, r)]
        for number in range(lo, min(hi, len(posets))): scan(f"inc{size}_{number}", exceptional.incidence_algebra(size, posets[number]), counts, rows)
    if "--poset7" in sys.argv:
        pos = sys.argv.index("--poset7"); lo, hi = int(sys.argv[pos+1]), int(sys.argv[pos+2])
        lines = (ROOT / "data/magnitude-module-categories/poset7-pd-classes.jsonl").read_text().splitlines()
        for number in range(lo, min(hi, len(lines))):
            relation = [tuple(p) for p in json.loads(lines[number])]
            scan(f"poset7_{number}", exceptional.incidence_algebra(7, relation), counts, rows)
    if "--corpus" in sys.argv:
        corpus = load("corpus15", ROOT / ".research-scratch/paper-conjecture-resolutions/magnitude-realizable-corpus.py")
        for case in corpus.load_cases():
            try: scan(f"corpus_{case.name}", corpus.algebra_from_config(case.config), counts, rows)
            except Exception as e: counts[("corpus_error", type(e).__name__)] += 1
    for k, c in sorted(counts.items(), key=str): print(f"  {c:4d}  {' '.join(k)}")
    for r in rows: print("ROW", r)
    print("ALL OK" if not rows else f"{len(rows)} EXCEPTIONS")
if __name__ == "__main__": main()
