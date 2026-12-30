#!/usr/bin/env python3
"""Verify the uniform fixed-dual closure of P1214 homogeneous orbit 9."""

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
    gf2_filtered_family_common_relation_socle_certificate,
    gf2_minimal_bipartite_relation_layers,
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
    {"h0_basis": [1024, 256, 128, 64, 32], "h1_basis": [1024, 2]},
    {
        "h0_basis": [131_072, 1_024],
        "h1_basis": [4_398_046_511_104, 32],
    },
    {
        "h0_basis": [
            590_295_810_358_705_651_712,
            4_398_046_511_104,
        ],
        "h1_basis": [1_024],
    },
    {
        "h0_basis": [
            348_449_143_727_040_986_586_495_598_010_130_648_530_944,
        ],
        "h1_basis": [],
    },
    {"h0_basis": [], "h1_basis": []},
]
EXPECTED_FLATNESS_EQUATIONS = frozenset(
    {
        (1 << 1,),
        (1 << 2,),
        (1 << 3, 1 << 22),
        (1 << 6,),
        (1 << 9,),
        (1 << 10,),
        (1 << 13,),
        (1 << 14,),
    }
)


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
        raise RuntimeError("the P1214 orbit-9 tail dimension changed")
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
    flatness_rank = len(
        gf2_canonical_basis(
            sum(equation) for equation in flatness_equations
        )
    )
    if flatness_rank != 8:
        raise RuntimeError("the flatness equations lost independence")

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
    if radical_equations != EXPECTED_FLATNESS_EQUATIONS | {(1 << 23,)}:
        raise RuntimeError("the radical-multiple rank equations changed")

    certificate = gf2_filtered_family_common_relation_socle_certificate(
        PROFILE.arrows,
        minimal,
        slots,
        max_degree=len(PROFILE.layers),
        expected_quotient_dimension=PROFILE.dimension,
        ideal_row_templates=ideal_templates,
    )
    if certificate is None or not certificate.closes_prescribed_profile:
        raise RuntimeError("the fixed-dual family certificate was not recovered")
    certificate_row = certificate.to_dict()
    expected_certificate_entries = {
        "method": "boolean-unit-pivot-fixed-dual-minimal-relation-v3",
        "witness_relation_index": 10,
        "witness_relation_components": [[1, 4, 128]],
        "module_side": "right",
        "relation_start": 1,
        "relation_end": 1,
        "channel_count": 4,
        "nonzero_channel_residual_count": 0,
        "channel_implication_method": "vacuous",
        "minimality_implication_method": (
            "fixed-radical-multiple-coefficient-span-dual"
        ),
    }
    if any(
        certificate_row.get(key) != value
        for key, value in expected_certificate_entries.items()
    ):
        raise RuntimeError("the fixed-dual certificate invariants changed")
    dual = certificate_row.get("fixed_minimality_dual")
    if not isinstance(dual, dict):
        raise RuntimeError("the fixed minimality dual is missing")

    offset, block_dimension = _block_offsets(
        PROFILE.arrows,
        len(PROFILE.layers) + 1,
    )[0][(4, 1)]
    mask = (1 << block_dimension) - 1
    coefficient_vectors = tuple(
        projected
        for base, effects in radical_templates
        for vector in (base, *(effect for _slot_index, effect in effects))
        if (projected := (vector >> offset) & mask)
    )
    functional = int(dual["functional"])
    if (
        block_dimension != 64
        or len(coefficient_vectors) != 82
        or len(gf2_canonical_basis(coefficient_vectors)) != 59
        or any(
            (functional & vector).bit_count() % 2
            for vector in coefficient_vectors
        )
        or (functional & 128).bit_count() % 2 != 1
    ):
        raise RuntimeError("the recorded separating functional is invalid")

    varying_tail = 1 << 23
    ideal_ranks = {
        "zero": _rank(ideal_templates, 0),
        "x23": _rank(ideal_templates, varying_tail),
    }
    radical_ranks = {
        "zero": _rank(radical_templates, 0),
        "x23": _rank(radical_templates, varying_tail),
    }
    if ideal_ranks != {"zero": 1_577, "x23": 1_577}:
        raise RuntimeError("the rank-varying tail is not terminal-flat")
    if radical_ranks != {"zero": 4_636, "x23": 4_637}:
        raise RuntimeError("the radical-multiple rank falsifier changed")

    output = {
        "schema": "p1214-fixed-dual-family-v1",
        "date": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "profile": PROFILE.to_dict(),
        "homogeneous_orbit": 9,
        "field": "GF(2)",
        "module_side": "right",
        "path_multiplication": "left-to-right",
        "tail_coordinate_count": len(slots),
        "raw_tail_assignment_count": 1 << len(slots),
        "flatness_equations": [list(row) for row in sorted(flatness_equations)],
        "flatness_equation_rank": flatness_rank,
        "terminal_flat_tail_count": 1 << (len(slots) - flatness_rank),
        "radical_multiple_rank_equations": [
            list(row) for row in sorted(radical_equations)
        ],
        "rank_varying_flat_tail": varying_tail,
        "ideal_ranks": ideal_ranks,
        "radical_multiple_ranks": radical_ranks,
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
