"""Independent brute-force check of enum_mono.enumerate_algebras on small cases."""
import itertools, random
import enum_mono

def brute(q, dmax):
    A = enum_mono.arrows_of(q)
    na = len(A)
    budget = dmax - 3 - na
    if budget < 0:
        return None
    syms = enum_mono.symmetries(q)
    # all paths of length 2..budget+1
    paths = []
    level = [(a,) for a in range(na)]
    for L in range(2, budget + 2):
        nxt = [p + (a,) for p in level for a in range(na) if A[p[-1]][1] == A[a][0]]
        paths += nxt
        level = nxt
    out = set()
    for k in range(0, budget + 1):
        for sub in itertools.combinations(paths, k):
            s = set(sub)
            ok = True
            for p in sub:
                if len(p) > 2 and (p[1:] not in s or p[:-1] not in s):
                    ok = False; break
            if ok:
                out.add(enum_mono.canon(list(sub), syms))
    return out

random.seed(3)
qs = enum_mono.quivers()
tested = 0
for q in qs:
    na = len(enum_mono.arrows_of(q))
    for dmax in (8, 9):
        budget = dmax - 3 - na
        if budget < 0 or budget > 4 or na > 5:
            continue
        b = brute(q, dmax)
        e = set(enum_mono.enumerate_algebras(q, dmax))
        assert b == e, (q, dmax, len(b), len(e))
        tested += 1
print('quiver/dimension cases tested', tested, 'all equal')
