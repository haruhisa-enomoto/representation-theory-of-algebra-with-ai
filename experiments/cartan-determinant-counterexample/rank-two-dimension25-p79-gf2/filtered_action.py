#!/usr/bin/env python3
"""Compute the exact filtered-arrow action on the complete P79 cover."""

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

from lib.cartan_rank_two import (  # noqa: E402
    FilteredTailSlot,
    filtered_action_components,
    filtered_annihilator_permutation,
    filtered_ideal_class_space,
)
from lib.cartan_rank_two import d25_filtered_cover as cover  # noqa: E402


P79 = cover.D25FilteredProfile(
    label="D25-S15-(3,2)-P79",
    arrows=(3, 2),
    arrow_names=(("x0", "x1", "x2"), ("y0", "y1")),
    layers=((3, 2), (2, 4), (4, 1), (1, 2), (2, 1), (1, 0)),
    radical_zero_degree=7,
    lift_degrees=(3, 5),
    raw_flags=72_513,
    homogeneous_orbits=200,
    stabilizer_order=1,
    tail_bits=0,
    raw_tails=0,
    schema="rank-two-dimension25-p79-gf2-action-shard-v3",
    candidate_schema="rank-two-dimension25-p79-gf2-candidate-v1",
    scope="selected P79 homogeneous orbits and every exact flat tail",
)
ACTION_SHARD_SCHEMA = "rank-two-dimension25-p79-gf2-action-shard-v3"
ACTION_SUMMARY_SCHEMA = "rank-two-dimension25-p79-gf2-action-summary-v3"


def freeze_minimal(rows):
    return tuple((tuple(layer[0]), tuple(layer[1])) for layer in rows)


def direct_check(
    space,
    minimal,
    cover_slots,
    tail: int,
    images,
    target_index: int,
) -> None:
    transformed = cover.transform_relations(
        cover.filtered_relation_components(minimal, cover_slots, tail),
        images,
    )
    signature = cover.truncated_ideal_signature(transformed)
    if signature != space.ideal_signatures[target_index]:
        raise RuntimeError("dual action and direct transformed ideal differ")


def load_inputs(
    capacity_path: Path,
    staged_path: Path,
    structural_directory: Path | None,
    orbit: int,
):
    capacity = json.loads(capacity_path.read_text())
    if (
        capacity.get("schema")
        != "rank-two-dimension25-p79-gf2-capacity-v1"
        or capacity.get("complete") is not True
        or capacity["scope"]["label"] != P79.label
    ):
        raise RuntimeError("capacity source is incomplete or incompatible")
    source = next(
        row
        for row in capacity["orbits"]
        if int(row["homogeneous_orbit"]) == orbit
    )

    staged = json.loads(staged_path.read_text())
    if (
        staged.get("complete") is not True
        or staged["scope"]["label"] != P79.label
    ):
        raise RuntimeError("stagewise source is incomplete or incompatible")
    staged_row = next(
        row
        for row in staged["orbits"]
        if int(row["homogeneous_orbit"]) == orbit
    )

    if structural_directory is None:
        return source, staged_row, None, None

    structural_path = structural_directory / (
        f"structural-orbit-{orbit:03d}.json"
    )
    structural = json.loads(structural_path.read_text())
    if (
        structural.get("complete") is not True
        or structural["scope"]["label"] != P79.label
        or int(structural["scope"]["homogeneous_orbit"]) != orbit
    ):
        raise RuntimeError("structural source is incomplete or incompatible")
    return source, staged_row, structural["row"], structural_path


def census_orbit(
    capacity_path: Path,
    staged_path: Path,
    structural_directory: Path | None,
    orbit: int,
    *,
    verbose: bool = True,
) -> dict[str, object]:
    started = time.perf_counter()
    source, staged_row, structural_row, structural_path = load_inputs(
        capacity_path,
        staged_path,
        structural_directory,
        orbit,
    )

    cover._activate_profile(P79)
    nonzero_signature = cover.deserialize_signature(source["signature"])
    signature = (*nonzero_signature, ((), ()))
    minimal = freeze_minimal(source["minimal_relation_layers"])
    cover_slots = tuple(
        cover.MultiTailSlot(**row)
        for row in source["full_multi_jump"]["tail_slots"]
    )
    action_slots = tuple(
        FilteredTailSlot(**row)
        for row in source["full_multi_jump"]["tail_slots"]
    )
    tails = tuple(sorted(map(int, staged_row["terminal_flat_tails"])))
    space_started = time.perf_counter()
    space = filtered_ideal_class_space(
        P79.arrows,
        minimal,
        action_slots,
        tails,
        max_degree=P79.radical_zero_degree - 1,
        expected_quotient_dimension=25,
    )
    class_space_seconds = time.perf_counter() - space_started
    if structural_row is not None:
        expected_classes = tuple(
            tuple(map(int, row))
            for row in structural_row["equality_classes"]
        )
        if {frozenset(row) for row in space.equality_classes} != {
            frozenset(row) for row in expected_classes
        }:
            raise RuntimeError("structural and action ideal classes differ")

    cover.EXPECTED_STABILIZER_ORDER = int(
        source["homogeneous_stabilizer_order"]
    )
    generator_started = time.perf_counter()
    generators, stabilizer_order, stabilizer_generator_count = (
        cover.generator_rows(signature, nonzero_signature)
    )
    generator_construction_seconds = time.perf_counter() - generator_started

    permutations = []
    action_rows = []
    for generator_index, generator in enumerate(generators, start=1):
        action_started = time.perf_counter()
        images = generator["arrow_images"]
        permutation = filtered_annihilator_permutation(space, images)
        check_indices = tuple(
            sorted({0, space.class_count // 2, space.class_count - 1})
        )
        direct_checks = []
        for source_index in check_indices:
            tail = space.representatives[source_index]
            target_index = permutation[source_index]
            direct_check(
                space,
                minimal,
                cover_slots,
                tail,
                images,
                target_index,
            )
            direct_checks.append(
                {
                    "source_ideal_class": source_index,
                    "source_tail": tail,
                    "target_ideal_class": target_index,
                }
            )
        permutations.append(permutation)
        action_rows.append(
            {
                **{
                    key: value
                    for key, value in generator.items()
                    if key != "arrow_images"
                },
                "arrow_images": cover.serializable_images(images),
                "ideal_class_action": list(permutation),
                "direct_ideal_checks": direct_checks,
                "seconds": time.perf_counter() - action_started,
            }
        )
        if verbose:
            print(
                json.dumps(
                    {
                        "orbit": orbit,
                        "generator": generator_index,
                        "total_generators": len(generators),
                        "name": generator["name"],
                        "seconds": action_rows[-1]["seconds"],
                    }
                ),
                flush=True,
            )

    components = filtered_action_components(
        space.class_count,
        tuple(permutations),
    )
    classification_started = time.perf_counter()
    category_by_tail = None
    structural_by_tail = None
    directly_closed = None
    equality_closed = None
    if structural_row is not None:
        structural_by_tail = {
            int(row["tail"]): row
            for row in structural_row["structural_rows"]
        }
        category_by_tail = {
            tail: row["category"]
            for tail, row in structural_by_tail.items()
        }
        directly_closed = {
            tail
            for tail in tails
            if category_by_tail[tail] != "qpa_residual"
        }
        equality_closed = {
            tail
            for ideal_class in space.equality_classes
            if any(member in directly_closed for member in ideal_class)
            for tail in ideal_class
        }

    classification_calls = 0
    witness_categories = collections.Counter()
    filtered_orbits = []
    residual_orbits = []
    transported_closed = set()
    for filtered_orbit, component in enumerate(components, start=1):
        component_tails = tuple(
            sorted(
                tail
                for class_index in component
                for tail in space.equality_classes[class_index]
            )
        )
        category_distribution = None
        if structural_row is None:
            witness = None
            for tail in component_tails:
                category, details = cover.classify(
                    minimal,
                    cover_slots,
                    tail,
                )
                classification_calls += 1
                if category != "qpa_residual":
                    witness = {
                        "tail": tail,
                        "category": category,
                        "details": details,
                    }
                    break
        else:
            witnesses = tuple(
                tail
                for tail in component_tails
                if tail in directly_closed
            )
            witness = (
                structural_by_tail[witnesses[0]] if witnesses else None
            )
            category_distribution = collections.Counter(
                category_by_tail[tail] for tail in component_tails
            )
            classification_calls += len(component_tails)
        if witness is not None:
            transported_closed.update(component_tails)
            witness_categories[witness["category"]] += 1
        row = {
            "filtered_orbit": filtered_orbit,
            "ideal_class_indices": list(component),
            "raw_tails": list(component_tails),
            "raw_tail_weight": len(component_tails),
            "structural_category_distribution": (
                None
                if category_distribution is None
                else dict(sorted(category_distribution.items()))
            ),
            "structural_classification_calls": (
                len(component_tails)
                if structural_row is not None or witness is None
                else next(
                    index
                    for index, tail in enumerate(component_tails, start=1)
                    if tail == witness["tail"]
                )
            ),
            "structural_scan_exhaustive": witness is None,
            "structural_witness": witness,
            "structural_witness_tail": (
                None if witness is None else witness["tail"]
            ),
            "structural_witness_category": (
                None if witness is None else witness["category"]
            ),
            "requires_qpa": witness is None,
            "representative_tail": component_tails[0],
        }
        filtered_orbits.append(row)
        if row["requires_qpa"]:
            residual_orbits.append(row)

    residual_tails = set(tails) - transported_closed
    if sum(
        int(row["raw_tail_weight"]) for row in residual_orbits
    ) != len(residual_tails):
        raise RuntimeError("residual filtered-orbit weights do not add up")
    if (
        structural_row is not None
        and len(equality_closed)
        != int(structural_row["closed_after_ideal_equality_saturation"])
    ):
        raise RuntimeError("ideal-equality closure count changed")
    classification_seconds = time.perf_counter() - classification_started

    return {
        "homogeneous_orbit": orbit,
        "sources": {
            "capacity": str(capacity_path),
            "staged": str(staged_path),
            "structural": (
                None if structural_path is None else str(structural_path)
            ),
        },
        "homogeneous": {
            "raw_flag_weight": int(source["raw_flag_weight"]),
            "stabilizer_order": stabilizer_order,
            "stabilizer_generator_count": stabilizer_generator_count,
            "tail_slot_count": len(action_slots),
        },
        "counts": {
            "exact_target_raw_tails": len(tails),
            "equal_ideal_classes": space.class_count,
            "annihilator_dimension": len(
                space.annihilator_signatures[0]
            ),
            "path_ambient_dimension": space.ambient_dimension,
            "available_action_generators": len(generators),
            "homogeneous_action_generators": (
                stabilizer_generator_count
            ),
            "filtered_arrow_lift_generators": (
                len(generators) - stabilizer_generator_count
            ),
            "filtered_isomorphism_orbits": len(components),
            "directly_structurally_closed_raw_tails": (
                None
                if directly_closed is None
                else len(directly_closed)
            ),
            "closed_after_ideal_equality_saturation": (
                None if equality_closed is None else len(equality_closed)
            ),
            "closed_after_filtered_transport": len(transported_closed),
            "new_raw_tails_closed_by_filtered_transport": (
                None
                if equality_closed is None
                else len(transported_closed - equality_closed)
            ),
            "structurally_closed_filtered_orbits": (
                len(components) - len(residual_orbits)
            ),
            "qpa_residual_filtered_orbits": len(residual_orbits),
            "qpa_residual_raw_tails": len(residual_tails),
            "structural_classification_calls": classification_calls,
            "structural_classification_calls_avoided_by_transport": (
                len(tails) - classification_calls
            ),
            "direct_transformed_ideal_checks": sum(
                len(row["direct_ideal_checks"]) for row in action_rows
            ),
        },
        "structural_categories": (
            None
            if structural_row is None
            else structural_row["exclusive_structural_categories"]
        ),
        "structural_witness_category_distribution": dict(
            sorted(witness_categories.items())
        ),
        "timing": {
            "ideal_class_space_seconds": class_space_seconds,
            "generator_construction_seconds": (
                generator_construction_seconds
            ),
            "action_seconds": sum(
                float(row["seconds"]) for row in action_rows
            ),
            "structural_classification_seconds": classification_seconds,
            "total_seconds": time.perf_counter() - started,
        },
        "equality_classes": [
            {
                "ideal_class": class_index,
                "raw_tails": list(members),
                "representative_tail": members[0],
            }
            for class_index, members in enumerate(space.equality_classes)
        ],
        "filtered_action_generators": action_rows,
        "filtered_isomorphism_orbits": filtered_orbits,
        "residual_filtered_orbits": residual_orbits,
    }


def parse_orbits(text: str) -> tuple[int, ...]:
    selected = set()
    for component in text.split(","):
        if "-" in component:
            start, stop = map(int, component.split("-", 1))
            if start > stop:
                raise ValueError("descending orbit range")
            selected.update(range(start, stop + 1))
        else:
            selected.add(int(component))
    if not selected or min(selected) < 1 or max(selected) > 200:
        raise ValueError("orbits must lie between 1 and 200")
    return tuple(sorted(selected))


def action_shard_path(directory: Path, orbit: int) -> Path:
    return directory / f"action-orbit-{orbit:03d}.json"


def write_action_shard(path: Path, row: dict[str, object]) -> None:
    orbit = int(row["homogeneous_orbit"])
    payload = {
        "schema": ACTION_SHARD_SCHEMA,
        "status": "verified-computationally",
        "complete": True,
        "scope": {
            "label": P79.label,
            "field": "GF(2)",
            "homogeneous_orbit": orbit,
            "all_terminal_flat_tails_in_orbit": True,
        },
        "row": row,
    }
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2) + "\n")
    temporary.replace(path)


def read_action_shard(path: Path, orbit: int) -> dict[str, object]:
    payload = json.loads(path.read_text())
    if (
        payload.get("schema") != ACTION_SHARD_SCHEMA
        or payload.get("complete") is not True
        or payload["scope"]["label"] != P79.label
        or int(payload["scope"]["homogeneous_orbit"]) != orbit
        or int(payload["row"]["homogeneous_orbit"]) != orbit
    ):
        raise RuntimeError(f"incompatible action shard {path}")
    return payload["row"]


def compact_action_row(row: dict[str, object]) -> dict[str, object]:
    return {
        "homogeneous_orbit": int(row["homogeneous_orbit"]),
        "homogeneous": row["homogeneous"],
        "counts": row["counts"],
        "structural_categories": row["structural_categories"],
        "structural_witness_category_distribution": row[
            "structural_witness_category_distribution"
        ],
        "timing": row["timing"],
        "shard": None,
    }


def write_action_summary(
    path: Path,
    *,
    capacity_path: Path,
    staged_path: Path,
    structural_directory: Path | None,
    shard_directory: Path,
    requested_orbits: tuple[int, ...],
    rows: dict[int, dict[str, object]],
    started: float,
    command: str,
) -> None:
    ordered = []
    for orbit in sorted(rows):
        compact = compact_action_row(rows[orbit])
        compact["shard"] = str(action_shard_path(shard_directory, orbit))
        ordered.append(compact)
    count_keys = (
        "exact_target_raw_tails",
        "equal_ideal_classes",
        "available_action_generators",
        "filtered_isomorphism_orbits",
        "closed_after_filtered_transport",
        "structurally_closed_filtered_orbits",
        "qpa_residual_filtered_orbits",
        "qpa_residual_raw_tails",
        "structural_classification_calls",
        "structural_classification_calls_avoided_by_transport",
        "direct_transformed_ideal_checks",
    )
    aggregate = {
        key: sum(int(row["counts"][key]) for row in ordered)
        for key in count_keys
    }
    complete = len(ordered) == len(requested_orbits)
    output = {
        "schema": ACTION_SUMMARY_SCHEMA,
        "status": "verified-computationally" if complete else "running",
        "complete": complete,
        "scope": {
            "label": P79.label,
            "field": "GF(2)",
            "requested_homogeneous_orbits": list(requested_orbits),
            "all_terminal_flat_tails_in_each_completed_orbit": True,
        },
        "sources": {
            "capacity": str(capacity_path),
            "staged": str(staged_path),
            "structural_directory": (
                None
                if structural_directory is None
                else str(structural_directory)
            ),
        },
        "shard_directory": str(shard_directory),
        "counts": {
            "requested_homogeneous_orbits": len(requested_orbits),
            "completed_homogeneous_orbits": len(ordered),
            "remaining_homogeneous_orbits": (
                len(requested_orbits) - len(ordered)
            ),
            **aggregate,
        },
        "orbit_summaries": ordered,
        "conventions": {
            "field": "GF(2)",
            "path_multiplication": "left-to-right",
            "filtered_action": (
                "homogeneous-stabilizer generators plus elementary arrow "
                "lifts in quotient degrees 3 and 5"
            ),
            "homogeneous_dual_to_primal_convention": (
                "inverse transpose of the quotient-dual arrow action"
            ),
            "ideal_action": (
                "inverse transpose on the truncated ideal annihilator"
            ),
            "direct_action_audit": (
                "three representative ideal classes per generator are "
                "also transformed directly as defining ideals"
            ),
            "structural_closure": (
                "scan tails in each filtered component until the first "
                "non-qpa structural witness; exhaust the component exactly "
                "when no such witness exists"
            ),
        },
        "software": {"python": platform.python_version()},
        "seconds": time.perf_counter() - started,
        "command": command,
    }
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(output, indent=2) + "\n")
    temporary.replace(path)


def census_and_write_action_shard(arguments):
    (
        capacity_path,
        staged_path,
        structural_directory,
        shard_directory,
        orbit,
    ) = arguments
    row = census_orbit(
        capacity_path,
        staged_path,
        structural_directory,
        orbit,
        verbose=False,
    )
    path = action_shard_path(shard_directory, orbit)
    write_action_shard(path, row)
    return compact_action_row(row)


def seed_action_shards(
    pilot_path: Path | None,
    shard_directory: Path,
    requested_orbits: tuple[int, ...],
) -> None:
    if pilot_path is None:
        return
    pilot = json.loads(pilot_path.read_text())
    if (
        pilot.get("schema")
        != "rank-two-dimension25-p79-gf2-action-pilot-v1"
        or pilot.get("complete") is not True
        or pilot["scope"]["label"] != P79.label
    ):
        raise RuntimeError("pilot seed is incomplete or incompatible")
    requested = set(requested_orbits)
    for row in pilot["rows"]:
        orbit = int(row["homogeneous_orbit"])
        path = action_shard_path(shard_directory, orbit)
        if orbit in requested and not path.exists():
            write_action_shard(path, row)


def run_sharded_batch(args, requested_orbits: tuple[int, ...]) -> None:
    if args.summary is None or args.output is not None:
        raise ValueError("sharded mode needs --summary and no --output")
    if not 1 <= args.workers <= 3:
        raise ValueError("workers must lie between 1 and 3")
    if args.seed_pilot is not None:
        raise ValueError(
            "the lazy structural-action batch cannot seed older pilot rows"
        )
    args.shard_directory.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    command = "uv run python " + shlex.join(sys.argv)
    completed = {}
    for orbit in requested_orbits:
        path = action_shard_path(args.shard_directory, orbit)
        if path.exists():
            completed[orbit] = read_action_shard(path, orbit)
    write_action_summary(
        args.summary,
        capacity_path=args.capacity,
        staged_path=args.staged,
        structural_directory=args.structural_directory,
        shard_directory=args.shard_directory,
        requested_orbits=requested_orbits,
        rows=completed,
        started=started,
        command=command,
    )

    pending = set(requested_orbits) - set(completed)
    inflight = {}
    with concurrent.futures.ProcessPoolExecutor(
        max_workers=args.workers
    ) as executor:
        while pending or inflight:
            available = tuple(sorted(pending))
            for orbit in available:
                if len(inflight) >= args.workers:
                    break
                future = executor.submit(
                    census_and_write_action_shard,
                    (
                        args.capacity,
                        args.staged,
                        None,
                        args.shard_directory,
                        orbit,
                    ),
                )
                inflight[future] = orbit
                pending.remove(orbit)

            if not inflight:
                break

            done, _not_done = concurrent.futures.wait(
                inflight,
                timeout=2,
                return_when=concurrent.futures.FIRST_COMPLETED,
            )
            for future in done:
                orbit = inflight.pop(future)
                future.result()
                completed[orbit] = read_action_shard(
                    action_shard_path(args.shard_directory, orbit),
                    orbit,
                )
                write_action_summary(
                    args.summary,
                    capacity_path=args.capacity,
                    staged_path=args.staged,
                    structural_directory=args.structural_directory,
                    shard_directory=args.shard_directory,
                    requested_orbits=requested_orbits,
                    rows=completed,
                    started=started,
                    command=command,
                )
                counts = completed[orbit]["counts"]
                print(
                    json.dumps(
                        {
                            "completed_orbit": orbit,
                            "completed": len(completed),
                            "remaining": len(pending) + len(inflight),
                            "filtered_isomorphism_orbits": counts[
                                "filtered_isomorphism_orbits"
                            ],
                            "qpa_residual_filtered_orbits": counts[
                                "qpa_residual_filtered_orbits"
                            ],
                            "qpa_residual_raw_tails": counts[
                                "qpa_residual_raw_tails"
                            ],
                            "seconds": completed[orbit]["timing"][
                                "total_seconds"
                            ],
                        }
                    ),
                    flush=True,
                )

    write_action_summary(
        args.summary,
        capacity_path=args.capacity,
        staged_path=args.staged,
        structural_directory=args.structural_directory,
        shard_directory=args.shard_directory,
        requested_orbits=requested_orbits,
        rows=completed,
        started=started,
        command=command,
    )
    if pending:
        print(
            json.dumps(
                {
                    "status": "stopped_with_unsubmitted_orbits",
                    "completed": len(completed),
                    "missing": sorted(pending),
                }
            ),
            flush=True,
        )


def write_output(
    output_path: Path,
    *,
    started: float,
    requested_orbits: tuple[int, ...],
    rows: list[dict[str, object]],
    command: str,
) -> None:
    output = {
        "schema": "rank-two-dimension25-p79-gf2-action-pilot-v1",
        "status": (
            "verified-computationally"
            if len(rows) == len(requested_orbits)
            else "running"
        ),
        "complete": len(rows) == len(requested_orbits),
        "scope": {
            "label": P79.label,
            "field": "GF(2)",
            "homogeneous_orbits": list(requested_orbits),
            "all_terminal_flat_tails_in_each_selected_orbit": True,
        },
        "rows": rows,
        "counts": {
            "selected_homogeneous_orbits": len(rows),
            "exact_target_raw_tails": sum(
                int(row["counts"]["exact_target_raw_tails"])
                for row in rows
            ),
            "equal_ideal_classes": sum(
                int(row["counts"]["equal_ideal_classes"]) for row in rows
            ),
            "filtered_isomorphism_orbits": sum(
                int(row["counts"]["filtered_isomorphism_orbits"])
                for row in rows
            ),
            "new_raw_tails_closed_by_filtered_transport": sum(
                int(
                    row["counts"][
                        "new_raw_tails_closed_by_filtered_transport"
                    ]
                )
                for row in rows
            ),
            "qpa_residual_filtered_orbits": sum(
                int(row["counts"]["qpa_residual_filtered_orbits"])
                for row in rows
            ),
            "qpa_residual_raw_tails": sum(
                int(row["counts"]["qpa_residual_raw_tails"])
                for row in rows
            ),
        },
        "conventions": {
            "field": "GF(2)",
            "path_multiplication": "left-to-right",
            "tail_normal_form": (
                "every reduced component in every later nonzero "
                "same-parity quotient layer"
            ),
            "filtered_action": (
                "homogeneous-stabilizer generators plus elementary arrow "
                "lifts in quotient degrees 3 and 5"
            ),
            "homogeneous_dual_to_primal_convention": (
                "inverse transpose of the quotient-dual arrow action"
            ),
            "ideal_action": (
                "inverse transpose on the truncated ideal annihilator"
            ),
            "direct_action_audit": (
                "three representative ideal classes per generator are "
                "also transformed directly as defining ideals"
            ),
        },
        "software": {"python": platform.python_version()},
        "seconds": time.perf_counter() - started,
        "command": command,
    }
    temporary = output_path.with_name(output_path.name + ".tmp")
    temporary.write_text(json.dumps(output, indent=2) + "\n")
    temporary.replace(output_path)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capacity", required=True, type=Path)
    parser.add_argument("--staged", required=True, type=Path)
    parser.add_argument("--structural-directory", type=Path)
    parser.add_argument("--orbits", default="1,11,175")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--shard-directory", type=Path)
    parser.add_argument("--summary", type=Path)
    parser.add_argument("--seed-pilot", type=Path)
    parser.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()
    requested_orbits = parse_orbits(args.orbits)
    if args.shard_directory is not None:
        run_sharded_batch(args, requested_orbits)
        return
    if args.output is None:
        raise ValueError("single-output mode needs --output")
    if args.structural_directory is None:
        raise ValueError(
            "single-output pilot mode needs --structural-directory"
        )
    started = time.perf_counter()
    command = "uv run python " + shlex.join(sys.argv)
    rows = []
    for orbit in requested_orbits:
        row = census_orbit(
            args.capacity,
            args.staged,
            args.structural_directory,
            orbit,
        )
        rows.append(row)
        write_output(
            args.output,
            started=started,
            requested_orbits=requested_orbits,
            rows=rows,
            command=command,
        )
        print(
            json.dumps(
                {
                    "completed_orbit": orbit,
                    "counts": row["counts"],
                    "timing": row["timing"],
                }
            ),
            flush=True,
        )


if __name__ == "__main__":
    main()
