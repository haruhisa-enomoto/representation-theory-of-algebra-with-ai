"""Audit the finite matrix data in the alternating-boundary hand proof.

QPA performs all algebra, module, Hom and cokernel computations.  The
characteristic-free classification and orbit argument are in the linked note;
this program checks their displayed matrix data only over GF(2) and GF(5).
"""

from __future__ import annotations

import argparse
import json
from importlib.metadata import version
from pathlib import Path

import qpa


EXPECTED_HOM = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 2, 1, 2, 1, 2, 2, 2, 2],
    [1, 2, 2, 2, 2, 3, 3, 3, 3],
    [1, 2, 2, 3, 2, 3, 3, 4, 4],
    [1, 2, 2, 3, 3, 3, 4, 4, 5],
    [2, 3, 2, 3, 2, 4, 4, 4, 4],
    [2, 3, 3, 4, 3, 4, 5, 5, 6],
    [2, 4, 3, 4, 3, 5, 5, 6, 6],
    [2, 4, 4, 5, 4, 6, 6, 7, 8],
]
EXPECTED_H = [1, 2, 2, 3, 3, 3, 4, 4, 5]


def alternating_word(first, second, length):
    word = first
    for i in range(1, length):
        word = word * (second if i % 2 else first)
    return word


def local_algebra(field, length):
    parent = qpa.PathAlgebra(field, qpa.Quiver(
        ["v"], [("v", "v", "c"), ("v", "v", "y")]))
    c, y = (parent.generator(s) for s in ("c", "y"))
    return parent.quotient([
        c*c, y*y, alternating_word(c, y, length),
        alternating_word(y, c, length)])


def ambient_algebra(field, length):
    parent = qpa.PathAlgebra(field, qpa.Quiver(
        ["B", "U"], [("B", "B", "y"), ("B", "U", "a"),
                      ("U", "B", "b")]))
    y, a, b = (parent.generator(s) for s in ("y", "a", "b"))
    c = a*b  # traversal-order version of the map-composition product ba
    return parent.quotient([
        c*c, y*y, alternating_word(c, y, length),
        alternating_word(y, c, length)])


def arm_matrices(arms, dimension):
    c = [[0]*dimension for _ in range(dimension)]
    y = [[0]*dimension for _ in range(dimension)]
    for arm in arms:
        for j in range(len(arm)-1):
            (y if j % 2 == 0 else c)[arm[j]][arm[j+1]] = 1
    return c, y


def hom_dim(source, target):
    return len(source.hom_basis_to(target) or [])


def audit_field(characteristic):
    field = qpa.Field.prime(characteristic)
    gamma = local_algebra(field, 5)
    assert int(gamma.dimension()) == 9
    modules = {}
    for i in range(1, 6):
        c, y = arm_matrices([list(range(i))], i)
        modules[f"E{i}"] = gamma.module_from_integer_matrices(
            [i], [("c", c), ("y", y)])
    for p in (2, 4):
        for q in (3, 5):
            dimension = p+q-1
            arms = [list(range(p)), list(range(p, p+q-1))+[p-1]]
            c, y = arm_matrices(arms, dimension)
            modules[f"F{p}{q}"] = gamma.module_from_integer_matrices(
                [dimension], [("c", c), ("y", y)])
    hom = [[hom_dim(m, n) for n in modules.values()]
           for m in modules.values()]
    assert hom == EXPECTED_HOM
    h = hom[list(modules).index("E5")]  # E5 represents ker(c)
    assert h == EXPECTED_H
    diagonal = [4*hom[i][i]-h[i]**2 for i in range(9)]
    off_diagonal = [4*(hom[i][j]+hom[j][i])-2*h[i]*h[j]
                    for i in range(9) for j in range(i+1, 9)]
    assert min(diagonal) >= 3
    assert min(off_diagonal) >= 0

    ambient = ambient_algebra(field, 5)
    assert int(ambient.dimension()) == 37
    quotients = []
    U = ambient.simple_modules()[1]
    for i in range(1, 6):
        c, y = arm_matrices([list(range(i))], i)
        identity = [[int(j == l) for l in range(i)] for j in range(i)]
        E = ambient.module_from_integer_matrices(
            [i, i], [("y", y), ("a", identity), ("b", c)])
        g = U.homomorphism_to(E, [
            [[field.element(0)]*i],
            [[field.element(1)]+[field.element(0)]*(i-1)]])
        assert g.is_injective
        Z = g.cokernel()
        assert hom_dim(Z, Z) == 1
        quotients.append({"relative_length": i, "endomorphism_dimension":
                          hom_dim(E, E), "cone_dimension": Z.dimension_vector})
    assert [q["endomorphism_dimension"] for q in quotients] == [1, 2, 2, 3, 3]

    ambient6 = ambient_algebra(field, 6)
    assert int(ambient6.dimension()) == 45
    c, y = arm_matrices([list(range(6))], 6)
    identity = [[int(j == l) for l in range(6)] for j in range(6)]
    E6 = ambient6.module_from_integer_matrices(
        [6, 6], [("y", y), ("a", identity), ("b", c)])
    UU = qpa.MatrixModule.direct_sum([ambient6.simple_modules()[1]]*2)
    family = []
    for parameter in (0, 1):
        plane = [[1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, parameter]]
        g = UU.homomorphism_to(E6, [
            [[field.element(0)]*6],
            [[field.element(x) for x in row] for row in plane]])
        assert g.is_injective
        family.append(g.cokernel())
    family_hom = [[hom_dim(m, n) for n in family] for m in family]
    assert family_hom == [[1, 0], [0, 1]]
    assert all(m.dimension_vector == [6, 4] for m in family)
    return {"characteristic": characteristic, "gamma_dimension": 9,
            "ambient_dimensions": {"length5": 37, "length6": 45},
            "module_order": list(modules), "module_dimensions":
            [m.dimension for m in modules.values()], "hom_matrix": hom,
            "kernel_c_dimensions": h, "four_q_minus_h_squared_diagonal": diagonal,
            "minimum_off_diagonal_coefficient": min(off_diagonal),
            "quotient_targets": quotients, "parameter_values": [0, 1],
            "parameter_family_hom_matrix": family_hom}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = {"engine": "QPA Rust Python binding", "package": "qpa-rust",
              "version": version("qpa-rust"), "module_side": "right",
              "path_product": "traversal order", "scope":
              "Displayed finite matrix data over GF(2) and GF(5); the general proof is separate",
              "fields": [audit_field(p) for p in (2, 5)]}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(f"Passed both finite-field audits; wrote {args.output}")


if __name__ == "__main__":
    main()
