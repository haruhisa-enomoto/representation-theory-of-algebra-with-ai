"""Enumerate monomial bound quiver algebras with 3 vertices up to isomorphism and opposition.

A monomial algebra kQ/I is recorded by its quiver Q and the finite factor-closed set
of nonzero paths of length >= 2.  Arrows between distinct vertices: at most one per
ordered pair.  Loops: at most LMAX per vertex.
Paths are tuples of arrow indices in order of traversal.
"""
import itertools, sys
from functools import lru_cache

LMAX = 2

def quivers():
    """connected quivers on vertices 0,1,2, canonical up to vertex permutation and opposition.
    Returns list of (loops (l0,l1,l2), frozenset of non-loop arrows (s,t))."""
    pairs = [(s, t) for s in range(3) for t in range(3) if s != t]
    seen = set()
    out = []
    for loops in itertools.product(range(LMAX + 1), repeat=3):
        for mask in range(1 << 6):
            arr = frozenset(pairs[i] for i in range(6) if mask >> i & 1)
            # connectivity (undirected)
            adj = {0: set(), 1: set(), 2: set()}
            for s, t in arr:
                adj[s].add(t); adj[t].add(s)
            comp = {0}; stack = [0]
            while stack:
                v = stack.pop()
                for w in adj[v]:
                    if w not in comp:
                        comp.add(w); stack.append(w)
            if len(comp) < 3:
                continue
            best = None
            for perm in itertools.permutations(range(3)):
                for op in (False, True):
                    l2 = tuple(loops[perm.index(v)] for v in range(3))
                    a2 = tuple(sorted(((perm[t], perm[s]) if op else (perm[s], perm[t])) for s, t in arr))
                    key = (l2, a2)
                    if best is None or key < best:
                        best = key
            if best in seen:
                continue
            seen.add(best)
            out.append(best)
    return out


def arrows_of(q):
    loops, arr = q
    A = []
    for v in range(3):
        for c in range(loops[v]):
            A.append((v, v))
    for s, t in arr:
        A.append((s, t))
    return A


def symmetries(q):
    """all maps arrow index -> arrow index induced by quiver automorphisms (op=False)
    and anti-automorphisms (op=True)."""
    loops, arr = q
    A = arrows_of(q)
    idx = {}
    loop_idx = {v: [i for i, a in enumerate(A) if a == (v, v)] for v in range(3)}
    for i, a in enumerate(A):
        if a[0] != a[1]:
            idx[a] = i
    syms = []
    for perm in itertools.permutations(range(3)):
        for op in (False, True):
            ok = all(loops[perm[v]] == loops[v] for v in range(3))
            if not ok:
                continue
            img = {}
            for (s, t), i in idx.items():
                b = (perm[t], perm[s]) if op else (perm[s], perm[t])
                if b not in idx:
                    ok = False; break
                img[i] = idx[b]
            if not ok:
                continue
            # loop permutations
            choices = []
            for v in range(3):
                src = loop_idx[v]; dst = loop_idx[perm[v]]
                choices.append([dict(zip(src, p)) for p in itertools.permutations(dst)])
            for combo in itertools.product(*choices):
                m = dict(img)
                for c in combo:
                    m.update(c)
                syms.append((tuple(m[i] for i in range(len(A))), op))
    return syms


def canon(paths, syms):
    best = None
    for m, op in syms:
        img = []
        for p in paths:
            q = tuple(m[a] for a in p)
            if op:
                q = q[::-1]
            img.append(q)
        key = tuple(sorted(img, key=lambda t: (len(t), t)))
        if best is None or key < best:
            best = key
    return best


def enumerate_algebras(q, dmax):
    """yield canonical tuples of nonzero paths of length>=2 (factor closed), dim = 3+#arrows+#paths <= dmax"""
    A = arrows_of(q)
    na = len(A)
    syms = symmetries(q)
    budget = dmax - 3 - na
    if budget < 0:
        return
    seen = set()
    level1 = [(i,) for i in range(na)]

    def rec(prev_level, allpaths, remaining):
        # candidates of next length: p + (a,) with p in prev_level, tail p[1:]+(a,) in prev_level
        prev = set(prev_level)
        cands = []
        for p in prev_level:
            for a in range(na):
                if A[p[-1]][1] != A[a][0]:
                    continue
                if len(p) == 1 or (p[1:] + (a,)) in prev:
                    cands.append(p + (a,))
        key = canon(allpaths, syms)
        if key not in seen:
            seen.add(key)
            yield key
        if not cands or remaining == 0:
            return
        for k in range(1, min(len(cands), remaining) + 1):
            for sub in itertools.combinations(cands, k):
                yield from rec(list(sub), allpaths + list(sub), remaining - k)

    # note: the top-level call yields the rad^2=0 algebra; recursion yields deeper ones.
    yield from rec(level1, [], budget)


if __name__ == '__main__':
    dmax = int(sys.argv[1])
    qs = quivers()
    print('quivers', len(qs))
    total = 0
    bydim = {}
    for q in qs:
        na = len(arrows_of(q))
        if 3 + na > dmax:
            continue
        c = 0
        for key in enumerate_algebras(q, dmax):
            c += 1
            d = 3 + na + len(key)
            bydim[d] = bydim.get(d, 0) + 1
        total += c
    print('total', total)
    print(sorted(bydim.items()))
