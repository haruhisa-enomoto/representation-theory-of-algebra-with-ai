#!/usr/bin/env python3
"""Classify every exact P96 tail and form truncated-ideal classes."""

from __future__ import annotations

import argparse
import collections
import concurrent.futures
import json
import platform
import shlex
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import d25_filtered_cover as cover  # noqa: E402


P96 = cover.D25FilteredProfile(
    label="D25-S15-(3,2)-P96",
    arrows=(3, 2),
    arrow_names=(("x0", "x1", "x2"), ("y0", "y1")),
    layers=((3, 2), (2, 5), (5, 1), (1, 1), (1, 1), (1, 0)),
    radical_zero_degree=7,
    lift_degrees=(3, 5),
    raw_flags=19_047,
    homogeneous_orbits=62,
    stabilizer_order=1,
    tail_bits=0,
    raw_tails=0,
    schema="rank-two-dimension25-p96-gf2-structural-v1",
    candidate_schema="rank-two-dimension25-p96-gf2-candidate-v1",
    scope="the selected P96 homogeneous orbits and every exact flat tail",
)


def parse_orbits(text: str | None, count: int) -> tuple[int, ...]:
    if text is None:
        return tuple(range(1, count + 1))
    selected = set()
    for component in text.split(","):
        if "-" in component:
            start, end = map(int, component.split("-", 1))
            if start > end:
                raise ValueError("descending orbit range")
            selected.update(range(start, end + 1))
        else:
            selected.add(int(component))
    if not selected or min(selected) < 1 or max(selected) > count:
        raise ValueError(f"orbits must lie between 1 and {count}")
    return tuple(sorted(selected))


def freeze_minimal(rows):
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in rows
    )


def census_orbit(cost_orbit, staged_orbit):
    cover._activate_profile(P96)
    started = time.perf_counter()
    orbit_index = int(cost_orbit["homogeneous_orbit"])
    if orbit_index != int(staged_orbit["homogeneous_orbit"]):
        raise RuntimeError("cost and staged orbit indices differ")
    minimal = freeze_minimal(cost_orbit["minimal_relation_layers"])
    slots = tuple(
        cover.MultiTailSlot(**row)
        for row in cost_orbit["full_multi_jump"]["tail_slots"]
    )
    tails = tuple(map(int, staged_orbit["terminal_flat_tails"]))
    ideal_to_tails = collections.defaultdict(list)
    categories = collections.Counter()
    structural_rows = []
    for tail in tails:
        relations = cover.filtered_relation_components(
            minimal,
            slots,
            tail,
        )
        ideal = cover.truncated_ideal_signature(relations)
        dimension = cover.truncated_quotient_dimension(ideal)
        if dimension != 25:
            raise RuntimeError(
                f"orbit {orbit_index} tail {tail} has dimension {dimension}"
            )
        ideal_to_tails[ideal].append(tail)
        category, witness = cover.classify(minimal, slots, tail)
        categories[category] += 1
        structural_rows.append(
            {
                "tail": tail,
                "category": category,
                "witness": witness,
            }
        )
    equality_classes = tuple(
        tuple(sorted(values))
        for _ideal, values in sorted(ideal_to_tails.items())
    )
    structurally_closed = {
        int(row["tail"])
        for row in structural_rows
        if row["category"] != "qpa_residual"
    }
    residual = set(tails) - structurally_closed
    equality_saturation_closed = sum(
        len(values)
        for values in equality_classes
        if any(tail in structurally_closed for tail in values)
    )
    return {
        "homogeneous_orbit": orbit_index,
        "raw_flag_weight": cost_orbit["raw_flag_weight"],
        "homogeneous_stabilizer_order": cost_orbit[
            "homogeneous_stabilizer_order"
        ],
        "terminal_flat_tail_count": len(tails),
        "equal_ideal_class_count": len(equality_classes),
        "equality_classes": [list(row) for row in equality_classes],
        "exclusive_structural_categories": dict(sorted(categories.items())),
        "structurally_closed_raw_tails": len(structurally_closed),
        "qpa_residual_raw_tails": len(residual),
        "closed_after_ideal_equality_saturation": (
            equality_saturation_closed
        ),
        "residual_tails": sorted(residual),
        "structural_rows": structural_rows,
        "seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cost", required=True, type=Path)
    parser.add_argument("--staged", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--orbits")
    parser.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()
    started = time.perf_counter()
    cover._activate_profile(P96)

    cost = json.loads(args.cost.read_text())
    cost_profile = next(
        row for row in cost["profiles"] if row["label"] == P96.label
    )
    staged = json.loads(args.staged.read_text())
    staged_by_orbit = {
        int(row["homogeneous_orbit"]): row for row in staged["orbits"]
    }
    selected = parse_orbits(args.orbits, len(cost_profile["orbits"]))
    if args.workers < 1:
        raise ValueError("workers must be positive")
    payloads = tuple(
        (
            cost_profile["orbits"][orbit_index - 1],
            staged_by_orbit[orbit_index],
        )
        for orbit_index in selected
    )
    rows = []
    with concurrent.futures.ProcessPoolExecutor(
        max_workers=min(args.workers, len(payloads))
    ) as executor:
        futures = {
            executor.submit(census_orbit, *payload): int(
                payload[0]["homogeneous_orbit"]
            )
            for payload in payloads
        }
        for future in concurrent.futures.as_completed(futures):
            row = future.result()
            rows.append(row)
            print(
                json.dumps(
                    {
                        "orbit": row["homogeneous_orbit"],
                        "flat_tails": row["terminal_flat_tail_count"],
                        "ideal_classes": row["equal_ideal_class_count"],
                        "categories": row[
                            "exclusive_structural_categories"
                        ],
                        "residual": row["qpa_residual_raw_tails"],
                        "seconds": row["seconds"],
                    }
                ),
                flush=True,
            )
    rows.sort(key=lambda row: int(row["homogeneous_orbit"]))

    categories = collections.Counter()
    for row in rows:
        categories.update(row["exclusive_structural_categories"])
    output = {
        "schema": "rank-two-dimension25-p96-gf2-structural-v1",
        "status": "verified-computationally",
        "complete": len(selected) == len(cost_profile["orbits"]),
        "scope": {
            "label": P96.label,
            "field": "GF(2)",
            "selected_homogeneous_orbits": list(selected),
            "complete_profile_orbit_count": len(cost_profile["orbits"]),
        },
        "sources": {
            "cost": str(args.cost),
            "staged": str(args.staged),
        },
        "counts": {
            "homogeneous_orbits": len(rows),
            "terminal_flat_raw_tails": sum(
                row["terminal_flat_tail_count"] for row in rows
            ),
            "equal_ideal_classes": sum(
                row["equal_ideal_class_count"] for row in rows
            ),
            "exclusive_structural_categories": dict(
                sorted(categories.items())
            ),
            "qpa_residual_raw_tails": sum(
                row["qpa_residual_raw_tails"] for row in rows
            ),
        },
        "orbits": rows,
        "software": {
            "python": platform.python_version(),
        },
        "workers": min(args.workers, len(payloads)),
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
