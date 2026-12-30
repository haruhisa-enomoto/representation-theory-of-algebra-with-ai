#!/usr/bin/env python3
"""Broad census.  For every indecomposable projective P with INDECOMPOSABLE
nonzero radical R, record alpha(top P) (1 = anchored) and the number of other
projectives P' !~ P with rad P' ~ R.  Test: shared radical => both tops anchored,
with NO mesh-type hypothesis.  Also record the type of mesh(tau^- R).
Flags: --hered --inc4 --inc5 A B --inc6 A B --poset7 A B"""
from __future__ import annotations
import sys, json, itertools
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
exceptional = load("exc6", ROOT / "experiments/magnitude-module-categories/verify_exceptional_support_hall_diagnostics.py")
audit = load("audit6", ROOT / "experiments/magnitude-module-categories/verify_double_radeq_slotfree_audit.py")
def dv(m): return tuple(int(x) for x in m.dimension_vector)

def scan(tag, algebra, counts, rows, cap=1500):
    result = knit_indecomposables(algebra, cap=cap)
    if not result.exhausted: counts["not_exhausted"] += 1; print("NOT EXHAUSTED", tag); return
    mods = list(result.modules)
    by_dimvec = defaultdict(list)
    for idx, mod in enumerate(mods): by_dimvec[dv(mod)].append(idx)
    def identify(module):
        for idx in by_dimvec[dv(module)]:
            if module.isomorphism_to(mods[idx]) is not None: return idx
        raise RuntimeError("unidentified")
    proj = {i for i,m in enumerate(mods) if bool(value(m.is_projective))}
    inj = {i for i,m in enumerate(mods) if bool(value(m.is_injective))}
    meshinfo, alpha, tauinv, ptype = {}, {}, {}, {}
    for i, mod in enumerate(mods):
        if i in proj: continue
        left, right = value(mod.almost_split_sequence)
        meshinfo[i] = (left, right); alpha[i] = len(value(right.source).decompose())
        tauinv[identify(value(left.source))] = i
        lowers, uppers = mesh_arms(left, right)
        p = sum(1 for a in uppers if value(a.is_injective)); q = sum(1 for b in lowers if value(b.is_injective))
        ptype[i] = (alpha[i], p, q)
    simple = {i for i,m in enumerate(mods) if sum(dv(m)) == 1}
    def top_of(z):
        t = tuple(a-b for a,b in zip(dv(mods[z]), dv(value(mods[z].radical))))
        return [s for s in simple if dv(mods[s]) == t][0]
    radical_of = {}
    for z in proj:
        radz = value(mods[z].radical)
        if value(radz.is_zero): continue
        sm = radz.decompose()
        if len(sm) == 1: radical_of[z] = identify(sm[0])
    byR = defaultdict(list)
    for z, r in radical_of.items(): byR[r].append(z)
    for r, zs in byR.items():
        X = tauinv.get(r); mt = ptype.get(X, ("inj",))
        topR = sum(a-b for a,b in zip(dv(mods[r]), dv(value(mods[r].radical))))
        for z in zs:
            g = top_of(z); a = alpha.get(g, "P")
            shared = len(zs) - 1
            counts[("R_profile", "shared" if shared else "private", f"alpha(top)={a}", f"topR_len={topR}", f"R_proj={r in proj}", f"gamma_inj={g in inj}")] += 1
            counts[("proj_indrad", "shared" if shared else "private", f"alpha(top)={a}")] += 1
            if shared and a != 1:
                rows.append((tag, "SHARED-UNANCHORED", z, r, zs, a, mt))
            if shared: counts[("shared_meshtype", mt)] += 1
            if not shared and a != 1: counts[("private_unanchored_meshtype", mt)] += 1

def main():
    counts, rows = Counter(), []; algebras = 0
    if "--hered" in sys.argv:
        fx = {"D4": audit.hereditary(["0","1","2","3"], [("1","0","a1"),("2","0","a2"),("3","0","a3")]),
              "D4src": audit.hereditary(["0","1","2","3"], [("0","1","a1"),("0","2","a2"),("0","3","a3")]),
              "D5": audit.hereditary(["0","1","2","3","4"], [("1","0","a1"),("2","0","a2"),("3","0","a3"),("4","3","a4")]),
              "D6": audit.hereditary(list("123456"), [("1","3","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","5","a5")]),
              "E6": audit.hereditary(list("123456"), [("1","2","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","3","a5")]),
              "E7": audit.hereditary(list("1234567"), [("1","2","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","5","a5"),("7","3","a6")]),
              "E8": audit.hereditary(list("12345678"), [("1","2","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","5","a5"),("7","6","a6"),("8","3","a7")]),
              "D7": audit.hereditary(list("1234567"), [("1","3","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","5","a5"),("7","6","a6")]),
              "D8": audit.hereditary(list("12345678"), [("1","3","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","5","a5"),("7","6","a6"),("8","7","a7")]),
              "crown1": build_crown(1), "crown2": build_crown(2), "nonstd3": build(3, True), "nonstd4": build(4, True)}
        for tag, alg in fx.items(): scan(tag, alg, counts, rows); algebras += 1
    if "--inc4" in sys.argv:
        for number, relation in enumerate(exceptional.connected_posets(4)):
            if exceptional.positive_definite_tits(4, relation):
                scan(f"inc4_{number}", exceptional.incidence_algebra(4, relation), counts, rows); algebras += 1
    for size in (5, 6):
        flag = f"--inc{size}"
        if flag not in sys.argv: continue
        pos = sys.argv.index(flag); lo, hi = int(sys.argv[pos+1]), int(sys.argv[pos+2])
        posets = [r for r in exceptional.connected_posets(size) if exceptional.positive_definite_tits(size, r)]
        for number in range(lo, min(hi, len(posets))):
            scan(f"inc{size}_{number}", exceptional.incidence_algebra(size, posets[number]), counts, rows); algebras += 1
    if "--poset7" in sys.argv:
        pos = sys.argv.index("--poset7"); lo, hi = int(sys.argv[pos+1]), int(sys.argv[pos+2])
        lines = (ROOT / "data/magnitude-module-categories/poset7-pd-classes.jsonl").read_text().splitlines()
        for number in range(lo, min(hi, len(lines))):
            relation = [tuple(p) for p in json.loads(lines[number])]
            scan(f"poset7_{number}", exceptional.incidence_algebra(7, relation), counts, rows); algebras += 1
            if number % 20 == 0: print("progress", number, flush=True)
    print(f"algebras={algebras}")
    for k, c in sorted(counts.items(), key=str): print(f"  {k}: {c}")
    for r in rows: print("ROW", r)
if __name__ == "__main__": main()
