#!/usr/bin/env python3
"""Enumerate finite lattices by size and test combinatorial Serre formality.

Poset encoding: tuple `up` of bitmasks, up[i] has bit j set iff i <= j
(including i itself).  Element 0 is always the bottom.

Lattices with n elements are generated as meet-semilattices with bottom on
n-1 elements (add a top).  A meet-semilattice S' on m elements arises from a
meet-semilattice S on m-1 elements by adjoining a new maximal element x whose
strict down-set D is an order ideal of S such that D ∩ ↓y has a maximum for
every y in S (so that x ∧ y exists).
"""
from __future__ import annotations
import sys, itertools, time
from fractions import Fraction

# ---------------------------------------------------------------- canonical form

def down_masks(up):
    m = len(up)
    down = [0]*m
    for i in range(m):
        ui = up[i]
        j = 0
        while ui:
            if ui & 1:
                down[j] |= 1 << i
            ui >>= 1; j += 1
    return down

def _refine(up, down, colors):
    m = len(up)
    while True:
        sig = []
        for i in range(m):
            a = sorted(colors[j] for j in _bits(up[i]) if j != i)
            b = sorted(colors[j] for j in _bits(down[i]) if j != i)
            sig.append((colors[i], tuple(a), tuple(b)))
        keys = sorted(set(sig))
        newcolors = [keys.index(s) for s in sig]
        if len(keys) == len(set(colors)):
            return newcolors
        colors = newcolors

def _bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low

def _encode(up, order):
    pos = {v: i for i, v in enumerate(order)}
    enc = []
    for v in order:
        r = 0
        for j in _bits(up[v]):
            r |= 1 << pos[j]
        enc.append(r)
    return tuple(enc)

def canonical(up):
    """Canonical encoding (tuple of up-masks) under relabeling."""
    m = len(up)
    down = down_masks(up)
    colors = _refine(up, down, [0]*m)
    best = [None]
    def rec(colors):
        classes = {}
        for i, c in enumerate(colors):
            classes.setdefault(c, []).append(i)
        nontriv = [cl for cl in classes.values() if len(cl) > 1]
        if not nontriv:
            order = sorted(range(m), key=lambda i: colors[i])
            enc = _encode(up, order)
            if best[0] is None or enc < best[0]:
                best[0] = enc
            return
        cl = min(nontriv, key=lambda cl: (len(cl), colors[cl[0]]))
        # twin shortcut: identical up/down sets outside the class
        clmask = 0
        for v in cl: clmask |= 1 << v
        u0 = up[cl[0]] & ~clmask; d0 = down[cl[0]] & ~clmask
        twins = all((up[v] & ~clmask) == u0 and (down[v] & ~clmask) == d0
                    and (up[v] & clmask) == (1 << v) for v in cl)
        # twins with pairwise incomparability are interchangeable; comparable twins (chains) also
        cands = [cl[0]] if twins else cl
        ncol = max(colors) + 1
        for v in cands:
            c2 = list(colors)
            # individualize v: give it a fresh color below its class color
            c2 = [c if c < colors[v] else c + 1 for c in c2]
            c2[v] = colors[v]
            c2 = _refine(up, down, c2)
            rec(c2)
    rec(colors)
    return best[0]

# ---------------------------------------------------------------- generation

def ideals_with_max_condition(up, down):
    """Order ideals D (containing bottom 0) of meet-semilattice `up` such that
    D ∩ ↓y has a maximum for every y.  D is given by its antichain of maximal
    elements A; condition: {a ∧ y : a ∈ A} has a maximum for all y."""
    m = len(up)
    # meet table
    meet = [[0]*m for _ in range(m)]
    for a in range(m):
        for b in range(m):
            common = down[a] & down[b]
            # max of common: the element whose down-mask equals common
            best = None
            for c in _bits(common):
                if down[c] == common:
                    best = c; break
            assert best is not None, "not a meet-semilattice"
            meet[a][b] = best
    full = (1 << m) - 1
    bottom = next(i for i in range(m) if up[i] == full)
    elems = [i for i in range(m) if i != bottom]
    results = [1 << bottom]  # D = {bottom}
    # enumerate antichains of S\{0}
    def dfs(start, antichain, dmask):
        for idx in range(start, len(elems)):
            a = elems[idx]
            # a must be incomparable with all in antichain
            if any((up[b] >> a) & 1 or (up[a] >> b) & 1 for b in antichain):
                continue
            newchain = antichain + [a]
            newmask = dmask | down[a]
            # check condition
            ok = True
            for y in range(m):
                ms = [meet[b][y] for b in newchain]
                # maximum exists iff some element is >= all others
                top = None
                for c in ms:
                    if all((up[d] >> c) & 1 for d in ms):
                        top = c; break
                if top is None:
                    ok = False; break
            if ok:
                results.append(newmask)
            dfs(idx + 1, newchain, newmask)
    dfs(0, [], 1 << bottom)
    return results

def extend(up):
    """Yield meet-semilattices with one more maximal element."""
    m = len(up)
    down = down_masks(up)
    for D in ideals_with_max_condition(up, down):
        new = list(up)
        for d in _bits(D):
            new[d] |= 1 << m
        new.append(1 << m)
        yield tuple(new)

def semilattices(m):
    """All meet-semilattices with bottom on m elements (canonical forms)."""
    level = {(1,)}
    for size in range(2, m + 1):
        nxt = set()
        for up in level:
            for new in extend(up):
                nxt.add(canonical(new))
        level = nxt
    return level

def add_top(up):
    m = len(up)
    return tuple(u | (1 << m) for u in up) + ((1 << m),)

# ---------------------------------------------------------------- Coxeter test

def zeta_matrix(up):
    n = len(up)
    return [[1 if (up[i] >> j) & 1 else 0 for j in range(n)] for i in range(n)]

def mat_inv_int(M):
    """Inverse of a unitriangular-ish integer matrix via fractions; returns ints."""
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] + [Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        pv = A[c][c]
        A[c] = [x / pv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    inv = [[int(A[i][n + j]) for j in range(n)] for i in range(n)]
    return inv

def matmul(A, B):
    n = len(A); k = len(B); m = len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(m)] for i in range(n)]

def coxeter_matrix(omega):
    n = len(omega)
    inv = mat_inv_int(omega)
    oT = [[omega[j][i] for j in range(n)] for i in range(n)]
    C = matmul(oT, inv)
    return [[-x for x in row] for row in C]

def comb_serre_formal(up, max_iter=5000):
    """Return (True, n_list, pi) if kL is combinatorially Serre formal, else (False, reason, None).
    A hit means C^k[I_i] = +-[P_j] (the Coxeter matrix is minus the derived Nakayama functor on K_0).
    omega[i][j] = dim e_j A e_i := [i <= j].  [P_i] = column i of omega, [I_i] = row i of omega."""
    n = len(up)
    omega = zeta_matrix(up)
    C = coxeter_matrix(omega)
    proj = {}
    for i in range(n):
        col = tuple(omega[r][i] for r in range(n))
        proj[col] = i
        proj[tuple(-x for x in col)] = i
    ns = []; pi = []
    for i in range(n):
        v = tuple(omega[i][j] for j in range(n))
        seen = set()
        k = 0
        while True:
            pos = all(x >= 0 for x in v); neg = all(x <= 0 for x in v)
            if not (pos or neg):
                return (False, f"I_{i}: mixed sign at step {k}", None)
            if v in proj:
                ns.append(k); pi.append(proj[v]); break
            if v in seen or k > max_iter:
                return (False, f"I_{i}: orbit closed without projective", None)
            seen.add(v)
            v = tuple(sum(C[r][t] * v[t] for t in range(n)) for r in range(n))
            k += 1
    if sorted(pi) != list(range(n)):
        return (False, "pi not bijective", None)
    return (True, ns, pi)

# ---------------------------------------------------------------- main

def main():
    mode = sys.argv[1]
    if mode == "count":
        for n in range(1, int(sys.argv[2]) + 1):
            t = time.time()
            S = semilattices(n - 1) if n >= 2 else {()}
            print(n, len(S), f"{time.time()-t:.1f}s", flush=True)
    elif mode == "scan":
        n = int(sys.argv[2])
        t = time.time()
        S = semilattices(n - 1)
        print(f"# {len(S)} lattices with {n} elements generated in {time.time()-t:.1f}s", flush=True)
        hits = 0
        for up in sorted(S):
            L = add_top(up)
            ok, ns, pi = comb_serre_formal(L)
            if ok:
                hits += 1
                print("HIT", n, L, ns, pi, flush=True)
        print(f"# scan n={n}: {hits} combinatorially Serre formal lattices out of {len(S)}; {time.time()-t:.1f}s")

if __name__ == "__main__":
    main()
