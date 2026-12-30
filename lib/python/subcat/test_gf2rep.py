"""Tests for gf2rep: Hom spaces, relation checks, and L_I fixed-point counts
against certified census values (image-closed thread ledger row 10)."""

from subcat.gf2rep import (
    GenCogenEngine,
    build_looptrap,
    build_two_socket_trap,
    build_loop,
    build_type_a,
    hom_basis,
    rank2,
    nullspace2,
)


def li_count(case) -> int:
    eng = GenCogenEngine(case)
    assert eng.relations_hold()
    _, _, h = eng.closures()
    return sum(1 for T in range(1 << eng.n) if h[T] == T)


def test_linear_algebra():
    assert rank2([0b110, 0b011, 0b101]) == 2
    # kernel of the 1x3 matrix (1 1 1) over GF(2) is 2-dimensional
    assert len(nullspace2([0b111], 3)) == 2


def test_hom_dims_projective_property():
    # For hereditary A3 linear, dim Hom(P_v, M) = dim M_v with P_v = M[v, 3].
    case = build_type_a("a3", 3, [(0, 1), (1, 2)])
    inds = {rep.name: rep for rep in case["inds"]}
    p1 = inds["M[1,3]"]
    for rep in case["inds"]:
        assert len(hom_basis(case["quiver"], p1, rep)) == rep.dims[0]


def test_certified_li_counts():
    assert li_count(build_type_a("a2", 2, [(0, 1)])) == 8
    assert li_count(build_type_a("a3", 3, [(0, 1), (1, 2)])) == 56
    assert li_count(build_loop("x3", 3)) == 4
    assert li_count(build_looptrap("lt2", 2)) == 20
    assert li_count(build_looptrap("lt3", 3)) == 40
    assert li_count(build_two_socket_trap("b2")) == 736
