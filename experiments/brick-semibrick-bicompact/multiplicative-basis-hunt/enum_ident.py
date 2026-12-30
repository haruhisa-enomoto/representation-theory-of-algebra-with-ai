"""Identifications of parallel paths in a monomial algebra (multiplicative bases).

For a monomial algebra with nonzero paths P (length >= 2) on a quiver, a congruence is an
equivalence relation on P whose classes consist of parallel paths and such that for equivalent
p, q and every arrow a the paths pa, qa are both zero or both nonzero and equivalent, and the
same for ap, aq.  The span of the differences p - q is then an admissible-type ideal contained
in rad^2, and the quotient has the classes (with the vertices and arrows) as a multiplicative basis.
"""
import itertools
import enum_mono


def closure(paths, pset, arrows, pairs):
    """smallest congruence containing the pairs, as a tuple of sorted classes; None if a forced
    identification would equate a zero path with a nonzero one"""
    parent = {p: p for p in paths}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        x, y = find(x), find(y)
        if x == y:
            return False
        if y < x:
            x, y = y, x
        parent[y] = x
        return True

    for p, q in pairs:
        union(p, q)
    na = len(arrows)
    changed = True
    while changed:
        changed = False
        classes = {}
        for p in paths:
            classes.setdefault(find(p), []).append(p)
        for cl in classes.values():
            if len(cl) == 1:
                continue
            for a in range(na):
                for side in (0, 1):
                    ext = [(p + (a,)) if side == 0 else ((a,) + p) for p in cl]
                    present = [e for e in ext if e in pset]
                    if not present:
                        continue
                    if len(present) != len(ext):
                        return None
                    for e in present[1:]:
                        if union(present[0], e):
                            changed = True
    classes = {}
    for p in paths:
        classes.setdefault(find(p), []).append(p)
    return tuple(sorted(tuple(sorted(c, key=lambda t: (len(t), t))) for c in classes.values()))


def congruences(arrows, paths):
    """all nontrivial congruences on the paths (tuples), each as a tuple of classes"""
    paths = [tuple(p) for p in paths]
    pset = set(paths)
    def ends(p):
        return (arrows[p[0]][0], arrows[p[-1]][1])
    cand = [(p, q) for p, q in itertools.combinations(paths, 2) if ends(p) == ends(q)]
    trivial = tuple(sorted((p,) for p in paths))
    seen = {trivial}
    frontier = [trivial]
    while frontier:
        cur = frontier.pop()
        cls_of = {}
        for c in cur:
            for p in c:
                cls_of[p] = c
        base = [(c[0], x) for c in cur for x in c[1:]]
        for (p, q) in cand:
            if cls_of[p] is cls_of[q]:
                continue
            new = closure(paths, pset, arrows, base + [(p, q)])
            if new is None or new in seen:
                continue
            seen.add(new)
            frontier.append(new)
    seen.discard(trivial)
    return sorted(seen)


def stabilizer(q, key):
    syms = enum_mono.symmetries(q)
    out = []
    kset = set(key)
    for m, op in syms:
        img = set()
        for p in key:
            x = tuple(m[a] for a in p)
            img.add(x[::-1] if op else x)
        if img == kset:
            out.append((m, op))
    return out


def canon_congruence(cong, stab):
    best = None
    for m, op in stab:
        img = []
        for c in cong:
            cc = []
            for p in c:
                x = tuple(m[a] for a in p)
                cc.append(x[::-1] if op else x)
            img.append(tuple(sorted(cc, key=lambda t: (len(t), t))))
        k = tuple(sorted(img))
        if best is None or k < best:
            best = k
    return best


def identifications(q, key):
    """canonical nontrivial congruences of the monomial algebra (q, key) up to its symmetries"""
    arrows = enum_mono.arrows_of(q)
    stab = stabilizer(q, key)
    out = set()
    for c in congruences(arrows, key):
        out.add(canon_congruence(c, stab))
    return sorted(out)


if __name__ == '__main__':
    import sys
    dmax = int(sys.argv[1])
    tot = 0
    by = {}
    for q in enum_mono.quivers():
        na = len(enum_mono.arrows_of(q))
        if 3 + na > dmax:
            continue
        for key in enum_mono.enumerate_algebras(q, dmax):
            cs = identifications(q, key)
            tot += len(cs)
            for c in cs:
                d = 3 + na + len(c)
                by[d] = by.get(d, 0) + 1
    print('monomial covers of dimension <=', dmax, ': identifications', tot, sorted(by.items()))
