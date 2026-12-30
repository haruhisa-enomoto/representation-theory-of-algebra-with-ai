#!/usr/bin/env python3
"""Targeted QPA screen for explicitly authorized direct-(3,1) residual cosets."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
HOMOGENEOUS_DATA = (
    ROOT
    / "data"
    / "cartan-determinant-counterexample"
    / "rank-two-dimension19-3x1-homogeneous-gf2.json"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
)
from lib.syzygy_cycles_qpa import bounded_simple_syzygy_screen  # noqa: E402


ARROWS = (3, 1)
FORWARD_NAMES = ("a", "b", "c")
BACKWARD_NAMES = ("y",)
TARGET_CARTAN = [[4, 3], [7, 5]]
ALLOWED = {
    (9, 1): (
        24,
        25,
        40,
        41,
        48,
        49,
        56,
        57,
        80,
        81,
        88,
        89,
        96,
        97,
        104,
        105,
        112,
        113,
        120,
        121,
    ),
    (11, 5): (8, 9),
    (13, 1): (24, 25, 40, 41, 48, 49, 56, 57),
}


def word_names(start: int, word: tuple[int, ...]) -> tuple[str, ...]:
    names = []
    vertex = start
    for index in word:
        names.append(FORWARD_NAMES[index] if vertex == 0 else BACKWARD_NAMES[index])
        vertex = 1 - vertex
    return tuple(names)


def path_element(generators, names):
    answer = generators[names[0]]
    for name in names[1:]:
        answer = answer * generators[name]
    return answer


def vector_element(generators, start: int, degree: int, bits: int):
    terms = [
        path_element(generators, word_names(start, word))
        for index, word in enumerate(bipartite_words(ARROWS, start, degree))
        if bits >> index & 1
    ]
    if not terms:
        raise ValueError("zero relation vector")
    answer = terms[0]
    for term in terms[1:]:
        answer = answer + term
    return answer


def transpose(matrix):
    return [list(row) for row in zip(*matrix, strict=True)]


def tail_slots(signature, minimal):
    slots = []
    for degree in range(2, len(signature) + 1):
        for start in (0, 1):
            for relation_index, _relation in enumerate(minimal[degree - 1][start]):
                for target_degree in range(degree + 2, len(signature) + 1, 2):
                    target_basis = gf2_primal_representatives_dual_to(
                        signature[target_degree - 1][start],
                        len(bipartite_words(ARROWS, start, target_degree)),
                    )
                    for target_index, target in enumerate(target_basis):
                        slots.append(
                            (
                                degree,
                                start,
                                relation_index,
                                target_degree,
                                target_index,
                                target,
                            )
                        )
    return slots


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", type=int, choices=(9, 11, 13), required=True)
    parser.add_argument("--orbit", type=int, required=True)
    parser.add_argument("--tail", type=int, required=True)
    parser.add_argument("--max-depth", type=int, default=6)
    parser.add_argument("--source-dimension-cap", type=int, default=256)
    parser.add_argument("--target-dimension-cap", type=int, default=512)
    args = parser.parse_args()
    allowed_tails = ALLOWED.get((args.profile, args.orbit))
    if allowed_tails is None or args.tail not in allowed_tails:
        raise ValueError("requested presentation is outside the authorized scope")

    started = time.monotonic()
    homogeneous = json.loads(
        HOMOGENEOUS_DATA.read_text(encoding="utf-8")
    )
    profile = next(
        row
        for row in homogeneous["profiles"]
        if row["profile_index"] == args.profile
    )
    orbit = profile["orbit_representatives"][args.orbit - 1]
    assert orbit["graded_orbit_index"] == args.orbit
    signature = tuple(
        (
            tuple(layer["h0_basis"]),
            tuple(layer["h1_basis"]),
        )
        for layer in orbit["signature"]
    )
    assert len(signature) == 5
    expected_loewy_length = len(signature) + 1
    signature = (*signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = tail_slots(signature, minimal)
    assert len(slots) == orbit["tail_coordinate_count"]
    assert args.tail < 1 << len(slots)

    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(
            ["v0", "v1"],
            [
                ("v0", "v1", "a"),
                ("v0", "v1", "b"),
                ("v0", "v1", "c"),
                ("v1", "v0", "y"),
            ],
        ),
    )
    generators = {
        name: parent.generator(name) for name in (*FORWARD_NAMES, *BACKWARD_NAMES)
    }
    additions = {}
    serialized_slots = []
    for slot_index, slot in enumerate(slots):
        active = bool(args.tail >> slot_index & 1)
        if active:
            additions.setdefault(slot[:3], []).append((slot[3], slot[5]))
        serialized_slots.append(
            {
                "slot_index": slot_index,
                "leading_degree": slot[0],
                "start": slot[1],
                "relation_index": slot[2],
                "target_degree": slot[3],
                "target_index": slot[4],
                "target_bits": slot[5],
                "active": active,
            }
        )

    relations = []
    relation_records = []
    for degree in range(2, len(signature) + 1):
        for start in (0, 1):
            for relation_index, relation_bits in enumerate(minimal[degree - 1][start]):
                relation = vector_element(
                    generators,
                    start,
                    degree,
                    relation_bits,
                )
                record = {
                    "leading_degree": degree,
                    "start": start,
                    "relation_index": relation_index,
                    "leading_bits": relation_bits,
                    "tails": [],
                }
                for target_degree, target_bits in additions.get(
                    (degree, start, relation_index),
                    (),
                ):
                    relation = relation + vector_element(
                        generators,
                        start,
                        target_degree,
                        target_bits,
                    )
                    record["tails"].append(
                        {
                            "degree": target_degree,
                            "bits": target_bits,
                        }
                    )
                record["qpa_relation"] = str(relation)
                relation_records.append(record)
                relations.append(relation)

    quotient = parent.quotient(relations)
    dimension_value = quotient.dimension()
    dimension = int(dimension_value) if dimension_value is not None else None
    is_admissible = bool(quotient.is_admissible) if dimension is not None else None
    raw_cartan = (
        qpa.QuiverAlgebra.from_quotient_algebra(quotient).cartan_matrix()
        if dimension is not None and is_admissible
        else None
    )
    repository_cartan = transpose(raw_cartan) if raw_cartan else None
    loewy_length = (
        int(quotient.loewy_length) if dimension is not None and is_admissible else None
    )
    structural_checks = {
        "dimension_19": dimension == 19,
        "admissible": is_admissible is True,
        "repository_cartan": repository_cartan == TARGET_CARTAN,
        "expected_loewy_length": loewy_length == expected_loewy_length,
    }
    all_structural_checks = all(structural_checks.values())
    resolution = (
        bounded_simple_syzygy_screen(
            quotient,
            max_depth=args.max_depth,
            source_dimension_cap=args.source_dimension_cap,
            target_dimension_cap=args.target_dimension_cap,
        )
        if all_structural_checks
        else None
    )
    reduced = (
        quotient.groebner_basis.completely_reduced_basis()
        if dimension is not None
        else None
    )

    command = (
        "uv run python "
        "experiments/cartan-determinant-counterexample/"
        "rank-two-dimension19-3x1-targeted-gf2-python-qpa.py"
        f" --profile {args.profile} --orbit {args.orbit} --tail {args.tail}"
        f" --max-depth {args.max_depth}"
        f" --source-dimension-cap {args.source_dimension_cap}"
        f" --target-dimension-cap {args.target_dimension_cap}"
    )
    print(
        json.dumps(
            {
                "run": {
                    "date": datetime.now().astimezone().isoformat(),
                    "command": command,
                    "python": platform.python_version(),
                    "qpa_package": f"qpa-rust {version('qpa-rust')}",
                    "engine": "qpa Python binding to the source-faithful Rust port",
                },
                "conventions": {
                    "field": "GF(2)",
                    "module_side": "right modules",
                    "vertices": ["v0", "v1"],
                    "arrows": ["a:0->1", "b:0->1", "c:0->1", "y:1->0"],
                    "path_product": "left-to-right traversal",
                    "cartan_conversion": (
                        "transpose QPA row-projective matrix to repository "
                        "rows-targets/columns-projective-sources convention"
                    ),
                },
                "profile_index": args.profile,
                "graded_orbit_index": args.orbit,
                "canonical_tail_bits": args.tail,
                "profile_layers": profile["layers"],
                "homogeneous_signature": orbit["signature"],
                "tail_coordinates": serialized_slots,
                "supplied_relation_count": len(relations),
                "supplied_relations": relation_records,
                "dimension": dimension,
                "is_admissible": is_admissible,
                "repository_cartan": repository_cartan,
                "loewy_length": loewy_length,
                "expected_loewy_length": expected_loewy_length,
                "structural_checks": structural_checks,
                "all_structural_checks": all_structural_checks,
                "completely_reduced_relations": (
                    [str(relation) for relation in reduced.as_list]
                    if reduced is not None
                    else None
                ),
                "simple_syzygy_screen": resolution,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
