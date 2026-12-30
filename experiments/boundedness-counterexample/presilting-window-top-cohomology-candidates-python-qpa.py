#!/usr/bin/env python3
"""Search module-level candidates for the top cohomology of a non-completable three-term object.

By `boundedness-counterexample:54`, `:57` and `:59`, the top cohomology N of
a non-completable three-term presilting object over a rank-two algebra is a
module with Ext^1(N,N)=0, Hom(N, tau N) != 0, a single simple S_a in its
top, and N in every torsion class of the descending two-term chain on the
other side (claim 56).  This program enumerates indecomposable modules of
the sixteen orbit algebras of claim 37 (GF(2)) through increasing total
dimension under a time budget and counts how many survive each filter,
recording the survivors of all filters (with the chain depth used).
Decomposable N are sums of such modules only when every summand satisfies
the closed conditions except the top condition; they are not enumerated
separately, since a rigid decomposable module's summands are rigid and lie
in the same torsion classes.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from importlib.metadata import version
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.presilting_window_qpa import TensorWindow, in_fac, module_descending_chain  # noqa: E402

ARROWS = (
    ("v0", "v1", "a"),
    ("v0", "v1", "b"),
    ("v1", "v0", "c"),
    ("v1", "v0", "d"),
)

ORBITS = {
    4: ([1, 2], [2, 8]), 5: ([1, 2], [2, 9]), 6: ([1, 2], [2, 12]), 7: ([1, 2], [6, 11]),
    12: ([1, 4], [4, 8]), 13: ([1, 4], [4, 9]), 14: ([1, 4], [4, 10]), 15: ([1, 4], [6, 11]),
    21: ([1, 6], [2, 8]), 22: ([1, 6], [2, 9]), 24: ([1, 6], [4, 8]), 25: ([1, 6], [4, 9]),
    44: ([1, 8], [3, 12]), 46: ([1, 8], [5, 10]), 51: ([6, 11], [1, 2]), 52: ([6, 11], [1, 4]),
}


def paths(parent, length):
    current = [(name, target, parent.generator(name)) for _, target, name in ARROWS]
    for _ in range(1, length):
        current = [
            (word + name, target, element * parent.generator(name))
            for word, middle, element in current
            for source, target, name in ARROWS
            if middle == source
        ]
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


def run_orbit(orbit, dims, chain_depth, budget, checkpoint, log):
    started = time.perf_counter()
    deadline = started + budget

    def elapsed():
        return round(time.perf_counter() - started, 1)

    tw = TensorWindow(build_host(*ORBITS[orbit]), 3)
    chains = {side: module_descending_chain(tw, side, chain_depth, lambda *_: None) for side in (0, 1)}
    state = {
        "orbit": orbit,
        "left_basis_masks_ac_ad_bc_bd": ORBITS[orbit][0],
        "right_basis_masks_ca_cb_da_db": ORBITS[orbit][1],
        "chain_depth": {s: len(chains[s]) - 1 for s in (0, 1)},
        "chain_dimension_vectors": {s: [list(e["newer"].dimension_vector) for e in chains[s]] for s in (0, 1)},
        "stages": [],
        "survivors": [],
        "stopped_by_budget": False,
        "finished": False,
        "elapsed_seconds": 0.0,
        "budget_seconds": budget,
    }

    def save():
        state["elapsed_seconds"] = elapsed()
        checkpoint.parent.mkdir(parents=True, exist_ok=True)
        tmp = checkpoint.with_suffix(".tmp")
        with tmp.open("w") as handle:
            json.dump(state, handle, indent=1)
        tmp.replace(checkpoint)

    log(f"orbit {orbit}: chains depth {state['chain_depth']}")
    save()
    seen_dim = 0
    for d in dims:
        if time.perf_counter() > deadline:
            state["stopped_by_budget"] = True
            log(f"  [{elapsed()}s] stopped by budget before dimension {d}")
            break
        t0 = time.perf_counter()
        modules = list(tw.A_alg.all_indec_modules_of_length_at_most(d))
        enum_seconds = round(time.perf_counter() - t0, 1)
        counts = {"dimension": d, "indecomposables": len(modules), "new": 0, "single_top": 0, "rigid": 0,
                  "non_tau_rigid": 0, "in_chain": 0, "enumeration_seconds": enum_seconds}
        for N in modules:
            if N.dimension <= seen_dim:
                continue
            counts["new"] += 1
            if N.is_projective:
                continue
            top = list(N.top().dimension_vector)
            sides = [j for j in range(tw.rank) if top[j] == 0]
            if len(sides) != 1:
                continue
            counts["single_top"] += 1
            if N.ext1(N).dimension:
                continue
            counts["rigid"] += 1
            tau = N.d_tr()
            if tau.is_zero or not (N.hom_basis_to(tau) or []):
                continue
            counts["non_tau_rigid"] += 1
            side = sides[0]
            chain = chains[side]
            inside = all(in_fac(tw, N, el["torsion_generator"]) for el in chain[1:])
            if not inside:
                continue
            counts["in_chain"] += 1
            record = {
                "dimension_vector": list(N.dimension_vector),
                "top": top,
                "side": side,
                "tau_dimension_vector": list(tau.dimension_vector),
                "hom_to_tau": len(N.hom_basis_to(tau) or []),
                "chain_depth_checked": len(chain) - 1,
            }
            state["survivors"].append(record)
            log(f"  [{elapsed()}s] SURVIVOR dim {record['dimension_vector']} top {top} side {side} Hom(N,tauN)={record['hom_to_tau']}")
        seen_dim = d
        state["stages"].append(counts)
        save()
        log(f"  [{elapsed()}s] dimension {d}: {counts}")
    state["finished"] = not state["stopped_by_budget"]
    save()
    log(f"done: orbit {orbit}, stages {[s['dimension'] for s in state['stages']]}, survivors {len(state['survivors'])}, {elapsed()}s")
    return state


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--orbits", type=int, nargs="*", default=sorted(ORBITS))
    parser.add_argument("--dims", type=int, nargs="*", default=[5, 6, 7, 8])
    parser.add_argument("--chain-depth", type=int, default=8)
    parser.add_argument("--budget-seconds", type=float, default=1500.0)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    assert len(args.orbits) == 1

    def log(message):
        print(message, flush=True)

    state = run_orbit(args.orbits[0], args.dims, args.chain_depth, args.budget_seconds, args.output, log)
    state.update({"field": "GF(2)", "module_side": "right", "engine": {"qpa_rust_python_package": version("qpa-rust"), "port_commit": getattr(qpa, "PORT_GIT_COMMIT", "unknown")}, "rank": 2})
    with args.output.open("w") as handle:
        json.dump(state, handle, indent=1)


if __name__ == "__main__":
    main()
