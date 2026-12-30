#!/usr/bin/env python3
"""Verify the W-adjusted relation-family closure of P1214 orbit 29.

The maintained symbolic screen proves that every terminal-flat specialization
has a nonzero minimal-relation class with an arrow-annihilated representative.
This verifier additionally exhausts the 65,536-point flat locus directly from
the serialized symbolic columns and reconstructs six representative exact
relation-socle blocks from the defining ideal.
"""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
import json
from pathlib import Path
import platform

import z3

import lib.cartan_rank_two.filtered_family as filtered_family
from lib.cartan_campaign.census import RankTwoProfile
from lib.cartan_rank_two import (
    deserialize_bipartite_signature,
    filtered_ideal_row_templates,
    filtered_radical_multiple_row_templates,
    gf2_component_relation_socle_recurrence_certificate,
    gf2_filtered_family_common_relation_socle_certificate,
    gf2_filtered_family_relation_socle_certificate,
    gf2_minimal_bipartite_relation_layers,
    gf2_prepare_multi_filtered_relation_encoder,
    gf2_same_parity_tail_slots,
)
from lib.cartan_rank_two.gf2 import gf2_canonical_basis


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUTPUT = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "p1214-adjusted-relation-family.json"
)

PROFILE = RankTwoProfile(
    id="D31-S046-(4,2)-P1214",
    dimension=31,
    state_index=46,
    profile_index=1_214,
    cartan=((6, 5), (11, 9)),
    arrows=(4, 2),
    layers=((4, 2), (2, 6), (5, 2), (2, 2), (2, 1), (1, 0)),
)
SERIALIZED_SIGNATURE = [
    {"h0_basis": [1, 2, 4, 8], "h1_basis": [1, 2]},
    {"h0_basis": [4, 2], "h1_basis": [128, 64, 32, 20, 8, 1]},
    {"h0_basis": [2_048, 256, 128, 64, 32], "h1_basis": [1_024, 2]},
    {
        "h0_basis": [131_072, 1_024],
        "h1_basis": [8_796_093_022_208, 1_099_511_627_776],
    },
    {
        "h0_basis": [8_796_093_022_208, 1_099_511_627_776],
        "h1_basis": [2_417_851_639_229_258_349_412_352],
    },
    {
        "h0_basis": [2_417_851_639_229_258_349_412_352],
        "h1_basis": [],
    },
    {"h0_basis": [], "h1_basis": []},
]

MAX_DEGREE = len(PROFILE.layers)
FLAT_ZERO_COORDINATES = (1, 5, 9, 10, 14, 15)
EXPECTED_FLATNESS_EQUATIONS = frozenset(
    {(1 << coordinate,) for coordinate in FLAT_ZERO_COORDINATES}
)
EXPECTED_COLUMN_SOURCES = (
    9_594,
    9_598,
    9_599,
    9_600,
    9_601,
    9_754,
    11_192,
    13_042,
)
EXPECTED_CONCRETE_WITNESSES = {
    0: (2, (((1, 4, 64),), ((1, 4, 128),))),
    81: (1, (((1, 4, 128), (1, 6, 1_099_511_627_776)),)),
    4: (1, (((1, 4, 64),),)),
    20: (1, (((1, 4, 64), (1, 6, 1_099_511_627_776)),)),
    68: (1, (((1, 4, 192),),)),
    69: (1, (((1, 4, 192), (1, 6, 1_099_511_627_776)),)),
}


def _equations(
    templates,
    chart,
    budget,
) -> frozenset[tuple[int, ...]]:
    return frozenset(
        filtered_family._polynomial_key(polynomial)
        for template in templates
        for polynomial in filtered_family._reduce_vector(
            filtered_family._affine_vector(template, budget),
            chart,
            budget,
        ).values()
        if polynomial
    )


def _evaluate_polynomial(
    polynomial: tuple[int, ...],
    assignment: int,
) -> int:
    return sum(
        (assignment & monomial) == monomial
        for monomial in polynomial
    ) & 1


def _evaluate_column(column, assignment: int) -> int:
    return sum(
        _evaluate_polynomial(polynomial, assignment) << coordinate
        for coordinate, polynomial in column
    )


def _reduce(value: int, basis: tuple[int, ...]) -> int:
    for row in basis:
        if value >> (row.bit_length() - 1) & 1:
            value ^= row
    return value


def _flat_assignment(free_assignment: int) -> int:
    free_coordinates = tuple(
        coordinate
        for coordinate in range(22)
        if coordinate not in FLAT_ZERO_COORDINATES
    )
    return sum(
        1 << coordinate
        for index, coordinate in enumerate(free_coordinates)
        if free_assignment >> index & 1
    )


def _concrete_checks(minimal, slots) -> list[dict[str, object]]:
    encoder = gf2_prepare_multi_filtered_relation_encoder(minimal, slots)
    checks = []
    for tail, (expected_rank, expected_witnesses) in (
        EXPECTED_CONCRETE_WITNESSES.items()
    ):
        certificate = gf2_component_relation_socle_recurrence_certificate(
            encoder.relations_at(tail),
            PROFILE.arrows,
            loewy_length=MAX_DEGREE + 1,
            search_phase="complete",
        )
        blocks = [
            block
            for block in certificate.blocks
            if (
                block.module_side == "right"
                and block.relation_start == 1
                and block.relation_end == 1
            )
        ]
        if len(blocks) != 1:
            raise RuntimeError(
                f"tail {tail} lost its unique right self-endpoint block"
            )
        block = blocks[0]
        if (
            block.recurrence_rank != expected_rank
            or block.witness_components != expected_witnesses
        ):
            raise RuntimeError(
                f"tail {tail} changed its exact relation-socle witness"
            )
        checks.append(
            {
                "tail": tail,
                "block": block.to_dict(),
            }
        )
    return checks


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    arguments = parser.parse_args()

    signature = deserialize_bipartite_signature(SERIALIZED_SIGNATURE)
    minimal = gf2_minimal_bipartite_relation_layers(
        signature,
        PROFILE.arrows,
    )
    slots = gf2_same_parity_tail_slots(
        signature,
        minimal,
        PROFILE.arrows,
    )
    if len(slots) != 22:
        raise RuntimeError("the P1214 orbit-29 tail dimension changed")

    ideal_templates = filtered_ideal_row_templates(
        PROFILE.arrows,
        minimal,
        slots,
        MAX_DEGREE,
    )
    radical_templates = filtered_radical_multiple_row_templates(
        PROFILE.arrows,
        minimal,
        slots,
        MAX_DEGREE + 1,
    )
    budget = filtered_family._PolynomialBudget()
    ideal_chart = filtered_family._build_unit_pivot_chart(
        ideal_templates,
        expected_ideal_rank=1_577,
        budget=budget,
    )
    if ideal_chart is None:
        raise RuntimeError("the exact ideal chart was not constructed")
    flatness_equations = _equations(
        ideal_templates,
        ideal_chart,
        budget,
    )
    if (
        len(ideal_templates) != 3_669
        or len(ideal_chart) != 1_577
        or flatness_equations != EXPECTED_FLATNESS_EQUATIONS
    ):
        raise RuntimeError("the exact ideal chart or flat locus changed")

    radical_chart = filtered_family._build_unit_pivot_chart(
        radical_templates,
        expected_ideal_rank=None,
        budget=budget,
    )
    if radical_chart is None:
        raise RuntimeError("the exact RI+IR chart was not constructed")
    radical_equations = _equations(
        radical_templates,
        radical_chart,
        budget,
    )
    if (
        len(radical_templates) != 13_162
        or len(radical_chart) != 4_638
        or radical_equations != EXPECTED_FLATNESS_EQUATIONS
    ):
        raise RuntimeError("flatness no longer transfers the full RI+IR chart")

    common = gf2_filtered_family_common_relation_socle_certificate(
        PROFILE.arrows,
        minimal,
        slots,
        max_degree=MAX_DEGREE,
        expected_quotient_dimension=PROFILE.dimension,
        ideal_row_templates=ideal_templates,
    )
    if common is not None:
        raise RuntimeError("orbit 29 unexpectedly closed by one common relation")
    certificate = gf2_filtered_family_relation_socle_certificate(
        PROFILE.arrows,
        minimal,
        slots,
        max_degree=MAX_DEGREE,
        expected_quotient_dimension=PROFILE.dimension,
        ideal_row_templates=ideal_templates,
    )
    if certificate is None or not certificate.closes_prescribed_profile:
        raise RuntimeError("the adjusted family certificate was not recovered")
    row = certificate.to_dict()
    expected_entries = {
        "method": "boolean-unit-pivot-W-adjusted-relation-incidence-v1",
        "tail_coordinate_count": 22,
        "raw_tail_assignment_count": 1 << 22,
        "ideal_row_template_count": 3_669,
        "homogeneous_ideal_rank": 1_577,
        "flatness_equation_count": 6,
        "residual_flatness_equation_count": 0,
        "radical_multiple_row_template_count": 13_162,
        "endpoint_radical_multiple_row_template_count": 1_280,
        "endpoint_radical_coefficient_vector_count": 765,
        "block_relation_indices": [6, 7, 8, 9, 10],
        "module_side": "right",
        "relation_start": 1,
        "relation_end": 1,
        "channel_count": 4,
        "channel_quotient_coordinate_count": 11,
        "nonzero_radical_channel_column_count": 8,
        "distinct_radical_channel_column_count": 8,
        "distinct_radical_channel_column_sources": list(
            EXPECTED_COLUMN_SOURCES
        ),
        "tested_candidate_count": 3,
        "solver_result": "unsat",
    }
    if any(row.get(key) != value for key, value in expected_entries.items()):
        raise RuntimeError("the adjusted family certificate invariants changed")
    if [
        (
            candidate.coefficient_vector,
            candidate.relation_indices,
        )
        for candidate in certificate.tested_candidates
    ] != [
        (4, (8,)),
        (8, (9,)),
        (12, (8, 9)),
    ]:
        raise RuntimeError("the adjusted source cover changed")

    offset, block_dimension = filtered_family._block_offsets(
        PROFILE.arrows,
        MAX_DEGREE + 1,
    )[0][(4, 1)]
    mask = (1 << block_dimension) - 1
    coefficient_vectors = tuple(
        projection
        for base, effects in radical_templates
        for value in (base, *(effect for _slot, effect in effects))
        if (projection := (value >> offset) & mask)
    )
    coefficient_basis = gf2_canonical_basis(coefficient_vectors)
    if (
        block_dimension != 64
        or len(coefficient_vectors) != 80
        or len(coefficient_basis) != 59
        or len(gf2_canonical_basis((*coefficient_basis, 128))) != 60
        or len(gf2_canonical_basis((*coefficient_basis, 64))) != 60
        or len(
            gf2_canonical_basis((*coefficient_basis, 128, 64))
        )
        != 61
    ):
        raise RuntimeError("the independent source-minimality ranks changed")

    candidate_by_mask = {
        candidate.coefficient_vector: candidate
        for candidate in certificate.tested_candidates
    }
    witness_counts: Counter[int] = Counter()
    relation_socle_rank_counts: Counter[int] = Counter()
    for free_assignment in range(1 << 16):
        assignment = _flat_assignment(free_assignment)
        radical_basis = gf2_canonical_basis(
            _evaluate_column(column, assignment)
            for column in certificate.distinct_radical_channel_columns
        )
        candidate_values = {
            coefficient_vector: _evaluate_column(
                candidate.channel_column,
                assignment,
            )
            for coefficient_vector, candidate in candidate_by_mask.items()
        }
        if candidate_values[12] != (
            candidate_values[4] ^ candidate_values[8]
        ):
            raise RuntimeError("the r+s symbolic channel column changed")
        for candidate in certificate.tested_candidates:
            if not _reduce(
                candidate_values[candidate.coefficient_vector],
                radical_basis,
            ):
                witness_counts[candidate.coefficient_vector] += 1
                break
        else:
            raise RuntimeError(
                f"flat tail {assignment} has no adjusted relation witness"
            )

        image_rank = len(
            gf2_canonical_basis(
                (
                    *radical_basis,
                    candidate_values[4],
                    candidate_values[8],
                )
            )
        ) - len(radical_basis)
        relation_socle_rank = 2 - image_rank
        if relation_socle_rank not in (1, 2):
            raise RuntimeError("the adjusted self-block lost positive rank")
        relation_socle_rank_counts[relation_socle_rank] += 1

    if witness_counts != {4: 32_768, 8: 16_384, 12: 16_384}:
        raise RuntimeError("the exhaustive adjusted-witness census changed")
    if relation_socle_rank_counts != {1: 49_152, 2: 16_384}:
        raise RuntimeError("the exhaustive relation-socle ranks changed")

    concrete_checks = _concrete_checks(minimal, slots)
    output = {
        "schema": "p1214-adjusted-relation-family-v1",
        "date": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "profile": PROFILE.to_dict(),
        "homogeneous_orbit": 29,
        "field": "GF(2)",
        "module_side": "right",
        "path_multiplication": "left-to-right",
        "tail_coordinate_count": len(slots),
        "raw_tail_assignment_count": 1 << len(slots),
        "flatness_equations": [
            list(equation) for equation in sorted(flatness_equations)
        ],
        "terminal_flat_tail_count": 1 << 16,
        "ideal_row_template_count": len(ideal_templates),
        "homogeneous_ideal_rank": len(ideal_chart),
        "radical_multiple_row_template_count": len(radical_templates),
        "homogeneous_radical_multiple_rank": len(radical_chart),
        "degree_four_source_block": {
            "dimension": block_dimension,
            "RI_plus_IR_coefficient_vector_count": len(
                coefficient_vectors
            ),
            "RI_plus_IR_coefficient_span_rank": len(coefficient_basis),
            "rank_with_r": 60,
            "rank_with_s": 60,
            "rank_with_r_and_s": 61,
            "r": [1, 4, 128],
            "s": [1, 4, 64],
        },
        "first_witness_coefficient_distribution": {
            str(key): value for key, value in sorted(witness_counts.items())
        },
        "relation_socle_rank_distribution": {
            str(key): value
            for key, value in sorted(relation_socle_rank_counts.items())
        },
        "bad_flat_tail_count": 0,
        "specialized_full_relation_socle_checks": concrete_checks,
        "certificate": row,
        "python": platform.python_version(),
        "z3": z3.get_version_string(),
    }
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        "P1214 orbit 29: "
        f"{output['terminal_flat_tail_count']} flat tails, "
        "0 misses; relation-socle ranks "
        f"{dict(sorted(relation_socle_rank_counts.items()))}"
    )
    print(f"wrote {arguments.output}")


if __name__ == "__main__":
    main()
