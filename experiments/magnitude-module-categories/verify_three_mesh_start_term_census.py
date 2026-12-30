#!/usr/bin/env python3
"""Census at EVERY (3,3) mesh: |top A|, |soc A|, |top X|, |soc X|, A projective?, alpha(A),
per column: (|coker a_j|, |top B_j|, B_j proj?, n_x if coker simple).  Flags as usual."""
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
exceptional = load("exc16", ROOT / "experiments/magnitude-module-categories/verify_exceptional_support_hall_diagnostics.py")
audit = load("audit16", ROOT / "experiments/magnitude-module-categories/verify_double_radeq_slotfree_audit.py")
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
    meshinfo, alpha, tau = {}, {}, {}
    for i, mod in enumerate(mods):
        if i in proj: continue
        left, right = value(mod.almost_split_sequence)
        meshinfo[i] = (left, right); alpha[i] = len(value(right.source).decompose()); tau[i] = identify(value(left.source))
    def topdv(z): return tuple(a-b for a,b in zip(dv(mods[z]), dv(value(mods[z].radical))))
    def socdv(z): return tuple(int(x) for x in value(mods[z].socle).dimension_vector)
    cover = {}
    for z in proj:
        t = topdv(z)
        for s in simple:
            if dv(mods[s]) == t: cover[s] = z
    def outdeg(s):
        P = cover[s]; radP = value(mods[P].radical)
        return sum(tuple(a2-b2 for a2,b2 in zip(dv(radP), dv(value(radP.radical)))))
    for i, (left, right) in meshinfo.items():
        if alpha[i] != 3: continue
        lowers, uppers = mesh_arms(left, right)
        p = sum(1 for a in uppers if value(a.is_injective)); q = sum(1 for b in lowers if value(b.is_injective))
        if (p, q) != (3, 3): continue
        A = tau[i]
        cols = []
        for b, a in zip(lowers, uppers):
            B = identify(value(b.source)); cok = value(a.cokernel_projection().range)
            cs = int(value(cok.dimension)) == 1
            cols.append((int(value(cok.dimension)), sum(topdv(B)), B in proj, outdeg(identify(cok)) if cs else None))
        cols.sort()
        key = (f"|topA|={sum(topdv(A))}", f"|socA|={sum(socdv(A))}", f"|topX|={sum(topdv(i))}", f"A_proj={A in proj}", f"alpha(A)={alpha.get(A,'P')}", f"cols={cols}")
        counts[key] += 1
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
        corpus = load("corpus16", ROOT / ".research-scratch/paper-conjecture-resolutions/magnitude-realizable-corpus.py")
        for case in corpus.load_cases():
            try: scan(f"corpus_{case.name}", corpus.algebra_from_config(case.config), counts, rows)
            except Exception as e: counts[("corpus_error", type(e).__name__)] += 1
    for k, c in sorted(counts.items(), key=str): print(f"  {c:4d}  {' '.join(k)}")
if __name__ == "__main__": main()
