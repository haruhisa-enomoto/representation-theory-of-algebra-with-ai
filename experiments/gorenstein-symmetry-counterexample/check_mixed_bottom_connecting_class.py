"""Check the two terminal relation lifts for the row G0/(s+h+2z)G1 over Q."""

import argparse
import hashlib
import json
import platform
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa
import sympy as sp

SOURCE = Path("data/openai-homological-counterexample-audit/gamma336-verification.json")
OUTPUT = Path("data/gorenstein-symmetry-counterexample/mixed-bottom-connecting-class.json")


def build_opposite(source):
    field = qpa.Field.rational()
    arrows = [(target, start, name) for start, target, name in source["arrows"]]
    quiver = qpa.Quiver([str(vertex) for vertex in source["vertices"]], arrows)
    path_algebra = qpa.PathAlgebra(field, quiver)
    relations = []
    for terms in source["relations"]:
        relation = path_algebra.zero()
        for coefficient, names in terms:
            path = path_algebra.element(quiver.path(names[::-1]))
            relation += path.scale_left(field.element(coefficient))
        relations.append(relation)
    return path_algebra.quotient(relations)


def corner(basis, start, target, returns):
    selected = []
    for element in basis:
        path = element.leading_monomial
        if int(path.source) == start and int(path.target) == target:
            if sum(str(arrow)[0] in "uv" for arrow in path.walk) == returns:
                selected.append(element)
    return selected


def coordinate_matrix(elements):
    columns = []
    for element in elements:
        columns.append({tuple(w): sp.Rational(str(c)) for w, c in element.external_representation})
    monomials = sorted(set().union(*(column.keys() for column in columns)))
    return sp.Matrix(len(monomials), len(columns), lambda i, j: columns[j].get(monomials[i], 0))


def combination(algebra, elements, coefficients):
    result = algebra.zero()
    for element, coefficient in zip(elements, coefficients, strict=True):
        if coefficient:
            scalar = algebra.field.element(int(coefficient.p), int(coefficient.q))
            result += element.scale_left(scalar)
    return result


def theta(algebra, index):
    z = algebra.generator(f"t{index}")
    return algebra.generator(f"s{index}") + algebra.generator(f"H{index}") + z.scale_left(algebra.field.element(2))


def word_labels(elements):
    return [[str(arrow) for arrow in element.leading_monomial.walk] for element in elements]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    raw = args.input.read_bytes()
    algebra = build_opposite(json.loads(raw))
    assert int(algebra.dimension()) == 336
    basis = algebra.canonical_basis()
    quartics = corner(basis, 0, 4, 0)
    row_three = corner(basis, 3, 4, 1)
    row_one = corner(basis, 1, 4, 1)
    bottom_lifts = [algebra.generator(name) for name in ("u0", "v0")]
    bottom_images = [theta(algebra, 0) * lift for lift in bottom_lifts]
    images = [image * quartic for image in bottom_images for quartic in quartics]
    free_lifts = [lift * quartic for lift in bottom_lifts for quartic in quartics]
    relations = coordinate_matrix(images).nullspace()
    lifted_relations = [combination(algebra, free_lifts, relation) for relation in relations]
    boundaries = [
        theta(algebra, 1) * algebra.generator(name) * element
        for name in ("E2", "F2")
        for element in row_three
    ]
    assert all((theta(algebra, 0) * value).is_zero for value in boundaries + lifted_relations)
    terminal_differential = coordinate_matrix([theta(algebra, 0) * element for element in row_one])
    boundary_rank = coordinate_matrix(boundaries).rank()
    augmented_rank = coordinate_matrix(boundaries + lifted_relations).rank()
    kernel_dimension = len(row_one) - terminal_differential.rank()
    assert (len(quartics), len(row_three), len(row_one), len(relations)) == (5, 10, 20, 2)
    assert (boundary_rank, augmented_rank, kernel_dimension) == (10, 12, 12)
    certificate = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "Codex /root",
        "input": str(args.input),
        "input_sha256": hashlib.sha256(raw).hexdigest(),
        "field": "Q",
        "qpa_rust": version("qpa-rust"),
        "sympy": version("sympy"),
        "python": platform.python_version(),
        "convention": "Right Gamma-modules. Reverse all arrows and paths in the source JSON so products follow left-module word order.",
        "theta": "s+h+2z",
        "quartic_basis": word_labels(quartics),
        "bottom_generators": ["theta(0)*u0", "theta(0)*v0"],
        "relation_columns_in_two_copies_of_quartic_basis": [[str(a) for a in column] for column in relations],
        "terminal_differential_kernel_dimension": kernel_dimension,
        "terminal_boundary_rank": boundary_rank,
        "terminal_boundary_and_lift_rank": augmented_rank,
        "connecting_class_terminal_rank": augmented_rank - boundary_rank,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate, indent=2) + "\n")
    print("Terminal class rank 2 over Q. Boundaries have rank 10 in a kernel of dimension 12.")


if __name__ == "__main__":
    main()
