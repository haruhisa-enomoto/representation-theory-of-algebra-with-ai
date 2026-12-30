#!/usr/bin/env python3
"""Fixed verifier for the A2 stable-quotient overcount witness."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data" / "pretorsion_residual_qpa.json"


def hom_dim(source: tuple[int, int], target: tuple[int, int]) -> int:
    """Hom dimension for equioriented interval modules M[a,b] -> M[c,d]."""
    a, b = source
    c, d = target
    return int(c <= a <= d <= b)


def main() -> None:
    payload = json.loads(SOURCE.read_text(encoding="utf-8"))
    case = next(item for item in payload["cases"] if item["case"] == "A2_hereditary")

    # Stored QPA order: S2, S1, P1; hence masks 1, 2, 4.
    expected_dimensions = [[0, 1], [1, 0], [1, 1]]
    actual_dimensions = [item["dimension_vector"] for item in case["modules"]]
    assert actual_dimensions == expected_dimensions

    z_mask = 4
    fiber = [
        pair for pair in case["pretorsion_pairs"] if pair["overlap_mask"] == z_mask
    ]
    assert len(fiber) == 1
    assert fiber[0]["T_mask"] == 6  # add(S1,P1)
    assert fiber[0]["F_mask"] == 5  # add(S2,P1)

    s1 = (1, 1)
    s2 = (2, 2)
    p1 = (1, 2)
    survivors = [s1, s2]

    original_hom = [[hom_dim(x, y) for y in survivors] for x in survivors]
    assert original_hom == [[1, 0], [0, 1]]

    # S2 -> P1 -> S1 is the only pair of nonzero legs, but its composite is
    # zero (the original S2 -> S1 Hom space vanishes).  Thus no nonzero
    # surviving Hom factors through P1.
    factor_through_p1_nonzero = [
        [
            bool(hom_dim(x, p1) and hom_dim(p1, y) and hom_dim(x, y))
            for y in survivors
        ]
        for x in survivors
    ]
    assert factor_through_p1_nonzero == [[False, False], [False, False]]
    stable_hom = original_hom

    # An additive category with two orthogonal objects with division endomorphism
    # rings GF(2) is mod(GF(2) x GF(2)); every subset of the two simples is a
    # torsion class.
    quotient_torsion_count = 2 ** len(survivors)
    assert quotient_torsion_count == 4

    result = {
        "schema": "stable_quotient_a2_strict_v1",
        "date": "2026-07-12",
        "command": "bash tools/uv-run python experiments/pretorsion-partner/stable_quotient_a2_strict.py",
        "conventions": {
            "field": "GF(2)",
            "algebra": "equioriented A2, right-module interval convention",
            "module_mask_order": ["S2", "S1", "P1"],
            "middle": "Z = add(P1)",
        },
        "source": str(SOURCE.relative_to(ROOT)),
        "stored_fixed_middle_fiber": {
            "Z_mask": z_mask,
            "size": len(fiber),
            "unique_T_mask": fiber[0]["T_mask"],
            "unique_F_mask": fiber[0]["F_mask"],
        },
        "stable_quotient": {
            "survivors": ["S1", "S2"],
            "hom_dimension_matrix": stable_hom,
            "equivalent_semisimple_algebra": "GF(2) x GF(2)",
            "torsion_theory_count": quotient_torsion_count,
        },
        "strict_overcount": quotient_torsion_count - len(fiber),
        "checks_passed": True,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
