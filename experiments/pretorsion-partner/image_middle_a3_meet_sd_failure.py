#!/usr/bin/env python3
"""Fixed verifier for meet-semidistributivity failure in the A3 middle lattice."""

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


def interval_image(source: tuple[int, int], target: tuple[int, int]) -> tuple[int, int] | None:
    """Image for the right-module interval convention M[a,b] -> M[c,d]."""

    a, b = source
    c, d = target
    if c <= a <= d <= b:
        return (a, d)
    return None


def main() -> None:
    payload = json.loads(SOURCE.read_text(encoding="utf-8"))
    case = next(item for item in payload["cases"] if item["case"] == "A3_linear_hereditary")

    # Stored order: M[3,3], M[2,2], M[2,3], M[1,1], M[1,2], M[1,3].
    expected_dimensions = [
        [0, 0, 1],
        [0, 1, 0],
        [0, 1, 1],
        [1, 0, 0],
        [1, 1, 0],
        [1, 1, 1],
    ]
    assert [item["dimension_vector"] for item in case["modules"]] == expected_dimensions

    image_closed = {pair["overlap_mask"] for pair in case["pretorsion_pairs"]}
    assert len(image_closed) == 56

    a = 2   # add M[2,2]
    b = 4   # add M[2,3]
    c = 16  # add M[1,2]
    assert {a, b, c}.issubset(image_closed)

    meet_ab = a & b
    meet_ac = a & c
    join_bc = join_in_closed_family(b, c, image_closed)
    meet_a_join_bc = a & join_bc

    assert interval_image((2, 3), (1, 2)) == (2, 2)
    assert meet_ab == meet_ac == 0
    assert join_bc == 22  # add(M[2,2], M[2,3], M[1,2])
    assert meet_a_join_bc == a != 0

    result = {
        "schema": "image_middle_a3_meet_sd_failure_v1",
        "date": "2026-07-12",
        "command": "bash tools/uv-run python experiments/pretorsion-partner/image_middle_a3_meet_sd_failure.py",
        "conventions": {
            "field": "GF(2)",
            "quiver": "equioriented 1->2->3",
            "module_convention": "right-module intervals M[a,b]",
            "stored_module_mask_order": [
                "M[3,3]",
                "M[2,2]",
                "M[2,3]",
                "M[1,1]",
                "M[1,2]",
                "M[1,3]",
            ],
        },
        "source": str(SOURCE.relative_to(ROOT)),
        "image_closed_middle_count": len(image_closed),
        "witness_masks": {"a_M22": a, "b_M23": b, "c_M12": c},
        "image_map": {"source": "M[2,3]", "target": "M[1,2]", "image": "M[2,2]"},
        "lattice_calculation": {
            "a_meet_b": meet_ab,
            "a_meet_c": meet_ac,
            "b_join_c": join_bc,
            "a_meet_b_join_c": meet_a_join_bc,
            "meet_semidistributivity_fails": True,
        },
        "checks_passed": True,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
