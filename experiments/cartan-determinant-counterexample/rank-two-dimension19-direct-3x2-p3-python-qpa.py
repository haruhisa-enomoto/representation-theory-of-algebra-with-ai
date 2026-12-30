#!/usr/bin/env python3
"""QPA validation and bounded simple resolutions for the six residual P3 classes."""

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


ARROWS = (3, 2)
FORWARD_NAMES = ("a", "b", "c")
BACKWARD_NAMES = ("x", "y")
TARGET_CARTAN = [[4, 3], [7, 5]]
EXPECTED_DIMENSION = 19
EXPECTED_LOEWY_LENGTH = 5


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
    if len(slots) != 12:
        raise RuntimeError("P3 projected tail box is not twelve-dimensional")
    return tuple(slots)


def screen_both_simple_resolutions(
    quotient,
    *,
    max_depth: int,
    source_dimension_cap: int,
    target_dimension_cap: int,
) -> dict[str, object]:
    """Trace both simples and certify termination or an earlier-syzygy summand."""

    simples = tuple(quotient.simple_modules())
    if len(simples) != 2:
        raise RuntimeError("the quotient does not have exactly two simples")
    traces = []
    recurrences = []
    for simple_index, simple in enumerate(simples):
        print(
            f"resolution simple={simple_index} start",
            file=sys.stderr,
            flush=True,
        )
        chain = [simple]
        rows = []
        status = "depth_bound"
        termination_depth = None
        recurrence = None
        for depth in range(1, max_depth + 1):
            row_started = time.monotonic()
            print(
                f"resolution simple={simple_index} depth={depth} first_syzygy start",
                file=sys.stderr,
                flush=True,
            )
            current = chain[-1].first_syzygy()
            dimensions = [int(value) for value in current.dimension_vector]
            total_dimension = sum(dimensions)
            print(
                (
                    f"resolution simple={simple_index} depth={depth} "
                    f"dimension={dimensions}"
                ),
                file=sys.stderr,
                flush=True,
            )
            row = {
                "depth": depth,
                "dimension_vector": dimensions,
                "total_dimension": total_dimension,
                "is_zero": bool(current.is_zero),
                "is_projective": bool(current.is_projective),
                "simple_direct_summands": [],
                "earlier_syzygy_direct_summands": [],
            }
            rows.append(row)
            if current.is_zero or current.is_projective:
                status = "terminated"
                termination_depth = depth
                row["elapsed_seconds"] = time.monotonic() - row_started
                break
            if total_dimension > target_dimension_cap:
                status = "target_dimension_cap"
                row["elapsed_seconds"] = time.monotonic() - row_started
                break

            for candidate_index, candidate_simple in enumerate(simples):
                print(
                    (
                        f"resolution simple={simple_index} depth={depth} "
                        f"test_simple_summand={candidate_index}"
                    ),
                    file=sys.stderr,
                    flush=True,
                )
                if candidate_simple.is_direct_summand_of(current):
                    row["simple_direct_summands"].append(candidate_index)
            for source_depth, earlier in enumerate(chain):
                earlier_total = sum(
                    int(value) for value in earlier.dimension_vector
                )
                if earlier_total > source_dimension_cap:
                    continue
                print(
                    (
                        f"resolution simple={simple_index} depth={depth} "
                        f"test_earlier_summand={source_depth}"
                    ),
                    file=sys.stderr,
                    flush=True,
                )
                if earlier.is_direct_summand_of(current):
                    row["earlier_syzygy_direct_summands"].append(source_depth)
                    if recurrence is None:
                        recurrence = {
                            "simple_index": simple_index,
                            "source_depth": source_depth,
                            "target_depth": depth,
                            "source_dimension_vector": [
                                int(value) for value in earlier.dimension_vector
                            ],
                            "target_dimension_vector": dimensions,
                            "qpa_direct_summand_test": True,
                        }
            chain.append(current)
            row["elapsed_seconds"] = time.monotonic() - row_started
            if recurrence is not None:
                status = "recurrence_certified"
                recurrences.append(recurrence)
                break
        traces.append(
            {
                "simple_index": simple_index,
                "status": status,
                "termination_depth": termination_depth,
                "recurrence": recurrence,
                "rows": rows,
            }
        )

    if recurrences:
        status = "recurrence_certified"
    elif all(trace["status"] == "terminated" for trace in traces):
        status = "both_simples_terminated"
    else:
        status = "bounded"
    return {
        "status": status,
        "recurrences": recurrences,
        "traces": traces,
        "bounds": {
            "max_depth": max_depth,
            "source_dimension_cap": source_dimension_cap,
            "target_dimension_cap": target_dimension_cap,
        },
    }


def build_presentation(
    *,
    signature: tuple,
    minimal: tuple,
    slots: tuple[dict, ...],
    tail_bits: int,
    run_resolutions: bool,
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
        serialized = dict(slot)
        active = bool(tail_bits >> int(slot["slot_index"]) & 1)
        serialized["active"] = active
        serialized_slots.append(serialized)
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
        "dimension_19": dimension == EXPECTED_DIMENSION,
        "admissible": is_admissible is True,
        "repository_cartan": repository_cartan == TARGET_CARTAN,
        "loewy_length_5": loewy_length == EXPECTED_LOEWY_LENGTH,
    }
    all_structural_checks = all(structural_checks.values())

    reduced_started = time.monotonic()
    reduced_relations = (
        [
            str(relation)
            for relation in quotient.groebner_basis.completely_reduced_basis().as_list
        ]
        if dimension is not None
        else None
    )
    reduced_seconds = time.monotonic() - reduced_started

    resolution_started = time.monotonic()
    resolution = (
        screen_both_simple_resolutions(
            quotient,
            max_depth=max_depth,
            source_dimension_cap=source_dimension_cap,
            target_dimension_cap=target_dimension_cap,
        )
        if all_structural_checks and run_resolutions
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
            "completely_reduced_basis": reduced_seconds,
            "simple_resolutions": resolution_seconds,
            "total": time.monotonic() - started,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--orbits", required=True, type=Path)
    parser.add_argument("--stabilizer-result", required=True, type=Path)
    parser.add_argument("--class-index", action="append", type=int)
    parser.add_argument("--all-six", action="store_true")
    parser.add_argument("--skip-resolutions", action="store_true")
    parser.add_argument("--max-depth", default=6, type=int)
    parser.add_argument("--source-dimension-cap", default=256, type=int)
    parser.add_argument("--target-dimension-cap", default=512, type=int)
    args = parser.parse_args()
    if args.all_six and args.class_index:
        parser.error("--all-six and --class-index are mutually exclusive")
    if min(
        args.max_depth,
        args.source_dimension_cap,
        args.target_dimension_cap,
    ) < 1:
        parser.error("all resolution bounds must be positive")

    started = time.monotonic()
    orbit_source = json.loads(args.orbits.read_text(encoding="utf-8"))
    stabilizer_source = json.loads(
        args.stabilizer_result.read_text(encoding="utf-8")
    )
    orbit1 = orbit_source["profiles"][0]["terminal_orbit_representatives"][0]
    signature = tuple(
        (tuple(layer["h0_basis"]), tuple(layer["h1_basis"]))
        for layer in orbit1["signature"]
    )
    if len(signature) != 4:
        raise RuntimeError("P3 orbit 1 does not have four nonzero layers")
    signature = (*signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = tail_slots(signature, minimal)

    uncovered = stabilizer_source[
        "uncovered_filtered_isomorphism_representatives"
    ]
    if len(uncovered) != 6:
        raise RuntimeError("stabilizer result does not contain six residual classes")
    residual_tails = tuple(row["canonical_tail_bits"] for row in uncovered)
    selected_indices = (
        tuple(range(1, 7))
        if args.all_six
        else tuple(args.class_index or (1,))
    )
    if len(set(selected_indices)) != len(selected_indices):
        parser.error("class indices must be distinct")
    if any(index < 1 or index > 6 for index in selected_indices):
        parser.error("class indices must lie in 1,...,6")

    cases = []
    for class_index in selected_indices:
        orbit_record = uncovered[class_index - 1]
        case = build_presentation(
            signature=signature,
            minimal=minimal,
            slots=slots,
            tail_bits=residual_tails[class_index - 1],
            run_resolutions=not args.skip_resolutions,
            max_depth=args.max_depth,
            source_dimension_cap=args.source_dimension_cap,
            target_dimension_cap=args.target_dimension_cap,
        )
        cases.append(
            {
                "filtered_isomorphism_class_index": class_index,
                "stabilizer_orbit_record": orbit_record,
                **case,
            }
        )

    status_counts = Counter(case["status"] for case in cases)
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
                    "dimension": EXPECTED_DIMENSION,
                    "repository_cartan": TARGET_CARTAN,
                    "direct_arrows": list(ARROWS),
                    "profile_index": 3,
                    "graded_orbit_index": 1,
                    "projected_filtered_isomorphism_class_count": 6,
                    "selected_class_indices": list(selected_indices),
                    "selected_canonical_tail_bits": [
                        residual_tails[index - 1] for index in selected_indices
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
                "homogeneous_signature": orbit1["signature"],
                "status_counts": dict(sorted(status_counts.items())),
                "cases": cases,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
