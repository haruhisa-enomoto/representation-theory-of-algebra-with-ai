"""Worker: one two-vertex loop algebra over GF(2).

argv[1] = comma-separated relation names from MENU.
Prints one JSON line: {rels, dim, ext11, ext12, loop_power_minimal, nilp,
                       return_degrees, error}.
Conventions: qpa paths multiply left-to-right; quiver loop x at 1, a:1->2, b:2->1.
"""
import itertools
import json
import sys

import qpa

MENU = {
    "x2": lambda x, a, b: x * x,
    "x2+ab": lambda x, a, b: x * x + a * b,
    "xa": lambda x, a, b: x * a,
    "bx": lambda x, a, b: b * x,
    "ba": lambda x, a, b: b * a,
    "ab": lambda x, a, b: a * b,
    "x3": lambda x, a, b: x * x * x,
    "xab": lambda x, a, b: x * a * b,
    "abx": lambda x, a, b: a * b * x,
    "x3+xab": lambda x, a, b: x * x * x + x * a * b,
    "x3+abx": lambda x, a, b: x * x * x + a * b * x,
    "aba": lambda x, a, b: a * b * a,
    "bab": lambda x, a, b: b * a * b,
    "x2a": lambda x, a, b: x * x * a,
    "bx2": lambda x, a, b: b * x * x,
    "bxa": lambda x, a, b: b * x * a,
}

# ---- free path algebra over GF(2), truncated, for the minimal-relation test ----
# paths as strings over arrows x (1->1), a (1->2), b (2->1); source/target tracking
SRC = {"x": 1, "a": 1, "b": 2}
TGT = {"x": 1, "a": 2, "b": 1}


def paths_up_to(L):
    out = {0: ["e1", "e2"]}
    cur = [("x",), ("a",), ("b",)]
    out[1] = ["".join(p) for p in cur]
    for length in range(2, L + 1):
        nxt = []
        for p in cur:
            last = p[-1]
            for arr in "xab":
                if SRC[arr] == TGT[last]:
                    nxt.append(p + (arr,))
        cur = nxt
        out[length] = ["".join(p) for p in cur]
    return out


def rel_poly(name):
    # polynomial as set of path strings (GF(2): set symmetric difference)
    table = {
        "x2": {"xx"}, "x2+ab": {"xx", "ab"}, "xa": {"xa"}, "bx": {"bx"}, "ba": {"ba"},
        "ab": {"ab"}, "x3": {"xxx"}, "xab": {"xab"}, "abx": {"abx"},
        "x3+xab": {"xxx", "xab"}, "x3+abx": {"xxx", "abx"}, "aba": {"aba"},
        "bab": {"bab"}, "x2a": {"xxa"}, "bx2": {"bxx"}, "bxa": {"bxa"},
    }
    return table[name]


def concat(u, p, v):
    # u, v path strings (may be empty meaning idempotent); return path or None
    if u and p and TGT[u[-1]] != SRC[p[0]]:
        return None
    if p and v and TGT[p[-1]] != SRC[v[0]]:
        return None
    if not p:
        return None
    return u + p + v


def span_gf2(vectors, basis_index):
    """Gaussian elimination over GF(2); vectors are sets of path strings."""
    rows = []
    pivots = {}
    for vec in vectors:
        v = set(vec)
        while v:
            piv = max(v, key=lambda s: basis_index[s])
            if piv in pivots:
                v ^= pivots[piv]
            else:
                pivots[piv] = v
                rows.append(v)
                break
    return pivots


def in_span(vec, pivots, basis_index):
    v = set(vec)
    while v:
        piv = max(v, key=lambda s: basis_index[s])
        if piv in pivots:
            v ^= pivots[piv]
        else:
            return False
    return True


def loop_power_minimal(relnames, nilp, L):
    """Is x^nilp in JI+IJ (products with a positive-length path on a side)?"""
    P = paths_up_to(L)
    allp = [p for d in range(1, L + 1) for p in P[d]]
    basis_index = {p: i for i, p in enumerate(allp)}
    gens = [rel_poly(r) for r in relnames]
    words = [""] + [p for d in range(1, L) for p in P[d]]
    prods_JIIJ = []
    for g in gens:
        for u in words:
            for v in words:
                if len(u) + len(v) == 0:
                    continue
                vec = set()
                for p in g:
                    q = concat(u, p, v)
                    if q is None:
                        vec = None
                        break
                    if len(q) > L:
                        vec = None
                        break
                    vec ^= {q}
                if vec:
                    prods_JIIJ.append(vec)
    piv = span_gf2(prods_JIIJ, basis_index)
    return not in_span({"x" * nilp}, piv, basis_index)


def as_int(v):
    v = v() if callable(v) else v
    return int(str(v))


def dim_vec(m):
    dv = m.dimension_vector
    dv = dv() if callable(dv) else dv
    return [int(str(t)) for t in dv]


def main():
    relnames = [r for r in sys.argv[1].split(",") if r]
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    res = {"rels": relnames}
    try:
        field = qpa.Field.prime(2)
        quiver = qpa.Quiver.indexed(2, [(1, 1, "x"), (1, 2, "a"), (2, 1, "b")])
        parent = qpa.PathAlgebra(field, quiver)
        x, a, b = (parent.generator(s) for s in "xab")
        A = parent.quotient([MENU[r](x, a, b) for r in relnames])
        d = as_int(A.dimension)
        res["dim"] = d
        # nilpotency index of x: smallest n with x^n = 0 in A
        n = 1
        cur = x
        while n <= 12:
            el = A.element(cur)
            z = el.is_zero
            z = z() if callable(z) else z
            if bool(z):
                break
            n += 1
            cur = cur * x
        if n > 12:
            n = None
        res["nilp"] = n
        simples = list(A.simple_modules())
        S1 = simples[0]
        M = S1
        ext11, ext12, ret = [], [], []
        for i in range(N + 1):
            t = M.top()
            t = t() if callable(t) else t
            tv = dim_vec(t)
            ext11.append(tv[0])
            ext12.append(tv[1])
            if i >= 1:
                try:
                    r = S1.is_direct_summand_of(M)
                    r = bool(r() if callable(r) else r)
                except Exception:
                    r = None
                if r:
                    ret.append(i)
            M = M.first_syzygy()
        res["ext11"] = ext11
        res["ext12"] = ext12
        res["return_degrees"] = ret
        # eventual periodicity: first (p,q) with Omega^p S ~ Omega^{p+q} S, p>=1
        syz = [S1]
        M2 = S1
        for i in range(N + 1):
            M2 = M2.first_syzygy()
            syz.append(M2)
        per = None
        for p_ in range(1, N + 1):
            for q in range(1, N + 1 - p_):
                try:
                    iso = syz[p_].isomorphic_to(syz[p_ + q])
                    iso = iso() if callable(iso) else iso
                except Exception:
                    iso = False
                if bool(iso):
                    per = [p_, q]
                    break
            if per:
                break
        res["eventual_period"] = per
        if n is not None and n <= 10:
            L = n + 1
            res["loop_power_minimal"] = loop_power_minimal(relnames, n, L)
        else:
            res["loop_power_minimal"] = None
    except Exception as exc:
        res["error"] = str(exc)[:200]
    print(json.dumps(res), flush=True)


if __name__ == "__main__":
    main()
