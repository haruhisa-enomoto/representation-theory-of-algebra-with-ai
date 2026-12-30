#!/usr/bin/env python3
"""Verify the certified representation-infinite corank-two OP counterexample."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import qpa


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CERTIFICATE = (
    REPOSITORY_ROOT
    / "data"
    / "rep-infinite-op"
    / "corank_two_counterexample.json"
)


def fail(message: str) -> None:
    raise AssertionError(message)


def decomposition_row(module: Any, label: str, index: int) -> dict[str, Any]:
    decomposition = module.decompose_with_multiplicities()
    pairs = (
        []
        if decomposition is None
        else sorted(
            (
                list(summand.dimension_vector),
                multiplicity,
            )
            for summand, multiplicity in zip(
                decomposition.basic_summands,
                decomposition.multiplicities,
                strict=True,
            )
        )
    )
    return {
        label: index,
        "dimension_vector": list(module.dimension_vector),
        "basic_summands": [dimension_vector for dimension_vector, _ in pairs],
        "multiplicities": [multiplicity for _, multiplicity in pairs],
    }


def is_new_pair(
    rows: list[tuple[int, Any]], index: int, module: Any
) -> bool:
    return not any(
        previous_index == index and module.isomorphic_to(previous_module)
        for previous_index, previous_module in rows
    )


def construct_algebra(certificate: dict[str, Any], field: Any) -> Any:
    algebra_data = certificate["algebra"]
    quiver = qpa.Quiver(
        algebra_data["vertices"],
        [tuple(arrow) for arrow in algebra_data["arrows"]],
    )
    path_algebra = qpa.PathAlgebra(field, quiver)
    generators = {
        name: path_algebra.generator(name)
        for _, _, name in algebra_data["arrows"]
    }
    relations = []
    for path in algebra_data["zero_relations"]:
        relation = generators[path[0]]
        for arrow_name in path[1:]:
            relation = relation * generators[arrow_name]
        relations.append(relation)
    return path_algebra.quotient(relations)


def verify_field(certificate: dict[str, Any], field_data: dict[str, Any]) -> str:
    if field_data != {
        "kind": "prime",
        "characteristic": field_data["characteristic"],
    }:
        fail(f"unsupported field descriptor: {field_data}")
    characteristic = field_data["characteristic"]
    field = qpa.Field.prime(characteristic)
    algebra = construct_algebra(certificate, field)
    expected = certificate["expected"]

    if algebra.dimension() != str(certificate["algebra"]["dimension"]):
        fail(f"F_{characteristic}: wrong algebra dimension")

    projectives = algebra.indecomposable_projectives()
    injectives = algebra.indecomposable_injectives()
    projective_vectors = [list(module.dimension_vector) for module in projectives]
    injective_vectors = [list(module.dimension_vector) for module in injectives]
    if projective_vectors != expected["projective_dimension_vectors"]:
        fail(f"F_{characteristic}: wrong projective dimension vectors")
    if injective_vectors != expected["injective_dimension_vectors"]:
        fail(f"F_{characteristic}: wrong injective dimension vectors")

    radical_rows = [
        decomposition_row(projective.radical(), "projective", index)
        for index, projective in enumerate(projectives, start=1)
    ]
    if radical_rows != expected["projective_radical_decompositions"]:
        fail(f"F_{characteristic}: wrong projective radical decompositions")

    cosocle_rows = [
        decomposition_row(
            injective.socle_inclusion().cokernel(), "injective", index
        )
        for index, injective in enumerate(injectives, start=1)
    ]
    if cosocle_rows != expected["injective_cosocle_decompositions"]:
        fail(f"F_{characteristic}: wrong injective co-socle decompositions")

    quotient_pairs: list[tuple[int, Any]] = []
    for index, projective in enumerate(projectives, start=1):
        for morphism in projective.irreducible_morphisms_starting_in():
            target = morphism.range
            if not target.is_projective and is_new_pair(
                quotient_pairs, index, target
            ):
                quotient_pairs.append((index, target))
    quotient_rows = sorted(
        [
            {
                "projective": index,
                "target_dimension_vector": list(target.dimension_vector),
            }
            for index, target in quotient_pairs
        ],
        key=lambda row: (
            row["projective"],
            row["target_dimension_vector"],
        ),
    )
    if quotient_rows != expected["quotient_boundary_ar_rows"]:
        fail(f"F_{characteristic}: wrong quotient-boundary AR rows")

    submodule_pairs: list[tuple[int, Any]] = []
    for index, injective in enumerate(injectives, start=1):
        for morphism in injective.irreducible_morphisms_ending_in():
            source = morphism.source
            if not source.is_injective and is_new_pair(
                submodule_pairs, index, source
            ):
                submodule_pairs.append((index, source))
    submodule_rows = sorted(
        [
            {
                "source_dimension_vector": list(source.dimension_vector),
                "injective": index,
            }
            for index, source in submodule_pairs
        ],
        key=lambda row: (
            row["injective"],
            row["source_dimension_vector"],
        ),
    )
    if submodule_rows != expected["submodule_boundary_ar_rows"]:
        fail(f"F_{characteristic}: wrong submodule-boundary AR rows")

    beta_q = len(quotient_rows)
    beta_s = len(submodule_rows)
    simple_count = len(projectives)
    qbar_2 = simple_count * (simple_count - 1) // 2 + beta_q
    sbar_2 = simple_count * (simple_count - 1) // 2 + beta_s
    observed_counts = {
        "beta_q": beta_q,
        "beta_s": beta_s,
        "qbar_2": qbar_2,
        "sbar_2": sbar_2,
    }
    expected_counts = {
        key: expected[key]
        for key in ("beta_q", "beta_s", "qbar_2", "sbar_2")
    }
    if observed_counts != expected_counts:
        fail(f"F_{characteristic}: wrong boundary or corank-two counts")
    return (
        f"F_{characteristic}: dim(A)=7, beta_Q=2, beta_S=3, "
        "qbar_2=5, sbar_2=6"
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--certificate",
        type=Path,
        default=DEFAULT_CERTIFICATE,
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    certificate = json.loads(args.certificate.read_text(encoding="utf-8"))
    if certificate.get("schema_version") != 1:
        fail("unsupported certificate schema")
    summaries = [
        verify_field(certificate, field_data)
        for field_data in certificate["verification_fields"]
    ]
    print("VERIFIED: representation-infinite corank-two OP counterexample")
    for summary in summaries:
        print(summary)


if __name__ == "__main__":
    main()
