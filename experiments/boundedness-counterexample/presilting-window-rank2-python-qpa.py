#!/usr/bin/env python3
"""Search small presilting complexes in a bounded window over rank-two hosts.

Hosts are the sixteen finite-global-dimension orbit representatives of the
paired relation-plane Loewy-four family (boundedness-counterexample claim 37),
over GF(2).  A basic presilting object with three pairwise non-isomorphic
indecomposable summands would give a finite-projective-dimension Boundedness
counterexample through claim 41.

Complexes of projectives supported in the window [0, N] are encoded, following
Chang--Tang (arXiv:2608.20722v1, TeX lines 369--570), as right modules over the
tensor algebra B = A (x) R_N, where R_N is the radical-square-zero line algebra
on N+1 vertices; see lib/presilting_window_qpa.py.  For such a module X and
any B-module Y,

    Ext_B^r(X, Y) = Hom_{K^b(proj A)}(X, Y[r])    (r >= 1),

and pd_B(X) <= N, so the presilting conditions are exactly the vanishing of
Ext_B^1, ..., Ext_B^N, computed by the QPA engine.

Enumeration is exact within its stated scope: every minimal complex whose
terms have at most --multiplicity-bound indecomposable projective summands in
total and whose support has length L <= N+1, reduced by row and column
transvections among equal-type summands (an isomorphism-preserving symmetry),
pruned by split-off stalk summands, tested for indecomposability and rigidity
by the engine, and deduplicated up to isomorphism.  Every rigid indecomposable
is then placed at every offset inside the window and the exact positive-Ext
compatibility graph is computed.  With --module-bound d, minimal projective
resolutions of the self-orthogonal indecomposable modules of total dimension
at most d (completed by injectives and first AR translates of the simples)
with projective dimension at most N are placed as well.

The results of `boundedness-counterexample:48` were produced by the
standalone version of this program at repository commit 3320296f; this
version delegates the engine glue to lib/presilting_window_qpa.py with the
same enumeration and outputs.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.presilting_window_qpa import (  # noqa: E402
    TensorWindow,
    compatibility,
    enumerate_rigid,
    ext_profile,
    hom_data,
    maximum_cliques,
    module_data,
    syzygy_chain,
)

ARROWS = (
    ("v0", "v1", "a"),
    ("v0", "v1", "b"),
    ("v1", "v0", "c"),
    ("v1", "v0", "d"),
)

# Orbit representatives from
# data/boundedness-counterexample/rank2-two-by-two-relation-plane-loewy4-gf2-d5.json:
# basis masks of the left plane in span{ac,ad,bc,bd} and of the right plane in
# span{ca,cb,da,db} (bit k selects the k-th listed path).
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


def module_stalk_pool(tw, module_bound, log):
    """Self-orthogonal indecomposable A-modules of pd <= window as resolutions."""
    window = tw.window
    global_dimension = max(tw.simple_pd)
    started = time.perf_counter()
    modules = list(tw.A_alg.all_indec_modules_of_length_at_most(module_bound))
    labels = [f"M{index}" for index in range(len(modules))]

    def append(label, module):
        if module.is_zero:
            return
        for old in modules:
            if old.dimension_vector == module.dimension_vector and old.isomorphic_to(module):
                return
        modules.append(module)
        labels.append(label)

    for index, module in enumerate(tw.A.indecomposable_injectives()):
        append(f"I{index}", module)
    for index, simple in enumerate(tw.A.simple_modules()):
        append(f"tauS{index}", simple.d_tr())
        append(f"tau^-S{index}", simple.tr_d())
    enumeration_seconds = round(time.perf_counter() - started, 2)
    pool = []
    self_orthogonal = 0
    for label, module in zip(labels, modules):
        if module.is_projective:
            continue
        chain = syzygy_chain(module, global_dimension)
        if any(ext_profile(chain, module)):
            continue
        self_orthogonal += 1
        pd = module.projective_dimension(window + 1)
        if pd is None or pd > window:
            continue
        resolution = module.projective_resolution()
        objects = [resolution.object(i) for i in range(pd + 1)]
        maps = [resolution.differential(i) for i in range(1, pd + 1)]
        terms = [objects[pd - j] for j in range(pd + 1)]
        diffs = [maps[pd - 1 - j] for j in range(pd)]
        for j, d in enumerate(diffs):
            assert d.source.dimension_vector == terms[j].dimension_vector
            assert d.range.dimension_vector == terms[j + 1].dimension_vector
        term_dims = []
        term_mats = []
        for t in terms:
            dims, mats = module_data(t)
            term_dims.append(dims)
            term_mats.append(mats)
        pool.append(
            {
                "label": label,
                "dimension_vector": list(module.dimension_vector),
                "projective_dimension": pd,
                "resolution_top_multiplicities": [list(t.top().dimension_vector) for t in terms],
                "term_dims": term_dims,
                "term_mats": term_mats,
                "diff_mats": [hom_data(d) for d in diffs],
                "length": pd + 1,
            }
        )
    log(
        f"  module stalks: {len(modules)} indecomposables through dimension {module_bound} "
        f"with completion ({enumeration_seconds}s), {self_orthogonal} nonprojective "
        f"self-orthogonal, {len(pool)} with pd <= {window}"
    )
    return pool, {
        "module_bound": module_bound,
        "indecomposables_with_completion": len(modules),
        "enumeration_seconds": enumeration_seconds,
        "nonprojective_self_orthogonal": self_orthogonal,
        "stalks_with_pd_at_most_window": len(pool),
    }


def k0_class(shape, offset):
    cls = Counter()
    for j, summands in enumerate(shape):
        sign = -1 if (j + offset) % 2 else 1
        for i in summands:
            cls[i] += sign
    return cls


def run_orbit(orbit, window, bound, log, module_bound=None):
    started = time.perf_counter()
    tw = TensorWindow(build_host(*ORBITS[orbit]), window)
    log(
        f"orbit {orbit}: dim A = {tw.A.dimension()}, simple pd {tw.simple_pd}, "
        f"dim B = {tw.B.dimension()}, rad dims { {str(k): len(v) for k, v in tw.rad.items()} }"
    )
    pool, stats = enumerate_rigid(tw, bound, log)
    placed = []
    for index, entry in enumerate(pool):
        length = len(entry["shape"])
        for offset in range(window + 2 - length):
            if offset == 0:
                module = entry["module"]
                chain = entry["chain"]
            else:
                module = tw.tensor_module_from_data(entry["term_dims"], entry["term_mats"], entry["diff_mats"], offset)
                chain = syzygy_chain(module, window)
            placed.append(
                {
                    "type": index,
                    "offset": offset,
                    "length": length,
                    "module": module,
                    "chain": chain,
                    "label": f"T{index}@{offset}",
                }
            )
    stalk_pool = []
    stalk_stats = None
    if module_bound is not None:
        stalk_pool, stalk_stats = module_stalk_pool(tw, module_bound, log)
        duplicates = 0
        for entry in stalk_pool:
            length = entry["length"]
            for offset in range(window + 2 - length):
                module = tw.tensor_module_from_data(entry["term_dims"], entry["term_mats"], entry["diff_mats"], offset)
                if any(
                    p["offset"] == offset
                    and p["module"].dimension_vector == module.dimension_vector
                    and p["module"].isomorphic_to(module)
                    for p in placed
                ):
                    duplicates += 1
                    continue
                chain = syzygy_chain(module, window)
                assert not any(ext_profile(chain, module))
                placed.append(
                    {
                        "type": None,
                        "stalk": entry["label"],
                        "offset": offset,
                        "length": length,
                        "module": module,
                        "chain": chain,
                        "label": f"{entry['label']}@{offset}",
                        "k0": [
                            sum(
                                (-1 if (j + offset) % 2 else 1) * entry["resolution_top_multiplicities"][j][i]
                                for j in range(length)
                            )
                            for i in range(tw.rank)
                        ],
                    }
                )
        stalk_stats["placed_stalks"] = sum(1 for p in placed if p["type"] is None)
        stalk_stats["duplicates_of_complex_pool"] = duplicates
        log(f"  placed {stalk_stats['placed_stalks']} module stalks ({duplicates} duplicates skipped)")
    adjacency, _ = compatibility(tw, placed, log)
    vertices = list(range(len(placed)))
    clique, all_best = maximum_cliques(vertices, adjacency)
    edges = [(x, y) for x in vertices for y in vertices if x < y and y in adjacency[x]]

    def describe(p):
        if p["type"] is None:
            return {"label": p["label"], "offset": p["offset"], "k0_class": p["k0"]}
        return {
            "label": p["label"],
            "type": p["type"],
            "offset": p["offset"],
            "shape": pool[p["type"]]["shape"],
            "k0_class": [k0_class(pool[p["type"]]["shape"], p["offset"])[i] for i in range(tw.rank)],
        }

    edge_records = []
    for x, y in edges:
        cx = describe(placed[x])["k0_class"]
        cy = describe(placed[y])["k0_class"]
        edge_records.append(
            {"pair": [placed[x]["label"], placed[y]["label"]], "class_determinant": cx[0] * cy[1] - cx[1] * cy[0]}
        )
    report = {
        "orbit": orbit,
        "left_basis_masks_ac_ad_bc_bd": ORBITS[orbit][0],
        "right_basis_masks_ca_cb_da_db": ORBITS[orbit][1],
        "algebra_dimension": int(tw.A.dimension()),
        "simple_projective_dimensions": tw.simple_pd,
        "tensor_algebra_dimension": int(tw.B.dimension()),
        "radical_hom_dimensions": {f"{i}->{j}": len(v) for (i, j), v in tw.rad.items()},
        "shapes": stats,
        "rigid_types": [
            {
                "type": index,
                "shape": entry["shape"],
                "differentials": entry["differentials"],
                "ranks": entry["ranks"],
                "homology": entry["homology"],
                "dimension_vector": entry["module"].dimension_vector,
                "chain_map_endomorphism_dimension": len(entry["module"].hom_basis_to(entry["module"]) or []),
            }
            for index, entry in enumerate(pool)
        ],
        "module_stalks": stalk_stats,
        "module_stalk_pool": [
            {k: v for k, v in entry.items() if k in ("label", "dimension_vector", "projective_dimension", "resolution_top_multiplicities")}
            for entry in stalk_pool
        ],
        "placed_objects": len(placed),
        "compatible_edges": edge_records,
        "maximum_clique": len(clique),
        "maximum_cliques": [[placed[v]["label"] for v in c] for c in all_best],
        "seconds": round(time.perf_counter() - started, 2),
    }
    log(
        f"orbit {orbit}: rigid types {len(pool)}, placed {len(placed)}, edges {len(edges)}, "
        f"max clique {len(clique)}, {report['seconds']}s"
    )
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--orbits", type=int, nargs="*", default=sorted(ORBITS))
    parser.add_argument("--window", type=int, default=2)
    parser.add_argument("--multiplicity-bound", type=int, default=4)
    parser.add_argument(
        "--module-bound",
        type=int,
        default=None,
        help="also place minimal resolutions of self-orthogonal modules through this dimension",
    )
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    def log(message):
        print(message, flush=True)

    reports = []
    for orbit in args.orbits:
        reports.append(run_orbit(orbit, args.window, args.multiplicity_bound, log, module_bound=args.module_bound))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w") as handle:
            json.dump(
                {
                    "field": "GF(2)",
                    "module_side": "right",
                    "window": args.window,
                    "multiplicity_bound": args.multiplicity_bound,
                    "module_bound": args.module_bound,
                    "engine": {
                        "qpa_rust_python_package": version("qpa-rust"),
                        "port_commit": getattr(qpa, "PORT_GIT_COMMIT", "unknown"),
                    },
                    "rank": 2,
                    "orbits": reports,
                    "maximum_clique": max(r["maximum_clique"] for r in reports),
                    "counterexample": any(r["maximum_clique"] > 2 for r in reports),
                },
                handle,
                indent=1,
            )
    log(f"overall maximum clique {max(r['maximum_clique'] for r in reports)}")


if __name__ == "__main__":
    main()
