#!/usr/bin/env python3
"""Third-partner hunt on v2-transport: complete the 3-clique to a witness.

The nonmonomial sweep (nonmonomial-two-vertex-d8.json) found on
v2-transport — quiver `a: v1 -> v1`, `c: v1 -> v2`, `d: v2 -> v1`,
relations `aa`, `dcdc`, binomial `dc - dac`, dim 20, rank 2, no
projective-injective — the campaign's FIRST certified mutually
orthogonal pair of non-projective non-injective self-orthogonal
modules: dv (2,0) and (6,2).  A third certified module mutually
orthogonal to both is a boundedness witness (|U| = 3 > 2 = |A|).

This hunt enumerates indecomposables up to --module-dim, certifies
self-orthogonality by syzygy closure, records End-residues, and tests
every certified module against the pair (and all certified modules
pairwise, in case a different triple closes first).  Streams every
certified find immediately.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from pathlib import Path

import qpa

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    mutually_orthogonal,
    self_orthogonal_closure,
)


def build_v2_transport():
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(
        ["v1", "v2"],
        [("v1", "v1", "a"), ("v1", "v2", "c"), ("v2", "v1", "d")],
    )
    parent = qpa.PathAlgebra(field, quiver)
    g = {n: parent.generator(n) for n in "acd"}

    def word(w):
        el = g[w[0]]
        for ch in w[1:]:
            el = el * g[ch]
        return el

    rels = [word("aa"), word("dcdc"), word("dc") - word("dac")]
    return parent.quotient(rels)


def residue_degree(module):
    endo = module.endomorphism_algebra()
    return endo.dimension - len(endo.radical_basis_matrices)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--module-dim", type=int, default=10)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    started = time.perf_counter()
    quotient = build_v2_transport()
    dim = int(quotient.dimension())
    print(f"v2-transport dim {dim}", flush=True)
    QA = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    mods = QA.all_indec_modules_of_length_at_most(args.module_dim)
    print(f"{len(mods)} indecomposables of dim <= {args.module_dim} "
          f"[{round(time.perf_counter() - started, 1)}s]", flush=True)

    certified = []
    for m in mods:
        if m.is_projective or m.is_injective:
            continue
        if m.ext1(m).dimension:
            continue
        closure = self_orthogonal_closure(m, args.type_bound,
                                          args.closure_cap)
        if closure.status != "certified":
            continue
        res = residue_degree(m)
        certified.append((m, closure, res))
        print(f"certified dv {list(m.dimension_vector)} dim {m.dimension} "
              f"residue {res} "
              f"[{round(time.perf_counter() - started, 1)}s]", flush=True)

    print(f"{len(certified)} certified total; testing orthogonality",
          flush=True)
    edges = []
    for i, j in itertools.combinations(range(len(certified)), 2):
        ma, ca, _ = certified[i]
        mb, cb, _ = certified[j]
        if ma.isomorphic_to(mb):
            continue
        if mutually_orthogonal(ma, ca, mb, cb):
            edges.append((i, j))
            print(f"EDGE {list(ma.dimension_vector)} <-> "
                  f"{list(mb.dimension_vector)}", flush=True)
    triples = []
    for i, j in edges:
        for k in range(len(certified)):
            if k in (i, j):
                continue
            if (min(i, k), max(i, k)) in [tuple(sorted(e)) for e in edges] \
                    and (min(j, k), max(j, k)) in [
                        tuple(sorted(e)) for e in edges]:
                dvs = [list(certified[t][0].dimension_vector)
                       for t in (i, j, k)]
                if sorted(map(tuple, dvs)) not in [
                        sorted(map(tuple, t)) for t in triples]:
                    triples.append(dvs)
                    print(f"*** WITNESS TRIPLE {dvs} — BOUNDEDNESS "
                          f"COUNTEREXAMPLE ON v2-transport ***", flush=True)
    result = {
        "engine": "qpa-rust Python binding", "prime": 2,
        "module_side": "right", "host": "v2-transport",
        "dimension": dim, "module_dim_cap": args.module_dim,
        "modules": len(mods),
        "certified": [
            {"dv": list(m.dimension_vector), "residue": r}
            for m, _, r in certified],
        "edges": [[list(certified[i][0].dimension_vector),
                   list(certified[j][0].dimension_vector)]
                  for i, j in edges],
        "witness_triples": triples,
        "seconds": round(time.perf_counter() - started, 2),
    }
    if args.output:
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
