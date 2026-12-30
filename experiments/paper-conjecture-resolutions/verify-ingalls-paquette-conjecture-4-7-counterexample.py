#!/usr/bin/env python3
"""Verify a counterexample to Ingalls--Paquette Conjecture 4.7 with QPA.

The certificate gives one four-vertex monomial algebra, an idempotent, three
coefficient fields, and expected exact invariants.  This verifier reconstructs
the quotient algebra, its simple projective resolutions, the complement
corner, and the selected Yoneda algebra data through the global dimension.
It also verifies the radical-square-zero presentation determined by those Ext
groups and checks the intermediate corner predicted by Klapproth's theorem.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import qpa


DEFAULT_CERTIFICATE = Path(
    "data/paper-conjecture-resolutions/"
    "ingalls-paquette-conjecture-4-7-counterexample.json"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def field_from_record(record: dict[str, Any]) -> object:
    if record["kind"] == "rational":
        return qpa.Field.rational()
    if record["kind"] == "prime":
        return qpa.Field.prime(int(record["characteristic"]))
    raise ValueError(f"unsupported field record: {record}")


def concrete_wrapper(wrapper: object):
    if wrapper.is_quotient:
        require(wrapper.quotient_algebra is not None, "quotient wrapper has no algebra")
        return wrapper.quotient_algebra
    require(wrapper.path_algebra is not None, "path wrapper has no algebra")
    return wrapper.path_algebra


def canonical_dimension(algebra: object) -> int:
    basis = algebra.canonical_basis()
    require(basis is not None, "algebra did not return a finite canonical basis")
    return len(basis)


def build_algebra(field: object, presentation: dict[str, Any]):
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            presentation["vertices"],
            [tuple(arrow) for arrow in presentation["arrows"]],
        ),
    )
    relations = []
    for word in presentation["monomial_relations"]:
        relation = parent.generator(word[0])
        for arrow_name in word[1:]:
            relation = relation * parent.generator(arrow_name)
        relations.append(relation)
    quotient = parent.quotient(relations)
    return quotient, qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def corner(wrapper: object, algebra: object, retained_one_based: list[int]):
    names = [wrapper.quiver.vertices[index - 1] for index in retained_one_based]
    idempotent = sum((algebra.generator(name) for name in names), algebra.zero())
    result = wrapper.quiver_algebra_of_eae(
        qpa.QuiverAlgebraElement.from_quotient_element(idempotent)
    )
    return result, concrete_wrapper(result)


def resolution_record(simple: object, bound: int = 12) -> dict[str, Any]:
    projective_dimension = simple.projective_dimension(bound)
    require(projective_dimension is not None, "simple projective dimension exceeded bound")
    terms = []
    syzygy = simple
    for _degree in range(projective_dimension + 1):
        cover = syzygy.projective_cover()
        terms.append(cover.source.projective_description())
        syzygy = syzygy.first_syzygy()
    return {
        "projective_dimension": projective_dimension,
        "terms_degree_0_up": terms,
    }


def selected_ext_dimensions(
    simples: list[object], selected_one_based: list[int], maximum_degree: int
) -> dict[str, dict[str, int]]:
    answer = {}
    for degree in range(1, maximum_degree + 1):
        row = {}
        for source in selected_one_based:
            syzygy = simples[source - 1].nth_syzygy(degree - 1)
            for target in selected_one_based:
                value = syzygy.ext1(simples[target - 1]).dimension
                if value:
                    row[f"S{source}_to_S{target}"] = value
        answer[str(degree)] = row
    return answer


def build_presented_yoneda(field: object, presentation: dict[str, Any]):
    quiver = qpa.Quiver(
        presentation["vertices"],
        [tuple(arrow) for arrow in presentation["arrows"]],
    )
    return qpa.QuotientAlgebra.truncated(field, quiver, 2)


def verify_field(certificate: dict[str, Any], field_record: dict[str, Any]) -> dict[str, Any]:
    field_name = field_record["name"]
    field = field_from_record(field_record)
    expected = certificate["expected"]
    algebra, wrapper = build_algebra(field, certificate["presentation"])

    require(
        canonical_dimension(algebra) == expected["dimension_A"],
        f"{field_name}: dimension(A) mismatch",
    )
    require(
        algebra.global_dimension_bounded(12) == expected["global_dimension_A"],
        f"{field_name}: global dimension of A mismatch",
    )

    simples = algebra.simple_modules()
    resolutions = {
        f"S{index + 1}": resolution_record(simple)
        for index, simple in enumerate(simples)
    }
    require(
        resolutions == expected["projective_resolutions"],
        f"{field_name}: minimal projective resolutions mismatch",
    )

    gamma_wrapper, gamma = corner(
        wrapper, algebra, certificate["complement_vertices_one_based"]
    )
    require(
        canonical_dimension(gamma) == expected["Gamma"]["dimension"],
        f"{field_name}: dimension(Gamma) mismatch",
    )
    require(
        gamma.global_dimension_bounded(12) == expected["Gamma"]["global_dimension"],
        f"{field_name}: global dimension of Gamma mismatch",
    )
    require(
        gamma_wrapper.quiver.arrows == expected["Gamma"]["quiver_arrows"],
        f"{field_name}: quiver of Gamma mismatch",
    )

    selected_vertices = certificate["idempotent_vertices_one_based"]
    ext_dimensions = selected_ext_dimensions(simples, selected_vertices, 5)
    require(
        ext_dimensions == expected["selected_ext_dimensions"],
        f"{field_name}: selected pairwise Ext dimensions mismatch",
    )
    selected = qpa.MatrixModule.direct_sum(
        [simples[index - 1] for index in selected_vertices]
    )
    require(selected is not None, f"{field_name}: selected direct sum failed")
    yoneda = selected.ext_algebra_generators(5)
    require(
        yoneda.dimensions == expected["yoneda_dimensions_through_degree_5"],
        f"{field_name}: Yoneda dimensions mismatch",
    )
    require(
        yoneda.generator_counts
        == expected["yoneda_minimal_generator_counts_through_degree_5"],
        f"{field_name}: Yoneda minimal generator counts mismatch",
    )
    require(
        yoneda.generator_counts[1:] == yoneda.dimensions[1:],
        f"{field_name}: positive Yoneda products do not have zero span",
    )

    yoneda_presentation = expected["yoneda_radical_square_zero_presentation"]
    presented_yoneda = build_presented_yoneda(field, yoneda_presentation)
    require(
        canonical_dimension(presented_yoneda) == yoneda_presentation["dimension"],
        f"{field_name}: presented Yoneda dimension mismatch",
    )
    require(
        presented_yoneda.global_dimension_bounded(12)
        == yoneda_presentation["global_dimension"],
        f"{field_name}: presented Yoneda global dimension mismatch",
    )

    obstruction = expected["infinite_sandwiched_corner"]
    obstruction_wrapper, obstruction_corner = corner(
        wrapper, algebra, obstruction["retained_vertices_one_based"]
    )
    require(
        canonical_dimension(obstruction_corner) == obstruction["dimension"],
        f"{field_name}: sandwiched-corner dimension mismatch",
    )
    require(
        len(obstruction_wrapper.quiver.arrows) == obstruction["quiver_arrow_count"],
        f"{field_name}: sandwiched-corner arrow count mismatch",
    )
    require(
        len(getattr(obstruction_corner, "relations", [])) == obstruction["relation_count"],
        f"{field_name}: sandwiched-corner relation count mismatch",
    )
    require(
        not str(obstruction_corner.global_dimension_bounded(12)).isdigit(),
        f"{field_name}: sandwiched corner unexpectedly has certified finite global dimension",
    )

    return {
        "field": field_name,
        "dimension_A": canonical_dimension(algebra),
        "global_dimension_A": algebra.global_dimension_bounded(12),
        "global_dimension_Gamma": gamma.global_dimension_bounded(12),
        "yoneda_dimensions": yoneda.dimensions,
        "yoneda_minimal_generator_counts": yoneda.generator_counts,
        "global_dimension_Y": presented_yoneda.global_dimension_bounded(12),
    }


def verify(certificate: dict[str, Any]) -> dict[str, Any]:
    require(certificate.get("schema_version") == 1, "unsupported certificate schema")
    require(certificate.get("module_side") == "right", "module-side mismatch")
    require(
        certificate.get("path_multiplication") == "left-to-right",
        "path convention mismatch",
    )
    rows = [verify_field(certificate, record) for record in certificate["fields"]]
    return {
        "status": "verified",
        "target": certificate["target"],
        "fields": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate", nargs="?", type=Path, default=DEFAULT_CERTIFICATE)
    args = parser.parse_args()
    certificate = json.loads(args.certificate.read_text(encoding="utf-8"))
    print(json.dumps(verify(certificate), indent=2))


if __name__ == "__main__":
    main()
