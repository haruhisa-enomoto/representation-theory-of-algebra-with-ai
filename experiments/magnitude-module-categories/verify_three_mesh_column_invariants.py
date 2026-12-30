#!/usr/bin/env python3
"""Invariants at (3,3) columns with simple cokernel S_x."""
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
exceptional = load("exc14", ROOT / "experiments/magnitude-module-categories/verify_exceptional_support_hall_diagnostics.py")
audit = load("audit14", ROOT / "experiments/magnitude-module-categories/verify_double_radeq_slotfree_audit.py")
def dv(m): return tuple(int(x) for x in m.dimension_vector)
def homdim(M, N):
    b = M.hom_basis_to(N)
    return len(b) if b else 0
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
    for i, (left, right) in meshinfo.items():
        if alpha[i] != 3: continue
        lowers, uppers = mesh_arms(left, right)
        p = sum(1 for a in uppers if value(a.is_injective)); q = sum(1 for b in lowers if value(b.is_injective))
        if (p, q) != (3, 3): continue
        A = tau[i]
        # cosyzygy of A
        try:
            env = value(mods[A].injective_envelope())
            IA = value(env.range) if hasattr(env, "range") else env
            cos = value(env.cokernel_projection().range)
            cos_soc = tuple(int(x) for x in value(cos.socle).dimension_vector)
            IA_dv = dv(IA)
        except Exception as e:
            cos_soc = ("ERR", type(e).__name__); IA_dv = None
        cols = list(zip(lowers, uppers))
        for b, a in cols:
            cok = value(a.cokernel_projection().range)
            if int(value(cok.dimension)) != 1: continue
            g = identify(cok); B1 = identify(value(b.source)); gi = dv(mods[g]).index(1)
            P = cover[g]; radP = value(mods[P].radical)
            n = sum(tuple(a2-b2 for a2,b2 in zip(dv(radP), dv(value(radP.radical)))))
            others = [identify(value(bb.source)) for bb, aa in cols if identify(value(bb.source)) != B1]
            gam_others = [identify(value(aa.cokernel_projection().range)) for bb, aa in cols if identify(value(bb.source)) != B1]
            info = dict(n=n, alpha=alpha[g], B1proj=(B1 in proj), A_is_R=(mods[A].isomorphism_to(radP) is not None),
                        homRA=homdim(radP, mods[A]), endA=homdim(mods[A], mods[A]), dxA=dv(mods[A])[gi],
                        hX=topdv(i)[gi], hB=[topdv(o)[gi] for o in others], hgam=[topdv(o)[gi] for o in gam_others],
                        sx_in_cosoc=(cos_soc[gi] if isinstance(cos_soc, tuple) and cos_soc[0] != "ERR" else cos_soc),
                        cosoc_len=(sum(cos_soc) if isinstance(cos_soc, tuple) and cos_soc[0] != "ERR" else None),
                        topA=sum(topdv(A)), topR=n, lenA=sum(dv(mods[A])), lenR=sum(dv(radP)), IA=IA_dv,
                        gam_simple=[sum(dv(mods[o]))==1 for o in gam_others])
            key = f"n={n} alpha={alpha[g]} B1proj={B1 in proj} A~R={info['A_is_R']} homRA={info['homRA']} endA={info['endA']} dxA={info['dxA']} hX={info['hX']} hB={info['hB']} sx_in_cosoc={info['sx_in_cosoc']} gam_simple={info['gam_simple']}"
            counts[key] += 1
            if n >= 2 or not (B1 in proj):
                rows.append((tag, i, info))
def main():
    counts, rows = Counter(), []
    if "--hered" in sys.argv:
        fx = {"D4": audit.hereditary(["0","1","2","3"], [("1","0","a1"),("2","0","a2"),("3","0","a3")]),
              "D5": audit.hereditary(["0","1","2","3","4"], [("1","0","a1"),("2","0","a2"),("3","0","a3"),("4","3","a4")]),
              "E6": audit.hereditary(list("123456"), [("1","2","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","3","a5")]),
              "D7": audit.hereditary(list("1234567"), [("1","3","a1"),("2","3","a2"),("4","3","a3"),("5","4","a4"),("6","5","a5"),("7","6","a6")]),
              "crown1": build_crown(1), "crown2": build_crown(2), "nonstd3": build(3, True)}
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
    for k, c in sorted(counts.items()): print(f"  {c:4d}  {k}")
    for r in rows: print("ROW", r)
if __name__ == "__main__": main()
