#!/usr/bin/env python3
"""Untruncated QPA gate for a range of D24 P41 homogeneous orbits."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import shlex
import sys
import time
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_bipartite_tail_slots,
    gf2_filtered_bipartite_qpa_quotient,
    gf2_minimal_bipartite_relation_layers,
)


ARROWS = (2, 2)
TARGET_CARTAN = ((5, 6), (6, 7))


def deserialize_signature(serialized):
    return tuple(
        (
            tuple(int(value) for value in layer["h0_basis"]),
            tuple(int(value) for value in layer["h1_basis"]),
        )
        for layer in serialized
    )


def structure_row(key, count):
    dimension, admissible, loewy_length, cartan = key
    return {
        "dimension": dimension,
        "admissible": admissible,
        "loewy_length": loewy_length,
        "repository_cartan": (
            None if cartan is None else [list(row) for row in cartan]
        ),
        "count": count,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--direct", required=True, type=Path)
    parser.add_argument("--orbit-start", required=True, type=int)
    parser.add_argument("--orbit-stop", required=True, type=int)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started = time.perf_counter()
    direct = json.loads(args.direct.read_text())
    orbit_rows = direct["orbit_rows"]
    if not 1 <= args.orbit_start <= args.orbit_stop <= len(orbit_rows):
        raise ValueError("invalid inclusive homogeneous-orbit range")

    total_structures = collections.Counter()
    rows = []
    for orbit_index in range(args.orbit_start, args.orbit_stop + 1):
        orbit_started = time.perf_counter()
        source = orbit_rows[orbit_index - 1]
        signature = (
            *deserialize_signature(source["signature"]),
            ((), ()),
        )
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = gf2_bipartite_tail_slots(
            signature,
            minimal,
            ARROWS,
            relation_degrees=(2, 3),
        )
        tails = [
            int(row["canonical_tail"]) for row in source["flat_rows"]
        ]
        if len(tails) != int(source["cover_cosets"]):
            raise RuntimeError("the P41 direct cover is not flat")

        structures = collections.Counter()
        for tail in tails:
            quotient = gf2_filtered_bipartite_qpa_quotient(
                minimal,
                slots,
                tail,
                ARROWS,
                names_by_start=(("a", "b"), ("c", "d")),
            )
            dimension_value = quotient.dimension()
            dimension = (
                None if dimension_value is None else int(dimension_value)
            )
            admissible = bool(quotient.is_admissible)
            loewy_length = (
                int(quotient.loewy_length) if admissible else None
            )
            raw_cartan = (
                qpa.QuiverAlgebra.from_quotient_algebra(
                    quotient
                ).cartan_matrix()
                if admissible
                else None
            )
            cartan = (
                tuple(
                    tuple(int(raw_cartan[column][row]) for column in range(2))
                    for row in range(2)
                )
                if raw_cartan is not None
                else None
            )
            key = (dimension, admissible, loewy_length, cartan)
            structures[key] += 1
            total_structures[key] += 1

        rows.append(
            {
                "homogeneous_orbit": orbit_index,
                "checked_tail_classes": len(tails),
                "direct_category_counts": source["category_counts"],
                "structure_distribution": [
                    structure_row(key, count)
                    for key, count in sorted(
                        structures.items(),
                        key=lambda item: str(item[0]),
                    )
                ],
                "runtime_seconds": time.perf_counter() - orbit_started,
            }
        )
        print(
            f"orbit {orbit_index}: {len(tails)} QPA quotients",
            file=sys.stderr,
            flush=True,
        )

    output = {
        "schema": "rank-two-dimension24-p41-gf2-qpa-shard-v1",
        "status": "verified-computationally",
        "scope": "inclusive range of complete D24 P41 filtered-tail classes",
        "source": str(args.direct),
        "orbit_range": {
            "start": args.orbit_start,
            "stop": args.orbit_stop,
            "full_orbit_count": len(orbit_rows),
        },
        "engine": {
            "python": platform.python_version(),
            "boundary": "Python qpa bindings",
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "field": "GF(2)",
            "path_multiplication": "left-to-right",
        },
        "counts": {
            "checked_tail_classes": sum(
                int(row["checked_tail_classes"]) for row in rows
            ),
            "structure_distribution": [
                structure_row(key, count)
                for key, count in sorted(
                    total_structures.items(),
                    key=lambda item: str(item[0]),
                )
            ],
        },
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
