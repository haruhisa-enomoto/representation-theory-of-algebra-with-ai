"""Omega-graph probe for the hard-core Klein example.

Decompose Omega^i S_1 (i <= N) into indecomposables, identify isoclasses,
and look for an Omega-cycle through a summand with S_1 in its top.
argv[1] = comma-separated options for klein_worker's algebra (same menu),
argv[2] = N.
"""
import json
import sys

import qpa

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from klein_worker import OPTIONS, BASE  # noqa: E402


def as_int(v):
    v = v() if callable(v) else v
    return int(str(v))


def dim_vec(m):
    dv = m.dimension_vector
    dv = dv() if callable(dv) else dv
    return [int(str(t)) for t in dv]


def iso(m, n):
    try:
        r = m.isomorphic_to(n)
        r = r() if callable(r) else r
        return bool(r)
    except Exception:
        return False


def main():
    opts = [o for o in sys.argv[1].split(",") if o]
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    ba = "noba" not in opts
    opts = [o for o in opts if o != "noba"]
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver.indexed(2, [(1, 1, "x"), (2, 2, "s"), (2, 2, "t"), (1, 2, "a"), (2, 1, "b")])
    parent = qpa.PathAlgebra(field, quiver)
    x, s, t, a, b = (parent.generator(n) for n in "xstab")
    rels = [r(x, s, t, a, b) for r in BASE] + ([b * a] if ba else []) + [OPTIONS[o](x, s, t, a, b) for o in opts]
    A = parent.quotient(rels)
    print("dim A =", as_int(A.dimension))
    S1 = list(A.simple_modules())[0]
    # registry of indecomposable isoclasses
    reg = []  # list of (name, module, dimvec, topvec)

    def name_of(m):
        for nm, mm, dv, tv in reg:
            if dim_vec(mm) == dim_vec(m) and iso(mm, m):
                return nm
        tp = m.top()
        tp = tp() if callable(tp) else tp
        nm = f"N{len(reg)}"
        reg.append((nm, m, dim_vec(m), dim_vec(tp)))
        return nm

    M = S1
    layers = []
    for i in range(N + 1):
        dec = M.decompose()
        dec = list(dec() if callable(dec) else dec)
        names = [name_of(mm) for mm in dec]
        layers.append(names)
        print(f"Omega^{i} S1 = {names}")
        M = M.first_syzygy()
    print("registry:")
    for nm, mm, dv, tv in reg:
        print(f"  {nm}: dimvec {dv}, top {tv}")
    # Omega-graph edges: for each registered indecomposable, summands of its syzygy
    edges = {}
    for nm, mm, dv, tv in list(reg):
        try:
            om = mm.first_syzygy()
            dec = om.decompose()
            dec = list(dec() if callable(dec) else dec)
            edges[nm] = [name_of(d) for d in dec if not bool((d.is_projective() if callable(d.is_projective) else d.is_projective))]
        except Exception as exc:
            edges[nm] = f"err {exc}"
    print("Omega-graph edges (N -> summands of Omega N, non-projective):")
    for k, v in edges.items():
        print(f"  {k} -> {v}")
    # cycles through nodes with S1 in top
    marked = [nm for nm, mm, dv, tv in reg if tv[0] > 0]
    print("nodes with S1 in top:", marked)
    # DFS for cycles
    def reach(start):
        seen, stack = set(), [start]
        while stack:
            u = stack.pop()
            for w in (edges.get(u) or []):
                if isinstance(edges.get(u), str):
                    continue
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
        return seen
    for nm in marked:
        r = reach(nm)
        print(f"  {nm} on a cycle: {nm in r}; reaches {sorted(r)}")


if __name__ == "__main__":
    main()
