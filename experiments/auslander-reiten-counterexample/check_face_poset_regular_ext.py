"""Compute the regular Ext of the minimal-face simple for the six-vertex projective plane."""
import argparse
from importlib.metadata import version
from itertools import combinations
import json
from pathlib import Path

import qpa


OUTPUT = Path("data/auslander-reiten-counterexample/projective-plane-face-regular-ext.json")


def face_poset():
    # The link of vertex 5 is the perimeter pentagon.
    facets = [{5, i, (i + 1) % 5} for i in range(5)]
    facets += [{i, (i + 1) % 5, (i + 3) % 5} for i in range(5)]
    faces = {subface for face in facets for size in range(4)
             for subface in combinations(sorted(face), size)}
    return sorted(faces, key=lambda face: (len(face), face))


def incidence_algebra(characteristic, faces):
    field = qpa.Field.prime(characteristic) if characteristic else qpa.Field.rational()
    labels = {face: f"v{i}" for i, face in enumerate(faces)}
    arrows = {}
    for upper in faces:
        for removed in upper:
            lower = tuple(i for i in upper if i != removed)
            arrows[lower, upper] = f"a{len(arrows)}"
    endpoints = [(labels[lower], labels[upper], name) for (lower, upper), name in arrows.items()]
    paths = qpa.PathAlgebra(field, qpa.Quiver(list(labels.values()), endpoints))
    relations = []
    for upper in faces:
        for i, j in combinations(upper, 2):
            left = tuple(v for v in upper if v != i)
            right = tuple(v for v in upper if v != j)
            lower = tuple(v for v in upper if v != i and v != j)
            first = paths.generator(arrows[lower, left]) * paths.generator(arrows[left, upper])
            second = paths.generator(arrows[lower, right]) * paths.generator(arrows[right, upper])
            relations.append(first - second)
    return paths.quotient(relations)


def regular_groups(characteristic, faces):
    algebra = incidence_algebra(characteristic, faces)
    assert int(algebra.dimension()) == sum(2**len(face) for face in faces) == 153
    simple = algebra.simple_modules()[0]
    projectives = algebra.indecomposable_projectives()
    rows = [[simple.hom_basis_with_coefficients_to(module).dimension for module in projectives]]
    syzygy = simple
    for degree in range(1, 4):
        rows.append(list(syzygy.ext1_dimensions(projectives)))
        syzygy = syzygy.first_syzygy()
    assert syzygy.first_syzygy().dimension == 0
    expected = [0, 0, int(characteristic == 2), 31 + int(characteristic == 2)]
    assert [sum(row) for row in rows] == expected
    return {"characteristic": characteristic, "regular_ext_dimensions": expected,
            "dimensions_by_indecomposable_projective": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--characteristics", type=int, nargs="+", default=[0, 2, 3])
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    faces = face_poset()
    result = {"qpa_rust_version": version("qpa-rust"), "faces": faces,
              "algebra_dimension": 153, "cases": [regular_groups(p, faces) for p in args.characteristics]}
    serialized = json.dumps(result, indent=2) + "\n"
    if args.check:
        assert serialized == args.output.read_text()
    else:
        args.output.write_text(serialized)


if __name__ == "__main__":
    main()
