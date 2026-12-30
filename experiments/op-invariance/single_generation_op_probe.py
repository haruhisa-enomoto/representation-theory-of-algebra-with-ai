"""Does OP survive if collective generation is dropped?  (claim 136)

Claim 135 proves OP for Nakayama algebras, and the proof works because there
collective generation collapses to single generation.  That raises the obvious
route for the general case: model `L_Q(A)` as the down-sets of a partial order
on `ind A` and reduce OP to a statement about two orders.  Define the **naive**
profiles as the size-graded counts of down-sets of

    Fac-order:  Y <= X  iff  X is a quotient of Y,
    Sub-order:  Y <= X  iff  X is a submodule of Y,

which are exactly the Horn systems whose premises are all singletons.

This script measures two things on each algebra and its opposite:

1. whether `naive_Q = naive_S` (naive OP), and
2. whether each naive profile agrees with the true one, against the count of
   indecomposables with non-simple top and with non-simple socle.

Engine: the Rust QPA port via `subcat.qpa_lattice` (indecomposables by knitting
the AR quiver) and `subcat.qpa_horn` (the true minimal Horn premises, then the
Rust `delete-layer-par` profiler).  The naive profiles reuse the same profiler
on singleton-premise rules, so true and naive counts are computed by one code
path and differ only in the rule set.

Usage:
    bash tools/uv-run python experiments/op-invariance/single_generation_op_probe.py
"""
from __future__ import annotations

import argparse
import itertools
import json
import time
from pathlib import Path

import qpa

from subcat.qpa_horn import profile_from_rules, profiles
from subcat.qpa_lattice import Closure, enumerate_ind_by_knitting

REPO = Path(__file__).resolve().parents[2]


def truncated(vertices, arrows, loewy, p):
    return qpa.QuotientAlgebra.truncated(
        qpa.Field.prime(p), qpa.Quiver(vertices, arrows), loewy)


def singleton_rules(closure, relation):
    """Horn rules for the down-sets of a single-generation order."""
    return [[1 << y for y in range(closure.n)
             if y != x and relation(frozenset([y]), x)]
            for x in range(closure.n)]


def opposite(vertices, arrows):
    return vertices, [(t, s, name) for (s, t, name) in arrows]


def evaluate(name, vertices, arrows, loewy, p, max_ind):
    try:
        algebra = truncated(vertices, arrows, loewy, p)
    except Exception:
        return {"algebra": name, "skip": "not constructible"}
    # Anything past `max_ind` is skipped, so cap the walk just above it:
    # a representation-infinite algebra then bails after a few dozen
    # modules instead of grinding to the default cap.
    inds, complete = enumerate_ind_by_knitting(algebra, cap=max_ind + 4)
    if not complete:
        return {"algebra": name, "skip": "infinite or past the cap"}
    if len(inds) > max_ind:
        return {"algebra": name, "skip": f"{len(inds)} indecomposables"}

    closure = Closure(inds, p)
    rq, rs = profiles(closure)
    naive_q = profile_from_rules(closure.n,
                                 singleton_rules(closure, closure.in_fac))
    naive_s = profile_from_rules(closure.n,
                                 singleton_rules(closure, closure.in_sub))
    non_simple_top = sum(1 for m in inds if m.top().dimension > 1)
    non_simple_socle = sum(1 for m in inds if m.socle().dimension > 1)
    return {
        "algebra": name,
        "vertices": len(vertices),
        "loewy": loewy,
        "ind": len(inds),
        "non_simple_top": non_simple_top,
        "non_simple_socle": non_simple_socle,
        "R_Q": rq,
        "R_S": rs,
        "op_holds": rq == rs,
        "naive_Q": naive_q,
        "naive_S": naive_s,
        "naive_op_holds": naive_q == naive_s,
        "naive_Q_equals_R_Q": naive_q == rq,
        "naive_S_equals_R_S": naive_s == rs,
        # the mechanism: each side collapses exactly when its local hypothesis
        # holds, and those two hypotheses swap under `op`
        "collapse_Q_matches_simple_tops": (naive_q == rq) == (non_simple_top == 0),
        "collapse_S_matches_simple_socles": (naive_s == rs) == (non_simple_socle == 0),
    }


# --------------------------------------------------------------------- census

def connected(vertices, chosen) -> bool:
    if len(vertices) == 1:
        return True
    adjacency = {v: set() for v in vertices}
    for a, b in chosen:
        adjacency[a].add(b)
        adjacency[b].add(a)
    seen, stack = {vertices[0]}, [vertices[0]]
    while stack:
        v = stack.pop()
        for w in adjacency[v] - seen:
            seen.add(w)
            stack.append(w)
    return len(seen) == len(vertices)


def census(max_vertices, loewys):
    seen = set()
    for n in range(2, max_vertices + 1):
        vertices = [f"v{i}" for i in range(n)]
        index = {v: i for i, v in enumerate(vertices)}
        pairs = [(a, b) for a in vertices for b in vertices if a != b]
        for size in range(n - 1, min(len(pairs), n + 1) + 1):
            for chosen in itertools.combinations(pairs, size):
                if not connected(vertices, chosen):
                    continue
                key = min(tuple(sorted((perm[index[a]], perm[index[b]])
                                       for a, b in chosen))
                          for perm in itertools.permutations(range(n)))
                if (n, key) in seen:
                    continue
                seen.add((n, key))
                arrows = [(a, b, f"a{k}") for k, (a, b) in enumerate(chosen)]
                for loewy in loewys:
                    yield (f"Q{sorted(chosen)} rad^{loewy}", vertices, arrows,
                           loewy)


def named_cases():
    return [
        ("A3 peak", ["v1", "v2", "v3"],
         [("v1", "v2", "a"), ("v3", "v2", "b")], 2),
        ("A3 linear hereditary", ["v1", "v2", "v3"],
         [("v1", "v2", "a"), ("v2", "v3", "b")], 3),
        ("A4 zigzag", ["v0", "v1", "v2", "v3"],
         [("v0", "v1", "a"), ("v2", "v1", "b"), ("v2", "v3", "c")], 2),
        ("D4 subspace", ["c", "x", "y", "z"],
         [("x", "c", "a"), ("y", "c", "b"), ("z", "c", "d")], 2),
        ("commuting square rad2", ["v0", "v1", "v2", "v3"],
         [("v0", "v1", "a"), ("v0", "v2", "b"), ("v1", "v3", "c"),
          ("v2", "v3", "d")], 2),
        ("2-cycle + pendant in rad2", ["v0", "v1", "p"],
         [("v0", "v1", "a"), ("v1", "v0", "b"), ("p", "v0", "c")], 2),
        ("3-cycle + pendant in rad2", ["v0", "v1", "v2", "p"],
         [("v0", "v1", "a"), ("v1", "v2", "b"), ("v2", "v0", "c"),
          ("p", "v0", "d")], 2),
        ("Lambda(3,2)", ["v0", "v1", "v2"],
         [("v0", "v1", "a"), ("v1", "v2", "b"), ("v2", "v0", "c")], 2),
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--p", type=int, default=3)
    parser.add_argument("--max-ind", type=int, default=16)
    parser.add_argument("--max-vertices", type=int, default=3)
    parser.add_argument(
        "--out", default="data/op-invariance/single_generation_op_probe.json")
    args = parser.parse_args()

    started = time.time()
    records, seen = [], set()
    cases = list(named_cases()) + list(census(args.max_vertices, (2, 3)))
    for name, vertices, arrows, loewy in cases:
        for tag, (vs, ars) in (("", (vertices, arrows)),
                               (" ^op", opposite(vertices, arrows))):
            if (name + tag) in seen:
                continue
            seen.add(name + tag)
            record = evaluate(name + tag, vs, ars, loewy, args.p, args.max_ind)
            print(json.dumps(record), flush=True)
            records.append(record)

    live = [r for r in records if "skip" not in r]
    failures = [r for r in live if not r["naive_op_holds"]]
    payload = {
        "script": "experiments/op-invariance/single_generation_op_probe.py",
        "claim": "op-invariance:136",
        "engine": ("Rust QPA port via subcat.qpa_lattice (AR-quiver knitting) "
                   "and subcat.qpa_horn (+ lib/rust/op_profile "
                   "delete-layer-par); naive profiles use the same profiler on "
                   "singleton-premise rules"),
        "field": f"GF({args.p})",
        "algebras": len(live),
        "skipped": len(records) - len(live),
        "op_holds_everywhere": all(r["op_holds"] for r in live),
        "naive_op_holds_everywhere": all(r["naive_op_holds"] for r in live),
        "naive_op_failures": len(failures),
        "naive_op_failure_names": [r["algebra"] for r in failures],
        "collapse_mechanism_confirmed": all(
            r["collapse_Q_matches_simple_tops"]
            and r["collapse_S_matches_simple_socles"] for r in live),
        "seconds": round(time.time() - started, 2),
        "results": records,
    }
    out = REPO / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({k: v for k, v in payload.items()
                      if k not in ("results", "naive_op_failure_names")},
                     indent=2))


if __name__ == "__main__":
    main()
