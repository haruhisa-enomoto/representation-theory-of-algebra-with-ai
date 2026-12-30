#!/usr/bin/env python3
"""Double-transport family: loops at both vertices, both cycles transported.

v2-transport's certified mutually orthogonal pair arises from ONE
transport relation (dc = dac) conjugating the v2-cycle by the v1-loop.
This family symmetrizes the mechanism: quiver v1 --c--> v2, v2 --d-->
v1, loop a at v1, loop b at v2; base relations {aa, bb, dcdc, cdcd};
transports T1: cd - cbd (v1-cycle conjugated by b) and T2: dc - dac
(v2-cycle conjugated by a), toggled independently.  Hosts tagged
t1t2 in {00, 10, 01, 11}.  For each finite host: enumerate indecs to
--module-dim, certify non-proj-inj rigid modules by syzygy closure,
test all pairs for mutual orthogonality, report edges and triples.
A triple is a boundedness witness: |U| = 3 > 2 = |A|.
"""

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

COMBOS = ["00", "10", "01", "11"]


def build_host(tag: str):
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(
        ["v1", "v2"],
        [("v1", "v1", "a"), ("v2", "v2", "b"),
         ("v1", "v2", "c"), ("v2", "v1", "d")],
    )
    parent = qpa.PathAlgebra(field, quiver)
    g = {n: parent.generator(n) for n in "abcd"}

    def word(w):
        el = g[w[0]]
        for ch in w[1:]:
            el = el * g[ch]
        return el

    rels = [word("aa"), word("bb"), word("dcdc"), word("cdcd")]
    if tag[0] == "1":
        rels.append(word("cd") - word("cbd"))
    if tag[1] == "1":
        rels.append(word("dc") - word("dac"))
    return parent.quotient(rels)


def residue_degree(module):
    endo = module.endomorphism_algebra()
    return endo.dimension - len(endo.radical_basis_matrices)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--module-dim", type=int, default=6)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--hosts", type=str, default=None,
                        help="comma-separated t1t2 tags")
    parser.add_argument("--dim-only", action="store_true",
                        help="build hosts and print dimensions only")
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    tags = args.hosts.split(",") if args.hosts else COMBOS
    started = time.perf_counter()

    def stamp():
        return f"[{round(time.perf_counter() - started, 1)}s]"

    results = []
    for tag in tags:
        quotient = build_host(tag)
        raw_dim = quotient.dimension()
        if raw_dim is None:
            print(f"{tag}: host INFINITE-dimensional, skipped "
                  f"{stamp()}", flush=True)
            results.append({"tag": tag, "dim": None})
            continue
        dim = int(raw_dim)
        print(f"{tag}: host dim {dim} {stamp()}", flush=True)
        if args.dim_only:
            results.append({"tag": tag, "dim": dim})
            continue
        QA = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
        mods = QA.all_indec_modules_of_length_at_most(args.module_dim)
        print(f"{tag}: {len(mods)} indecs of dim <= {args.module_dim} "
              f"{stamp()}", flush=True)
        pool = []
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
            pool.append((m, closure))
            print(f"{tag}: certified dv {list(m.dimension_vector)} "
                  f"residue {residue_degree(m)}", flush=True)
        edges = set()
        for i, j in itertools.combinations(range(len(pool)), 2):
            ma, ca = pool[i]
            mb, cb = pool[j]
            if mutually_orthogonal(ma, ca, mb, cb):
                edges.add((i, j))
                print(f"{tag}: EDGE {list(ma.dimension_vector)} <-> "
                      f"{list(mb.dimension_vector)}", flush=True)
        triples = 0
        for i, j in sorted(edges):
            for k in range(len(pool)):
                if k in (i, j):
                    continue
                if (tuple(sorted((i, k))) in edges
                        and tuple(sorted((j, k))) in edges):
                    triples += 1
                    dvs = [list(pool[t][0].dimension_vector)
                           for t in (i, j, k)]
                    print(f"*** WITNESS TRIPLE {dvs} — |U|=3 > 2=|A| "
                          f"BOUNDEDNESS COUNTEREXAMPLE ON "
                          f"double-transport {tag} ***", flush=True)
        line = (f"{tag}: dim {dim} modules {len(mods)} rigid {rigid} "
                f"certified {len(pool)} edges {len(edges)} "
                f"triples {triples} {stamp()}")
        print(line, flush=True)
        results.append({
            "tag": tag, "dim": dim, "modules": len(mods),
            "rigid": rigid, "certified": len(pool),
            "certified_dvs": [list(m.dimension_vector)
                              for m, _ in pool],
            "edges": sorted(edges), "triples": triples,
        })
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps({
            "family": "double-transport {aa, bb, dcdc, cdcd} + "
                      "optional cd-cbd (T1) and dc-dac (T2)",
            "engine": "qpa python (rust port), GF(2)",
            "results": results,
        }, indent=1))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
