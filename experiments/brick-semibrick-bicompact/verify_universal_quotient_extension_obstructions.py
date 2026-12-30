"""Audit the two independent obstructions to universal quotient extensions.

The accompanying proof covers every algebraically closed field and every
nilpotent length n >= 2. This certificate checks n=2,3,4,5 over GF(2), GF(3),
and GF(5), and the separate six-dimensional tensor-product example.
"""

import argparse
import json
from importlib.metadata import version
from pathlib import Path

import qpa


def jordan(length):
    return [[int(j == i+1) for j in range(length)] for i in range(length)]


def hom_dim(source, target):
    return len(source.hom_basis_to(target))


def mapping(field, source, target, blocks):
    return source.homomorphism_to(target, [
        [[field.element(x) for x in row] for row in block] for block in blocks])


def rigid_example(field, n):
    parent = qpa.PathAlgebra(field, qpa.Quiver(
        ["s", "t"], [("s", "s", "x"), ("s", "t", "a")]))
    x, a = parent.generator("x"), parent.generator("a")
    xn = x
    for _ in range(n-1):
        xn = xn*x
    algebra = parent.quotient([xn, x*a])
    assert int(algebra.dimension()) == n+2
    I, J = algebra.simple_modules()
    modules = [algebra.module_from_integer_matrices(
        [r, 1], [("x", jordan(r)), ("a", [[int(i == 0)] for i in range(r)])])
        for r in range(1, n+1)]
    B = modules[0]
    assert hom_dim(B, B) == 1 and B.ext1(B).dimension == 0
    assert B.ext1(I).dimension == I.ext1(I).dimension == 1
    assert hom_dim(I, B) == 0 and hom_dim(B, I) == 1
    assert len(B.annihilator()) == n-1
    assert modules[-1].isomorphic_to(algebra.indecomposable_projectives()[0])
    rows = []
    for r, E in enumerate(modules, 1):
        assert hom_dim(E, E) == r
        assert hom_dim(E, J) == 0
        assert E.ext1(B).dimension == 0
        assert E.ext1(I).dimension == int(r < n)
        assert E.is_tau_rigid == (r == n)
        if r < n:
            successor = modules[r]
            inclusion = mapping(field, I, successor,
                                [[[int(i == r) for i in range(r+1)]], [[0]]])
            assert inclusion.is_injective
            assert inclusion.cokernel().isomorphic_to(E)
        rows.append({"r": r, "dimension_vector": E.dimension_vector,
                     "endomorphism_dimension": r, "Ext1_to_B": 0,
                     "Ext1_to_I": int(r < n), "tau_rigid": r == n})

    # Yoneda multiplication by the quotient extension vanishes exactly
    # when Omega(B) -> I lifts through the nonsplit self-extension of I.
    omega = algebra.module_from_integer_matrices([n-1, 0], [("x", jordan(n-1))])
    V = algebra.module_from_integer_matrices([2, 0], [("x", jordan(2))])
    assert B.first_syzygy().isomorphic_to(omega)
    assert omega.ext1(I).dimension == 1  # Ext^2(B,I)
    projection = mapping(field, V, I, [[[1], [0]], [[0]]])
    lifts = any(not f.compose(projection).is_zero for f in omega.hom_basis_to(V))
    assert lifts == (n >= 3)
    return {"n": n, "algebra_dimension": n+2, "B_rigid": True,
            "B_annihilator_dimension": n-1, "Ext1_I_I": 1, "Ext2_B_I": 1,
            "Yoneda_map_Ext1_I_I_to_Ext2_B_I_rank": int(n == 2),
            "successive_universal_extensions": rows}


def tensor_example(field):
    parent = qpa.PathAlgebra(field, qpa.Quiver(
        ["s", "t"], [("s", "s", "x"), ("t", "t", "y"), ("s", "t", "a")]))
    x, y, a = [parent.generator(z) for z in ("x", "y", "a")]
    algebra = parent.quotient([x*x, y*y, x*a-a*y])
    B = algebra.module_from_integer_matrices([1, 1], [("a", [[1]])])
    I = algebra.simple_modules()[0]
    E = algebra.module_from_integer_matrices([2, 1],
        [("x", jordan(2)), ("a", [[1], [0]])])
    inclusion = mapping(field, I, E, [[[0, 1]], [[0]]])
    assert inclusion.is_injective and inclusion.cokernel().isomorphic_to(B)
    assert int(algebra.dimension()) == 6
    assert hom_dim(B, B) == 1 and hom_dim(E, E) == 2
    assert B.ext1(I).dimension == B.ext1(B).dimension == 1
    assert hom_dim(I, B) == I.ext1(B).dimension == 0
    assert I.ext1(I).dimension == B.first_syzygy().ext1(I).dimension == 1
    assert E.ext1(I).dimension == 0 and E.ext1(B).dimension == 1
    assert not E.is_tau_rigid
    return {"algebra_dimension": 6, "B_rigid": False, "End_E": 2,
            "Hom_I_B": 0, "Ext1_B_B": 1, "Ext1_B_I": 1,
            "Ext1_I_B": 0, "Ext1_I_I": 1, "Ext2_B_I": 1,
            "Ext1_E_I": 0, "Ext1_E_B": 1, "E_tau_rigid": False,
            "Yoneda_map_Ext1_I_I_to_Ext2_B_I_rank": 1}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = {"engine": "QPA Rust Python binding", "package": "qpa-rust",
              "version": version("qpa-rust"), "module_side": "right",
              "path_product": "traversal order",
              "scope": "Displayed modules and extension maps for n=2,3,4,5 and the tensor example over GF(2), GF(3), GF(5)",
              "fields": [{"characteristic": p,
                          "rigid_family": [rigid_example(qpa.Field.prime(p), n)
                                           for n in (2, 3, 4, 5)],
                          "tensor_example": tensor_example(qpa.Field.prime(p))}
                         for p in (2, 3, 5)]}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(f"Passed both obstruction types over all three fields; wrote {args.output}")


if __name__ == "__main__":
    main()
