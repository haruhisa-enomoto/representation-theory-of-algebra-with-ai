#!/usr/bin/env python3
"""At every 3-middle mesh 0->A->B1+B2+B3->X->0, for each MONIC upper arm A->B_i with
SIMPLE cokernel gamma: record (mesh type, alpha(gamma), B_i projective?, alpha(B_i) if nonproj,
number of occurrences of gamma).  Question: unanchored simple upper cokernel at a (3,3)
mesh => B_i projective?  Flags: --hered --inc4 --inc5 A B --inc6 A B --poset7 A B"""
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
exceptional = load("exc10", ROOT / "experiments/magnitude-module-categories/verify_exceptional_support_hall_diagnostics.py")
audit = load("audit10", ROOT / "experiments/magnitude-module-categories/verify_double_radeq_slotfree_audit.py")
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
    meshinfo, alpha, ptype = {}, {}, {}
    for i, mod in enumerate(mods):
        if i in proj: continue
        left, right = value(mod.almost_split_sequence)
        meshinfo[i] = (left, right); alpha[i] = len(value(right.source).decompose())
    occ = Counter()
    for i in meshinfo:
        lo, up = mesh_arms(*meshinfo[i])
        for b in lo:
            if value(b.is_injective):
                cok = value(b.cokernel_projection().range)
                if int(value(cok.dimension)) == 1: occ[identify(cok)] += 1
    for z in proj:
        radz = value(mods[z].radical)
        if value(radz.is_zero): continue
        sm = radz.decompose()
        if len(sm) == 1 and sum(dv(mods[z])) - sum(dv(sm[0])) == 1:
            t = tuple(a-b for a,b in zip(dv(mods[z]), dv(sm[0])))
            g = by_dimvec[t][0]; occ[g] += 1
    for i, (left, right) in meshinfo.items():
        if alpha[i] != 3: continue
        lowers, uppers = mesh_arms(left, right)
        p = sum(1 for a in uppers if value(a.is_injective)); q = sum(1 for b in lowers if value(b.is_injective))
        for b, a in zip(lowers, uppers):
            if not value(a.is_injective): continue
            cok = value(a.cokernel_projection().range)
            if int(value(cok.dimension)) != 1: continue
            g = identify(cok); mid = identify(value(b.source))
            ag = alpha.get(g, 1)
            key = (f"type=({p},{q})", f"alpha(gamma)={ag}", f"mid_proj={mid in proj}", f"alpha(mid)={alpha.get(mid,'P')}", f"n_occ={occ[g]}")
            counts[key] += 1
            if ag >= 2 and mid not in proj:
                rows.append((tag, i, key, dv(mods[mid]), dv(mods[g])))
def main():
    counts, rows = Counter(), []; algebras = 0
    if "--hered" in sys.argv:
        fx = {"D4": audit.hereditary(["0","1","2","3"], [("1","0","a1"),("2","0","a2"),("3","0","a3")]),
              "D5": audit.hereditary(["0","1","2","3","4"], [("1","0","a1"),("2","0","a2"),("3","0","a3"),("4","3","a4")]),
              "E6": audit.hereditary(list("123456"), [("1","2","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","3","a5")]),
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
    print(f"algebras={algebras}")
    for k, c in sorted(counts.items(), key=str): print(f"  {k}: {c}")
    for r in rows: print("ROW", r)
if __name__ == "__main__": main()
