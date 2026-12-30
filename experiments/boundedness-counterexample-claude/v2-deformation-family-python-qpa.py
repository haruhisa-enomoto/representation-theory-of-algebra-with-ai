#!/usr/bin/env python3
"""Binomial deformation family around v2-transport.

v2-transport (relations aa, dcdc, dc - dac) carries the campaign's
first certified mutually orthogonal pair.  It sits inside the exact
finite family {aa - w1, dcdc, dc - w2} with w1 a v1-cycle of length
<= 4 (0, cd, acd, cda, acda) and w2 the length-3 v2-cycle (0, dac):
10 combos, of which (0,0) and (acda,0) are infinite-dimensional and
(0,dac) is v2-transport itself.  This sweep runs the remaining 7
finite hosts: enumerate indecomposables up to --module-dim, certify
self-orthogonality by syzygy closure, test all certified pairs, and
report any 3-clique (a boundedness witness, |U| = 3 > 2 = |A|).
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

W1_WORDS = ["cd", "acd", "cda", "acda"]
W2_WORDS = ["0", "dac"]


def build_host(w1: str, w2: str):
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

    r1 = word("aa") if w1 == "0" else word("aa") - word(w1)
    r3 = word("dc") if w2 == "0" else word("dc") - word(w2)
    return parent.quotient([r1, word("dcdc"), r3])


def residue_degree(module):
    endo = module.endomorphism_algebra()
    return endo.dimension - len(endo.radical_basis_matrices)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--module-dim", type=int, default=6)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--hosts", type=str, default=None,
                        help="comma list of w1:w2 tags to restrict to")
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    # exact family minus infinite-dim (0,0), (acda,0) and v2-transport
    combos = [(w1, w2) for w1 in W1_WORDS for w2 in W2_WORDS
              if (w1, w2) != ("acda", "0")]
    if args.hosts:
        keep = set(args.hosts.split(","))
        combos = [(w1, w2) for w1, w2 in combos if f"{w1}:{w2}" in keep]

    started = time.perf_counter()
    records = []
    for w1, w2 in combos:
        tag = f"{w1}:{w2}"
        host_started = time.perf_counter()
        quotient = build_host(w1, w2)
        dim = int(quotient.dimension())
        QA = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
        mods = QA.all_indec_modules_of_length_at_most(args.module_dim)
        certified = []
        rigid = 0
        for m in mods:
            if m.is_projective or m.is_injective:
                continue
            if m.ext1(m).dimension:
                continue
            rigid += 1
            closure = self_orthogonal_closure(m, args.type_bound,
                                              args.closure_cap)
            if closure.status != "certified":
                continue
            res = residue_degree(m)
            certified.append((m, closure, res))
            print(f"{tag}: certified dv {list(m.dimension_vector)} "
                  f"residue {res}", flush=True)
        edges = []
        for i, j in itertools.combinations(range(len(certified)), 2):
            ma, ca, _ = certified[i]
            mb, cb, _ = certified[j]
            if ma.isomorphic_to(mb):
                continue
            if mutually_orthogonal(ma, ca, mb, cb):
                edges.append((i, j))
                print(f"{tag}: EDGE {list(ma.dimension_vector)} <-> "
                      f"{list(mb.dimension_vector)}", flush=True)
        triples = []
        edge_set = {tuple(sorted(e)) for e in edges}
        for i, j in edges:
            for k in range(len(certified)):
                if k in (i, j):
                    continue
                if (tuple(sorted((i, k))) in edge_set
                        and tuple(sorted((j, k))) in edge_set):
                    dvs = sorted(tuple(certified[t][0].dimension_vector)
                                 for t in (i, j, k))
                    if dvs not in triples:
                        triples.append(dvs)
                        print(f"*** WITNESS TRIPLE {dvs} on {tag} — "
                              f"BOUNDEDNESS COUNTEREXAMPLE ***", flush=True)
        records.append({
            "host": tag, "dimension": dim, "modules": len(mods),
            "rigid_nonprojinj": rigid,
            "certified": [{"dv": list(m.dimension_vector), "residue": r}
                          for m, _, r in certified],
            "edges": [[list(certified[i][0].dimension_vector),
                       list(certified[j][0].dimension_vector)]
                      for i, j in edges],
            "witness_triples": [[list(d) for d in t] for t in triples],
            "seconds": round(time.perf_counter() - host_started, 2),
        })
        print(f"{tag}: dim {dim} modules {len(mods)} rigid {rigid} "
              f"certified {len(certified)} edges {len(edges)} "
              f"triples {len(triples)} "
              f"[{round(time.perf_counter() - host_started, 1)}s]",
              flush=True)
    result = {
        "engine": "qpa-rust Python binding", "prime": 2,
        "module_side": "right",
        "family": "{aa-w1, dcdc, dc-w2}; w1 in {0,cd,acd,cda,acda}, "
                  "w2 in {0,dac}; (0,0),(acda,0) infinite-dim; "
                  "(0,dac) = v2-transport covered elsewhere",
        "module_dim_cap": args.module_dim,
        "results": records,
        "seconds": round(time.perf_counter() - started, 2),
    }
    if args.output:
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
