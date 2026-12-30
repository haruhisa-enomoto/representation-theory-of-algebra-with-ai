#!/usr/bin/env python3
"""Complete the D20 (2,2)-P4/P6 binary box modulo exact arrow lifts."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from collections import Counter, deque
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_bipartite_qpa_quotient,
)
from lib.syzygy_cycles_qpa import (  # noqa: E402
    find_syzygy_summand_cycle,
)


ARROWS = (2, 2)
NAMES = (("a", "b"), ("c", "d"))
PARAMETER_ORDER = ("alpha", "beta", "A", "B", "C", "q", "s", "P")
EXPECTED_RESIDUALS = {
    (0, 0, 0, 0, 1, 0, 1, 1),
    (0, 0, 0, 0, 1, 1, 0, 1),
    (0, 0, 0, 0, 1, 1, 1, 0),
    (0, 0, 0, 0, 1, 1, 1, 1),
}


def tuple_from_row(row) -> tuple[int, ...]:
    free = row["free_parameters"]
    return tuple(int(free[name]) for name in PARAMETER_ORDER)


def arrow_lift_neighbors(row: tuple[int, ...]):
    """Images under the four exact binary unipotent arrow changes.

    They are respectively ``b -> b+aca``, ``d -> d+cac``,
    ``d -> d+cacac``, and ``b -> b+acaca``.  The nonlinear changes in
    ``C`` and ``P`` are retained.
    """

    alpha, beta, cap_a, cap_b, cap_c, q, s, cap_p = row
    return (
        (
            alpha,
            beta ^ 1,
            cap_a,
            cap_b,
            cap_c ^ alpha,
            q,
            s ^ 1,
            cap_p,
        ),
        (
            alpha ^ 1,
            beta,
            cap_a,
            cap_b,
            cap_c ^ beta,
            q,
            s,
            cap_p ^ q,
        ),
        (
            alpha,
            beta,
            cap_a ^ 1,
            cap_b,
            cap_c,
            q,
            s,
            cap_p,
        ),
        (
            alpha,
            beta,
            cap_a,
            cap_b ^ 1,
            cap_c,
            q,
            s,
            cap_p ^ 1,
        ),
    )


def arrow_lift_orbits(rows_by_tuple):
    unseen = set(rows_by_tuple)
    answer = []
    while unseen:
        root = min(unseen)
        orbit = {root}
        queue = deque((root,))
        while queue:
            source = queue.popleft()
            for target in arrow_lift_neighbors(source):
                if target not in rows_by_tuple:
                    raise RuntimeError("an arrow lift left the PBW-flat locus")
                if target not in orbit:
                    orbit.add(target)
                    queue.append(target)
        unseen.difference_update(orbit)
        answer.append(tuple(sorted(orbit)))
    return tuple(sorted(answer, key=lambda orbit: orbit[0]))


def path_bit(start: int, word: str) -> int:
    encoded = tuple(
        NAMES[(start + index) % 2].index(letter)
        for index, letter in enumerate(word)
    )
    words = bipartite_words(ARROWS, start, len(word))
    return 1 << words.index(encoded)


def relation(start: int, leading: str, *tails):
    return tuple(
        [(start, len(leading), path_bit(start, leading))]
        + [
            (start, len(word), path_bit(start, word))
            for coefficient, word in tails
            if coefficient
        ]
    )


def relation_components(row: tuple[int, ...]):
    alpha, beta, cap_a, cap_b, cap_c, q, s, cap_p = row
    gamma = 0
    p = beta
    r = 0
    cap_r = alpha * (beta ^ s)
    return (
        relation(
            0,
            "ad",
            (alpha, "acac"),
            (cap_a, "acacac"),
        ),
        relation(
            0,
            "bc",
            (beta, "acac"),
            (cap_b, "acacac"),
        ),
        relation(
            0,
            "bd",
            (gamma, "acac"),
            (cap_c, "acacac"),
        ),
        relation(
            1,
            "cb",
            (p, "caca"),
            (q, "daca"),
            (cap_p, "cacaca"),
        ),
        relation(
            1,
            "db",
            (r, "caca"),
            (s, "daca"),
            (cap_r, "cacaca"),
        ),
        relation(1, "dacac"),
        relation(1, "cacacac"),
    )


def orbit_screen(orbit, rows_by_tuple):
    source_rows = [rows_by_tuple[row] for row in orbit]
    top = next(
        (row for row in source_rows if int(row["top_side_mask"]) != 0),
        None,
    )
    positive = next(
        (row for row in source_rows if row["positive_weight"] is not None),
        None,
    )
    guard = next(
        (row for row in source_rows if row["guard_length"] is not None),
        None,
    )
    if top is not None:
        status = "closed_by_top_socle_after_arrow_lift"
        witness = {
            "parameters": list(tuple_from_row(top)),
            "test_dimensions": top["top_test_dimensions"],
            "side_mask": top["top_side_mask"],
        }
    elif positive is not None:
        status = "closed_by_positive_grading_after_arrow_lift"
        witness = {
            "parameters": list(tuple_from_row(positive)),
            "positive_weight": positive["positive_weight"],
        }
    elif guard is not None:
        status = "closed_by_saorin_guard_after_arrow_lift"
        witness = {
            "parameters": list(tuple_from_row(guard)),
            "guard_length": guard["guard_length"],
        }
    else:
        status = "qpa_residual"
        witness = None
    return {
        "canonical_parameters": list(orbit[0]),
        "orbit_size": len(orbit),
        "status_before_qpa": status,
        "structural_witness": witness,
    }


def qpa_screen(parameters, max_nodes: int, max_expansions: int):
    started = time.perf_counter()
    relations = relation_components(parameters)
    quotient = gf2_bipartite_qpa_quotient(
        relations,
        ARROWS,
        names_by_start=NAMES,
    )
    qpa_cartan = qpa.QuiverAlgebra.from_quotient_algebra(
        quotient
    ).cartan_matrix()
    structural = {
        "dimension": int(quotient.dimension()),
        "is_admissible": bool(quotient.is_admissible),
        "loewy_length": int(quotient.loewy_length),
        "qpa_row_projective_cartan": qpa_cartan,
        "repository_cartan": [
            list(row) for row in zip(*qpa_cartan, strict=True)
        ],
    }
    if structural != {
        "dimension": 20,
        "is_admissible": True,
        "loewy_length": 8,
        "qpa_row_projective_cartan": [[4, 5], [5, 6]],
        "repository_cartan": [[4, 5], [5, 6]],
    }:
        raise RuntimeError(f"QPA structural check changed: {structural}")
    certificate = find_syzygy_summand_cycle(
        quotient,
        max_nodes=max_nodes,
        max_expansions=max_expansions,
    )
    if (
        certificate.status != "cycle_certified"
        or not certificate.witness_edges_reverified_as_direct_summands
    ):
        raise RuntimeError(
            "a binary residual lacks a reverified QPA syzygy cycle"
        )
    return {
        "canonical_parameters": list(parameters),
        "relation_components": [
            [list(component) for component in relation_row]
            for relation_row in relations
        ],
        "structure": structural,
        "status": "infinite_global_dimension_certified",
        "witness_side": "direct",
        "cycle_certificate": certificate.to_dict(),
        "runtime_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--structural", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--max-nodes", type=int, default=64)
    parser.add_argument("--max-expansions", type=int, default=64)
    args = parser.parse_args()
    if min(args.max_nodes, args.max_expansions) < 1:
        parser.error("cycle-search bounds must be positive")

    started = time.perf_counter()
    source = json.loads(args.structural.read_text())
    rows_by_tuple = {
        tuple_from_row(row): row for row in source["rows"]
    }
    if len(rows_by_tuple) != 256:
        raise RuntimeError("the PBW-flat binary parameter box changed")
    orbits = arrow_lift_orbits(rows_by_tuple)
    orbit_rows = [
        orbit_screen(orbit, rows_by_tuple) for orbit in orbits
    ]
    status_counts = Counter(
        row["status_before_qpa"] for row in orbit_rows
    )
    residuals = {
        tuple(row["canonical_parameters"])
        for row in orbit_rows
        if row["status_before_qpa"] == "qpa_residual"
    }
    if (
        len(orbits) != 16
        or {len(orbit) for orbit in orbits} != {16}
        or status_counts
        != {
            "closed_by_top_socle_after_arrow_lift": 10,
            "closed_by_positive_grading_after_arrow_lift": 2,
            "qpa_residual": 4,
        }
        or residuals != EXPECTED_RESIDUALS
    ):
        raise RuntimeError(
            "the exact arrow-orbit or structural frontier changed"
        )
    qpa_rows = [
        qpa_screen(row, args.max_nodes, args.max_expansions)
        for row in sorted(residuals)
    ]
    cycle_lengths = Counter(
        row["cycle_certificate"]["cycle_length"] for row in qpa_rows
    )
    output = {
        "schema": "rank2-d20-p4-p6-gf2-complete-v1",
        "status": "verified-computationally",
        "outcome": "exact_complete_infinite_global_dimension_closure",
        "scope": (
            "the complete GF(2) filtered presentation box for the unique "
            "homogeneous D20 direct-(2,2)-P4 flag; P6 follows by opposition"
        ),
        "conventions": {
            "field": "GF(2)",
            "arrow_counts": [2, 2],
            "arrows_by_start": [list(row) for row in NAMES],
            "path_multiplication": "left-to-right",
            "module_side_for_qpa_cycles": "QPA right modules",
            "qpa_cartan_convention": "rows are indecomposable projectives",
            "repository_cartan_convention": (
                "columns are indecomposable projective left modules"
            ),
            "P6_reduction": (
                "P6 is the opposite profile of P4 and global dimension "
                "is invariant under opposition"
            ),
        },
        "software": {
            "python": platform.python_version(),
            "qpa_python_binding_engine": (
                f"qpa-rust {version('qpa-rust')}"
            ),
        },
        "counts": {
            "pbw_flat_coefficient_assignments": 256,
            "explicit_arrow_lift_subgroup_orbits": 16,
            "explicit_arrow_lift_subgroup_orbit_sizes": {"16": 16},
            "closed_by_top_socle_orbits": 10,
            "closed_by_positive_grading_orbits": 2,
            "qpa_residual_orbits": 4,
            "qpa_cycle_certified_orbits": 4,
            "final_residual_orbits": 0,
            "qpa_cycle_length_distribution": {
                str(key): value
                for key, value in sorted(cycle_lengths.items())
            },
        },
        "explicit_arrow_lift_subgroup": {
            "b_to_b_plus_aca": (
                "beta,s toggle; C toggles by alpha"
            ),
            "d_to_d_plus_cac": (
                "alpha toggles; C toggles by beta; P toggles by q"
            ),
            "d_to_d_plus_cacac": "A toggles",
            "b_to_b_plus_acaca": "B and P toggle together",
        },
        "orbits": orbit_rows,
        "qpa_residual_certificates": qpa_rows,
        "runtime_seconds": time.perf_counter() - started,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "status": output["status"],
                "outcome": output["outcome"],
                "scope": output["scope"],
                "counts": output["counts"],
                "runtime_seconds": output["runtime_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
