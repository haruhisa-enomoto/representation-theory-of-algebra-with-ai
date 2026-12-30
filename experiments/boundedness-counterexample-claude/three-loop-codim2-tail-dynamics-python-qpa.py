#!/usr/bin/env python3
"""Codim-2 periodic-tail hunt via the syzygy subspace dynamics.

Claim 20's machinery: over Λ = GF(2)<x,y,z>/(ker Q + rad³) with
b = dim J² = 2 (the critical line a = b + 1), an all-degree
self-orthogonal non-proj-inj module must have an infinite
socle-tight syzygy tail.  Syzygies are full preimages of subspaces
U ⊆ V^t (V = J/J², t = previous top), socle-tightness means
(a) U ∩ V₀^t = 0 and (b) U·V = W^t, and the tail evolves by the
explicit linear dynamics U ↦ ker Φ_U.  Top dims obey
t_{i+1} = 3t_i − 2t_{i-1}, whose positive solutions are constant or
exponential — so BOUNDED tails are exactly the eventually-periodic
ones, and every periodic tail is a cycle of the constant-t dynamics.

This script, per codim-2 host and per t in {1, 2}:
 1. builds the dynamics on canonical states (U up to the GL_t(GF(2))
    cover-basis action), restricted to admissible states (a)+(b);
 2. finds all cycles — each cycle state names an explicit candidate
    module M = preimage(U) of dimension 3t whose syzygies never
    develop simple summands (Lemma-A-immune);
 3. realizes each cycle module in qpa, tests Ext¹(M, M), and runs
    the syzygy-closure certifier (termination is guaranteed: the
    closure is the cycle).

A certified module with exotic End-residue, or two mutually
orthogonal certified modules, is a boundedness counterexample.
Empty result = the bounded-Betti sector of codim-2 is closed at
that t; growing tails (complexity ≥ 2) remain open.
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

import importlib.util  # noqa: E402

_here = Path(__file__)
_spec = importlib.util.spec_from_file_location(
    "three_loop_hunt",
    _here.with_name("three-loop-subspace-local-hunt-python-qpa.py"))
_hunt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_hunt)

GENS = "xyz"


def form_matrix(v):
    B = _hunt.intform(v)
    return [list(r) for r in B]


def mu_maps(forms):
    """mu(u, w) = (u^T B1 w, u^T B2 w) for u, w in GF(2)^3."""
    B = [form_matrix(v) for v in forms]

    def mu(u, w):
        out = []
        for Bi in B:
            s = 0
            for i in range(3):
                for j in range(3):
                    s ^= u[i] & Bi[i][j] & w[j]
            out.append(s)
        return tuple(out)
    return mu


def bits3(n):
    return [(n >> 2) & 1, (n >> 1) & 1, n & 1]


def v0_set(mu):
    """Nonzero v with mu(v, -) = 0 (module side of the pairing)."""
    out = set()
    for n in range(1, 8):
        u = bits3(n)
        if all(mu(u, bits3(m)) == (0, 0) for m in (4, 2, 1)):
            out.add(n)
    return out


def span_elems(gens_, width):
    vecs = set()
    for coeffs in itertools.product((0, 1), repeat=len(gens_)):
        v = 0
        for c, g in zip(coeffs, gens_):
            if c:
                v ^= g
        if v:
            vecs.add(v)
    return tuple(sorted(vecs))


def rref_pairs(width):
    """All 2-dim subspaces of GF(2)^width, one RREF basis each."""
    for p1, p2 in itertools.combinations(range(width), 2):
        free1 = [c for c in range(width) if c > p1 and c != p2]
        free2 = [c for c in range(width) if c > p2]
        for b1 in itertools.product((0, 1), repeat=len(free1)):
            r1 = 1 << (width - 1 - p1)
            for c, bb in zip(free1, b1):
                if bb:
                    r1 |= 1 << (width - 1 - c)
            for b2 in itertools.product((0, 1), repeat=len(free2)):
                r2 = 1 << (width - 1 - p2)
                for c, bb in zip(free2, b2):
                    if bb:
                        r2 |= 1 << (width - 1 - c)
                yield (r1, r2)


GL2 = [((1, 0), (0, 1)), ((0, 1), (1, 0)), ((1, 1), (0, 1)),
       ((1, 0), (1, 1)), ((0, 1), (1, 1)), ((1, 1), (1, 0))]


def act_gl2(g, elem6):
    """GL2 on V ⊗ k²: elem6 = (v1:bits 5..3, v2:bits 2..0)."""
    v1, v2 = elem6 >> 3, elem6 & 7
    w1 = (v1 if g[0][0] else 0) ^ (v2 if g[0][1] else 0)
    w2 = (v1 if g[1][0] else 0) ^ (v2 if g[1][1] else 0)
    return (w1 << 3) | w2


def canon2(key):
    """Canonical form of a 2-dim subspace key under GL2."""
    best = key
    for g in GL2:
        cand = tuple(sorted(act_gl2(g, e) for e in key))
        if cand < best:
            best = cand
    return best


def kernel_pairs(rows, width):
    """Nonzero kernel elements (as ints) of the GF(2) row matrix."""
    basis = _hunt.kernel_basis_gf2(rows, width)
    ints = []
    for v in basis:
        n = 0
        for bit in v:
            n = (n << 1) | bit
        ints.append(n)
    return ints


def dyn_t1(mu, v0):
    """t = 1 dynamics: v -> ker mu(v, -), on admissible lines."""
    nxt = {}
    for n in range(1, 8):
        if n in v0:
            continue
        u = bits3(n)
        rows = []
        for i in range(2):
            rows.append([mu(u, bits3(m))[i] for m in (4, 2, 1)])
        ker = kernel_pairs(rows, 3)
        if len(ker) != 1:      # rank < 2: condition (b) fails
            continue
        nxt[n] = ker[0]
    return nxt


def dyn_t2(mu, v0):
    """t = 2 dynamics on canonical 2-dim U ⊆ V², admissible only."""
    v0sq = {(_a << 3) | _b for _a in (v0 | {0}) for _b in (v0 | {0})}
    v0sq.discard(0)
    nxt = {}
    seen = set()
    for r1, r2 in rref_pairs(6):
        key = span_elems((r1, r2), 6)
        ckey = canon2(key)
        if ckey in seen:
            continue
        seen.add(ckey)
        if any(e in v0sq for e in ckey):
            continue                      # (a) fails
        # any two distinct nonzero elements of a 2-dim GF(2) space
        # are independent
        x1, x2 = ckey[0], ckey[1]
        # Phi: V^2 (6 cols) -> W^2 (4 rows)
        rows = [[0] * 6 for _ in range(4)]
        for j, xj in enumerate((x1, x2)):
            xc = (bits3(xj >> 3), bits3(xj & 7))
            for lam_i, lam_bit in enumerate((4, 2, 1)):
                lam = bits3(lam_bit)
                col = 3 * j + lam_i
                for c in range(2):
                    w = mu(xc[c], lam)
                    rows[2 * c + 0][col] = w[0]
                    rows[2 * c + 1][col] = w[1]
        ker = kernel_pairs(rows, 6)
        if len(ker) != 2:                 # rank != 4: (b) fails
            continue
        kkey = canon2(span_elems(tuple(ker), 6))
        nxt[ckey] = kkey
    return nxt


def find_cycles(nxt):
    """States on cycles of the partial map nxt (dead ends dropped)."""
    on_cycle = set()
    for start in nxt:
        path = []
        pos = {}
        s = start
        while s in nxt and s not in pos:
            pos[s] = len(path)
            path.append(s)
            s = nxt[s]
        if s in pos:
            on_cycle.update(path[pos[s]:])
    cycles = []
    left = set(on_cycle)
    while left:
        s = next(iter(left))
        cyc = [s]
        cur = nxt[s]
        while cur != s:
            cyc.append(cur)
            cur = nxt[cur]
        cycles.append(cyc)
        left -= set(cyc)
    return cycles


def build_module(QA, field, mu, t, state):
    """Realize preimage(U) as a qpa module of dim 3t: basis =
    t top lifts + (W = GF(2)²) per copy; generators act by mu."""
    if t == 1:
        xs = [(bits3(state),)]           # one generator, one copy
    else:
        basis = [e for e in state]
        x1 = basis[0]
        x2 = next(e for e in basis[1:])
        xs = [(bits3(x1 >> 3), bits3(x1 & 7)),
              (bits3(x2 >> 3), bits3(x2 & 7))]
    u = len(xs)
    dim = u + 2 * t
    zero, one = field.element(0), field.element(1)
    actions = []
    for g_i, g in enumerate(GENS):
        vg = bits3(4 >> g_i)             # x=100, y=010, z=001
        M = [[zero] * dim for _ in range(dim)]
        for j, xj in enumerate(xs):
            for c in range(t):
                w = mu(xj[c], vg)
                if w[0]:
                    M[j][u + 2 * c + 0] = one
                if w[1]:
                    M[j][u + 2 * c + 1] = one
        actions.append((g, M))
    return QA.right_module_over_path_algebra_with_dimensions(
        [dim], actions)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--classes-cache", type=Path, required=True)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--end", type=int, default=None)
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    started = time.perf_counter()

    def stamp():
        return f"[{round(time.perf_counter() - started, 1)}s]"

    classes = [(tuple(c), s) for c, s in
               json.loads(args.classes_cache.read_text())]
    end = args.end if args.end is not None else len(classes)
    results = []
    totals = {"admissible_t1": 0, "cycles_t1": 0, "admissible_t2": 0,
              "cycles_t2": 0, "candidates": 0, "rigid": 0,
              "certified": 0, "edges": 0}
    for index in range(args.start, end):
        span, orbit_size = classes[index]
        label = "-".join(f"{v:03x}" for v in sorted(span))
        forms = []
        rows_seen = []
        for v in sorted(span):
            cand = rows_seen + [[(v >> (8 - 3 * i - j)) & 1
                                 for i in range(3) for j in range(3)]]
            if len(_hunt.kernel_basis_gf2(cand, 9)) == 9 - len(cand):
                rows_seen = cand
                forms.append(v)
        mu = mu_maps(forms)
        v0 = v0_set(mu)
        n1 = dyn_t1(mu, v0)
        c1 = find_cycles(n1)
        n2 = dyn_t2(mu, v0)
        c2 = find_cycles(n2)
        totals["admissible_t1"] += len(n1)
        totals["cycles_t1"] += len(c1)
        totals["admissible_t2"] += len(n2)
        totals["cycles_t2"] += len(c2)
        rec = {"span": label, "orbit_size": orbit_size,
               "dim_v0": len(v0 | {0}).bit_length() - 1,
               "admissible": {"t1": len(n1), "t2": len(n2)},
               "cycles": {"t1": [len(c) for c in c1],
                          "t2": [len(c) for c in c2]},
               "candidates": []}
        cand_states = [(1, s) for cyc in c1 for s in cyc] + \
                      [(2, s) for cyc in c2 for s in cyc]
        if cand_states:
            field, alg = _hunt.build_host(forms)
            QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
            certified = []
            for t, state in cand_states:
                totals["candidates"] += 1
                m = build_module(QA, field, mu, t, state)
                if m is None:
                    print(f"#{index} {label}: t={t} state {state} "
                          f"RELATION VIOLATION (bug) {stamp()}",
                          flush=True)
                    rec["candidates"].append(
                        {"t": t, "state": str(state),
                         "status": "relation-violation"})
                    continue
                e1 = int(m.ext1(m).dimension)
                entry = {"t": t, "state": str(state), "dim": 3 * t,
                         "ext1": e1}
                if e1 == 0:
                    totals["rigid"] += 1
                    closure = self_orthogonal_closure(
                        m, args.type_bound, args.closure_cap)
                    entry["closure"] = closure.status
                    if closure.status == "certified":
                        totals["certified"] += 1
                        endo = m.endomorphism_algebra()
                        deg = (int(endo.dimension())
                               - int(endo.radical_dimension()))
                        entry["residue_degree"] = deg
                        certified.append((m, closure))
                        print(f"#{index} {label}: t={t} CERTIFIED "
                              f"dim {3*t} residue-deg {deg}"
                              f"{' EXOTIC' if deg > 1 else ''} "
                              f"{stamp()}", flush=True)
                        if deg > 1:
                            print(f"*** EXOTIC certified cycle module "
                                  f"on {label} — BOUNDEDNESS "
                                  f"COUNTEREXAMPLE (claim 6) ***",
                                  flush=True)
                rec["candidates"].append(entry)
            for (m1, cl1), (m2, cl2) in \
                    itertools.combinations(certified, 2):
                if m1.isomorphic_to(m2):
                    continue
                if mutually_orthogonal(m1, cl1, m2, cl2):
                    totals["edges"] += 1
                    print(f"*** PAIR EDGE on {label} — BOUNDEDNESS "
                          f"COUNTEREXAMPLE ***", flush=True)
        if rec["cycles"]["t1"] or rec["cycles"]["t2"]:
            print(f"#{index} {label}: adm t1={len(n1)} t2={len(n2)}, "
                  f"cycles t1={rec['cycles']['t1']} "
                  f"t2={rec['cycles']['t2']} {stamp()}", flush=True)
        results.append(rec)
    print(f"TAIL DYNAMICS TOTALS: {totals} {stamp()}", flush=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps({
            "scan": "3-loop codim-2 periodic-tail hunt (t = 1, 2)",
            "class_range": [args.start, end],
            "totals": totals,
            "results": results,
            "seconds": round(time.perf_counter() - started, 1),
        }, indent=1))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
