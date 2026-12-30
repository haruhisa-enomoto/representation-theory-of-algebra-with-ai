#!/usr/bin/env python3
"""Chi for the nonstandard algebras of type (D_{3m}, 1/3, 1), m = 2, 3, 4.

The representation-finite self-injective NONSTANDARD algebras exist only in
characteristic 2, as socle deformations of the standard algebras of type
(D_{3m}, 1/3, 1), m >= 2 (Riedtmann; presentation quoted from Dugas,
arXiv:0808.1311 Section 6): quiver = an m-cycle alpha_1, ..., alpha_m with a
loop beta at vertex 1; relations (function-style)

  (i)   alpha_m ... alpha_1 = beta^2
  (ii)  the (m+1)-fold cyclic composites vanish
  (iii) alpha_1 alpha_m = alpha_1 beta alpha_m       [nonstandard]
        alpha_1 alpha_m = 0                          [standard partner]

These algebras are NOT special biserial, so Conjecture A demands chi > n
strictly.  chi is the magnitude: the sum of the entries of the inverse of
the Hom-matrix Z_ij = dim Hom(M_i, M_j) over all indecomposables.

Verified values: chi = 3m - 2 (surplus 2(m-1) > 0) for m = 2, 3, 4, 5, and the
m = 2 standard partner has the SAME chi = 4 — magnitude does not separate a
socle deformation from its standard form, consistent with Claim 30's
cover-free surplus formula being AR-quiver-level.  Since chi - n is
invariant under Drozd-Kirichenko rejection, these algebras never reach a
mesh-balanced terminal state and never enter the equality induction.

Exit 0 iff every predicted value is reproduced.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))

import qpa  # noqa: E402
from ar_knitting_qpa import knit_indecomposables  # noqa: E402


def value(obj):
    return obj() if callable(obj) else obj


def invert(matrix):
    n = len(matrix)
    work = [
        [Fraction(matrix[i][j]) for j in range(n)]
        + [Fraction(1 if i == j else 0) for j in range(n)]
        for i in range(n)
    ]
    for col in range(n):
        pivot = next((r for r in range(col, n) if work[r][col] != 0), None)
        assert pivot is not None, "Hom matrix singular"
        work[col], work[pivot] = work[pivot], work[col]
        scale = work[col][col]
        work[col] = [x / scale for x in work[col]]
        for r in range(n):
            if r != col and work[r][col] != 0:
                factor = work[r][col]
                work[r] = [x - factor * y for x, y in zip(work[r], work[col])]
    return [row[n:] for row in work]


def build(m: int, deformed: bool):
    field = qpa.Field.prime(2)
    vertices = [f"v{i}" for i in range(1, m + 1)]
    arrows = [
        (f"v{i}", f"v{i % m + 1}", f"a{i}") for i in range(1, m + 1)
    ] + [("v1", "v1", "b")]
    parent = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    a = [parent.generator(f"a{i}") for i in range(1, m + 1)]
    b = parent.generator("b")
    cycle = a[0]
    for gen in a[1:]:
        cycle = cycle * gen
    relations = [cycle - b * b]
    for start in range(m):
        word = a[start]
        for step in range(1, m + 1):
            word = word * a[(start + step) % m]
        relations.append(word)
    tail = a[m - 1] * a[0]
    if deformed:
        relations.append(a[m - 1] * b * a[0] - tail)
    else:
        relations.append(tail)
    return parent.quotient(relations)


def analyze(algebra, cap):
    result = knit_indecomposables(algebra, cap=cap)
    assert result.exhausted, "knitting did not exhaust"
    modules = list(result.modules)
    z = [
        [len(mi.hom_basis_to(mj) or []) for mj in modules]
        for mi in modules
    ]
    chi = sum(sum(row, Fraction(0)) for row in invert(z))
    return chi, len(modules)


def main() -> int:
    ok = True

    def check(tag, got, want):
        nonlocal ok
        mark = "ok" if got == want else "MISMATCH"
        if got != want:
            ok = False
        print(f"  {tag}: got={got} expected={want} [{mark}]")

    for m, dim, count in ((2, 10, 20), (3, 18, 48), (4, 28, 88), (5, 40, 140)):
        algebra = build(m, deformed=True)
        qa = qpa.QuiverAlgebra.from_quotient_algebra(algebra)
        print(f"nonstandard m={m}:")
        check("dim", int(value(algebra.dimension)), dim)
        check("selfinjective", value(qa.is_selfinjective_algebra), True)
        check("special_biserial", value(algebra.is_special_biserial), False)
        chi, n_mod = analyze(algebra, cap=40 * m * m)
        check("indecomposables", n_mod, count)
        check("chi", chi, 3 * m - 2)

    algebra = build(2, deformed=False)
    qa = qpa.QuiverAlgebra.from_quotient_algebra(algebra)
    print("standard partner m=2:")
    check("dim", int(value(algebra.dimension)), 10)
    check("selfinjective", value(qa.is_selfinjective_algebra), True)
    check("special_biserial", value(algebra.is_special_biserial), False)
    chi, n_mod = analyze(algebra, cap=100)
    check("indecomposables", n_mod, 20)
    check("chi", chi, 4)

    print("ALL OK" if ok else "MISMATCHES PRESENT")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
