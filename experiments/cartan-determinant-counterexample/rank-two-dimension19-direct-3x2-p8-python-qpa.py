#!/usr/bin/env python3
"""QPA validation and bounded pilot for the eleven residual P8 classes."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from collections import Counter
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
)
from lib.syzygy_cycles_qpa import bounded_simple_syzygy_screen  # noqa: E402


ARROWS = (3, 2)
FORWARD_NAMES = ("a", "b", "c")
BACKWARD_NAMES = ("x", "y")
TARGET_CARTAN = [[4, 3], [7, 5]]


def word_names(start: int, word: tuple[int, ...]) -> tuple[str, ...]:
    names = []
    vertex = start
    for arrow_index in word:
        names.append(
            FORWARD_NAMES[arrow_index]
            if vertex == 0
            else BACKWARD_NAMES[arrow_index]
        )
        vertex = 1 - vertex
    return tuple(names)


def path_element(generators: dict, names: tuple[str, ...]):
    answer = generators[names[0]]
    for name in names[1:]:
        answer = answer * generators[name]
    return answer


def vector_element(
    generators: dict,
    start: int,
    degree: int,
    bits: int,
):
    terms = [
        path_element(generators, word_names(start, word))
        for word_index, word in enumerate(
            bipartite_words(ARROWS, start, degree)
        )
        if bits >> word_index & 1
    ]
    if not terms:
        raise ValueError("zero relation vector")
    answer = terms[0]
    for term in terms[1:]:
        answer = answer + term
    return answer


def transpose(matrix: list[list[int]]) -> list[list[int]]:
    return [list(row) for row in zip(*matrix, strict=True)]


def tail_slots(signature: tuple, minimal: tuple) -> tuple[dict, ...]:
    slots = []
    for start in (0, 1):
        target_basis = gf2_primal_representatives_dual_to(
            signature[3][start],
            len(bipartite_words(ARROWS, start, 4)),
        )
        for relation_index, relation in enumerate(minimal[1][start]):
            for target_index, target in enumerate(target_basis):
                slots.append(
                    {
                        "slot_index": len(slots),
                        "leading_degree": 2,
                        "start": start,
                        "relation_index": relation_index,
                        "leading_bits": relation,
                        "target_degree": 4,
                        "target_index": target_index,
                        "target_bits": target,
                    }
                )
    if len(slots) != 8 or {slot["start"] for slot in slots} != {1}:
        raise RuntimeError("P8 tail coordinates changed")
    return tuple(slots)


def build_case(
    *,
    signature: tuple,
    minimal: tuple,
    slots: tuple[dict, ...],
    tail_bits: int,
    run_resolution: bool,
    max_depth: int,
    source_dimension_cap: int,
    target_dimension_cap: int,
) -> dict[str, object]:
    started = time.monotonic()
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(
            ["v0", "v1"],
            [
                ("v0", "v1", "a"),
                ("v0", "v1", "b"),
                ("v0", "v1", "c"),
                ("v1", "v0", "x"),
                ("v1", "v0", "y"),
            ],
        ),
    )
    generators = {
        name: parent.generator(name)
        for name in (*FORWARD_NAMES, *BACKWARD_NAMES)
    }
    additions: dict[tuple[int, int, int], list[dict]] = {}
    serialized_slots = []
    for slot in slots:
        active = bool(tail_bits >> int(slot["slot_index"]) & 1)
        serialized_slots.append({**slot, "active": active})
        if active:
            key = (
                int(slot["leading_degree"]),
                int(slot["start"]),
                int(slot["relation_index"]),
            )
            additions.setdefault(key, []).append(slot)

    relations = []
    relation_records = []
    for degree in range(2, len(signature) + 1):
        for start in (0, 1):
            for relation_index, leading_bits in enumerate(
                minimal[degree - 1][start]
            ):
                relation = vector_element(
                    generators,
                    start,
                    degree,
                    leading_bits,
                )
                tails = []
                for slot in additions.get((degree, start, relation_index), ()):
                    relation = relation + vector_element(
                        generators,
                        start,
                        int(slot["target_degree"]),
                        int(slot["target_bits"]),
                    )
                    tails.append(
                        {
                            "degree": int(slot["target_degree"]),
                            "bits": int(slot["target_bits"]),
                            "target_index": int(slot["target_index"]),
                        }
                    )
                relations.append(relation)
                relation_records.append(
                    {
                        "leading_degree": degree,
                        "start": start,
                        "relation_index": relation_index,
                        "leading_bits": leading_bits,
                        "tails": tails,
                        "qpa_relation": str(relation),
                    }
                )

    quotient_started = time.monotonic()
    quotient = parent.quotient(relations)
    dimension_value = quotient.dimension()
    dimension = int(dimension_value) if dimension_value is not None else None
    quotient_seconds = time.monotonic() - quotient_started
    is_admissible = (
        bool(quotient.is_admissible) if dimension is not None else None
    )
    raw_cartan = (
        qpa.QuiverAlgebra.from_quotient_algebra(quotient).cartan_matrix()
        if dimension is not None and is_admissible
        else None
    )
    repository_cartan = transpose(raw_cartan) if raw_cartan is not None else None
    loewy_length = (
        int(quotient.loewy_length)
        if dimension is not None and is_admissible
        else None
    )
    structural_checks = {
        "dimension_19": dimension == 19,
        "admissible": is_admissible is True,
        "repository_cartan": repository_cartan == TARGET_CARTAN,
        "loewy_length_5": loewy_length == 5,
    }
    all_structural_checks = all(structural_checks.values())
    reduced_relations = (
        [
            str(relation)
            for relation in quotient.groebner_basis.completely_reduced_basis().as_list
        ]
        if dimension is not None
        else None
    )

    resolution_started = time.monotonic()
    resolution = (
        bounded_simple_syzygy_screen(
            quotient,
            max_depth=max_depth,
            source_dimension_cap=source_dimension_cap,
            target_dimension_cap=target_dimension_cap,
        )
        if all_structural_checks and run_resolution
        else None
    )
    resolution_seconds = time.monotonic() - resolution_started
    status = (
        "invalid_presentation"
        if not all_structural_checks
        else "structurally_valid_not_screened"
        if resolution is None
        else "infinite_gldim_recurrence_certified"
        if resolution["status"] == "recurrence_certified"
        else "finite_gldim_both_simples_terminated"
        if resolution["status"] == "both_simples_terminated"
        else "bounded_unresolved"
    )
    return {
        "canonical_tail_bits": tail_bits,
        "tail_coordinates": serialized_slots,
        "minimal_relation_dimension_by_degree": [
            [len(layer[0]), len(layer[1])] for layer in minimal
        ],
        "supplied_relation_count": len(relations),
        "supplied_relations": relation_records,
        "dimension": dimension,
        "is_admissible": is_admissible,
        "qpa_row_projective_cartan": raw_cartan,
        "repository_cartan": repository_cartan,
        "loewy_length": loewy_length,
        "structural_checks": structural_checks,
        "all_structural_checks": all_structural_checks,
        "completely_reduced_relations": reduced_relations,
        "simple_resolution_screen": resolution,
        "status": status,
        "timings_seconds": {
            "quotient_construction": quotient_seconds,
            "simple_resolutions": resolution_seconds,
            "total": time.monotonic() - started,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--orbits", required=True, type=Path)
    parser.add_argument("--reduction", required=True, type=Path)
    parser.add_argument("--class-index", action="append", type=int)
    parser.add_argument("--all-eleven", action="store_true")
    parser.add_argument("--skip-resolutions", action="store_true")
    parser.add_argument("--max-depth", default=2, type=int)
    parser.add_argument("--source-dimension-cap", default=64, type=int)
    parser.add_argument("--target-dimension-cap", default=256, type=int)
    args = parser.parse_args()
    if args.all_eleven and args.class_index:
        parser.error("--all-eleven and --class-index are mutually exclusive")
    if min(
        args.max_depth,
        args.source_dimension_cap,
        args.target_dimension_cap,
    ) < 1:
        parser.error("all resolution bounds must be positive")

    started = time.monotonic()
    orbit_source = json.loads(args.orbits.read_text(encoding="utf-8"))
    reduction = json.loads(args.reduction.read_text(encoding="utf-8"))
    homogeneous = orbit_source["profiles"][0]["terminal_orbit_representatives"]
    live = reduction["live_filtered_isomorphism_representatives"]
    if len(homogeneous) != 25 or len(live) != 11:
        raise RuntimeError("P8 source does not contain the expected 25/11 orbits")
    selected_indices = (
        tuple(range(1, 12))
        if args.all_eleven
        else tuple(args.class_index or (1,))
    )
    if len(set(selected_indices)) != len(selected_indices):
        parser.error("class indices must be distinct")
    if any(index < 1 or index > 11 for index in selected_indices):
        parser.error("class indices must lie in 1,...,11")

    cases = []
    for class_index in selected_indices:
        filtered = live[class_index - 1]
        graded_orbit_index = filtered["graded_orbit_index"]
        print(
            (
                f"qpa class={class_index} orbit={graded_orbit_index} "
                f"tail={filtered['canonical_tail_bits']} start"
            ),
            file=sys.stderr,
            flush=True,
        )
        homogeneous_orbit = homogeneous[graded_orbit_index - 1]
        signature = tuple(
            (tuple(layer["h0_basis"]), tuple(layer["h1_basis"]))
            for layer in homogeneous_orbit["signature"]
        )
        signature = (*signature, ((), ()))
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = tail_slots(signature, minimal)
        case = build_case(
            signature=signature,
            minimal=minimal,
            slots=slots,
            tail_bits=filtered["canonical_tail_bits"],
            run_resolution=not args.skip_resolutions,
            max_depth=args.max_depth,
            source_dimension_cap=args.source_dimension_cap,
            target_dimension_cap=args.target_dimension_cap,
        )
        cases.append(
            {
                "filtered_isomorphism_class_index": class_index,
                "graded_orbit_index": graded_orbit_index,
                "filtered_isomorphism_record": filtered,
                "homogeneous_signature": homogeneous_orbit["signature"],
                **case,
            }
        )
        print(
            (
                f"qpa class={class_index} status={case['status']} "
                f"elapsed={case['timings_seconds']['total']:.3f}s"
            ),
            file=sys.stderr,
            flush=True,
        )

    print(
        json.dumps(
            {
                "run": {
                    "date": datetime.now().astimezone().isoformat(),
                    "command": " ".join(sys.argv),
                    "python": platform.python_version(),
                    "qpa_package": f"qpa-rust {version('qpa-rust')}",
                    "engine": "qpa Python binding to the source-faithful Rust port",
                },
                "scope": {
                    "field": "GF(2)",
                    "dimension": 19,
                    "repository_cartan": TARGET_CARTAN,
                    "direct_arrows": list(ARROWS),
                    "profile_index": 8,
                    "homogeneous_orbit_count": 25,
                    "live_filtered_isomorphism_class_count": 11,
                    "selected_class_indices": list(selected_indices),
                    "selected_orbit_tail_pairs": [
                        [
                            live[index - 1]["graded_orbit_index"],
                            live[index - 1]["canonical_tail_bits"],
                        ]
                        for index in selected_indices
                    ],
                },
                "conventions": {
                    "module_side": "right modules",
                    "vertices": ["v0", "v1"],
                    "arrows": [
                        "a:0->1",
                        "b:0->1",
                        "c:0->1",
                        "x:1->0",
                        "y:1->0",
                    ],
                    "path_product": "left-to-right traversal",
                    "cartan_conversion": (
                        "transpose QPA row-projective matrix to repository "
                        "rows-targets/columns-projective-sources convention"
                    ),
                },
                "status_counts": dict(
                    sorted(Counter(case["status"] for case in cases).items())
                ),
                "cases": cases,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
