"""Replay the 80- and 96-dimensional quotients of the marked rational ARC algebra."""

import argparse
from importlib.metadata import version
import json
from pathlib import Path

import qpa


DATA = Path(__file__).resolve().parents[2] / "data" / "auslander-reiten-counterexample"


def verify(record, size):
    deleted = {"a0", "a4", "a10", "a11", "a22", "a23"}
    if size == 80:
        deleted.update(["a25", "a26"])
    vertices = [f"v{i}" for i in record["vertices"]]
    arrows = [a for a in record["arrows"] if a["name"] not in deleted]
    quiver = [(vertices[a["source"]], vertices[a["target"]], a["name"]) for a in arrows]
    field = qpa.Field.rational()
    path = qpa.PathAlgebra(field, qpa.Quiver(vertices, quiver))
    polynomials = []
    for relation in record["relations"]:
        polynomial = path.zero()
        for numerator, denominator, word in relation:
            if not deleted.isdisjoint(word):
                continue
            monomial = path.generator(word[0])
            for arrow in word[1:]:
                monomial *= path.generator(arrow)
            polynomial += monomial.scale_left(field.element(numerator) / field.element(denominator))
        if not polynomial.is_zero:
            polynomials.append(polynomial)
    algebra = path.quotient(polynomials)
    mark = algebra.module_from_integer_matrices(
        record["marked_dimensions"], [(a["name"], a["action"]) for a in arrows]
    )
    assert mark is not None and int(algebra.dimension()) == size
    projectives = algebra.indecomposable_projectives()
    cartan = [list(p.dimension_vector) for p in projectives]
    main = sum(sum(row[:4]) for row in cartan[:4])
    tip = sum(sum(row[4:]) for row in cartan[4:])
    assert (main, tip, size - main - tip) == (56, 8, size - 64)
    assert mark.hom_dimension_to(mark) == 1

    source = mark
    rows = []
    for degree in range(1, 7):
        rows.append(source.ext1_dimensions([mark, *projectives]))
        source = source.first_syzygy()
        if degree == 3:
            third = source
    expected = {
        80: [[0, 0, 0, 0, 0, 0, 0], [0, 2, 2, 1, 1, 1, 1], [1, 0, 0, 0, 0, 1, 1]],
        96: [[0, 0, 0, 0, 0, 1, 1], [0, 2, 2, 2, 2, 3, 3], [1, 2, 2, 1, 1, 3, 3]],
    }
    assert rows == expected[size] + [[0] * 7 for _ in range(3)]
    source = third
    self_ext = []
    for _ in range(3):
        self_ext.append(source.ext1_dimension(third))
        source = source.first_syzygy()
    assert self_ext == [0, 0, 1]
    return {
        "dimension": size, "deleted": sorted(deleted), "projectives": cartan,
        "mark_endomorphism_dimension": 1, "ext_to_mark_and_projectives_degrees_1_to_6": rows,
        "third_syzygy_vector": list(third.dimension_vector), "third_syzygy_self_ext_degrees_1_to_3": self_ext,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    record = json.loads((DATA / "arc-192-presentation.json").read_text())
    result = {"field": "QQ", "engine": f"qpa-rust {version('qpa-rust')}",
              "convention": "Right modules, row vectors; paths are in traversal order",
              "quotients": [verify(record, size) for size in (80, 96)]}
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    for item in result["quotients"]:
        print(item["dimension"], item["third_syzygy_vector"], item["third_syzygy_self_ext_degrees_1_to_3"])
