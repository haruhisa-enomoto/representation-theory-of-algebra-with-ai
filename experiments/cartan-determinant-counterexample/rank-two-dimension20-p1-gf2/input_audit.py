#!/usr/bin/env python3
"""Audit the four explicit P1 normal forms against the measured flag source."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
)


ARROWS = (2, 2)
NAMES = (("a", "b"), ("c", "d"))
EXPECTED_MINIMAL = {
    1: {
        2: ((("bd",), ("bc",), ("ad",)), (("db",), ("da",))),
        3: ((("acb",),), ()),
        8: ((("acacacac",),), ()),
    },
    2: {
        2: ((("bd",), ("bc",), ("ad",)), (("db",), ("cb",))),
        3: ((), (("dac",),)),
        8: ((("acacacac",),), ()),
    },
    3: {
        2: (
            (("bd",), ("bc",), ("ad",)),
            (("db",), ("cb", "da")),
        ),
        8: ((("acacacac",),), ()),
    },
    4: {
        2: ((("bd",), ("bc",), ("ad",)), (("da",), ("cb",))),
        8: ((("acacacac",),), ()),
    },
}


def words_of_bits(start, degree, bits):
    words = bipartite_words(ARROWS, start, degree)
    return tuple(
        "".join(
            NAMES[(start + position) % 2][arrow]
            for position, arrow in enumerate(word)
        )
        for index, word in enumerate(words)
        if bits >> index & 1
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    source = json.loads(args.source.read_text())
    profile = next(
        row
        for row in source["profiles"]
        if row["label"] == "D20-direct-(2,2)-P1"
    )
    if (
        profile["raw_homogeneous_flag_count"] != 63
        or profile["arrow_change_orbit_count"] != 4
    ):
        raise RuntimeError("the measured P1 homogeneous frontier changed")
    rows = []
    for orbit, serialized in enumerate(
        profile["orbit_representatives"], start=1
    ):
        signature = tuple(
            (
                tuple(layer["h0_basis"]),
                tuple(layer["h1_basis"]),
            )
            for layer in serialized
        )
        minimal = gf2_minimal_bipartite_relation_layers(
            signature, ARROWS
        )
        minimal_words = {}
        for degree, layer in enumerate(minimal, start=1):
            decoded = tuple(
                tuple(
                    words_of_bits(start, degree, relation)
                    for relation in layer[start]
                )
                for start in (0, 1)
            )
            if any(decoded):
                minimal_words[degree] = decoded
        if minimal_words != EXPECTED_MINIMAL[orbit]:
            raise RuntimeError(
                f"orbit {orbit}: explicit normal form changed: "
                f"{minimal_words}"
            )
        tail_slots = []
        for degree in range(2, len(signature) + 1):
            for start in (0, 1):
                for target_degree in range(
                    degree + 2, len(signature) + 1, 2
                ):
                    primal = gf2_primal_representatives_dual_to(
                        signature[target_degree - 1][start],
                        len(
                            bipartite_words(
                                ARROWS, start, target_degree
                            )
                        ),
                    )
                    for relation_index, relation in enumerate(
                        minimal[degree - 1][start]
                    ):
                        for target_index, representative in enumerate(
                            primal
                        ):
                            tail_slots.append(
                                {
                                    "relation_degree": degree,
                                    "start": start,
                                    "relation_index": relation_index,
                                    "leading_terms": list(
                                        words_of_bits(
                                            start, degree, relation
                                        )
                                    ),
                                    "target_degree": target_degree,
                                    "target_index": target_index,
                                    "target_terms": list(
                                        words_of_bits(
                                            start,
                                            target_degree,
                                            representative,
                                        )
                                    ),
                                }
                            )
        expected_slots = 14 if orbit in (1, 2) else 12
        if len(tail_slots) != expected_slots:
            raise RuntimeError(
                f"orbit {orbit}: expected {expected_slots} tail slots, "
                f"found {len(tail_slots)}"
            )
        rows.append(
            {
                "orbit": orbit,
                "signature": serialized,
                "minimal_relation_terms": {
                    str(degree): [
                        [list(relation) for relation in side]
                        for side in decoded
                    ]
                    for degree, decoded in minimal_words.items()
                },
                "tail_slot_count": len(tail_slots),
                "tail_slots": tail_slots,
            }
        )
    output = {
        "schema": "rank2-d20-p1-gf2-input-audit-v1",
        "status": "verified-computationally",
        "scope": (
            "the exact 63 raw homogeneous P1 flags and their four "
            "GL(2,2)^2 arrow-space orbits from the measured D20 source"
        ),
        "counts": {
            "raw_homogeneous_flags": 63,
            "homogeneous_arrow_space_orbits": 4,
            "tail_slot_counts": {
                str(row["orbit"]): row["tail_slot_count"]
                for row in rows
            },
        },
        "rows": rows,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
