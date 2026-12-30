"""Check the unique positive extension of the second syzygy in the rational cut."""
import argparse
import json
from fractions import Fraction
from pathlib import Path

import qpa


ARROWS_OF_DEGREE_ONE = {"a1", "a5", "a18", "a19"}
DATA = Path("data/auslander-reiten-counterexample")


def finite_cut(presentation):
    field = qpa.Field.rational()
    vertices = [f"v{i}" for i in presentation["vertices"]]
    arrows = [
        arrow for arrow in presentation["arrows"]
        if arrow["name"] not in ARROWS_OF_DEGREE_ONE
    ]
    endpoints = [
        (vertices[arrow["source"]], vertices[arrow["target"]], arrow["name"])
        for arrow in arrows
    ]
    paths = qpa.PathAlgebra(field, qpa.Quiver(vertices, endpoints))
    relations = []
    for terms in presentation["relations"]:
        degrees = {
            sum(name in ARROWS_OF_DEGREE_ONE for name in word)
            for _, _, word in terms
        }
        assert len(degrees) == 1
        if degrees != {0}:
            continue
        expression = paths.zero()
        for numerator, denominator, word in terms:
            term = paths.generator(word[0])
            for name in word[1:]:
                term = term * paths.generator(name)
            expression += term.scale_left(field.element(numerator) / field.element(denominator))
        relations.append(expression)
    algebra = paths.quotient(relations)
    actions = [(arrow["name"], arrow["action"]) for arrow in arrows]
    mark = algebra.module_from_integer_matrices(presentation["marked_dimensions"], actions)
    return algebra, mark


def verify(presentation):
    algebra, mark = finite_cut(presentation)
    assert int(algebra.dimension()) == 120
    assert mark.hom_basis_with_coefficients_to(mark).dimension == 1
    second = mark.first_syzygy().first_syzygy()
    assert list(second.dimension_vector) == [18, 26, 5, 5, 1, 1]
    regular = second.ext1_dimensions(algebra.indecomposable_projectives())
    assert regular == [0] * 6
    extension = second.ext1(second)
    assert extension.dimension == 1
    maps = extension.syzygy_inclusion.source.hom_basis_with_coefficients_to(second)
    representatives = []
    for index, morphism in enumerate(maps.basis):
        scalar = extension.coefficients(morphism)[0]
        if scalar.is_zero:
            continue
        if list(morphism.image_module().dimension_vector) == [0, 1, 0, 0, 0, 0]:
            value = Fraction(int(scalar.numerator), int(scalar.denominator))
            representatives.append({"basis_index": index, "coefficient": str(value)})
    assert representatives
    return {
        "field": "QQ",
        "algebra_dimension": 120,
        "removed_arrows": sorted(ARROWS_OF_DEGREE_ONE),
        "mark_dimensions": list(mark.dimension_vector),
        "second_syzygy_dimensions": list(second.dimension_vector),
        "ext3_mark_to_projectives": regular,
        "second_syzygy_first_self_ext": extension.dimension,
        "hom_dimension_from_third_to_second_syzygy": maps.dimension,
        "nonzero_representatives_with_image_the_sink_simple": representatives,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--presentation", type=Path, default=DATA / "arc-192-presentation.json")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = verify(json.loads(args.presentation.read_text()))
    if args.check:
        assert result == json.loads(args.output.read_text())
    else:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
