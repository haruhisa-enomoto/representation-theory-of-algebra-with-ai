"""Check a tilting pair with different Cartan traces, using Python QPA.

Run from the repository root with uv run. All algebra and module operations
are delegated to QPA. The accompanying proof establishes arbitrary-field scope.
"""

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa


def check_field(field, label):
    path = qpa.PathAlgebra(
        field, qpa.Quiver(["1", "2"], [("1", "1", "a"), ("1", "2", "b")])
    )
    a, b = path.generator("a"), path.generator("b")
    algebra = path.quotient([a * a, a * b])
    projective = algebra.module_from_integer_matrices(
        [2, 1], [("a", [[0, 1], [0, 0]]), ("b", [[1], [0]])]
    )
    quotient = algebra.module_from_integer_matrices(
        [2, 0], [("a", [[0, 1], [0, 0]])]
    )
    modules = [projective, quotient]
    scalar_matrices = lambda matrices: [
        [[field.element(x) for x in row] for row in matrix]
        for matrix in matrices
    ]
    # QPA uses a 1-by-1 zero sentinel when a map has a zero vertex space.
    f = projective.homomorphism_to(
        quotient, scalar_matrices([[[1, 0], [0, 1]], [[0]]])
    )
    g = quotient.homomorphism_to(
        projective, scalar_matrices([[[0, 1], [0, 0]], [[0]]])
    )
    hom_dimensions = [[len(u.hom_basis_to(v)) for v in modules] for u in modules]
    ext_dimensions = [[u.ext1(v).dimension for v in modules] for u in modules]
    projective_dimensions = [u.projective_dimension(2) for u in modules]
    assert projective.is_projective
    assert projective.isomorphic_to(algebra.indecomposable_projectives()[0])
    assert f.cokernel().is_zero
    kernel = f.kernel()
    assert kernel.is_projective and kernel.dimension_vector == [0, 1]
    assert kernel.isomorphic_to(algebra.indecomposable_projectives()[1])
    assert hom_dimensions == [[2, 2], [1, 2]]
    assert ext_dimensions == [[0, 0], [0, 0]]
    assert projective_dimensions == [0, 1]
    fg, gf = f.compose(g), g.compose(f)
    assert not fg.is_zero and not gf.is_zero
    assert fg.compose(f).vertex_matrices[0] == scalar_matrices([[[0, 1], [0, 0]]])[0]
    assert gf.compose(g).is_zero
    assert fg.compose(fg).is_zero and gf.compose(gf).is_zero
    tilting = qpa.MatrixModule.direct_sum(modules)
    endomorphism_dimension = tilting.endomorphism_algebra().dimension
    assert endomorphism_dimension == 7

    # Conventional End(T) multiplication reverses the arrows of the category
    # of maps: x corresponds to g and y corresponds to f.
    other_path = qpa.PathAlgebra(
        field, qpa.Quiver(["1", "2"], [("1", "2", "x"), ("2", "1", "y")])
    )
    x, y = other_path.generator("x"), other_path.generator("y")
    other = other_path.quotient([x * y * x])
    cartan_a = [p.dimension_vector for p in algebra.indecomposable_projectives()]
    cartan_b = [p.dimension_vector for p in other.indecomposable_projectives()]
    assert cartan_a == [[2, 1], [0, 1]]
    assert cartan_b == [[2, 1], [2, 2]]
    assert cartan_b == [list(row) for row in zip(*hom_dimensions)]
    assert int(algebra.dimension()) == 4 and int(other.dimension()) == 7
    assert sum(cartan_a[i][i] for i in range(2)) == 3
    assert sum(cartan_b[i][i] for i in range(2)) == 4

    encode = lambda matrices: [
        [[str(x) for x in row] for row in matrix] for matrix in matrices
    ]
    return {
        "field": label,
        "algebra_dimensions": [4, 7],
        "cartan_A": cartan_a,
        "cartan_B": cartan_b,
        "cartan_traces": [3, 4],
        "tilting_summand_dimensions": [m.dimension_vector for m in modules],
        "tilting_summand_projective_dimensions": projective_dimensions,
        "hom_dimensions": hom_dimensions,
        "ext1_dimensions": ext_dimensions,
        "f_kernel_dimension": kernel.dimension_vector,
        "f_kernel_projective": kernel.is_projective,
        "f_cokernel_zero": f.cokernel().is_zero,
        "f_vertex_matrices": encode(f.vertex_matrices),
        "g_vertex_matrices": encode(g.vertex_matrices),
        "fgf_vertex_matrices": encode(fg.compose(f).vertex_matrices),
        "gfg_zero": gf.compose(g).is_zero,
        "endomorphism_dimension": endomorphism_dimension,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    cases = [check_field(qpa.Field.rational(), "Q"), check_field(qpa.Field.prime(2), "F_2")]
    certificate = {
        "created": datetime.now().astimezone().isoformat(),
        "engine": "Python QPA (qpa-rust)",
        "engine_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "module_side": "right",
        "path_products": "traversal order",
        "cartan_convention": "row i is dimvec(e_i A)",
        "A": {"vertices": ["1", "2"], "arrows": [["1", "1", "a"], ["1", "2", "b"]], "relations": [["a", "a"], ["a", "b"]]},
        "B": {"vertices": ["1", "2"], "arrows": [["1", "2", "x"], ["2", "1", "y"]], "relations": [["x", "y", "x"]]},
        "cases": cases,
    }
    if args.verify:
        recorded = json.loads(args.verify.read_text())
        for key in ("module_side", "path_products", "cartan_convention", "A", "B", "cases"):
            assert recorded[key] == certificate[key], key
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(json.dumps({"verified": True, "fields": ["Q", "F_2"], "cartan_traces": [3, 4]}))


if __name__ == "__main__":
    main()
