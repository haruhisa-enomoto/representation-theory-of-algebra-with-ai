#!/usr/bin/env python3
"""Dim-14 exotic-rigid frontier: extension sweep at GF(4)-dim 7.

Same uniform framework as the dim-12 sweep (claim 17 forces top
L1 >= 2, so W = X·rad has dim m = 7 - L1 <= 5), with the dim-5
W-components drawn from the banked feedstock JSONs produced by
gf4-dim5-indec-builder-python-qpa.py (direct dim-5 enumeration is
over budget; the builder is self-check-verified).

Capped strata record annW = dim ker(w -> (w·W_x | w·W_y)) = soc W.
For indec X, soc X = soc W, so D(X) over the op-host lies in the
(L1' = annW, m' = 7 - annW) stratum: a capped stratum is covered
exactly by duality unless its dual stratum is also capped.  The
post-hoc audit must check the capped lists for mutually-capped dual
pairs; any such pair needs a dedicated closure job before the
stratum counts as closed.

Survivors get qpa ext1, indecomposability, and the claim-13 sigma
filter; a gamma^1 = 0 exotic hit goes to all-degree certification
(claim 6 counterexample).
"""

from __future__ import annotations

import argparse
import importlib.util
import itertools
import json
import sys
import time
from pathlib import Path

import qpa

_here = Path(__file__)
REPOSITORY_ROOT = _here.resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    indecomposable_summands,
    mutually_orthogonal,
    self_orthogonal_closure,
)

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

T = 7  # target GF(4)-dimension (GF(2)-dim 14 after restriction)


def load_feedstock(paths):
    """Map algebra label -> list of (mx, my) dim-5 indec matrices."""
    stock = {}
    for p in paths:
        data = json.loads(Path(p).read_text())
        for r in data["results"]:
            if r.get("status") != "built":
                continue
            stock[r["algebra"]] = [(e["mx"], e["my"])
                                   for e in r["indecs"]]
    return stock


def run_host(index, subspace, args, feedstock):
    started = time.perf_counter()

    def stamp():
        return f"[{round(time.perf_counter() - started, 1)}s]"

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
    if label not in feedstock:
        print(f"#{index} {label}: NO dim-5 feedstock — skipped, "
              f"stratum NOT closed", flush=True)
        return {"algebra": label, "status": "missing feedstock"}
    QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    indecs = QA.all_indec_modules_of_length_at_most(4)
    print(f"#{index} {label}: dim {dim}, {len(indecs)} indecs <= 4, "
          f"{len(feedstock[label])} dim-5 from feedstock {stamp()}",
          flush=True)
    pool = [(int_matrices(m), int(m.dimension)) for m in indecs]
    pool += [((mx, my), 5) for mx, my in feedstock[label]]
    rels = relation_words(subspace, args.cutoff)
    scalars = [field.element(0), field.element(1)]
    w = field.primitive_element() if callable(
        getattr(field, "primitive_element", None)) \
        else field.primitive_element
    scalars += [w, field.frobenius(w, 1)]

    # W-list: multisets from the pool with total dim in {2, ..., 5},
    # enumerated by dimension partition (a raw combinations sweep over
    # the ~150-entry pool would iterate ~7e8 combos); semisimple W
    # skipped (Loewy-2 is pencil-dead, claim 13(c)).
    by_dim = {}
    for idx, (_, d) in enumerate(pool):
        by_dim.setdefault(d, []).append(idx)

    def partitions(total, max_part):
        if total == 0:
            yield []
            return
        for part in range(min(total, max_part), 0, -1):
            for rest in partitions(total - part, part):
                yield [part] + rest

    def multisets_for(m):
        for parts in partitions(m, 5):
            counts = {}
            for p in parts:
                counts[p] = counts.get(p, 0) + 1
            if any(d not in by_dim for d in counts):
                continue
            per_dim = [itertools.combinations_with_replacement(
                by_dim[d], k) for d, k in sorted(counts.items())]
            for pick in itertools.product(*per_dim):
                yield tuple(sorted(i for grp in pick for i in grp))

    w_list = []
    for m in range(2, 6):
        for combo in multisets_for(m):
            wx = [[0] * m for _ in range(m)]
            wy = [[0] * m for _ in range(m)]
            off = 0
            for i in combo:
                mats, d = pool[i]
                for a in range(d):
                    for b in range(d):
                        wx[off + a][off + b] = mats[0][a][b]
                        wy[off + a][off + b] = mats[1][a][b]
                off += d
            if not any(any(r) for r in wx) and \
               not any(any(r) for r in wy):
                continue
            w_list.append((combo, m, wx, wy))
    print(f"#{index} {label}: {len(w_list)} W-modules {stamp()}",
          flush=True)

    candidates = 0
    rejects = 0
    rigid_mods = []
    capped = []
    shape_counts = {}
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
        if est > args.w_cap:
            ann_w = m - len(bred)
            capped.append({"W": list(combo), "m": m, "L1": L1,
                           "q": q, "est": est, "annW": ann_w})
            print(f"#{index} {label}: W {combo} CAPPED (m={m} L1={L1} "
                  f"q={q} est {est} > {args.w_cap} annW={ann_w}) "
                  f"{stamp()}", flush=True)
            continue
        if est > args.orbit_threshold:
            gens = unit_generators(wx, wy, m)
            actions = quotient_actions(gens, bred, qbasis, m)
            subs = orbit_representatives(q, L1, actions)
            print(f"#{index} {label}: W {w_index + 1}/{len(w_list)} "
                  f"{combo} L1={L1} q={q} est={est} -> {len(subs)} "
                  f"orbit reps ({len(actions)} actions) "
                  f"(cand so far {candidates}) {stamp()}", flush=True)
        else:
            subs = rref_subspaces(q, L1)
            if w_index % 100 == 0:
                print(f"#{index} {label}: W {w_index + 1}/{len(w_list)} "
                      f"{combo} L1={L1} q={q} est={est} "
                      f"(cand so far {candidates}) {stamp()}", flush=True)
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
            shape = layer_profile(mx, my)
            shape_counts[shape] = shape_counts.get(shape, 0) + 1
            if args.dry_run:
                continue
            sx = [[scalars[e] for e in row] for row in mx]
            sy = [[scalars[e] for e in row] for row in my]
            M = QA.right_module_over_path_algebra_with_dimensions(
                [T], [("x", sx), ("y", sy)])
            if M is None:
                rejects += 1
                continue
            if M.ext1(M).dimension:
                continue
            if M.is_projective or M.is_injective:
                continue
            if len(indecomposable_summands(M)) != 1:
                continue
            if any(M.isomorphic_to(o) for o in rigid_mods):
                continue
            rigid_mods.append(M)
            print(f"#{index} {label}: RIGID indec shape {shape} "
                  f"W {combo} {stamp()}", flush=True)
    print(f"#{index} {label}: {candidates} candidates, {rejects} "
          f"constructor rejects, {len(rigid_mods)} rigid indec "
          f"{stamp()}", flush=True)

    sigma_invariant = 0
    exotic = []
    for M in rigid_mods:
        Mt = _frontier.frobenius_twist(field, QA, M)
        if M.isomorphic_to(Mt):
            sigma_invariant += 1
            continue
        gamma1 = M.ext1(Mt).dimension
        exotic.append(int(gamma1))
        print(f"#{index} {label}: EXOTIC rigid dim-7 γ¹ = {gamma1} "
              f"{stamp()}", flush=True)
        if gamma1:
            continue
        print(f"#{index} {label}: *** γ¹ = 0 HIT — certifying *** "
              f"{stamp()}", flush=True)
        cm = self_orthogonal_closure(M, args.type_bound, args.closure_cap)
        cmt = self_orthogonal_closure(Mt, args.type_bound,
                                      args.closure_cap)
        print(f"#{index} {label}: closures {cm.status} / {cmt.status} "
              f"{stamp()}", flush=True)
        if cm.status == "certified" and cmt.status == "certified":
            if mutually_orthogonal(M, cm, Mt, cmt):
                print(f"*** WITNESS: exotic all-degree self-orthogonal "
                      f"dim-7 module, host {label} cutoff {args.cutoff} "
                      f"— claim 6 gives a BOUNDEDNESS COUNTEREXAMPLE "
                      f"***", flush=True)
    return {
        "algebra": label, "dimension": dim, "status": "scanned",
        "indecs_le_4": len(indecs),
        "dim5_feedstock": len(feedstock[label]),
        "w_modules": len(w_list),
        "candidates": candidates, "constructor_rejects": rejects,
        "shape_counts": {"-".join(map(str, k)): v
                         for k, v in sorted(shape_counts.items())},
        "rigid_indec": len(rigid_mods),
        "sigma_invariant": sigma_invariant,
        "exotic_gamma1": exotic,
        "capped_W": capped,
        "seconds": round(time.perf_counter() - started, 1),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cutoff", type=int, default=4)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--end", type=int, default=None)
    parser.add_argument("--feedstock", type=Path, nargs="+",
                        required=True,
                        help="dim-5 indec builder JSONs (matching "
                             "cutoff)")
    parser.add_argument("--w-cap", type=int, default=600000)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--orbit-threshold", type=int, default=2000)
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    feedstock = load_feedstock(args.feedstock)
    subspaces = _frontier.degree_two_subspaces()
    end = args.end if args.end is not None else len(subspaces)
    print(f"{len(subspaces)} canonical subspaces; dim-14 extension "
          f"sweep [{args.start}, {end}) cutoff {args.cutoff}; "
          f"feedstock for {len(feedstock)} hosts", flush=True)
    results = [run_host(i, subspaces[i], args, feedstock)
               for i in range(args.start, end)]
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps({
            "scan": "dim-14 exotic frontier via extension framework "
                    "(claim 17 + dim-5 feedstock)",
            "engine": "qpa python (rust port), GF(4)",
            "cutoff": args.cutoff,
            "host_range": [args.start, end],
            "results": results,
        }, indent=1))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
