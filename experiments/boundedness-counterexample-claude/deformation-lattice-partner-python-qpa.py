#!/usr/bin/env python3
"""Lattice-partner probe on binomial deformation hosts.

The deformation family {aa-w1, dcdc, dc-w2} hosts carry certified
letters with fully DIRECTED Ext walls (one-way all-degree vanishing,
reverse Ext^1 always nonzero at the measured dims).  This probe hunts
wall crossings the enumeration sweeps miss: for each certified letter,
enumerate the FULL submodule lattice of the letter and of its
syzygy/cosyzygy shifts (dim <= --lattice-cap), collect submodules,
quotients, and indecomposable summands, certify every new candidate,
add it to the letter pool, and test mutual orthogonality across the
ENLARGED pool.  Any triangle is a witness: |U| = 3 > 2 = |A|.
"""

import argparse
import importlib.util
import itertools
import sys
import time
from pathlib import Path

import qpa

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    indecomposable_summands,
    mutually_orthogonal,
    self_orthogonal_closure,
)

_spec = importlib.util.spec_from_file_location(
    "deformation_family",
    Path(__file__).with_name("v2-deformation-family-python-qpa.py"))
_family = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_family)
build_host = _family.build_host


def residue_degree(module):
    endo = module.endomorphism_algebra()
    return endo.dimension - len(endo.radical_basis_matrices)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", type=str, required=True,
                        help="w1:w2 tag, e.g. acd:0")
    parser.add_argument("--seed-dim", type=int, default=6,
                        help="enumeration cap for the seed letter pool")
    parser.add_argument("--lattice-cap", type=int, default=10)
    parser.add_argument("--cand-cap", type=int, default=16)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--type-bound", type=int, default=80)
    args = parser.parse_args()
    w1, w2 = args.host.split(":")

    started = time.perf_counter()

    def stamp():
        return f"[{round(time.perf_counter() - started, 1)}s]"

    quotient = build_host(w1, w2)
    QA = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    mods = QA.all_indec_modules_of_length_at_most(args.seed_dim)
    print(f"{args.host}: {len(mods)} indecs of dim <= {args.seed_dim} "
          f"{stamp()}", flush=True)

    pool = []
    for m in mods:
        if m.is_projective or m.is_injective:
            continue
        if m.ext1(m).dimension:
            continue
        closure = self_orthogonal_closure(m, args.type_bound,
                                          args.closure_cap)
        if closure.status != "certified":
            continue
        pool.append((m, closure))
    print(f"{len(pool)} certified seed letters {stamp()}", flush=True)
    if not pool:
        print("no seeds; abort", flush=True)
        return 1

    hosts = []
    for idx, (m, _) in enumerate(pool):
        hosts.append((f"L{idx}", m))
        try:
            hosts.append((f"O(L{idx})", m.first_syzygy()))
        except Exception:
            pass
        try:
            hosts.append((f"O-(L{idx})",
                          m.injective_envelope().cokernel()))
        except Exception:
            pass

    known = [m for m, _ in pool]
    candidates = []
    for name, h in hosts:
        if h.dimension == 0 or h.dimension > 4 * args.lattice_cap:
            print(f"lattice host {name} dim {h.dimension}: skipped",
                  flush=True)
            continue
        pieces = [h]
        if h.dimension <= args.lattice_cap:
            try:
                incs = h.all_submodules().flattened
            except Exception as exc:
                print(f"lattice host {name}: all_submodules failed "
                      f"({exc})", flush=True)
                incs = []
            for inc in incs:
                sub = inc.source
                if 0 < sub.dimension < h.dimension:
                    pieces.append(sub)
                    try:
                        pieces.append(inc.cokernel())
                    except Exception:
                        pass
            print(f"lattice host {name} dim {h.dimension}: "
                  f"{len(pieces) - 1} proper pieces {stamp()}",
                  flush=True)
        else:
            print(f"lattice host {name} dim {h.dimension} > cap: "
                  f"summands only {stamp()}", flush=True)
        for piece in pieces:
            for s in indecomposable_summands(piece):
                if not 0 < s.dimension <= args.cand_cap:
                    continue
                if s.is_projective or s.is_injective:
                    continue
                if any(s.isomorphic_to(t) for t in known):
                    continue
                if any(s.isomorphic_to(t) for t in candidates):
                    continue
                candidates.append(s)

    print(f"{len(candidates)} new candidate indecs {stamp()}",
          flush=True)
    for m in candidates:
        if m.ext1(m).dimension:
            continue
        closure = self_orthogonal_closure(m, args.type_bound,
                                          args.closure_cap)
        if closure.status != "certified":
            print(f" rigid uncertified dv {list(m.dimension_vector)} "
                  f"({closure.status}) {stamp()}", flush=True)
            continue
        pool.append((m, closure))
        print(f"NEW certified dv {list(m.dimension_vector)} dim "
              f"{m.dimension} residue {residue_degree(m)} {stamp()}",
              flush=True)

    print(f"pool now {len(pool)}; testing all pairs {stamp()}",
          flush=True)
    edges = set()
    for i, j in itertools.combinations(range(len(pool)), 2):
        ma, ca = pool[i]
        mb, cb = pool[j]
        if mutually_orthogonal(ma, ca, mb, cb):
            edges.add((i, j))
            print(f"EDGE {list(ma.dimension_vector)} <-> "
                  f"{list(mb.dimension_vector)} {stamp()}", flush=True)
    for i, j in sorted(edges):
        for k in range(len(pool)):
            if k in (i, j):
                continue
            if (tuple(sorted((i, k))) in edges
                    and tuple(sorted((j, k))) in edges):
                dvs = [list(pool[t][0].dimension_vector)
                       for t in (i, j, k)]
                print(f"*** WITNESS TRIPLE {dvs} — |U|=3 > 2=|A| "
                      f"BOUNDEDNESS COUNTEREXAMPLE ON deformation "
                      f"host {args.host} ***", flush=True)
    print(f"done {stamp()}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
