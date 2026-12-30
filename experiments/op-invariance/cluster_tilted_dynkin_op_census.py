"""OP census over all cluster-tilted algebras of Dynkin type, bounded rank.

Class: cluster-tilted algebras of types A2-A7, D4-D7, E6-E7 over an
algebraically closed field, computed over GF(2).  By Buan--Marsh--Reiten, a
cluster-tilted algebra of finite representation type is determined by its
quiver, and the quivers are exactly the members of the Fomin--Zelevinsky
mutation class of the Dynkin seed.  The relations are the BMR shortest-path
relations: for each arrow a: i -> j, consider the simple paths w: j -> i such
that the cycle (a, w) is a full (chordless, induced) oriented cycle; one such
path is a zero relation, two are a commutativity relation p - q.  This rule
is validated against the two recorded cluster-tilted E6 presentations
(`results/op-invariance/cluster_e6_*_cage.md`).

Census strategy (following the July 2026 gentle/string censuses):

- self-opposite quivers are skipped by theorem (A ~= A^op forces OP), since
  the algebra is determined by its quiver;
- acyclic quivers are skipped by theorem: they carry no BMR relations, so the
  algebra is hereditary, hence representation-directed (`op-invariance:14`);
- exactly one representative of each opposite pair {Q, Q^op} is computed,
  because OP for A and for A^op are the same statement;
- each computed case uses one AR-knitting run and takes both R_Q(A) and
  R_S(A) from the same closure data; the OP check is R_Q(A) = R_S(A);
- the first `--sample-triple` computed cases additionally rebuild A^op from
  the reversed presentation and verify the duality identity
  R_Q(A^op) = R_S(A) as an engine sanity check;
- `--resume` skips cases already present in the output JSON.

Per-case certificate: AR-knitting completes and the number of indecomposables
equals the number of positive roots of the type.

Usage:
    bash tools/uv-run python experiments/op-invariance/cluster_tilted_dynkin_op_census.py
    ... [--types A7,D7,E7] [--cap 70] [--resume] [--validate-only]
"""
from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

from tqdm import tqdm

import qpa
from subcat.qpa_lattice import Closure, enumerate_ind_by_knitting
from subcat.qpa_horn import profiles

REPO = Path(__file__).resolve().parents[2]
OUT_JSON = REPO / "data/op-invariance/cluster_tilted_dynkin_op_census.json"

POSITIVE_ROOTS = {
    "A2": 3, "A3": 6, "A4": 10, "A5": 15, "A6": 21, "A7": 28,
    "D4": 12, "D5": 20, "D6": 30, "D7": 42, "E6": 36, "E7": 63,
}


# ------------------------------------------------------------- mutation class

def seed_matrix(typ: str) -> list[list[int]]:
    n = int(typ[1])
    B = [[0] * n for _ in range(n)]

    def arrow(i, j):
        B[i][j] = 1
        B[j][i] = -1

    if typ[0] == "A":
        for i in range(n - 1):
            arrow(i, i + 1)
    elif typ[0] == "D":
        for i in range(n - 2):
            arrow(i, i + 1)
        arrow(n - 3, n - 1)
    elif typ == "E6":
        for i in range(4):
            arrow(i, i + 1)
        arrow(2, 5)
    elif typ == "E7":
        for i in range(5):
            arrow(i, i + 1)
        arrow(2, 6)
    else:
        raise ValueError(typ)
    return B


def mutate(B: list[list[int]], k: int) -> list[list[int]]:
    n = len(B)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == k or j == k:
                C[i][j] = -B[i][j]
            else:
                C[i][j] = B[i][j] + (abs(B[i][k]) * B[k][j] + B[i][k] * abs(B[k][j])) // 2
    return C


def canonical(B: list[list[int]]) -> tuple:
    n = len(B)
    return min(
        tuple(B[p[i]][p[j]] for i in range(n) for j in range(n))
        for p in itertools.permutations(range(n))
    )


def mutation_class(typ: str) -> list[list[list[int]]]:
    """All quivers in the mutation class, one representative per iso class."""
    B0 = seed_matrix(typ)
    n = len(B0)
    seen = {canonical(B0): B0}
    frontier = [B0]
    while frontier:
        nxt = []
        for B in frontier:
            for k in range(n):
                C = mutate(B, k)
                key = canonical(C)
                if key not in seen:
                    seen[key] = C
                    nxt.append(C)
        frontier = nxt
    for B in seen.values():
        assert all(abs(x) <= 1 for row in B for x in row), "non-simply-laced entry"
    return list(seen.values())


# --------------------------------------------------------------- BMR relations

def arrows_of(B: list[list[int]]) -> list[tuple[int, int]]:
    n = len(B)
    return [(i, j) for i in range(n) for j in range(n) if B[i][j] > 0]


def full_cycle_antipaths(arrows: list[tuple[int, int]], a_idx: int) -> list[list[int]]:
    """Simple paths w: j -> i for arrow a=(i,j) with (a,w) a full induced cycle."""
    i0, j0 = arrows[a_idx]
    out = {}
    for idx, (s, t) in enumerate(arrows):
        out.setdefault(s, []).append((idx, t))
    results: list[list[int]] = []

    def full(cycle_vertices: list[int], cycle_arrows: set[int]) -> bool:
        vs = set(cycle_vertices)
        for idx, (s, t) in enumerate(arrows):
            if s in vs and t in vs and idx not in cycle_arrows:
                return False
        return True

    def dfs(v: int, path_arrows: list[int], visited: set[int]):
        if v == i0:
            cyc = [i0, j0] + [arrows[x][1] for x in path_arrows[:-1]]
            if full(cyc, set(path_arrows) | {a_idx}):
                results.append(list(path_arrows))
            return
        for idx, t in out.get(v, []):
            if t == j0 or (t in visited and t != i0):
                continue
            dfs(t, path_arrows + [idx], visited | {t})

    dfs(j0, [], {j0})
    return results


def bmr_relations(B: list[list[int]]) -> tuple[list[tuple[int, int]], list[list[list[int]]]]:
    """Return (arrows, relations); each relation is [path] (zero) or [p, q]."""
    arrows = arrows_of(B)
    rels: list[list[list[int]]] = []
    for a_idx in range(len(arrows)):
        paths = full_cycle_antipaths(arrows, a_idx)
        if len(paths) == 1:
            rels.append([paths[0]])
        elif len(paths) == 2:
            rels.append(paths)
        elif len(paths) > 2:
            raise RuntimeError(f"arrow {arrows[a_idx]} has {len(paths)} full antipaths")
    return arrows, rels


# ------------------------------------------------------------------- pipeline

def build_algebra(arrows, rels, p=2):
    verts = sorted({v for a in arrows for v in a})
    an = [f"a{i}" for i in range(len(arrows))]
    quiver = qpa.Quiver(
        [f"v{v}" for v in verts],
        [(f"v{s}", f"v{t}", an[i]) for i, (s, t) in enumerate(arrows)],
    )
    pa = qpa.PathAlgebra(qpa.Field.prime(p), quiver)
    elems = []
    for rel in rels:
        terms = [pa.element(quiver.path([an[i] for i in path])) for path in rel]
        e = terms[0]
        for extra in terms[1:]:
            e = e - extra
        elems.append(e)
    return pa.ideal(elems).quotient()


def opposite_presentation(arrows, rels):
    op_arrows = [(t, s) for (s, t) in arrows]
    op_rels = [[list(reversed(path)) for path in rel] for rel in rels]
    return op_arrows, op_rels


def quiver_key(arrows):
    n = 1 + max(v for a in arrows for v in a)
    return min(
        tuple(sorted((p[s], p[t]) for (s, t) in arrows))
        for p in itertools.permutations(range(n))
    )


def _is_acyclic(arrows) -> bool:
    adj = defaultdict(list)
    for s, t in arrows:
        adj[s].append(t)
    colour: dict = {}

    def visit(u):
        colour[u] = 1
        for v in adj[u]:
            if colour.get(v) == 1 or (colour.get(v) is None and visit(v)):
                return True
        colour[u] = 2
        return False

    return not any(colour.get(u) is None and visit(u) for u in {v for a in arrows for v in a})


def run_case_light(typ: str, arrows, rels, cap: int) -> dict:
    """One knit; Q and S profiles from the same closure.  OP is Q == S."""
    t0 = time.perf_counter()
    A = build_algebra(arrows, rels)
    inds, complete = enumerate_ind_by_knitting(A, cap=cap)
    n = len(inds)
    profile_q, profile_s = profiles(Closure(inds, 2))
    return {
        "type": typ,
        "status": "done",
        "arrows": [list(a) for a in arrows],
        "relations": rels,
        "n_indec": n,
        "knitting_complete": bool(complete),
        "root_count_certificate": n == POSITIVE_ROOTS[typ],
        "profile_Q": profile_q,
        "profile_S": profile_s,
        "op_ok": profile_q == profile_s,
        "closed_sets": sum(profile_q),
        "elapsed_seconds": round(time.perf_counter() - t0, 3),
    }


def run_case_triple(typ: str, arrows, rels, cap: int) -> dict:
    """Light case plus an independent opposite-algebra duality check."""
    row = run_case_light(typ, arrows, rels, cap)
    t0 = time.perf_counter()
    op_arrows, op_rels = opposite_presentation(arrows, rels)
    Aop = build_algebra(op_arrows, op_rels)
    inds_op, complete_op = enumerate_ind_by_knitting(Aop, cap=cap)
    profile_q_op, _ = profiles(Closure(inds_op, 2))
    row.update({
        "triple_checked": True,
        "n_indec_op": len(inds_op),
        "profile_Q_op": profile_q_op,
        "dual_ok": profile_q_op == row["profile_S"],
        "op_elapsed_seconds": round(time.perf_counter() - t0, 3),
    })
    row["root_count_certificate"] = row["root_count_certificate"] and \
        len(inds_op) == POSITIVE_ROOTS[typ] and bool(complete_op)
    return row


# ------------------------------------------------------------------ validation

RECORDED_E6_CORES = {
    # results/op-invariance/cluster_e6_multisocle_ideal_cage.md, mutation [1,3,2]
    "multisocle": [(0, 4), (0, 5), (1, 2), (2, 0), (2, 3), (3, 1), (3, 5), (4, 2), (5, 2)],
    # results/op-invariance/cluster_e6_principal_path_cage.md, mutation [3,2,1]
    "principal": [(0, 4), (0, 5), (1, 0), (1, 2), (2, 3), (3, 5), (4, 1), (5, 1)],
}


def validate() -> bool:
    ok = True
    for name, arrows0 in RECORDED_E6_CORES.items():
        n = 1 + max(v for a in arrows0 for v in a)
        B = [[0] * n for _ in range(n)]
        for s, t in arrows0:
            B[s][t] = 1
            B[t][s] = -1
        arrows, rels = bmr_relations(B)
        row = run_case_triple("E6", arrows, rels, cap=45)
        good = row["root_count_certificate"] and row["op_ok"] and row["dual_ok"]
        print(f"validate {name}: n={row['n_indec']} (expect 36) "
              f"certificate={row['root_count_certificate']} triple={good}", flush=True)
        ok = ok and good
    return ok


# ------------------------------------------------------------------------ main

def case_key(typ: str, qk) -> str:
    return f"{typ}:{qk}"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--types", default="A2,A3,A4,A5,A6,A7,D4,D5,D6,D7,E6,E7")
    parser.add_argument("--cap", type=int, default=70)
    parser.add_argument("--sample-triple", type=int, default=3)
    parser.add_argument("--out-json", type=Path, default=OUT_JSON)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()

    print("validating BMR rule against the two recorded E6 cores ...", flush=True)
    if not validate():
        print("VALIDATION FAILED", flush=True)
        sys.exit(1)
    if args.validate_only:
        return

    types = args.types.split(",")
    skipped_rows = []
    worklist = []
    for typ in types:
        quivers = mutation_class(typ)
        print(f"{typ}: {len(quivers)} quivers in the mutation class up to isomorphism",
              flush=True)
        for B in quivers:
            arrows, rels = bmr_relations(B)
            qk = quiver_key(arrows)
            qk_op = quiver_key([(t, s) for s, t in arrows])
            base = {"type": typ, "arrows": [list(a) for a in arrows],
                    "key": case_key(typ, qk)}
            if _is_acyclic(arrows):
                skipped_rows.append({**base,
                    "status": "theorem_skipped_representation_directed"})
            elif qk == qk_op:
                skipped_rows.append({**base,
                    "status": "theorem_skipped_self_opposite"})
            elif qk > qk_op:
                skipped_rows.append({**base,
                    "status": "opposite_pair_partner",
                    "partner_key": case_key(typ, qk_op)})
            else:
                worklist.append((typ, arrows, rels, qk))

    done_rows = []
    done_keys = set()
    if args.resume and args.out_json.exists():
        old = json.loads(args.out_json.read_text())
        for r in old.get("rows", []):
            if r.get("status") == "done":
                done_rows.append(r)
                done_keys.add(r["key"])
        print(f"resume: {len(done_keys)} completed cases loaded", flush=True)

    todo = [(typ, arrows, rels, qk) for typ, arrows, rels, qk in worklist
            if case_key(typ, qk) not in done_keys]
    counts = defaultdict(int)
    for r in skipped_rows:
        counts[r["status"]] += 1
    print(f"quivers total: {len(worklist) + len(skipped_rows)}  "
          f"computed representatives: {len(worklist)}  todo now: {len(todo)}  "
          f"skips: {dict(counts)}", flush=True)

    started = time.time()

    def checkpoint():
        args.out_json.parent.mkdir(parents=True, exist_ok=True)
        args.out_json.write_text(json.dumps({
            "field": "GF(2)",
            "command": " ".join(sys.argv),
            "types": types,
            "positive_roots": POSITIVE_ROOTS,
            "strategy": "skip self-opposite and representation-directed by theorem; "
                        "one representative per opposite pair; single knit with Q,S "
                        "profiles; sampled independent opposite checks",
            "elapsed_seconds": round(time.time() - started, 1),
            "skipped": skipped_rows,
            "rows": done_rows,
        }, indent=1) + "\n")

    triple_budget = args.sample_triple
    for typ, arrows, rels, qk in tqdm(todo, desc="cluster-tilted", unit="alg",
                                      file=sys.stderr):
        runner = run_case_triple if triple_budget > 0 else run_case_light
        triple_budget -= 1
        row = runner(typ, arrows, rels, cap=args.cap)
        row["key"] = case_key(typ, qk)
        done_rows.append(row)
        good = row["op_ok"] and row["root_count_certificate"] and \
            row.get("dual_ok", True)
        status = "OK " if good else "*** MISMATCH ***"
        print(f"{status} {typ} n={row['n_indec']} closed={row['closed_sets']} "
              f"triple={row.get('triple_checked', False)} "
              f"{row['elapsed_seconds']}s", flush=True)
        checkpoint()

    checkpoint()
    bad = [r for r in done_rows
           if not (r["op_ok"] and r["root_count_certificate"] and r.get("dual_ok", True))]
    print(f"\nDONE computed={len(done_rows)} skipped={len(skipped_rows)} "
          f"{dict(counts)} mismatches={len(bad)}", flush=True)


if __name__ == "__main__":
    main()
