"""Compute ordinary self and regular extensions in the sixteen-dimensional example."""
import argparse
from importlib.metadata import version
import json
from pathlib import Path

import qpa


def presentation():
    field = qpa.Field.rational()
    quiver = qpa.Quiver(["u", "v"], [
        ("u", "v", "x"), ("u", "v", "y"), ("u", "u", "a"),
        ("v", "v", "b"), ("v", "u", "c"),
    ])
    paths = qpa.PathAlgebra(field, quiver)
    x, y, a, b, c = [paths.generator(name) for name in ("x", "y", "a", "b", "c")]
    relations = [
        a*x - x*b,
        (a*y).scale_left(field.element(2)) - y*b,
        (a*a).scale_left(field.element(4)) + (x*c).scale_left(field.element(3)) - y*c,
        b*c,
        (c*y - b*b).scale_left(field.element(4)) - (c*x).scale_left(field.element(3)),
        c*a,
        y*c*x - (x*c*x).scale_left(field.element(3)) - (x*b*b).scale_left(field.element(4)),
        b*b*b, c*x*b, c*x*c,
    ]
    algebra = paths.quotient(relations)
    assert algebra.is_admissible and int(algebra.dimension()) == 16
    mark = algebra.module_from_matrices([2, 2], [
        ("x", [[1, 0], [0, 1]]),
        ("y", [[3, 0], [0, field.element(3) / field.element(4)]]),
        ("c", [[0, 1], [0, 0]]),
    ])
    return algebra, mark


def calculate():
    algebra, mark = presentation()
    projectives = algebra.indecomposable_projectives()
    assert [list(p.dimension_vector) for p in projectives] == [[4, 7], [1, 4]]
    records = []
    for shift in (0, 1, 3):
        module = mark.nth_syzygy(shift) if shift else mark
        source = module
        rows = []
        for degree in range(1, 13):
            values = list(source.ext1_dimensions([module, *projectives]))
            self_ext = int((shift, degree) in ((0, 3), (3, 1)))
            regular = int((shift == 0 and degree in (1, 3)) or (shift, degree) == (1, 2))
            assert values == [self_ext, regular, regular], (shift, degree, values)
            rows.append({"degree": degree, "source_dimension": source.dimension,
                         "self_ext": self_ext, "regular_projectives": values[1:]})
            source = source.first_syzygy()
        records.append({"syzygy": shift, "dimension_vector": list(module.dimension_vector),
                        "endomorphism_dimension": module.hom_dimension_to(module), "extensions": rows})
    assert [sum(row["dimension_vector"]) for row in records] == [4, 7, 7]
    return {"field": "Q", "engine": f"qpa-rust {version('qpa-rust')}",
            "algebra_dimension": 16, "modules": records}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    destination = parser.parse_args().output
    report = calculate()
    if destination:
        destination.write_text(json.dumps(report, indent=2) + "\n")
    for entry in report["modules"]:
        print(entry["syzygy"], entry["dimension_vector"], [r["self_ext"] for r in entry["extensions"]])
