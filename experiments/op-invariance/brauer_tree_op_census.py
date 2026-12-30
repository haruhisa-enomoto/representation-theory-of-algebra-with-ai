"""OP census over all Brauer tree algebras with bounded edges and multiplicity.

Class: Brauer tree algebras with `e <= max_edges` edges and exceptional
multiplicity `m <= max_mult`, over GF(2).  A Brauer tree is a planar tree
(a tree with a cyclic order of the incident edges at every vertex) with at
most one exceptional vertex of multiplicity `m >= 2`; the algebra is the
Brauer graph algebra of that datum and is representation-finite symmetric
special biserial.  Two Brauer trees give isomorphic algebras when they are
isomorphic as planar marked trees; reversing every cyclic order (the mirror)
gives the opposite algebra.  The census enumerates one representative per
orientation-preserving isomorphism class.

Construction is QPA's own Brauer-configuration constructor
(`qpa.brauer_configuration_algebra`), anchored on the three-edge Brauer line:
12 indecomposables and profile [1,3,7,13,18,23,23,21,17,11,6,3,1], matching
the independently audited record in
`results/op-invariance/chatgpt_counterexample_package_audit.md`.
QPA's truncated-vertex convention sends the one-edge multiplicity-one tree to
the semisimple algebra k; that degenerate case is mirror-symmetric and is
skipped by theorem with the other self-opposite trees.

Census strategy (following the July 2026 gentle/string censuses):

- mirror-symmetric Brauer trees are skipped by theorem (A ~= A^op forces OP);
- exactly one representative of each mirror pair is computed, because OP for
  A and for A^op are the same statement;
- each computed case uses one AR-knitting run and takes both R_Q(A) and
  R_S(A) from the same closure data; the OP check is R_Q(A) = R_S(A);
- the first `--sample-triple` computed cases additionally build the mirrored
  configuration independently and verify R_Q(A^op) = R_S(A);
- `--resume` skips cases already present in the output JSON.

Per-case certificate: the constructor reports a symmetric algebra,
AR-knitting completes, and the number of indecomposables equals e(em+1).

Usage:
    bash tools/uv-run python experiments/op-invariance/brauer_tree_op_census.py
    ... [--max-edges 5] [--max-mult 3] [--resume] [--validate-only]
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import traceback
from collections import defaultdict
from pathlib import Path

from tqdm import tqdm

import qpa
from subcat.qpa_lattice import Closure, enumerate_ind_by_knitting
from subcat.qpa_horn import profiles
from subcat.finite_family_generators import (
    canonical_brauer_key as canonical_key,
    enumerate_brauer_trees,
    mirror_cyclic as mirror,
)

REPO = Path(__file__).resolve().parents[2]
OUT_JSON = REPO / "data/op-invariance/brauer_tree_op_census.json"

ANCHOR_PROFILE = [1, 3, 7, 13, 18, 23, 23, 21, 17, 11, 6, 3, 1]


# ------------------------------------------------------------------- pipeline

def build_configuration(edges, cyclic, nv, marked, mult):
    vertices = [(f"v{v}", mult if v == marked else 1) for v in range(nv)]
    polygons = [(f"e{i}", [f"v{a}", f"v{b}"]) for i, (a, b) in enumerate(edges)]
    orientations = [[f"e{eid}" for eid in cyclic[v]] for v in range(nv)]
    return qpa.BrauerConfiguration(vertices, polygons, orientations)


def build_algebra(edges, cyclic, nv, marked, mult, p=2):
    cfg = build_configuration(edges, cyclic, nv, marked, mult)
    res = qpa.brauer_configuration_algebra(qpa.Field.prime(p), cfg)
    if not res.is_valid:
        raise RuntimeError(f"constructor rejected: {res.validation_error} {res.diagnostic}")
    bca = res.algebra
    A = bca.algebra.quotient_algebra
    if A is None:
        # QPA's truncated-vertex convention can return a plain path algebra
        # (the one-edge multiplicity-one tree gives the semisimple algebra k).
        A = bca.algebra.path_algebra.ideal([]).quotient()
    return A, bool(bca.is_symmetric_algebra)


def expected_indec(e: int, mult: int) -> int:
    # QPA's convention sends the one-edge multiplicity-one tree to k.
    return 1 if (e == 1 and mult == 1) else e * (e * mult + 1)


def run_case_light(edges, cyclic, nv, marked, mult, cap) -> dict:
    """One build and knit; Q and S profiles from the same closure."""
    e = len(edges)
    t0 = time.perf_counter()
    A, symmetric = build_algebra(edges, cyclic, nv, marked, mult)
    inds, complete = enumerate_ind_by_knitting(A, cap=cap)
    n = len(inds)
    profile_q, profile_s = profiles(Closure(inds, 2))
    return {
        "status": "done",
        "edges": [list(x) for x in edges],
        "cyclic_orders": {str(v): list(cyclic[v]) for v in range(nv)},
        "exceptional_vertex": marked,
        "multiplicity": mult,
        "n_indec": n,
        "expected_n_indec": expected_indec(e, mult),
        "knitting_complete": bool(complete),
        "symmetric_certificate": symmetric,
        "count_certificate": n == expected_indec(e, mult),
        "profile_Q": profile_q,
        "profile_S": profile_s,
        "op_ok": profile_q == profile_s,
        "closed_sets": sum(profile_q),
        "elapsed_seconds": round(time.perf_counter() - t0, 3),
    }


def run_case_triple(edges, cyclic, nv, marked, mult, cap) -> dict:
    """Light case plus an independent mirrored-configuration duality check."""
    row = run_case_light(edges, cyclic, nv, marked, mult, cap)
    t0 = time.perf_counter()
    Aop, _ = build_algebra(edges, mirror(cyclic), nv, marked, mult)
    inds_op, complete_op = enumerate_ind_by_knitting(Aop, cap=cap)
    profile_q_op, _ = profiles(Closure(inds_op, 2))
    row.update({
        "triple_checked": True,
        "n_indec_op": len(inds_op),
        "profile_Q_op": profile_q_op,
        "dual_ok": profile_q_op == row["profile_S"],
        "op_elapsed_seconds": round(time.perf_counter() - t0, 3),
    })
    row["count_certificate"] = row["count_certificate"] and \
        len(inds_op) == row["expected_n_indec"] and bool(complete_op)
    return row


def validate() -> bool:
    edges = [(0, 1), (1, 2), (2, 3)]
    cyclic = {0: (0,), 1: (0, 1), 2: (1, 2), 3: (2,)}
    row = run_case_triple(edges, cyclic, 4, None, 1, cap=20)
    good = row["count_certificate"] and row["profile_Q"] == ANCHOR_PROFILE \
        and row["op_ok"] and row["dual_ok"]
    print(f"validate 3-edge line: n={row['n_indec']} (expect 12) "
          f"profile_anchor={row['profile_Q'] == ANCHOR_PROFILE} triple={good}", flush=True)
    return good


# ------------------------------------------------------------------------ main

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-edges", type=int, default=5)
    parser.add_argument("--max-mult", type=int, default=3)
    parser.add_argument("--sample-triple", type=int, default=3)
    parser.add_argument("--out-json", type=Path, default=OUT_JSON)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()

    print("validating against the three-edge Brauer line anchor ...", flush=True)
    if not validate():
        print("VALIDATION FAILED", flush=True)
        sys.exit(1)
    if args.validate_only:
        return

    skipped_rows = []
    worklist = []
    for edges, cyclic, nv, marked, mult in enumerate_brauer_trees(
            args.max_edges, args.max_mult):
        key = canonical_key(edges, cyclic, nv, marked, mult)
        key_op = canonical_key(edges, mirror(cyclic), nv, marked, mult)
        base = {
            "edges": [list(x) for x in edges],
            "cyclic_orders": {str(v): list(cyclic[v]) for v in range(nv)},
            "exceptional_vertex": marked,
            "multiplicity": mult,
            "key": str(key),
        }
        if key == key_op:
            skipped_rows.append({**base, "status": "theorem_skipped_self_opposite"})
        elif key > key_op:
            skipped_rows.append({**base, "status": "mirror_pair_partner",
                                 "partner_key": str(key_op)})
        else:
            worklist.append((edges, cyclic, nv, marked, mult, str(key)))

    done_rows = []
    done_keys = set()
    if args.resume and args.out_json.exists():
        old = json.loads(args.out_json.read_text())
        for r in old.get("rows", []):
            if r.get("status") == "done":
                done_rows.append(r)
                done_keys.add(r["key"])
        print(f"resume: {len(done_keys)} completed cases loaded", flush=True)

    todo = [c for c in worklist if c[5] not in done_keys]
    counts = defaultdict(int)
    for r in skipped_rows:
        counts[r["status"]] += 1
    print(f"trees total: {len(worklist) + len(skipped_rows)}  "
          f"computed representatives: {len(worklist)}  todo now: {len(todo)}  "
          f"skips: {dict(counts)}", flush=True)

    # biggest cases last so the checkpoint fills fast
    todo.sort(key=lambda c: expected_indec(len(c[0]), c[4]))

    started = time.time()

    def checkpoint():
        args.out_json.parent.mkdir(parents=True, exist_ok=True)
        args.out_json.write_text(json.dumps({
            "field": "GF(2)",
            "command": " ".join(sys.argv),
            "scope": {"max_edges": args.max_edges, "max_mult": args.max_mult},
            "strategy": "skip mirror-symmetric trees by theorem; one representative "
                        "per mirror pair; single knit with Q,S profiles; sampled "
                        "independent mirrored checks",
            "elapsed_seconds": round(time.time() - started, 1),
            "skipped": skipped_rows,
            "rows": done_rows,
        }, indent=1) + "\n")

    cap = max(args.max_edges * (args.max_edges * args.max_mult + 1) + 10, 30)
    triple_budget = args.sample_triple
    for edges, cyclic, nv, marked, mult, key in tqdm(todo, desc="brauer-trees",
                                                     unit="alg", file=sys.stderr):
        runner = run_case_triple if triple_budget > 0 else run_case_light
        triple_budget -= 1
        try:
            row = runner(edges, cyclic, nv, marked, mult, cap=cap)
        except Exception:
            row = {"status": "error", "edges": [list(x) for x in edges],
                   "multiplicity": mult, "exceptional_vertex": marked,
                   "traceback": traceback.format_exc()}
            print(f"ERROR e={len(edges)} m={mult}:", flush=True)
            print(row["traceback"], flush=True)
        row["key"] = key
        done_rows.append(row)
        if row["status"] == "done":
            good = row["op_ok"] and row["count_certificate"] and row.get("dual_ok", True)
            status = "OK " if good else "*** MISMATCH ***"
            print(f"{status} e={len(edges)} m={mult} n={row['n_indec']} "
                  f"closed={row['closed_sets']} triple={row.get('triple_checked', False)} "
                  f"{row['elapsed_seconds']}s", flush=True)
        checkpoint()

    checkpoint()
    bad = [r for r in done_rows if r["status"] != "done"
           or not (r["op_ok"] and r["count_certificate"] and r.get("dual_ok", True))]
    print(f"\nDONE computed={len(done_rows)} skipped={len(skipped_rows)} "
          f"{dict(counts)} mismatches_or_errors={len(bad)}", flush=True)


if __name__ == "__main__":
    main()
