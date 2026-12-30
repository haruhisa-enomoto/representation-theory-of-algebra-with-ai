#!/usr/bin/env python3
"""Enumerate three-term complexes with a prescribed top cohomology and test rigidity.

Given a module N over one of the rank-two orbit algebras of claim 37
(specified by its dimension vector and a candidate list from the
top-cohomology search, or recomputed here), enumerate the minimal complexes
P^{-2} -> P^{-1} -> P^0 with P^0 the projective cover of N, cokernel of the
last differential isomorphic to N, P^{-2} isotypic (claim 54), and bounded
multiplicities, and test indecomposability and rigidity through the tensor
model.  A rigid indecomposable found here has top cohomology N; by claim 59
(N rigid but not tau-rigid, in the chain's torsion classes) it is a
candidate non-completable three-term presilting object, and the
completability certificate of claim 56 is recorded for it.

Budgeted and checkpointed.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from importlib.metadata import version
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.presilting_window_qpa import (  # noqa: E402
    TensorWindow,
    all_masks,
    completability_certificate,
    has_split_stalk,
    in_fac,
    invariants,
    left_kernel_masks,
    module_descending_chain,
    top_cohomology_of_candidate,
    transvection_orbit_reps,
)

ARROWS = (("v0", "v1", "a"), ("v0", "v1", "b"), ("v1", "v0", "c"), ("v1", "v0", "d"))
ORBITS = {
    4: ([1, 2], [2, 8]), 5: ([1, 2], [2, 9]), 6: ([1, 2], [2, 12]), 7: ([1, 2], [6, 11]),
    12: ([1, 4], [4, 8]), 13: ([1, 4], [4, 9]), 14: ([1, 4], [4, 10]), 15: ([1, 4], [6, 11]),
    21: ([1, 6], [2, 8]), 22: ([1, 6], [2, 9]), 24: ([1, 6], [4, 8]), 25: ([1, 6], [4, 9]),
    44: ([1, 8], [3, 12]), 46: ([1, 8], [5, 10]), 51: ([6, 11], [1, 2]), 52: ([6, 11], [1, 4]),
}


def paths(parent, length):
    current = [(name, target, parent.generator(name)) for _, target, name in ARROWS]
    for _ in range(1, length):
        current = [(word + name, target, element * parent.generator(name)) for word, middle, element in current for source, target, name in ARROWS if middle == source]
    return dict((word, element) for word, _, element in current)


def relation(path_list, mask):
    answer = None
    for index, path in enumerate(path_list):
        if mask >> index & 1:
            answer = path if answer is None else answer + path
    assert answer is not None
    return answer


def build_host(left_masks, right_masks, loewy_cutoff=4):
    parent = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(["v0", "v1"], list(ARROWS)))
    table2 = paths(parent, 2)
    left_paths = [table2[w] for w in ("ac", "ad", "bc", "bd")]
    right_paths = [table2[w] for w in ("ca", "cb", "da", "db")]
    relations = [relation(left_paths, m) for m in left_masks]
    relations += [relation(right_paths, m) for m in right_masks]
    relations += list(paths(parent, loewy_cutoff).values())
    return parent.quotient(relations)


def candidate_modules(tw, dims, chains, log):
    """Rigid, non-tau-rigid, single-top modules inside the chain torsion classes."""
    modules = list(tw.A_alg.all_indec_modules_of_length_at_most(dims))
    out = []
    for N in modules:
        if N.is_projective:
            continue
        top = list(N.top().dimension_vector)
        sides = [j for j in range(tw.rank) if top[j] == 0]
        if len(sides) != 1 or N.ext1(N).dimension:
            continue
        tau = N.d_tr()
        if tau.is_zero or not (N.hom_basis_to(tau) or []):
            continue
        side = sides[0]
        if all(in_fac(tw, N, el["torsion_generator"]) for el in chains[side][1:]):
            out.append((N, top, side))
    log(f"  {len(out)} candidate modules through dimension {dims}")
    return out


def search_around(tw, chains, N, top, side, middle_bound, first_bound, deadline, log):
    """All minimal three-term complexes with top cohomology N; returns rigid ones and counts."""
    last = tuple(sorted(i for i in range(tw.rank) for _ in range(top[i])))
    types = list(range(tw.rank))
    middles = []
    for size in range(1, middle_bound + 1):
        middles.extend(itertools.combinations_with_replacement(types, size))
    # claim 60: the first term avoids the top of N, so its type is the other vertex
    top_vertex = [i for i in range(tw.rank) if top[i]][0]
    firsts = [(b,) * k for b in types if b != top_vertex for k in range(1, first_bound + 1)]
    counts = {"middle_shapes": 0, "d1_reps": 0, "d1_with_coker_N": 0, "candidates": 0, "indecomposable": 0, "rigid": 0, "stopped": False}
    found = []
    for middle in middles:
        counts["middle_shapes"] += 1
        d1_reps = transvection_orbit_reps(middle, last, all_masks(tw, middle, last))
        counts["d1_reps"] += len(d1_reps)
        good = []
        for d1 in d1_reps:
            if all(m == 0 for m in d1):
                continue
            d1_mats = tw.differential_matrices(middle, last, d1)
            coker = top_cohomology_of_candidate(tw, (middle, last), [d1_mats])
            if list(coker.dimension_vector) != list(N.dimension_vector):
                continue
            if not coker.isomorphic_to(N):
                continue
            good.append((d1, d1_mats))
        counts["d1_with_coker_N"] += len(good)
        for d1, d1_mats in good:
            for first in firsts:
                if time.perf_counter() > deadline:
                    counts["stopped"] = True
                    return found, counts
                shape = (first, middle, last)
                d0_all = left_kernel_masks(tw, first, middle, d1_mats)
                d0_reps = transvection_orbit_reps(first, middle, d0_all) if len(set(middle)) == 1 or True else d0_all
                for d0 in d0_reps:
                    if all(m == 0 for m in d0):
                        continue
                    diffs = (d0, d1)
                    if has_split_stalk(shape, diffs):
                        continue
                    counts["candidates"] += 1
                    d0_mats = tw.differential_matrices(first, middle, d0)
                    diff_mats = [d0_mats, d1_mats]
                    module = tw.tensor_module(shape, diff_mats, 0)
                    flag = module.is_indecomposable
                    if flag is None:
                        flag = len(module.decompose()) == 1
                    if not flag:
                        continue
                    counts["indecomposable"] += 1
                    rigid, chain = tw.rigidity(module)
                    if not rigid:
                        continue
                    inv = invariants(tw, shape, diff_mats)
                    if any(inv2 == inv and module.isomorphic_to(m2) for inv2, m2, _ in found):
                        continue
                    verdict = completability_certificate(tw, chains, module, len(chains[side]) - 1)
                    entry = {
                        "shape": [list(t) for t in shape],
                        "differentials": [list(d) for d in diffs],
                        "ranks": [list(r) for r in inv[0]],
                        "homology": [list(h) for h in inv[1]],
                        "term_dims": [tw.term_dims(t) for t in shape],
                        "term_mats": [tw.term_arrow_matrices(t) for t in shape],
                        "diff_mats": diff_mats,
                        "module_dimension": module.dimension,
                        "certificate": verdict,
                    }
                    found.append((inv, module, entry))
                    counts["rigid"] += 1
                    log(f"  RIGID THREE-TERM COMPLEX with top cohomology {list(N.dimension_vector)}: shape {entry['shape']}, homology {entry['homology']}, certificate {verdict}")
    return found, counts


def run_orbit(orbit, dims, middle_bound, first_bound, chain_depth, budget, checkpoint, log):
    started = time.perf_counter()
    deadline = started + budget

    def elapsed():
        return round(time.perf_counter() - started, 1)

    tw = TensorWindow(build_host(*ORBITS[orbit]), 3)
    chains = {side: module_descending_chain(tw, side, chain_depth, lambda *_: None) for side in (0, 1)}
    state = {"orbit": orbit, "dims": dims, "middle_bound": middle_bound, "first_bound": first_bound, "chain_depth": chain_depth,
             "candidates": [], "rigid_found": [], "stopped_by_budget": False, "finished": False, "elapsed_seconds": 0.0, "budget_seconds": budget}

    def save():
        state["elapsed_seconds"] = elapsed()
        checkpoint.parent.mkdir(parents=True, exist_ok=True)
        tmp = checkpoint.with_suffix(".tmp")
        with tmp.open("w") as handle:
            json.dump(state, handle, indent=1)
        tmp.replace(checkpoint)

    log(f"orbit {orbit}: chains depth {[len(chains[s]) - 1 for s in (0, 1)]}")
    cands = candidate_modules(tw, dims, chains, log)
    cands.sort(key=lambda c: c[0].dimension)
    for N, top, side in cands:
        if time.perf_counter() > deadline:
            state["stopped_by_budget"] = True
            log(f"  [{elapsed()}s] stopped by budget")
            break
        rec = {"dimension_vector": list(N.dimension_vector), "top": top, "side": side}
        log(f"  [{elapsed()}s] candidate N {rec['dimension_vector']} top {top}")
        found, counts = search_around(tw, chains, N, top, side, middle_bound, first_bound, deadline, log)
        rec["counts"] = counts
        state["candidates"].append(rec)
        for _, _, entry in found:
            entry["top_cohomology_dimension_vector"] = list(N.dimension_vector)
            state["rigid_found"].append(entry)
        save()
        log(f"  [{elapsed()}s] N {rec['dimension_vector']}: {counts}")
        if counts["stopped"]:
            state["stopped_by_budget"] = True
            break
    state["finished"] = not state["stopped_by_budget"]
    save()
    log(f"done: orbit {orbit}, candidates {len(state['candidates'])}, rigid three-term complexes {len(state['rigid_found'])}, finished={state['finished']}, {elapsed()}s")
    return state


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--orbits", type=int, nargs="*", default=sorted(ORBITS))
    parser.add_argument("--dims", type=int, default=6)
    parser.add_argument("--middle-bound", type=int, default=3)
    parser.add_argument("--first-bound", type=int, default=3)
    parser.add_argument("--chain-depth", type=int, default=8)
    parser.add_argument("--budget-seconds", type=float, default=1500.0)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    assert len(args.orbits) == 1

    def log(message):
        print(message, flush=True)

    state = run_orbit(args.orbits[0], args.dims, args.middle_bound, args.first_bound, args.chain_depth, args.budget_seconds, args.output, log)
    state.update({"field": "GF(2)", "module_side": "right", "engine": {"qpa_rust_python_package": version("qpa-rust"), "port_commit": getattr(qpa, "PORT_GIT_COMMIT", "unknown")}, "rank": 2})
    with args.output.open("w") as handle:
        json.dump(state, handle, indent=1)


if __name__ == "__main__":
    main()
