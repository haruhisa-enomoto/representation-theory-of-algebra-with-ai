#!/usr/bin/env python3
"""Verify the flat P9666 tail that refutes the old minimal-lift shortcut."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.filtered_tail_rank import (  # noqa: E402
    FilteredTailSlot,
    _block_offsets,
    _embed,
    filtered_ideal_row_templates,
    filtered_radical_multiple_row_templates,
)
from lib.cartan_rank_two.gf2 import (  # noqa: E402
    gf2_canonical_basis,
)


ARROWS = (2, 4)
MAX_DEGREE = 8
TAIL = 422_212_550_154_257
EXPECTED_QUOTIENT_DIMENSION = 36

MINIMAL_RELATION_LAYERS = (
    ((), ()),
    ((128, 64, 32, 8, 1), (128, 16, 4, 2)),
    ((), (67_108_864, 33_554_432, 1_048_576, 4)),
    ((), ()),
    ((), ()),
    ((), ()),
    (
        (),
        (
            6359114106063703798370219984742410466332205126109989319225557147754704702203399726411277962562135973685197744935448875852478791860694279747355800678568677946181447581781401213133886609947027230004277244697462656003657100713230572978176,
        ),
    ),
    (
        (
            5120834017984591518147028606005386392991070803233539296225079797126347381640561714282620018633786528684625023495254338414266418034876748837569635527008462887513799703364491256252208677097644781218029521545625387720450034199300257983090290650191518075514440227307582827991892955933645635564359934476985058395497772801264225688705417270604479898255105628816161764712152286804906915652283101897505006786990112535065979412882966109410722156057838063961993103028819293481078313367826492291911499907219457764211473530756735049840415233164976184864760203928986194694093688479274544786530457604655777313274555786861719645260099496565700321073395329400832,
        ),
        (),
    ),
    ((), ()),
)

# Within each group, relations vary first and target representatives second.
SLOT_GROUPS = (
    (2, 0, (128, 64, 32, 8, 1), 4, (8_589_934_592, 4_096)),
    (2, 1, (128, 16, 4, 2), 4, (16_777_216, 8)),
    (
        2,
        0,
        (128, 64, 32, 8, 1),
        6,
        (
            474284397516047136454946754595585670566993857190463750305618264096412179005177856,
            158456325028528675187087900672,
        ),
    ),
    (
        2,
        1,
        (128, 16, 4, 2),
        6,
        (
            50216813883093446110686315385661331328818843555712276103168,
            16_777_216,
        ),
    ),
    (
        2,
        1,
        (128, 16, 4, 2),
        8,
        (
            50216813883093446110686315385661331328818843555712276103168,
        ),
    ),
    (
        3,
        1,
        (67_108_864, 33_554_432, 1_048_576, 4),
        5,
        (158456325028528675187087900672, 4_096),
    ),
    (
        3,
        1,
        (67_108_864, 33_554_432, 1_048_576, 4),
        7,
        (158456325028528675187087900672,),
    ),
)


def _slots() -> tuple[FilteredTailSlot, ...]:
    answer = []
    for degree, start, relations, target_degree, representatives in SLOT_GROUPS:
        for relation_index, relation in enumerate(relations):
            for target_index, representative in enumerate(representatives):
                answer.append(
                    FilteredTailSlot(
                        degree=degree,
                        start=start,
                        relation_index=relation_index,
                        relation=relation,
                        target_degree=target_degree,
                        target_index=target_index,
                        target_representative=representative,
                    )
                )
    return tuple(answer)


def _evaluate(template, tail: int) -> int:
    value, effects = template
    for slot_index, effect in effects:
        if tail >> slot_index & 1:
            value ^= effect
    return value


def _remainder(value: int, basis: tuple[int, ...]) -> int:
    for row in basis:
        if value >> (row.bit_length() - 1) & 1:
            value ^= row
    return value


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    started = time.perf_counter()
    slots = _slots()
    if len(slots) != 52:
        raise RuntimeError("the literal P9666 slot cover changed")

    ideal_templates = filtered_ideal_row_templates(
        ARROWS,
        MINIMAL_RELATION_LAYERS,
        slots,
        MAX_DEGREE,
    )
    radical_templates = filtered_radical_multiple_row_templates(
        ARROWS,
        MINIMAL_RELATION_LAYERS,
        slots,
        MAX_DEGREE + 1,
    )
    ideal_basis = gf2_canonical_basis(
        _evaluate(template, TAIL) for template in ideal_templates
    )
    homogeneous_ideal_basis = gf2_canonical_basis(
        base for base, _effects in ideal_templates
    )
    radical_basis = gf2_canonical_basis(
        _evaluate(template, TAIL) for template in radical_templates
    )
    homogeneous_radical_basis = gf2_canonical_basis(
        base for base, _effects in radical_templates
    )

    lower_ambient = _block_offsets(ARROWS, MAX_DEGREE)[1]
    cutoff_ambient = _block_offsets(ARROWS, MAX_DEGREE + 1)[1]
    lower_mask = (1 << lower_ambient) - 1
    lower_radical_basis = gf2_canonical_basis(
        row & lower_mask for row in radical_basis
    )
    homogeneous_lower_radical_basis = gf2_canonical_basis(
        row & lower_mask for row in homogeneous_radical_basis
    )
    cutoff_path_dimension = cutoff_ambient - lower_ambient
    cutoff_intersection_dimension = (
        len(radical_basis) - len(lower_radical_basis)
    )

    expected_ideal_rank = (
        lower_ambient
        + 2
        + sum(ARROWS)
        - EXPECTED_QUOTIENT_DIMENSION
    )
    if not (
        len(ideal_templates) == 51_105
        and len(ideal_basis) == len(homogeneous_ideal_basis) == expected_ideal_rank
        and len(ideal_basis) == 12_836
        and len(lower_radical_basis) == 12_823
        and len(homogeneous_lower_radical_basis) == 12_821
        and len(radical_basis) == 37_399
        and len(homogeneous_radical_basis) == 37_397
        and cutoff_intersection_dimension
        == cutoff_path_dimension
        == 24_576
    ):
        raise RuntimeError("the exact P9666 rank certificate changed")

    apparent_relations = (
        (1, 7, MINIMAL_RELATION_LAYERS[6][1][0]),
        (0, 8, MINIMAL_RELATION_LAYERS[7][0][0]),
    )
    apparent_remainders = []
    for start, degree, relation in apparent_relations:
        embedded = _embed(
            ARROWS,
            MAX_DEGREE + 1,
            degree,
            start,
            relation,
        )
        apparent_remainders.append(_remainder(embedded, radical_basis))
    if any(apparent_remainders):
        raise RuntimeError("an apparent P9666 relation remained minimal")

    result = {
        "schema": "cartan-p9666-flat-nonminimal-tail-v1",
        "status": "verified-computationally",
        "profile": "D36-S042-(2,4)-P9666",
        "homogeneous_orbit": 1,
        "field": "GF(2)",
        "module_sides": ["right", "left"],
        "path_multiplication": "left-to-right",
        "tail": TAIL,
        "tail_coordinate_count": len(slots),
        "tail_weight": TAIL.bit_count(),
        "ideal_row_template_count": len(ideal_templates),
        "radical_multiple_row_template_count": len(radical_templates),
        "ideal_rank_through_degree_8": len(ideal_basis),
        "homogeneous_ideal_rank_through_degree_8": (
            len(homogeneous_ideal_basis)
        ),
        "radical_multiple_rank_through_degree_8": (
            len(lower_radical_basis)
        ),
        "homogeneous_radical_multiple_rank_through_degree_8": (
            len(homogeneous_lower_radical_basis)
        ),
        "radical_multiple_rank_through_degree_9": len(radical_basis),
        "homogeneous_radical_multiple_rank_through_degree_9": (
            len(homogeneous_radical_basis)
        ),
        "minimal_relation_quotient_dimension": (
            len(ideal_basis) - len(lower_radical_basis)
        ),
        "cutoff_degree_9_intersection_dimension": (
            cutoff_intersection_dimension
        ),
        "cutoff_degree_9_path_dimension": cutoff_path_dimension,
        "apparent_tail_independent_relation_remainders": (
            apparent_remainders
        ),
        "old_family_witnesses_are_minimal": False,
        "conclusion": (
            "the two relations used by the former P9666 family closure "
            "vanish in I/(RI+IR), so that closure certificate is invalid"
        ),
        "seconds": time.perf_counter() - started,
        "software": {
            "python": platform.python_version(),
            "library_boundary": "lib.cartan_rank_two Python API",
        },
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "verify-p9666-filtered-minimality-correction.py "
            "--output data/cartan-determinant-counterexample/"
            "p9666-flat-nonminimal-tail.json"
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
