"""Exact finite hypotheses for the localized Sklyanin boundary obstruction.

This is a closed verification of two specified algebras over Q, not a module
search. QPA performs every algebra and module operation. The mathematical
argument transports these characteristic-zero data to C and treats all
dimensions of possible canonical upper labels.
"""

from __future__ import annotations

import json
import platform
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


def verify(two_sided: bool) -> dict:
    names = ("e", "x", "y", "v")
    path = qpa.PathAlgebra(
        qpa.Field.rational(),
        qpa.Quiver.indexed(
            4, [(i, i + 1, f"{a}{i}") for i in (1, 2, 3) for a in names]
        ),
    )
    arrows = {
        a: [path.generator(f"{a}{i}") for i in (1, 2, 3)] for a in names
    }
    e, x, y, v = (arrows[a] for a in names)
    relations = [
        e[i] * arrows[a][i + 1] - arrows[a][i] * e[i + 1]
        for i in (0, 1)
        for a in names[1:]
    ]
    relations += [
        v[i] * e[i + 1] - y[i] * e[i + 1] - y[i] * v[i + 1]
        for i in (0, 1)
    ]
    if two_sided:
        relations += [
            v[i] * y[i + 1] - y[i] * v[i + 1] for i in (0, 1)
        ]
    for c, d in ((x, y), (y, x)):
        middle = d[0] * c[1] * d[2]
        cube = c[0] * c[1] * c[2]
        relations.append(
            d[0] * d[1] * c[2] + c[0] * d[1] * d[2]
            + middle + middle + middle + cube + cube
        )
    algebra = path.quotient(relations)
    brick = algebra.module_from_integer_matrices(
        [1, 1, 1, 1],
        [(f"{a}{i}", [[int(a == "e")]]) for i in (1, 2, 3) for a in names],
    )
    projectives = algebra.indecomposable_projectives()
    last_injective = algebra.indecomposable_injectives()[3]
    middle_simple = algebra.simple_modules()[1]
    p = projectives[0].dimension_vector[3]
    q = projectives[1].dimension_vector[3]
    a = projectives[0].dimension_vector[1]
    top = last_injective.top().dimension_vector
    d = brick.ext1(middle_simple).dimension
    record = {
        "inverse_relations": "two-sided" if two_sided else "right-inverse",
        "dimension": algebra.dimension(),
        "projective_dimensions": [m.dimension_vector for m in projectives],
        "last_injective_dimension": last_injective.dimension_vector,
        "last_injective_top": top,
        "Hom_B_S2": len(brick.hom_basis_to(middle_simple)),
        "Ext1_B_S2": d,
        "Hom_S2_I4": len(middle_simple.hom_basis_to(last_injective)),
        "Hom_I4_S2": len(last_injective.hom_basis_to(middle_simple)),
        "corner_parameters": {"a": a, "p": p, "q": q},
        "derived_Ext1_I_S2_in_corner": a * p - q,
        "obstruction_inequality": (a * p - q) * d > d * d + 1,
    }
    assert top == [p, 0, 0, 0], record
    assert last_injective.dimension_vector == [p, q, a, 1], record
    assert record["Hom_B_S2"] == record["Hom_S2_I4"] == record["Hom_I4_S2"] == 0
    assert a == 4 and d == 3, record
    assert record["obstruction_inequality"], record
    print(json.dumps(record, sort_keys=True), flush=True)
    return record


def main() -> None:
    records = [verify(False), verify(True)]
    output = {
        "scope": "Two explicit localized four-vertex Sklyanin encodings over Q",
        "date": datetime.now().astimezone().isoformat(),
        "agent": "/root",
        "backend": "QPA Rust port through Python binding",
        "qpa_rust_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "field": "Q",
        "conventions": "Right modules, row actions, traversal-order path products",
        "records": records,
        "status": "complete",
    }
    destination = Path("data/brick-semibrick-bicompact/localized-sklyanin-boundary.json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(destination, flush=True)


if __name__ == "__main__":
    main()
