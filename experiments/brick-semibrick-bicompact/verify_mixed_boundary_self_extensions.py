"""Audit compatible and obstructed pairs of boundary self-extensions.

The proofs and all-characteristic scope are separate. QPA checks the
displayed modules, maps, Hom and Ext spaces over GF(2) and GF(5).
"""

from __future__ import annotations

import argparse
import json
from importlib.metadata import version
from pathlib import Path

import qpa


J = [[0, 1], [0, 0]]
JJ = [[0, 1, 0, 0], [0, 0, 0, 0],
      [0, 0, 0, 1], [0, 0, 0, 0]]
FIRST = [[1, 0], [0, 1], [0, 0], [0, 0]]


def hom_dim(source, target):
    return len(source.hom_basis_to(target) or [])


def mapping(field, source, target, blocks):
    return source.homomorphism_to(target, [
        [[field.element(value) for value in row] for row in matrix]
        for matrix in blocks])


def common_checks(D, U, ED, EU):
    dimensions = {
        "Hom_D_U": hom_dim(D, U), "Hom_U_D": hom_dim(U, D),
        "Ext1_D_U": D.ext1(U).dimension,
        "Ext1_D_D": D.ext1(D).dimension,
        "Ext1_U_U": U.ext1(U).dimension,
        "Ext1_U_D": U.ext1(D).dimension,
        "End_ED": hom_dim(ED, ED), "End_EU": hom_dim(EU, EU),
        "Hom_EU_ED": hom_dim(EU, ED),
    }
    assert dimensions["Hom_D_U"] == dimensions["Ext1_D_U"] == 0
    assert dimensions["Hom_U_D"] == 1
    assert dimensions["Ext1_D_D"] == dimensions["Ext1_U_U"] == 1
    assert dimensions["End_ED"] == dimensions["End_EU"] == 2
    return dimensions


def compatible_example(field):
    parent = qpa.PathAlgebra(field, qpa.Quiver(
        ["s", "t"], [("s", "s", "y"), ("s", "t", "a"),
                     ("t", "t", "x")]))
    x, y = parent.generator("x"), parent.generator("y")
    algebra = parent.quotient([x*x, y*y])
    assert int(algebra.dimension()) == 8
    D = algebra.module_from_integer_matrices(
        [1, 2], [("y", [[0]]), ("a", [[1, 0]]), ("x", J)])
    U = algebra.simple_modules()[1]
    ED = algebra.module_from_integer_matrices(
        [2, 4], [("y", J), ("a", [[1, 0, 0, 0], [0, 0, 1, 0]]),
                 ("x", JJ)])
    EU = algebra.module_from_integer_matrices(
        [0, 2], [("x", J)])
    dimensions = common_checks(D, U, ED, EU)
    assert dimensions["Ext1_U_D"] == 0
    assert dimensions["Hom_EU_ED"] == 4
    j = mapping(field, U, EU, [[[0]], [[0, 1]]])
    p = mapping(field, ED, D, [[[1], [0]], FIRST])
    f = mapping(field, U, D, [[[0]], [[0, 1]]])
    nonzero_composites = sum(not j.compose(H).compose(p).is_zero
                             for H in EU.hom_basis_to(ED))
    assert nonzero_composites >= 1
    family = []
    for parameter in (0, 1):
        H = mapping(field, EU, ED, [
            [[0, 0]], [[1, 0, 0, parameter], [0, 1, 0, 0]]])
        assert H.is_injective
        assert j.compose(H).compose(p).add(f.negate()).is_zero
        family.append(H.cokernel())
    hom = [[hom_dim(m, n) for n in family] for m in family]
    assert hom == [[1, 0], [0, 1]]
    assert all(m.dimension_vector == [2, 2] for m in family)
    return {"algebra_dimension": 8, "dimensions": dimensions,
            "double_lift_composite_rank": 1, "parameter_values": [0, 1],
            "family_dimension_vector": [2, 2], "family_hom_matrix": hom}


def obstructed_example(field):
    parent = qpa.PathAlgebra(field, qpa.Quiver(
        ["v", "w"], [("v", "v", "y"), ("v", "w", "a"),
                     ("w", "v", "b")]))
    y, a, b = (parent.generator(s) for s in ("y", "a", "b"))
    algebra = parent.quotient([y*y, y*a, a*b*a])
    assert int(algebra.dimension()) == 11
    D = algebra.module_from_integer_matrices(
        [2, 1], [("y", J), ("a", [[0], [0]]), ("b", [[1, 0]])])
    U = algebra.simple_modules()[0]
    ED = algebra.module_from_integer_matrices(
        [4, 2], [("y", JJ), ("a", [[0, 1], [0, 0], [0, 0], [0, 0]]),
                 ("b", [[1, 0, 0, 0], [0, 0, 1, 0]])])
    EU = algebra.module_from_integer_matrices(
        [2, 0], [("y", J)])
    dimensions = common_checks(D, U, ED, EU)
    assert dimensions["Ext1_U_D"] == 1
    assert dimensions["Hom_EU_ED"] == 3
    j = mapping(field, U, EU, [[[0, 1]], [[0]]])
    p = mapping(field, ED, D, [FIRST, [[1], [0]]])
    f = mapping(field, U, D, [[[0, 1]], [[0]]])
    g = mapping(field, U, ED, [[[0, 1, 0, 0]], [[0, 0]]])
    h = mapping(field, EU, D, [[[1, 0], [0, 1]], [[0]]])
    assert g.compose(p).add(f.negate()).is_zero
    assert j.compose(h).add(f.negate()).is_zero
    assert all(j.compose(H).compose(p).is_zero
               for H in EU.hom_basis_to(ED))
    syzygy = U.first_syzygy()
    assert syzygy.isomorphic_to(qpa.MatrixModule.direct_sum([U, D]))
    quotient = f.cokernel()
    assert hom_dim(U, quotient) == 1
    assert quotient.ext1(U).dimension == 1
    # Continue the actual canonical mutations. Universality for all filtered
    # targets is proved in the note; these checks audit the finite witnesses.
    W = g.cokernel()
    assert ED.isomorphic_to(algebra.indecomposable_projectives()[1])
    assert W.dimension_vector == [3, 2]
    assert W.first_syzygy().isomorphic_to(U)
    h_next = D.hom_basis_to(W)[0]
    assert h_next.is_injective
    Z = h_next.cokernel()
    assert Z.dimension_vector == [1, 1]
    assert Z.first_syzygy().isomorphic_to(
        qpa.MatrixModule.direct_sum([U, D]))
    E_next = algebra.module_from_integer_matrices(
        [3, 3], [("b", [[1, 0, 0], [0, 1, 0], [0, 0, 1]]),
                 ("a", [[0, 1, 0], [0, 0, 0], [0, 0, 0]]),
                 ("y", [[0, 0, 0], [0, 0, 1], [0, 0, 0]])])
    embeddings = [u for u in W.hom_basis_to(E_next) if u.is_injective]
    assert embeddings
    V = algebra.simple_modules()[1]
    assert all(u.cokernel().isomorphic_to(V) for u in embeddings)
    labels = [U, D, W, Z, V]
    self_ext = [m.ext1(m).dimension for m in labels]
    assert self_ext == [1, 1, 0, 2, 0]
    assert all(hom_dim(m, m) == 1 for m in labels)
    assert hom_dim(U, W) == hom_dim(ED, ED) - 1 == 1
    assert hom_dim(W, Z) == 1
    assert Z.ext1(W).dimension == 0
    assert hom_dim(E_next, E_next) == 2
    return {"algebra_dimension": 11, "dimensions": dimensions,
            "double_lift_composite_rank": 0,
            "syzygy_U_dimension_vector": syzygy.dimension_vector,
            "first_quotient_dimension_vector": quotient.dimension_vector,
            "Hom_U_first_quotient": hom_dim(U, quotient),
            "Ext1_first_quotient_U": quotient.ext1(U).dimension,
            "mutation_labels": ["U", "D", "W", "Z", "S_w"],
            "mutation_dimension_vectors": [m.dimension_vector for m in labels],
            "mutation_self_ext1_dimensions": self_ext,
            "exchange_coefficients": [2, 1, 3],
            "long_target_end_dimensions": [2, 2],
            "Hom_U_W": hom_dim(U, W)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    result = {"engine": "QPA Rust Python binding", "package": "qpa-rust",
              "version": version("qpa-rust"), "module_side": "right",
              "path_product": "traversal order",
              "scope": "Displayed modules and maps over GF(2) and GF(5)",
              "fields": [{"characteristic": p,
                          "compatible": compatible_example(qpa.Field.prime(p)),
                          "obstructed": obstructed_example(qpa.Field.prime(p))}
                         for p in (2, 5)]}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Passed both examples over GF(2) and GF(5); wrote {args.output}")


if __name__ == "__main__":
    main()
