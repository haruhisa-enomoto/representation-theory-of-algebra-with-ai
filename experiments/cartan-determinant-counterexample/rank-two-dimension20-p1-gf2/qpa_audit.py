#!/usr/bin/env python3
"""QPA structural audit and targeted cycle replay for the closed D20 P1 box."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
)
sys.path.insert(0, str(ROOT))
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_bipartite_qpa_quotient,
)
from lib.syzygy_cycles_qpa import (  # noqa: E402
    find_syzygy_summand_cycle,
)
from structural import parameter_values, relation_records  # noqa: E402


ARROWS = (2, 2)
NAMES = (("a", "b"), ("c", "d"))
def path_bits(start: int, word: str) -> int:
    encoded = tuple(
        NAMES[(start + index) % 2].index(letter)
        for index, letter in enumerate(word)
    )
    return 1 << bipartite_words(ARROWS, start, len(word)).index(encoded)


def relation_components(orbit, values):
    answer = []
    for row in relation_records(orbit, values):
        blocks = {}
        for word in row["leading"]:
            degree = len(word)
            blocks[degree] = blocks.get(degree, 0) ^ path_bits(
                row["start"], word
            )
        for name, word in row["tails"]:
            if values[name]:
                degree = len(word)
                blocks[degree] = blocks.get(degree, 0) ^ path_bits(
                    row["start"], word
                )
        answer.append(
            tuple(
                (row["start"], degree, bits)
                for degree, bits in sorted(blocks.items())
                if bits
            )
        )
    return tuple(answer)


def build_quotient(orbit, source_row, assignment):
    values = parameter_values(source_row, assignment)
    relations = relation_components(orbit, values)
    quotient = gf2_bipartite_qpa_quotient(
        relations,
        ARROWS,
        names_by_start=NAMES,
    )
    return quotient, relations


def structure(quotient):
    qpa_cartan = qpa.QuiverAlgebra.from_quotient_algebra(
        quotient
    ).cartan_matrix()
    result = {
        "dimension": int(quotient.dimension()),
        "is_admissible": bool(quotient.is_admissible),
        "loewy_length": int(quotient.loewy_length),
        "qpa_row_projective_cartan": qpa_cartan,
        "repository_cartan": [
            list(row) for row in zip(*qpa_cartan, strict=True)
        ],
    }
    expected = {
        "dimension": 20,
        "is_admissible": True,
        "loewy_length": 9,
        "qpa_row_projective_cartan": [[4, 5], [5, 6]],
        "repository_cartan": [[4, 5], [5, 6]],
    }
    if result != expected:
        raise RuntimeError(f"QPA structural check changed: {result}")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pbw", required=True, type=Path)
    parser.add_argument("--orbits", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started = time.perf_counter()
    pbw = json.loads(args.pbw.read_text())
    arrow_orbits = json.loads(args.orbits.read_text())
    pbw_by_orbit = {
        int(row["orbit"]): row for row in pbw["rows"]
    }
    structure_counts = Counter()
    structural_rows = []
    for source_row in pbw["rows"]:
        orbit = int(source_row["orbit"])
        for assignment in source_row["pbw_flat_assignments"]:
            quotient, _relations = build_quotient(
                orbit, source_row, assignment
            )
            checked = structure(quotient)
            structure_counts[
                (
                    checked["dimension"],
                    checked["loewy_length"],
                    tuple(map(tuple, checked["repository_cartan"])),
                )
            ] += 1
        structural_rows.append(
            {
                "orbit": orbit,
                "checked_assignments": len(
                    source_row["pbw_flat_assignments"]
                ),
            }
        )

    cycle_rows = []
    for orbit_row in arrow_orbits["rows"]:
        orbit = int(orbit_row["orbit"])
        source_row = pbw_by_orbit[orbit]
        for cover_row in orbit_row["cover_orbits"]:
            witness = cover_row["structural_witness"]
            if witness is None:
                raise RuntimeError("a cover orbit lost its structural witness")
            assignment = int(witness["assignment"])
            quotient, relations = build_quotient(
                orbit, source_row, assignment
            )
            checked = structure(quotient)
            direct = find_syzygy_summand_cycle(
                quotient,
                max_nodes=64,
                max_expansions=64,
            )
            opposite = None
            if direct.status != "cycle_certified":
                opposite = find_syzygy_summand_cycle(
                    quotient.opposite(),
                    max_nodes=64,
                    max_expansions=64,
                )
            if direct.status == "cycle_certified":
                side = "direct"
                certificate = direct
            elif (
                opposite is not None
                and opposite.status == "cycle_certified"
            ):
                side = "opposite"
                certificate = opposite
            else:
                raise RuntimeError(
                    "a top-socle cover witness lacks the targeted QPA cycle"
                )
            if not certificate.witness_edges_reverified_as_direct_summands:
                raise RuntimeError("QPA cycle edges were not reverified")
            cycle_rows.append(
                {
                    "homogeneous_orbit": orbit,
                    "cover_canonical_assignment": cover_row[
                        "canonical_assignment"
                    ],
                    "top_socle_witness_assignment": assignment,
                    "relation_components": [
                        [list(component) for component in relation]
                        for relation in relations
                    ],
                    "structure": checked,
                    "witness_side": side,
                    "cycle_certificate": certificate.to_dict(),
                }
            )
    cycle_lengths = Counter(
        row["cycle_certificate"]["cycle_length"]
        for row in cycle_rows
    )
    output = {
        "schema": "rank2-d20-p1-gf2-qpa-audit-v1",
        "status": "verified-computationally",
        "outcome": "exact_complete_infinite_global_dimension_closure",
        "scope": (
            "QPA structure for all 320 PBW-flat assignments and a "
            "reverified syzygy-summand cycle on one top-socle witness in "
            "each of the nine arrow-map cover orbits"
        ),
        "conventions": {
            "field": "GF(2)",
            "arrows_by_start": [list(row) for row in NAMES],
            "path_multiplication": "left-to-right",
            "qpa_module_side": "right modules",
            "qpa_cartan": "rows are indecomposable projectives",
            "repository_cartan": (
                "columns are indecomposable projective left modules"
            ),
        },
        "software": {
            "python": platform.python_version(),
            "qpa_python_binding_engine": (
                f"qpa-rust {version('qpa-rust')}"
            ),
        },
        "counts": {
            "qpa_structurally_checked_assignments": sum(
                row["checked_assignments"] for row in structural_rows
            ),
            "structural_signature_distribution": {
                (
                    f"dimension={key[0]},loewy={key[1]},"
                    f"cartan={key[2]}"
                ): value
                for key, value in sorted(structure_counts.items())
            },
            "top_socle_cover_orbits": len(cycle_rows),
            "qpa_cycle_certified_cover_witnesses": len(cycle_rows),
            "qpa_cycle_length_distribution": {
                str(key): value
                for key, value in sorted(cycle_lengths.items())
            },
            "final_qpa_residual_cover_orbits": 0,
        },
        "structural_rows": structural_rows,
        "cycle_rows": cycle_rows,
        "runtime_seconds": time.perf_counter() - started,
    }
    if (
        output["counts"]["qpa_structurally_checked_assignments"] != 320
        or len(cycle_rows) != 9
    ):
        raise RuntimeError("the exact QPA audit scope changed")
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "scope": output["scope"],
                "counts": output["counts"],
                "runtime_seconds": output["runtime_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
