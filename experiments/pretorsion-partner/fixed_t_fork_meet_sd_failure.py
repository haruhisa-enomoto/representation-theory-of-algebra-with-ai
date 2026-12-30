#!/usr/bin/env python3
"""Fixed verifier for the fork-A3 fixed-T meet-SD failure."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data" / "pretorsion_residual_qpa.json"


def contains(mask: int, submask: int) -> bool:
    return mask & submask == submask


def join_in_closed_family(left: int, right: int, closed: set[int]) -> int:
    union = left | right
    upper = [item for item in closed if contains(item, union)]
    minimal = [
        item
        for item in upper
        if not any(other != item and contains(item, other) for other in upper)
    ]
    assert len(minimal) == 1
    return minimal[0]


def main() -> None:
    payload = json.loads(SOURCE.read_text(encoding="utf-8"))
    case = next(item for item in payload["cases"] if item["case"] == "A3_fork_hereditary")

    # Stored order: S3, S2, S1, M13, M12, P1.
    expected_dimensions = [
        [0, 0, 1],
        [0, 1, 0],
        [1, 0, 0],
        [1, 0, 1],
        [1, 1, 0],
        [1, 1, 1],
    ]
    assert [item["dimension_vector"] for item in case["modules"]] == expected_dimensions

    t_mask = 60  # add(S1,M13,M12,P1)
    partners = [pair for pair in case["pretorsion_pairs"] if pair["T_mask"] == t_mask]
    middles = {pair["overlap_mask"] for pair in partners}
    partner_by_middle = {pair["overlap_mask"]: pair["F_mask"] for pair in partners}
    assert len(partners) == len(middles) == 14
    assert 0 in middles

    a = 32  # add(P1)
    b = 8   # add(M13)
    c = 16  # add(M12)
    assert {a, b, c}.issubset(middles)

    meet_ab = a & b
    meet_ac = a & c
    join_bc = join_in_closed_family(b, c, middles)
    meet_a_join_bc = a & join_bc
    assert meet_ab == meet_ac == 0
    assert join_bc == 56  # add(M13,M12,P1)
    assert meet_a_join_bc == a != 0
    assert {
        partner_by_middle[0],
        partner_by_middle[a],
        partner_by_middle[b],
        partner_by_middle[c],
        partner_by_middle[join_bc],
    } == {3, 35, 11, 19, 59}

    # Vertexwise matrices for the diagonal monomorphism
    # P1 -> M12 direct-sum M13 over GF(2).
    map_at_vertices = {
        "1": [[1], [1]],
        "2": [[1]],
        "3": [[1]],
    }
    assert all(any(entry for row in matrix for entry in row) for matrix in map_at_vertices.values())
    # Arrow maps out of vertex 1 in the target are the two coordinate
    # projections, so both composites with [1,1]^T are [1], matching P1.
    assert (map_at_vertices["1"][0][0] % 2) == map_at_vertices["2"][0][0]
    assert (map_at_vertices["1"][1][0] % 2) == map_at_vertices["3"][0][0]

    result = {
        "schema": "fixed_t_fork_meet_sd_failure_v1",
        "date": "2026-07-12",
        "command": "bash tools/uv-run python experiments/pretorsion-partner/fixed_t_fork_meet_sd_failure.py",
        "conventions": {
            "field": "GF(2)",
            "quiver": "fork 1->2, 1->3",
            "stored_module_mask_order": ["S3", "S2", "S1", "M13", "M12", "P1"],
            "T_mask": t_mask,
        },
        "source": str(SOURCE.relative_to(ROOT)),
        "fixed_T_partner_count": len(partners),
        "witness_middle_masks": {"a_P1": a, "b_M13": b, "c_M12": c},
        "partner_F_masks": {
            "bottom": partner_by_middle[0],
            "a_P1": partner_by_middle[a],
            "b_M13": partner_by_middle[b],
            "c_M12": partner_by_middle[c],
            "b_join_c": partner_by_middle[join_bc],
        },
        "lattice_calculation": {
            "a_meet_b": meet_ab,
            "a_meet_c": meet_ac,
            "b_join_c": join_bc,
            "a_meet_b_join_c": meet_a_join_bc,
            "meet_semidistributivity_fails": True,
        },
        "diagonal_monomorphism_checked": True,
        "checks_passed": True,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
