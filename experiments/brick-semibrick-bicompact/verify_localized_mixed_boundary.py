"""Verify finite inputs for the localized mixed-boundary exclusion over Q.

QPA constructs the two algebras, three proposed lower labels and a specified
kernel of a map between injectives. The note independently treats every
possible dimension of an upper label; this is not a module search.
"""
from __future__ import annotations

import json
import platform
import resource
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa

resource.setrlimit(resource.RLIMIT_AS, (3 * 1024**3, 3 * 1024**3))


def verify(two_sided: bool) -> dict:
    names = ("e", "x", "y", "v")
    field = qpa.Field.rational()
    path = qpa.PathAlgebra(field, qpa.Quiver.indexed(
        4, [(i, i + 1, f"{a}{i}") for i in (1, 2, 3) for a in names]
    ))
    arrows = {a: [path.generator(f"{a}{i}") for i in (1, 2, 3)]
              for a in names}
    e, x, y, v = (arrows[a] for a in names)
    relations = [e[i] * arrows[a][i + 1] - arrows[a][i] * e[i + 1]
                 for i in (0, 1) for a in names[1:]]
    relations += [v[i] * e[i + 1] - y[i] * e[i + 1] - y[i] * v[i + 1]
                  for i in (0, 1)]
    if two_sided:
        relations += [v[i] * y[i + 1] - y[i] * v[i + 1] for i in (0, 1)]
    for c, d in ((x, y), (y, x)):
        middle = d[0] * c[1] * d[2]
        cube = c[0] * c[1] * c[2]
        relations.append(d[0] * d[1] * c[2] + c[0] * d[1] * d[2]
                         + middle + middle + middle + cube + cube)
    algebra = path.quotient(relations)
    brick = algebra.module_from_integer_matrices([1, 1, 1, 1], [
        (f"{a}{i}", [[int(a == "e")]]) for i in (1, 2, 3) for a in names
    ])
    left = algebra.module_from_integer_matrices([1, 4, 0, 0], [
        (f"{a}1", [[int(j == i) for j in range(4)]])
        for i, a in enumerate(names)
    ])
    right = algebra.module_from_integer_matrices([0, 0, 4, 1], [
        (f"{a}3", [[int(j == i)] for j in range(4)])
        for i, a in enumerate(names)
    ])
    lower = [brick, left, right]
    hom = [[len(a.hom_basis_to(b)) for b in lower] for a in lower]
    assert hom == [[1, 0, 0], [0, 1, 0], [0, 0, 1]], hom
    print("Construct injective kernel", two_sided, flush=True)
    injectives = algebra.indecomposable_injectives()
    i3, i4 = injectives[2:]
    basis = i4.hom_basis_to(i3)
    assert len(basis) == 4
    domain = qpa.MatrixModule.direct_sum([i4] * 4)
    projections = domain.direct_sum_projections()
    boundary = projections[0].compose(basis[0])
    for j in range(1, 4):
        boundary = boundary + projections[j].compose(basis[j])
    target = boundary.kernel()
    simple = algebra.simple_modules()[1]
    record = {
        "two_sided": two_sided,
        "algebra_dimension": algebra.dimension(),
        "lower_dimensions": [b.dimension_vector for b in lower],
        "lower_hom_matrix": hom,
        "injective_dimensions": [m.dimension_vector for m in injectives],
        "Hom_I4_I3": len(basis),
        "boundary_cokernel": boundary.cokernel().dimension_vector,
        "R_dimension": target.dimension_vector,
        "R_top": target.top().dimension_vector,
        "Hom_B_R": len(brick.hom_basis_to(target)),
        "Hom_B_I4": len(brick.hom_basis_to(i4)),
        "Hom_B_I3": len(brick.hom_basis_to(i3)),
        "Hom_S2_R": len(simple.hom_basis_to(target)),
        "Hom_B_S2": len(brick.hom_basis_to(simple)),
        "Ext1_B_S2": brick.ext1(simple).dimension,
    }
    expected = [93, 40, 15, 4] if two_sided else [112, 44, 15, 4]
    assert record["R_dimension"] == expected, record
    assert record["R_top"] == [expected[0], 0, 0, 0], record
    assert record["boundary_cokernel"] == [0, 0, 0, 0], record
    assert record["Hom_B_R"] == record["Ext1_B_S2"] == 3, record
    assert record["Hom_B_I3"] == record["Hom_B_I4"] == 1, record
    assert record["Hom_S2_R"] == record["Hom_B_S2"] == 0, record
    record["derived_Ext1_R_S2"] = 4 * expected[0] - expected[1]
    assert record["derived_Ext1_R_S2"] == (332 if two_sided else 404), record
    print(json.dumps(record, sort_keys=True), flush=True)
    return record


def main() -> None:
    records = [verify(False), verify(True)]
    output = {
        "date": datetime.now().astimezone().isoformat(),
        "agent": "/root",
        "scope": "Two specified algebras, three lower labels and one injective kernel for each",
        "engine": "QPA Rust port through Python qpa",
        "qpa_rust_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "field": "Q",
        "conventions": "Right modules, row actions, traversal-order products",
        "status": "complete",
        "records": records,
    }
    destination = Path("data/brick-semibrick-bicompact/localized-mixed-boundary.json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(destination, flush=True)


if __name__ == "__main__":
    main()
