#!/usr/bin/env python3
"""Targeted third-partner probe on v2-transport via the tau/syzygy orbit.

Instead of blanket enumeration (dim <= 10 running elsewhere), walk the
AR/syzygy orbit of the certified pair member M1 = (2,0): apply d_tr,
tr_d, first_syzygy repeatedly, decompose, certify every new
indecomposable, and test mutual orthogonality among all certified
modules found.  Orbit candidates can exceed dim 10 — this is the cheap
way past the blanket cap.
"""

import argparse
import itertools
import sys
import time
from pathlib import Path

import qpa

sys.path.insert(0, "<local-path>")

from lib.boundedness_qpa import (  # noqa: E402
    indecomposable_summands,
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
    parser.add_argument("--depth", type=int, default=3)
    parser.add_argument("--dim-cap", type=int, default=24)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--seed-dv", type=str, default="2,0")
    parser.add_argument("--seed-enum-cap", type=int, default=2)
    args = parser.parse_args()
    seed_dv = [int(x) for x in args.seed_dv.split(",")]

    started = time.perf_counter()
    quotient = build_v2_transport()
    QA = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    small = QA.all_indec_modules_of_length_at_most(args.seed_enum_cap)
    print(f"enumerated {len(small)} indecs of dim <= {args.seed_enum_cap} "
          f"[{round(time.perf_counter() - started, 1)}s]", flush=True)
    seeds = [m for m in small
             if list(m.dimension_vector) == seed_dv
             and not m.is_projective and not m.is_injective
             and m.ext1(m).dimension == 0]
    print(f"rigid non-proj-inj seeds with dv {seed_dv}: {len(seeds)} "
          f"[{round(time.perf_counter() - started, 1)}s]", flush=True)
    if not seeds:
        print("no seed found; abort", flush=True)
        return 1

    def ops(m):
        out = []
        for name in ("d_tr", "tr_d", "first_syzygy"):
            try:
                out.append((name, getattr(m, name)()))
            except Exception as exc:
                print(f"   op {name} failed on dv "
                      f"{list(m.dimension_vector)}: {exc}", flush=True)
        try:
            out.append(("cosyzygy", m.injective_envelope().cokernel()))
        except Exception as exc:
            print(f"   op cosyzygy failed on dv "
                  f"{list(m.dimension_vector)}: {exc}", flush=True)
        return out

    seen = list(seeds)
    frontier = list(seeds)
    for m in seeds:
        print(f"seed dv {list(m.dimension_vector)}", flush=True)
    for depth in range(1, args.depth + 1):
        next_frontier = []
        for m in frontier:
            for name, image in ops(m):
                if image.dimension == 0 or image.dimension > 4 * args.dim_cap:
                    continue
                for s in indecomposable_summands(image):
                    if s.dimension == 0 or s.dimension > args.dim_cap:
                        continue
                    if any(s.isomorphic_to(t) for t in seen):
                        continue
                    seen.append(s)
                    next_frontier.append(s)
                    print(f" depth {depth} {name}: new indec dv "
                          f"{list(s.dimension_vector)} dim {s.dimension} "
                          f"proj {s.is_projective} inj {s.is_injective} "
                          f"[{round(time.perf_counter() - started, 1)}s]",
                          flush=True)
        frontier = next_frontier
        if not frontier:
            break

    certified = []
    for m in seen:
        if m.is_projective or m.is_injective:
            continue
        if m.ext1(m).dimension:
            continue
        closure = self_orthogonal_closure(m, args.type_bound,
                                          args.closure_cap)
        if closure.status != "certified":
            print(f" rigid but uncertified dv {list(m.dimension_vector)} "
                  f"({closure.status})", flush=True)
            continue
        res = residue_degree(m)
        certified.append((m, closure, res))
        print(f"certified dv {list(m.dimension_vector)} dim {m.dimension} "
              f"residue {res} "
              f"[{round(time.perf_counter() - started, 1)}s]", flush=True)

    print(f"{len(certified)} certified in orbit; testing orthogonality",
          flush=True)
    edges = set()
    for i, j in itertools.combinations(range(len(certified)), 2):
        ma, ca, _ = certified[i]
        mb, cb, _ = certified[j]
        if mutually_orthogonal(ma, ca, mb, cb):
            edges.add((i, j))
            print(f"EDGE {list(ma.dimension_vector)} <-> "
                  f"{list(mb.dimension_vector)}", flush=True)
    for i, j in edges:
        for k in range(len(certified)):
            if k in (i, j):
                continue
            if (tuple(sorted((i, k))) in edges
                    and tuple(sorted((j, k))) in edges):
                dvs = [list(certified[t][0].dimension_vector)
                       for t in (i, j, k)]
                print(f"*** WITNESS TRIPLE {dvs} — BOUNDEDNESS "
                      f"COUNTEREXAMPLE ON v2-transport ***", flush=True)
    print(f"done [{round(time.perf_counter() - started, 1)}s]", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
