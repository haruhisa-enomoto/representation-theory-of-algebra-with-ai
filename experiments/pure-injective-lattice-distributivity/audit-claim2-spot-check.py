#!/usr/bin/env python3
"""Audit spot-check for Claim 2 (maximal-outside-filter proof).

For each test lattice and prime field, this script checks the two
computational assertions of the proof note on concrete instances:

1. The recipe's injective I(x) is a direct summand of the regular
   coresolution term I^1 (right modules, minimal injective coresolution
   of A = direct sum of indecomposable projectives).
2. The interval submodule J[a,x] of I(x) satisfies
   Hom(J,A) = Ext^1(J,A) = 0, i.e. grade J >= 2.

Test lattices: M3, N5, a 6-element lattice with a nonconvex pentagon,
and a 6-element lattice with a nonconvex diamond (two x-choices).
"""

from __future__ import annotations

import itertools
import sys

import qpa


def order_from_covers(n, covers):
    leq = {(i, i) for i in range(n)}
    for a, b in covers:
        leq.add((a, b))
    changed = True
    while changed:
        changed = False
        for (a, b), (c, d) in itertools.product(list(leq), list(leq)):
            if b == c and (a, d) not in leq:
                leq.add((a, d))
                changed = True
    return leq


def all_paths(covers, src, dst):
    """All cover-paths src -> dst as lists of arrow indices."""
    out = {}
    for idx, (a, b) in enumerate(covers):
        out.setdefault(a, []).append((idx, b))
    results = []

    def dfs(v, acc):
        if v == dst:
            results.append(list(acc))
            return
        for idx, w in out.get(v, []):
            acc.append(idx)
            dfs(w, acc)
            acc.pop()

    dfs(src, [])
    return results


def build_incidence_algebra(n, covers, p):
    vertices = [f"v{i}" for i in range(n)]
    arrows = [(f"v{a}", f"v{b}", f"e{i}") for i, (a, b) in enumerate(covers)]
    parent = qpa.PathAlgebra(qpa.Field.prime(p), qpa.Quiver(vertices, arrows))

    def word(indices):
        value = parent.generator(f"e{indices[0]}")
        for i in indices[1:]:
            value = value * parent.generator(f"e{i}")
        return value

    relations = []
    for src in range(n):
        for dst in range(n):
            paths = all_paths(covers, src, dst)
            for left, right in itertools.combinations(paths, 2):
                relations.append(word(left) - word(right))
    return parent.quotient(relations)


def grade(module, regular, bound):
    hom = module.hom_basis_to(regular)
    if hom is None:
        raise RuntimeError("no Hom basis")
    if hom:
        return 0
    for degree in range(1, bound + 1):
        syzygy = module.nth_syzygy(degree - 1)
        if syzygy.ext1(regular).dimension:
            return degree
    return None


def check_case(name, n, covers, a, x, p):
    leq = order_from_covers(n, covers)
    algebra = build_incidence_algebra(n, covers, p)
    injectives = algebra.indecomposable_injectives()
    projectives = algebra.indecomposable_projectives()
    regular = qpa.MatrixModule.direct_sum(projectives)
    gd = max(s.projective_dimension(n) for s in algebra.simple_modules())

    # 1. I(x) is a direct summand of I^1.
    coresolution = regular.injective_resolution()
    term1 = coresolution.object(-2)
    decomposition = term1.decompose_with_multiplicities()
    summands = decomposition.basic_summands if decomposition else [term1]
    ix = injectives[x]
    occurrence = any(s.isomorphic_to(ix) for s in summands)

    # Sanity: I(x) has the expected thin dimension vector (ideal below x).
    expected_ix = [1 if (y, x) in leq else 0 for y in range(n)]
    assert list(ix.dimension_vector) == expected_ix, (name, "I(x) shape")

    # 2. J[a,x]: the submodule of I(x) supported on the interval [a,x].
    target = [1 if ((a, y) in leq and (y, x) in leq) else 0 for y in range(n)]
    matches = [
        inc.source
        for inc in ix.all_submodules().flattened
        if list(inc.source.dimension_vector) == target
    ]
    assert len(matches) == 1, (name, "interval submodule not unique")
    j = matches[0]
    g = grade(j, regular, gd)

    status = "OK" if (occurrence and g is not None and g >= 2) else "FAIL"
    print(
        f"[{status}] {name} GF({p}): gd={gd}, I({x}) in I^1: {occurrence}, "
        f"grade J[{a},{x}]={g}, dim J={j.dimension}"
    )
    return status == "OK"


CASES = [
    # (name, n, covers, a, x)
    # M3 diamond: 0 < 1,2,3 < 4; recipe q=2, p=1 gives x=2.
    ("M3-diamond", 5, [(0, 1), (0, 2), (0, 3), (1, 4), (2, 4), (3, 4)], 0, 2),
    # N5 pentagon: 0<1<2<4, 0<3<4; recipe q=1, r=2 gives x=1.
    ("N5-pentagon", 5, [(0, 1), (1, 2), (2, 4), (0, 3), (3, 4)], 0, 1),
    # Nonconvex pentagon: chain 0<1<2<3<5 and 0<4<5; pentagon {0,1,3,4,5}
    # with q=1, r=3; x = max{y : 1<=y, 3 not<=y} = 2, outside the pentagon.
    ("nonconvex-pentagon", 6,
     [(0, 1), (1, 2), (2, 3), (3, 5), (0, 4), (4, 5)], 0, 2),
    # Nonconvex diamond: atoms 1,2,3; 1<4<5; 2,3<5; diamond {0,1,2,3,5}.
    # Recipe with q=2, p=1: x=2.
    ("nonconvex-diamond-x2", 6,
     [(0, 1), (0, 2), (0, 3), (1, 4), (4, 5), (2, 5), (3, 5)], 0, 2),
    # Same lattice, recipe with q=1, p=2: x = max{y : 1<=y, 2 not<=y} = 4,
    # outside the diamond.
    ("nonconvex-diamond-x4", 6,
     [(0, 1), (0, 2), (0, 3), (1, 4), (4, 5), (2, 5), (3, 5)], 0, 4),
]


def main():
    ok = True
    for p in (2, 3):
        for name, n, covers, a, x in CASES:
            ok &= check_case(name, n, covers, a, x, p)
    print("ALL OK" if ok else "FAILURES PRESENT")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
