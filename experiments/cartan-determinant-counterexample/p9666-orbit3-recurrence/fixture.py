"""Exact literal homogeneous fixture for P9666 census orbit 3."""

from __future__ import annotations

from lib.cartan_rank_two.filtered_tail_rank import (
    gf2_same_parity_tail_slots,
)
from lib.cartan_rank_two.flags import (
    gf2_minimal_bipartite_relation_layers,
)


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
SIGNATURE = (
    ((1, 2), (1, 2, 4, 8)),
    ((1 << 4, 1 << 2, 1 << 1), (1 << 6, 1 << 5, 12, 1)),
    ((1 << 8, 1 << 5, 12), (1 << 20, 1 << 2)),
    ((1 << 34, 1 << 20), (1 << 40, 1 << 5)),
    ((1 << 69, 1 << 40), (1 << 162, 1 << 20)),
    ((1 << 276, 1 << 162), (1 << 325, 1 << 40)),
    ((1 << 552, 1 << 325), (1 << 162,)),
    ((), (1 << 325,)),
    ((), ()),
)
MINIMAL_RELATION_COUNTS = (
    (0, 0),
    (5, 4),
    (0, 3),
    (0, 0),
    (0, 0),
    (0, 0),
    (0, 1),
    (1, 0),
    (0, 0),
)
MINIMAL_RELATION_LAYERS = gf2_minimal_bipartite_relation_layers(
    SIGNATURE,
    ARROWS,
)
TAIL_SLOT_HISTOGRAM = {
    4: 18,
    5: 6,
    6: 18,
    7: 3,
    8: 4,
}
INITIAL_FLAT_PARAMETER_COUNT = 25
COMPACT_FLAT_PARAMETER_COUNT = 23
RESIDUAL_PARAMETER_COUNT = 22


def slots():
    """Return the exact same-parity tail coordinates for orbit 3."""

    return gf2_same_parity_tail_slots(
        SIGNATURE,
        MINIMAL_RELATION_LAYERS,
        ARROWS,
    )


def source_block() -> dict[str, object]:
    """Return exact structural provenance for the certificate."""

    return {
        "profile": "D36-S042-(2,4)-P9666",
        "homogeneous_orbit_index": 3,
        "homogeneous_signature": [
            [list(component) for component in layer] for layer in SIGNATURE
        ],
        "field": "GF(2)",
        "arrows": list(ARROWS),
        "quotient_layer_dimensions": [list(layer) for layer in LAYERS],
        "minimal_relation_counts": [list(layer) for layer in MINIMAL_RELATION_COUNTS],
        "tail_slot_count": len(slots()),
        "raw_tail_assignment_count": 1 << len(slots()),
        "tail_slot_target_degree_histogram": {
            str(degree): count for degree, count in TAIL_SLOT_HISTOGRAM.items()
        },
        "module_side": "right",
        "path_multiplication": "left-to-right",
    }


if (
    tuple((len(left), len(right)) for left, right in MINIMAL_RELATION_LAYERS)
    != MINIMAL_RELATION_COUNTS
):
    raise RuntimeError("the orbit-3 minimal-relation dimensions changed")
if len(slots()) != 49:
    raise RuntimeError("the orbit-3 tail-coordinate count changed")
if {
    degree: sum(slot.target_degree == degree for slot in slots())
    for degree in range(4, 9)
} != TAIL_SLOT_HISTOGRAM:
    raise RuntimeError("the orbit-3 tail-coordinate histogram changed")
