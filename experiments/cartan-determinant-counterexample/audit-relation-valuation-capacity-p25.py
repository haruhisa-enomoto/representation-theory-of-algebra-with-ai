#!/usr/bin/env python3
"""Audit the rank-two relation-valuation capacity screen on D23/P25."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from collections import Counter
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    deserialize_bipartite_signature,
    gf2_component_relation_socle_recurrence_certificate,
    gf2_minimal_bipartite_relation_layers,
    gf2_multi_filtered_relation_components,
    gf2_same_parity_tail_slots,
    gf2_subspace_count,
    gf2_universal_bipartite_next,
    rank_two_partial_relation_valuation_capacity_certificate,
)


SOURCE = (
    ROOT
    / "data/cartan-determinant-counterexample"
    / "rank-two-dimension23-p25-gf2-homogeneous.json"
)
ARROWS = (3, 2)
LAYERS = ((3, 2), (2, 4), (4, 2), (0, 4))
LOEWY_LENGTH = 5


def _exact_rank_map(certificate) -> dict[tuple[str, int, int], int]:
    return {
        (
            block.module_side,
            block.syzygy_simple,
            block.summand_simple,
        ): block.recurrence_rank
        for block in certificate.blocks
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    started = time.perf_counter()
    source = json.loads(SOURCE.read_text())
    rows = source.get("terminal_representatives")
    if not (
        source.get("schema") == "rank-two-dimension23-p25-gf2-homogeneous-v1"
        and source.get("field") == "GF(2)"
        and source.get("arrow_counts") == list(ARROWS)
        and source.get("target_layers") == [list(layer) for layer in LAYERS]
        and isinstance(rows, list)
        and len(rows) == 1_387
    ):
        raise RuntimeError("the durable D23/P25 homogeneous cover changed")

    tail_slot_distribution: Counter[int] = Counter()
    cycle_edge_distribution: Counter[str] = Counter()
    forced_floor_distribution: Counter[int] = Counter()
    exact_self_rank_distribution: Counter[tuple[int, int]] = Counter()
    positive_orbits = 0
    covered_raw_tails = 0
    floor_comparisons = 0
    floor_violations = []
    terminal_rows_by_degree_three_prefix = defaultdict(list)

    for expected_orbit, row in enumerate(rows, start=1):
        if not (
            isinstance(row, dict)
            and row.get("homogeneous_orbit") == expected_orbit
            and isinstance(row.get("signature"), list)
        ):
            raise RuntimeError("the durable homogeneous orbit order changed")
        source_signature = deserialize_bipartite_signature(row["signature"])
        terminal_rows_by_degree_three_prefix[source_signature[:3]].append(row)
        signature = (*source_signature, ((), ()))
        minimal = gf2_minimal_bipartite_relation_layers(
            signature,
            ARROWS,
        )
        relation_counts = tuple((len(layer[0]), len(layer[1])) for layer in minimal)
        if row.get("minimal_relation_dimensions") != [
            list(layer) for layer in relation_counts
        ]:
            raise RuntimeError(
                f"orbit {expected_orbit} minimal-relation dimensions changed"
            )
        slots = gf2_same_parity_tail_slots(signature, minimal, ARROWS)
        if row.get("tail_slot_dimension") != len(slots):
            raise RuntimeError(f"orbit {expected_orbit} tail-slot dimension changed")
        tail_slot_distribution[len(slots)] += 1

        certified_relation_counts = relation_counts[:2]
        capacity = rank_two_partial_relation_valuation_capacity_certificate(
            LAYERS,
            certified_relation_counts,
        )
        if not capacity.closes_all_completions:
            continue
        positive_orbits += 1
        covered_raw_tails += 1 << len(slots)
        cycle_edge_distribution[
            json.dumps(
                {
                    "right": [
                        list(edge) for edge in sorted(capacity.side_edges("right"))
                    ],
                    "left": [
                        list(edge) for edge in sorted(capacity.side_edges("left"))
                    ],
                },
                sort_keys=True,
            )
        ] += 1

        relations = gf2_multi_filtered_relation_components(
            minimal,
            (),
            0,
        )
        exact = gf2_component_relation_socle_recurrence_certificate(
            relations,
            ARROWS,
            loewy_length=LOEWY_LENGTH,
            search_phase="defining-relation-section",
        )
        exact_ranks = _exact_rank_map(exact)
        exact_self_rank_distribution[
            (
                exact_ranks.get(("left", 1, 1), 0),
                exact_ranks.get(("right", 1, 1), 0),
            )
        ] += 1
        for block in capacity.blocks:
            if not block.forces_recurrence:
                continue
            forced_floor_distribution[block.recurrence_rank_floor] += 1
            floor_comparisons += 1
            key = (
                block.module_side,
                block.syzygy_simple,
                block.summand_simple,
            )
            exact_rank = exact_ranks.get(key, 0)
            if exact_rank < block.recurrence_rank_floor:
                floor_violations.append(
                    {
                        "homogeneous_orbit": expected_orbit,
                        "block": list(key),
                        "capacity_floor": block.recurrence_rank_floor,
                        "exact_rank": exact_rank,
                    }
                )

    if floor_violations:
        raise RuntimeError(
            f"{len(floor_violations)} exact rank comparisons violated capacity"
        )

    stages = source.get("stages")
    if not isinstance(stages, list):
        raise RuntimeError("the durable homogeneous-cover stages changed")
    degree_four_stage = next(
        (
            stage
            for stage in stages
            if isinstance(stage, dict) and stage.get("degree") == 4
        ),
        None,
    )
    if not (
        isinstance(degree_four_stage, dict)
        and degree_four_stage.get("flag_orbit_count") == len(rows)
        and degree_four_stage.get("raw_flag_count")
        == source.get("terminal_raw_flag_count")
        and degree_four_stage.get("representative_parent_orbits") == 906
        and degree_four_stage.get("local_choice_count_distribution")
        == {"0": 413, "1": 486, "651": 7}
    ):
        raise RuntimeError("the durable degree-four stage metadata changed")

    partial_cycle_edge_distribution: Counter[str] = Counter()
    partial_known_relation_count_distribution: Counter[str] = Counter()
    partial_universal_dimension_distribution: Counter[str] = Counter()
    partial_forced_floor_distribution: Counter[int] = Counter()
    partial_closed_parent_orbits = 0
    partial_avoided_representative_extensions = 0
    partial_avoided_raw_extensions = 0
    partial_parent_raw_weight_distribution: Counter[int] = Counter()
    target = LAYERS[3]
    for prefix, descendants in terminal_rows_by_degree_three_prefix.items():
        universal = gf2_universal_bipartite_next(
            prefix[-1],
            ARROWS,
            3,
        )
        universal_dimensions = tuple(map(len, universal))
        if any(target[index] > universal_dimensions[index] for index in (0, 1)):
            raise RuntimeError("a represented degree-three prefix is infeasible")
        child_extensions = gf2_subspace_count(
            universal_dimensions[0], target[0]
        ) * gf2_subspace_count(universal_dimensions[1], target[1])
        prior_minimal = gf2_minimal_bipartite_relation_layers(prefix, ARROWS)
        known_relation_counts = tuple(
            (len(layer[0]), len(layer[1]))
            for layer in prior_minimal[:2]
        )
        capacity = rank_two_partial_relation_valuation_capacity_certificate(
            LAYERS,
            known_relation_counts,
        )
        if not capacity.closes_all_completions:
            continue

        descendant_raw_weight = sum(
            int(row["homogeneous_orbit_size"]) for row in descendants
        )
        if descendant_raw_weight % child_extensions:
            raise RuntimeError(
                "terminal descendants do not form whole raw prefix fibers"
            )
        parent_raw_weight = descendant_raw_weight // child_extensions
        partial_closed_parent_orbits += 1
        partial_avoided_representative_extensions += child_extensions
        partial_avoided_raw_extensions += descendant_raw_weight
        partial_parent_raw_weight_distribution[parent_raw_weight] += 1
        partial_universal_dimension_distribution[
            ",".join(map(str, universal_dimensions))
        ] += 1
        partial_known_relation_count_distribution[
            json.dumps(known_relation_counts)
        ] += 1
        partial_cycle_edge_distribution[
            json.dumps(
                {
                    "right": [
                        list(edge) for edge in sorted(capacity.side_edges("right"))
                    ],
                    "left": [
                        list(edge) for edge in sorted(capacity.side_edges("left"))
                    ],
                },
                sort_keys=True,
            )
        ] += 1
        for block in capacity.blocks:
            if block.forces_recurrence:
                partial_forced_floor_distribution[block.recurrence_rank_floor] += 1

    if len(terminal_rows_by_degree_three_prefix) != 493:
        raise RuntimeError("the partial-prefix capacity census changed")

    result = {
        "schema": "rank-two-relation-valuation-capacity-p25-audit-v3",
        "status": "verified-computationally",
        "scope": {
            "source": str(SOURCE.relative_to(ROOT)),
            "source_schema": source["schema"],
            "profile": "D23-S008-(3,2)-P25",
            "field": "GF(2)",
            "cartan": [[3, 4], [7, 9]],
            "arrows": list(ARROWS),
            "radical_layers": [list(layer) for layer in LAYERS],
            "loewy_length": LOEWY_LENGTH,
            "homogeneous_orbits": len(rows),
            "module_sides": ["right", "left"],
            "path_multiplication": "left-to-right",
            "relation_count_scope": "degree-two-minimal-section-only",
        },
        "counts": {
            "capacity_closed_homogeneous_orbits": positive_orbits,
            "capacity_open_homogeneous_orbits": len(rows) - positive_orbits,
            "capacity_closed_raw_tail_assignments": covered_raw_tails,
            "exact_rank_floor_comparisons": floor_comparisons,
            "exact_rank_floor_violations": len(floor_violations),
            "degree_three_parent_orbits": 906,
            "degree_three_infeasible_parent_orbits": 413,
            "degree_three_extendable_parent_orbits": len(
                terminal_rows_by_degree_three_prefix
            ),
            "partial_capacity_closed_parent_orbits": (partial_closed_parent_orbits),
            "partial_capacity_open_extendable_parent_orbits": (
                len(terminal_rows_by_degree_three_prefix) - partial_closed_parent_orbits
            ),
            "partial_capacity_avoided_representative_child_extensions": (
                partial_avoided_representative_extensions
            ),
            "partial_capacity_avoided_raw_child_extensions": (
                partial_avoided_raw_extensions
            ),
        },
        "distributions": {
            "tail_slot_dimension": {
                str(key): value for key, value in sorted(tail_slot_distribution.items())
            },
            "capacity_cycle_edges": {
                key: value for key, value in sorted(cycle_edge_distribution.items())
            },
            "capacity_forced_recurrence_rank_floor": {
                str(key): value
                for key, value in sorted(forced_floor_distribution.items())
            },
            "zero_tail_exact_left_right_self_rank": {
                f"{left},{right}": value
                for (left, right), value in sorted(exact_self_rank_distribution.items())
            },
            "partial_capacity_cycle_edges": {
                key: value
                for key, value in sorted(partial_cycle_edge_distribution.items())
            },
            "partial_capacity_known_relation_counts": {
                key: value
                for key, value in sorted(
                    partial_known_relation_count_distribution.items()
                )
            },
            "partial_capacity_universal_dimensions": dict(
                sorted(partial_universal_dimension_distribution.items())
            ),
            "partial_capacity_parent_raw_weight": {
                str(key): value
                for key, value in sorted(partial_parent_raw_weight_distribution.items())
            },
            "partial_capacity_forced_recurrence_rank_floor": {
                str(key): value
                for key, value in sorted(partial_forced_floor_distribution.items())
            },
        },
        "audit": {
            "comparison": (
                "each positive capacity recurrence-rank floor is at most "
                "the matching exact GF(2) zero-tail defining-section rank"
            ),
            "violations": floor_violations,
            "interpretation": (
                "the exact GF(2) comparison audits the implementation and "
                "orientation; the arbitrary-field theorem is proved separately"
            ),
            "partial_prefix_comparison": (
                "the degree-three prefixes are reconstructed by truncating "
                "the complete terminal cover; the terminal descendant weights "
                "audit the local child-choice and raw-flag savings"
            ),
        },
        "software": {
            "python": platform.python_version(),
            "library_boundary": "lib.cartan_rank_two Python API",
        },
        "seconds": time.perf_counter() - started,
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "audit-relation-valuation-capacity-p25.py "
            "--output data/cartan-determinant-counterexample/"
            "rank-two-relation-valuation-capacity-p25-audit.json"
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
