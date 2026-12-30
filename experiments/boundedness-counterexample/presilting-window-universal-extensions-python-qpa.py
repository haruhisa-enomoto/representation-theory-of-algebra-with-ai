#!/usr/bin/env python3
"""Grow rigid complexes by universal extensions in a window and test for oversized presilting.

Hosts are the sixteen finite-global-dimension rank-two orbit representatives
of `boundedness-counterexample:37` over GF(2).  Complexes of projectives in
the window [0, N] are right modules over B = A (x) R_N (Chang--Tang model,
see lib/presilting_window_qpa.py), so that Ext_B^r(X, Y) = Hom_K(X, Y[r]) for
r >= 1.

Round 0 seeds the pool with every rigid indecomposable minimal complex having
at most --seed-bound indecomposable projective summands (claim 48 lists them
for bound 4), placed at every offset of the window.  Each later round takes
every ordered pair (X, Y) of placed objects with 0 < dim Ext_B^1(X, Y) <=
--ext-cap, forms the universal extension 0 -> Y^e -> E -> X -> 0 (the cocone
of the universal map X -> Y[1]^e, which is how silting mutation produces new
summands), decomposes E, discards contractible disks, and keeps every new
rigid indecomposable summand as a new type placed at every offset.  After
each round the exact positive-Ext compatibility graph on all placed objects
is computed; a clique of size three would be an oversized presilting object
and hence a finite-projective-dimension Boundedness counterexample through
claim 41.

The scope of a run is exactly: the seed stratum, the number of rounds, and
the Ext cap.  Non-rigid summands and summands of extensions beyond the cap
are counted but not explored.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from fractions import Fraction
from importlib.metadata import version
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.presilting_window_qpa import (  # noqa: E402
    TensorWindow,
    compatibility,
    enumerate_rigid,
    maximum_cliques,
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


def multiplicities(tw, dims):
    """Multiplicities of the indecomposable projectives in a projective with vertex dims."""
    n = tw.rank
    cartan = [[Fraction(tw.pdata[i][0][u]) for u in range(n)] for i in range(n)]
    # solve m * C = dims
    rows = [cartan[i] + [Fraction(0)] * n for i in range(n)]
    for i in range(n):
        rows[i][n + i] = Fraction(1)
    for col in range(n):
        pivot = next(r for r in range(col, n) if rows[r][col] != 0)
        rows[col], rows[pivot] = rows[pivot], rows[col]
        factor = rows[col][col]
        rows[col] = [x / factor for x in rows[col]]
        for r in range(n):
            if r != col and rows[r][col] != 0:
                f = rows[r][col]
                rows[r] = [x - f * y for x, y in zip(rows[r], rows[col])]
    inverse = [row[n:] for row in rows]  # C^{-1}
    result = [sum(Fraction(dims[u]) * inverse[u][i] for u in range(n)) for i in range(n)]
    assert all(x.denominator == 1 and x >= 0 for x in result), result
    return [int(x) for x in result]


class Pool:
    def __init__(self, tw, log):
        self.tw = tw
        self.log = log
        self.types = []
        self.placed = []

    def add_type(self, term_dims, term_mats, diff_mats, module0, chain0, origin):
        tw = self.tw
        length = len(term_dims)
        mults = [multiplicities(tw, d) for d in term_dims]
        index = len(self.types)
        entry = {
            "label": f"T{index}",
            "origin": origin,
            "length": length,
            "term_dims": term_dims,
            "term_mats": term_mats,
            "diff_mats": diff_mats,
            "multiplicities": mults,
            "dimension": module0.dimension,
            "module0": module0,
        }
        self.types.append(entry)
        for offset in range(tw.window + 2 - length):
            module = module0 if offset == 0 else tw.tensor_module_from_data(term_dims, term_mats, diff_mats, offset)
            chain = chain0 if offset == 0 else syzygy_chain(module, tw.window)
            self.placed.append(
                {
                    "type": index,
                    "offset": offset,
                    "length": length,
                    "module": module,
                    "chain": chain,
                    "label": f"T{index}@{offset}",
                    "k0": [
                        sum((-1 if (j + offset) % 2 else 1) * mults[j][i] for j in range(length))
                        for i in range(tw.rank)
                    ],
                }
            )
        return entry

    def find_type(self, module0):
        for entry in self.types:
            if entry["dimension"] == module0.dimension and entry["module0"].isomorphic_to(module0):
                return entry
        return None


def run_orbit(orbit, window, seed_bound, ext_cap, budget, checkpoint, log):
    """One budgeted extension round with continuous checkpointing.

    Phase A: seeds and their compatibility graph.  Phase B: universal
    extensions over all pairs with 0 < Ext^1 <= ext_cap, cheapest first,
    until 55% of the budget is spent.  Phase C: incremental compatibility
    graph on the enlarged pool, object by object, until the budget ends.
    The checkpoint file is rewritten after every progress step, so a kill
    at any moment leaves the seeds, every new rigid type (with the data
    needed to rebuild it), the pairs processed, and the exact compatibility
    subgraph on the completed prefix.
    """
    started = time.perf_counter()
    deadline = started + budget
    ext_deadline = started + 0.55 * budget

    def elapsed():
        return round(time.perf_counter() - started, 1)

    state = {
        "orbit": orbit,
        "left_basis_masks_ac_ad_bc_bd": ORBITS[orbit][0],
        "right_basis_masks_ca_cb_da_db": ORBITS[orbit][1],
        "phase": "setup",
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

    tw = TensorWindow(build_host(*ORBITS[orbit]), window)
    state.update(
        {
            "algebra_dimension": int(tw.A.dimension()),
            "simple_projective_dimensions": tw.simple_pd,
            "tensor_algebra_dimension": int(tw.B.dimension()),
        }
    )
    log(f"orbit {orbit}: dim A = {tw.A.dimension()}, simple pd {tw.simple_pd}, dim B = {tw.B.dimension()}")
    seeds, seed_stats = enumerate_rigid(tw, seed_bound, lambda *_: None)
    pool = Pool(tw, log)
    for entry in seeds:
        pool.add_type(entry["term_dims"], entry["term_mats"], entry["diff_mats"], entry["module"], entry["chain"], "seed")
    state["seed_shapes"] = seed_stats

    def type_records():
        return [
            {
                "label": t["label"],
                "origin": t["origin"],
                "length": t["length"],
                "multiplicities": t["multiplicities"],
                "term_dims": t["term_dims"],
                "term_mats": t["term_mats"],
                "diff_mats": t["diff_mats"],
                "module_dimension": t["dimension"],
            }
            for t in pool.types
        ]

    state["types"] = type_records()
    state["phase"] = "round0"
    save()
    log(f"  [{elapsed()}s] seeds: {len(pool.types)} types, {len(pool.placed)} placed")
    adjacency, ext1 = compatibility(tw, pool.placed, log)
    n0 = len(pool.placed)
    clique, all_best = maximum_cliques(list(range(n0)), adjacency)
    state["round0"] = {
        "types": len(pool.types),
        "placed": n0,
        "edges": sum(len(v) for v in adjacency.values()) // 2,
        "maximum_clique": len(clique),
        "ext1_table": [[ext1[x][y] for y in range(n0)] for x in range(n0)],
    }
    log(f"  [{elapsed()}s] round 0: placed {n0}, edges {state['round0']['edges']}, max clique {len(clique)}")

    # ---- phase B: extensions, cheapest first
    pairs = sorted(
        (
            (ext1[x][y], x, y)
            for x in range(n0)
            for y in range(n0)
            if x != y and ext1[x][y] is not None and 0 < ext1[x][y] <= ext_cap
        )
    )
    progress = {
        "pairs_total": len(pairs),
        "pairs_over_cap": sum(
            1 for x in range(n0) for y in range(n0) if x != y and ext1[x][y] is not None and ext1[x][y] > ext_cap
        ),
        "pairs_processed": 0,
        "new_rigid_types": 0,
        "nonrigid_summands": 0,
        "known_summands": 0,
        "contractible_disks": 0,
        "stopped_by_budget": False,
        "last_pair": None,
    }
    state["extensions"] = progress
    state["phase"] = "extensions"
    save()
    last_save = time.perf_counter()
    for e, x, y in pairs:
        if time.perf_counter() > ext_deadline:
            progress["stopped_by_budget"] = True
            log(f"  [{elapsed()}s] extension phase stopped by budget after {progress['pairs_processed']}/{len(pairs)} pairs")
            break
        X = pool.placed[x]
        Y = pool.placed[y]
        ee, middle = tw.universal_extension(X["module"], Y["module"])
        assert ee == e
        for part in middle.decompose():
            if tw.is_contractible_disk(part):
                progress["contractible_disks"] += 1
                continue
            data = tw.complex_data(part)
            assert data is not None
            offset, term_dims, term_mats, diff_mats = data
            module0 = part if offset == 0 else tw.tensor_module_from_data(term_dims, term_mats, diff_mats, 0)
            if pool.find_type(module0) is not None:
                progress["known_summands"] += 1
                continue
            rigid, chain0 = tw.rigidity(module0)
            if not rigid:
                progress["nonrigid_summands"] += 1
                continue
            entry = pool.add_type(term_dims, term_mats, diff_mats, module0, chain0, f"ext({X['label']},{Y['label']})")
            progress["new_rigid_types"] += 1
            log(
                f"  [{elapsed()}s] new rigid type {entry['label']} from {X['label']}->{Y['label']} (e={e}): "
                f"length {entry['length']}, multiplicities {entry['multiplicities']}, dim {entry['dimension']}"
            )
        progress["pairs_processed"] += 1
        progress["last_pair"] = [X["label"], Y["label"], e]
        if time.perf_counter() - last_save > 20:
            state["types"] = type_records()
            save()
            last_save = time.perf_counter()
    state["types"] = type_records()
    log(
        f"  [{elapsed()}s] extensions: {progress['pairs_processed']}/{len(pairs)} pairs, new rigid types "
        f"{progress['new_rigid_types']}, nonrigid {progress['nonrigid_summands']}, known {progress['known_summands']}, "
        f"disks {progress['contractible_disks']}; pool {len(pool.types)} types, {len(pool.placed)} placed"
    )
    state["phase"] = "compatibility"
    save()

    # ---- phase C: incremental compatibility on the enlarged pool
    placed = pool.placed
    n = len(placed)
    completed = 0
    edges = []
    compat = {
        "objects_total": n,
        "objects_completed": 0,
        "edges": edges,
        "maximum_clique_on_completed": None,
        "stopped_by_budget": False,
    }
    state["compatibility"] = compat

    def decide(x, y):
        X = placed[x]
        Y = placed[y]
        for r in range(1, window + 1):
            if not supports_meet(X["offset"], X["length"], Y["offset"], Y["length"], r):
                continue
            source = X["chain"][r - 1]
            if source.is_zero:
                continue
            if source.ext1(Y["module"]).dimension:
                return False
        return True

    adj = {i: set() for i in range(n)}
    last_save = time.perf_counter()
    for i in range(n):
        if time.perf_counter() > deadline - 60:
            compat["stopped_by_budget"] = True
            log(f"  [{elapsed()}s] compatibility stopped by budget after {completed}/{n} objects")
            break
        for j in range(i):
            if i < n0 and j < n0:
                compatible = j in adjacency[i]
            else:
                compatible = decide(i, j) and decide(j, i)
            if compatible:
                adj[i].add(j)
                adj[j].add(i)
                edges.append([placed[i]["label"], placed[j]["label"]])
        completed = i + 1
        compat["objects_completed"] = completed
        if time.perf_counter() - last_save > 20 or completed == n:
            clique, _ = maximum_cliques(list(range(completed)), {k: adj[k] & set(range(completed)) for k in range(completed)})
            compat["maximum_clique_on_completed"] = len(clique)
            save()
            last_save = time.perf_counter()
            if len(clique) > tw.rank:
                log(f"  [{elapsed()}s] OVERSIZED PRESILTING CANDIDATE: clique {[placed[v]['label'] for v in clique]}")
    clique, all_best = maximum_cliques(list(range(completed)), {k: adj[k] & set(range(completed)) for k in range(completed)})
    compat["maximum_clique_on_completed"] = len(clique)
    compat["maximum_cliques"] = [[placed[v]["label"] for v in c] for c in all_best[:20]]
    state["placed"] = [
        {"label": p["label"], "type": p["type"], "offset": p["offset"], "length": p["length"], "k0": p["k0"]}
        for p in placed
    ]
    state["finished"] = not compat["stopped_by_budget"] and not progress["stopped_by_budget"]
    state["phase"] = "done"
    save()
    log(
        f"  [{elapsed()}s] compatibility: {completed}/{n} objects, {len(edges)} edges, "
        f"max clique {len(clique)}{'' if state['finished'] else ' (partial)'}"
    )
    return state


def supports_meet(off_x, len_x, off_y, len_y, shift):
    lo = max(off_x, off_y - shift)
    hi = min(off_x + len_x - 1, off_y + len_y - 1 - shift)
    return lo <= hi


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--orbits", type=int, nargs="*", default=sorted(ORBITS))
    parser.add_argument("--window", type=int, default=3)
    parser.add_argument("--seed-bound", type=int, default=3)
    parser.add_argument("--ext-cap", type=int, default=4)
    parser.add_argument("--budget-seconds", type=float, default=1500.0)
    parser.add_argument("--output", type=Path, required=True, help="checkpoint/output JSON (one orbit per run)")
    args = parser.parse_args()
    assert len(args.orbits) == 1, "run one orbit per process so that the checkpoint is per orbit"

    def log(message):
        print(message, flush=True)

    checkpoint = args.output
    state = run_orbit(args.orbits[0], args.window, args.seed_bound, args.ext_cap, args.budget_seconds, checkpoint, log)
    state.update(
        {
            "field": "GF(2)",
            "module_side": "right",
            "window": args.window,
            "seed_bound": args.seed_bound,
            "ext_cap": args.ext_cap,
            "engine": {
                "qpa_rust_python_package": version("qpa-rust"),
                "port_commit": getattr(qpa, "PORT_GIT_COMMIT", "unknown"),
            },
            "rank": 2,
        }
    )
    with checkpoint.open("w") as handle:
        json.dump(state, handle, indent=1)
    log(f"done: finished={state['finished']}, max clique {state['compatibility']['maximum_clique_on_completed']}")


if __name__ == "__main__":
    main()
