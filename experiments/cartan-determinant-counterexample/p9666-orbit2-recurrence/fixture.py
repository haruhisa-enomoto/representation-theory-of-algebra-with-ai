"""Exact homogeneous fixture for P9666 census orbit 2."""

from __future__ import annotations

from lib.cartan_campaign.known import P9666_ORBIT2_HOMOGENEOUS_SIGNATURE
from lib.cartan_rank_two.filtered_tail_rank import gf2_same_parity_tail_slots
from lib.cartan_rank_two.flags import gf2_minimal_bipartite_relation_layers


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
SIGNATURE = P9666_ORBIT2_HOMOGENEOUS_SIGNATURE
MINIMAL_RELATION_LAYERS = gf2_minimal_bipartite_relation_layers(
    SIGNATURE,
    ARROWS,
)
MINIMAL_RELATION_COUNTS = (
    (0, 0),
    (5, 4),
    (0, 4),
    (0, 0),
    (0, 0),
    (0, 0),
    (0, 1),
    (1, 0),
    (0, 0),
)
STABILIZER_GENERATORS = (
    ((1, 2), (1, 2, 4, 9)),
    ((1, 2), (1, 2, 6, 8)),
)
STABILIZER_ORDER = 4
RAW_WEIGHT = 30_240


def slots():
    """Return the exact same-parity filtered-tail coordinates."""

    return gf2_same_parity_tail_slots(
        SIGNATURE,
        MINIMAL_RELATION_LAYERS,
        ARROWS,
    )


def source_block():
    """Return the exact structural provenance shared by phase artifacts."""

    all_slots = slots()
    histogram: dict[str, int] = {}
    for slot in all_slots:
        key = str(slot.target_degree)
        histogram[key] = histogram.get(key, 0) + 1
    return {
        "canonical_symbol": "P9666_ORBIT2_HOMOGENEOUS_SIGNATURE",
        "homogeneous_signature": [
            [list(left), list(right)] for left, right in SIGNATURE
        ],
        "field": "GF(2)",
        "arrows": list(ARROWS),
        "minimal_relation_counts": [
            list(row) for row in MINIMAL_RELATION_COUNTS
        ],
        "tail_slot_count": len(all_slots),
        "tail_slot_target_degree_histogram": histogram,
        "module_side": "right",
        "path_multiplication": "left-to-right",
    }


if tuple(
    (len(left), len(right))
    for left, right in MINIMAL_RELATION_LAYERS
) != MINIMAL_RELATION_COUNTS:
    raise RuntimeError("the orbit-2 minimal-relation dimensions changed")
if len(slots()) != 52:
    raise RuntimeError("the orbit-2 tail-coordinate count changed")
