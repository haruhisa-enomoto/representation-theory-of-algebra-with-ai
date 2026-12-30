#!/usr/bin/env python3
"""Build ALL GF(4)-dim-T indecomposables via the extension framework.

Direct qpa enumeration of dim-5 indecomposables over the local
subspace hosts is over budget (> 45 min/host measured).  But every
dim-T module X with top S^t (1 <= t <= T-1; t = T means semisimple,
never indecomposable for T > 1) is an extension

  0 -> W -> X -> S^t -> 0,   W = X·rad of dim T - t <= T - 1,

so with the complete indec list of dim <= T-1 in hand (the 92 s/host
qpa enumeration for T = 5), the dim-T indecomposables are exactly the
indecomposable members of Gr(t, Ext^1(S^1, W)) candidates over ALL
iso classes of dim-(T-t) modules W — the same linear-algebra
parameterization as the dim-12 sweep, but with NO rigidity filter,
NO semisimple-W skip (Loewy-2 indecs are wanted here), and t down
to 1.  Indecomposability and iso-dedupe are decided by the engine.

Completeness: an indec X of dim T > 1 has 1 <= top <= T-1, and its
C-row space has full rank t modulo the coboundaries B (a drop would
split off a simple summand).  Aut(W)-orbit reduction uses a safe
subgroup (over-enumeration only); dedupe is by qpa isomorphic_to.

Self-check mode: --target-dim 4 rebuilds the dim-4 indecs from the
dim <= 3 list and compares with the direct qpa enumeration — counts
and iso classes must match exactly.

Output: per host, the int-encoded (mx, my) action matrices of every
dim-T indecomposable — the W-component feedstock for the dim-2(T+1)
extension sweep (dim 14 for T = 5).
"""

from __future__ import annotations

import argparse
import importlib.util
import itertools
import json
import time
from pathlib import Path

import qpa

_here = Path(__file__)
_spec = importlib.util.spec_from_file_location(
    "gf4_frontier",
    _here.with_name("gf4-exotic-frontier-scan-python-qpa.py"))
_frontier = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_frontier)

_spec2 = importlib.util.spec_from_file_location(
    "gf4_dim12_sweep",
    _here.with_name("gf4-dim12-extension-sweep-python-qpa.py"))
_sweep = importlib.util.module_from_spec(_spec2)
_spec2.loader.exec_module(_sweep)

import sys  # noqa: E402

REPOSITORY_ROOT = _here.resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.boundedness_qpa import indecomposable_summands  # noqa: E402

mat_mul = _sweep.mat_mul
rref = _sweep.rref
rank = _sweep.rank
rref_subspaces = _sweep.rref_subspaces
int_matrices = _sweep.int_matrices
layer_profile = _sweep.layer_profile
unit_generators = _sweep.unit_generators
quotient_actions = _sweep.quotient_actions
orbit_representatives = _sweep.orbit_representatives
relation_words = _sweep.relation_words
solve_row_space = _sweep.solve_row_space


def run_host(index, subspace, args):
    started = time.perf_counter()

    def stamp():
        return f"[{round(time.perf_counter() - started, 1)}s]"

    T = args.target_dim
    label = "+".join("".join(str(c) for c in v) for v in subspace)
    field, alg = _frontier.build_algebra_gf4(subspace, args.cutoff)
    dim = alg.dimension()
    if dim is None or int(dim) <= 3:
        print(f"#{index} {label}: protected/degenerate, skipped",
              flush=True)
        return {"algebra": label, "status": "protected"}
    dim = int(dim)
    projs = alg.indecomposable_projectives()
    if all(p.is_injective for p in projs):
        print(f"#{index} {label}: self-injective, protected (claim 11)",
              flush=True)
        return {"algebra": label, "dimension": dim,
                "status": "self-injective, protected"}
    QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    indecs = QA.all_indec_modules_of_length_at_most(T - 1)
    print(f"#{index} {label}: dim {dim}, {len(indecs)} indecs <= {T - 1} "
          f"{stamp()}", flush=True)
    ind_mats = [int_matrices(m) for m in indecs]
    ind_dims = [int(m.dimension) for m in indecs]
    rels = relation_words(subspace, args.cutoff)
    scalars = [field.element(0), field.element(1)]
    w = field.primitive_element() if callable(
        getattr(field, "primitive_element", None)) \
        else field.primitive_element
    scalars += [w, field.frobenius(w, 1)]

    # W-list: multisets of indecs with total dim in {1, ..., T-1};
    # semisimple W IS included (Loewy-2 indecs are wanted).
    w_list = []
    for size in range(1, T):
        for combo in itertools.combinations_with_replacement(
                range(len(indecs)), size):
            m = sum(ind_dims[i] for i in combo)
            if not 1 <= m <= T - 1:
                continue
            wx = [[0] * m for _ in range(m)]
            wy = [[0] * m for _ in range(m)]
            off = 0
            for i in combo:
                d = ind_dims[i]
                for a in range(d):
                    for b in range(d):
                        wx[off + a][off + b] = ind_mats[i][0][a][b]
                        wy[off + a][off + b] = ind_mats[i][1][a][b]
                off += d
            w_list.append((combo, m, wx, wy))
    print(f"#{index} {label}: {len(w_list)} W-modules {stamp()}",
          flush=True)

    candidates = 0
    rejects = 0
    found = []            # qpa modules, iso-deduped
    found_meta = []       # (shape, mx, my)
    for w_index, (combo, m, wx, wy) in enumerate(w_list):
        L1 = T - m
        vsol = solve_row_space(rels, wx, wy, m)
        if len(vsol) < L1:
            continue
        wr, _ = rref([row for row in wx] + [row for row in wy])
        bred, _ = rref([wx[i] + wy[i] for i in range(m)])
        qbasis = []
        stack = [row[:] for row in bred]
        for v in vsol:
            if rank(stack + [v]) > len(rref(stack)[0]):
                qbasis.append(v)
                stack.append(v)
        q = len(qbasis)
        if q < L1:
            continue
        est = sum(4 ** sum(1 for i, p in enumerate(piv)
                           for j in range(p + 1, q) if j not in piv)
                  for piv in itertools.combinations(range(q), L1))
        if est > args.orbit_threshold:
            gens = unit_generators(wx, wy, m)
            actions = quotient_actions(gens, bred, qbasis, m)
            subs = orbit_representatives(q, L1, actions)
            print(f"#{index} {label}: W {w_index + 1}/{len(w_list)} "
                  f"{combo} L1={L1} q={q} est={est} -> {len(subs)} "
                  f"orbit reps (cand so far {candidates}) {stamp()}",
                  flush=True)
        else:
            subs = rref_subspaces(q, L1)
        for sub in subs:
            crows = mat_mul(sub, qbasis)
            cx = [r[:m] for r in crows]
            cy = [r[m:] for r in crows]
            span = [row for row in cx] + [row for row in cy] + \
                [row for row in wr]
            if rank(span) != m:
                continue
            candidates += 1
            mx = [[0] * T for _ in range(T)]
            my = [[0] * T for _ in range(T)]
            for i in range(L1):
                for j in range(m):
                    mx[i][L1 + j] = cx[i][j]
                    my[i][L1 + j] = cy[i][j]
            for a in range(m):
                for b in range(m):
                    mx[L1 + a][L1 + b] = wx[a][b]
                    my[L1 + a][L1 + b] = wy[a][b]
            sx = [[scalars[e] for e in row] for row in mx]
            sy = [[scalars[e] for e in row] for row in my]
            M = QA.right_module_over_path_algebra_with_dimensions(
                [T], [("x", sx), ("y", sy)])
            if M is None:
                rejects += 1
                continue
            if len(indecomposable_summands(M)) != 1:
                continue
            if any(M.isomorphic_to(o) for o in found):
                continue
            found.append(M)
            found_meta.append((layer_profile(mx, my), mx, my))
    print(f"#{index} {label}: {candidates} candidates, {rejects} "
          f"constructor rejects, {len(found)} dim-{T} indecs {stamp()}",
          flush=True)

    result = {
        "algebra": label, "dimension": dim, "status": "built",
        "indecs_below": len(indecs),
        "w_modules": len(w_list),
        "candidates": candidates,
        "constructor_rejects": rejects,
        "indec_count": len(found),
        "indecs": [{"shape": list(shape), "mx": mx, "my": my}
                   for shape, mx, my in found_meta],
        "seconds": round(time.perf_counter() - started, 1),
    }

    if args.self_check:
        direct = QA.all_indec_modules_of_length_at_most(T)
        direct_t = [m for m in direct if int(m.dimension) == T]
        matched = all(any(M.isomorphic_to(d) for d in direct_t)
                      for M in found)
        ok = matched and len(direct_t) == len(found)
        print(f"#{index} {label}: SELF-CHECK direct enumeration has "
              f"{len(direct_t)} dim-{T} indecs, builder found "
              f"{len(found)} — {'MATCH' if ok else 'MISMATCH'} "
              f"{stamp()}", flush=True)
        result["self_check"] = {
            "direct_count": len(direct_t),
            "builder_count": len(found),
            "match": bool(ok),
        }
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cutoff", type=int, default=4)
    parser.add_argument("--target-dim", type=int, default=5)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--end", type=int, default=None)
    parser.add_argument("--orbit-threshold", type=int, default=2000)
    parser.add_argument("--self-check", action="store_true",
                        help="compare against direct qpa enumeration "
                             "(only affordable for target-dim <= 4)")
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    subspaces = _frontier.degree_two_subspaces()
    end = args.end if args.end is not None else len(subspaces)
    print(f"{len(subspaces)} canonical subspaces; dim-{args.target_dim} "
          f"indec builder [{args.start}, {end}) cutoff {args.cutoff}",
          flush=True)
    results = [run_host(i, subspaces[i], args)
               for i in range(args.start, end)]
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps({
            "scan": f"dim-{args.target_dim} indec builder via extension "
                    "framework (dim-14 feedstock)",
            "engine": "qpa python (rust port), GF(4)",
            "cutoff": args.cutoff,
            "host_range": [args.start, end],
            "results": results,
        }, indent=1))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
