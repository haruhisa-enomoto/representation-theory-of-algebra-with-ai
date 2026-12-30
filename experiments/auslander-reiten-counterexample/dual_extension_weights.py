"""Verify the low-degree dual-module calculations for the 72 and 93 algebras."""
import argparse
from fractions import Fraction
from importlib.metadata import version
import json
from pathlib import Path

import qpa


# The three vertices correspond to (h,h), (u,h), (h,u) in the tensor corner.
ARROWS = [("hh", "hh", "a"), ("hh", "uh", "b"), ("hh", "hh", "c"),
          ("hh", "hu", "d"), ("uh", "hh", "e"), ("uh", "uh", "f"),
          ("hu", "hu", "g"), ("hu", "hh", "h"), ("hu", "hu", "i"),
          ("uh", "uh", "j")]
RELATIONS = """
aa, ac -ca, bf -cb, cc, ad -dg, ec -fe, ff, gg, gh -ha, gi -2*ig, gi -1/3*ii,
fj -2*jf, fj -1/3*jj, abe -2*bea, ab -1/3*beb, di -bed, bj -dhb, cdh -2*dhc,
cd -1/3*dhd, bje -dih, eab, ea -1/6*ebe, je -edh, ead -1/6*edi, ih -hbe,
hbf -1/6*hbj, hcd, hc -1/6*hdh, ghb -1/3*ihb, hdi -ihd, ebj -jeb, fje -2*jec,
ecd -1/3*jed, cdi -becd, abje -2*bjea, jea -eadh, eadi, jea -1/6*ebje, fje -ecdh,
eacd -1/6*ecdi, hbfj, fjea -2*jeac, eacd -1/3*jead, abfje -2*bfjea,
fjea -eacdh, eacdi, fjea -1/6*ebfje
"""
X_FIRST = [(0, 2, 1), (1, 3, 1)]
X_SECOND = [(0, 1, 1), (2, 3, 1)]
ACTIONS = {
    "a": X_FIRST, "b": X_FIRST, "c": X_SECOND, "d": X_SECOND,
    "e": [(0, 0, 1), (1, 1, 1), (2, 2, 6), (3, 3, 6)],
    "f": X_SECOND, "g": X_FIRST,
    "h": [(0, 0, 1), (1, 1, 6), (2, 2, 1), (3, 3, 6)],
    "i": [(0, 2, 6), (1, 3, 6)], "j": [(0, 1, 6), (2, 3, 6)],
}


def relation(path, expression):
    polynomial = path.zero()
    for text in expression.split():
        if "*" in text:
            factor, word = text.split("*")
            factor = Fraction(factor)
        else:
            factor = -1 if text.startswith("-") else 1
            word = text.lstrip("-")
        monomial = path.generator(word[0])
        for letter in word[1:]:
            monomial *= path.generator(letter)
        scalar = path.field.element(factor.numerator) / path.field.element(factor.denominator)
        polynomial += monomial.scale_left(scalar)
    return polynomial


def model(characteristic, framed):
    field = qpa.Field.prime(characteristic) if characteristic else qpa.Field.rational()
    vertices = ["hh", "uh", "hu"]
    arrows = list(ARROWS)
    matrices = []
    for name, nonzero in ACTIONS.items():
        matrix = [[0] * 4 for _ in range(4)]
        for i, j, value in nonzero:
            matrix[i][j] = value
        matrices.append((name, matrix))
    if framed:
        vertices.append("t")
        arrows.append(("t", "hu", "f0"))
    path = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    algebra = path.quotient([relation(path, row) for row in RELATIONS.split(",")])
    assert algebra.is_admissible and int(algebra.dimension()) == (93 if framed else 72)
    if not framed:
        return algebra, algebra.module_from_integer_matrices([4] * 3, matrices)
    for j in range(4):
        basis = [[int(i == j) for i in range(4)]]
        mark = algebra.module_from_integer_matrices([4, 4, 4, 1], [*matrices, ("f0", basis)])
        if mark.hom_dimension_to(mark) == 1:
            return algebra, mark
    raise ValueError("The projective framing did not give a brick.")


def verify72():
    algebra, mark = model(0, False)
    dual = mark.nakayama()
    twice = dual.nakayama()
    central = algebra.indecomposable_projectives()[0]
    assert central.is_injective
    table = []
    for module in (mark, dual, twice, central):
        table.append([list(module.dimension_vector), list(module.top().dimension_vector),
                      list(module.socle().dimension_vector)])
    assert [row[0] for row in table] == [[4, 4, 4], [4, 4, 4], [4, 2, 2], [16, 8, 8]]
    first = twice.hom_basis_to(central)
    second = central.hom_basis_to(mark)
    images = [f.compose(g).image_module().dimension_vector for f in first for g in second
              if not f.compose(g).is_zero]
    assert len(first) == len(second) == 4 and images == [[1, 0, 0]]
    assert dual.hom_dimension_to(mark) == twice.hom_dimension_to(mark) == 1
    return {"field": "Q", "dimension_top_socle": table, "factor_space_dimensions": [4, 4],
            "nonzero_composite_images": images, "first_and_second_dual_hom": [1, 1]}


def verify93(characteristic):
    algebra, mark = model(characteristic, True)
    dual = mark.projective_cover().kernel_inclusion().nakayama().kernel()
    ranks = []
    syzygy = mark
    for _ in range(4):
        ranks.append(list(syzygy.ext1_dimensions([mark, *algebra.indecomposable_projectives()])))
        syzygy = syzygy.first_syzygy()
    assert not any(mark.hom_dimension_to(p) for p in algebra.indecomposable_projectives())
    hom = dual.hom_dimension_to(mark)
    ext = dual.ext1_dimension(mark)
    assert list(dual.dimension_vector) == [4, 0, 4, 3] and (hom, ext) == (1, 10)
    assert [row[0] for row in ranks] == [0, 0, 1, 0]
    assert all(not any(row[1:]) for row in ranks[1:])
    return {"field": str(characteristic or "Q"), "first_regular_dual": dual.dimension_vector,
            "hom_to_mark": hom, "ext_one_to_mark": ext, "self_and_regular_ext": ranks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = {"engine": f"qpa-rust {version('qpa-rust')}", "convention": "finite right modules",
              "punctured_square": verify72(), "scalar_frames": [verify93(p) for p in (0, 101)]}
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(result["punctured_square"]["nonzero_composite_images"],
          [(x["field"], x["ext_one_to_mark"]) for x in result["scalar_frames"]])


if __name__ == "__main__":
    main()
