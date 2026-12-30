#!/usr/bin/env python3
"""Census: at every (3,3) mesh with >=2 radeq columns, for each radeq column
P (top gamma): thinness of P's tau^- line, whether gamma lies on the tau^- orbit
of P or of a sibling radeq P' (capture), alpha(gamma), and ALL occurrences of
gamma as the cokernel of an irreducible mono (arrow) in the AR quiver.
Strata flags as in verify_double_radeq_slotfree_audit.py."""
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
exceptional = load("exc3", ROOT / "experiments/magnitude-module-categories/verify_exceptional_support_hall_diagnostics.py")
audit = load("audit3", ROOT / "experiments/magnitude-module-categories/verify_double_radeq_slotfree_audit.py")

def dv(m): return tuple(int(x) for x in m.dimension_vector)

def scan(tag, algebra, rows, counts, cap=800):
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
    inj = {i for i,m in enumerate(mods) if bool(value(m.is_injective))}
    simple = {i for i,m in enumerate(mods) if sum(dv(m)) == 1}
    meshinfo, alpha, tauinv, tau = {}, {}, {}, {}
    for i, mod in enumerate(mods):
        if i in proj: continue
        left, right = value(mod.almost_split_sequence)
        meshinfo[i] = (left, right); alpha[i] = len(value(right.source).decompose())
        t = identify(value(left.source)); tauinv[t] = i; tau[i] = t
    slots = Counter(); slot_owner = defaultdict(list)
    for z in proj:
        radz = value(mods[z].radical)
        if not value(radz.is_zero):
            for s in radz.decompose():
                sid = identify(s); slots[sid] += 1; slot_owner[sid].append(z)
    # tau-orbits: id and position (position 0 = projective / orbit start)
    orbit_of = {}
    oid = 0
    for x in range(len(mods)):
        if x in orbit_of: continue
        # walk back to the start
        cur = x
        while cur in tau: cur = tau[cur]
        pos = 0
        while True:
            orbit_of[cur] = (oid, pos); pos += 1
            if cur in tauinv: cur = tauinv[cur]
            else: break
        oid += 1
    # all arrows (irreducible maps) with mono + simple cokernel: occurrences of simple mono-charges
    occ = defaultdict(list)   # simple id -> list of (source id, target id, kind)
    for i, (left, right) in meshinfo.items():
        lowers, uppers = mesh_arms(left, right)
        for b in lowers:
            if value(b.is_injective):
                cok = value(b.cokernel_projection().range)
                if int(value(cok.dimension)) == 1:
                    occ[identify(cok)].append((identify(value(b.source)), i, "mesh"))
    for z in proj:
        radz = value(mods[z].radical)
        if value(radz.is_zero): continue
        summands = radz.decompose()
        if len(summands) == 1 and sum(dv(mods[z])) - sum(dv(summands[0])) == 1:
            # radical inclusion with simple cokernel = top z
            top = [s for s in simple if dv(mods[s]) == tuple(a-b for a,b in zip(dv(mods[z]), dv(summands[0])))]
            occ[top[0]].append((identify(summands[0]), z, "rad"))
    def orbit_forward(x):
        seq = [x]; cur = x
        while cur not in inj and cur in tauinv:
            cur = tauinv[cur]; seq.append(cur)
        return seq
    for i, (left, right) in meshinfo.items():
        if alpha[i] != 3: continue
        lowers, uppers = mesh_arms(left, right)
        p = sum(1 for a in uppers if value(a.is_injective)); q = sum(1 for b in lowers if value(b.is_injective))
        if (p, q) != (3, 3): continue
        cols = []
        for b, a in zip(lowers, uppers):
            midid = identify(value(b.source)); cok = value(a.cokernel_projection().range)
            radeq = midid in proj and int(value(cok.dimension)) == 1
            cols.append((midid, radeq, identify(cok) if radeq else None))
        radeq_cols = [(m, g) for m, r, g in cols if r]
        if len(radeq_cols) < 2: continue
        counts["multi_radeq_meshes"] += 1
        for (P, g) in radeq_cols:
            counts["radeq_columns"] += 1
            orb = orbit_forward(P)
            thin = all(alpha.get(x, 1) == 1 for x in orb[1:]) and all(slots.get(x, 0) == 0 for x in orb[:-1]) and orb[-1] in inj
            own = g in orb
            sib = any(g in orbit_forward(P2) for (P2, g2) in radeq_cols if P2 != P)
            ag = alpha.get(g, 0)
            occs = occ.get(g, [])
            n_occ = len(occs)
            where = []
            for (src, tgt, kind) in occs:
                if tgt == P: where.append("self")
                elif tgt in orb: where.append(f"ownorb@{orb.index(tgt)}")
                elif any(tgt in orbit_forward(P2) for (P2, g2) in radeq_cols if P2 != P): where.append("siborb")
                else: where.append(f"else({kind},{sum(dv(mods[tgt]))})")
            key = (thin, own, sib, n_occ >= 2, ag)
            counts[("profile", "thin" if thin else "branched", "own" if own else ("sib" if sib else "nocap"), "occ>=2" if n_occ>=2 else "OCC=1", f"alpha(g)={ag}")] += 1
            if "--detail" in sys.argv and not (own or sib):
                det = {"P": orbit_of[P], "X": orbit_of[i], "sibs": [orbit_of[P2] for (P2,g2) in radeq_cols if P2 != P],
                       "B": [orbit_of[m] for m,r,gg in cols if not r], "tau_g": orbit_of.get(tau.get(g)), "g": orbit_of[g],
                       "E": [orbit_of[identify(value(bb.source))] for bb in mesh_arms(*meshinfo[g])[0]] if g in meshinfo else None,
                       "slots_on_line": [(k, slots.get(x,0)) for k,x in enumerate(orb) if slots.get(x,0)]}
                det["slotZ"] = [(k, orbit_of[z], sum(dv(mods[z]))) for k, x in enumerate(orb) for z in slot_owner.get(x, [])]
                print("DETAIL", tag, i, P, det)
            if n_occ < 2 or not (own or sib):
                rows.append((tag, i, P, "thin" if thin else "branched", own, sib, ag, n_occ, where, [sum(dv(mods[x])) for x in orb]))

def main():
    rows, counts = [], Counter(); algebras = 0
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
        for tag, alg in fx.items(): scan(tag, alg, rows, counts); algebras += 1
    if "--inc4" in sys.argv:
        for number, relation in enumerate(exceptional.connected_posets(4)):
            if exceptional.positive_definite_tits(4, relation):
                scan(f"inc4_{number}", exceptional.incidence_algebra(4, relation), rows, counts); algebras += 1
    for size in (5, 6):
        flag = f"--inc{size}"
        if flag not in sys.argv: continue
        pos = sys.argv.index(flag); lo, hi = int(sys.argv[pos+1]), int(sys.argv[pos+2])
        posets = [r for r in exceptional.connected_posets(size) if exceptional.positive_definite_tits(size, r)]
        for number in range(lo, min(hi, len(posets))):
            scan(f"inc{size}_{number}", exceptional.incidence_algebra(size, posets[number]), rows, counts); algebras += 1
    print(f"algebras={algebras}")
    for k, c in sorted(counts.items(), key=str): print(f"  {k}: {c}")
    print("EXCEPTIONAL rows (occ<2 or not captured on own/sibling orbit):")
    for r in rows: print("  ", r)
if __name__ == "__main__": main()
