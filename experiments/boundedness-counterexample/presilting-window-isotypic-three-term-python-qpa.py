#!/usr/bin/env python3
"""Enumerate three-term rigid complexes with isotypic end terms and certify completability.

By `boundedness-counterexample:54` a non-completable three-term presilting
object over a rank-two algebra has isotypic first and last terms, and by
claim 52 the summands of a rank-two oversized presilting object are
non-completable.  This program enumerates, over the sixteen orbit algebras
of claim 37 (GF(2)), all minimal complexes of projectives of three-term
shapes with isotypic end terms and prescribed total multiplicities, tests
indecomposability and rigidity through the tensor model, and applies the
finite completability certificate of claim 56 to every rigid indecomposable
found: the descending two-term mutation chains of the host are computed to
--chain-depth, and a rigid object is either certified partial silting (with
the step at which its top cohomology leaves the chain) or recorded as a
depth-limited survivor, the only possible counterexample material.

Budgeted and checkpointed like the other window programs.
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
    completability_certificate,
    module_descending_chain,
    rigid_for_shape,
    top_cohomology,
)

ARROWS = (
    ("v0", "v1", "a"),
    ("v0", "v1", "b"),
    ("v1", "v0", "c"),
    ("v1", "v0", "d"),
)

ORBITS = {
    4: ([1, 2], [2, 8]),
    5: ([1, 2], [2, 9]),
    6: ([1, 2], [2, 12]),
    7: ([1, 2], [6, 11]),
    12: ([1, 4], [4, 8]),
    13: ([1, 4], [4, 9]),
    14: ([1, 4], [4, 10]),
    15: ([1, 4], [6, 11]),
    21: ([1, 6], [2, 8]),
    22: ([1, 6], [2, 9]),
    24: ([1, 6], [4, 8]),
    25: ([1, 6], [4, 9]),
    44: ([1, 8], [3, 12]),
    46: ([1, 8], [5, 10]),
    51: ([6, 11], [1, 2]),
    52: ([6, 11], [1, 4]),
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


def shape_class(shape, rank):
    c = [0] * rank
    for j, term in enumerate(shape):
        for i in term:
            c[i] += -1 if j % 2 else 1
    return c


def isotypic_shapes(tw, totals, max_bits):
    types = list(range(tw.rank))
    out = []
    for total in totals:
        multisets = []
        for size in range(1, total + 1):
            multisets.extend(itertools.combinations_with_replacement(types, size))
        for first in multisets:
            if len(set(first)) != 1:
                continue
            for last in multisets:
                if len(set(last)) != 1:
                    continue
                for middle in multisets:
                    shape = (first, middle, last)
                    if sum(len(t) for t in shape) != total:
                        continue
                    bits = [sum(len(tw.rad[(i, j)]) for i in shape[k] for j in shape[k + 1]) for k in range(2)]
                    out.append({"shape": shape, "class": shape_class(shape, tw.rank), "bits": bits, "total": total})
    kept = [s for s in out if max(s["bits"]) <= max_bits]
    skipped = [s for s in out if max(s["bits"]) > max_bits]
    kept.sort(key=lambda s: (max(s["bits"]), sum(s["bits"]), s["total"]))
    return kept, skipped


def run_orbit(orbit, totals, max_bits, chain_depth, budget, checkpoint, log):
    started = time.perf_counter()
    deadline = started + budget

    def elapsed():
        return round(time.perf_counter() - started, 1)

    tw = TensorWindow(build_host(*ORBITS[orbit]), 3)
    state = {
        "orbit": orbit,
        "left_basis_masks_ac_ad_bc_bd": ORBITS[orbit][0],
        "right_basis_masks_ca_cb_da_db": ORBITS[orbit][1],
        "algebra_dimension": int(tw.A.dimension()),
        "simple_projective_dimensions": tw.simple_pd,
        "window": 3,
        "chain_depth": chain_depth,
        "chains": {},
        "shapes_completed": [],
        "shapes_unprocessed": [],
        "rigid_found": [],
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

    log(f"orbit {orbit}: dim A = {tw.A.dimension()}, dim B = {tw.B.dimension()}")
    chains = {}
    for side in (0, 1):
        chains[side] = module_descending_chain(tw, side, chain_depth, log)
        state["chains"][str(side)] = [
            {
                "older_dimension_vector": list(el["older"].dimension_vector),
                "newer_dimension_vector": list(el["newer"].dimension_vector),
            }
            for el in chains[side]
        ]
    log(f"  [{elapsed()}s] chains built: depths {[len(chains[s]) - 1 for s in (0, 1)]}")
    kept, skipped = isotypic_shapes(tw, totals, max_bits)
    state["shapes_planned"] = len(kept)
    state["shapes_skipped_by_width"] = [[list(t) for t in s["shape"]] for s in skipped]
    state["shapes_unprocessed"] = [[list(t) for t in s["shape"]] for s in kept]
    save()
    log(f"  {len(kept)} isotypic-end three-term shapes planned ({len(skipped)} skipped by width)")
    survivors = 0
    for index, spec in enumerate(kept):
        if time.perf_counter() > deadline:
            state["stopped_by_budget"] = True
            log(f"  [{elapsed()}s] stopped by budget after {index}/{len(kept)} shapes")
            break
        found, stats = rigid_for_shape(tw, spec["shape"], log)
        stats["class"] = spec["class"]
        stats["bits"] = spec["bits"]
        verdicts = []
        for entry in found:
            module = entry["module"]
            N = top_cohomology(tw, module)
            verdict = completability_certificate(tw, chains, module, chain_depth)
            record = {
                "label": f"R{len(state['rigid_found'])}",
                "shape": entry["shape"],
                "class": spec["class"],
                "differentials": entry["differentials"],
                "homology": entry["homology"],
                "top_cohomology_dimension_vector": list(N.dimension_vector),
                "term_dims": entry["term_dims"],
                "term_mats": entry["term_mats"],
                "diff_mats": entry["diff_mats"],
                "module_dimension": module.dimension,
                "certificate": verdict,
            }
            state["rigid_found"].append(record)
            verdicts.append(verdict["verdict"])
            if verdict["verdict"] == "survivor":
                survivors += 1
                log(f"  [{elapsed()}s] SURVIVOR {record['label']}: shape {entry['shape']}, class {spec['class']}, N {list(N.dimension_vector)}, {verdict}")
            else:
                log(f"  [{elapsed()}s] rigid {record['label']} certified completable: {verdict.get('reason')}")
        stats["verdicts"] = verdicts
        state["shapes_completed"].append(stats)
        state["shapes_unprocessed"] = [[list(t) for t in s["shape"]] for s in kept[index + 1 :]]
        save()
    state["survivors"] = survivors
    state["finished"] = not state["stopped_by_budget"]
    save()
    log(
        f"done: orbit {orbit}, shapes {len(state['shapes_completed'])}/{len(kept)}, rigid {len(state['rigid_found'])}, "
        f"survivors {survivors}, finished={state['finished']}, {elapsed()}s"
    )
    return state


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--orbits", type=int, nargs="*", default=sorted(ORBITS))
    parser.add_argument("--totals", type=int, nargs="*", default=[5, 6])
    parser.add_argument("--max-bits", type=int, default=16)
    parser.add_argument("--chain-depth", type=int, default=4)
    parser.add_argument("--budget-seconds", type=float, default=1500.0)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    assert len(args.orbits) == 1, "one orbit per process"

    def log(message):
        print(message, flush=True)

    state = run_orbit(args.orbits[0], args.totals, args.max_bits, args.chain_depth, args.budget_seconds, args.output, log)
    state.update(
        {
            "field": "GF(2)",
            "module_side": "right",
            "engine": {
                "qpa_rust_python_package": version("qpa-rust"),
                "port_commit": getattr(qpa, "PORT_GIT_COMMIT", "unknown"),
            },
            "rank": 2,
            "totals": args.totals,
            "max_bits": args.max_bits,
        }
    )
    with args.output.open("w") as handle:
        json.dump(state, handle, indent=1)


if __name__ == "__main__":
    main()
