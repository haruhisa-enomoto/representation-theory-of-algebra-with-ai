#!/usr/bin/env python3
"""Verify a gendo-symmetric counterexample to Cruz--Marczinzik's question.

For C=k(1->2->3)/(path of length two), put B=T(C), let C be a right
B-module through the trivial-extension projection B->C, and put
A=End_B(B+C).  The certificate contains the resulting six-vertex bound
quiver.  This program verifies the construction, its presentation, global
dimension, and regular-bimodule injective dimension using Python QPA.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import qpa


DEFAULT_CERTIFICATE = Path(
    "data/paper-conjecture-resolutions/"
    "cruz-marczinzik-gendo-symmetric-counterexample.json"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def field_from_record(record: dict[str, Any]):
    if record["kind"] == "rational":
        return qpa.Field.rational()
    if record["kind"] == "prime":
        return qpa.Field.prime(int(record["characteristic"]))
    raise ValueError(f"unsupported field record: {record}")


def path_word(parent: object, names: list[str]):
    value = parent.generator(names[0])
    for name in names[1:]:
        value = value * parent.generator(name)
    return value


def relations(parent: object, records: list[list[list[Any]]]):
    answer = []
    for record in records:
        value = parent.zero()
        for coefficient, word in record:
            value = value + path_word(parent, word).scale_left(
                parent.field.element(int(coefficient))
            )
        answer.append(value)
    return answer


def build_quotient(field: object, presentation: dict[str, Any]):
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            presentation["vertices"],
            [tuple(arrow) for arrow in presentation["arrows"]],
        ),
    )
    quotient = parent.quotient(relations(parent, presentation["relations"]))
    return quotient, qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def verify_field(certificate: dict[str, Any], field_record: dict[str, Any]):
    field_name = field_record["name"]
    field = field_from_record(field_record)
    expected = certificate["expected"]

    source, source_wrapper = build_quotient(field, certificate["source_algebra"])
    require(
        int(source.dimension()) == expected["source_dimension"],
        f"{field_name}: source dimension mismatch",
    )
    require(
        int(source.global_dimension_bounded(8))
        == expected["source_global_dimension"],
        f"{field_name}: source global dimension mismatch",
    )

    base_wrapper = source_wrapper.trivial_extension()
    projection = source_wrapper.trivial_extension_projection()
    require(base_wrapper is not None, f"{field_name}: trivial extension failed")
    require(projection is not None, f"{field_name}: trivial-extension projection failed")
    require(
        base_wrapper.is_symmetric_algebra(),
        f"{field_name}: trivial extension was not symmetric",
    )
    base = base_wrapper.quotient_algebra
    require(base is not None, f"{field_name}: trivial extension has no quotient")
    require(
        int(base.dimension()) == expected["trivial_extension_dimension"],
        f"{field_name}: trivial-extension dimension mismatch",
    )

    # The first three summands form B_B; the last three form the inflated C_B.
    generator = list(base.indecomposable_projectives()) + [
        module.restrict_scalars(projection)
        for module in source.indecomposable_projectives()
    ]
    require(
        [int(module.dimension) for module in generator]
        == expected["generator_summand_dimensions"],
        f"{field_name}: generator summands mismatch",
    )
    converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
        generator, 96
    )
    require(
        not converted.relations_may_be_incomplete,
        f"{field_name}: endomorphism presentation search was incomplete",
    )
    host_wrapper = converted.algebra
    host = host_wrapper.quotient_algebra
    require(host is not None, f"{field_name}: host has no quotient presentation")

    require(
        host.quiver.vertices == certificate["host_presentation"]["vertices"],
        f"{field_name}: host vertices mismatch",
    )
    require(
        host.quiver.arrows
        == [tuple(arrow) for arrow in certificate["host_presentation"]["arrows"]],
        f"{field_name}: host arrows mismatch",
    )
    explicit, _explicit_wrapper = build_quotient(
        field, certificate["host_presentation"]
    )
    require(
        [str(relation) for relation in host.relations]
        == [str(relation) for relation in explicit.relations],
        f"{field_name}: host relations mismatch",
    )
    require(
        int(host.dimension()) == expected["host_dimension"],
        f"{field_name}: host dimension mismatch",
    )

    simple_pds = [simple.projective_dimension(10) for simple in host.simple_modules()]
    require(
        simple_pds == expected["host_simple_projective_dimensions"],
        f"{field_name}: simple projective dimensions mismatch",
    )
    require(
        int(host.global_dimension_bounded(10)) == expected["host_global_dimension"],
        f"{field_name}: host global dimension mismatch",
    )

    regular = host_wrapper.algebra_as_module_over_enveloping_algebra()
    dual = host_wrapper.dual_of_algebra_as_module_over_enveloping_algebra()
    require(regular is not None, f"{field_name}: regular bimodule failed")
    require(dual is not None, f"{field_name}: dual regular bimodule failed")
    regular_id = regular.injective_dimension(10)
    dual_pd = dual.projective_dimension(10)
    require(
        regular_id == expected["regular_bimodule_injective_dimension"],
        f"{field_name}: regular-bimodule injective dimension mismatch",
    )
    require(
        dual_pd == expected["dual_regular_bimodule_projective_dimension"],
        f"{field_name}: dual-bimodule projective dimension mismatch",
    )
    require(
        regular_id != 2 * expected["host_global_dimension"],
        f"{field_name}: candidate does not contradict the proposed equality",
    )
    return {
        "field": field_name,
        "symmetric_base_dimension": int(base.dimension()),
        "generator_summand_dimensions": [int(module.dimension) for module in generator],
        "host_dimension": int(host.dimension()),
        "simple_projective_dimensions": simple_pds,
        "global_dimension": int(host.global_dimension_bounded(10)),
        "regular_bimodule_injective_dimension": regular_id,
        "dual_regular_bimodule_projective_dimension": dual_pd,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--certificate", type=Path, default=DEFAULT_CERTIFICATE)
    parser.add_argument(
        "--field",
        action="append",
        help="certificate field name; repeat as needed (default: all)",
    )
    arguments = parser.parse_args()
    certificate = json.loads(arguments.certificate.read_text(encoding="utf-8"))
    fields = certificate["coefficient_fields"]
    if arguments.field:
        requested = set(arguments.field)
        fields = [record for record in fields if record["name"] in requested]
        require(len(fields) == len(requested), "unknown requested field")
    results = [verify_field(certificate, field) for field in fields]
    print(json.dumps({"verified": results}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
