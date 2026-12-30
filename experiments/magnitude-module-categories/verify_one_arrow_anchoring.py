#!/usr/bin/env python3
"""Census for the one-arrow lemma and the leak-target question.
(L) For EVERY simple nonprojective gamma: let P = P(gamma), R = rad P, n = length(top R)
    (= number of arrows out of the vertex).  Record (n, alpha(gamma)).  Lemma predicts
    n = 1 => alpha = 1.  Also check E embeds in I(top R) numerically: dim E <= dim I(top R)
    and soc E ⊆ top R as dimension vectors (soc(E) <= soc(nu Q) = top R).
(T) For every irreducible mono a: M -> N with SIMPLE cokernel gamma and alpha(gamma) >= 2
    (unanchored): is N projective?  Record (N projective?, N injective?, alpha(N) if nonproj).
Flags: --hered --inc4 --inc5 A B --inc6 A B --poset7 A B"""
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
exceptional = load("exc8", ROOT / "experiments/magnitude-module-categories/verify_exceptional_support_hall_diagnostics.py")
audit = load("audit8", ROOT / "experiments/magnitude-module-categories/verify_double_radeq_slotfree_audit.py")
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
    simple = {i for i,m in enumerate(mods) if sum(dv(m)) == 1}
    meshinfo, alpha, middles = {}, {}, {}
    for i, mod in enumerate(mods):
        if i in proj: continue
        left, right = value(mod.almost_split_sequence)
        meshinfo[i] = (left, right); summ = value(right.source).decompose()
        alpha[i] = len(summ); middles[i] = [identify(s) for s in summ]
    def topdv(z): return tuple(a-b for a,b in zip(dv(mods[z]), dv(value(mods[z].radical))))
    def socdv(z): return tuple(int(x) for x in value(mods[z].socle).dimension_vector)
    # projective cover of each simple: the projective with that top
    cover = {}
    for z in proj:
        t = topdv(z)
        for s in simple:
            if dv(mods[s]) == t: cover[s] = z
    injdv = {}
    for z in inj:
        sd = socdv(z)
        injdv[sd] = dv(mods[z])
    # (L)
    for s in simple:
        if s in proj: continue
        P = cover[s]; radP = value(mods[P].radical)
        topR = tuple(a-b for a,b in zip(dv(radP), dv(value(radP.radical))))
        n = sum(topR)
        a = alpha[s]
        counts[("L", f"arrows_out={n}", f"alpha={a}")] += 1
        # numeric embedding check: dim E <= dim I(top R), soc E <= top R componentwise
        E = middles[s]; dimE = sum(sum(dv(mods[e])) for e in E)
        socE = tuple(sum(socdv(e)[k] for e in E) for k in range(len(topR)))
        dimI = sum(sum(injdv[tuple(1 if j==k else 0 for j in range(len(topR)))]) * topR[k] for k in range(len(topR)))
        ok = dimE <= dimI and all(socE[k] <= topR[k] for k in range(len(topR)))
        counts[("L_embed_numeric", ok)] += 1
        if not ok: rows.append((tag, "L_embed_FAIL", dv(mods[s]), dimE, dimI, socE, topR))
        if n == 1 and a != 1: rows.append((tag, "LEMMA-FAIL", dv(mods[s]), n, a))
    # (T): irreducible monos with simple unanchored cokernel
    def record_mono(src, tgt, kind):
        pass
    for i in meshinfo:
        lo, up = mesh_arms(*meshinfo[i])
        for b in lo:
            if value(b.is_injective):
                cok = value(b.cokernel_projection().range)
                if int(value(cok.dimension)) == 1:
                    g = identify(cok)
                    if alpha.get(g, 1) >= 2:
                        counts[("T", "target_nonproj", f"target_inj={i in inj}", f"alpha(target)={alpha[i]}")] += 1
                        rows.append((tag, "T-nonproj-target", "src", dv(mods[identify(value(b.source))]), "tgt", dv(mods[i]), "gamma", dv(mods[g]), "alpha", alpha[g]))
    for z in proj:
        radz = value(mods[z].radical)
        if value(radz.is_zero): continue
        for su in radz.decompose():
            if sum(dv(mods[z])) - sum(dv(su)) == 1 and len(radz.decompose()) == 1:
                t = topdv(z); g = [s for s in simple if dv(mods[s]) == t][0]
                if alpha.get(g, 1) >= 2: counts[("T", "target_proj")] += 1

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
    print(f"algebras={algebras}")
    for k, c in sorted(counts.items(), key=str): print(f"  {k}: {c}")
    for r in rows: print("ROW", r)
if __name__ == "__main__": main()
