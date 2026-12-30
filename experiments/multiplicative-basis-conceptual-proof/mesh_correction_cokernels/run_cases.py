import json
import sys
import time

import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meshcoker import *  # noqa

OUT = os.environ.get("MESHCOKER_OUT", "data/multiplicative-basis-conceptual-proof/mesh-correction-cokernels/")


def build(case, signed):
    kind = case[0]
    if kind == "rooted":
        _, tree, s, rho = case
        return rooted_quotient(tree, s, rho, signed)
    else:
        _, n, r = case
        return even_A_quotient(n, r, signed)


def run_case(case, label, brute=False, bigp=2147483647):
    results = []
    for signed in (False, True):
        t0 = time.time()
        Q = build(case, signed)
        rec = {"case": label, "coeff": "signed" if signed else "ones", "nverts": len(Q.verts),
               "narrows": len(Q.arrows), "loops": len(Q.loops), "multi": len(Q.multi)}
        try:
            C = MeshCategory(Q, Ring(None))
        except NonUnitPivot as e:
            rec["error"] = "nonunit pivot over Z"
            results.append(rec)
            print(rec, flush=True)
            continue
        except InfiniteDimensional:
            rec["error"] = "infinite-dimensional"
            results.append(rec)
            print(rec, flush=True)
            continue
        rec["top"] = C.top
        rec["total_dim"] = C.total_dim()
        # field pipelines as independent check of dimensions
        C2 = MeshCategory(Q, Ring(2))
        Cp = MeshCategory(Q, Ring(bigp))
        rec["dims_agree_F2_bigp"] = (C2.total_dim() == rec["total_dim"] == Cp.total_dim()
                                     and C2.top == C.top == Cp.top)
        per_m = []
        for m in range(2, C.top):
            rows, cols, entries = C.derivative(m)
            summ = coker_summary(rows, cols, entries)
            # independent field checks with independently chosen bases
            r2, c2, e2 = C2.derivative(m)
            rp, cp, ep = Cp.derivative(m)
            summ["dimF2_direct"] = len(r2) - rank_mod_p(r2, c2, e2, 2)
            summ["dimQ_direct"] = len(rp) - rank_mod_p(rp, cp, ep, bigp)
            summ["m"] = m
            summ["d"] = m + 1
            if brute:
                bf = brute_force_coker(Q, m)
                summ["brute"] = None if bf is None else (bf["dimQ"], bf["dimF2"], bf["torsion"])
            per_m.append(summ)
        rec["per_m"] = per_m
        # gap check: dim C_m(u,v) for arrows a:u->v, m>=2
        gap = {}
        for a, (u, v, lab) in enumerate(Q.arrows):
            for m in range(2, C.top + 1):
                dm = C.dim(m, u, v)
                if dm:
                    gap[m] = gap.get(m, 0) + dm
        rec["arrow_parallel_dims"] = gap  # m -> total dim over arrows
        # brick hypothesis over F_2 and over big prime
        hb2, T2 = C2.brick_hypothesis()
        hbp, Tp = Cp.brick_hypothesis()
        rec["brick_F2"] = hb2
        rec["brick_Q"] = hbp
        rec["brick_residual_F2"] = [str(t) for t in T2]
        rec["time"] = round(time.time() - t0, 2)
        results.append(rec)
        line = "%-28s %-6s n=%d top=%d dim=%d brick(F2,Q)=(%s,%s) t=%.1fs" % (
            label, rec["coeff"], rec["nverts"], C.top, rec["total_dim"], hb2, hbp, rec["time"])
        print(line, flush=True)
        for s_ in per_m:
            flag = ""
            if s_["dimQ"] or s_["dimF2"] or s_["torsion"]:
                flag = "  <-- coker: Q=%d F2=%d tors=%s" % (s_["dimQ"], s_["dimF2"], s_["torsion"])
            chk = "" if (s_["dimF2"] == s_["dimF2_direct"] and s_["dimQ"] == s_["dimQ_direct"]) else "  !!MISMATCH field check"
            bf = ""
            if "brute" in s_:
                bf = "  brute=%s" % (s_["brute"],)
                if s_["brute"] is not None and s_["brute"] != (s_["dimQ"], s_["dimF2"], s_["torsion"]):
                    bf += " !!MISMATCH"
            if flag or chk or bf:
                print("    m=%2d d=%2d rows=%4d cols=%4d%s%s%s" % (s_["m"], s_["d"], s_["rows"], s_["cols"], flag, chk, bf), flush=True)
        print("    parallel-arrow dims by m:", gap, flush=True)
    return results


if __name__ == "__main__":
    which = sys.argv[1]
    all_results = []
    cases = []
    if which == "pilot":
        for n in (2, 3, 4):
            for s in (1, 2, 3):
                cases.append((("rooted", tree_A(n), s, "id"), "A%d s=%d id" % (n, s), True))
        cases.append((("rooted", tree_A(3, 1), 1, "refl"), "A3 s=1 refl", True))
        cases.append((("rooted", tree_A(3, 1), 2, "refl"), "A3 s=2 refl", True))
        cases.append((("evenA", 2, 1), "A4 eta^1", True))
        cases.append((("evenA", 2, 3), "A4 eta^3", True))
        cases.append((("evenA", 2, 2), "A4 eta^2(=s1)", True))
        cases.append((("rooted", tree_D(4), 1, "id"), "D4 s=1 id", True))
        cases.append((("rooted", tree_D(4), 2, "id"), "D4 s=2 id", True))
        cases.append((("rooted", tree_D(4), 1, "swap12"), "D4 s=1 swap", True))
        cases.append((("rooted", tree_D(4), 1, "cyc123"), "D4 s=1 cyc", True))
    elif which == "small":
        for n in (2, 3, 4, 5):
            for s in (1, 2, 3, 4):
                cases.append((("rooted", tree_A(n), s, "id"), "A%d s=%d id" % (n, s), False))
        for n in (3, 5):
            for s in (1, 2, 3, 4):
                cases.append((("rooted", tree_A(n, (n - 1) // 2), s, "refl"), "A%d s=%d refl" % (n, s), False))
        for n in (2, 3):
            for r in (1, 3, 5, 7):
                cases.append((("evenA", n, r), "A%d eta^%d" % (2 * n, r), False))
        for s in (1, 2, 3, 4):
            for rho in ("id", "swap12", "cyc123", "cyc132"):
                cases.append((("rooted", tree_D(4), s, rho), "D4 s=%d %s" % (s, rho), False))
        for n in (5, 6):
            for s in (1, 2, 3, 4):
                for rho in ("id", "swap12"):
                    cases.append((("rooted", tree_D(n), s, rho), "D%d s=%d %s" % (n, s, rho), False))
        for s in (1, 2, 3, 4):
            for rho in ("id", "refl"):
                cases.append((("rooted", tree_E(6), s, rho), "E6 s=%d %s" % (s, rho), False))
    elif which == "priority":
        cases.append((("rooted", tree_E(7), 3, "id"), "E7 s=3 id", False))
        cases.append((("rooted", tree_E(6), 4, "refl"), "E6 s=4 refl", False))
        cases.append((("rooted", tree_D(5), 3, "id"), "D5 s=3 id", False))
        cases.append((("rooted", tree_D(5), 2, "swap12"), "D5 s=2 swap12", False))
        cases.append((("rooted", tree_D(6), 3, "id"), "D6 s=3 id", False))
        cases.append((("rooted", tree_D(7), 4, "swap12"), "D7 s=4 swap12", False))
        cases.append((("rooted", tree_D(7), 5, "id"), "D7 s=5 id", False))
        cases.append((("rooted", tree_D(7), 3, "id"), "D7 s=3 id", False))
        cases.append((("rooted", tree_E(7), 7, "id"), "E7 s=7 id", False))
        cases.append((("rooted", tree_E(8), 3, "id"), "E8 s=3 id", False))
    elif which == "e8":
        cases.append((("rooted", tree_E(8), 7, "id"), "E8 s=7 id", False))
        cases.append((("rooted", tree_E(8), 13, "id"), "E8 s=13 id", False))
    elif which == "e7more":
        for s in (1, 2, 4, 5, 6):
            cases.append((("rooted", tree_E(7), s, "id"), "E7 s=%d id" % s, False))
        for s in (1, 2):
            cases.append((("rooted", tree_E(8), s, "id"), "E8 s=%d id" % s, False))
    for case, label, brute in cases:
        all_results += run_case(case, label, brute=brute)
    with open(OUT + "results_%s.json" % which, "w") as f:
        json.dump(all_results, f, indent=1, default=str)
