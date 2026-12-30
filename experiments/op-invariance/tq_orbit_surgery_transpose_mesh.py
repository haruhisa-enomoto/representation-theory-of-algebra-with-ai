"""Orbit-removal surgery, ladder transpose symmetry, and the mesh-category
identification for TQ-OP.

Parts (all on random valid translation quivers; nonterm = bad; engine
semantics identical to ladder_profile_translation_quivers.ladder_good):

A. Orbit-removal surgery: removing a full non-cyclic tau-orbit O is
   defect-free on BOTH sides:
       LP_k(G) = LP_k(G - O) + M_k,   LP_k(G^rev) = LP_k((G-O)^rev) + M'_k,
   M_k / M'_k = deletable k-sets meeting O.  Also tests the per-trace
   reflection refinement (EXPECTED TO FAIL: recorded as a no-go).

B. Transpose symmetry of ladder layers: with M_r(y,x) = L^{(x)}_r(y)
   (pure recursion, no early stop), the reversed structure satisfies
   M'_r = M_r^T, for full and induced substructures.

C. Confluence: the truncated sequence satisfies the RIGHT recursion
   M_r = (M_{r-1}A - M_{r-2}T)_+ as well as the left one; raw
   (untruncated) left/right values differ, but only at entries where
   both are <= 0.

D. Mesh-category identification: M_r(y,x) equals the graded Hom
   dimension dim_r Hom_{k(G)}(y,x) of the path category modulo the
   mesh ideal (rank computed modulo a large prime).

E. No-go: the multiset of local data (H_D, P cap D, I cap D) over
   k-subsets is NOT closed under transposition + P/I swap.

Run from repo root:
    uv run python experiments/op-invariance/tq_orbit_surgery_transpose_mesh.py
"""
from __future__ import annotations

import itertools
import json
import random
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from ladder_profile_translation_quivers import ladder_good, reverse_tq


# ------------------------------------------------------------ generators

def gen_orbits(n, tau):
    verts = list(range(n))
    pairs = [(y, x) for x in verts for y in verts if y != x]
    idx = {p: i for i, p in enumerate(pairs)}
    parent = list(range(len(pairs)))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    forbidden = set()
    for (y, x) in pairs:
        if x in tau:
            q = (tau[x], y)
            if q[0] == q[1]:
                forbidden.add(find(idx[(y, x)]))
            else:
                union(idx[(y, x)], idx[q])
    forbidden = {find(r) for r in forbidden}
    roots = sorted(set(find(i) for i in range(len(pairs))))
    return pairs, idx, find, [r for r in roots if r not in forbidden]


def connected_used(tq):
    used = set(v for e in tq["arrows"] for v in e)
    if len(used) != tq["n"]:
        return False
    adj = defaultdict(list)
    for (a, b) in tq["arrows"]:
        adj[a].append(b)
        adj[b].append(a)
    s = next(iter(used))
    seen = {s}
    stack = [s]
    while stack:
        v = stack.pop()
        for w in adj[v]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return seen == used


def rand_tq(n, rng):
    verts = list(range(n))
    while True:
        dom_size = rng.randint(1, n)
        dom = tuple(rng.sample(verts, dom_size))
        img = tuple(rng.sample(verts, dom_size))
        tau = dict(zip(dom, img))
        pairs, idx, find, free = gen_orbits(n, tau)
        if not free:
            continue
        bits = rng.getrandbits(len(free))
        if bits == 0:
            continue
        chosen = {free[i] for i in range(len(free)) if bits >> i & 1}
        arrows = [p for p in pairs if find(idx[p]) in chosen]
        tq = {"n": n, "arrows": arrows, "tau": dict(tau)}
        if connected_used(tq):
            return tq


def deletable(tq, D, cap=400):
    n = tq["n"]
    in_nbrs = defaultdict(list)
    for (s, t) in tq["arrows"]:
        in_nbrs[t].append(s)
    pm = sum(1 << v for v in range(n) if v not in tq["tau"])
    good, term = ladder_good(n, in_nbrs, tq["tau"], pm,
                             sum(1 << v for v in D), cap)
    return term and good


def tau_chains(n, tau):
    """Non-cyclic tau-orbits as lists top(projective) .. bottom(injective)."""
    taurev = {v: k for k, v in tau.items()}
    seen, chains = set(), []
    for v in range(n):
        if v in seen:
            continue
        cur, walk = v, [v]
        cyc = False
        while cur in tau:
            cur = tau[cur]
            if cur in walk:
                cyc = True
                break
            walk.append(cur)
        if cyc:
            for w in walk:
                seen.add(w)
            continue
        top = walk[-1]
        orb = [top]
        while orb[-1] in taurev:
            orb.append(taurev[orb[-1]])
        for w in orb:
            seen.add(w)
        chains.append(orb)
    return chains


def remove_set(tq, O):
    Oset = set(O)
    keep = [v for v in range(tq["n"]) if v not in Oset]
    rel = {v: i for i, v in enumerate(keep)}
    return {"n": len(keep),
            "arrows": [(rel[a], rel[b]) for (a, b) in tq["arrows"]
                       if a not in Oset and b not in Oset],
            "tau": {rel[k]: rel[v] for k, v in tq["tau"].items()
                    if k not in Oset and v not in Oset}}


# ------------------------------------------------------------ matrix ladder

def induced_AT(tq, D):
    """0/1 matrices A (arrows) and T (guarded tau) of the induced structure."""
    Dl = sorted(D)
    idx = {v: i for i, v in enumerate(Dl)}
    d = len(Dl)
    in_nbrs = defaultdict(list)
    for (s, t) in tq["arrows"]:
        in_nbrs[t].append(s)
    A = [[0] * d for _ in range(d)]
    for v in Dl:
        for u in in_nbrs[v]:
            if u in D:
                A[idx[u]][idx[v]] = 1
    T = [[0] * d for _ in range(d)]
    for v in Dl:
        tv = tq["tau"].get(v)
        if tv is not None and tv in D and any(A[idx[u]][idx[v]] for u in Dl):
            T[idx[tv]][idx[v]] = 1
    return Dl, A, T


def mat_mul(X, Y):
    d = len(X)
    return [[sum(X[i][k] * Y[k][j] for k in range(d)) for j in range(d)]
            for i in range(d)]


def mat_pos(X):
    return [[max(0, e) for e in row] for row in X]


def mat_sub(X, Y):
    return [[a - b for a, b in zip(rx, ry)] for rx, ry in zip(X, Y)]


def ladder_matrices(A, T, R):
    d = len(A)
    I = [[1 if i == j else 0 for j in range(d)] for i in range(d)]
    Ms = [I, [row[:] for row in A]]
    for _ in range(2, R + 1):
        Ms.append(mat_pos(mat_sub(mat_mul(A, Ms[-1]), mat_mul(T, Ms[-2]))))
    return Ms


# ------------------------------------------------------------ mesh dims

PRIME = 1000003


def rank_mod(rows, ncols):
    mat = [r[:] for r in rows]
    rank = 0
    nr = len(mat)
    for col in range(ncols):
        piv = None
        for i in range(rank, nr):
            if mat[i][col] % PRIME:
                piv = i
                break
        if piv is None:
            continue
        mat[rank], mat[piv] = mat[piv], mat[rank]
        inv = pow(mat[rank][col], PRIME - 2, PRIME)
        mat[rank] = [(e * inv) % PRIME for e in mat[rank]]
        for i in range(nr):
            if i != rank and mat[i][col] % PRIME:
                f = mat[i][col]
                mat[i] = [(a - f * b) % PRIME for a, b in zip(mat[i], mat[rank])]
        rank += 1
        if rank == nr:
            break
    return rank


def mesh_dims(tq, R):
    n = tq["n"]
    tau = tq["tau"]
    out_nbrs = defaultdict(list)
    in_nbrs = defaultdict(list)
    for (s, t) in tq["arrows"]:
        out_nbrs[s].append(t)
        in_nbrs[t].append(s)
    paths = [defaultdict(list) for _ in range(R + 1)]
    for v in range(n):
        paths[0][(v, v)].append((v,))
    for r in range(1, R + 1):
        for (s, e), pl in paths[r - 1].items():
            for w in out_nbrs[e]:
                for p in pl:
                    paths[r][(s, w)].append(p + (w,))
    meshes = [(tau[v], v, in_nbrs[v]) for v in tau if in_nbrs[v]]
    dims = {}
    for r in range(R + 1):
        for (s, e), pl in paths[r].items():
            pidx = {p: i for i, p in enumerate(pl)}
            rows = []
            for (tv, v, ws) in meshes:
                for l1 in range(r - 1):
                    l2 = r - 2 - l1
                    for q in paths[l1].get((s, tv), []):
                        for q2 in paths[l2].get((v, e), []):
                            row = [0] * len(pl)
                            for w in ws:
                                row[pidx[q + (w,) + q2]] += 1
                            if any(row):
                                rows.append(row)
            dims[(s, e, r)] = len(pl) - (rank_mod(rows, len(pl)) if rows else 0)
    return dims


# ------------------------------------------------------------ parts

def part_a():
    rng = random.Random(555777)
    eq_fail = trace_fail = tested = 0
    for _ in range(200):
        n = rng.choice([4, 5, 6])
        tq = rand_tq(n, rng)
        chains = tau_chains(n, tq["tau"])
        if not chains:
            continue
        O = rng.choice(chains)
        tqr = reverse_tq(tq)
        sub = remove_set(tq, O)
        subr = reverse_tq(sub)
        m = sub["n"]
        LP = [0] * (n + 1)
        LPr = [0] * (n + 1)
        Ms = [0] * (n + 1)
        Mr = [0] * (n + 1)
        Lsub = [0] * (m + 1)
        Lsubr = [0] * (m + 1)
        Oset = set(O)
        trace_Q = defaultdict(int)
        trace_S = defaultdict(int)
        for r in range(n + 1):
            for comb in itertools.combinations(range(n), r):
                S = set(comb)
                dq = deletable(tq, S)
                ds = deletable(tqr, S)
                if dq:
                    LP[r] += 1
                if ds:
                    LPr[r] += 1
                T = frozenset(S & Oset)
                if T:
                    if dq:
                        Ms[r] += 1
                        trace_Q[(T, r)] += 1
                    if ds:
                        Mr[r] += 1
                        trace_S[(T, r)] += 1
        for r in range(m + 1):
            for comb in itertools.combinations(range(m), r):
                S = set(comb)
                if deletable(sub, S):
                    Lsub[r] += 1
                if deletable(subr, S):
                    Lsubr[r] += 1
        tested += 1
        ok1 = all(LP[r] == (Lsub[r] if r <= m else 0) + Ms[r]
                  for r in range(n + 1))
        ok2 = all(LPr[r] == (Lsubr[r] if r <= m else 0) + Mr[r]
                  for r in range(n + 1))
        if not (ok1 and ok2):
            eq_fail += 1
            continue
        L = len(O)
        pos = {v: i for i, v in enumerate(O)}

        def refl(T):
            return frozenset(O[L - 1 - pos[v]] for v in T)

        if any(trace_S.get((refl(T), r), 0) != c
               for (T, r), c in trace_Q.items()):
            trace_fail += 1
    return {"tested": tested, "surgery_eq_failures": eq_fail,
            "trace_reflection_failures": trace_fail}


def part_b():
    rng = random.Random(987654)
    R = 24
    fails = tested = 0
    for _ in range(120):
        n = rng.choice([4, 5, 6])
        tq = rand_tq(n, rng)
        tqr = reverse_tq(tq)
        Ds = [set(range(n))]
        for _ in range(2):
            Ds.append(set(rng.sample(range(n), rng.randint(2, n))))
        for D in Ds:
            Dl, A, T = induced_AT(tq, D)
            _, Ar, Tr = induced_AT(tqr, D)
            Q = ladder_matrices(A, T, R)
            S = ladder_matrices(Ar, Tr, R)
            tested += 1
            d = len(Dl)
            if any(Q[r][i][j] != S[r][j][i]
                   for r in range(R + 1) for i in range(d) for j in range(d)):
                fails += 1
    return {"structures": tested, "R": R, "failures": fails}


def part_c():
    rng = random.Random(1357911)
    R = 25
    right_fail = tested = 0
    for _ in range(150):
        n = rng.choice([4, 5, 6])
        tq = rand_tq(n, rng)
        Ds = [set(range(n))]
        for _ in range(2):
            Ds.append(set(rng.sample(range(n), rng.randint(2, n))))
        for D in Ds:
            _, A, T = induced_AT(tq, D)
            Ms = ladder_matrices(A, T, R)
            tested += 1
            for r in range(2, R + 1):
                right = mat_pos(mat_sub(mat_mul(Ms[r - 1], A),
                                        mat_mul(Ms[r - 2], T)))
                if right != Ms[r]:
                    right_fail += 1
                    break
    rng2 = random.Random(8675309)
    diff = both_nonpos = viol = raw_structs = 0
    for _ in range(150):
        n = rng2.choice([4, 5, 6])
        tq = rand_tq(n, rng2)
        Ds = [set(range(n))]
        for _ in range(2):
            Ds.append(set(rng2.sample(range(n), rng2.randint(2, n))))
        for D in Ds:
            _, A, T = induced_AT(tq, D)
            d = len(A)
            I = [[1 if i == j else 0 for j in range(d)] for i in range(d)]
            Ms = [I, [row[:] for row in A]]
            raw_structs += 1
            for r in range(2, R + 1):
                rawL = mat_sub(mat_mul(A, Ms[-1]), mat_mul(T, Ms[-2]))
                rawR = mat_sub(mat_mul(Ms[-1], A), mat_mul(Ms[-2], T))
                for i in range(d):
                    for j in range(d):
                        if rawL[i][j] != rawR[i][j]:
                            diff += 1
                            if rawL[i][j] <= 0 and rawR[i][j] <= 0:
                                both_nonpos += 1
                            else:
                                viol += 1
                Ms.append(mat_pos(rawL))
    return {"structures": tested, "R": R, "right_recursion_failures": right_fail,
            "raw_structures": raw_structs, "raw_diff_entries": diff,
            "raw_diff_both_nonpositive": both_nonpos,
            "raw_diff_violations": viol}


def part_d():
    rng = random.Random(192837)
    R = 6
    match = mismatch = 0
    for _ in range(40):
        n = rng.choice([4, 5])
        tq = rand_tq(n, rng)
        dims = mesh_dims(tq, R)
        _, A, T = induced_AT(tq, set(range(n)))
        Ms = ladder_matrices(A, T, R)
        ok = all(Ms[r][y][x] == dims.get((y, x, r), 0)
                 for r in range(R + 1) for y in range(n) for x in range(n))
        if ok:
            match += 1
        else:
            mismatch += 1
    return {"tqs": 40, "R": R, "match": match, "mismatch": mismatch}


def part_e():
    rng = random.Random(31415)
    closed_ok = closed_fail = 0

    def H_matrix(tq, D, R=60):
        Dl, A, T = induced_AT(tq, D)
        d = len(Dl)
        I = [[1 if i == j else 0 for j in range(d)] for i in range(d)]
        Ms = [I, [row[:] for row in A]]
        H = [[1 if A[i][j] else 0 for j in range(d)] for i in range(d)]
        for _ in range(2, R + 1):
            Ms.append(mat_pos(mat_sub(mat_mul(A, Ms[-1]), mat_mul(T, Ms[-2]))))
            for i in range(d):
                for j in range(d):
                    if Ms[-1][i][j]:
                        H[i][j] = 1
            if not any(any(row) for row in Ms[-1]):
                break
        return Dl, H

    def canon(H, Pf, If, d):
        best = None
        for perm in itertools.permutations(range(d)):
            s = (tuple(H[perm[i]][perm[j]] for i in range(d) for j in range(d))
                 + tuple(Pf[perm[i]] for i in range(d))
                 + tuple(If[perm[i]] for i in range(d)))
            if best is None or s < best:
                best = s
        return best

    for _ in range(60):
        n = rng.choice([5, 6])
        tq = rand_tq(n, rng)
        P = set(v for v in range(n) if v not in tq["tau"])
        Iv = set(range(n)) - set(tq["tau"].values())
        for k in (3, 4):
            fwd = Counter()
            bwd = Counter()
            for comb in itertools.combinations(range(n), k):
                D = set(comb)
                Dl, H = H_matrix(tq, D)
                d = len(Dl)
                Pf = [1 if v in P else 0 for v in Dl]
                If = [1 if v in Iv else 0 for v in Dl]
                fwd[canon(H, Pf, If, d)] += 1
                HT = [[H[j][i] for j in range(d)] for i in range(d)]
                bwd[canon(HT, If, Pf, d)] += 1
            if fwd == bwd:
                closed_ok += 1
            else:
                closed_fail += 1
    return {"tq_k_pairs": closed_ok + closed_fail,
            "closed": closed_ok, "not_closed": closed_fail}


def main():
    t0 = time.time()
    results = {}
    for name, fn in [("A_orbit_surgery", part_a),
                     ("B_transpose_symmetry", part_b),
                     ("C_confluence", part_c),
                     ("D_mesh_dims", part_d),
                     ("E_local_data_no_go", part_e)]:
        t = time.time()
        results[name] = fn()
        results[name]["seconds"] = round(time.time() - t, 1)
        print(name, results[name])
    results["total_seconds"] = round(time.time() - t0, 1)

    data_path = REPO_ROOT / "data" / "op-invariance" / \
        "tq_orbit_surgery_transpose_mesh.json"
    data_path.write_text(json.dumps(results, indent=2))

    md = ["# Orbit surgery, transpose symmetry, mesh identification",
          "",
          "Generated by `experiments/op-invariance/"
          "tq_orbit_surgery_transpose_mesh.py`.",
          ""]
    a = results["A_orbit_surgery"]
    md.append(f"- Part A: {a['tested']} random TQs (seed 555777, n=4..6), "
              f"one random non-cyclic tau-orbit each: orbit-removal surgery "
              f"equations failed {a['surgery_eq_failures']} times "
              f"(defect-free on both sides); per-trace reflection refinement "
              f"failed on {a['trace_reflection_failures']} (no-go).")
    b = results["B_transpose_symmetry"]
    md.append(f"- Part B: {b['structures']} (TQ, D) structures (seed 987654), "
              f"layers r <= {b['R']}: transpose symmetry M'_r = M_r^T failed "
              f"{b['failures']} times.")
    c = results["C_confluence"]
    md.append(f"- Part C: {c['structures']} structures (seed 1357911): right "
              f"recursion (M_(r-1)A - M_(r-2)T)_+ = M_r failed "
              f"{c['right_recursion_failures']} times.  Raw scan (seed "
              f"8675309, {c['raw_structures']} structures): "
              f"{c['raw_diff_entries']} entries where raw left != raw right, "
              f"{c['raw_diff_both_nonpositive']} with both <= 0, "
              f"{c['raw_diff_violations']} violations.")
    d = results["D_mesh_dims"]
    md.append(f"- Part D: {d['tqs']} random TQs (seed 192837, n=4..5), "
              f"r <= {d['R']}: ladder layers equal graded mesh-category Hom "
              f"dims on {d['match']}, mismatch {d['mismatch']}.")
    e = results["E_local_data_no_go"]
    md.append(f"- Part E: {e['tq_k_pairs']} (TQ, k) pairs (seed 31415, n=5..6, "
              f"k=3,4): local-data multiset (H_D, P cap D, I cap D) closed "
              f"under transpose + P/I swap on {e['closed']}, NOT closed on "
              f"{e['not_closed']} (no-go).")
    md.append("")
    res_path = REPO_ROOT / "results" / "op-invariance" / \
        "tq_orbit_surgery_transpose_mesh.md"
    res_path.write_text("\n".join(md))
    print("wrote", data_path)
    print("wrote", res_path)


if __name__ == "__main__":
    main()
