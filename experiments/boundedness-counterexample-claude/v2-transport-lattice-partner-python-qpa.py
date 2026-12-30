#!/usr/bin/env python3
"""Targeted third-partner probe on v2-transport via submodule lattices.

The certified pair M1 = dv (2,0), M2 = dv (6,2) is extension-isolated
(all four Ext^1 groups vanish) and both tau/syzygy orbits are
certification-dead to depth 4, so a third partner cannot arise from
extensions or the orbit.  The blanket dim <= 10 enumeration exceeded
budget.  This probe is the targeted remainder: enumerate the FULL
submodule lattices of M1, M2, and their syzygy/cosyzygy shifts of
dimension <= --lattice-cap, collect submodules, quotients, and their
indecomposable summands, certify each new candidate, and test mutual
orthogonality against BOTH pair members.  A candidate orthogonal to
both is a witness triple: |U| = 3 > 2 = |A| on v2-transport.
"""

import argparse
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
    parser.add_argument("--seed-enum-cap", type=int, default=8)
    parser.add_argument("--lattice-cap", type=int, default=10,
                        help="max dim of a module whose full submodule "
                             "lattice is enumerated")
    parser.add_argument("--cand-cap", type=int, default=16,
                        help="max dim of a candidate partner")
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--type-bound", type=int, default=80)
    args = parser.parse_args()

    started = time.perf_counter()

    def stamp():
        return f"[{round(time.perf_counter() - started, 1)}s]"

    quotient = build_v2_transport()
    QA = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    small = QA.all_indec_modules_of_length_at_most(args.seed_enum_cap)
    print(f"enumerated {len(small)} indecs of dim <= "
          f"{args.seed_enum_cap} {stamp()}", flush=True)

    def pick(dv):
        for m in small:
            if (list(m.dimension_vector) == dv and not m.is_projective
                    and not m.is_injective
                    and m.ext1(m).dimension == 0):
                return m
        return None

    M1, M2 = pick([2, 0]), pick([6, 2])
    if M1 is None or M2 is None:
        print("seed missing; abort", flush=True)
        return 1
    C1 = self_orthogonal_closure(M1, args.type_bound, args.closure_cap)
    C2 = self_orthogonal_closure(M2, args.type_bound, args.closure_cap)
    print(f"seeds certified: M1 {C1.status}, M2 {C2.status} {stamp()}",
          flush=True)
    if C1.status != "certified" or C2.status != "certified":
        return 1
    if not mutually_orthogonal(M1, C1, M2, C2):
        print("pair edge FAILED recheck; abort", flush=True)
        return 1
    print(f"pair edge reconfirmed {stamp()}", flush=True)

    hosts = [("M1", M1), ("M2", M2)]
    for name, m in (("M1", M1), ("M2", M2)):
        for op in ("first_syzygy",):
            try:
                hosts.append((f"O({name})", getattr(m, op)()))
            except Exception:
                pass
        try:
            hosts.append((f"O-({name})",
                          m.injective_envelope().cokernel()))
        except Exception:
            pass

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
                if s.isomorphic_to(M1) or s.isomorphic_to(M2):
                    continue
                if any(s.isomorphic_to(t) for t in candidates):
                    continue
                candidates.append(s)

    print(f"{len(candidates)} distinct candidate indecs {stamp()}",
          flush=True)

    rigid = [m for m in candidates if m.ext1(m).dimension == 0]
    print(f"{len(rigid)} rigid candidates {stamp()}", flush=True)
    for m in rigid:
        closure = self_orthogonal_closure(m, args.type_bound,
                                          args.closure_cap)
        if closure.status != "certified":
            print(f" rigid uncertified dv {list(m.dimension_vector)} "
                  f"({closure.status}) {stamp()}", flush=True)
            continue
        res = residue_degree(m)
        e1 = mutually_orthogonal(m, closure, M1, C1)
        e2 = mutually_orthogonal(m, closure, M2, C2)
        print(f"certified dv {list(m.dimension_vector)} dim "
              f"{m.dimension} residue {res} edgeM1 {e1} edgeM2 {e2} "
              f"{stamp()}", flush=True)
        if e1 and e2:
            print(f"*** WITNESS TRIPLE dv {list(m.dimension_vector)} + "
                  f"(2,0) + (6,2) — |U|=3 > 2=|A| BOUNDEDNESS "
                  f"COUNTEREXAMPLE ON v2-transport ***", flush=True)
    print(f"done {stamp()}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
