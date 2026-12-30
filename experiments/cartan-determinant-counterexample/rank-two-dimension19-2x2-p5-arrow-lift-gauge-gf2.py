#!/usr/bin/env python3
"""Exact filtered-arrow gauge on direct-(2,2) profile-P5 tails over GF(2)."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HOMOGENEOUS_DATA = (
    ROOT
    / "data"
    / "cartan-determinant-counterexample"
    / "rank-two-dimension19-2x2-p5-homogeneous-gf2.json"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_canonical_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
    gf2_span,
)


ARROWS = (2, 2)


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def substitute_arrow(
    relation: int,
    *,
    relation_start: int,
    relation_degree: int,
    arrow_start: int,
    arrow_index: int,
    lift: int,
    lift_degree: int,
) -> int:
    """Return the first-order change after one arrow is lifted."""

    old_words = bipartite_words(ARROWS, relation_start, relation_degree)
    lift_words = bipartite_words(ARROWS, arrow_start, lift_degree)
    target_degree = relation_degree + lift_degree - 1
    target_words = bipartite_words(ARROWS, relation_start, target_degree)
    target_index = {word: index for index, word in enumerate(target_words)}
    answer = 0
    for relation_word_index, word in enumerate(old_words):
        if not relation >> relation_word_index & 1:
            continue
        vertex = relation_start
        for position, local_arrow in enumerate(word):
            if vertex == arrow_start and local_arrow == arrow_index:
                for lift_word_index, lift_word in enumerate(lift_words):
                    if lift >> lift_word_index & 1:
                        changed = (
                            word[:position] + lift_word + word[position + 1 :]
                        )
                        answer ^= 1 << target_index[changed]
            vertex = 1 - vertex
    return answer


def deserialize_signature(serialized):
    return tuple(
        (
            tuple(layer["h0_basis"]),
            tuple(layer["h1_basis"]),
        )
        for layer in serialized
    )


def tail_slots(signature, minimal):
    slots = []
    for degree in range(2, len(signature) + 1):
        for start in (0, 1):
            for relation_index, relation in enumerate(minimal[degree - 1][start]):
                for target_degree in range(degree + 2, len(signature) + 1, 2):
                    dual = signature[target_degree - 1][start]
                    primal = gf2_primal_representatives_dual_to(
                        dual,
                        len(bipartite_words(ARROWS, start, target_degree)),
                    )
                    assert all(
                        dot(covector, representative) == (i == j)
                        for i, covector in enumerate(dual)
                        for j, representative in enumerate(primal)
                    )
                    for target_index, representative in enumerate(primal):
                        slots.append(
                            {
                                "degree": degree,
                                "start": start,
                                "relation_index": relation_index,
                                "relation": relation,
                                "target_degree": target_degree,
                                "target_index": target_index,
                                "target_representative": representative,
                            }
                        )
    return slots


def gauge_for_signature(serialized):
    signature = (*deserialize_signature(serialized), ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = tail_slots(signature, minimal)
    columns = []
    parameters = []
    for lift_degree in range(3, len(signature) + 1, 2):
        for arrow_start in (0, 1):
            quotient_lifts = gf2_primal_representatives_dual_to(
                signature[lift_degree - 1][arrow_start],
                len(bipartite_words(ARROWS, arrow_start, lift_degree)),
            )
            for arrow_index in range(ARROWS[arrow_start]):
                for lift_index, lift in enumerate(quotient_lifts):
                    column = 0
                    for slot_index, slot in enumerate(slots):
                        if (
                            slot["target_degree"]
                            != slot["degree"] + lift_degree - 1
                        ):
                            continue
                        variation = substitute_arrow(
                            slot["relation"],
                            relation_start=slot["start"],
                            relation_degree=slot["degree"],
                            arrow_start=arrow_start,
                            arrow_index=arrow_index,
                            lift=lift,
                            lift_degree=lift_degree,
                        )
                        dual = signature[slot["target_degree"] - 1][slot["start"]]
                        if dot(dual[slot["target_index"]], variation):
                            column |= 1 << slot_index
                    columns.append(column)
                    parameters.append(
                        {
                            "lift_degree": lift_degree,
                            "arrow_start": arrow_start,
                            "arrow_index": arrow_index,
                            "lift_index": lift_index,
                            "lift_representative": lift,
                            "tail_delta": column,
                        }
                    )

    gauge_basis = gf2_canonical_basis(columns)
    translations = gf2_span(gauge_basis)
    canonical_tail_bits = sorted(
        {
            min(tail_bits ^ translation for translation in translations)
            for tail_bits in range(1 << len(slots))
        }
    )
    return {
        "tail_coordinate_count": len(slots),
        "tail_slots": slots,
        "arrow_lift_parameter_count": len(parameters),
        "arrow_lift_parameters": parameters,
        "gauge_basis": list(gauge_basis),
        "gauge_rank": len(gauge_basis),
        "tail_orbit_count_under_gauge": len(canonical_tail_bits),
        "canonical_tail_bits": canonical_tail_bits,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", choices=("P5",), default="P5")
    parser.add_argument("--orbit", type=int)
    args = parser.parse_args()
    started = time.monotonic()
    homogeneous = json.loads(
        HOMOGENEOUS_DATA.read_text(encoding="utf-8")
    )
    rows = []
    for profile in homogeneous["profiles"]:
        label = profile["profile"]
        if args.profile is not None and label != args.profile:
            continue
        for orbit_index, serialized in enumerate(
            profile["orbit_representatives"],
            start=1,
        ):
            if args.orbit is not None and orbit_index != args.orbit:
                continue
            rows.append(
                {
                    "profile": label,
                    "graded_orbit_index": orbit_index,
                    **gauge_for_signature(serialized),
                }
            )
    print(
        json.dumps(
            {
                "run": {
                    "date": datetime.now().astimezone().isoformat(),
                    "command": (
                        "uv run python experiments/"
                        "cartan-determinant-counterexample/"
                        "rank-two-dimension19-2x2-p5-arrow-lift-gauge-gf2.py "
                        "> data/cartan-determinant-counterexample/"
                        "rank-two-dimension19-2x2-p5-arrow-lift-gauge-gf2.json"
                    ),
                    "python": platform.python_version(),
                    "homogeneous_input": str(HOMOGENEOUS_DATA.relative_to(ROOT)),
                },
                "field": "GF(2)",
                "direct_arrows": list(ARROWS),
                "profile_filter": args.profile,
                "graded_orbit_filter": args.orbit,
                "rows": rows,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
