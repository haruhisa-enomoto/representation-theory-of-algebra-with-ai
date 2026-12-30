#!/usr/bin/env python3
"""QPA audit of all structural residuals in the D21 P9 GF(2) cover."""

from __future__ import annotations

import json
import platform
import sys
import time
from collections import Counter
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_filtered_bipartite_qpa_quotient,
    gf2_filtered_relation_components,
    gf2_minimal_bipartite_relation_layers,
    gf2_span,
)
from lib.syzygy_cycles_qpa import (  # noqa: E402
    bounded_simple_syzygy_screen,
    find_syzygy_summand_cycle,
)


ARROWS = (2, 2)
ARROW_NAMES = (("a", "b"), ("c", "d"))
TARGET_CARTAN = ((3, 5), (5, 8))
HERE = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data/cartan-determinant-counterexample"
SOURCE = DATA_DIR / "rank-two-dimension21-p9-gf2-census.json"
OUTPUT = DATA_DIR / "rank-two-dimension21-p9-gf2-qpa-audit.json"


def deserialize_signature(serialized):
    return tuple(
        (
            tuple(int(value) for value in layer["h0_basis"]),
            tuple(int(value) for value in layer["h1_basis"]),
        )
        for layer in serialized
    )


def depth_six_witnesses(screen):
    answer = []
    for trace in screen["traces"]:
        row = next(
            (row for row in trace["rows"] if row["depth"] == 6),
            None,
        )
        if row is not None and not row["is_zero"]:
            answer.append(
                {
                    "simple_index": trace["simple_index"],
                    "dimension_vector": row["dimension_vector"],
                    "is_projective": row["is_projective"],
                }
            )
    return answer


def main():
    started = time.monotonic()
    census = json.loads(SOURCE.read_text())
    if census["counts"]["qpa_residual_gauge_cosets"] != 42:
        raise RuntimeError("P9 structural residual count changed")
    orbit_lookup = {
        row["homogeneous_orbit"]: row for row in census["orbit_rows"]
    }

    rows = []
    closures = Counter()
    for residual_index, residual in enumerate(
        census["residual_rows"],
        start=1,
    ):
        orbit_row = orbit_lookup[residual["homogeneous_orbit"]]
        signature = deserialize_signature(orbit_row["signature"])
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = gf2_bipartite_tail_slots(
            signature,
            minimal,
            ARROWS,
            relation_degrees=(2, 3),
        )
        gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
            signature,
            ARROWS,
            slots,
        )
        if list(gauge_basis) != orbit_row["gauge_basis"]:
            raise RuntimeError("QPA gauge reconstruction changed")
        tail = residual["canonical_tail"]
        constituents = sorted(tail ^ gauge for gauge in gf2_span(gauge_basis))
        cover = next(
            row
            for row in orbit_row["cover_rows"]
            if row["cover_index"] == residual["cover_index"]
        )
        if constituents != cover["constituent_tails"]:
            raise RuntimeError("QPA residual gauge coset changed")

        quotient = gf2_filtered_bipartite_qpa_quotient(
            minimal,
            slots,
            tail,
            ARROWS,
            names_by_start=ARROW_NAMES,
        )
        dimension_value = quotient.dimension()
        if dimension_value is None:
            raise RuntimeError("QPA did not certify finite dimension")
        algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
        cartan = tuple(
            tuple(int(value) for value in row)
            for row in algebra.cartan_matrix()
        )
        structure = {
            "dimension": int(dimension_value),
            "is_admissible": bool(quotient.is_admissible),
            "loewy_length": int(quotient.loewy_length),
            "qpa_row_projective_cartan": [list(row) for row in cartan],
            "repository_cartan": [
                [cartan[column][row] for column in range(2)]
                for row in range(2)
            ],
        }
        if (
            structure["dimension"] != 21
            or not structure["is_admissible"]
            or structure["loewy_length"] != 5
            or cartan != TARGET_CARTAN
        ):
            raise RuntimeError(f"unexpected QPA structure: {structure}")

        cycle = find_syzygy_summand_cycle(
            algebra,
            max_nodes=128,
            max_expansions=128,
        ).to_dict()
        bounded = None
        sixth = []
        if cycle["status"] == "cycle_certified":
            closure = "infinite_projective_dimension_cycle"
        else:
            bounded = bounded_simple_syzygy_screen(
                algebra,
                max_depth=6,
                source_dimension_cap=100_000,
                target_dimension_cap=100_000,
            )
            sixth = depth_six_witnesses(bounded)
            if bounded["status"] == "recurrence_certified":
                closure = "infinite_projective_dimension_recurrence"
            elif sixth:
                closure = "global_dimension_greater_than_5"
            elif bounded["status"] == "both_simples_terminated":
                closure = "candidate_global_dimension_at_most_5"
            else:
                closure = "unresolved_bound"
        closures[closure] += 1
        rows.append(
            {
                "residual_index": residual_index,
                **residual,
                "gauge_constituent_tails": constituents,
                "relation_components": [
                    [list(component) for component in relation]
                    for relation in gf2_filtered_relation_components(
                        minimal,
                        slots,
                        tail,
                    )
                ],
                "structure": structure,
                "syzygy_summand_cycle": cycle,
                "bounded_simple_syzygy_screen_depth_6": bounded,
                "nonzero_sixth_syzygy_witnesses": sixth,
                "closure": closure,
            }
        )

    unresolved_labels = {
        "candidate_global_dimension_at_most_5",
        "unresolved_bound",
    }
    output = {
        "schema": "rank-two-dimension21-p9-gf2-qpa-audit-v1",
        "status": "verified-computationally",
        "scope": (
            "all structural residual gauge classes in the exact P9 GF(2) "
            "sufficient cover"
        ),
        "source": str(SOURCE.relative_to(ROOT)),
        "software": {
            "python": platform.python_version(),
            "qpa_python_binding": str(Path(qpa.__file__).resolve()),
            "qpa_engine": "qpa-rust 0.1.0",
        },
        "conventions": {
            "field": "GF(2)",
            "arrows_by_start": [list(row) for row in ARROW_NAMES],
            "path_multiplication": "left-to-right",
            "qpa_module_side": "right modules",
            "qpa_cartan": "rows are indecomposable projectives",
            "repository_cartan": (
                "columns are indecomposable projective left modules"
            ),
            "target": "exclude global dimension at most 5",
        },
        "counts": {
            "input_structural_residual_gauge_classes": len(rows),
            "qpa_structurally_validated": len(rows),
            "closure_distribution": dict(sorted(closures.items())),
            "remaining_after_qpa": sum(
                row["closure"] in unresolved_labels for row in rows
            ),
            "cycle_length_distribution": {
                str(key): value
                for key, value in sorted(
                    Counter(
                        row["syzygy_summand_cycle"]["cycle_length"]
                        for row in rows
                        if row["syzygy_summand_cycle"]["status"]
                        == "cycle_certified"
                    ).items()
                )
            },
        },
        "rows": rows,
        "seconds": time.monotonic() - started,
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension21-p9-gf2/qpa_audit.py"
        ),
    }
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))
    print(f"wrote {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
