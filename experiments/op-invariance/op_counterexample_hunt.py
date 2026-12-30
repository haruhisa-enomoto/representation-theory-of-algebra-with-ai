"""Thorough counterexample hunt for Conjecture OP (owner-directed).

Per algebra A, up to three computations:
  (1) profile_Q(A):   Fac-closure BFS (trace-top criterion) - as before;
  (2) profile_Q(A^op): same pipeline on the opposite config;
  (3) profile_S(A):   INDEPENDENT direct sub-closure BFS over A itself:
        z in Sub(add C)  iff  the joint map z -> (sum of all homs z -> M, M in C)
        is injective (kernel rank test on the stacked hom matrices - the same
        QPA IMG data read as full matrices from source-basis image vectors).
OP predicts (1) = (2); duality predicts (2) = (3); triple agreement validates
both the conjecture instance and the pipeline.

Phases: (A) all in-degree<=1 zoo algebras; (B) binomial zoo batch (OP never
tested there); (C) additional monomial batch incl. larger cases.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict, deque
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from subcat.qpa_pipeline_lib import run_gap_program
from fd_config_sanitizer import sanitize_fd_config
from selfinjective_palindromy_sweep import call, gap_block
from op_invariance_sweep import op_config
import rank_cube_attack as RCA


def gap_data(cfg, cid):
    cfg, _ = sanitize_fd_config(cfg)
    call("POST", "/api/algebra", cid, cfg)
    call("GET", "/api/rf-algebra", cid)
    inds = list(map(str, call("GET", "/api/indec/all", cid)))
    projs = set(map(str, call("GET", "/api/indec/proj", cid)))
    bricks = set(map(str, call("GET", "/api/indec/brick", cid)))
    walk_names = [m for m in inds if m not in projs]
    arrows = {a["label"]: (a["from"], a["to"]) for a in cfg["quiver"]["arrows"]}
    block = gap_block(0, cfg, walk_names, arrows, bricks)
    status, out = run_gap_program('LoadPackage("qpa");;\n' + block + "\nQUIT;", 300)
    out = out.replace("\\\n", "")
    if "IMG" not in out:
        return None, f"GAP fail ({status})"
    IMG = defaultdict(list)
    DIMS = []
    for line in out.splitlines():
        p = line.split()
        if not p:
            continue
        if p[0] == "IMG":
            IMG[(int(p[2]), int(p[3]))].append(tuple(Fraction(t) for t in p[4:]))
        elif p[0] == "DIMS":
            DIMS = [int(x) for x in p[2:]]
        elif p[0] == "ENDCHK" and p[3] != "1":
            return None, "END anchor failed"
        elif p[0] == "ISO":
            return None, f"module list duplicate {p[2]} {p[3]}"
        elif p[0] == "NOTINDEC":
            return None, f"module list non-indec {p[2]}"
    return (IMG, DIMS), None


def profiles_from_data(IMG, DIMS, want_sub=False):
    n = len(DIMS)
    fc = {}

    def FAC(C, z):
        key = (C, z)
        if key not in fc:
            fc[key] = RCA.rank([v for m in C for v in IMG.get((m + 1, z + 1), [])]) == DIMS[z]
        return fc[key]

    def clQ(X):
        C = set(X)
        ch = True
        while ch:
            ch = False
            for z in range(n):
                if z not in C and FAC(frozenset(C), z):
                    C.add(z)
                    ch = True
        return frozenset(C)

    def bfs(cl):
        bot = cl(frozenset())
        fam = {bot}
        dq = deque([bot])
        while dq:
            C = dq.popleft()
            for z in range(n):
                if z in C:
                    continue
                D = cl(C | {z})
                if D not in fam:
                    fam.add(D)
                    dq.append(D)
        poly = [0] * (n + 1)
        for C in fam:
            poly[len(C)] += 1
        return poly

    pq = bfs(clQ)
    if not want_sub:
        return pq, None
    # SUB side: z in Sub(add C) iff stacked matrices of homs z -> M (M in C)
    # have joint kernel 0. IMG[(z+1, m+1)] holds, for each hom z -> M, the images
    # of z's basis vectors CONCATENATED per hom: each hom contributes dim(z)
    # consecutive vectors = the columns of its matrix. Joint kernel rank test:
    # build the matrix with rows indexed by z-basis, columns stacked over homs.
    sc = {}

    def SUB(C, z):
        key = (C, z)
        if key in sc:
            return sc[key]
        dz = DIMS[z]
        vecs = []  # one row per z-basis vector, entries stacked over homs
        rows = [[] for _ in range(dz)]
        for m in C:
            data = IMG.get((z + 1, m + 1), [])
            nh = len(data) // dz if dz else 0
            for h in range(nh):
                block_ = data[h * dz:(h + 1) * dz]
                for r in range(dz):
                    rows[r].extend(block_[r])
        if dz == 0:
            sc[key] = True
            return True
        if not rows[0]:
            sc[key] = False
            return False
        sc[key] = RCA.rank(rows) == dz
        return sc[key]

    def clS(X):
        C = set(X)
        ch = True
        while ch:
            ch = False
            for z in range(n):
                if z not in C and SUB(frozenset(C), z):
                    C.add(z)
                    ch = True
        return frozenset(C)

    ps = bfs(clS)
    return pq, ps


def run_case(name, cfg, crosscheck=False):
    d1, e1 = gap_data(cfg, f"hunt_{name}_A")
    d2, e2 = gap_data(op_config(cfg), f"hunt_{name}_O")
    if d1 is None or d2 is None:
        return "ERR", f"{e1 or ''} {e2 or ''}"
    pq_A, ps_A = profiles_from_data(*d1, want_sub=crosscheck)
    pq_O, _ = profiles_from_data(*d2, want_sub=False)
    op_ok = (pq_A == pq_O)
    if crosscheck:
        dual_ok = (ps_A == pq_O)
        return ("MATCH" if op_ok and dual_ok else "MISMATCH",
                f"opOK={op_ok} dualOK={dual_ok}" +
                ("" if op_ok and dual_ok else f" Q(A)={pq_A} Q(op)={pq_O} S(A)={ps_A}"))
    return ("MATCH" if op_ok else "MISMATCH",
            "" if op_ok else f" Q(A)={pq_A} Q(op)={pq_O}")


def main():
    FILES = ["data/wide_3simple_fd_backend_matching.json",
             "data/wide_3simple_fd_long_relation_matching.json"]
    seen, rows = set(), []
    for path in FILES:
        for row in json.load(open(path)).get("rows", []):
            cfg = row.get("config", {})
            if "bricks" not in row:
                continue
            key = json.dumps(cfg, sort_keys=True)
            if key in seen:
                continue
            seen.add(key)
            rows.append(row)

    def indeg_le1(cfg):
        d = defaultdict(int)
        for a in cfg["quiver"]["arrows"]:
            d[a["to"]] += 1
        return max(d.values(), default=0) <= 1

    phaseA = [r for r in rows if not r["config"].get("biRelations")
              and indeg_le1(r["config"])]
    degenerate_binomial = []
    phaseB = []
    for r in rows:
        if not r["config"].get("biRelations"):
            continue
        _, actions = sanitize_fd_config(r["config"])
        if actions:
            degenerate_binomial.append(r)
            continue
        phaseB.append(r)
    phaseB = phaseB[:40]
    phaseC = [r for r in rows if not r["config"].get("biRelations")
              and not indeg_le1(r["config"])][:60]

    tot = defaultdict(int)
    mismatches = []
    for tag, batch, cross_every in [("A(indeg<=1)", phaseA, 3),
                                    ("B(binomial)", phaseB, 5),
                                    ("C(monomial)", phaseC, 6)]:
        for k, row in enumerate(batch):
            nb = max(row.get("num_bricks", 0), row.get("num_indecs", 0))
            if nb > 16:
                tot["skipped_big"] += 1
                continue
            cross = (k % cross_every == 0)
            verdict, detail = run_case(f"{tag}_{k}", row["config"], crosscheck=cross)
            tot[verdict] += 1
            tot[f"{verdict}_{tag}"] += 1
            if verdict == "MISMATCH":
                mismatches.append((row["case"], detail))
                print(f"*** MISMATCH {row['case']}: {detail}")
            elif verdict == "ERR":
                tot["err_detail_" + (detail or "")[:30]] += 0
            if (tot["MATCH"] + tot["MISMATCH"] + tot["ERR"]) % 20 == 0:
                print(f"  progress: {dict(tot)}")
    print("\nFINAL:", dict(tot))
    print("deleted degenerate binomial rows:", len(degenerate_binomial))
    print("mismatches:", mismatches)


if __name__ == "__main__":
    main()
