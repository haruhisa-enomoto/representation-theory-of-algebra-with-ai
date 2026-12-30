"""Check the ordinary rational modules giving a zero-class transfer by one nonsplit row."""

import argparse
import hashlib
import json
import platform
from importlib.metadata import version
from pathlib import Path

import qpa
import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/gorenstein-symmetry-counterexample"


def build(relations):
    field = qpa.Field.rational()
    arrows = ([("1", "2", f"a{i}") for i in range(1, 5)]
              + [("2", "3", f"b{j}") for j in range(1, 6)])
    path = qpa.PathAlgebra(field, qpa.Quiver(["1", "2", "3"], arrows))
    constraints = []
    for row in relations:
        terms = [(path.generator(f"a{i}") * path.generator(f"b{j}")).scale_left(field.element(c))
                 for c, j, i in row]
        relation = terms[0]
        for term in terms[1:]:
            relation = relation + term
        constraints.append(relation)
    return path.quotient(constraints)


def thin(algebra, a, b):
    matrices = [(f"{prefix}{i}", [[scalar]]) for prefix, row in (("a", a), ("b", b))
                for i, scalar in enumerate(row, 1)]
    return algebra.module_from_integer_matrices([1, 1, 1], matrices)


def serre_module(module):
    resolution = module.projective_resolution()
    second = resolution.differential(2).nakayama()
    first = resolution.differential(1).nakayama()
    assert second.compose(first).is_zero and first.cokernel().is_zero
    assert second.image_module().dimension_vector == first.kernel().dimension_vector
    return second.kernel()


def source_attachment(projectives, epimorphism):
    first, middle, simple = projectives
    kernel = epimorphism.kernel_inclusion()
    matrix = sp.Matrix([[sp.Rational(str(value)) for value in row] for row in first.arrow_matrices[4]])
    kernel_basis = sp.Matrix([[sp.Rational(str(value)) for value in row] for row in kernel.vertex_matrices[2]])
    pivots = matrix.col_join(kernel_basis).T.rref()[1]
    assert list(pivots[:4]) == list(range(4)) and len(pivots) == 13
    coordinates = [[int(j == i - 4) for j in range(12)] for i in pivots[4:]]
    socle = qpa.MatrixModule.direct_sum([simple] * 9)
    inclusion = socle.homomorphism_to(kernel.source, [[[0]], [[0] * 3], coordinates]).compose(kernel)
    quotient = inclusion.cokernel()
    radical = simple.homomorphism_to(middle, [[[0]], [[0]], middle.arrow_matrices[4]]).cokernel()
    assert inclusion.is_injective and quotient.dimension_vector == [1, 4, 4]
    assert quotient.projective_resolution().object(2).is_zero
    return quotient, radical


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=DATA / "liu_shen_phantom_seed_maps.json")
    parser.add_argument("--output", type=Path, default=DATA / "zero-class-transfer.json")
    args = parser.parse_args()
    source = args.source.read_bytes()
    algebra = build(json.loads(source)["relations"])
    assert all(s.projective_resolution().object(3).is_zero for s in algebra.simple_modules())
    projectives = algebra.indecomposable_projectives()
    cartan = sp.Matrix([p.dimension_vector for p in projectives]).T
    euler = cartan.inv().T
    first = thin(algebra, [2, 1, 0, 0], [1, 2, 0, 0, 0])
    second = thin(algebra, [1, 1, 0, 0], [1, 1, 0, 0, 0])
    receiver = algebra.module_from_integer_matrices([0, 1, 1], [("b2", [[1]])])
    projective = projectives[0]
    maps = projective.hom_basis_to(first)
    assert len(maps) == 1 and maps[0].cokernel().is_zero
    kernel = maps[0].kernel()
    ext = kernel.ext1(second)
    assert ext.dimension == 1
    pushout = ext.syzygy_inclusion.push_out_with(ext.basis[0])
    assert pushout is not None
    middle = pushout[0].range
    into_projective = maps[0].kernel_inclusion()
    to_second = projective.hom_basis_to(second)[0]
    simple = algebra.simple_modules()[2]
    for index, line in enumerate(simple.hom_basis_to(into_projective.source)):
        into_first = line.compose(into_projective)
        if not into_first.compose(to_second).is_zero:
            quotient = into_first.cokernel()
            break
    else:
        raise AssertionError("No line in the kernel separates the two thin quotients")
    to_first = quotient.hom_basis_to(first)[0]
    assert to_first.cokernel().is_zero
    smaller_kernel = to_first.kernel()
    smaller_ext = smaller_kernel.ext1(second)
    assert smaller_ext.dimension == 1
    smaller_pushout = smaller_ext.syzygy_inclusion.push_out_with(smaller_ext.basis[0])
    assert smaller_pushout is not None
    modules = {"F": first, "V": second, "W": receiver, "P": projective, "K": kernel,
               "Z": middle, "Q": quotient, "K_Q": smaller_kernel, "Z_Q": smaller_pushout[0].range,
               "N_F": serre_module(first), "N_V": serre_module(second)}
    assert projective.dimension_vector == middle.dimension_vector == [1, 4, 13]
    assert kernel.dimension_vector == [0, 3, 12]
    assert quotient.dimension_vector == modules["Z_Q"].dimension_vector == [1, 4, 12]
    assert modules["N_F"].dimension_vector == modules["N_V"].dimension_vector == [28, 12, 3]
    injective = algebra.indecomposable_injectives()[2]
    injective_pair = qpa.MatrixModule.direct_sum([injective, injective])
    socle_maps = modules["N_F"].hom_basis_to(injective)
    assert len(socle_maps) == 3
    first_copy, second_copy = injective_pair.direct_sum_inclusions()
    socle_quotient = socle_maps[1].compose(first_copy).add(socle_maps[2].compose(second_copy))
    modules["Y"] = socle_quotient.kernel()
    assert modules["Y"].dimension_vector == [10, 4, 1]
    coresolution = second.injective_resolution()
    first_inverse = coresolution.differential(-1).opposite_nakayama()
    last_inverse = coresolution.differential(-2).opposite_nakayama()
    assert first_inverse.kernel().is_zero and first_inverse.compose(last_inverse).is_zero
    assert first_inverse.image_module().dimension_vector == last_inverse.kernel().dimension_vector
    modules["U"] = last_inverse.cokernel()
    assert modules["U"].dimension_vector == [4, 12, 33]
    modules["Q9"], modules["M"] = source_attachment(projectives, maps[0])
    expected = {
        ("F", "F"): [1, 0, 0], ("V", "V"): [1, 0, 0],
        ("F", "V"): [0, 0, 1], ("V", "F"): [0, 0, 1],
        ("F", "P"): [0, 0, 28], ("V", "P"): [0, 0, 28],
        ("F", "W"): [0, 0, 0], ("V", "W"): [0, 0, 0],
        ("K", "V"): [1, 1, 0], ("Z", "V"): [1, 0, 0], ("Z", "W"): [0, 0, 0],
        ("Q", "V"): [0, 0, 0], ("K_Q", "V"): [0, 1, 0], ("Z_Q", "V"): [0, 0, 0],
        ("U", "V"): [0, 0, 1], ("U", "Q"): [0, 0, 0],
        ("M", "F"): [0, 0, 0], ("M", "V"): [0, 0, 0], ("M", "Q9"): [0, 0, 0],
        ("F", "M"): [0, 0, 9], ("V", "M"): [0, 0, 9],
        ("N_F", "V"): [0, 0, 67], ("N_V", "V"): [0, 0, 67],
        ("N_F", "W"): [0, 0, 39], ("N_V", "W"): [0, 0, 39],
    }
    dimensions = {}
    for (left, right), wanted in expected.items():
        x, y = modules[left], modules[right]
        hom, ext1 = x.hom_dimension_to(y), x.ext1_dimension(y)
        chi = (sp.Matrix(x.dimension_vector).T * euler * sp.Matrix(y.dimension_vector))[0]
        actual = [hom, ext1, int(chi) - hom + ext1]
        assert actual == wanted, (left, right, actual, wanted)
        dimensions[f"{left},{right}"] = actual
    certificate = {
        "field": "Q", "convention": "QPA right rows over the opposite of the left algebra",
        "python": platform.python_version(), "qpa_rust": version("qpa-rust"), "sympy": sp.__version__,
        "source_sha256": hashlib.sha256(source).hexdigest(),
        "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "cartan": cartan.tolist(), "ext_degrees_0_1_2": dimensions,
        "module_dimensions": {key: value.dimension_vector for key, value in modules.items()},
        "separating_line_basis_index": index, "pushout_extension_dimensions": [ext.dimension, smaller_ext.dimension]}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate, indent=2, default=int) + "\n")
    print(args.output)


if __name__ == "__main__":
    main()
