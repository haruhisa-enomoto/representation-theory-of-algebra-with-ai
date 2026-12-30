"""Compare the annihilators of two marked syzygies with those of their self-extensions."""

from fractions import Fraction
from importlib.metadata import version
import json
from pathlib import Path

import qpa


DATA = Path(__file__).resolve().parents[2] / "data" / "auslander-reiten-counterexample"


def verify(size):
    if size == 81:
        record = json.loads((DATA / "folded-point-81.json").read_text())
        vertices = record["vertices"]
        arrows = list(map(tuple, record["arrows"]))
        actions = list(record["marked_actions"].items())
        relations = [[(Fraction(c), w) for c, w in line] for line in record["relations"]]
        syzygy_index = 3
    else:
        record = json.loads((DATA / "arc-192-presentation.json").read_text())
        omitted = {"a1", "a5", "a18", "a19"}
        vertices = [f"v{i}" for i in record["vertices"]]
        kept = [a for a in record["arrows"] if a["name"] not in omitted]
        arrows = [(vertices[a["source"]], vertices[a["target"]], a["name"]) for a in kept]
        actions = [(a["name"], a["action"]) for a in kept]
        relations = [[(Fraction(c, d), w) for c, d, w in line if omitted.isdisjoint(w)]
                     for line in record["relations"]]
        syzygy_index = 2
    field = qpa.Field.rational()
    path_algebra = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    polynomials = []
    for relation in relations:
        polynomial = path_algebra.zero()
        for coefficient, word in relation:
            value = path_algebra.generator(word[0])
            for arrow in word[1:]:
                value = value * path_algebra.generator(arrow)
            value = value.scale_left(field.element(coefficient.numerator) / field.element(coefficient.denominator))
            polynomial += value
        if not polynomial.is_zero:
            polynomials.append(polynomial)
    algebra = path_algebra.quotient(polynomials)
    mark = algebra.module_from_integer_matrices(record["marked_dimensions"], actions)
    assert mark is not None and int(algebra.dimension()) == size
    module = mark.nth_syzygy(syzygy_index)
    ext = module.ext1(module)
    assert ext.dimension == 1
    middle = ext.syzygy_inclusion.push_out_with(ext.basis[0])[0].range
    output = (module.dimension, middle.dimension, len(module.annihilator()), len(middle.annihilator()))
    assert output == {81: (86, 172, 18, 18), 120: (56, 112, 43, 43)}[size]
    return output


if __name__ == "__main__":
    print("qpa-rust", version("qpa-rust"), "over QQ")
    for dimension in (81, 120):
        print(dimension, verify(dimension))
