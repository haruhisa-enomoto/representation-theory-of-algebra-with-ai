"""Literal 75-orbit P9666 input and exact minimal-relation reconstruction."""

from __future__ import annotations

from functools import reduce
import json
from operator import xor
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
INPUT = Path(__file__).resolve().parent / "input.json"
ARROWS = (2, 4)
LAYERS = (
    (2, 4),
    (3, 4),
    (3, 2),
    (2, 2),
    (2, 2),
    (2, 2),
    (2, 1),
    (0, 1),
)
PROFILE = "D36-S042-(2,4)-P9666"
AUDIT_CHECKPOINT_DATE = "2026-07-30"
AUDIT_CHECKPOINT_RECURRENCE_CLOSURES = frozenset(
    (1, 2, 5, 6, 13, 14, 23, 55, 56, 69, 70, 73)
)
EXPECTED_AUDIT_ORBITS = (
    7,
    8,
    11,
    12,
    15,
    16,
    17,
    18,
    19,
    20,
    21,
    22,
    24,
    25,
    26,
    27,
    28,
    31,
    32,
    35,
    36,
    37,
    38,
    41,
    42,
    43,
    44,
    45,
    46,
    47,
    48,
    59,
    60,
    61,
    62,
    63,
    64,
    65,
    66,
    71,
    72,
    74,
    75,
)


def _imports():
    """Import project helpers only after callers add the repository root."""

    from lib.cartan_rank_two.flags import (
        bipartite_words,
        gf2_minimal_bipartite_relation_dimensions,
        gf2_primal_representatives_dual_to,
        gf2_universal_bipartite_next,
    )
    from lib.cartan_rank_two.gf2 import gf2_canonical_basis, gf2_nullspace

    return {
        "bipartite_words": bipartite_words,
        "minimal_dimensions": gf2_minimal_bipartite_relation_dimensions,
        "primal_dual": gf2_primal_representatives_dual_to,
        "universal_next": gf2_universal_bipartite_next,
        "canonical_basis": gf2_canonical_basis,
        "nullspace": gf2_nullspace,
    }


def load_manifest() -> dict[str, Any]:
    """Load and validate the tracked literal input manifest."""

    data = json.loads(INPUT.read_text(encoding="utf-8"))
    if data.get("schema") != "p9666-homogeneous-75-input-manifest-v1":
        raise RuntimeError("unexpected P9666 support-incidence input schema")
    if (
        data.get("status") != "exact-literal-input"
        or data.get("profile") != PROFILE
        or tuple(data.get("arrows", ())) != ARROWS
        or tuple(tuple(row) for row in data.get("layers", ())) != LAYERS
        or data.get("field") != "GF(2)"
        or data.get("module_side") != "right"
        or data.get("path_multiplication") != "left-to-right"
        or data.get("record_count") != 75
    ):
        raise RuntimeError("the P9666 support-incidence input header changed")
    records = data.get("records")
    bank = data.get("signature_layer_bank")
    if not isinstance(records, list) or not isinstance(bank, list):
        raise RuntimeError("the literal P9666 input is malformed")
    if [row.get("orbit_index") for row in records] != list(range(1, 76)):
        raise RuntimeError("the literal P9666 input is not the orbit range 1..75")
    for row in records:
        layer_ids = row.get("signature_layer_ids")
        if (
            not isinstance(layer_ids, list)
            or len(layer_ids) != len(LAYERS) + 1
            or any(
                not isinstance(index, int)
                or isinstance(index, bool)
                or not 0 <= index < len(bank)
                for index in layer_ids
            )
        ):
            raise RuntimeError("a P9666 signature layer index is invalid")
    selected = selected_records(data)
    if tuple(row["orbit_index"] for row in selected) != EXPECTED_AUDIT_ORBITS:
        raise RuntimeError("the exact 43-orbit support scope changed")
    return data


def signature(
    manifest: dict[str, Any],
    record: dict[str, Any],
) -> tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]:
    """Decode one exact homogeneous signature from the shared layer bank."""

    bank = manifest["signature_layer_bank"]
    decoded = tuple(
        tuple(tuple(int(value) for value in component) for component in bank[index])
        for index in record["signature_layer_ids"]
    )
    expected_dimensions = (*LAYERS, (0, 0))
    if (
        tuple((len(layer[0]), len(layer[1])) for layer in decoded)
        != expected_dimensions
    ):
        raise RuntimeError("a decoded P9666 signature has the wrong dimensions")
    return decoded


def homogeneous_excess(record: dict[str, Any]) -> int:
    """Read the saved homogeneous Claim-57 excess."""

    ranks = record["coordinate_rank_formula"]
    excess = int(ranks["rank_block"]) - int(ranks["rank_A"]) - int(ranks["rank_B"])
    if excess != int(ranks["pairing_rank"]) or excess != int(
        record["composition_pairing_rank"]
    ):
        raise RuntimeError("the saved homogeneous rank formulas disagree")
    return excess


def selected_records(manifest: dict[str, Any]) -> list[dict[str, Any]]:
    """Return the checkpoint positive-budget records after known closures."""

    return [
        row
        for row in manifest["records"]
        if int(row["orbit_index"]) not in AUDIT_CHECKPOINT_RECURRENCE_CLOSURES
        and homogeneous_excess(row) >= 2
    ]


def fast_minimal_relations(
    signature_value: tuple[
        tuple[tuple[int, ...], tuple[int, ...]],
        ...,
    ],
) -> tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]:
    """Recover exact minimal relations without huge ambient nullspaces."""

    helpers = _imports()
    answer: list[tuple[tuple[int, ...], tuple[int, ...]]] = [
        ((), ()),
    ]
    for degree in range(2, len(signature_value) + 1):
        universal = helpers["universal_next"](
            signature_value[degree - 2],
            ARROWS,
            degree - 1,
        )
        components = []
        for start in (0, 1):
            universal_basis = universal[start]
            ambient_dimension = len(helpers["bipartite_words"](ARROWS, start, degree))
            primal_dual = helpers["primal_dual"](
                universal_basis,
                ambient_dimension,
            )
            homogeneous_coordinates = tuple(
                sum(
                    ((vector & primal).bit_count() % 2) << index
                    for index, primal in enumerate(primal_dual)
                )
                for vector in signature_value[degree - 1][start]
            )
            annihilator = helpers["nullspace"](
                homogeneous_coordinates,
                len(universal_basis),
            )
            components.append(
                helpers["canonical_basis"](
                    reduce(
                        xor,
                        (
                            primal
                            for index, primal in enumerate(primal_dual)
                            if functional >> index & 1
                        ),
                        0,
                    )
                    for functional in annihilator
                )
            )
        answer.append((components[0], components[1]))
    result = tuple(answer)
    expected_dimensions = helpers["minimal_dimensions"](
        signature_value,
        ARROWS,
    )
    observed_dimensions = tuple((len(layer[0]), len(layer[1])) for layer in result)
    if observed_dimensions != expected_dimensions:
        raise RuntimeError("fast minimal-relation reconstruction changed dimensions")
    return result
