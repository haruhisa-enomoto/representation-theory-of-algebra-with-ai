"""Verify the finite certificate for the 29-dimensional rational example.

All algebra and module operations use QPA. The all-degree and universal
arguments are in the accompanying mathematical note, not in these tests.
Run from the repository root with ``uv run python``.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from importlib.metadata import version
import json
from pathlib import Path

import qpa


def make_algebra(certificate: dict, *, opposite_triangular: bool):
    field = qpa.Field.rational()
    loops = certificate["corner_loops"]
    vertices = ["new", "old"] if opposite_triangular else ["old"]
    arrows = [("old", "old", name) for name in loops]
    if opposite_triangular:
        arrows += [("old", "new", name) for name in ["a", "b"]]
    path = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))

    def term(word):
        result = path.generator(word[0])
        for letter in word[1:]:
            result = result * path.generator(letter)
        return result

    relations = [
        term(x + y) - term(y + x)
        for i, x in enumerate(loops)
        for y in loops[i + 1 :]
    ]
    definitions = certificate["corner_relations"][:]
    if opposite_triangular:
        definitions += certificate["opposite_bridge_relations"]
    for definition in definitions:
        relation = path.zero()
        for coefficient, word in definition:
            relation += term(word).scale_left(field.element(coefficient))
        relations.append(relation)
    return path.quotient(relations)


def parameter_map(algebra, parameter, *, transpose=False):
    zero = algebra.zero()
    v, x, y, z = [algebra.generator(name) for name in "vxyz"]
    fixed = [[v, zero], [y, z]] if transpose else [[v, y], [zero, z]]
    variable = (
        [[zero, x], [zero, zero]] if transpose else [[zero, zero], [x, zero]]
    )
    fixed_map = algebra.homomorphism_of_projectives_from_matrix(fixed, [1, 1], [1, 1])
    variable_map = algebra.homomorphism_of_projectives_from_matrix(variable, [1, 1], [1, 1])
    value = Fraction(parameter)
    return fixed_map + variable_map.scale(
        algebra.field.element(value.numerator, value.denominator)
    )


def ext1_from_cover(module, cover, syzygy, target):
    return (
        len(syzygy.hom_basis_to(target))
        - len(cover.source.hom_basis_to(target))
        + len(module.hom_basis_to(target))
    )


def verify(certificate):
    if certificate["schema"] != "weak-gorenstein-js29-v1":
        raise ValueError("unknown certificate schema")
    if certificate["field"] != "Q" or certificate["parameter"] != 2:
        raise ValueError("this certificate is for Q and parameter 2")
    r = make_algebra(certificate, opposite_triangular=False)
    regular = r.indecomposable_projectives()[0]
    parameters = ["4", "2", "1", "1/2", "1/4"]
    maps = [parameter_map(r, value) for value in parameters]
    attachment = parameter_map(r, 2, transpose=True).cokernel()
    observed = {
        "corner_dimension": int(r.dimension()),
        "corner_radical_layers": regular.radical_series(),
        "corner_socle_dimension": regular.socle().dimension,
        "parameter_ranks": {
            value: differential.image_module().dimension
            for value, differential in zip(parameters, maps)
        },
        "successive_composition_ranks": [
            maps[i + 1].compose(maps[i]).image_module().dimension
            for i in range(len(maps) - 1)
        ],
        "attachment_dimension": attachment.dimension,
        "attachment_radical_layers": attachment.radical_series(),
        "attachment_socle_dimension": attachment.socle().dimension,
    }
    a_op = make_algebra(certificate, opposite_triangular=True)
    witness = a_op.module_from_integer_matrices(
        certificate["witness_dimension_vector"],
        [(name, matrix) for name, matrix in certificate["witness_actions"].items()],
    )
    evaluation = witness.identity_to_double_star()
    projectives = a_op.indecomposable_projectives()
    observed.update(
        {
            "algebra_dimension": int(a_op.dimension()),
            "left_projective_dimension_vectors": [p.dimension_vector for p in projectives],
            "witness_dimension_vector": witness.dimension_vector,
            "dual_dimension_vector": witness.star().dimension_vector,
            "double_dual_dimension_vector": evaluation.range.dimension_vector,
            "evaluation_kernel": evaluation.kernel().dimension_vector,
            "evaluation_cokernel": evaluation.cokernel().dimension_vector,
        }
    )
    prefix = []
    module = witness
    for degree in [1, 2]:
        cover = module.projective_cover()
        syzygy = cover.kernel()
        prefix.append(
            {
                "degree": degree,
                "projective": cover.source.dimension_vector,
                "syzygy": syzygy.dimension_vector,
                "ext_into_projectives": [
                    ext1_from_cover(module, cover, syzygy, p) for p in projectives
                ],
            }
        )
        module = syzygy
    observed["resolution_prefix"] = prefix
    if observed != certificate["expected"]:
        raise AssertionError(
            "certificate mismatch:\n" + json.dumps(observed, indent=2, sort_keys=True)
        )
    return {
        "schema": certificate["schema"],
        "engine": "qpa-rust",
        "engine_version": version("qpa-rust"),
        "field": "Q",
        "verified": True,
        "scope": "Listed finite invariants only; all-degree proof is separate.",
        "observed": observed,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "certificate", nargs="?", type=Path,
        default=Path(__file__).with_name("js29-input.json"),
    )
    parser.add_argument("--write-certificate", type=Path)
    args = parser.parse_args()
    certificate = json.loads(args.certificate.read_text())
    result = verify(certificate)
    if args.write_certificate:
        args.write_certificate.parent.mkdir(parents=True, exist_ok=True)
        args.write_certificate.write_text(json.dumps(certificate, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
