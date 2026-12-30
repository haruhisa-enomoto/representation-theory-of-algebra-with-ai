#!/usr/bin/env python3
"""Three-loop local family, general codim: certified self-orthogonal hunt.

Λ_Q = GF(2)<x,y,z> / (ker Q + rad³) where Q: V⊗V → GF(2)^k is a
surjection given by k linearly independent bilinear forms on GF(2)³
(the degree-2 part of Λ_Q is the k-dimensional image = rad², layers
(1,3,k), dim 4+k, local).  Change of generators acts by simultaneous
congruence, so the canonical case list is the GL₃(GF(2))-orbit set of
k-dimensional subspaces of the 9-dim form space:

  k = 1: 11 orbits (codim-1 stratum, closed by the dedicated script)
  k = 2: 322 orbits covering all 43,435 subspaces (verified exact)

The orbit classification is computed on first run and cached to
--classes-cache.  Per host the engine decides self-injectivity
(claim 11 skip); commutative hosts (all forms in the span symmetric —
m³ = 0 commutative local, HSV-protected) are scanned anyway as a
cheap cross-check.

Over these hosts |A| = 1: two mutually orthogonal certified
self-orthogonal non-projective modules refute BC directly; one
certified module with exotic End-residue suffices via claim 6.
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


def _gl3():
    def det(M):
        a, b, c = M
        return (a[0] & (b[1] & c[2] ^ b[2] & c[1])) ^ \
               (a[1] & (b[0] & c[2] ^ b[2] & c[0])) ^ \
               (a[2] & (b[0] & c[1] ^ b[1] & c[0]))
    out = []
    for bits in itertools.product((0, 1), repeat=9):
        M = (bits[0:3], bits[3:6], bits[6:9])
        if det(M):
            out.append(M)
    return out


def _congr_perms():
    """For each g in GL3, the permutation of form-integers 0..511."""
    def congr(g, B):
        return tuple(tuple(
            sum(g[k][i] & B[k][l] & g[l][j]
                for k in range(3) for l in range(3)) & 1
            for j in range(3)) for i in range(3))

    def formint(B):
        v = 0
        for i in range(3):
            for j in range(3):
                v = (v << 1) | B[i][j]
        return v

    def intform(v):
        bits = [(v >> t) & 1 for t in range(8, -1, -1)]
        return (tuple(bits[0:3]), tuple(bits[3:6]), tuple(bits[6:9]))

    perms = []
    for g in _gl3():
        perms.append([formint(congr(g, intform(v))) for v in range(512)])
    return perms


def _rref_spans(k):
    """Every k-dim subspace of GF(2)^9 exactly once, via its unique RREF
    basis; yields the span key (sorted tuple of nonzero span elements)."""
    for pivots in itertools.combinations(range(9), k):
        free = [[c for c in range(9) if c > pivots[i] and c not in pivots]
                for i in range(k)]
        slots = [(i, c) for i in range(k) for c in free[i]]
        for bits in itertools.product((0, 1), repeat=len(slots)):
            rows = [1 << (8 - pivots[i]) for i in range(k)]
            for (i, c), b in zip(slots, bits):
                if b:
                    rows[i] |= 1 << (8 - c)
            vecs = set()
            for coeffs in itertools.product((0, 1), repeat=k):
                v = 0
                for cf, r in zip(coeffs, rows):
                    if cf:
                        v ^= r
                if v:
                    vecs.add(v)
            yield tuple(sorted(vecs))


def _generator_perms():
    """Form-permutations of a generating set of GL3(GF(2)): the six
    elementary transvections I + E_ij (they generate SL3 = GL3)."""
    def congr(g, B):
        return tuple(tuple(
            sum(g[k][i] & B[k][l] & g[l][j]
                for k in range(3) for l in range(3)) & 1
            for j in range(3)) for i in range(3))

    def formint(B):
        v = 0
        for i in range(3):
            for j in range(3):
                v = (v << 1) | B[i][j]
        return v

    perms = []
    for a in range(3):
        for b in range(3):
            if a == b:
                continue
            g = tuple(tuple(1 if r == c or (r, c) == (a, b) else 0
                            for c in range(3)) for r in range(3))
            perms.append([formint(congr(g, intform(v)))
                          for v in range(512)])
    return perms


def subspace_classes(k):
    """Canonical reps (span keys) of k-dim form subspaces up to
    congruence.  RREF enumeration hits every subspace exactly once;
    orbit BFS uses transvection generators only."""
    perms = _generator_perms()
    seen = set()
    reps = []
    total = 0
    for key in _rref_spans(k):
        total += 1
        if key in seen:
            continue
        orb = set()
        stack = [key]
        while stack:
            t = stack.pop()
            if t in orb:
                continue
            orb.add(t)
            for p in perms:
                nk = tuple(sorted(p[v] for v in t))
                if nk not in orb:
                    stack.append(nk)
        seen |= orb
        reps.append((min(orb), len(orb)))
    expected = 1
    num, den = 1, 1
    for i in range(k):
        num *= 2 ** (9 - i) - 1
        den *= 2 ** (k - i) - 1
    expected = num // den
    assert total == expected == len(seen), (total, expected, len(seen))
    return sorted(reps)


def intform(v):
    bits = [(v >> t) & 1 for t in range(8, -1, -1)]
    return (tuple(bits[0:3]), tuple(bits[3:6]), tuple(bits[6:9]))


def kernel_basis_gf2(rows, width):
    """Basis of {v : rows · v = 0} over GF(2); rows are int-bitmask-free
    lists of 0/1 of length width."""
    mat = [list(r) for r in rows]
    n = len(mat)
    pivots = []
    r = 0
    for c in range(width):
        p = next((i for i in range(r, n) if mat[i][c]), None)
        if p is None:
            continue
        mat[r], mat[p] = mat[p], mat[r]
        for i in range(n):
            if i != r and mat[i][c]:
                mat[i] = [a ^ b for a, b in zip(mat[i], mat[r])]
        pivots.append(c)
        r += 1
    free = [c for c in range(width) if c not in pivots]
    basis = []
    for f in free:
        v = [0] * width
        v[f] = 1
        for row, p in zip(mat, pivots):
            if row[f]:
                v[p] = 1
        basis.append(v)
    return basis


def build_host(form_ints):
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(["v"], [("v", "v", g) for g in GENS])
    parent = qpa.PathAlgebra(field, quiver)
    gen = {g: parent.generator(g) for g in GENS}
    forms = [intform(v) for v in form_ints]
    rows = [[B[i][j] for i in range(3) for j in range(3)] for B in forms]
    rels = []
    for vec in kernel_basis_gf2(rows, 9):
        terms = [gen[GENS[i]] * gen[GENS[j]]
                 for i in range(3) for j in range(3) if vec[3 * i + j]]
        rel = terms[0]
        for t in terms[1:]:
            rel = rel + t
        rels.append(rel)
    for w in itertools.product(GENS, repeat=3):
        rels.append(gen[w[0]] * gen[w[1]] * gen[w[2]])
    return field, parent.quotient(rels)


def residue_degree(module):
    endo = module.endomorphism_algebra()
    return int(endo.dimension()) - int(endo.radical_dimension())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--codim", type=int, default=2)
    parser.add_argument("--module-dim", type=int, default=4)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--end", type=int, default=None)
    parser.add_argument("--classes-cache", type=Path, default=None)
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    started = time.perf_counter()

    def stamp():
        return f"[{round(time.perf_counter() - started, 1)}s]"

    if args.classes_cache and args.classes_cache.exists():
        classes = [(tuple(c), s) for c, s in
                   json.loads(args.classes_cache.read_text())]
        print(f"{len(classes)} classes loaded from cache {stamp()}",
              flush=True)
    else:
        classes = subspace_classes(args.codim)
        print(f"{len(classes)} canonical codim-{args.codim} classes "
              f"computed {stamp()}", flush=True)
        if args.classes_cache:
            args.classes_cache.parent.mkdir(parents=True, exist_ok=True)
            args.classes_cache.write_text(json.dumps(
                [[list(c), s] for c, s in classes]))

    end = args.end if args.end is not None else len(classes)
    results = []
    for index in range(args.start, end):
        span, orbit_size = classes[index]
        label = "-".join(f"{v:03x}" for v in sorted(span))
        sym = all(intform(v)[i][j] == intform(v)[j][i]
                  for v in span for i in range(3) for j in range(3))
        # an independent generating subset of the span defines the host
        forms = []
        rows_seen = []
        for v in sorted(span):
            cand = rows_seen + [[(v >> (8 - 3 * i - j)) & 1
                                 for i in range(3) for j in range(3)]]
            if len(kernel_basis_gf2(cand, 9)) == 9 - len(cand):
                rows_seen = cand
                forms.append(v)
        field, alg = build_host(forms)
        dim = int(alg.dimension())
        tag = (f"#{index} span {label} "
               f"{'sym/commutative' if sym else 'nonsym'} "
               f"orbit {orbit_size} dim {dim}")
        projs = alg.indecomposable_projectives()
        if all(p.is_injective for p in projs):
            print(f"{tag}: self-injective, protected (claim 11) "
                  f"{stamp()}", flush=True)
            results.append({"span": label, "symmetric": sym,
                            "orbit_size": orbit_size, "dimension": dim,
                            "status": "self-injective, protected"})
            continue
        QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
        mods = QA.all_indec_modules_of_length_at_most(args.module_dim)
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
        print(f"{tag}: {len(mods)} indecs, {rigid} rigid non-proj-inj, "
              f"{len(certified)} certified, {len(edges)} edges {stamp()}",
              flush=True)
        results.append({"span": label, "symmetric": sym,
                        "orbit_size": orbit_size, "dimension": dim,
                        "status": "scanned", "indecs": len(mods),
                        "rigid_nonprojinj": rigid,
                        "certified": cert_meta, "pair_edges": edges})
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps({
            "scan": f"3-loop codim-{args.codim} local family, "
                    "certified self-orthogonal hunt",
            "engine": "qpa python (rust port), GF(2)",
            "module_dim": args.module_dim,
            "class_range": [args.start, end],
            "results": results,
            "seconds": round(time.perf_counter() - started, 1),
        }, indent=1))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
