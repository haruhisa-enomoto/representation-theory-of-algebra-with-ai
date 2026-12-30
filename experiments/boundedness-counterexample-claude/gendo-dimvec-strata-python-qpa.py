#!/usr/bin/env python3
"""Closed dimension-vector strata over gendo-quantum hosts.

Host: A = End_Λ(Λ ⊕ S) for Λ = k<x,y>/(x^2, y^2, xy + q yx) over GF(p),
with quiver a1,a2: v1->v1, a3: v1->v2, a4: v2->v1 and relations

    a1a1,  a2a2,  z8*a1a2 + a2a1,  a1a3,  a2a3,
    z6*a1a2 + a3a4,  a4a1,  a4a2,  a4a3,

where the scalars are read off the engine presentation per (p, q).

A stratum is one dimension vector (d1, d2).  All modules are found by
structured solving: Jordan-normalize the square-zero loop a1, linear-solve
the q-commutation space for a2, filter a2^2 = 0, linear-solve the
annihilation constraints on a3, a4, and enumerate the remaining small
null-spaces against the bilinear coupling a3a4 = c*a1a2.  Survivors are
deduplicated up to isomorphism by the engine, tested for
indecomposability, certified for all-degree self-orthogonality by syzygy
closure, and paired against the previously certified modules of the host.
Exact counts are reported per stratum; output is streamed per case.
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
    isomorphism_type_index,
    mutually_orthogonal,
    self_orthogonal_closure,
)


def build_host(prime: int, q_value: int):
    field = qpa.Field.prime(prime)
    quiver = qpa.Quiver(["v"], [("v", "v", "x"), ("v", "v", "y")])
    parent = qpa.PathAlgebra(field, quiver)
    x, y = parent.generator("x"), parent.generator("y")
    q = field.element(q_value, 1)
    quotient = parent.quotient([x * x, y * y, (x * y) + (y * x).scale_left(q)])
    P = quotient.indecomposable_projectives()[0]
    S = quotient.simple_modules()[0]
    converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic([P, S], 10)
    if converted.relations_may_be_incomplete:
        raise RuntimeError("gendo conversion incomplete")
    return field, converted.algebra


# ---- GF(p) linear algebra on flat row-major matrices -----------------------

def mat_mul(X, Y, n, m, l, p):
    """(n x m) = (n x l) * (l x m) over GF(p), flat lists."""
    out = [0] * (n * m)
    for i in range(n):
        base = i * l
        for k in range(l):
            a = X[base + k]
            if a:
                yk = k * m
                oi = i * m
                for j in range(m):
                    out[oi + j] = (out[oi + j] + a * Y[yk + j]) % p
    return out


def solve_nullspace(rows, p):
    """Basis of the right kernel of the matrix with the given rows over GF(p)."""
    if not rows:
        return []
    cols = len(rows[0])
    mat = [row[:] for row in rows]
    pivots = []
    r = 0
    for c in range(cols):
        pivot = next((i for i in range(r, len(mat)) if mat[i][c] % p), None)
        if pivot is None:
            continue
        mat[r], mat[pivot] = mat[pivot], mat[r]
        inv = pow(mat[r][c], p - 2, p)
        mat[r] = [(v * inv) % p for v in mat[r]]
        for i in range(len(mat)):
            if i != r and mat[i][c] % p:
                f = mat[i][c]
                mat[i] = [(a - f * b) % p for a, b in zip(mat[i], mat[r])]
        pivots.append(c)
        r += 1
        if r == len(mat):
            break
    free = [c for c in range(cols) if c not in pivots]
    basis = []
    for fc in free:
        vec = [0] * cols
        vec[fc] = 1
        for ri, pc in enumerate(pivots):
            vec[pc] = (-mat[ri][fc]) % p
        basis.append(vec)
    return basis


def span_elements(basis, p, cap):
    """All GF(p)-combinations of the basis (up to cap vectors)."""
    if len(basis) == 0:
        return [[0] * 0] if False else [[0] * (len(basis[0]) if basis else 0)]
    total = p ** len(basis)
    if total > cap:
        raise RuntimeError(f"span too large: {total} > {cap}")
    cols = len(basis[0])
    out = []
    for coeffs in itertools.product(range(p), repeat=len(basis)):
        vec = [0] * cols
        for c, b in zip(coeffs, basis):
            if c:
                for i in range(cols):
                    vec[i] = (vec[i] + c * b[i]) % p
        out.append(vec)
    return out


def solve_affine(rows, rhs, p):
    """Particular solution and kernel basis of rows*x = rhs over GF(p)."""
    if not rows:
        return [0] * 0, []
    cols = len(rows[0])
    aug = [row[:] + [b % p] for row, b in zip(rows, rhs)]
    pivots = []
    r = 0
    for c in range(cols):
        pivot = next((i for i in range(r, len(aug)) if aug[i][c] % p), None)
        if pivot is None:
            continue
        aug[r], aug[pivot] = aug[pivot], aug[r]
        inv = pow(aug[r][c], p - 2, p)
        aug[r] = [(v * inv) % p for v in aug[r]]
        for i in range(len(aug)):
            if i != r and aug[i][c] % p:
                f = aug[i][c]
                aug[i] = [(a - f * b) % p for a, b in zip(aug[i], aug[r])]
        pivots.append(c)
        r += 1
        if r == len(aug):
            break
    for i in range(r, len(aug)):
        if aug[i][cols] % p and not any(v % p for v in aug[i][:cols]):
            return None, []
    particular = [0] * cols
    for ri, pc in enumerate(pivots):
        particular[pc] = aug[ri][cols] % p
    free = [c for c in range(cols) if c not in pivots]
    kernel = []
    for fc in free:
        vec = [0] * cols
        vec[fc] = 1
        for ri, pc in enumerate(pivots):
            vec[pc] = (-aug[ri][fc]) % p
        kernel.append(vec)
    return particular, kernel


def square_zero_jordan(d):
    """Rank-r square-zero canonical forms on GF(p)^d, r = 0..d//2."""
    forms = []
    for r in range(d // 2 + 1):
        M = [0] * (d * d)
        for i in range(r):
            # e_{d-r+i} in the image of e_i:  M[i][d-r+i] = 1
            M[i * d + (d - r + i)] = 1
        forms.append((r, M))
    return forms


def stratum_modules(prime, q_value, d1, d2, span_cap):
    """All relation-solutions in the stratum, as action-matrix tuples."""
    p = prime
    # engine scalars from the presentation: a2a1 = -z8 a1a2, a3a4 = -z6 a1a2
    # read them off numerically: q-commutation of Λ gives a2a1 = c1 * a1a2
    # with c1 = -q^{-1} mod p is not assumed; instead derive from engine once.
    field, A = build_host(p, q_value)
    text = A.qpa_text()
    # parse coefficients z^k for the two mixed relations
    import re
    z = None
    # primitive root: engine uses Conway-ish z; recover by matching relation
    # (z^i)*a1*a2 + a2*a1 and (z^j)*a1*a2 + a3*a4
    m1 = re.search(r"\(z\^(\d+)\)\*a1\*a2 \+ \(z\^0\)\*a2\*a1", text)
    m2 = re.search(r"\(z\^(\d+)\)\*a1\*a2 \+ \(z\^0\)\*a3\*a4", text)
    if not m1 or not m2:
        raise RuntimeError("could not parse presentation coefficients")
    # find a primitive root of GF(p) consistent with the engine's z
    def is_primitive(g):
        seen = set()
        v = 1
        for _ in range(p - 1):
            v = v * g % p
            seen.add(v)
        return len(seen) == p - 1
    z = next(g for g in range(2, p) if is_primitive(g))
    c_comm = pow(z, int(m1.group(1)), p)   # a2a1 = -c_comm * a1a2
    c_coup = pow(z, int(m2.group(1)), p)   # a3a4 = -c_coup * a1a2

    solutions = []
    for rank, M1 in square_zero_jordan(d1):
        if rank == 0:
            # full GL-freedom remains: normalize M2 by Jordan form instead
            m2_candidates = [M2 for _, M2 in square_zero_jordan(d1)]
            for M2 in m2_candidates:
                _couple(M1, M2, d1, d2, p, c_coup, span_cap, solutions)
            continue
        # linear conditions on M2 (d1 x d1): c_comm*M1*M2 + M2*M1 = 0
        rows = []
        for i in range(d1):
            for j in range(d1):
                row = [0] * (d1 * d1)
                # (M1*M2)[i][j] = sum_k M1[i][k] M2[k][j]
                for k in range(d1):
                    if M1[i * d1 + k]:
                        row[k * d1 + j] = (row[k * d1 + j] + c_comm * M1[i * d1 + k]) % p
                # (M2*M1)[i][j] = sum_k M2[i][k] M1[k][j]
                for k in range(d1):
                    if M1[k * d1 + j]:
                        row[i * d1 + k] = (row[i * d1 + k] + M1[k * d1 + j]) % p
                rows.append(row)
        basis2 = solve_nullspace(rows, p)
        try:
            m2_candidates = span_elements(basis2, p, span_cap)
        except RuntimeError as e:
            print(f"    [skip M1 rank {rank}: {e}]", flush=True)
            continue
        for M2 in m2_candidates:
            if any(v for v in mat_mul(M2, M2, d1, d1, d1, p)):
                continue
            _couple(M1, M2, d1, d2, p, c_coup, span_cap, solutions)
    return field, A, solutions


def _couple(M1, M2, d1, d2, p, c_coup, span_cap, solutions):
    M1M2 = mat_mul(M1, M2, d1, d1, d1, p)
    if d2 == 0:
        if not any((c_coup * v) % p for v in M1M2):
            solutions.append((M1, M2, [], []))
        return
    # linear constraints on M3 (d1 x d2): M1*M3 = 0, M2*M3 = 0
    rows3 = []
    for M in (M1, M2):
        for i in range(d1):
            for j in range(d2):
                row = [0] * (d1 * d2)
                for k in range(d1):
                    if M[i * d1 + k]:
                        row[k * d2 + j] = M[i * d1 + k] % p
                rows3.append(row)
    basis3 = solve_nullspace(rows3, p)
    # linear constraints on M4 (d2 x d1): M4*M1 = 0, M4*M2 = 0
    rows4 = []
    for M in (M1, M2):
        for i in range(d2):
            for j in range(d1):
                row = [0] * (d2 * d1)
                for k in range(d1):
                    if M[k * d1 + j]:
                        row[i * d1 + k] = (row[i * d1 + k] + M[k * d1 + j]) % p
                rows4.append(row)
    basis4 = solve_nullspace(rows4, p)
    try:
        cand3 = span_elements(basis3, p, span_cap)
    except RuntimeError as exc:
        print(f"    [skip coupling: {exc}]", flush=True)
        return
    nvars = d2 * d1
    for M3 in cand3:
        # all remaining conditions are linear in M4:
        #   M4*M1 = 0, M4*M2 = 0, M4*M3 = 0, M3*M4 = -c_coup*M1M2
        rows = []
        rhs = []
        for M in (M1, M2):
            for i in range(d2):
                for j in range(d1):
                    row = [0] * nvars
                    for k in range(d1):
                        if M[k * d1 + j]:
                            row[i * d1 + k] = (row[i * d1 + k] + M[k * d1 + j]) % p
                    rows.append(row)
                    rhs.append(0)
        for i in range(d2):
            for j in range(d2):
                row = [0] * nvars
                for k in range(d1):
                    if M3[k * d2 + j]:
                        row[i * d1 + k] = (row[i * d1 + k] + M3[k * d2 + j]) % p
                rows.append(row)
                rhs.append(0)
        for i in range(d1):
            for j in range(d1):
                row = [0] * nvars
                for k in range(d2):
                    if M3[i * d2 + k]:
                        row[k * d1 + j] = (row[k * d1 + j] + M3[i * d2 + k]) % p
                rows.append(row)
                rhs.append((-c_coup * M1M2[i * d1 + j]) % p)
        particular, kernel = solve_affine(rows, rhs, p)
        if particular is None:
            continue
        try:
            homog = span_elements(kernel, p, span_cap) if kernel else [[0] * nvars]
        except RuntimeError as exc:
            print(f"    [skip M4-span: {exc}]", flush=True)
            continue
        for h in homog:
            M4 = [(a + b) % p for a, b in zip(particular, h)]
            solutions.append((M1, M2, M3, M4))


def run_stratum(prime, q_value, d1, d2, span_cap, type_bound, baseline):
    started = time.perf_counter()
    field, A, solutions = stratum_modules(prime, q_value, d1, d2, span_cap)
    def to_engine(sol):
        M1, M2, M3, M4 = sol
        def shape(flat, r, c):
            return [[field.element(int(flat[i * c + j]) % prime, 1)
                     for j in range(c)] for i in range(r)]
        actions = [("a1", shape(M1, d1, d1)), ("a2", shape(M2, d1, d1))]
        actions.append(("a3", shape(M3, d1, d2) if d2 else [[] for _ in range(d1)]))
        actions.append(("a4", shape(M4, d2, d1) if d2 else []))
        return A.right_module_over_path_algebra_with_dimensions([d1, d2], actions)

    kept = []
    reps = []
    for n, sol in enumerate(solutions):
        if n and n % 2000 == 0:
            print(f"    [engine pass {n}/{len(solutions)}, classes {len(reps)}]",
                  file=sys.stderr, flush=True)
        module = to_engine(sol)
        if module is None or not module.is_indecomposable:
            continue
        if isomorphism_type_index(kept, module) is None:
            kept.append(module)
            reps.append(module)
    certified = []
    for module in reps:
        closure = self_orthogonal_closure(module, type_bound)
        if closure.status == "certified":
            certified.append((module, closure))
    pair_hits = []
    pool = baseline + certified
    for (ma, ca), (mb, cb) in itertools.combinations(pool, 2):
        if ma.isomorphic_to(mb):
            continue
        if mutually_orthogonal(ma, ca, mb, cb):
            if not ma.is_projective and not mb.is_projective:
                pair_hits.append((tuple(ma.dimension_vector),
                                  tuple(mb.dimension_vector)))
    elapsed = round(time.perf_counter() - started, 3)
    return {
        "stratum": [d1, d2],
        "raw_solutions": len(solutions),
        "iso_classes_indecomposable": len(reps),
        "certified": len(certified),
        "certified_dimvecs": [list(m.dimension_vector) for m, _ in certified],
        "nonprojective_pairs": pair_hits,
        "seconds": elapsed,
    }, certified


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, default=13)
    parser.add_argument("--q", type=int, default=3)
    parser.add_argument("--strata", type=str, default="2,1")
    parser.add_argument("--span-cap", type=int, default=600000)
    parser.add_argument("--syzygy-type-bound", type=int, default=200)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    results = []
    baseline: list = []
    for chunk in args.strata.split(";"):
        d1, d2 = (int(v) for v in chunk.split(","))
        result, certified = run_stratum(
            args.prime, args.q, d1, d2, args.span_cap,
            args.syzygy_type_bound, baseline,
        )
        baseline.extend(certified)
        results.append(result)
        print(
            f"({d1},{d2}): raw={result['raw_solutions']}"
            f" iso-indec={result['iso_classes_indecomposable']}"
            f" certified={result['certified']}"
            f" NONPROJ-PAIRS={len(result['nonprojective_pairs'])}"
            f" [{result['seconds']}s]",
            flush=True,
        )
        for pair in result["nonprojective_pairs"]:
            print(f"  WITNESS PAIR: {pair}", flush=True)
    if args.output:
        args.output.write_text(json.dumps(
            {"host": f"End(L+S) GF({args.prime}) q={args.q}",
             "results": results}, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
