"""Verify the rational modules for the quantum-plane triangular transfers."""

import argparse
import hashlib
import json
import platform
from fractions import Fraction
from importlib.metadata import version
from pathlib import Path

import qpa
import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/gorenstein-symmetry-counterexample/moving-point-transfer.json"


def quantum_plane():
    field = qpa.Field.rational()
    arrows = [(str(j + 1), str(j + 2), f"{name}{j}") for j in (0, 1) for name in "xyz"]
    path = qpa.PathAlgebra(field, qpa.Quiver(["1", "2", "3"], arrows))
    a = path.generator
    return path.quotient([
        a("x0") * a("y1") - a("y0") * a("x1"),
        a("x0") * a("z1") - a("z0") * a("x1"),
        a("y0") * a("z1") - (a("z0") * a("y1")).scale_left(field.element(2))])


def affine_module(algebra, y, z):
    n = len(y)
    identity = [[int(i == j) for j in range(n)] for i in range(n)]
    matrices = [(f"{name}{j}", matrix) for j in (0, 1)
                for name, matrix in (("x", identity), ("y", y), ("z", z))]
    return algebra.module_from_matrices([n] * 3, matrices)


def line_quotient(algebra):
    dimensions = [5, 4, 3]
    matrices = []
    for j, target in enumerate(dimensions[1:]):
        x = [[int(i == k) for k in range(target)] for i in range(target + 1)]
        y = [[5 * 2**i * int(i == k) for k in range(target)] for i in range(target + 1)]
        z = [[int(i == k + 1) for k in range(target)] for i in range(target + 1)]
        matrices.extend([(f"x{j}", x), (f"y{j}", y), (f"z{j}", z)])
    return algebra.module_from_matrices(dimensions, matrices)


def increasing_line(algebra, middle_dimension, parameter):
    dimensions = [middle_dimension - 1, middle_dimension, middle_dimension + 1]
    matrices = []
    for j, source in enumerate(dimensions[:2]):
        x = [[int(i == k) for k in range(source + 1)] for i in range(source)]
        y = [[Fraction(parameter, 2**i) * int(i == k) for k in range(source + 1)] for i in range(source)]
        z = [[int(i + 1 == k) for k in range(source + 1)] for i in range(source)]
        matrices.extend([(f"x{j}", x), (f"y{j}", y), (f"z{j}", z)])
    return algebra.module_from_matrices(dimensions, matrices)


def second_line_row(algebra):
    line = increasing_line(algebra, 5, 7)
    basis = [v for v in line.basis_elements() if v.support_vertices == [2]]
    inclusion = line.subrepresentation_inclusion([basis[0].add(basis[2]), basis[1].add(basis[3])])
    kernel, quotient = inclusion.source, inclusion.cokernel()
    assert kernel.dimension_vector == [0, 2, 5] and quotient.dimension_vector == [4, 3, 1]
    return line, kernel, quotient


def action_on_classes():
    cartan = sp.Matrix([[1, 0, 0, 0, 1], [3, 1, 0, 0, 1], [6, 3, 1, 0, 1],
                        [2, 2, 2, 1, 0], [0, 0, 0, 0, 1]])
    euler = cartan.inv().T
    action = (cartan.T * cartan.inv()).inv()
    rows = [
        ([0, 0, 0, 1, 1], [0, 0, 0, 0, 1]),
        ([2, 2, 2, 1, 0], [1, 1, 1, 1, 0]),
        ([10, 6, 3, 0, 1], [5, 4, 3, 0, 0]),
        ([4, 5, 6, 0, 0], [4, 3, 1, 0, 0]),
    ]
    for source, quotient in rows:
        action -= sp.Matrix(quotient) * sp.Matrix(source).T * euler
    assert action[3:, :3] == sp.zeros(2, 3)
    block = action[:3, :3]
    assert block.det() == -2 and block.charpoly().all_coeffs() == [1, -6, 27, 2]
    pair = [
        ([5, 6, 7, 0, 0], [4, 3, 3, 0, 0]),
        ([3, 4, 5, 0, 0], [3, 2, 1, 0, 0]),
    ]
    for source, quotient in pair:
        action -= sp.Matrix(quotient) * sp.Matrix(source).T * euler
    ranks = [(action**i).rank() for i in range(1, 4)]
    assert ranks == [2, 1, 0]
    return [[int(entry) for entry in row] for row in block.tolist()], list(map(int, ranks))


def ext_dimensions(x, y):
    return [x.hom_dimension_to(y), x.ext1_dimension(y), x.nth_syzygy(1).ext1_dimension(y)]


def verify_quotient(source, quotient, kernel):
    maps = source.hom_basis_to(quotient)
    assert len(maps) == 1
    epi = maps[0]
    assert epi.cokernel().is_zero and epi.kernel().isomorphic_to(kernel)
    assert all(f.compose(epi).is_zero for f in quotient.hom_basis_to(source) or [])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    algebra = quantum_plane()
    assert int(algebra.dimension()) == 15
    assert all(s.projective_resolution().object(3).is_zero for s in algebra.simple_modules())
    half = Fraction(1, 2)
    points = {name: affine_module(algebra, [[t]], [[0]])
              for name, t in (("F", 1), ("V", half), ("M", 3), ("A", 5), ("B", 5 * half))}
    normal = affine_module(algebra, [[half, 0], [0, 1]], [[0, 0], [1, 0]])
    tangent = affine_module(algebra, [[half, 0], [1, half]], [[0, 0], [0, 0]])
    verify_quotient(normal, points["F"], points["V"])
    verify_quotient(tangent, points["V"], points["V"])
    resolution = points["F"].projective_resolution()
    first = resolution.differential(1).nakayama()
    second = resolution.differential(2).nakayama()
    assert second.compose(first).is_zero and first.cokernel().is_zero
    assert second.image_module().dimension_vector == first.kernel().dimension_vector
    assert second.kernel().isomorphic_to(points["V"])

    injective = algebra.indecomposable_injectives()[2]
    inclusion = points["B"].hom_basis_to(injective)[0]
    assert inclusion.is_injective
    kernel = inclusion.cokernel()
    extension = points["A"].ext1(kernel)
    assert extension.dimension == 1
    pushout = extension.syzygy_inclusion.push_out_with(extension.basis[0])
    assert pushout is not None
    middle = pushout[0].range
    assert middle.dimension_vector == [6, 3, 1] and kernel.dimension_vector == [5, 2, 0]
    radical_maps = points["M"].hom_basis_to(injective)
    assert len(radical_maps) == 1 and radical_maps[0].is_injective
    trace_quotient = radical_maps[0].cokernel()
    assert trace_quotient.dimension_vector == [5, 2, 0]
    line = line_quotient(algebra)
    line_extension = line.ext1(kernel)
    assert line_extension.dimension == 1
    line_pushout = line_extension.syzygy_inclusion.push_out_with(line_extension.basis[0])
    assert line_pushout is not None
    line_middle = line_pushout[0].range
    assert line_middle.dimension_vector == [10, 6, 3]
    second, cut, second_quotient = second_line_row(algebra)
    fifth = increasing_line(algebra, 6, 11)
    top_basis = [v for v in fifth.basis_elements() if v.support_vertices == [1]]
    sub_fifth = fifth.subrepresentation_inclusion([top_basis[0].add(top_basis[1])])
    fifth_quotient = sub_fifth.cokernel()
    sixth = increasing_line(algebra, 4, 13)
    mid_basis = [v for v in sixth.basis_elements() if v.support_vertices == [2]]
    sub_sixth = sixth.subrepresentation_inclusion([mid_basis[0].add(mid_basis[2]), mid_basis[1].add(mid_basis[2])])
    sixth_quotient = sub_sixth.cokernel()
    assert sub_fifth.source.dimension_vector == [1, 3, 4] and fifth_quotient.dimension_vector == [4, 3, 3]
    assert sub_sixth.source.dimension_vector == [0, 2, 4] and sixth_quotient.dimension_vector == [3, 2, 1]
    modules = {**points, "Q": normal, "Z0": tangent, "J0": kernel,
               "Z1": middle, "I3/M": trace_quotient, "U": line, "Z_U": line_middle,
               "W": second, "N": cut, "D": second_quotient, "W5": fifth, "K5": fifth_quotient,
               "W6": sixth, "K6": sixth_quotient, "N6": sub_sixth.source}
    expected = {
        ("F", "F"): [1, 1, 0], ("V", "V"): [1, 1, 0],
        ("F", "V"): [0, 1, 1], ("V", "F"): [0, 0, 0],
        ("F", "Q"): [0, 0, 0], ("Q", "V"): [0, 0, 0],
        ("M", "F"): [0, 0, 0], ("M", "V"): [0, 0, 0], ("M", "Q"): [0, 0, 0],
        ("M", "Z0"): [0, 0, 0], ("M", "J0"): [1, 0, 0], ("M", "Z1"): [1, 0, 0],
        ("M", "A"): [0, 0, 0], ("A", "J0"): [2, 1, 0], ("Z1", "M"): [0, 0, 1],
        ("A", "A"): [1, 1, 0], ("J0", "A"): [0, 0, 1], ("Z1", "A"): [1, 1, 1],
        ("V", "I3/M"): [1, 0, 0], ("M", "I3/M"): [1, 0, 0],
        ("M", "U"): [0, 0, 0], ("V", "U"): [0, 0, 0], ("J0", "U"): [0, 0, 0],
        ("U", "J0"): [4, 1, 0], ("U", "U"): [1, 2, 0],
        ("Z_U", "U"): [1, 2, 0], ("M", "Z_U"): [1, 0, 0],
        ("M", "W"): [0, 0, 0], ("W", "F"): [0, 0, 0], ("W", "M"): [0, 0, 0],
        ("V", "D"): [0, 1, 0], ("N", "N"): [1, 2, 0],
        ("W", "U"): [1, 0, 0], ("N", "U"): [5, 0, 0], ("D", "U"): [1, 5, 0],
        ("W", "D"): [1, 3, 0], ("N", "D"): [5, 0, 0], ("D", "D"): [1, 8, 0],
        ("M", "W5"): [0, 0, 0], ("M", "W6"): [0, 0, 0],
        ("W5", "K5"): [7, 2, 0], ("K5", "K5"): [6, 3, 4],
        ("W6", "K6"): [2, 1, 0], ("N6", "K6"): [3, 1, 0], ("K6", "K6"): [2, 4, 1]}
    groups = {}
    for (left, right), wanted in expected.items():
        actual = ext_dimensions(modules[left], modules[right])
        assert actual == wanted, (left, right, actual, wanted)
        groups[f"{left},{right}"] = actual
    base_dimension = 15 + normal.dimension + 1 + points["M"].dimension + 1
    diagonal = 1 + points["V"].dimension ** 2
    off_diagonal = 1 + points["V"].dimension * (1 + points["V"].dimension)
    original = 2 * (base_dimension + diagonal + off_diagonal)
    extra_kernel = kernel.dimension + 1
    enlarged = original + 2 * (extra_kernel ** 2 + extra_kernel * points["A"].dimension)
    projective_kernel = 1 + points["M"].dimension
    coupled = original + 2 * (projective_kernel ** 2 + projective_kernel * trace_quotient.dimension)
    with_line = original + 2 * (extra_kernel ** 2 + extra_kernel * line.dimension)
    with_two_lines = with_line + 2 * (cut.dimension ** 2 + cut.dimension * second_quotient.dimension)
    pair_dimension = with_two_lines + 2 * sum(n.dimension * (n.dimension + k.dimension)
                                              for n, k in ((sub_fifth.source, fifth_quotient),
                                                           (sub_sixth.source, sixth_quotient)))
    assert (base_dimension, diagonal, off_diagonal) == (26, 10, 13)
    assert (original, enlarged, coupled, with_line) == (98, 274, 186, 418)
    assert (with_two_lines, pair_dimension) == (628, 1060)
    block, ranks = action_on_classes()
    certificate = {
        "field": "Q", "python": platform.python_version(), "qpa_rust": version("qpa-rust"),
        "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "convention": "right rows over the opposite of the displayed left-column algebra",
        "module_vectors": {k: x.dimension_vector for k, x in modules.items()},
        "ext_dimensions_0_1_2": groups, "serre_F_is_V_shifted_by_two": True,
        "base_dimension": base_dimension,
        "ordinary_algebra_dimensions": [original, enlarged, coupled, with_line, with_two_lines, pair_dimension],
        "old_three_vertex_block_in_dimension_628": block, "ranks_of_powers_in_dimension_1060": ranks}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(args.output)


if __name__ == "__main__":
    main()
