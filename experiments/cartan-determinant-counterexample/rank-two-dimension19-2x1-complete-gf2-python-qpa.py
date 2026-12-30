#!/usr/bin/env python3
"""Complete all-tail QPA screen at dimension 19, direct arrows (2,1).

The exact homogeneous flag census makes profiles A and B empty and gives
graded ``GL(2,2)`` orbit counts ``2,1,2,3,37`` for profiles C through G.
Their redundant all-tail box has sizes ``16,4,4,12,37``, totaling 73
presentations before arrow-lift gauge and residual stabilizers.  Redundancy
is intentional: every filtered presentation over GF(2) with one of the
possible associated graded flags occurs in the box.
"""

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
DATA = (
    ROOT
    / "data"
    / "cartan-determinant-counterexample"
    / "rank-two-dimension19-2x1-graded-gf2.json"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
)

ARROWS = (2, 1)


def word_names(start: int, word: tuple[int, ...]) -> tuple[str, ...]:
    names = []
    vertex = start
    for index in word:
        names.append(("a", "b")[index] if vertex == 0 else "y")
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


def resolution_screen(quotient, max_depth: int = 3):
    records = []
    simples = quotient.simple_modules()
    for index, simple in enumerate(simples):
        current = simple
        syzygies = []
        recurrence = None
        termination = None
        for depth in range(1, max_depth + 1):
            current = current.first_syzygy()
            syzygies.append(
                {
                    "depth": depth,
                    "dimension_vector": list(current.dimension_vector),
                    "is_zero": current.is_zero,
                    "is_projective": current.is_projective,
                }
            )
            if current.is_zero or current.is_projective:
                termination = depth
                break
            if simple.is_direct_summand_of(current):
                recurrence = depth
                break
        records.append(
            {
                "simple": index,
                "root_simple_recurrence_depth": recurrence,
                "termination_depth": termination,
                "syzygies": syzygies,
            }
        )
    return records


def build_assignment(label, orbit_index, signature, tail_bits):
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    # Profiles C--F have cubic-to-quintic tails.  Profile D also has its
    # one quartic-to-sextic coordinate.  Profile G has no tail coordinates.
    tail_slots = []
    for start in (0, 1):
        target_basis = gf2_primal_representatives_dual_to(
            signature[4][start],
            len(bipartite_words(ARROWS, start, 5)),
        )
        for relation_index, _relation in enumerate(minimal[2][start]):
            for target in target_basis:
                tail_slots.append((3, start, relation_index, 5, target))
    if label == "D":
        target_basis = gf2_primal_representatives_dual_to(
            signature[5][1],
            len(bipartite_words(ARROWS, 1, 6)),
        )
        for relation_index, _relation in enumerate(minimal[3][1]):
            for target in target_basis:
                tail_slots.append((4, 1, relation_index, 6, target))
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(
            ["v0", "v1"],
            [("v0", "v1", "a"), ("v0", "v1", "b"), ("v1", "v0", "y")],
        ),
    )
    generators = {name: parent.generator(name) for name in ("a", "b", "y")}
    additions = {}
    for slot_index, slot in enumerate(tail_slots):
        if tail_bits >> slot_index & 1:
            key = slot[:3]
            additions.setdefault(key, []).append((slot[3], slot[4]))

    relations = []
    for degree in range(2, len(signature) + 1):
        for start in (0, 1):
            for relation_index, relation_bits in enumerate(minimal[degree - 1][start]):
                relation = vector_element(generators, start, degree, relation_bits)
                for target_degree, target_bits in additions.get(
                    (degree, start, relation_index), ()
                ):
                    relation = relation + vector_element(
                        generators,
                        start,
                        target_degree,
                        target_bits,
                    )
                relations.append(relation)

    quotient = parent.quotient(relations)
    dimension_value = quotient.dimension()
    dimension = int(dimension_value) if dimension_value is not None else None
    raw_cartan = (
        qpa.QuiverAlgebra.from_quotient_algebra(quotient).cartan_matrix()
        if dimension is not None
        else None
    )
    target = dimension == 19 and transpose(raw_cartan) == [[4, 3], [7, 5]]
    reduced_inhomogeneous = []
    resolutions = []
    if target:
        reduced = quotient.groebner_basis.completely_reduced_basis()
        reduced_inhomogeneous = [
            str(relation)
            for relation in reduced.as_list
            if len({int(path.length) for path, _ in relation.terms}) > 1
        ]
        resolutions = resolution_screen(quotient)
    return {
        "profile": label,
        "graded_orbit_index": orbit_index,
        "tail_coordinate_count": len(tail_slots),
        "tail_bits": tail_bits,
        "supplied_relation_count": len(relations),
        "dimension": dimension,
        "repository_cartan": transpose(raw_cartan) if raw_cartan else None,
        "target_dimension_and_cartan": target,
        "is_admissible": quotient.is_admissible if dimension is not None else None,
        "loewy_length": quotient.loewy_length if dimension is not None else None,
        "inhomogeneous_completely_reduced_relations": reduced_inhomogeneous,
        "simple_resolution_screen": resolutions,
    }


def main() -> None:
    started = time.monotonic()
    graded = json.loads(DATA.read_text(encoding="utf-8"))
    rows = []
    expected_assignments = 0
    for profile in graded["profiles"]:
        label = profile["profile"]
        if label not in "CDEFG":
            continue
        for orbit_index, serialized in enumerate(
            profile["orbit_representatives"], start=1
        ):
            signature = tuple(
                (
                    tuple(layer["h0_basis"]),
                    tuple(layer["h1_basis"]),
                )
                for layer in serialized
            )
            minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
            coordinate_count = sum(
                len(minimal[2][start]) * len(signature[4][start]) for start in (0, 1)
            )
            if label == "D":
                coordinate_count += len(minimal[3][1]) * len(signature[5][1])
            expected_assignments += 1 << coordinate_count
            for tail_bits in range(1 << coordinate_count):
                rows.append(
                    build_assignment(
                        label,
                        orbit_index,
                        signature,
                        tail_bits,
                    )
                )
    assert len(rows) == expected_assignments == 73
    graded_summary = {
        profile["profile"]: {
            "raw_homogeneous_flag_count": profile["raw_homogeneous_flag_count"],
            "arrow_change_orbit_count": profile["arrow_change_orbit_count"],
        }
        for profile in graded["profiles"]
    }
    assert graded_summary == {
        "A": {"raw_homogeneous_flag_count": 0, "arrow_change_orbit_count": 0},
        "B": {"raw_homogeneous_flag_count": 0, "arrow_change_orbit_count": 0},
        "C": {"raw_homogeneous_flag_count": 9, "arrow_change_orbit_count": 2},
        "D": {"raw_homogeneous_flag_count": 3, "arrow_change_orbit_count": 1},
        "E": {"raw_homogeneous_flag_count": 9, "arrow_change_orbit_count": 2},
        "F": {"raw_homogeneous_flag_count": 15, "arrow_change_orbit_count": 3},
        "G": {"raw_homogeneous_flag_count": 207, "arrow_change_orbit_count": 37},
    }
    profile_summary = {}
    for label in "CDEFG":
        profile_rows = [row for row in rows if row["profile"] == label]
        profile_summary[label] = {
            "assignment_count": len(profile_rows),
            "target_dimension_and_cartan_count": sum(
                row["target_dimension_and_cartan"] for row in profile_rows
            ),
            "some_root_simple_recurrence_count": sum(
                any(
                    simple["root_simple_recurrence_depth"] is not None
                    for simple in row["simple_resolution_screen"]
                )
                for row in profile_rows
            ),
            "S0_recurrence_count": sum(
                row["simple_resolution_screen"][0]["root_simple_recurrence_depth"]
                is not None
                for row in profile_rows
            ),
            "S1_recurrence_count": sum(
                row["simple_resolution_screen"][1]["root_simple_recurrence_depth"]
                is not None
                for row in profile_rows
            ),
            "both_simples_recur_count": sum(
                all(
                    simple["root_simple_recurrence_depth"] is not None
                    for simple in row["simple_resolution_screen"]
                )
                for row in profile_rows
            ),
        }
    print(
        json.dumps(
            {
                "run": {
                    "date": datetime.now().astimezone().isoformat(),
                    "command": (
                        "uv run python "
                        "experiments/cartan-determinant-counterexample/"
                        "rank-two-dimension19-2x1-complete-gf2-python-qpa.py "
                        "> data/cartan-determinant-counterexample/"
                        "rank-two-dimension19-2x1-complete-gf2.json"
                    ),
                    "python": platform.python_version(),
                    "qpa_package": f"qpa-rust {version('qpa-rust')}",
                    "engine": "qpa Python binding to the source-faithful Rust port",
                },
                "conventions": {
                    "field": "GF(2)",
                    "module_side": "right modules",
                    "vertices": ["v0", "v1"],
                    "arrows": ["a:0->1", "b:0->1", "y:1->0"],
                    "path_product": "left-to-right traversal",
                    "cartan_conversion": (
                        "transpose QPA row-projective matrix to repository "
                        "rows-targets/columns-projective-sources convention"
                    ),
                    "tail_scope": (
                        "all permitted cubic-to-quintic and "
                        "quartic-to-sextic maps on every canonical graded "
                        "GL(2,2) representative of profiles C through G"
                    ),
                },
                "field": "GF(2)",
                "direct_arrows": [2, 1],
                "homogeneous_flag_census": graded_summary,
                "profiles": ["C", "D", "E", "F", "G"],
                "profile_recurrence_summary": profile_summary,
                "graded_orbit_count": 45,
                "tail_assignment_count_before_gauge_or_stabilizer": len(rows),
                "target_dimension_and_cartan_count": sum(
                    row["target_dimension_and_cartan"] for row in rows
                ),
                "root_simple_recurrence_count": sum(
                    any(
                        simple["root_simple_recurrence_depth"] is not None
                        for simple in row["simple_resolution_screen"]
                    )
                    for row in rows
                    if row["target_dimension_and_cartan"]
                ),
                "termination_candidate_count": sum(
                    row["target_dimension_and_cartan"]
                    and all(
                        simple["termination_depth"] is not None
                        for simple in row["simple_resolution_screen"]
                    )
                    for row in rows
                ),
                "rows": rows,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
