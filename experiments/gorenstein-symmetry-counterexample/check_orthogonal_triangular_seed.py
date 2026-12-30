"""Verify the ordinary modules and Euler action for the rational 600-dimensional twist."""

import argparse
import hashlib
import json
import platform
from importlib.metadata import version
from pathlib import Path

import qpa
import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "data/gorenstein-symmetry-counterexample/liu_shen_phantom_seed_maps.json"
OUTPUT = ROOT / "data/gorenstein-symmetry-counterexample/orthogonal-triangular-seed.json"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build(source):
    field = qpa.Field.rational()
    arrows = ([("1", "2", f"a{i}") for i in range(1, 5)]
              + [("2", "3", f"b{i}") for i in range(1, 6)]
              + [("h", "2", "u"), ("h", "2", "v")])
    path = qpa.PathAlgebra(field, qpa.Quiver(["1", "2", "3", "h"], arrows))
    relations = []
    for row in source["relations"]:
        terms = [(path.generator(f"a{i}") * path.generator(f"b{j}")).scale_left(field.element(c))
                 for c, j, i in row]
        relation = terms[0]
        for term in terms[1:]:
            relation = relation + term
        relations.append(relation)
    relations.append(path.generator("u") * path.generator("b1")
                     + path.generator("v") * path.generator("b3"))
    algebra = path.quotient(relations)
    raw = source["modules"]["G"]
    matrices = [(f"{prefix}{j}", [list(col) for col in zip(*matrix)])
                for prefix in ("a", "b") for j, matrix in enumerate(raw[prefix], 1)]
    last = algebra.module_from_integer_matrices([1, 2, 4, 0], matrices)
    quotient = algebra.module_from_integer_matrices([1, 1, 0, 0], [("a2", [[1]])])
    return algebra, last, quotient


def ext_dimensions(source, target):
    return [source.hom_dimension_to(target), source.ext1_dimension(target),
            source.nth_syzygy(1).ext1_dimension(target)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=INPUT)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    algebra, last, quotient = build(json.loads(args.source.read_text()))
    simples = algebra.simple_modules()
    complement = simples[3]
    assert all(module.projective_resolution().object(3).is_zero for module in simples)
    resolution = last.projective_resolution()
    dual_second = resolution.differential(2).nakayama()
    dual_first = resolution.differential(1).nakayama()
    shifted_serre = dual_second.kernel()
    assert dual_first.cokernel().is_zero
    assert dual_second.image_module().dimension_vector == dual_first.kernel().dimension_vector
    assert dual_second.compose(dual_first).is_zero
    assert shifted_serre.dimension_vector == [6, 3, 1, 5]

    extension = quotient.ext1(shifted_serre)
    assert extension.dimension == 1
    pushout = extension.syzygy_inclusion.push_out_with(extension.basis[0])
    assert pushout is not None
    middle = pushout[0].range
    assert middle.dimension_vector == [7, 4, 1, 5]
    pairs = {
        "L_to_L": (last, last), "L_to_H": (last, complement), "H_to_L": (complement, last),
        "L_to_K": (last, quotient), "K_to_P": (quotient, shifted_serre),
        "L_to_P": (last, shifted_serre), "L_to_Z": (last, middle),
    }
    extensions = {name: ext_dimensions(x, y) for name, (x, y) in pairs.items()}
    assert extensions == {
        "L_to_L": [1, 0, 0], "L_to_H": [0, 0, 0], "H_to_L": [0, 0, 0],
        "L_to_K": [0, 1, 0], "K_to_P": [0, 1, 0], "L_to_P": [0, 0, 1],
        "L_to_Z": [0, 0, 0],
    }
    cartan = sp.Matrix([m.dimension_vector for m in algebra.indecomposable_projectives()]).T
    l, h, k, p, z = (sp.Matrix(m.dimension_vector)
                      for m in (last, complement, quotient, shifted_serre, middle))
    tensor = (cartan.T - (l + h) * l.T - z * k.T) * cartan.inv()
    polynomial = [int(value) for value in tensor.charpoly().all_coeffs()]
    assert polynomial == [1, -85, 750, -252, 0]
    assert sp.Matrix.hstack(l, h, k, p).det() == -13
    euler = cartan.inv().T
    v = sp.Matrix([10, 17, 24, 0])
    plane = sp.Matrix.hstack(h, v)
    assert plane.T * euler * l == sp.zeros(2, 1)
    assert l.T * euler * plane == sp.zeros(1, 2)
    restricted = plane.T * euler * plane
    assert restricted == sp.Matrix([[1, -10], [0, -75]])
    serre_h = cartan.T * cartan.inv() * h
    assert serre_h == sp.Matrix([5, 3, 1, 6])
    base_dimension = int(algebra.dimension())
    new_dimension = complement.dimension**2 + shifted_serre.dimension**2
    bimodule_dimension = complement.dimension * last.dimension + shifted_serre.dimension * quotient.dimension
    dimension = 2 * (base_dimension + new_dimension + bimodule_dimension)
    assert (base_dimension, new_dimension, bimodule_dimension, dimension) == (37, 226, 37, 600)
    result = {
        "field": "Q", "python": platform.python_version(), "qpa_rust": version("qpa-rust"),
        "sympy": sp.__version__, "source_sha256": digest(args.source),
        "verifier_sha256": digest(Path(__file__)), "convention": "QPA right rows over the opposite",
        "vertex_order": ["1", "2", "3", "h"], "extra_relation_in_traversal_order": "u*b1 + v*b3",
        "ext_dimensions_0_1_2": extensions, "shifted_serre_dimension_vector": shifted_serre.dimension_vector,
        "middle_dimension_vector": middle.dimension_vector, "cartan": cartan.tolist(),
        "transfer": tensor.tolist(), "characteristic_polynomial_coefficients": polynomial,
        "common_euler_orthogonal_basis_columns": plane.tolist(),
        "euler_on_common_orthogonal": restricted.tolist(), "serre_simple_h": list(serre_h),
        "old_dimension": base_dimension, "new_dimension": new_dimension,
        "bimodule_dimension": bimodule_dimension, "algebra_dimension": dimension,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, default=int) + "\n")
    print(args.output)


if __name__ == "__main__":
    main()
