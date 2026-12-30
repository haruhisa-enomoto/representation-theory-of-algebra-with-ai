#!/usr/bin/env python3
"""Dim-12 exotic-rigid frontier: uniform extension sweep over GF(4).

Claim 17 (simple-top exclusion) forces every open dim-12 exotic
candidate X (GF(4)-dim 6) to have top S^{L1} with L1 >= 2, hence
W = X·rad has GF(4)-dim m = 6 - L1 <= 4.  X is then an extension
0 -> W -> X -> S^{L1} -> 0 with matrices in block form
  M_g = [[0, C_g], [0, W_g]]   (g = x, y)
and for every defining relation r = sum of words w (coefficients in
GF(2)), the W-block vanishes because W is a module, while the top
block is  sum_w C_{first(w)} · W_{rest(w)} = 0  — LINEAR in
(C_x, C_y), and identical on each of the L1 rows.  So the valid row
pairs (c_x, c_y) in GF(4)^{2m} form a linear space V_sol, and
candidates modulo top-GL_{L1} are exactly the L1-dimensional
subspaces of V_sol (rank < L1 splits off a simple summand), which we
enumerate canonically by reduced row-echelon forms.  Top-exactness
(X·rad = W, i.e. the C-rows span top(W) mod W·rad) is a rank filter.

This covers EVERY Loewy shape with top >= 2 at once — no per-shape
case analysis; cutoff-impossible shapes die inside the linear system
automatically.  W ranges over all iso classes of dim-m modules =
direct sums of enumerated indecomposables of dim <= 4; semisimple W
is skipped (Loewy-2 extensions are pencil-dead by claim 13(c)).

Survivors (Ext1-rigid, indecomposable, non-proj-inj) get the claim-13
sigma filter: X != X^sigma and gamma^1 = Ext^1(X, X^sigma) = 0 means
res X is an exotic Ext1-rigid GF(2)-module of dim 12; all-degree
certification of such a hit is the claim-6 counterexample.

Every candidate is validated by the engine's checked constructor
(returns None on relation failure — counted, must stay 0).
"""

from __future__ import annotations

import argparse
import importlib.util
import itertools
import json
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
    "gf4_frontier",
    Path(__file__).with_name("gf4-exotic-frontier-scan-python-qpa.py"))
_frontier = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_frontier)

# GF(4) as ints 0,1,2,3 = 0, 1, z, z^2 = 1+z  (Conway x^2 + x + 1)
MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
STR_TO_INT = {"0": 0, "1": 1, "z": 2, "1+z": 3, "z+1": 3}


def mat_mul(A, B):
    n, k, m = len(A), len(B), len(B[0])
    return [[_dot(A[i], [B[t][j] for t in range(k)])
             for j in range(m)] for i in range(n)]


def _dot(u, v):
    acc = 0
    for a, b in zip(u, v):
        acc ^= MUL[a][b]
    return acc


def mat_add(A, B):
    return [[a ^ b for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]


def rref(rows):
    """Reduced row-echelon form over GF(4); returns (rref_rows, pivots)."""
    rows = [list(r) for r in rows if any(r)]
    m = len(rows[0]) if rows else 0
    out, pivots = [], []
    col = 0
    while rows and col < m:
        piv = next((i for i, r in enumerate(rows) if r[col]), None)
        if piv is None:
            col += 1
            continue
        row = rows.pop(piv)
        inv = next(c for c in range(1, 4) if MUL[row[col]][c] == 1)
        row = [MUL[inv][e] for e in row]
        for i, r in enumerate(rows):
            if r[col]:
                rows[i] = [a ^ MUL[r[col]][b] for a, b in zip(r, row)]
        for i, r in enumerate(out):
            if r[col]:
                out[i] = [a ^ MUL[r[col]][b] for a, b in zip(r, row)]
        out.append(row)
        pivots.append(col)
        col += 1
        rows = [r for r in rows if any(r)]
    return out, pivots


def kernel(mat_rows, width):
    """Basis of {v : v · M = 0} for M given as list of rows (width cols).
    Unknown v has len(mat_rows) entries; i.e. left null space of M."""
    if not mat_rows:
        return [[1 if i == j else 0 for j in range(width)]
                for i in range(width)]  # unused branch guard
    n = len(mat_rows)
    # transpose: solve M^T v^T = 0 -> right kernel of the row space
    cols = [[mat_rows[i][j] for i in range(n)] for j in range(len(mat_rows[0]))]
    red, pivots = rref(cols)
    free = [j for j in range(n) if j not in pivots]
    basis = []
    for f in free:
        v = [0] * n
        v[f] = 1
        for r, p in zip(red, pivots):
            v[p] = MUL[r[f]][1] and r[f]  # v[p] = r[f] (char-2 negate = id)
            v[p] = r[f]
        basis.append(v)
    return basis


def rank(rows):
    return len(rref(rows)[0])


def rref_subspaces(basis_dim, sub_dim):
    """All RREF matrices of shape sub_dim x basis_dim over GF(4) —
    canonical reps of the Grassmannian Gr(sub_dim, GF(4)^basis_dim)."""
    for pivots in itertools.combinations(range(basis_dim), sub_dim):
        free_positions = []
        for i, p in enumerate(pivots):
            for j in range(p + 1, basis_dim):
                if j not in pivots:
                    free_positions.append((i, j))
        for values in itertools.product(range(4),
                                        repeat=len(free_positions)):
            M = [[0] * basis_dim for _ in range(sub_dim)]
            for i, p in enumerate(pivots):
                M[i][p] = 1
            for (i, j), v in zip(free_positions, values):
                M[i][j] = v
            yield M


def int_matrices(module):
    return [[[STR_TO_INT[str(e)] for e in row] for row in mat]
            for mat in module.arrow_matrices]


def layer_profile(mx, my):
    """Radical layer dims of the module given by int matrices."""
    n = len(mx)
    current = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    dims = [n]
    while True:
        image = [ [e for e in row] for row in mat_mul(current, mx)]
        image += [[e for e in row] for row in mat_mul(current, my)]
        red, _ = rref(image)
        if not red:
            break
        dims.append(len(red))
        current = red
    return tuple(dims[i] - dims[i + 1] for i in range(len(dims) - 1)) + \
        (dims[-1],)


def endo_ring(wx, wy, m):
    """Basis of End(W) = {E : E·W_g = W_g·E} over GF(4), solved as a
    left-kernel system in the m*m entries of E."""
    cols = []
    for wg in (wx, wy):
        # (E·wg - wg·E)[a][b] = sum_c E[a][c] wg[c][b] - wg[a][c] E[c][b]
        for a in range(m):
            for b in range(m):
                col = [0] * (m * m)
                for c in range(m):
                    col[a * m + c] ^= wg[c][b]
                    col[c * m + b] ^= wg[a][c]
                cols.append(col)
    big = [[cols[j][i] for j in range(len(cols))] for i in range(m * m)]
    basis = kernel(big, m * m)
    return [[row[i * m:(i + 1) * m] for i in range(m)] for row in basis]


def unit_generators(wx, wy, m):
    """Invertible elements of End(W) generating a (safe sub)group of
    Aut(W): id + a·e and a·id + b·e over the endo basis."""
    ident = [[1 if i == j else 0 for j in range(m)] for i in range(m)]
    gens = []
    seen = set()
    for e in endo_ring(wx, wy, m):
        for a in range(1, 4):
            for base in (None, 1, 2, 3):
                E = [[(MUL[base][ident[i][j]] if base else 0) ^
                      MUL[a][e[i][j]] for j in range(m)]
                     for i in range(m)]
                key = tuple(tuple(r) for r in E)
                if key in seen or rank(E) != m:
                    continue
                seen.add(key)
                gens.append(E)
    return gens


def solve_coords(rows, vec):
    """x with x·rows = vec over GF(4), or None if vec not in the span."""
    n = len(rows)
    m2 = len(vec)
    ech = []  # (lead_col, normalized augmented row)
    for i, r in enumerate(rows):
        aug = list(r) + [1 if j == i else 0 for j in range(n)]
        for lead, er in ech:
            if aug[lead]:
                f = aug[lead]
                aug = [a ^ MUL[f][b] for a, b in zip(aug, er)]
        lead = next((c for c in range(m2) if aug[c]), None)
        if lead is None:
            continue
        inv = next(c for c in range(1, 4) if MUL[aug[lead]][c] == 1)
        aug = [MUL[inv][e] for e in aug]
        ech.append((lead, aug))
    t = list(vec) + [0] * n
    for lead, er in ech:
        if t[lead]:
            f = t[lead]
            t = [a ^ MUL[f][b] for a, b in zip(t, er)]
    if any(t[:m2]):
        return None
    return t[m2:]


def quotient_actions(gens, bred, qbasis, m):
    """Action matrices of unit generators on Ext¹-coordinates."""
    span_rows = [list(r) for r in bred] + [list(v) for v in qbasis]
    q = len(qbasis)
    actions = []
    seen = {tuple(tuple([1 if i == j else 0 for j in range(q)])
                  for i in range(q))}
    for E in gens:
        rows = []
        ok = True
        for v in qbasis:
            img = mat_mul([v[:m]], E)[0] + mat_mul([v[m:]], E)[0]
            coords = solve_coords(span_rows, img)
            if coords is None:
                ok = False
                break
            rows.append(coords[len(bred):])
        if not ok:
            continue
        key = tuple(tuple(r) for r in rows)
        if key in seen:
            continue
        seen.add(key)
        actions.append(rows)
    return actions


def orbit_representatives(q, L1, actions):
    """One RREF rep per orbit of the generated group on Gr(L1, q)."""
    seen = set()
    reps = []
    for sub in rref_subspaces(q, L1):
        k0 = tuple(tuple(r) for r in sub)
        if k0 in seen:
            continue
        reps.append(sub)
        seen.add(k0)
        frontier = [sub]
        while frontier:
            p = frontier.pop()
            for Eq in actions:
                img, _ = rref(mat_mul(p, Eq))
                kk = tuple(tuple(r) for r in img)
                if kk not in seen:
                    seen.add(kk)
                    frontier.append(img)
    return reps


def relation_words(subspace, cutoff):
    """Host relations as lists of words over 'x','y' (GF(2) coeffs)."""
    quad = ["xx", "xy", "yx", "yy"]
    rels = []
    for vec in subspace:
        rels.append([w for c, w in zip(vec, quad) if c])
    for word in itertools.product("xy", repeat=cutoff):
        rels.append(["".join(word)])
    return rels


def word_matrix(word, wx, wy, m):
    M = [[1 if i == j else 0 for j in range(m)] for i in range(m)]
    for ch in word:
        M = mat_mul(M, wx if ch == "x" else wy)
    return M


def solve_row_space(rels, wx, wy, m):
    """V_sol = {(c_x | c_y) in GF4^{2m} : all relation rows vanish}."""
    blocks = []  # columns of the big constraint matrix, grouped
    for rel in rels:
        rx = [[0] * m for _ in range(m)]
        ry = [[0] * m for _ in range(m)]
        for w in rel:
            rest = word_matrix(w[1:], wx, wy, m)
            if w[0] == "x":
                rx = mat_add(rx, rest)
            else:
                ry = mat_add(ry, rest)
        # constraint: c_x · rx + c_y · ry = 0  -> stack [[rx], [ry]]
        blocks.append([rx[i] + [] for i in range(m)] +
                      [ry[i] + [] for i in range(m)])
    # big matrix: 2m rows, m * #rels cols
    big = [[] for _ in range(2 * m)]
    for blk in blocks:
        for i in range(2 * m):
            big[i].extend(blk[i])
    if not big[0]:
        return [[1 if i == j else 0 for j in range(2 * m)]
                for i in range(2 * m)]
    return kernel(big, 2 * m)


def run_host(index, subspace, args):
    started = time.perf_counter()

    def stamp():
        return f"[{round(time.perf_counter() - started, 1)}s]"

    label = "+".join("".join(str(c) for c in v) for v in subspace)
    field, alg = _frontier.build_algebra_gf4(subspace, args.cutoff)
    dim = alg.dimension()
    if dim is None or int(dim) <= 3:
        print(f"#{index} {label}: protected/degenerate, skipped",
              flush=True)
        return {"algebra": label, "status": "protected"}
    dim = int(dim)
    projs = alg.indecomposable_projectives()
    if all(p.is_injective for p in projs):
        print(f"#{index} {label}: self-injective, protected (claim 11)",
              flush=True)
        return {"algebra": label, "dimension": dim,
                "status": "self-injective, protected"}
    QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    indecs = QA.all_indec_modules_of_length_at_most(4)
    print(f"#{index} {label}: dim {dim}, {len(indecs)} indecs <= 4 "
          f"{stamp()}", flush=True)
    ind_mats = [int_matrices(m) for m in indecs]
    ind_dims = [int(m.dimension) for m in indecs]
    rels = relation_words(subspace, args.cutoff)
    scalars = [field.element(0), field.element(1)]
    w = field.primitive_element() if callable(
        getattr(field, "primitive_element", None)) \
        else field.primitive_element
    scalars += [w, field.frobenius(w, 1)]

    # W-list: multisets of indecs with total dim in {2, 3, 4}
    w_list = []
    for size in (1, 2, 3, 4):
        for combo in itertools.combinations_with_replacement(
                range(len(indecs)), size):
            total = sum(ind_dims[i] for i in combo)
            if total not in (2, 3, 4):
                continue
            m = total
            wx = [[0] * m for _ in range(m)]
            wy = [[0] * m for _ in range(m)]
            off = 0
            for i in combo:
                d = ind_dims[i]
                for a in range(d):
                    for b in range(d):
                        wx[off + a][off + b] = ind_mats[i][0][a][b]
                        wy[off + a][off + b] = ind_mats[i][1][a][b]
                off += d
            # skip semisimple W (Loewy-2 extensions are pencil-dead)
            if not any(any(r) for r in wx) and \
               not any(any(r) for r in wy):
                continue
            w_list.append((combo, m, wx, wy))
    print(f"#{index} {label}: {len(w_list)} W-modules {stamp()}",
          flush=True)

    candidates = 0
    rejects = 0
    rigid_mods = []
    capped = []
    shape_counts = {}
    for w_index, (combo, m, wx, wy) in enumerate(w_list):
        L1 = 6 - m
        vsol = solve_row_space(rels, wx, wy, m)
        s = len(vsol)
        if s < L1:
            continue
        # top(W) projection: quotient by W·rad = row space of wx, wy
        wr, _ = rref([row for row in wx] + [row for row in wy])
        # coboundaries B = {(w·W_x | w·W_y)}: changing the lift of a
        # top vector by w shifts its cocycle row by exactly this, and
        # a row inside B splits off a simple summand.  The candidate
        # space is Gr(L1, V_sol / B) = Gr(L1, Ext¹(S, W)).
        bred, _ = rref([wx[i] + wy[i] for i in range(m)])
        qbasis = []
        stack = [row[:] for row in bred]
        for v in vsol:
            if rank(stack + [v]) > len(rref(stack)[0]):
                qbasis.append(v)
                stack.append(v)
        q = len(qbasis)
        if q < L1:
            continue
        est = sum(4 ** sum(1 for i, p in enumerate(piv)
                           for j in range(p + 1, q) if j not in piv)
                  for piv in itertools.combinations(range(q), L1))
        if est > args.w_cap:
            capped.append({"W": list(combo), "q": q, "est": est})
            print(f"#{index} {label}: W {combo} CAPPED (q={q}, "
                  f"est {est} > {args.w_cap}) {stamp()}", flush=True)
            continue
        if est > args.orbit_threshold:
            gens = unit_generators(wx, wy, m)
            actions = quotient_actions(gens, bred, qbasis, m)
            subs = orbit_representatives(q, L1, actions)
            print(f"#{index} {label}: W {w_index + 1}/{len(w_list)} "
                  f"{combo} q={q} est={est} -> {len(subs)} orbit reps "
                  f"({len(actions)} actions) (cand so far {candidates}) "
                  f"{stamp()}", flush=True)
        else:
            subs = rref_subspaces(q, L1)
            if w_index % 50 == 0:
                print(f"#{index} {label}: W {w_index + 1}/{len(w_list)} "
                      f"{combo} q={q} est={est} "
                      f"(cand so far {candidates}) {stamp()}", flush=True)
        for sub in subs:
            # rows of C = sub · qbasis  (L1 x 2m)
            crows = mat_mul(sub, qbasis)
            cx = [r[:m] for r in crows]
            cy = [r[m:] for r in crows]
            # top-exactness: C-rows + W·rad span W
            span = [row for row in cx] + [row for row in cy] + \
                [row for row in wr]
            if rank(span) != m:
                continue
            candidates += 1
            mx = [[0] * 6 for _ in range(6)]
            my = [[0] * 6 for _ in range(6)]
            for i in range(L1):
                for j in range(m):
                    mx[i][L1 + j] = cx[i][j]
                    my[i][L1 + j] = cy[i][j]
            for a in range(m):
                for b in range(m):
                    mx[L1 + a][L1 + b] = wx[a][b]
                    my[L1 + a][L1 + b] = wy[a][b]
            shape = layer_profile(mx, my)
            shape_counts[shape] = shape_counts.get(shape, 0) + 1
            if args.dry_run:
                continue
            sx = [[scalars[e] for e in row] for row in mx]
            sy = [[scalars[e] for e in row] for row in my]
            M = QA.right_module_over_path_algebra_with_dimensions(
                [6], [("x", sx), ("y", sy)])
            if M is None:
                rejects += 1
                continue
            if M.ext1(M).dimension:
                continue
            if M.is_projective or M.is_injective:
                continue
            if len(indecomposable_summands(M)) != 1:
                continue
            if any(M.isomorphic_to(o) for o in rigid_mods):
                continue
            rigid_mods.append(M)
            print(f"#{index} {label}: RIGID indec shape {shape} "
                  f"W {combo} {stamp()}", flush=True)
    print(f"#{index} {label}: {candidates} candidates, {rejects} "
          f"constructor rejects, {len(rigid_mods)} rigid indec "
          f"{stamp()}", flush=True)

    sigma_invariant = 0
    exotic = []
    for M in rigid_mods:
        Mt = _frontier.frobenius_twist(field, QA, M)
        if M.isomorphic_to(Mt):
            sigma_invariant += 1
            continue
        gamma1 = M.ext1(Mt).dimension
        exotic.append(int(gamma1))
        print(f"#{index} {label}: EXOTIC rigid dim-6 γ¹ = {gamma1} "
              f"{stamp()}", flush=True)
        if gamma1:
            continue
        print(f"#{index} {label}: *** γ¹ = 0 HIT — certifying *** "
              f"{stamp()}", flush=True)
        cm = self_orthogonal_closure(M, args.type_bound, args.closure_cap)
        cmt = self_orthogonal_closure(Mt, args.type_bound,
                                      args.closure_cap)
        print(f"#{index} {label}: closures {cm.status} / {cmt.status} "
              f"{stamp()}", flush=True)
        if cm.status == "certified" and cmt.status == "certified":
            if mutually_orthogonal(M, cm, Mt, cmt):
                print(f"*** WITNESS: exotic all-degree self-orthogonal "
                      f"dim-6 module, host {label} cutoff {args.cutoff} "
                      f"— claim 6 gives a BOUNDEDNESS COUNTEREXAMPLE "
                      f"***", flush=True)
    return {
        "algebra": label, "dimension": dim, "status": "scanned",
        "indecs_le_4": len(indecs), "w_modules": len(w_list),
        "candidates": candidates, "constructor_rejects": rejects,
        "shape_counts": {"-".join(map(str, k)): v
                         for k, v in sorted(shape_counts.items())},
        "rigid_indec": len(rigid_mods),
        "sigma_invariant": sigma_invariant,
        "exotic_gamma1": exotic,
        "capped_W": capped,
        "seconds": round(time.perf_counter() - started, 1),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cutoff", type=int, default=4)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--end", type=int, default=None)
    parser.add_argument("--w-cap", type=int, default=200000,
                        help="max Grassmannian size per (host, W)")
    parser.add_argument("--dry-run", action="store_true",
                        help="count candidates and shapes only, no qpa "
                             "rigidity testing")
    parser.add_argument("--orbit-threshold", type=int, default=2000,
                        help="Grassmannian size above which Aut(W)-orbit "
                             "reduction (safe subgroup) is applied")
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    subspaces = _frontier.degree_two_subspaces()
    end = args.end if args.end is not None else len(subspaces)
    print(f"{len(subspaces)} canonical subspaces; dim-12 extension "
          f"sweep [{args.start}, {end}) cutoff {args.cutoff}",
          flush=True)
    results = [run_host(i, subspaces[i], args)
               for i in range(args.start, end)]
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps({
            "scan": "dim-12 exotic frontier via extension framework "
                    "(claim 17 reduction)",
            "engine": "qpa python (rust port), GF(4)",
            "cutoff": args.cutoff,
            "host_range": [args.start, end],
            "results": results,
        }, indent=1))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
