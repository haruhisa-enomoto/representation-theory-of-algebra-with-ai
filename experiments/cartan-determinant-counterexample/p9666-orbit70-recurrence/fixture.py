"""Exact homogeneous fixture for P9666 census orbit 70."""

from __future__ import annotations

from lib.cartan_campaign.known import P9666_ORBIT70_HOMOGENEOUS_SIGNATURE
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
SIGNATURE = P9666_ORBIT70_HOMOGENEOUS_SIGNATURE
MINIMAL_RELATION_LAYERS = gf2_minimal_bipartite_relation_layers(
    SIGNATURE,
    ARROWS,
)
MINIMAL_RELATION_COUNTS = (
    (0, 0),
    (5, 4),
    (0, 0),
    (0, 0),
    (0, 0),
    (0, 0),
    (0, 1),
    (1, 0),
    (0, 0),
)
STABILIZER_GENERATORS = (
    ((1, 2), (3, 2, 4, 8)),
)
RAW_WEIGHT = 60_480
STABILIZER_ORDER = 2


def slots():
    """Return the exact same-parity filtered-tail coordinates."""

    return gf2_same_parity_tail_slots(
        SIGNATURE,
        MINIMAL_RELATION_LAYERS,
        ARROWS,
    )


if tuple(
    (len(left), len(right))
    for left, right in MINIMAL_RELATION_LAYERS
) != MINIMAL_RELATION_COUNTS:
    raise RuntimeError("the orbit-70 minimal-relation dimensions changed")
if len(slots()) != 40:
    raise RuntimeError("the orbit-70 tail-coordinate count changed")
