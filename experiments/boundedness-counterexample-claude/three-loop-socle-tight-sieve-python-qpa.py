#!/usr/bin/env python3
"""Socle-tight forward-orbit sieve over low-top tail levels.

Claim 20's tail machinery: for a NON-INJECTIVE all-degree rigid
non-proj-inj module M over a 3-loop host, every syzygy Ω^i M
(i ≥ 1) must be socle-tight (else Lemma A: a simple summand S in
Ω^i M gives Ext^{i+1}(M, M) ⊇ Ext¹(S, M) ≠ 0; note this argument
does NOT constrain the injective DΛ).  From level 2 on, syzygies
are full preimages of subspaces U ⊆ V^T (T = previous top), and
the tail evolves by the deterministic dynamics U ↦ ker Φ_U;
socle-tightness at a level is exactly admissibility:
(a) U ∩ V₀^T = 0 and (b) U·V = W^T.

This sieve enumerates ALL states at tail levels of top T ∈ {1, 2}
(u = dim U from 1 to 3T, GL_T-canonicalized at T = 2) on every
open host, and runs each forward orbit until death or --max-steps.
An empty survivor set proves: no everlasting socle-tight tail ever
passes through a level with top ≤ 2 — in particular every rigid
candidate whose module or any syzygy has top ≤ 2 is excluded.
For T = 2 states the module M = P²/preimage(U) (dim 8 − u, LL ≤ 2)
realizes the state as a concrete candidate; survivors are realized
in qpa and tested (Ext¹, injectivity, closure certification).

Validation mode (--validate) cross-checks the dynamics against the
qpa engine on sampled states: syzygy dimensions must equal
u_i + b·u_{i-1} while the sieve says alive, and the first dead
level must decompose with a simple (dim-1) summand.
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
    self_orthogonal_closure,
)

_here = Path(__file__)
_spec = importlib.util.spec_from_file_location(
    "three_loop_hunt",
    _here.with_name("three-loop-subspace-local-hunt-python-qpa.py"))
_hunt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_hunt)

_tspec = importlib.util.spec_from_file_location(
    "three_loop_tail",
    _here.with_name("three-loop-codim2-tail-dynamics-python-qpa.py"))
_tail = importlib.util.module_from_spec(_tspec)
_tspec.loader.exec_module(_tail)

GENS = "xyz"
CODIM1_OPEN = [0x001, 0x002, 0x00a, 0x00b, 0x00c, 0x013, 0x014]


def v0_basis(mu):
    """Basis (3-bit ints) of V₀ = {v : μ(v, −) = 0}."""
    # columns indexed by v-bits; rows by (form, lambda)
    mat = []
    for m in (4, 2, 1):
        lam = _tail.bits3(m)
        probe = [mu(_tail.bits3(4 >> k), lam) for k in range(3)]
        width = len(probe[0])
        for c in range(width):
            mat.append([probe[k][c] for k in range(3)])
    basis = _hunt.kernel_basis_gf2(mat, 3)
    return [(v[0] << 2) | (v[1] << 1) | v[2] for v in basis]


def rref_subspaces(width, u):
    """One RREF basis (tuple of ints) per u-dim subspace of
    GF(2)^width."""
    for pivots in itertools.combinations(range(width), u):
        frees = [[c for c in range(width)
                  if c > pivots[i] and c not in pivots]
                 for i in range(u)]
        slots = [(i, c) for i in range(u) for c in frees[i]]
        for bits in itertools.product((0, 1), repeat=len(slots)):
            rows = [1 << (width - 1 - pivots[i]) for i in range(u)]
            for (i, c), b in zip(slots, bits):
                if b:
                    rows[i] |= 1 << (width - 1 - c)
            yield tuple(rows)


def span_key(basis):
    vecs = set()
    for coeffs in itertools.product((0, 1), repeat=len(basis)):
        v = 0
        for c, g in zip(coeffs, basis):
            if c:
                v ^= g
        if v:
            vecs.add(v)
    return tuple(sorted(vecs))


def canon_t2(key):
    """Canonical span key under the GL₂ cover-basis action on V²."""
    best = key
    for g in _tail.GL2:
        cand = tuple(sorted(_tail.act_gl2(g, e) for e in key))
        if cand < best:
            best = cand
    return best


def int_bits(v, width):
    return [(v >> (width - 1 - i)) & 1 for i in range(width)]


def rank_bits(rows):
    """Rank of GF(2) rows given as ints (destructive on a copy)."""
    rows = [r for r in rows if r]
    rank = 0
    while rows:
        pivot = max(rows)
        high = pivot.bit_length() - 1
        rank += 1
        rows = [r ^ pivot if (r >> high) & 1 else r
                for r in rows if r != pivot]
        rows = [r for r in rows if r]
    return rank


def kernel_bits(rows, width):
    """Kernel basis of a GF(2) matrix with int rows; returns basis
    vectors as ints of the given width."""
    mat = list(rows)
    pivots = []
    r = 0
    n = len(mat)
    for c in range(width):
        mask = 1 << (width - 1 - c)
        p = next((i for i in range(r, n) if mat[i] & mask), None)
        if p is None:
            continue
        mat[r], mat[p] = mat[p], mat[r]
        piv = mat[r]
        for i in range(n):
            if i != r and mat[i] & mask:
                mat[i] ^= piv
        pivots.append(c)
        r += 1
    pivset = set(pivots)
    basis = []
    for f in range(width):
        if f in pivset:
            continue
        fmask = 1 << (width - 1 - f)
        v = fmask
        for row, p in zip(mat, pivots):
            if row & fmask:
                v |= 1 << (width - 1 - p)
        basis.append(v)
    return basis


def orbit_survives(mu, b, v0, T, xs, max_steps, dim_cap):
    """Iterate U ↦ ker Φ_U from state (ambient V^T, basis xs).
    Returns (True, steps) if alive after max_steps or past dim_cap,
    else (False, step-of-death).  All-bitmask fast path."""
    d0 = len(v0)
    # per-generator μ columns: wcol[g][v] = W-value (b bits) of
    # μ(v, e_g) for v in 0..7
    wcols = []
    for m in (4, 2, 1):
        lam = _tail.bits3(m)
        col = []
        for v in range(8):
            w = mu(_tail.bits3(v), lam)
            acc = 0
            for f in range(b):
                acc = (acc << 1) | w[f]
            col.append(acc)
        wcols.append(col)
    for step in range(max_steps):
        u = len(xs)
        width = 3 * T
        # (a): span(xs) ∩ V₀^T = 0  ⟺  stacked rank = u + d0·T
        if d0:
            stack = list(xs)
            for copy in range(T):
                shift = 3 * (T - 1 - copy)
                for vb in v0:
                    stack.append(vb << shift)
            if rank_bits(stack) < u + d0 * T:
                return False, step
        # (b): Φ: V^u → W^T onto; kernel = next state.  Build Φ as
        # b·T int rows over 3u columns.
        rows = [0] * (b * T)
        for j, x in enumerate(xs):
            base = 3 * (u - 1 - j)        # column block for copy j
            for i in range(3):
                colbit = 1 << (base + 2 - i)
                col = wcols[i]
                for c in range(T):
                    v = (x >> (3 * (T - 1 - c))) & 7
                    w = col[v]
                    if w:
                        for f in range(b):
                            if (w >> (b - 1 - f)) & 1:
                                rows[b * c + f] |= colbit
        ker = kernel_bits(rows, 3 * u)
        if 3 * u - len(ker) < b * T:      # (b) fails: Φ not onto
            return False, step
        if not ker:                       # ΩK = 0: impossible tail
            return False, step
        T, xs = u, ker
        if 3 * T > dim_cap:
            return True, step + 1
    return True, max_steps


def build_module(QA, field, t, ukey, u_basis):
    """M = P^t/preimage(U): basis = t tops + complement of U in
    V^t; rad² M = 0."""
    width = 3 * t
    rows = [int_bits(v, width) for v in u_basis]
    # RREF to find pivots and reduce
    mat = [r[:] for r in rows]
    pivots = []
    r = 0
    for c in range(width):
        p = next((i for i in range(r, len(mat)) if mat[i][c]), None)
        if p is None:
            continue
        mat[r], mat[p] = mat[p], mat[r]
        for i in range(len(mat)):
            if i != r and mat[i][c]:
                mat[i] = [a ^ bb for a, bb in zip(mat[i], mat[r])]
        pivots.append(c)
        r += 1
    comp = [c for c in range(width) if c not in pivots]
    dim = t + len(comp)
    zero, one = field.element(0), field.element(1)

    def reduce_coords(vec):
        v = vec[:]
        for row, p in zip(mat, pivots):
            if v[p]:
                v = [a ^ bb for a, bb in zip(v, row)]
        return [v[c] for c in comp]

    actions = []
    for g_i, g in enumerate(GENS):
        M = [[zero] * dim for _ in range(dim)]
        for j in range(t):
            vec = [0] * width
            vec[3 * j + g_i] = 1
            for k, bit in enumerate(reduce_coords(vec)):
                if bit:
                    M[j][t + k] = one
        actions.append((g, M))
    return QA.right_module_over_path_algebra_with_dimensions(
        [dim], actions)


def host_states(kind):
    """(T, basis) states: all U ⊆ V^T, T ∈ {1, 2}, canonical at
    T = 2."""
    states = []
    for u in (1, 2, 3):
        for basis in rref_subspaces(3, u):
            states.append((1, basis))
    seen = set()
    for u in (1, 2, 3, 4, 5, 6):
        for basis in rref_subspaces(6, u):
            ck = canon_t2(span_key(basis))
            if ck in seen:
                continue
            seen.add(ck)
            states.append((2, basis))
    return states


def gl3_block_maps():
    """The 168 maps of V³ (9-bit ints) mixing the three V-blocks by
    g ∈ GL₃(GF(2)) — the T = 3 cover-basis action."""
    maps = []
    for g in _hunt._gl3():
        def act(e, g=g):
            blocks = [(e >> 6) & 7, (e >> 3) & 7, e & 7]
            out = 0
            for r in range(3):
                v = 0
                for c in range(3):
                    if g[r][c]:
                        v ^= blocks[c]
                out = (out << 3) | v
            return out
        maps.append(act)
    return maps


def sieve_host_t3(kind, label, forms, args, out, u_list, gl3_maps):
    """T = 3 slice: raw-state death check first (no canon — 168×
    dedupe costs more than the check), survivors canonicalized
    under the GL₃ cover action before qpa."""
    mu = _tail.mu_maps(forms)
    b = len(forms)
    v0 = v0_basis(mu)
    T = 3
    raw = 0
    surv_raw = []
    deaths = {}
    for u in u_list:
        for basis in rref_subspaces(9, u):
            raw += 1
            ok, step = orbit_survives(mu, b, v0, T, list(basis),
                                      args.max_steps, args.dim_cap)
            if ok:
                surv_raw.append(basis)
            else:
                deaths[step] = deaths.get(step, 0) + 1
    canon = {}
    for basis in surv_raw:
        key = span_key(basis)
        best = key
        for act in gl3_maps:
            cand = tuple(sorted(act(e) for e in key))
            if cand < best:
                best = cand
        if best not in canon:
            canon[best] = basis
    rec = {"kind": kind, "label": label, "u_list": list(u_list),
           "raw_states": raw, "raw_survivors": len(surv_raw),
           "canonical_survivors": len(canon),
           "death_census": deaths, "survivors": []}
    if canon:
        field, alg = _hunt.build_host(forms)
        QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
        for _, basis in canon.items():
            u = len(basis)
            entry = {"T": T, "u": u,
                     "basis": [f"{v:03x}" for v in basis]}
            m = build_module(QA, field, T, None, list(basis))
            if m is None:
                entry["status"] = "relation-violation (bug)"
                print(f"{kind} {label}: BUG relation violation "
                      f"{entry}", flush=True)
            else:
                entry["dim_M"] = int(m.dimension)
                e1 = int(m.ext1(m).dimension)
                entry["ext1"] = e1
                if e1 == 0:
                    if m.is_injective:
                        entry["status"] = "injective (DΛ-type)"
                    else:
                        closure = self_orthogonal_closure(
                            m, args.type_bound, args.closure_cap)
                        entry["status"] = f"closure:{closure.status}"
                        print(f"*** {kind} {label}: RIGID "
                              f"NON-INJECTIVE SURVIVOR T={T} u={u} "
                              f"dim {m.dimension}, closure "
                              f"{closure.status} ***", flush=True)
                        if closure.status == "certified":
                            endo = m.endomorphism_algebra()
                            deg = (int(endo.dimension())
                                   - int(endo.radical_dimension()))
                            entry["residue_degree"] = deg
                            print(f"*** CERTIFIED — potential "
                                  f"COUNTEREXAMPLE (residue-deg "
                                  f"{deg}) ***", flush=True)
                else:
                    entry["status"] = "ext1-reject"
            rec["survivors"].append(entry)
    out.append(rec)
    return rec


def sieve_host(kind, label, forms, args, out):
    mu = _tail.mu_maps(forms)
    b = len(forms)
    v0 = v0_basis(mu)
    states = host_states(kind)
    survivors = []
    deaths = {}
    for T, basis in states:
        ok, step = orbit_survives(mu, b, v0, T, list(basis),
                                  args.max_steps, args.dim_cap)
        if ok:
            survivors.append((T, basis))
        else:
            deaths[step] = deaths.get(step, 0) + 1
    rec = {"kind": kind, "label": label,
           "states": len(states),
           "death_census": deaths, "survivors": []}
    if survivors and args.census:
        # Euler filter (claim 21): no LL<=2 module with 0 < u < 3T
        # can be rigid, so survivors need no qpa test — record only.
        for T, basis in survivors:
            rec["survivors"].append(
                {"T": T, "u": len(basis),
                 "basis": [f"{v:02x}" for v in basis],
                 "status": "euler-nonrigid"})
    elif survivors:
        field, alg = _hunt.build_host(forms)
        QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
        for T, basis in survivors:
            u = len(basis)
            entry = {"T": T, "u": u,
                     "basis": [f"{v:02x}" for v in basis]}
            m = build_module(QA, field, T, None, list(basis))
            if m is None:
                entry["status"] = "relation-violation (bug)"
                print(f"{kind} {label}: BUG relation violation "
                      f"{entry}", flush=True)
            else:
                entry["dim_M"] = int(m.dimension)
                e1 = int(m.ext1(m).dimension)
                entry["ext1"] = e1
                if e1 == 0:
                    if m.is_injective:
                        entry["status"] = "injective (DΛ-type)"
                    else:
                        closure = self_orthogonal_closure(
                            m, args.type_bound, args.closure_cap)
                        entry["status"] = f"closure:{closure.status}"
                        print(f"*** {kind} {label}: RIGID "
                              f"NON-INJECTIVE SURVIVOR T={T} u={u} "
                              f"dim {m.dimension}, closure "
                              f"{closure.status} ***", flush=True)
                        if closure.status == "certified":
                            endo = m.endomorphism_algebra()
                            deg = (int(endo.dimension())
                                   - int(endo.radical_dimension()))
                            entry["residue_degree"] = deg
                            print(f"*** CERTIFIED — potential "
                                  f"COUNTEREXAMPLE (residue-deg "
                                  f"{deg}) ***", flush=True)
                else:
                    entry["status"] = "ext1-reject"
            rec["survivors"].append(entry)
    out.append(rec)
    return rec


def validate_host(kind, label, forms, args):
    """Cross-check sieve dynamics against qpa syzygies on sampled
    T = 2 states."""
    mu = _tail.mu_maps(forms)
    b = len(forms)
    v0 = v0_basis(mu)
    field, alg = _hunt.build_host(forms)
    QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    sample = []
    for u in (2, 3, 4):
        pool = list(rref_subspaces(6, u))
        step_pick = max(1, len(pool) // 3)
        sample.extend(pool[::step_pick][:3])
    checked = 0
    for basis in sample:
        # sieve side: trace dims and death step (depth 3: deaths
        # concentrate at levels 0-2; deeper levels only grow dims).
        # Advancing via orbit_survives itself exercises the fast
        # bitmask path; qpa below is the independent oracle.
        T, xs = 2, list(basis)
        trace = []
        death = None
        for step in range(3):
            u_cur = len(xs)
            ok, dstep = orbit_survives(mu, b, v0, T, xs, 1,
                                       10 ** 9)
            trace.append((T, u_cur))
            if not ok:
                death = step
                break
            wcols = []
            for mm in (4, 2, 1):
                lam = _tail.bits3(mm)
                wcols.append([sum(((mu(_tail.bits3(v), lam)[f])
                                   << (b - 1 - f)) for f in range(b))
                              for v in range(8)])
            rows = [0] * (b * T)
            for j, x in enumerate(xs):
                base = 3 * (u_cur - 1 - j)
                for i in range(3):
                    colbit = 1 << (base + 2 - i)
                    for c in range(T):
                        w = wcols[i][(x >> (3 * (T - 1 - c))) & 7]
                        for f in range(b):
                            if (w >> (b - 1 - f)) & 1:
                                rows[b * c + f] |= colbit
            T, xs = u_cur, kernel_bits(rows, 3 * u_cur)
        # qpa side
        m = build_module(QA, field, 2, None, list(basis))
        assert m is not None, f"relation violation {basis}"
        X = m
        for lvl, (Tp, up) in enumerate(trace):
            X = X.first_syzygy()
            expect_dim = up + b * Tp
            got = int(X.dimension)
            assert got == expect_dim, \
                (label, basis, lvl, expect_dim, got)
            summands = [] if X.is_zero else X.decompose()
            simple_ct = sum(1 for s in summands
                            if int(s.dimension) == 1)
            if death is not None and lvl == len(trace) - 1:
                assert simple_ct > 0, \
                    (label, basis, "death without simple summand")
            else:
                assert simple_ct == 0, \
                    (label, basis, lvl, "unexpected simple summand")
        checked += 1
    print(f"validate {kind} {label}: {checked} states OK",
          flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--classes-cache", type=Path, required=True)
    parser.add_argument("--max-steps", type=int, default=10)
    parser.add_argument("--dim-cap", type=int, default=900)
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--end", type=int, default=None)
    parser.add_argument("--skip-codim1", action="store_true")
    parser.add_argument("--validate", action="store_true")
    parser.add_argument("--census", action="store_true",
                        help="record raw sieve dynamics only — skip "
                             "qpa checks on survivors (justified by "
                             "the claim-21 Euler filter)")
    parser.add_argument("--t3-slice", type=str, default=None,
                        help="comma-separated u list, e.g. '6' or "
                             "'5,6' — run the T=3 slice instead of "
                             "the T<=2 sieve")
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    started = time.perf_counter()

    def stamp():
        return f"[{round(time.perf_counter() - started, 1)}s]"

    if args.validate:
        classes = [(tuple(c), s) for c, s in
                   json.loads(args.classes_cache.read_text())]
        picks = [("codim1", "00b", [0x00b]),
                 ("codim1", "014", [0x014])]
        for index in (98, 100, 250):
            span, _ = classes[index]
            label = "-".join(f"{v:03x}" for v in sorted(span))
            forms = []
            rows_seen = []
            for v in sorted(span):
                cand = rows_seen + [[(v >> (8 - 3 * i - j)) & 1
                                     for i in range(3)
                                     for j in range(3)]]
                if len(_hunt.kernel_basis_gf2(cand, 9)) == \
                        9 - len(cand):
                    rows_seen = cand
                    forms.append(v)
            picks.append(("codim2", label, forms))
        for kind, label, forms in picks:
            validate_host(kind, label, forms, args)
        print(f"VALIDATION PASSED {stamp()}", flush=True)
        return 0

    out = []
    t3_u = None
    gl3_maps = None
    if args.t3_slice:
        t3_u = tuple(int(x) for x in args.t3_slice.split(","))
        gl3_maps = gl3_block_maps()

    def run_host(kind, label, forms):
        if t3_u:
            return sieve_host_t3(kind, label, forms, args, out,
                                 t3_u, gl3_maps)
        return sieve_host(kind, label, forms, args, out)

    if not args.skip_codim1:
        for v in CODIM1_OPEN:
            rec = run_host("codim1", f"{v:03x}", [v])
            n_states = rec.get("states", rec.get("raw_states"))
            print(f"codim1 {v:03x}: {n_states} states, "
                  f"{len(rec['survivors'])} survivors "
                  f"{[e['status'] for e in rec['survivors']]} "
                  f"{stamp()}", flush=True)

    classes = [(tuple(c), s) for c, s in
               json.loads(args.classes_cache.read_text())]
    end = args.end if args.end is not None else len(classes)
    for index in range(args.start, end):
        span, _ = classes[index]
        label = "-".join(f"{v:03x}" for v in sorted(span))
        forms = []
        rows_seen = []
        for v in sorted(span):
            cand = rows_seen + [[(v >> (8 - 3 * i - j)) & 1
                                 for i in range(3) for j in range(3)]]
            if len(_hunt.kernel_basis_gf2(cand, 9)) == 9 - len(cand):
                rows_seen = cand
                forms.append(v)
        rec = run_host("codim2", label, forms)
        statuses = [e["status"] for e in rec["survivors"]]
        flag = ("" if all(s.startswith("injective") or
                          s in ("ext1-reject", "euler-nonrigid")
                          for s in statuses)
                else " <<< NON-CONTROL")
        if (index + 1) % 40 == 0 or flag:
            print(f"codim2 #{index} {label}: "
                  f"{len(rec['survivors'])} survivors "
                  f"{statuses if flag or len(statuses) < 12 else len(statuses)}"
                  f"{flag} {stamp()}", flush=True)

    n_surv = sum(len(r["survivors"]) for r in out)
    n_ctrl = sum(1 for r in out for e in r["survivors"]
                 if e["status"].startswith("injective"))
    n_rej = sum(1 for r in out for e in r["survivors"]
                if e["status"] in ("ext1-reject", "euler-nonrigid"))
    n_other = n_surv - n_ctrl - n_rej
    print(f"SIEVE TOTALS: {len(out)} hosts, {n_surv} survivors = "
          f"{n_ctrl} injective controls + {n_rej} nonrigid "
          f"(ext1/euler) + {n_other} OTHER {stamp()}", flush=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps({
            "scan": "3-loop socle-tight forward-orbit sieve, "
                    "top-2 slice (dims 5-7)",
            "max_steps": args.max_steps,
            "totals": {"hosts": len(out), "survivors": n_surv,
                       "injective_controls": n_ctrl,
                       "ext1_rejects": n_rej, "other": n_other},
            "results": out,
            "seconds": round(time.perf_counter() - started, 1),
        }, indent=1))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
