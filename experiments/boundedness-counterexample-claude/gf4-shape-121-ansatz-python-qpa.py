#!/usr/bin/env python3
"""Complete Loewy-(1,2,1) GF(4)-shape stratum at GF(2)-dim 8, cutoff-4 locals.

Claim 13's shape argument: over a 2-loop local split GF(2)-algebra, an
exotic (End-residue GF(4)) rigid module of GF(2)-dim 8 is the
restriction of a GF(4)-structured module X of GF(4)-dim 4 with Loewy
shape (1,2,1), (2,1,1), (1,1,2), or (1,1,1,1); Loewy-2 shapes are dead
by the pencil lemma.  This experiment closes the CYCLIC shape (1,2,1)
completely per host:

- top L0 is GF(4)-dim 1, so L1 = rad/rad^2 (GF(4)-dim 2) is generated
  by the x- and y-images of L0; the stacked pencil [x10; y10] is
  invertible and a base change of L1 normalizes it to I2;
- the two quadratic relations of the host act only through L0 -> L2
  composites, giving two GF(4)-LINEAR equations on the four entries of
  (x21, y21); skip maps (x20, y20) are free parameters;
- every Loewy-(1,2,1) module over the host therefore appears in the
  candidate list up to isomorphism (with repetition allowed).

Each candidate is expanded to an 8x8 GF(2) matrix pair via the regular
representation of GF(4) and built with the CHECKED constructor
`module_from_integer_matrices`, so the engine re-validates the
relations independently of the Python-side linear solve.  Engine tests:
indecomposability, End-residue, Ext^1 self-vanishing, syzygy-closure
certification.  A certified exotic non-projective here is a boundedness
counterexample outright via claim 6 (tensor splitting over the split
local host).  A composition-convention probe runs first; candidates are
generated for whichever word order the engine accepts.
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
    self_orthogonal_closure,
)


# ---------------------------------------------------------------- GF(4)
# elements encoded 0..3 as b0 + 2*b1 meaning b0 + b1*omega, omega^2=omega+1

def gf4_add(a, b):
    return a ^ b


def gf4_mul(a, b):
    a0, a1 = a & 1, a >> 1
    b0, b1 = b & 1, b >> 1
    c0 = (a0 & b0) ^ (a1 & b1)
    c1 = (a0 & b1) ^ (a1 & b0) ^ (a1 & b1)
    return c0 | (c1 << 1)


def gf4_block(e):
    """2x2 GF(2) block of right multiplication by e in basis {1, omega}
    (row-vector convention)."""
    e0, e1 = e & 1, e >> 1
    return [[e0, e1], [e1, e0 ^ e1]]


def expand_gf4_matrix(mat4):
    """Expand an n x n GF(4) matrix to a 2n x 2n GF(2) matrix."""
    n = len(mat4)
    out = [[0] * (2 * n) for _ in range(2 * n)]
    for i in range(n):
        for j in range(n):
            block = gf4_block(mat4[i][j])
            for a in range(2):
                for b in range(2):
                    out[2 * i + a][2 * j + b] = block[a][b]
    return out


# ------------------------------------------------------------- algebras
# identical presentation to exotic-rigid-local-hunt-python-qpa.py

def degree_two_subspaces():
    vectors = [v for v in itertools.product((0, 1), repeat=4) if any(v)]

    def swap(v):
        return (v[3], v[2], v[1], v[0])

    def span(u, v):
        w = tuple(a ^ b for a, b in zip(u, v))
        return frozenset([u, v, w])

    subspaces = set()
    for u, v in itertools.combinations(vectors, 2):
        subspaces.add(span(u, v))
    canonical = {}
    for sub in subspaces:
        mirrored = frozenset(swap(v) for v in sub)
        key = min(tuple(sorted(sub)), tuple(sorted(mirrored)))
        canonical[key] = sub
    return [sorted(sub) for _, sub in sorted(canonical.items())]


def build_algebra(subspace, cutoff):
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(["v"], [("v", "v", "x"), ("v", "v", "y")])
    parent = qpa.PathAlgebra(field, quiver)
    x, y = parent.generator("x"), parent.generator("y")
    basis = [x * x, x * y, y * x, y * y]
    relations = []
    for vec in subspace:
        el = None
        for c, b in zip(vec, basis):
            if c:
                el = b if el is None else el + b
        relations.append(el)
    for word in itertools.product((x, y), repeat=cutoff):
        el = word[0]
        for w in word[1:]:
            el = el * w
        relations.append(el)
    return parent.quotient(relations)


def residue_degree(module):
    endo = module.endomorphism_algebra()
    return endo.dimension - len(endo.radical_basis_matrices)


# --------------------------------------------- composition convention

def detect_convention():
    """Return 'uv=UV' if the engine composite matrix of the word xy is
    X.Y (act by x first), else 'uv=VU'.  Probe: over
    GF(2)<x,y>/(xy, x^2, y^2, cubics) the 3-dim module X=E12, Y=E23 has
    X.Y != 0 and Y.X = 0, so exactly one convention accepts it."""
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(["v"], [("v", "v", "x"), ("v", "v", "y")])
    parent = qpa.PathAlgebra(field, quiver)
    x, y = parent.generator("x"), parent.generator("y")
    rels = [x * y, x * x, y * y]
    for word in itertools.product((x, y), repeat=3):
        el = word[0]
        for w in word[1:]:
            el = el * w
        rels.append(el)
    quot = parent.quotient(rels)
    X = [[0, 1, 0], [0, 0, 0], [0, 0, 0]]
    Y = [[0, 0, 0], [0, 0, 1], [0, 0, 0]]
    try:
        quot.module_from_integer_matrices([3], [("x", X), ("y", Y)])
        return "uv=VU"  # X.Y != 0 was accepted => engine used Y.X = 0
    except Exception:
        return "uv=UV"


# ----------------------------------------------------------- candidates

def shape_121_candidates(subspace, convention):
    """All (p, q, r, s, x20, y20) with x21=(p,q), y21=(r,s) solving the
    relation equations.  Word coefficients under uv=UV:
    x^2 -> p, xy -> r, yx -> q, y^2 -> s; under uv=VU swap xy/yx."""
    sols = []
    for p, q, r, s in itertools.product(range(4), repeat=4):
        good = True
        for alpha, beta, gamma, delta in subspace:
            if convention == "uv=UV":
                acc = 0
                if alpha:
                    acc = gf4_add(acc, p)
                if beta:
                    acc = gf4_add(acc, r)
                if gamma:
                    acc = gf4_add(acc, q)
                if delta:
                    acc = gf4_add(acc, s)
            else:
                acc = 0
                if alpha:
                    acc = gf4_add(acc, p)
                if beta:
                    acc = gf4_add(acc, q)
                if gamma:
                    acc = gf4_add(acc, r)
                if delta:
                    acc = gf4_add(acc, s)
            if acc:
                good = False
                break
        if good:
            sols.append((p, q, r, s))
    out = []
    for p, q, r, s in sols:
        for x20, y20 in itertools.product(range(4), repeat=2):
            out.append((p, q, r, s, x20, y20))
    return out


def candidate_matrices(cand):
    """4x4 GF(4) action matrices, basis order (l0, l1a, l1b, l2),
    row-vector convention: entry [i][j] = coefficient of basis j in the
    image of basis i."""
    p, q, r, s, x20, y20 = cand
    X4 = [[0, 1, 0, x20],
          [0, 0, 0, p],
          [0, 0, 0, q],
          [0, 0, 0, 0]]
    Y4 = [[0, 0, 1, y20],
          [0, 0, 0, r],
          [0, 0, 0, s],
          [0, 0, 0, 0]]
    return X4, Y4


def word_coeff(subspace_vec, xa, xb, ya, yb, convention):
    """GF(4) value of the relation vector on composites: xa,xb are the
    x-slopes at the lower/upper level, ya,yb the y-slopes; word uv acts
    with coefficient u_lower * v_upper under uv=UV."""
    alpha, beta, gamma, delta = subspace_vec
    if convention != "uv=UV":
        beta, gamma = gamma, beta
    acc = 0
    if alpha:
        acc = gf4_add(acc, gf4_mul(xa, xb))
    if beta:
        acc = gf4_add(acc, gf4_mul(xa, yb))
    if gamma:
        acc = gf4_add(acc, gf4_mul(ya, xb))
    if delta:
        acc = gf4_add(acc, gf4_mul(ya, yb))
    return acc


PENCIL_POINTS = [(1, 0), (1, 1), (1, 2), (1, 3), (0, 1)]


def shape_1111_pairs(subspace, convention):
    """Uniserial Loewy-4 shape: levels L0..L3 each GF(4)-dim 1.  Slopes
    (a_i, b_i) per level (normalized pencil points), skips linear via
    the (0,3)-component of each quadratic relation."""
    pairs = []
    for s0 in PENCIL_POINTS:
        for s1 in PENCIL_POINTS:
            for s2 in PENCIL_POINTS:
                a0, b0 = s0
                a1, b1 = s1
                a2, b2 = s2
                if any(word_coeff(v, a0, a1, b0, b1, convention)
                       for v in subspace):
                    continue
                if any(word_coeff(v, a1, a2, b1, b2, convention)
                       for v in subspace):
                    continue
                # skips: x20,y20 (L0->L2), x31,y31 (L1->L3), x30,y30 free
                for x20, y20, x31, y31 in itertools.product(range(4),
                                                            repeat=4):
                    ok = True
                    for alpha, beta, gamma, delta in subspace:
                        bb, gg = (beta, gamma) if convention == "uv=UV" \
                            else (gamma, beta)
                        acc = 0
                        if alpha:
                            acc = gf4_add(acc, gf4_add(
                                gf4_mul(a0, x31), gf4_mul(x20, a2)))
                        if bb:
                            acc = gf4_add(acc, gf4_add(
                                gf4_mul(a0, y31), gf4_mul(x20, b2)))
                        if gg:
                            acc = gf4_add(acc, gf4_add(
                                gf4_mul(b0, x31), gf4_mul(y20, a2)))
                        if delta:
                            acc = gf4_add(acc, gf4_add(
                                gf4_mul(b0, y31), gf4_mul(y20, b2)))
                        if acc:
                            ok = False
                            break
                    if not ok:
                        continue
                    for x30, y30 in itertools.product(range(4), repeat=2):
                        X4 = [[0, a0, x20, x30],
                              [0, 0, a1, x31],
                              [0, 0, 0, a2],
                              [0, 0, 0, 0]]
                        Y4 = [[0, b0, y20, y30],
                              [0, 0, b1, y31],
                              [0, 0, 0, b2],
                              [0, 0, 0, 0]]
                        pairs.append((X4, Y4))
    return pairs


def shape_112_pairs(subspace, convention):
    """Loewy-3 shape (1,1,2): L0, L1 GF(4)-dim 1, L2 GF(4)-dim 2.
    Slope pencil point (x10, y10).  The (0,2) relation components say a
    fixed GF(4)-combination of the rows x21, y21 vanishes — a condition
    invariant under base change of L2 — so [x21; y21] is enumerated by
    its 7 right-GL2(L2) orbit representatives (rank 0; rank 1 by column
    direction u in P1, rep u*e1^t; rank 2, rep I2).  Skips (x20, y20)
    range fully, so every module of the shape appears up to isomorphism.
    By duality this stratum plus the op-permutation of the host family
    also closes shape (2,1,1)."""
    reps = [((0, 0), (0, 0)), ((1, 0), (0, 1))]
    for u0, u1 in PENCIL_POINTS:
        reps.append(((u0, 0), (u1, 0)))
    pairs = []
    for a0, b0 in PENCIL_POINTS:
        for x21, y21 in reps:
            ok = True
            for vec in subspace:
                alpha, beta, gamma, delta = vec
                bb, gg = (beta, gamma) if convention == "uv=UV" \
                    else (gamma, beta)
                cx = gf4_add(a0 if alpha else 0, b0 if gg else 0)
                cy = gf4_add(a0 if bb else 0, b0 if delta else 0)
                for col in range(2):
                    if gf4_add(gf4_mul(cx, x21[col]),
                               gf4_mul(cy, y21[col])):
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue
            for x20 in itertools.product(range(4), repeat=2):
                for y20 in itertools.product(range(4), repeat=2):
                    X4 = [[0, a0, x20[0], x20[1]],
                          [0, 0, x21[0], x21[1]],
                          [0, 0, 0, 0],
                          [0, 0, 0, 0]]
                    Y4 = [[0, b0, y20[0], y20[1]],
                          [0, 0, y21[0], y21[1]],
                          [0, 0, 0, 0],
                          [0, 0, 0, 0]]
                    pairs.append((X4, Y4))
    return pairs


def shape_212_pairs(subspace, convention):
    """Dim-10 Loewy-3 shape (2,1,2): L0 dim 2, L1 dim 1, L2 dim 2.
    The (0,2)-component of a relation is w·[(α c_x + γ c_y) r_x +
    (β c_x + δ c_y) r_y]; with L2 fully generated (rows r_x, r_y
    independent, normalized to I2 by GL(L2)) both coefficients must
    vanish for every relation, which also forces the top block to rank
    1 (u = w·(c_x, c_y), w normalized to e1).  So the slope point
    (c_x, c_y) satisfies α c_x + γ c_y = 0 = β c_x + δ c_y for all
    relations — most hosts admit none.  Skips (S_x, S_y) are moved by
    the L0→L1 transvection h via (S_x + h r_x, S_y + h r_y) =
    (first column of S_x, second column of S_y shifted by the same h),
    so S_x is normalized to first-column zero and S_y ranges fully:
    4^6 representatives per admissible slope point."""
    sols = []
    for cx, cy in PENCIL_POINTS:
        ok = True
        for alpha, beta, gamma, delta in subspace:
            bb, gg = (beta, gamma) if convention == "uv=UV" \
                else (gamma, beta)
            if gf4_add(gf4_mul(alpha, cx), gf4_mul(gg, cy)) or \
                    gf4_add(gf4_mul(bb, cx), gf4_mul(delta, cy)):
                ok = False
                break
        if ok:
            sols.append((cx, cy))
    pairs = []
    for cx, cy in sols:
        for s1, s2 in itertools.product(range(4), repeat=2):
            for t1, t2, t3, t4 in itertools.product(range(4), repeat=4):
                X5 = [[0, 0, cx, 0, s1],
                      [0, 0, 0, 0, s2],
                      [0, 0, 0, 1, 0],
                      [0, 0, 0, 0, 0],
                      [0, 0, 0, 0, 0]]
                Y5 = [[0, 0, cy, t1, t2],
                      [0, 0, 0, t3, t4],
                      [0, 0, 0, 0, 1],
                      [0, 0, 0, 0, 0],
                      [0, 0, 0, 0, 0]]
                pairs.append((X5, Y5))
    return pairs


SHAPE_221_REPS = [
    (((0, 0), (0, 0)), ((0, 1), (1, 0))),
    (((0, 0), (0, 1)), ((0, 0), (1, 0))),
    (((0, 0), (0, 1)), ((0, 1), (1, 0))),
    (((0, 0), (0, 1)), ((1, 0), (0, 0))),
    (((0, 0), (0, 1)), ((1, 0), (0, 1))),
    (((0, 0), (0, 1)), ((1, 0), (0, 2))),
    (((0, 0), (0, 1)), ((1, 0), (0, 3))),
    (((0, 1), (1, 0)), ((0, 0), (0, 0))),
    (((0, 1), (1, 0)), ((0, 0), (0, 1))),
    (((0, 1), (1, 0)), ((0, 0), (1, 0))),
    (((0, 1), (1, 0)), ((0, 0), (2, 0))),
    (((0, 1), (1, 0)), ((0, 0), (3, 0))),
    (((0, 1), (1, 0)), ((0, 1), (1, 0))),
    (((0, 1), (1, 0)), ((0, 1), (1, 1))),
    (((0, 1), (1, 0)), ((0, 1), (2, 0))),
    (((0, 1), (1, 0)), ((0, 1), (3, 0))),
    (((0, 1), (1, 0)), ((0, 2), (2, 0))),
    (((0, 1), (1, 0)), ((0, 2), (2, 1))),
    (((0, 1), (1, 0)), ((0, 2), (3, 0))),
    (((0, 1), (1, 0)), ((0, 3), (3, 0))),
    (((0, 1), (1, 0)), ((0, 3), (3, 1))),
    (((0, 1), (1, 0)), ((1, 0), (1, 2))),
    (((0, 1), (1, 0)), ((1, 0), (1, 3))),
    (((0, 1), (1, 0)), ((1, 0), (2, 1))),
    (((0, 1), (1, 0)), ((1, 0), (2, 2))),
    (((0, 1), (1, 0)), ((1, 0), (3, 1))),
    (((0, 1), (1, 0)), ((1, 0), (3, 3))),
]


def _mv2(M, v):
    return (gf4_add(gf4_mul(M[0][0], v[0]), gf4_mul(M[0][1], v[1])),
            gf4_add(gf4_mul(M[1][0], v[0]), gf4_mul(M[1][1], v[1])))


def _vec8(s, t):
    bits = 0
    for i, e in enumerate((s[0], s[1], t[0], t[1])):
        bits |= e << (2 * i)
    return bits


def shape_221_pairs(subspace, convention):
    """Dim-10 Loewy-3 shape (2,2,1): L0 dim 2, L1 dim 2, L2 dim 1.
    Top block pair (A,B) runs over the 27 generation-admissible
    GL2(GF4)xGL2(GF4)-orbit representatives (mechanical Kronecker
    classification, union-find over all 65,536 pairs).  The relation
    conditions alpha*Ap + beta*Aq + gamma*Bp + delta*Bq = 0 are solved
    by brute force over the 255 nonzero column pairs (p, q).  Skips
    (s, t) are reduced modulo the GF(2)-subspace generated by both
    transvection families (h p, h q) and (A m, B m); one canonical
    representative per coset."""
    pairs = []
    unit_cols = [(1, 0), (0, 1), (2, 0), (0, 2)]
    for A, B in SHAPE_221_REPS:
        sols = []
        for p in itertools.product(range(4), repeat=2):
            for q in itertools.product(range(4), repeat=2):
                if p == (0, 0) and q == (0, 0):
                    continue
                Ap, Aq = _mv2(A, p), _mv2(A, q)
                Bp, Bq = _mv2(B, p), _mv2(B, q)
                ok = True
                for alpha, beta, gamma, delta in subspace:
                    bb, gg = (beta, gamma) if convention == "uv=UV" \
                        else (gamma, beta)
                    for r in range(2):
                        acc = 0
                        if alpha:
                            acc = gf4_add(acc, gf4_mul(alpha, Ap[r]))
                        if bb:
                            acc = gf4_add(acc, gf4_mul(bb, Aq[r]))
                        if gg:
                            acc = gf4_add(acc, gf4_mul(gg, Bp[r]))
                        if delta:
                            acc = gf4_add(acc, gf4_mul(delta, Bq[r]))
                        if acc:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    sols.append((p, q))
        for p, q in sols:
            gens = []
            for i in range(2):
                for j in range(2):
                    for scale in (1, 2):
                        h = [[0, 0], [0, 0]]
                        h[i][j] = scale
                        gens.append(_vec8(_mv2(h, p), _mv2(h, q)))
            for m_raw in unit_cols:
                gens.append(_vec8(_mv2(A, m_raw), _mv2(B, m_raw)))
            basis = []
            for g in gens:
                cur = g
                for b in basis:
                    cur = min(cur, cur ^ b)
                if cur:
                    basis.append(cur)
                    basis.sort(reverse=True)
            seen = set()
            for bits in range(256):
                cur = bits
                for b in basis:
                    cur = min(cur, cur ^ b)
                if cur in seen:
                    continue
                seen.add(cur)
                s = (cur & 3, (cur >> 2) & 3)
                t = ((cur >> 4) & 3, (cur >> 6) & 3)
                X5 = [[0, 0, A[0][0], A[0][1], s[0]],
                      [0, 0, A[1][0], A[1][1], s[1]],
                      [0, 0, 0, 0, p[0]],
                      [0, 0, 0, 0, p[1]],
                      [0, 0, 0, 0, 0]]
                Y5 = [[0, 0, B[0][0], B[0][1], t[0]],
                      [0, 0, B[1][0], B[1][1], t[1]],
                      [0, 0, 0, 0, q[0]],
                      [0, 0, 0, 0, q[1]],
                      [0, 0, 0, 0, 0]]
                pairs.append((X5, Y5))
    return pairs


def _pack(entries):
    bits = 0
    for i, e in enumerate(entries):
        bits |= e << (2 * i)
    return bits


def _unpack(bits, n):
    return [(bits >> (2 * i)) & 3 for i in range(n)]


def _gf2_basis(gens):
    basis = []
    for g in gens:
        cur = g
        for b in basis:
            cur = min(cur, cur ^ b)
        if cur:
            basis.append(cur)
            basis.sort(reverse=True)
    return basis


def _gf2_reduce(bits, basis):
    cur = bits
    for b in basis:
        cur = min(cur, cur ^ b)
    return cur


def shape_2111_pairs(subspace, convention):
    """Dim-10 Loewy-4 shape (2,1,1,1): L0 dim 2, then a 1-1-1 tail.
    Top data: C = [c_x c_y] modulo GL2 left and scalar right (I2 or the
    5 rank-1 forms), (a_x,a_y) and (b_x,b_y) in P1.  Relation
    components: R1 on L0->L2 (c_x(alpha a_x + beta a_y) + c_y(gamma a_x
    + delta a_y) = 0 per row), R2 on L1->L3 (scalar), R3 on L0->L3
    coupling the skips (S1, s3) in GF4^6 (6 linear equations).  The
    L0->L3 skip S2 is relation-free; both skip blocks are reduced to
    canonical coset reps modulo the GF(2)-span of the transvection
    shifts (S1 += u a - c m, s3 += b m; S2 += u2 b + c m31)."""
    pairs = []
    c_reps = [((1, 0), (0, 1))] + [((s, t), (0, 0))
                                   for s, t in PENCIL_POINTS]
    for C in c_reps:
        cx = (C[0][0], C[1][0])
        cy = (C[0][1], C[1][1])
        for ax, ay in PENCIL_POINTS:
            good_ab = []
            for bx, by in PENCIL_POINTS:
                ok = True
                for alpha, beta, gamma, delta in subspace:
                    bb, gg = (beta, gamma) if convention == "uv=UV" \
                        else (gamma, beta)
                    fx = gf4_add(gf4_mul(alpha, ax), gf4_mul(bb, ay))
                    fy = gf4_add(gf4_mul(gg, ax), gf4_mul(delta, ay))
                    if any(gf4_add(gf4_mul(cx[r], fx), gf4_mul(cy[r], fy))
                           for r in range(2)):
                        ok = False
                        break
                    acc = gf4_add(
                        gf4_add(gf4_mul(alpha, gf4_mul(ax, bx)),
                                gf4_mul(bb, gf4_mul(ax, by))),
                        gf4_add(gf4_mul(gg, gf4_mul(ay, bx)),
                                gf4_mul(delta, gf4_mul(ay, by))))
                    if acc:
                        ok = False
                        break
                if ok:
                    good_ab.append((bx, by))
            for bx, by in good_ab:
                sols = []
                for z in range(4096):
                    s1x0, s1x1, s1y0, s1y1, s3x, s3y = _unpack(z, 6)
                    good = True
                    for alpha, beta, gamma, delta in subspace:
                        bb, gg = (beta, gamma) if convention == "uv=UV" \
                            else (gamma, beta)
                        for r in range(2):
                            s1xr = (s1x0, s1x1)[r]
                            s1yr = (s1y0, s1y1)[r]
                            t1 = gf4_add(gf4_mul(cx[r], s3x),
                                         gf4_mul(s1xr, bx))
                            t2 = gf4_add(gf4_mul(cx[r], s3y),
                                         gf4_mul(s1xr, by))
                            t3 = gf4_add(gf4_mul(cy[r], s3x),
                                         gf4_mul(s1yr, bx))
                            t4 = gf4_add(gf4_mul(cy[r], s3y),
                                         gf4_mul(s1yr, by))
                            acc = gf4_add(
                                gf4_add(gf4_mul(alpha, t1),
                                        gf4_mul(bb, t2)),
                                gf4_add(gf4_mul(gg, t3),
                                        gf4_mul(delta, t4)))
                            if acc:
                                good = False
                                break
                        if not good:
                            break
                    if good:
                        sols.append(z)
                gens = []
                for i in range(2):
                    for sc in (1, 2):
                        ent = [0] * 6
                        ent[i] = gf4_mul(sc, ax)
                        ent[2 + i] = gf4_mul(sc, ay)
                        gens.append(_pack(ent))
                for sc in (1, 2):
                    gens.append(_pack(
                        [gf4_mul(sc, cx[0]), gf4_mul(sc, cx[1]),
                         gf4_mul(sc, cy[0]), gf4_mul(sc, cy[1]),
                         gf4_mul(sc, bx), gf4_mul(sc, by)]))
                basis = _gf2_basis(gens)
                gens2 = []
                for i in range(2):
                    for sc in (1, 2):
                        ent = [0] * 4
                        ent[i] = gf4_mul(sc, bx)
                        ent[2 + i] = gf4_mul(sc, by)
                        gens2.append(_pack(ent))
                for sc in (1, 2):
                    gens2.append(_pack(
                        [gf4_mul(sc, cx[0]), gf4_mul(sc, cx[1]),
                         gf4_mul(sc, cy[0]), gf4_mul(sc, cy[1])]))
                basis2 = _gf2_basis(gens2)
                s2_reps = sorted({_gf2_reduce(w, basis2)
                                  for w in range(256)})
                for z in sorted({_gf2_reduce(z, basis) for z in sols}):
                    s1x0, s1x1, s1y0, s1y1, s3x, s3y = _unpack(z, 6)
                    for w in s2_reps:
                        s2x0, s2x1, s2y0, s2y1 = _unpack(w, 4)
                        X5 = [[0, 0, cx[0], s1x0, s2x0],
                              [0, 0, cx[1], s1x1, s2x1],
                              [0, 0, 0, ax, s3x],
                              [0, 0, 0, 0, bx],
                              [0, 0, 0, 0, 0]]
                        Y5 = [[0, 0, cy[0], s1y0, s2y0],
                              [0, 0, cy[1], s1y1, s2y1],
                              [0, 0, 0, ay, s3y],
                              [0, 0, 0, 0, by],
                              [0, 0, 0, 0, 0]]
                        pairs.append((X5, Y5))
    return pairs


def shape_1211_pairs(subspace, convention):
    """Dim-10 Loewy-4 shape (1,2,1,1): simple top, L1 dim 2, 1-1 tail.
    L1-generation forces the stacked row pair [r_x; r_y] invertible,
    normalized to I2.  Top data: (d_x, d_y) in P3 (85 reps modulo the
    joint scalar), (b_x, b_y) in P1.  Relations: Rel A on L0->L2
    (scalar), Rel B on L1->L3 (2 components), Rel C on L0->L3 coupling
    the skips (e, w) in GF4^6 (3 equations).  The L0->L3 skip is FULLY
    absorbed to 0 by the L1->L3 transvection; (e, w) is reduced to
    canonical coset reps modulo the GF(2)-span of the remaining
    transvection shifts (e += u d, (e,w) += n-shift, w += d m)."""
    pairs = []
    d_reps = []
    for dv in range(1, 256):
        d = _unpack(dv, 4)
        if next(e for e in d if e) == 1:
            d_reps.append(d)
    for dx0, dx1, dy0, dy1 in d_reps:
        dx, dy = (dx0, dx1), (dy0, dy1)
        for bx, by in PENCIL_POINTS:
            ok = True
            for alpha, beta, gamma, delta in subspace:
                bb, gg = (beta, gamma) if convention == "uv=UV" \
                    else (gamma, beta)
                acc = gf4_add(
                    gf4_add(gf4_mul(alpha, dx[0]), gf4_mul(bb, dy[0])),
                    gf4_add(gf4_mul(gg, dx[1]), gf4_mul(delta, dy[1])))
                if acc:
                    ok = False
                    break
                for i in range(2):
                    acc = gf4_add(
                        gf4_add(gf4_mul(alpha, gf4_mul(dx[i], bx)),
                                gf4_mul(bb, gf4_mul(dx[i], by))),
                        gf4_add(gf4_mul(gg, gf4_mul(dy[i], bx)),
                                gf4_mul(delta, gf4_mul(dy[i], by))))
                    if acc:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue
            sols = []
            for z in range(4096):
                ex, ey, wx0, wx1, wy0, wy1 = _unpack(z, 6)
                good = True
                for alpha, beta, gamma, delta in subspace:
                    bb, gg = (beta, gamma) if convention == "uv=UV" \
                        else (gamma, beta)
                    t1 = gf4_add(wx0, gf4_mul(ex, bx))
                    t2 = gf4_add(wy0, gf4_mul(ex, by))
                    t3 = gf4_add(wx1, gf4_mul(ey, bx))
                    t4 = gf4_add(wy1, gf4_mul(ey, by))
                    acc = gf4_add(
                        gf4_add(gf4_mul(alpha, t1), gf4_mul(bb, t2)),
                        gf4_add(gf4_mul(gg, t3), gf4_mul(delta, t4)))
                    if acc:
                        good = False
                        break
                if good:
                    sols.append(z)
            gens = []
            for i in range(2):
                for sc in (1, 2):
                    gens.append(_pack(
                        [gf4_mul(sc, dx[i]), gf4_mul(sc, dy[i]),
                         0, 0, 0, 0]))
            for i in range(2):
                for sc in (1, 2):
                    ent = [0] * 6
                    ent[i] = sc
                    ent[2 + i] = gf4_mul(sc, bx)
                    ent[4 + i] = gf4_mul(sc, by)
                    gens.append(_pack(ent))
            for sc in (1, 2):
                gens.append(_pack(
                    [0, 0, gf4_mul(sc, dx[0]), gf4_mul(sc, dx[1]),
                     gf4_mul(sc, dy[0]), gf4_mul(sc, dy[1])]))
            basis = _gf2_basis(gens)
            for z in sorted({_gf2_reduce(z, basis) for z in sols}):
                ex, ey, wx0, wx1, wy0, wy1 = _unpack(z, 6)
                X5 = [[0, 1, 0, ex, 0],
                      [0, 0, 0, dx[0], wx0],
                      [0, 0, 0, dx[1], wx1],
                      [0, 0, 0, 0, bx],
                      [0, 0, 0, 0, 0]]
                Y5 = [[0, 0, 1, ey, 0],
                      [0, 0, 0, dy[0], wy0],
                      [0, 0, 0, dy[1], wy1],
                      [0, 0, 0, 0, by],
                      [0, 0, 0, 0, 0]]
                pairs.append((X5, Y5))
    return pairs


def shape_11111_pairs(subspace, convention):
    """Dim-10 Loewy-5 uniform tower (1,1,1,1,1); needs cutoff >= 5.
    Structure: consecutive scalars s_0..s_3 in P1 (per-layer scalar
    normalization), filtered by the adjacent-pair relation components
    (L_i -> L_{i+2}).  Skips solved hierarchically: t = (t_0,t_1,t_2)
    (L_i -> L_{i+2}) against the 6 linear (i,i+3) conditions, then
    u = (u_0,u_1) (L_i -> L_{i+3}) against the (0,4) conditions
    (linear in u once t is fixed; the t_0*t_2 term rides along), then
    w (L0 -> L4) free.  Each level is coset-reduced modulo the
    GF(2)-span of the transvection shifts that fix the earlier levels
    (over-enumeration across levels is allowed; under-enumeration is
    not)."""
    pairs = []

    def word4(alpha, beta, gamma, delta, px, py, qx, qy):
        return gf4_add(
            gf4_add(gf4_mul(alpha, gf4_mul(px, qx)),
                    gf4_mul(beta, gf4_mul(px, qy))),
            gf4_add(gf4_mul(gamma, gf4_mul(py, qx)),
                    gf4_mul(delta, gf4_mul(py, qy))))

    for tower in itertools.product(PENCIL_POINTS, repeat=4):
        s = list(tower)
        ok = True
        for alpha, beta, gamma, delta in subspace:
            bb, gg = (beta, gamma) if convention == "uv=UV" \
                else (gamma, beta)
            for i in range(3):
                if word4(alpha, bb, gg, delta,
                         s[i][0], s[i][1], s[i + 1][0], s[i + 1][1]):
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        t_sols = []
        for z in range(4096):
            t = [((z >> (4 * i)) & 3, (z >> (4 * i + 2)) & 3)
                 for i in range(3)]
            good = True
            for alpha, beta, gamma, delta in subspace:
                bb, gg = (beta, gamma) if convention == "uv=UV" \
                    else (gamma, beta)
                for i in range(2):
                    acc = gf4_add(
                        word4(alpha, bb, gg, delta,
                              s[i][0], s[i][1],
                              t[i + 1][0], t[i + 1][1]),
                        word4(alpha, bb, gg, delta,
                              t[i][0], t[i][1],
                              s[i + 2][0], s[i + 2][1]))
                    if acc:
                        good = False
                        break
                if not good:
                    break
            if good:
                t_sols.append(z)
        t_gens = []
        for sc in (1, 2):
            for moves in (((0, s[1]),),
                          ((0, s[0]), (1, s[2])),
                          ((1, s[1]), (2, s[3])),
                          ((2, s[2]),)):
                ent = [0] * 6
                for pos, src in moves:
                    ent[2 * pos] = gf4_mul(sc, src[0])
                    ent[2 * pos + 1] = gf4_mul(sc, src[1])
                t_gens.append(_pack(ent))
        t_basis = _gf2_basis(t_gens)
        for z in sorted({_gf2_reduce(z, t_basis) for z in t_sols}):
            t = [((z >> (4 * i)) & 3, (z >> (4 * i + 2)) & 3)
                 for i in range(3)]
            u_sols = []
            for uz in range(256):
                u = [((uz >> (4 * i)) & 3, (uz >> (4 * i + 2)) & 3)
                     for i in range(2)]
                good = True
                for alpha, beta, gamma, delta in subspace:
                    bb, gg = (beta, gamma) if convention == "uv=UV" \
                        else (gamma, beta)
                    acc = gf4_add(
                        gf4_add(
                            word4(alpha, bb, gg, delta,
                                  s[0][0], s[0][1], u[1][0], u[1][1]),
                            word4(alpha, bb, gg, delta,
                                  t[0][0], t[0][1], t[2][0], t[2][1])),
                        word4(alpha, bb, gg, delta,
                              u[0][0], u[0][1], s[3][0], s[3][1]))
                    if acc:
                        good = False
                        break
                if good:
                    u_sols.append(uz)
            u_gens = []
            for sc in (1, 2):
                for moves in (((0, s[2]),),
                              ((0, s[0]), (1, s[3])),
                              ((1, s[1]),)):
                    ent = [0] * 4
                    for pos, src in moves:
                        ent[2 * pos] = gf4_mul(sc, src[0])
                        ent[2 * pos + 1] = gf4_mul(sc, src[1])
                    u_gens.append(_pack(ent))
            u_basis = _gf2_basis(u_gens)
            w_gens = []
            for sc in (1, 2):
                for src in (s[0], s[3]):
                    w_gens.append(_pack([gf4_mul(sc, src[0]),
                                         gf4_mul(sc, src[1])]))
            w_basis = _gf2_basis(w_gens)
            w_reps = sorted({_gf2_reduce(w, w_basis) for w in range(16)})
            for uz in sorted({_gf2_reduce(uz, u_basis)
                              for uz in u_sols}):
                u = [((uz >> (4 * i)) & 3, (uz >> (4 * i + 2)) & 3)
                     for i in range(2)]
                for wz in w_reps:
                    w = (wz & 3, (wz >> 2) & 3)
                    X5 = [[0] * 5 for _ in range(5)]
                    Y5 = [[0] * 5 for _ in range(5)]
                    for i in range(4):
                        X5[i][i + 1] = s[i][0]
                        Y5[i][i + 1] = s[i][1]
                    for i in range(3):
                        X5[i][i + 2] = t[i][0]
                        Y5[i][i + 2] = t[i][1]
                    for i in range(2):
                        X5[i][i + 3] = u[i][0]
                        Y5[i][i + 3] = u[i][1]
                    X5[0][4] = w[0]
                    Y5[0][4] = w[1]
                    pairs.append((X5, Y5))
    return pairs


# ----------------------------------------------------------------- main

def run_algebra(index, subspace, convention, args):
    started = time.perf_counter()
    algebra = build_algebra(subspace, args.cutoff)
    dim = int(algebra.dimension())
    label = "+".join("".join(map(str, v)) for v in subspace)
    if args.shape == "121":
        cands = [candidate_matrices(c)
                 for c in shape_121_candidates(subspace, convention)]
    elif args.shape == "1111":
        cands = shape_1111_pairs(subspace, convention)
    elif args.shape == "112":
        cands = shape_112_pairs(subspace, convention)
    elif args.shape == "212":
        cands = shape_212_pairs(subspace, convention)
    elif args.shape == "221":
        cands = shape_221_pairs(subspace, convention)
    elif args.shape == "2111":
        cands = shape_2111_pairs(subspace, convention)
    elif args.shape == "1211":
        cands = shape_1211_pairs(subspace, convention)
    elif args.shape == "11111":
        cands = shape_11111_pairs(subspace, convention)
    else:
        raise SystemExit(f"unknown shape {args.shape}")
    built = rejected = indec = 0
    rigid = []
    certified = []
    witnesses = []
    kept = []
    for X4, Y4 in cands:
        X8, Y8 = expand_gf4_matrix(X4), expand_gf4_matrix(Y4)
        try:
            m = algebra.module_from_integer_matrices(
                [2 * len(X4)], [("x", X8), ("y", Y8)])
        except Exception:
            rejected += 1
            continue
        built += 1
        if not m.is_indecomposable:
            continue
        indec += 1
        if any(m.isomorphic_to(k) for k in kept):
            continue
        kept.append(m)
        if m.ext1(m).dimension:
            continue
        res = residue_degree(m)
        rigid.append({"X4": X4, "Y4": Y4, "residue": res})
        closure = self_orthogonal_closure(m, args.type_bound,
                                          args.closure_cap)
        if closure.status != "certified":
            continue
        entry = {"X4": X4, "Y4": Y4, "residue": res,
                 "projective": bool(m.is_projective)}
        certified.append(entry)
        if res >= 2 and not m.is_projective:
            witnesses.append(entry)
            print(f"   *** CERTIFIED EXOTIC RIGID shape-{args.shape} "
                  f"module: X4={X4} Y4={Y4} residue {res} on "
                  f"[{index}] {label} — CLAIM-6 BOUNDEDNESS WITNESS ***",
                  flush=True)
    return {
        "algebra_index": index,
        "algebra": label,
        "dimension": dim,
        "candidates": len(cands),
        "engine_rejected": rejected,
        "built": built,
        "indecomposable": indec,
        "distinct_indec": len(kept),
        "ext1_rigid": rigid,
        "certified": certified,
        "witnesses": witnesses,
        "seconds": round(time.perf_counter() - started, 2),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shape", type=str, default="121",
                        choices=["121", "1111", "112", "212", "221",
                                 "2111", "1211", "11111"])
    parser.add_argument("--cutoff", type=int, default=4)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--end", type=int, default=None)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    convention = detect_convention()
    print(f"engine word-composition convention: {convention}", flush=True)

    results = []
    subspaces = degree_two_subspaces()
    print(f"{len(subspaces)} subspace algebras, shape {args.shape}, "
          f"cutoff {args.cutoff}", flush=True)
    for index, subspace in enumerate(subspaces):
        if index < args.start:
            continue
        if args.end is not None and index >= args.end:
            break
        result = run_algebra(index, subspace, convention, args)
        results.append(result)
        print(f"[{index}] {result['algebra']}: dim {result['dimension']} "
              f"cands {result['candidates']} rejected "
              f"{result['engine_rejected']} distinct-indec "
              f"{result['distinct_indec']} rigid {len(result['ext1_rigid'])} "
              f"certified {len(result['certified'])} witnesses "
              f"{len(result['witnesses'])} [{result['seconds']}s]",
              flush=True)
    if args.output:
        args.output.write_text(json.dumps(
            {"engine": "qpa-rust Python binding", "prime": 2,
             "module_side": "right", "shape": args.shape,
             "convention": convention, "cutoff": args.cutoff,
             "results": results}, indent=2, sort_keys=True))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
