"""Exact rational check of the symmetric trivial-extension inputs for the 192-dim ARC algebra.

Uses QPA right-module conventions over the opposite of the left-module algebra Lambda_192.
Paths are written in traversal order (a.b means first a, then b).
"""
import argparse
import json
from fractions import Fraction
from importlib.metadata import version
from pathlib import Path

import qpa


MARKED_DIMENSIONS = [2, 2, 1, 1, 1, 1]
ARROWS = [
    (0, 0, [[0, 0], [0, 0]]),  # a0
    (0, 0, [[0, 0], [0, 0]]),  # a1
    (0, 0, [[0, 1], [0, 0]]),  # a2
    (0, 0, [[0, 1], [0, 0]]),  # a3
    (1, 1, [[0, 0], [0, 0]]),  # a4
    (1, 1, [[0, 0], [0, 0]]),  # a5
    (1, 1, [[0, 1], [0, 0]]),  # a6
    (1, 1, [[0, 1], [0, 0]]),  # a7
    (0, 1, [[1, 0], [0, 1]]),  # a8
    (0, 1, [[1, 0], [0, -1]]),  # a9
    (2, 2, [[0]]),  # a10
    (3, 3, [[0]]),  # a11
    (2, 0, [[1, 0]]),  # a12
    (3, 0, [[0, 1]]),  # a13
    (3, 2, [[0]]),  # a14
    (3, 2, [[0]]),  # a15
    (2, 3, [[1]]),  # a16
    (2, 3, [[1]]),  # a17
    (4, 4, [[0]]),  # a18
    (5, 5, [[0]]),  # a19
    (4, 5, [[1]]),  # a20
    (4, 5, [[1]]),  # a21
    (5, 4, [[0]]),  # a22
    (5, 4, [[0]]),  # a23
    (4, 0, [[1, 0]]),  # a24
    (5, 0, [[0, 0]]),  # a25
    (5, 0, [[0, 0]]),  # a26
    (5, 1, [[1, 0]]),  # a27
]

RELATIONS = """
1*a0.a0
1*a0.a1 -1*a1.a0
1*a1.a1
1*a0.a2 1*a2.a0
1*a1.a2 -1*a2.a1
1*a2.a2
1*a0.a3 -1*a3.a0
1*a1.a3 -1*a3.a1
1*a2.a3 -1/2*a3.a2
1*a3.a3
1*a4.a4
1*a4.a5 -1*a5.a4
1*a5.a5
1*a4.a6 1*a6.a4
1*a5.a6 -1*a6.a5
1*a6.a6
1*a4.a7 -1*a7.a4
1*a5.a7 -1*a7.a5
1*a6.a7 -1/2*a7.a6
1*a7.a7
1*a0.a8 -1*a8.a4
1*a1.a8 -1/2*a8.a5
1*a2.a8 -1*a8.a6
1*a3.a8 -1*a8.a7
1*a0.a9 -1*a9.a4
1*a1.a9 -1*a9.a5
1*a2.a9 1*a9.a6
1*a3.a9 1*a9.a7
1*a10.a10
1*a11.a11
1*a10.a12 -1*a12.a0
1*a12.a1
1*a12.a8 -1*a12.a9
1*a11.a13 -1*a13.a0
1*a13.a1
1*a13.a8 1*a13.a9
1*a11.a14 1*a14.a10
1*a13.a2 -1*a14.a12
1*a14.a16
1*a11.a15 -1*a15.a10
1*a13.a3 -1*a15.a12
1*a14.a17 -1/2*a15.a16
1*a15.a17
1*a10.a16 1*a16.a11
1*a12.a2 -1*a16.a13
1*a16.a14
1*a10.a17 -1*a17.a11
1*a12.a3 -1*a17.a13
1*a16.a15 -1/2*a17.a14
1*a17.a15
1*a18.a18
1*a19.a19
1*a18.a20 -1/2*a20.a19
1*a20.a23
1*a20.a26
1*a18.a21 -1*a21.a19
1*a21.a22
1*a20.a22 1*a21.a23
1*a21.a25
1*a19.a22 -2*a22.a18
1*a22.a21
1*a19.a23 -1*a23.a18
1*a23.a20
1*a22.a20 1*a23.a21
1*a20.a25 1*a21.a26 -1*a24.a0
1*a18.a24 -1*a24.a1
1*a24.a2 -1*a24.a3
1*a20.a27 -1*a24.a8
1*a21.a27 -1*a24.a9
1*a22.a24 -1*a25.a0
1*a19.a25 -2*a25.a1
1*a25.a2 1*a25.a3
1*a25.a9
1*a23.a24 -1*a26.a0
1*a19.a26 -1*a26.a1
1*a26.a2 1*a26.a3
1*a26.a8
1*a25.a8 1*a26.a9 -1*a27.a4
1*a19.a27 -1*a27.a5
1*a27.a6 -1*a27.a7 -1*a22.a20.a27.a6
"""


def exact_scalar(field, number: Fraction):
    return field.element(number.numerator) / field.element(number.denominator)


def build_algebra_and_mark():
    field = qpa.Field.rational()
    vertices = [f"v{i}" for i in range(len(MARKED_DIMENSIONS))]
    arrows = [(vertices[i], vertices[j], f"a{n}") for n, (i, j, _) in enumerate(ARROWS)]
    paths = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    relations = []
    for line in RELATIONS.strip().splitlines():
        expr = None
        for term in line.split():
            scalar_str, word_str = term.split("*")
            coeff = Fraction(scalar_str)
            names = word_str.split(".")
            path = paths.generator(names[0])
            for name in names[1:]:
                path = path * paths.generator(name)
            summand = path.scale_left(exact_scalar(field, coeff))
            expr = summand if expr is None else expr + summand
        relations.append(expr)
    algebra = paths.quotient(relations)
    actions = [(f"a{n}", matrix) for n, (_, _, matrix) in enumerate(ARROWS)]
    mark = algebra.module_from_matrices(MARKED_DIMENSIONS, actions)
    assert mark is not None
    return algebra, mark


def verify_symmetric_transfer():
    algebra, mark = build_algebra_and_mark()
    assert int(algebra.dimension()) == 192
    witness = mark.first_syzygy().first_syzygy()
    nu_witness = witness.nakayama()
    assert list(witness.dimension_vector) == [42, 58, 5, 5, 5, 5]
    assert list(nu_witness.dimension_vector) == [18, 2, 13, 13, 21, 21]

    end_dim = witness.hom_dimension_to(witness)
    proj_end_dim = len(witness.hom_factoring_through_projectives_to(witness))
    hom_to_nu_dim = witness.hom_dimension_to(nu_witness)
    assert end_dim == 57 and proj_end_dim == 56 and hom_to_nu_dim == 56

    # No nonzero projective direct summand: every M -> P_i factors through rad P_i.
    proj_hom_dims = []
    rad_hom_dims = []
    for proj in algebra.indecomposable_projectives():
        proj_hom_dims.append(witness.hom_dimension_to(proj))
        rad_hom_dims.append(witness.hom_dimension_to(proj.radical_inclusion().source))
    assert proj_hom_dims == rad_hom_dims == [18, 2, 13, 13, 21, 21]

    # Spot check Ext^d(M, M) and Ext^d(M, nu M) for d = 1..4.
    ext_mm = []
    ext_mnu = []
    src = witness
    for degree in range(1, 5):
        e_mm, e_mnu = src.ext1_dimensions([witness, nu_witness])
        ext_mm.append(e_mm)
        ext_mnu.append(e_mnu)
        if degree < 4:
            src = src.first_syzygy()
    assert ext_mm == [0, 0, 0, 0]
    assert ext_mnu == [0, 0, 0, 0]

    # Check Ext^1(M, nu(Omega^k M)) for k = 0..3.
    ext1_to_nu_syzygies = []
    syz = witness
    for step in range(4):
        ext1_to_nu_syzygies.append(witness.ext1_dimensions([syz.nakayama()])[0])
        if step < 3:
            syz = syz.first_syzygy()
    assert ext1_to_nu_syzygies == [0, 0, 1, 0]

    tilde_vec = [a + b for a, b in zip(witness.dimension_vector, nu_witness.dimension_vector)]
    tilde_dim = sum(tilde_vec)
    sym_dim = 2 * int(algebra.dimension())
    tilde_end_dim = end_dim + hom_to_nu_dim
    tc1_dim = sym_dim + 2 * tilde_dim + tilde_end_dim
    assert tilde_vec == [60, 60, 18, 18, 26, 26] and tilde_dim == 208
    assert sym_dim == 384 and tilde_end_dim == 113 and tc1_dim == 913

    return {
        "field": "QQ",
        "engine": f"qpa-rust {version('qpa-rust')}",
        "convention": "Right modules over the opposite algebra, paths in traversal order",
        "base_algebra_dimension": 192,
        "symmetric_trivial_extension_dimension": sym_dim,
        "witness_dimension_vector": list(witness.dimension_vector),
        "nakayama_witness_dimension_vector": list(nu_witness.dimension_vector),
        "induced_symmetric_witness_dimension_vector": tilde_vec,
        "induced_symmetric_witness_dimension": tilde_dim,
        "witness_endomorphism_dimension": end_dim,
        "witness_projective_factoring_endomorphism_dimension": proj_end_dim,
        "witness_hom_to_nakayama_dimension": hom_to_nu_dim,
        "induced_symmetric_witness_endomorphism_dimension": tilde_end_dim,
        "hom_to_projectives_and_radicals_equal": proj_hom_dims,
        "ext_witness_self_degrees_1_to_4": ext_mm,
        "ext_witness_to_nakayama_degrees_1_to_4": ext_mnu,
        "ext1_witness_to_nakayama_syzygies_0_to_3": ext1_to_nu_syzygies,
        "tachikawa_i_endomorphism_algebra_dimension": tc1_dim,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    encoded = json.dumps(verify_symmetric_transfer(), indent=2) + "\n"
    if args.check:
        if args.output.read_text() != encoded:
            raise SystemExit("Certificate differs from rational replay.")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded)
