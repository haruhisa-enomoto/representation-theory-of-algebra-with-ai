#!/usr/bin/env python3
"""Verify the ruling-pool embedding into the tangent relation pool."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/boundedness-counterexample"


def main() -> None:
    certificate = json.loads(
        (DATA / "rank3-relation-plane-pool-inclusion-gf2.json").read_text()
    )
    ruling = json.loads((ROOT / certificate["ruling_source"]).read_text())
    tangent = json.loads((ROOT / certificate["tangent_target"]).read_text())
    embedding = certificate["ruling_to_tangent_positions"]

    ruling_dimensions = [row["dimension_vector"] for row in ruling["modules"]]
    tangent_dimensions = [
        tangent["modules"][position]["dimension_vector"] for position in embedding
    ]
    assert ruling_dimensions == tangent_dimensions

    ruling_positive = {tuple(edge) for edge in ruling["positive_edges"]}
    tangent_positive = {tuple(edge) for edge in tangent["positive_edges"]}
    induced_positive = {
        (left, right)
        for left in range(len(embedding))
        for right in range(len(embedding))
        if (embedding[left], embedding[right]) in tangent_positive
    }
    ruling_strong = {tuple(edge) for edge in ruling["strong_edges_list"]}
    tangent_strong = {tuple(edge) for edge in tangent["strong_edges_list"]}
    induced_strong = {
        (left, right)
        for left in range(len(embedding))
        for right in range(len(embedding))
        if (embedding[left], embedding[right]) in tangent_strong
    }
    assert ruling_positive <= induced_positive
    assert ruling_strong == induced_strong
    assert sorted(induced_positive - ruling_positive) == [
        tuple(edge)
        for edge in certificate["induced_positive_edges_absent_in_ruling_positions"]
    ]
    print(json.dumps({
        "ruling_letters": len(embedding),
        "tangent_letters": len(tangent["modules"]),
        "dimension_vectors_equal": True,
        "strong_tables_equal": True,
        "positive_table_inclusion": True,
        "missing_positive_edges": len(induced_positive - ruling_positive),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
