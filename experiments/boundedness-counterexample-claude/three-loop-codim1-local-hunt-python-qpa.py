#!/usr/bin/env python3
"""Codim-1 three-loop local hosts: certified self-orthogonal hunt.

Stratum A of the 3-loop canonical family: Λ_β = GF(2)<x,y,z> / I_β
where the degree-2 part collapses to a 1-dimensional socle through a
nonzero bilinear form β on GF(2)^3 (g_i·g_j = β_ij · s) and rad³ = 0.
Layers (1,3,1), dim 5, local.  Change of generators acts on β by
congruence, so the canonical case list is EXACTLY the congruence
orbits of nonzero 3x3 GF(2) matrices: 11 orbits (sizes
7+42+7+21+14+84+168+28+42+42+56 = 511, verified by full orbit
enumeration).

Protections observed per host:
- β symmetric ⟺ Λ_β commutative — an m³ = 0 commutative local ring,
  protected (Huneke-Şega-Vraciu style; still scanned as a cheap
  cross-check, any certified non-free module there is a bug signal).
- Self-injective hosts are claim-11 territory (ARC/TC2), skipped by
  the engine check (expected exactly at rank 3, where the socle is
  simple).

Over a local host |A| = 1, so TWO mutually orthogonal certified
self-orthogonal non-projective modules refute BC directly; ONE
certified module with exotic End-residue suffices via claim 6.

Per surviving host: enumerate indecomposables to the cap; for each
non-projective non-injective Ext¹-rigid module run the syzygy-closure
certifier; record End-residue degrees of certified modules; test all
certified pairs for mutual orthogonality.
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

GENS = "xyz"


def canonical_forms():
    """Congruence-orbit reps of nonzero 3x3 GF(2) forms, with sizes."""

    def det(M):
        a, b, c = M
        return (a[0] & (b[1] & c[2] ^ b[2] & c[1])) ^ \
               (a[1] & (b[0] & c[2] ^ b[2] & c[0])) ^ \
               (a[2] & (b[0] & c[1] ^ b[1] & c[0]))

    GL = []
    for bits in itertools.product((0, 1), repeat=9):
        M = [list(bits[0:3]), list(bits[3:6]), list(bits[6:9])]
        if det(M):
            GL.append(M)

    def congr(g, B):
        return tuple(tuple(
            sum(g[k][i] & B[k][l] & g[l][j]
                for k in range(3) for l in range(3)) & 1
            for j in range(3)) for i in range(3))

    seen = set()
    orbits = []
    for bits in itertools.product((0, 1), repeat=9):
        B = (tuple(bits[0:3]), tuple(bits[3:6]), tuple(bits[6:9]))
        if not any(any(r) for r in B) or B in seen:
            continue
        orb = {congr(g, B) for g in GL}
        seen |= orb
        orbits.append((min(orb), len(orb)))
    assert sum(sz for _, sz in orbits) == 511
    return sorted(orbits)


def form_rank(B):
    rows = [list(r) for r in B]
    r = 0
    for c in range(3):
        p = next((i for i in range(r, 3) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(3):
            if i != r and rows[i][c]:
                rows[i] = [a ^ b for a, b in zip(rows[i], rows[r])]
        r += 1
    return r


def build_host(B):
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(["v"], [("v", "v", g) for g in GENS])
    parent = qpa.PathAlgebra(field, quiver)
    gen = {g: parent.generator(g) for g in GENS}
    ones = [(i, j) for i in range(3) for j in range(3) if B[i][j]]
    i0, j0 = ones[0]
    socle = gen[GENS[i0]] * gen[GENS[j0]]
    rels = []
    for i in range(3):
        for j in range(3):
            if not B[i][j]:
                rels.append(gen[GENS[i]] * gen[GENS[j]])
            elif (i, j) != (i0, j0):
                rels.append(gen[GENS[i]] * gen[GENS[j]] - socle)
    for w in itertools.product(GENS, repeat=3):
        m = gen[w[0]] * gen[w[1]] * gen[w[2]]
        rels.append(m)
    return field, parent.quotient(rels)


def residue_degree(module):
    endo = module.endomorphism_algebra()
    total = int(endo.dimension())
    rad = endo.radical_dimension()
    return total - int(rad)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--module-dim", type=int, default=4)
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    started = time.perf_counter()

    def stamp():
        return f"[{round(time.perf_counter() - started, 1)}s]"

    results = []
    for index, (B, orbit_size) in enumerate(canonical_forms()):
        label = "".join(str(e) for row in B for e in row)
        sym = all(B[i][j] == B[j][i] for i in range(3) for j in range(3))
        rk = form_rank(B)
        field, alg = build_host(B)
        dim = int(alg.dimension())
        tag = (f"#{index} beta={label} rank {rk} "
               f"{'sym/commutative' if sym else 'nonsym'} "
               f"orbit {orbit_size} dim {dim}")
        projs = alg.indecomposable_projectives()
        if all(p.is_injective for p in projs):
            print(f"{tag}: self-injective, protected (claim 11) "
                  f"{stamp()}", flush=True)
            results.append({"beta": label, "rank": rk, "symmetric": sym,
                            "orbit_size": orbit_size, "dimension": dim,
                            "status": "self-injective, protected"})
            continue
        QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
        mods = QA.all_indec_modules_of_length_at_most(args.module_dim)
        print(f"{tag}: {len(mods)} indecs <= {args.module_dim} {stamp()}",
              flush=True)
        rigid = 0
        certified = []
        cert_meta = []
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
            deg = residue_degree(m)
            certified.append((m, closure))
            cert_meta.append({"dim": int(m.dimension),
                              "residue_degree": deg,
                              "closure_size": len(closure.modules)})
            print(f"{tag}: CERTIFIED dim {m.dimension} residue-deg "
                  f"{deg}{' EXOTIC' if deg > 1 else ''} {stamp()}",
                  flush=True)
            if deg > 1:
                print(f"*** EXOTIC certified module on {label} — claim 6 "
                      f"tensor square is a BOUNDEDNESS COUNTEREXAMPLE "
                      f"***", flush=True)
        edges = []
        for (m1, c1), (m2, c2) in itertools.combinations(certified, 2):
            if m1.isomorphic_to(m2):
                continue
            if mutually_orthogonal(m1, c1, m2, c2):
                edges.append((int(m1.dimension), int(m2.dimension)))
                print(f"*** PAIR EDGE on {label}: dims {m1.dimension}, "
                      f"{m2.dimension} — |U| = 2 > 1 = |A| BOUNDEDNESS "
                      f"COUNTEREXAMPLE ***", flush=True)
        print(f"{tag}: {rigid} rigid non-proj-inj, {len(certified)} "
              f"certified, {len(edges)} pair edges {stamp()}", flush=True)
        results.append({"beta": label, "rank": rk, "symmetric": sym,
                        "orbit_size": orbit_size, "dimension": dim,
                        "status": "scanned",
                        "indecs": len(mods), "rigid_nonprojinj": rigid,
                        "certified": cert_meta,
                        "pair_edges": edges})
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps({
            "scan": "3-loop codim-1 local family (11 congruence "
                    "orbits), certified self-orthogonal hunt",
            "engine": "qpa python (rust port), GF(2)",
            "module_dim": args.module_dim,
            "results": results,
            "seconds": round(time.perf_counter() - started, 1),
        }, indent=1))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
