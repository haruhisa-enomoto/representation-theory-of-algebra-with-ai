"""Closed-set lattices of L_Q from the Rust profiler's Horn dumps, plus
finite-lattice invariants (left-modularity, supersolvability).

horn_closed_family(cfg, tag, workdir): run the profile engine with Horn
dumps; return (n, fac_family, sub_family) as sorted lists of bitmasks.

Lattice utilities operate on a list of bitmask closed sets ordered by
inclusion (meet = intersection is NOT assumed; joins/meets computed from
the family).
"""
from __future__ import annotations

import glob
import os
from pathlib import Path

from .nonsb_op_test import profiles


def _parse(prefix, label, n):
    lines = Path(f"{prefix}_{label}_n{n}.horn").read_text().splitlines()
    assert lines[0].split()[0] == "OP_PROFILE_V1", lines[0]
    return [(int(m), int(t)) for t, m in
            (ln.split() for ln in lines[1:] if ln.strip())]


def _closure_family(n, rules):
    def close(x):
        c, changed = x, True
        while changed:
            changed = False
            for pm, t in rules:
                if not c & (1 << t) and pm & ~c == 0:
                    c |= 1 << t
                    changed = True
        return c
    bot = close(0)
    fam, stack = {bot}, [bot]
    while stack:
        c = stack.pop()
        for z in range(n):
            if not c & (1 << z):
                d = close(c | (1 << z))
                if d not in fam:
                    fam.add(d)
                    stack.append(d)
    full = (1 << n) - 1
    fam.add(full)
    return sorted(fam)


def horn_closed_family(cfg, tag, workdir, timeout=580):
    prefix = Path(workdir) / f"horn_{tag}"
    for old in glob.glob(str(prefix) + "_*.horn"):
        os.remove(old)
    os.environ["OP_PROFILE_DUMP_PREFIX"] = str(prefix)
    try:
        pq, ps, err = profiles(cfg, want_sub=True, timeout=timeout)
    finally:
        del os.environ["OP_PROFILE_DUMP_PREFIX"]
    if pq is None:
        raise RuntimeError(f"{tag}: {err}")
    n = len(pq) - 1
    return n, _closure_family(n, _parse(prefix, "FAC", n)), \
        _closure_family(n, _parse(prefix, "SUB", n))


def lattice_ops(fam):
    """Return (leq, join, meet) tables for a family of bitmask sets."""
    idx = {c: i for i, c in enumerate(fam)}
    n = len(fam)
    leq = [[fam[i] & fam[j] == fam[i] for j in range(n)] for i in range(n)]
    join = [[None] * n for _ in range(n)]
    meet = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            ups = [k for k in range(n) if leq[i][k] and leq[j][k]]
            join[i][j] = min(ups, key=lambda k: bin(fam[k]).count("1"))
            downs = [k for k in range(n) if leq[k][i] and leq[k][j]]
            meet[i][j] = max(downs, key=lambda k: bin(fam[k]).count("1"))
    return leq, join, meet


def left_modular_elements(fam):
    """Indices m with: for all x <= y, x v (m ^ y) == (x v m) ^ y."""
    leq, join, meet = lattice_ops(fam)
    n = len(fam)
    out = []
    for m in range(n):
        ok = True
        for x in range(n):
            for y in range(n):
                if leq[x][y]:
                    if join[x][meet[m][y]] != meet[join[x][m]][y]:
                        ok = False
                        break
            if not ok:
                break
        if ok:
            out.append(m)
    return out


def union_compatible(fam):
    """Indices of union-compatible sets (= left-modular, Theorem UC —
    bh-campaign note 2026-07-13-0400 — valid for convex geometries)."""
    famset = set(fam)
    return [i for i, c in enumerate(fam)
            if all((c | d) in famset for d in fam)]


def has_uc_maximal_chain(fam):
    """Supersolvability via Theorem UC + McNamara-Thomas: a maximal chain
    of union-compatible sets, found greedily upward (UC sets that cover)."""
    ucset = {fam[i] for i in union_compatible(fam)}
    size = {c: bin(c).count("1") for c in fam}
    full = max(fam, key=lambda c: size[c])
    # covers within L are +1-element supersets that are closed
    famset = set(fam)
    cur = min(fam, key=lambda c: size[c])
    if cur not in ucset:
        return False
    stack, seen = [cur], {cur}
    while stack:
        c = stack.pop()
        if c == full:
            return True
        for d in famset:
            if d in ucset and size[d] == size[c] + 1 and c & d == c                and d not in seen:
                seen.add(d)
                stack.append(d)
    return False


def has_left_modular_maximal_chain(fam):
    """Supersolvability test: a 0-1 maximal chain of left-modular elements
    (chain saturated in the FULL lattice)."""
    lm = set(left_modular_elements(fam))
    leq, _, _ = lattice_ops(fam)
    n = len(fam)
    size = [bin(c).count("1") for c in fam]
    covers = {i: [j for j in range(n) if leq[i][j] and i != j
                  and not any(leq[i][k] and leq[k][j] and k not in (i, j)
                              for k in range(n))] for i in range(n)}
    bot = min(range(n), key=lambda i: size[i])
    top = max(range(n), key=lambda i: size[i])
    if bot not in lm or top not in lm:
        return False
    stack = [bot]
    seen = set()
    while stack:
        c = stack.pop()
        if c == top:
            return True
        for d in covers[c]:
            if d in lm and d not in seen:
                seen.add(d)
                stack.append(d)
    return False
