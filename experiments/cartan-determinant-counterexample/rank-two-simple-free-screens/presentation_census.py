#!/usr/bin/env python3
"""Compare cycle-only and simple-free any-edge presentation closures."""

from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

from lib.cartan_rank_two import (
    deserialize_bipartite_signature,
    gf2_minimal_bipartite_relation_layers,
    gf2_same_parity_tail_slots,
    gf2_subspace_count,
    gf2_universal_bipartite_next,
    rank_two_partial_relation_valuation_capacity_certificate,
)


def _edges(certificate) -> tuple[tuple[str, int, int], ...]:
    return tuple(
        sorted(
            (side, source, target)
            for side in ("left", "right")
            for source, target in certificate.side_edges(side)
        )
    )


def _old_cycle(certificate) -> bool:
    return certificate.right_cycle or certificate.left_cycle


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    source = json.loads(args.source.read_text(encoding="utf-8"))
    arrows = tuple(source["arrow_counts"])
    layers = tuple(tuple(row) for row in source["target_layers"])
    rows = source["terminal_representatives"]
    descendants_by_prefix = defaultdict(list)

    terminal_old_orbits = 0
    terminal_new_orbits = 0
    terminal_old_raw = 0
    terminal_new_raw = 0
    terminal_new_ids: set[int] = set()
    terminal_edge_patterns: Counter[str] = Counter()

    for index, row in enumerate(rows, start=1):
        signature = deserialize_bipartite_signature(row["signature"])
        descendants_by_prefix[signature[:-1]].append((index, row))
        terminal_signature = (*signature, ((), ()))
        minimal = gf2_minimal_bipartite_relation_layers(
            terminal_signature,
            arrows,
        )
        counts = tuple((len(part[0]), len(part[1])) for part in minimal)
        certificate = rank_two_partial_relation_valuation_capacity_certificate(
            layers,
            counts[:2],
        )
        slots = gf2_same_parity_tail_slots(
            terminal_signature,
            minimal,
            arrows,
        )
        raw_tails = 1 << len(slots)
        old = _old_cycle(certificate)
        new = certificate.closes_all_completions
        if old:
            terminal_old_orbits += 1
            terminal_old_raw += raw_tails
        if new:
            terminal_new_orbits += 1
            terminal_new_raw += raw_tails
        if new and not old:
            terminal_new_ids.add(int(row.get("homogeneous_orbit", index)))
            terminal_edge_patterns[json.dumps(_edges(certificate))] += 1

    target = layers[-1]
    partial_old_parents = 0
    partial_new_parents = 0
    partial_old_representative = 0
    partial_new_representative = 0
    partial_old_raw = 0
    partial_new_raw = 0
    partial_descendant_ids: set[int] = set()
    partial_edge_patterns: Counter[str] = Counter()

    for prefix, descendants in descendants_by_prefix.items():
        universal = gf2_universal_bipartite_next(
            prefix[-1],
            arrows,
            len(prefix),
        )
        universal_dimensions = tuple(map(len, universal))
        child_extensions = gf2_subspace_count(
            universal_dimensions[0],
            target[0],
        ) * gf2_subspace_count(
            universal_dimensions[1],
            target[1],
        )
        prior_minimal = gf2_minimal_bipartite_relation_layers(
            prefix,
            arrows,
        )
        known_counts = tuple(
            (len(part[0]), len(part[1]))
            for part in prior_minimal[:2]
        )
        certificate = rank_two_partial_relation_valuation_capacity_certificate(
            layers,
            known_counts,
        )
        raw_weight = sum(
            int(
                row.get(
                    "homogeneous_orbit_size",
                    row.get("orbit_size"),
                )
            )
            for _, row in descendants
        )
        old = _old_cycle(certificate)
        new = certificate.closes_all_completions
        if old:
            partial_old_parents += 1
            partial_old_representative += child_extensions
            partial_old_raw += raw_weight
        if new:
            partial_new_parents += 1
            partial_new_representative += child_extensions
            partial_new_raw += raw_weight
        if new and not old:
            partial_edge_patterns[json.dumps(_edges(certificate))] += 1
            partial_descendant_ids.update(
                int(row.get("homogeneous_orbit", index)) for index, row in descendants
            )

    result = {
        "schema": "cartan-d20-p20-simple-free-presentation-census-v2",
        "scope": {
            "source": str(args.source),
            "source_schema": source.get("schema"),
            "field": source.get("field"),
            "arrow_counts": list(arrows),
            "target_layers": [list(row) for row in layers],
            "homogeneous_orbits": len(rows),
            "extendable_penultimate_prefixes": len(descendants_by_prefix),
            "relation_count_scope": "degree-two-minimal-section-only",
        },
        "terminal": {
            "old_cycle_closed_orbits": terminal_old_orbits,
            "simple_free_closed_orbits": terminal_new_orbits,
            "new_closed_orbits": terminal_new_orbits - terminal_old_orbits,
            "old_cycle_closed_raw_tails": terminal_old_raw,
            "simple_free_closed_raw_tails": terminal_new_raw,
            "new_closed_raw_tails": terminal_new_raw - terminal_old_raw,
            "new_edge_patterns": dict(sorted(terminal_edge_patterns.items())),
        },
        "partial": {
            "old_cycle_closed_parents": partial_old_parents,
            "simple_free_closed_parents": partial_new_parents,
            "new_closed_parents": partial_new_parents - partial_old_parents,
            "old_cycle_avoided_representative_extensions": (partial_old_representative),
            "simple_free_avoided_representative_extensions": (
                partial_new_representative
            ),
            "new_avoided_representative_extensions": (
                partial_new_representative - partial_old_representative
            ),
            "old_cycle_avoided_raw_extensions": partial_old_raw,
            "simple_free_avoided_raw_extensions": partial_new_raw,
            "new_avoided_raw_extensions": partial_new_raw - partial_old_raw,
            "new_terminal_descendants": len(partial_descendant_ids),
            "all_new_terminal_orbits_are_prefix_descendants": (
                partial_descendant_ids == terminal_new_ids
            ),
            "new_edge_patterns": dict(sorted(partial_edge_patterns.items())),
        },
    }
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
