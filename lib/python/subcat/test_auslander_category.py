"""Unit tests for the GF(2) Auslander-category machinery.

Uses a hand-built category with two objects to avoid a GAP dependency:
the module category of A = k(1 -> 2) restricted to {P1, S2} (dims 2, 1),
with Hom(P1, S2) = 0, Hom(S2, P1) = span(soc inclusion), End = k each.
"""
from __future__ import annotations

from subcat.auslander_category import (
    AuslanderCategory,
    FunctorModule,
    factoring_ideal_components,
    kernel_basis,
    mat_mul,
    module_dim,
    projective_cover_lifts,
    rref,
    solve_in_span,
    top_vector,
)


def toy_parsed():
    # object 0 = P1 (dim 2, basis e1 at vertex 1, e2 at vertex 2),
    # object 1 = S2 (dim 1).
    # Hom(0,0) = <id>, Hom(1,1) = <id>, Hom(1,0) = <socle inclusion>,
    # Hom(0,1) = <top projection onto S2? none: P1 -> S2 is zero> = {}.
    images = {
        (0, 0): [[1, 0], [0, 1]],
        (1, 1): [[1]],
        (1, 0): [[0, 1]],
    }
    return {"dimensions": [2, 1], "images": images}


def test_rref_solve_kernel():
    assert rref([0b11, 0b01]) == [0b10, 0b01]
    assert solve_in_span([0b11, 0b01], 0b10) == 0b11
    assert solve_in_span([0b11], 0b01) is None
    # kernel of [[1,1],[1,1]] acting on row vectors
    assert kernel_basis([0b11, 0b11], 2) == [0b11]
    assert mat_mul([0b01, 0b10], [0b10, 0b01], 2) == [0b10, 0b01]


def test_category_and_modules():
    cat = AuslanderCategory(toy_parsed())
    assert cat.rad_end(0) == [] and cat.rad_end(1) == []
    # covariant projective at S2: components Hom(1, y):
    proj = FunctorModule(cat, True, [1])
    assert proj.amb_dim == [1, 1]  # Hom(1,0) and Hom(1,1)
    full = {0: [1], 1: [1]}
    # top of the full projective is at its own vertex only
    assert top_vector(proj, full) == [0, 1]
    # ideal of maps out of S2 factoring through add{P1}: the socle
    # inclusion S2 -> P1 composed with End(P1) spans Hom(1,0); nothing
    # reaches Hom(1,1) since Hom(0,1)=0.
    ideal = factoring_ideal_components(cat, proj, [0])
    assert [len(ideal[y]) for y in range(2)] == [1, 0]
    assert module_dim(ideal) == 1
    lifts = projective_cover_lifts(proj, ideal)
    assert len(lifts) == 1 and lifts[0][0] == 0


if __name__ == "__main__":
    test_rref_solve_kernel()
    test_category_and_modules()
    print("ok")


def test_hom_space_yoneda():
    from subcat.auslander_category import QuotientModule, hom_space

    cat = AuslanderCategory(toy_parsed())
    p0 = QuotientModule(FunctorModule(cat, True, [0]), {})
    p1 = QuotientModule(FunctorModule(cat, True, [1]), {})
    # Yoneda: Hom(P_x-hat, P_y-hat) = Hom_A(y, x)
    assert len(hom_space(p0, p1)) == len(cat.hom_basis(1, 0)) == 1
    assert len(hom_space(p1, p0)) == len(cat.hom_basis(0, 1)) == 0
    assert len(hom_space(p0, p0)) == 1
    assert len(hom_space(p1, p1)) == 1
    # simple quotient of p1 at its own vertex: kill the component at 0
    rels = {0: [1], 1: []}
    s1 = QuotientModule(FunctorModule(cat, True, [1]), rels)
    assert len(hom_space(p1, s1)) == 1
    assert len(hom_space(s1, p1)) == 0  # no section of the quotient
    assert len(hom_space(s1, s1)) == 1


def test_present_subquotient_and_pd():
    from subcat.auslander_category import (
        QuotientModule,
        module_pd_le_one,
        present_subquotient,
    )

    cat = AuslanderCategory(toy_parsed())
    # radical of P_1-hat (covariant at object 1 = S2): the component at
    # object 0 (the socle inclusion image)
    pm = FunctorModule(cat, True, [1])
    sub = {0: [1], 1: []}
    summands, rels = present_subquotient(pm, {0: [], 1: []}, sub)
    # rad(S2-hat) is spanned by the socle inclusion S2 -> P1, i.e. a
    # submodule with cover at object 0 and one relation direction
    assert summands == [0]
    q = QuotientModule(FunctorModule(cat, True, summands), rels)
    assert sum(q.dims()) == 1
    # projectives have pd 0 <= 1; the simple at object 1's quotient:
    p1 = QuotientModule(pm, {})
    assert module_pd_le_one(p1)
