"""Check the proper wide model of the faithful quotient-extension witness."""

import argparse
import json
from importlib.metadata import version
from pathlib import Path

import qpa


ARROWS = [("0", "2", "a"), ("0", "4", "c"), ("1", "0", "u"),
          ("2", "0", "b"), ("3", "2", "v"), ("4", "0", "d"),
          ("5", "4", "w")]
B_MATRICES = {
    "a": [[1, 0], [0, 1], [0, 0]],
    "c": [[-1, 0], [0, 1], [0, 0]],
    "u": [[1, 0, 0], [0, 1, 0]],
    "b": [[0, 0, 0], [0, 0, 1]],
    "v": [[-1, -1]],
    "d": [[0, 0, 0], [0, 0, -1]],
    "w": [[0, -1]],
}


def audit(characteristic):
    field = qpa.Field.prime(characteristic)
    parent = qpa.PathAlgebra(field, qpa.Quiver([str(i) for i in range(6)], ARROWS))
    a, c, u, b, v, d, w = [parent.generator(s[2]) for s in ARROWS]
    algebra = parent.quotient([a*b+c*d, b*a, b*c, d*a, d*c])
    B = algebra.module_from_integer_matrices([3, 2, 2, 1, 2, 1], list(B_MATRICES.items()))
    I = algebra.module_from_integer_matrices([1, 1, 0, 0, 0, 0], [("u", [[1]])])
    K = algebra.module_from_integer_matrices([1, 0, 1, 1, 1, 1],
                                            [(s, [[1]]) for s in ("b", "v", "d", "w")])
    simples = algebra.simple_modules()
    semibrick = [I, simples[2], simples[4], K]
    hom = [[len(M.hom_basis_to(N)) for N in semibrick] for M in semibrick]
    assert hom == [[int(i == j) for j in range(4)] for i in range(4)]
    II = qpa.MatrixModule.direct_sum([I, I])
    blocks = [[[1, 0], [0, 1], [0, 0]], [[1, 0], [0, 1]],
              [[0], [0]], [[0]], [[0], [0]], [[0]]]
    evaluation = B.homomorphism_to(II, [
        [[field.element(x) for x in row] for row in block] for block in blocks])
    assert evaluation.is_surjective
    assert evaluation.kernel().isomorphic_to(
        qpa.MatrixModule.direct_sum([K, simples[2], simples[4]]))

    star_arrows = [("C", s, "a"+s) for s in ("P", "Q", "L")]
    star_arrows += [(s, "C", "b"+s) for s in ("P", "Q", "L")]
    star = qpa.PathAlgebra(field, qpa.Quiver(["C", "P", "Q", "L"], star_arrows))
    out = [star.generator("a"+s) for s in ("P", "Q", "L")]
    back = [star.generator("b"+s) for s in ("P", "Q", "L")]
    gamma = star.quotient([sum((out[i]*back[i] for i in range(1, 3)), out[0]*back[0])]
                          + [x*y for x in back for y in out])
    G = gamma.module_from_integer_matrices([2, 1, 1, 1],
        [("aP", [[1], [-1]]), ("aQ", [[-1], [0]]), ("aL", [[0], [-1]])])
    forward = algebra.module_from_integer_matrices([3, 2, 2, 1, 2, 1], [
        ("a", [[1, 0], [-1, -1], [0, 0]]),
        ("c", [[-1, 0], [0, 1], [0, 0]]),
        ("u", [[1, 0, 0], [0, 1, 0]]),
        ("b", [[0, 0, 0], [0, 0, 1]]), ("v", [[0, 1]]),
        ("d", [[0, 0, 0], [0, 0, 1]]), ("w", [[0, 1]])])
    assert forward.isomorphic_to(B)
    assert int(algebra.dimension()) == 19 and int(gamma.dimension()) == 12
    assert len(B.annihilator()) == 0 and len(G.annihilator()) == 5
    assert B.ext1(I).dimension == 1
    assert B.ext1(B).dimension == G.ext1(G).dimension == 0
    simple_tests = [
        {"vertex": i, "Hom_B_simple": len(B.hom_basis_to(S)),
         "Ext1_B_simple": B.ext1(S).dimension}
        for i, S in enumerate(simples)]
    assert all(row["Ext1_B_simple"] == 0 for row in simple_tests if row["Hom_B_simple"])
    submodules = B.all_submodules().flattened
    brick_quotients = []
    for inclusion in submodules:
        quotient = inclusion.cokernel()
        if quotient.is_zero or len(quotient.hom_basis_to(quotient)) != 1:
            continue
        if any(quotient.dimension_vector == old.dimension_vector
               and quotient.isomorphic_to(old) for old in brick_quotients):
            continue
        brick_quotients.append(quotient)
    quotient_ext = [B.ext1(Q).dimension for Q in brick_quotients]
    assert all(e == int(Q.isomorphic_to(I)) for Q, e in zip(brick_quotients, quotient_ext))
    faithful_parent = qpa.PathAlgebra(field, qpa.Quiver(
        ["C", "P", "Q", "L"], [("C", s, "a"+s) for s in ("P", "Q", "L")]))
    faithful_algebra = faithful_parent.quotient([])
    G_faithful = faithful_algebra.module_from_integer_matrices([2, 1, 1, 1],
        [("aP", [[1], [-1]]), ("aQ", [[-1], [0]]), ("aL", [[0], [-1]])])
    assert len(G_faithful.annihilator()) == 0
    assert G_faithful.is_tau_rigid
    assert G_faithful.ext1(faithful_algebra.simple_modules()[0]).dimension == 0
    return {"characteristic": characteristic, "ambient_dimension": 19,
            "wide_model_dimension": 12, "simple_hom_matrix": hom,
            "wide_simple_dimension_vectors": [M.dimension_vector for M in semibrick],
            "evaluation_kernel_dimension": evaluation.kernel().dimension_vector,
            "ambient_B_annihilator_dimension": 0,
            "model_B_annihilator_dimension": 5, "Ext1_B_I": 1,
            "simple_quotient_tests": simple_tests,
            "number_of_submodules": len(submodules),
            "brick_quotient_dimension_vectors": [Q.dimension_vector for Q in brick_quotients],
            "brick_quotient_ext1_dimensions": quotient_ext,
            "unique_brick_quotient_Ext_witness": "I",
            "faithful_quotient_model_dimension": int(faithful_algebra.dimension()),
            "faithful_quotient_model_B_tau_rigid": True,
            "model_B_dimension_vector": G.dimension_vector}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    result = {"engine": "QPA Rust Python binding", "package": "qpa-rust",
              "version": version("qpa-rust"), "module_side": "right",
              "path_product": "traversal", "scope":
              "All submodules and brick quotients of the displayed B over GF(2), GF(3), GF(5), plus the displayed wide-model checks",
              "fields": [audit(p) for p in (2, 3, 5)]}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(f"Passed all three fields; wrote {args.output}")


if __name__ == "__main__":
    main()
