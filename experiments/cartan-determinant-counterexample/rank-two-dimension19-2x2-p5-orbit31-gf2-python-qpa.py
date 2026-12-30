#!/usr/bin/env python3
"""Run the unique P5 nongraded residual through QPA over GF(2)."""

from __future__ import annotations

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
    / "rank-two-dimension19-2x2-p5-homogeneous-gf2.json"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
)


ARROWS = (2, 2)
X_NAMES = ("a", "b")
Y_NAMES = ("y", "z")
TARGET_CARTAN = [[4, 3], [7, 5]]
TARGET_LAYERS = ((2, 2), (3, 3), (5, 1), (0, 1))
PROFILE = "P5"
GRADED_ORBIT_INDEX = 31
TAIL_BITS = 1


def word_names(start: int, word: tuple[int, ...]) -> tuple[str, ...]:
    names = []
    vertex = start
    for index in word:
        names.append(X_NAMES[index] if vertex == 0 else Y_NAMES[index])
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
                    for target in target_basis:
                        slots.append(
                            (
                                degree,
                                start,
                                relation_index,
                                target_degree,
                                target,
                            )
                        )
    return slots


def resolution_until_decided(quotient, max_depth: int = 6):
    traces = []
    recurrence = None
    for simple_index, simple in enumerate(quotient.simple_modules()):
        chain = [simple]
        rows = []
        status = "depth_bound"
        for depth in range(1, max_depth + 1):
            current = chain[-1].first_syzygy()
            row = {
                "depth": depth,
                "dimension_vector": [
                    int(value) for value in current.dimension_vector
                ],
                "is_zero": bool(current.is_zero),
                "is_projective": bool(current.is_projective),
                "earlier_syzygy_summands": [],
            }
            rows.append(row)
            if current.is_zero or current.is_projective:
                status = "terminated"
                break
            for source_depth, earlier in enumerate(chain):
                if earlier.is_direct_summand_of(current):
                    row["earlier_syzygy_summands"].append(source_depth)
                    recurrence = {
                        "simple_index": simple_index,
                        "source_depth": source_depth,
                        "target_depth": depth,
                        "source_dimension_vector": [
                            int(value) for value in earlier.dimension_vector
                        ],
                        "target_dimension_vector": row["dimension_vector"],
                        "qpa_direct_summand_test": True,
                    }
                    status = "recurrence_certified"
                    break
            chain.append(current)
            if recurrence is not None:
                break
        traces.append(
            {
                "simple_index": simple_index,
                "status": status,
                "rows": rows,
            }
        )
        if recurrence is not None:
            break
    both_terminated = len(traces) == 2 and all(
        trace["status"] == "terminated" for trace in traces
    )
    return {
        "status": (
            "recurrence_certified"
            if recurrence is not None
            else "both_simples_terminated"
            if both_terminated
            else "bounded_unresolved"
        ),
        "recurrence": recurrence,
        "traces": traces,
    }


def main() -> None:
    started = time.monotonic()
    homogeneous = json.loads(
        HOMOGENEOUS_DATA.read_text(encoding="utf-8")
    )
    profile = next(
        row for row in homogeneous["profiles"] if row["profile"] == PROFILE
    )
    serialized = profile["orbit_representatives"][GRADED_ORBIT_INDEX - 1]
    signature = tuple(
        (
            tuple(layer["h0_basis"]),
            tuple(layer["h1_basis"]),
        )
        for layer in serialized
    )
    assert tuple((len(h0), len(h1)) for h0, h1 in signature) == TARGET_LAYERS
    # The first zero quotient layer supplies the truncating minimal relations.
    signature = (*signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = tail_slots(signature, minimal)
    assert len(slots) == 1
    assert slots[0][:4] == (2, 1, 0, 4)

    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(
            ["v0", "v1"],
            [
                ("v0", "v1", "a"),
                ("v0", "v1", "b"),
                ("v1", "v0", "y"),
                ("v1", "v0", "z"),
            ],
        ),
    )
    generators = {name: parent.generator(name) for name in (*X_NAMES, *Y_NAMES)}
    additions = {slots[0][:3]: [(slots[0][3], slots[0][4])]}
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
    raw_cartan = (
        qpa.QuiverAlgebra.from_quotient_algebra(quotient).cartan_matrix()
        if dimension is not None and quotient.is_admissible
        else None
    )
    repository_cartan = transpose(raw_cartan) if raw_cartan else None
    target = (
        dimension == 19
        and repository_cartan == TARGET_CARTAN
        and quotient.is_admissible
    )
    resolution = resolution_until_decided(quotient) if target else None
    reduced = (
        quotient.groebner_basis.completely_reduced_basis()
        if dimension is not None
        else None
    )
    output = {
        "run": {
            "date": datetime.now().astimezone().isoformat(),
            "command": (
                "uv run python experiments/cartan-determinant-counterexample/"
                "rank-two-dimension19-2x2-p5-orbit31-gf2-python-qpa.py "
                "> data/cartan-determinant-counterexample/"
                "rank-two-dimension19-2x2-p5-orbit31-gf2-python-qpa.json"
            ),
            "python": platform.python_version(),
            "qpa_package": f"qpa-rust {version('qpa-rust')}",
            "engine": "qpa Python binding to the source-faithful Rust port",
            "homogeneous_input": str(HOMOGENEOUS_DATA.relative_to(ROOT)),
        },
        "conventions": {
            "field": "GF(2)",
            "module_side": "right modules",
            "vertices": ["v0", "v1"],
            "arrows": ["a:0->1", "b:0->1", "y:1->0", "z:1->0"],
            "path_product": "left-to-right traversal",
            "cartan_conversion": (
                "transpose QPA row-projective matrix to repository "
                "rows-targets/columns-projective-sources convention"
            ),
        },
        "profile": PROFILE,
        "graded_orbit_index": GRADED_ORBIT_INDEX,
        "tail_bits": TAIL_BITS,
        "profile_layers": [list(layer) for layer in TARGET_LAYERS],
        "tail_slot": {
            "leading_degree": slots[0][0],
            "start": slots[0][1],
            "relation_index": slots[0][2],
            "target_degree": slots[0][3],
            "target_bits": slots[0][4],
        },
        "supplied_relation_count": len(relations),
        "supplied_relations": relation_records,
        "dimension": dimension,
        "repository_cartan": repository_cartan,
        "target_dimension_cartan_and_admissibility": target,
        "is_admissible": (
            bool(quotient.is_admissible) if dimension is not None else None
        ),
        "loewy_length": (
            int(quotient.loewy_length) if dimension is not None else None
        ),
        "completely_reduced_relations": (
            [str(relation) for relation in reduced.as_list]
            if reduced is not None
            else None
        ),
        "simple_resolution": resolution,
        "elapsed_seconds": time.monotonic() - started,
    }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
