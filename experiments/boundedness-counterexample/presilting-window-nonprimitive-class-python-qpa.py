#!/usr/bin/env python3
"""Hunt rigid indecomposable complexes with zero or non-primitive Grothendieck class.

By `boundedness-counterexample:52`, a rigid indecomposable object of
K^b(proj A) whose class in K_0 is zero or not primitive is non-completable,
and in rank two every summand of an oversized presilting object is
non-completable.  This program enumerates, over the sixteen
finite-global-dimension rank-two orbit algebras of claim 37 (GF(2)), all
minimal complexes of projectives of a prescribed list of shapes whose
alternating projective multiplicities give a zero or non-primitive class,
tests indecomposability and rigidity through the Chang--Tang tensor model
(lib/presilting_window_qpa.py), and records every rigid object found, with
its class.  Shapes are processed cheapest first under a time budget with a
checkpoint after every shape, so a kill leaves the completed shapes, the
rigid objects found (with rebuild data), and the list of unprocessed shapes.

Shape selection (window 3, so three- and four-term shapes fit):
  --total-three  : three-term shapes with exactly this total multiplicity and
                   non-primitive class (default 5 and 6);
  --total-four   : four-term shapes with exactly this total and class zero
                   (default 6);
  --max-bits     : skip shapes with a differential bitmask wider than this
                   (default 16; the 24-bit shapes are out of budget).
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
import time
from importlib.metadata import version
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.presilting_window_qpa import (  # noqa: E402
    TensorWindow,
    compatibility,
    maximum_cliques,
    rigid_for_shape,
    syzygy_chain,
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


def nonprimitive(c):
    return math.gcd(*(abs(x) for x in c)) != 1


def shape_list(tw, totals_three, totals_four, max_bits):
    rank = tw.rank
    types = list(range(rank))
    out = []
    for length, totals, predicate in (
        (3, totals_three, lambda c: nonprimitive(c)),
        (4, totals_four, lambda c: all(x == 0 for x in c)),
    ):
        for total in totals:
            multisets = []
            for size in range(1, total + 1):
                multisets.extend(itertools.combinations_with_replacement(types, size))
            for combo in itertools.product(multisets, repeat=length):
                if sum(len(t) for t in combo) != total:
                    continue
                c = shape_class(combo, rank)
                if not predicate(c):
                    continue
                bits = [sum(len(tw.rad[(i, j)]) for i in combo[k] for j in combo[k + 1]) for k in range(length - 1)]
                out.append({"shape": combo, "class": c, "bits": bits, "total": total})
    kept = [s for s in out if max(s["bits"]) <= max_bits]
    skipped = [s for s in out if max(s["bits"]) > max_bits]
    # cheapest first: by the wider differential, then by total size; class zero first among equals
    kept.sort(key=lambda s: (max(s["bits"]), sum(s["bits"]), s["total"], any(s["class"])))
    return kept, skipped


def run_orbit(orbit, window, totals_three, totals_four, max_bits, budget, checkpoint, log):
    started = time.perf_counter()
    deadline = started + budget

    def elapsed():
        return round(time.perf_counter() - started, 1)

    tw = TensorWindow(build_host(*ORBITS[orbit]), window)
    kept, skipped = shape_list(tw, totals_three, totals_four, max_bits)
    state = {
        "orbit": orbit,
        "left_basis_masks_ac_ad_bc_bd": ORBITS[orbit][0],
        "right_basis_masks_ca_cb_da_db": ORBITS[orbit][1],
        "algebra_dimension": int(tw.A.dimension()),
        "simple_projective_dimensions": tw.simple_pd,
        "tensor_algebra_dimension": int(tw.B.dimension()),
        "window": window,
        "shapes_planned": len(kept),
        "shapes_skipped_by_width": [{"shape": [list(t) for t in s["shape"]], "class": s["class"], "bits": s["bits"]} for s in skipped],
        "shapes_completed": [],
        "shapes_unprocessed": [[list(t) for t in s["shape"]] for s in kept],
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

    log(
        f"orbit {orbit}: dim A = {tw.A.dimension()}, dim B = {tw.B.dimension()}, "
        f"{len(kept)} shapes planned, {len(skipped)} skipped by width"
    )
    save()
    found_entries = []
    for index, spec in enumerate(kept):
        if time.perf_counter() > deadline:
            state["stopped_by_budget"] = True
            log(f"  [{elapsed()}s] stopped by budget after {index}/{len(kept)} shapes")
            break
        found, stats = rigid_for_shape(tw, spec["shape"], log)
        stats["class"] = spec["class"]
        stats["bits"] = spec["bits"]
        state["shapes_completed"].append(stats)
        state["shapes_unprocessed"] = [[list(t) for t in s["shape"]] for s in kept[index + 1 :]]
        for entry in found:
            found_entries.append(entry)
            record = {
                "label": f"N{len(state['rigid_found'])}",
                "shape": entry["shape"],
                "class": spec["class"],
                "differentials": entry["differentials"],
                "ranks": entry["ranks"],
                "homology": entry["homology"],
                "term_dims": entry["term_dims"],
                "term_mats": entry["term_mats"],
                "diff_mats": entry["diff_mats"],
                "module_dimension": entry["module"].dimension,
            }
            state["rigid_found"].append(record)
            log(
                f"  [{elapsed()}s] NON-COMPLETABLE RIGID OBJECT {record['label']}: shape {entry['shape']}, "
                f"class {spec['class']}, homology {entry['homology']}, dim {record['module_dimension']}"
            )
        save()
    if found_entries and time.perf_counter() < deadline - 30:
        placed = []
        for index, entry in enumerate(found_entries):
            length = len(entry["shape"])
            for offset in range(window + 2 - length):
                module = entry["module"] if offset == 0 else tw.tensor_module_from_data(
                    entry["term_dims"], entry["term_mats"], entry["diff_mats"], offset
                )
                placed.append(
                    {
                        "module": module,
                        "chain": entry["chain"] if offset == 0 else syzygy_chain(module, window),
                        "offset": offset,
                        "length": length,
                        "label": f"N{index}@{offset}",
                    }
                )
        adjacency, _ = compatibility(tw, placed, log)
        clique, all_best = maximum_cliques(list(range(len(placed))), adjacency)
        state["compatibility_among_found"] = {
            "placed": len(placed),
            "edges": [[placed[x]["label"], placed[y]["label"]] for x in adjacency for y in adjacency[x] if x < y],
            "maximum_clique": len(clique),
            "maximum_cliques": [[placed[v]["label"] for v in c] for c in all_best[:20]],
        }
        log(f"  [{elapsed()}s] compatibility among found: {len(placed)} placed, max clique {len(clique)}")
    state["finished"] = not state["stopped_by_budget"]
    save()
    log(
        f"done: orbit {orbit}, shapes {len(state['shapes_completed'])}/{len(kept)}, "
        f"rigid non-completable objects {len(state['rigid_found'])}, finished={state['finished']}, {elapsed()}s"
    )
    return state


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--orbits", type=int, nargs="*", default=sorted(ORBITS))
    parser.add_argument("--window", type=int, default=3)
    parser.add_argument("--total-three", type=int, nargs="*", default=[5, 6])
    parser.add_argument("--total-four", type=int, nargs="*", default=[6])
    parser.add_argument("--max-bits", type=int, default=16)
    parser.add_argument("--budget-seconds", type=float, default=1500.0)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    assert len(args.orbits) == 1, "one orbit per process"

    def log(message):
        print(message, flush=True)

    state = run_orbit(
        args.orbits[0], args.window, args.total_three, args.total_four, args.max_bits, args.budget_seconds, args.output, log
    )
    state.update(
        {
            "field": "GF(2)",
            "module_side": "right",
            "engine": {
                "qpa_rust_python_package": version("qpa-rust"),
                "port_commit": getattr(qpa, "PORT_GIT_COMMIT", "unknown"),
            },
            "rank": 2,
            "totals_three": args.total_three,
            "totals_four": args.total_four,
            "max_bits": args.max_bits,
        }
    )
    with args.output.open("w") as handle:
        json.dump(state, handle, indent=1)


if __name__ == "__main__":
    main()
