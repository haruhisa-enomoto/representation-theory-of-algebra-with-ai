"""Structured families generalizing Marczinzik's sporadic 9-element lattice:
bottom < atoms x, y, z; u = x v z with a chain of length a above it, v = y v z with a chain of length b above it,
both chains ending at the top.  F(2,2) is Marczinzik's example."""
import itertools, sys
from examples import poset_from_cover
from lattice_sf import comb_serre_formal, canonical
from periodic_sf import check

def F(a, b, extra_atoms=0):
    # elements: 0 bottom; 1=x,2=y,3=z; 4=u=x v z; 5=v=y v z; chain above u: 6..6+a-2 ; chain above v; top
    n = 6 + (a - 1) + (b - 1) + 1 + extra_atoms
    cov = [(0, 1), (0, 2), (0, 3), (1, 4), (3, 4), (2, 5), (3, 5)]
    cur = 6
    prev = 4
    for i in range(a - 1):
        cov.append((prev, cur)); prev = cur; cur += 1
    top = n - 1
    cov.append((prev, top))
    prev = 5
    for i in range(b - 1):
        cov.append((prev, cur)); prev = cur; cur += 1
    cov.append((prev, top))
    for i in range(extra_atoms):
        cov.append((0, cur)); cov.append((cur, top)); cur += 1
    return poset_from_cover(n, cov)

def is_lattice(up):
    from lattice_sf import down_masks, _bits
    n = len(up); down = down_masks(up)
    for a in range(n):
        for b in range(n):
            c = up[a] & up[b]
            if not any(up[x] == c for x in _bits(c)): return False
            c = down[a] & down[b]
            if not any(down[x] == c for x in _bits(c)): return False
    return True

if __name__ == "__main__":
    for a in range(1, 7):
        for b in range(a, 7):
            for e in range(0, 3):
                up = F(a, b, e)
                assert is_lattice(up)
                ok, ns, pi = comb_serre_formal(up)
                tag = ""
                if ok:
                    r = check(up, 2)
                    tag = f"periodic(GF2)={r['periodic']}"
                print(f"F({a},{b},extra={e}) n={len(up)} comb={ok} {ns if ok else ''} {tag}", flush=True)
