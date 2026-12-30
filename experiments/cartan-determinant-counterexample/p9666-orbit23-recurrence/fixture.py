"""Exact literal homogeneous fixture for P9666 census orbit 23."""

from __future__ import annotations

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
SIGNATURE = (
    ((1, 2), (1, 2, 4, 8)),
    ((16, 4, 2), (132, 32, 24, 1)),
    ((256, 32, 24), (1048576, 4)),
    ((17179869184, 1048576), (1099511627776, 32)),
    (
        (590295810358705651712, 1099511627776),
        (
            5846006549323611672814739330865132078623730171904,
            1048576,
        ),
    ),
    (
        (
            121416805764108066932466369176469931665150427440758720078238275608681517825325531136,
            5846006549323611672814739330865132078623730171904,
        ),
        (
            68351585149469122636640694597425667667286544715412888638305331450311031224980497600734786781970432,
            1099511627776,
        ),
    ),
    (
        (
            14742040721959145907193572581985425355144223517251720423344555860334469384344331453461432520225229560708860839963921269139728846210643721220943102544658968920505450496,
            68351585149469122636640694597425667667286544715412888638305331450311031224980497600734786781970432,
        ),
        (5846006549323611672814739330865132078623730171904,),
    ),
    (
        (),
        (
            68351585149469122636640694597425667667286544715412888638305331450311031224980497600734786781970432,
        ),
    ),
    ((), ()),
)
MINIMAL_RELATION_COUNTS = (
    (0, 0),
    (5, 4),
    (0, 1),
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
    5: 2,
    6: 18,
    7: 1,
    8: 4,
}
INITIAL_PARAMETER_COUNT = 22
FLAT_PARAMETER_COUNT = 21


def slots():
    """Return the exact same-parity tail coordinates for orbit 23."""

    return gf2_same_parity_tail_slots(
        SIGNATURE,
        MINIMAL_RELATION_LAYERS,
        ARROWS,
    )


def source_block() -> dict[str, object]:
    """Return exact structural provenance for the certificate."""

    return {
        "profile": "D36-S042-(2,4)-P9666",
        "homogeneous_orbit_index": 23,
        "homogeneous_signature": [
            [list(component) for component in layer] for layer in SIGNATURE
        ],
        "field": "GF(2)",
        "arrows": list(ARROWS),
        "layers": [list(layer) for layer in LAYERS],
        "minimal_relation_counts": [list(layer) for layer in MINIMAL_RELATION_COUNTS],
        "tail_slot_count": len(slots()),
        "raw_tail_assignment_count": 1 << len(slots()),
        "tail_slot_target_degree_histogram": {
            str(degree): count for degree, count in TAIL_SLOT_HISTOGRAM.items()
        },
        "module": "M_x1",
        "module_side": "right",
        "path_multiplication": "left-to-right",
    }


if (
    tuple((len(left), len(right)) for left, right in MINIMAL_RELATION_LAYERS)
    != MINIMAL_RELATION_COUNTS
):
    raise RuntimeError("the orbit-23 minimal-relation dimensions changed")
if len(slots()) != 43:
    raise RuntimeError("the orbit-23 tail-coordinate count changed")
if {
    degree: sum(slot.target_degree == degree for slot in slots())
    for degree in range(4, 9)
} != TAIL_SLOT_HISTOGRAM:
    raise RuntimeError("the orbit-23 tail-coordinate histogram changed")
