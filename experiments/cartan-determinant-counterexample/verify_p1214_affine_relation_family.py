#!/usr/bin/env python3
"""Verify the uniform affine-relation closure of P1214 orbit 10."""

from __future__ import annotations

import argparse
import json
import platform
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import z3

import lib.cartan_rank_two.filtered_family as filtered_family
from lib.cartan_campaign.census import RankTwoProfile
from lib.cartan_rank_two import (
    deserialize_bipartite_signature,
    filtered_ideal_row_templates,
    filtered_radical_multiple_row_templates,
    gf2_component_relation_socle_recurrence_certificate,
    gf2_filtered_family_common_relation_socle_certificate,
    gf2_minimal_bipartite_relation_layers,
    gf2_prepare_multi_filtered_relation_encoder,
    gf2_same_parity_tail_slots,
)
from lib.cartan_rank_two.filtered_tail_rank import _block_offsets
from lib.cartan_rank_two.gf2 import gf2_canonical_basis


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
    {"h0_basis": [4, 2], "h1_basis": [128, 64, 32, 8, 4, 1]},
    {"h0_basis": [1_024, 256, 128, 64, 32], "h1_basis": [1_024, 2]},
    {
        "h0_basis": [131_072, 1_024],
        "h1_basis": [4_398_046_511_104, 1_099_511_627_776],
    },
    {
        "h0_basis": [4_398_046_511_104, 1_099_511_627_776],
        "h1_basis": [2_417_851_639_229_258_349_412_352],
    },
    {
        "h0_basis": [2_417_851_639_229_258_349_412_352],
        "h1_basis": [],
    },
    {"h0_basis": [], "h1_basis": []},
]
EXPECTED_FLATNESS_EQUATIONS = frozenset(
    {
        (1 << 1,),
        (1 << 5,),
        (1 << 9,),
        (1 << 10,),
        (1 << 14,),
        (1 << 15,),
        (1 << 23,),
    }
)
EXPECTED_AFFINE_WITNESS = {
    "leading": (0, 3, 2_048),
    "tails": (
        (22, 0, 5, 4_398_046_511_104),
        (23, 0, 5, 1_099_511_627_776),
    ),
    "module_side": "right",
}


def _evaluate(template, tail: int) -> int:
    base, effects = template
    value = base
    for slot_index, effect in effects:
        if tail >> slot_index & 1:
            value ^= effect
    return value


def _rank(templates, tail: int) -> int:
    return len(
        gf2_canonical_basis(
            _evaluate(template, tail)
            for template in templates
        )
    )


def _equations(templates, chart, budget) -> frozenset[tuple[int, ...]]:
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


def _specialized_block(relations, tail: int) -> dict[str, object]:
    certificate = gf2_component_relation_socle_recurrence_certificate(
        relations.relations_at(tail),
        PROFILE.arrows,
        loewy_length=len(PROFILE.layers) + 1,
        search_phase="complete",
    )
    matching = [
        block
        for block in certificate.blocks
        if (
            block.module_side == "right"
            and block.relation_start == 0
            and block.relation_end == 1
        )
    ]
    if len(matching) != 1 or matching[0].recurrence_rank != 1:
        raise RuntimeError("the specialized affine witness block changed")
    return {
        "tail": tail,
        "search_scope": certificate.search_scope,
        "block": matching[0].to_dict(),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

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
    if len(slots) != 24:
        raise RuntimeError("the P1214 orbit-10 tail dimension changed")
    ideal_templates = filtered_ideal_row_templates(
        PROFILE.arrows,
        minimal,
        slots,
        len(PROFILE.layers),
    )
    radical_templates = filtered_radical_multiple_row_templates(
        PROFILE.arrows,
        minimal,
        slots,
        len(PROFILE.layers) + 1,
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
    if flatness_equations != EXPECTED_FLATNESS_EQUATIONS:
        raise RuntimeError("the exact flatness equations changed")

    radical_chart = filtered_family._build_unit_pivot_chart(
        radical_templates,
        expected_ideal_rank=None,
        budget=budget,
    )
    if radical_chart is None:
        raise RuntimeError("the exact radical-multiple chart was not constructed")
    radical_equations = _equations(
        radical_templates,
        radical_chart,
        budget,
    )
    if radical_equations != EXPECTED_FLATNESS_EQUATIONS:
        raise RuntimeError("flatness no longer transfers the RI+IR chart")

    certificate = gf2_filtered_family_common_relation_socle_certificate(
        PROFILE.arrows,
        minimal,
        slots,
        max_degree=len(PROFILE.layers),
        expected_quotient_dimension=PROFILE.dimension,
        ideal_row_templates=ideal_templates,
    )
    if certificate is None or not certificate.closes_prescribed_profile:
        raise RuntimeError("the affine-relation family certificate was not recovered")
    certificate_row = certificate.to_dict()
    expected_certificate_entries = {
        "method": "boolean-unit-pivot-certified-minimal-affine-relation-v4",
        "witness_relation_index": 8,
        "witness_relation_components": [
            list(EXPECTED_AFFINE_WITNESS["leading"])
        ],
        "witness_relation_tail_components": [
            {
                "tail_coordinate": slot_index,
                "component": [start, degree, bits],
            }
            for slot_index, start, degree, bits in (
                EXPECTED_AFFINE_WITNESS["tails"]
            )
        ],
        "module_side": EXPECTED_AFFINE_WITNESS["module_side"],
        "relation_start": 0,
        "relation_end": 1,
        "channel_count": 8,
        "nonzero_channel_residual_count": 1,
        "channel_residual_polynomials": [[1 << 23]],
        "channel_implication_method": (
            "direct-flatness-equation-membership"
        ),
        "minimality_implication_method": (
            "direct-flatness-equation-membership"
        ),
    }
    if any(
        certificate_row.get(key) != value
        for key, value in expected_certificate_entries.items()
    ):
        raise RuntimeError("the affine-relation certificate invariants changed")

    leading_start, leading_degree, leading_bits = (
        EXPECTED_AFFINE_WITNESS["leading"]
    )
    offset, block_dimension = _block_offsets(
        PROFILE.arrows,
        len(PROFILE.layers) + 1,
    )[0][(leading_degree, leading_start)]
    mask = (1 << block_dimension) - 1
    coefficient_vectors = tuple(
        projected
        for base, effects in radical_templates
        for vector in (base, *(effect for _slot_index, effect in effects))
        if (projected := (vector >> offset) & mask)
    )
    leading_functional = leading_bits
    if (
        block_dimension != 32
        or len(coefficient_vectors) != 32
        or len(gf2_canonical_basis(coefficient_vectors)) != 26
        or any(
            (leading_functional & vector).bit_count() % 2
            for vector in coefficient_vectors
        )
        or (
            leading_functional & leading_bits
        ).bit_count()
        % 2
        != 1
    ):
        raise RuntimeError("the independent leading-block dual is invalid")

    relation_encoder = gf2_prepare_multi_filtered_relation_encoder(
        minimal,
        slots,
    )
    specialized_checks = [
        _specialized_block(relation_encoder, tail)
        for tail in (0, 1 << 22)
    ]
    expected_witness_components = (
        [[0, 3, 2_048]],
        [
            [0, 3, 2_048],
            [0, 5, 4_398_046_511_104],
        ],
    )
    for check, expected in zip(
        specialized_checks,
        expected_witness_components,
        strict=True,
    ):
        if check["block"]["witness_components"] != [expected]:
            raise RuntimeError("a specialized affine witness changed")

    flat_tails = (0, 1 << 22)
    ideal_ranks = {
        str(tail): _rank(ideal_templates, tail)
        for tail in flat_tails
    }
    radical_ranks = {
        str(tail): _rank(radical_templates, tail)
        for tail in flat_tails
    }
    if set(ideal_ranks.values()) != {1_577}:
        raise RuntimeError("a checked flat tail changed ideal rank")
    if set(radical_ranks.values()) != {4_637}:
        raise RuntimeError("a checked flat tail changed RI+IR rank")

    output = {
        "schema": "p1214-affine-relation-family-v1",
        "date": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "profile": PROFILE.to_dict(),
        "homogeneous_orbit": 10,
        "field": "GF(2)",
        "module_side": "right",
        "path_multiplication": "left-to-right",
        "tail_coordinate_count": len(slots),
        "raw_tail_assignment_count": 1 << len(slots),
        "flatness_equations": [
            list(row) for row in sorted(flatness_equations)
        ],
        "flatness_equation_rank": len(flatness_equations),
        "terminal_flat_tail_count": (
            1 << (len(slots) - len(flatness_equations))
        ),
        "radical_multiple_rank_equations": [
            list(row) for row in sorted(radical_equations)
        ],
        "ideal_row_template_count": len(ideal_templates),
        "homogeneous_ideal_rank": len(ideal_chart),
        "radical_multiple_row_template_count": len(radical_templates),
        "homogeneous_radical_multiple_rank": len(radical_chart),
        "leading_block_dual": {
            "degree": leading_degree,
            "start": leading_start,
            "block_dimension": block_dimension,
            "coefficient_vector_count": len(coefficient_vectors),
            "coefficient_span_rank": len(
                gf2_canonical_basis(coefficient_vectors)
            ),
            "functional": leading_functional,
        },
        "checked_flat_tail_ideal_ranks": ideal_ranks,
        "checked_flat_tail_radical_multiple_ranks": radical_ranks,
        "specialized_full_relation_socle_checks": specialized_checks,
        "certificate": certificate_row,
        "python": platform.python_version(),
        "z3": z3.get_version_string(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
