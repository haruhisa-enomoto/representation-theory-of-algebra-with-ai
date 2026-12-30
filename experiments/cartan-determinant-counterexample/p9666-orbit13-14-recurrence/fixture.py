"""Exact literal homogeneous fixtures for P9666 census orbits 13 and 14."""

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
COMMON_SIGNATURE_PREFIX = (
    ((1, 2), (1, 2, 4, 8)),
    ((16, 4, 2), (128, 32, 8, 1)),
    ((256, 32, 8), (4096, 2)),
    ((8589934592, 4096), (16777216, 8)),
    (
        (147573952589676412928, 16777216),
        (158456325028528675187087900672, 4096),
    ),
    (
        (
            474284397516047136454946754595585670566993857190463750305618264096412179005177856,
            158456325028528675187087900672,
        ),
        (
            50216813883093446110686315385661331328818843555712276103168,
            16777216,
        ),
    ),
)
SIGNATURES = {
    13: (
        *COMMON_SIGNATURE_PREFIX,
        (
            (
                224945689727159819140526925384299092943484855915095831655037778630591879033574393515952034305194542857496045531676044756160413302774714984450425759043258192756736,
                50216813883093446110686315385661331328818843555712276103168,
            ),
            (158456325028528675187087900672,),
        ),
        (
            (),
            (
                50216813883093446110686315385661331328818843555712276103168,
            ),
        ),
        ((), ()),
    ),
    14: (
        *COMMON_SIGNATURE_PREFIX,
        (
            (
                224945689727159819140526925384299092943484855915095831655037778630591879033574393515952034305194542857496045531676044756160413302774714984450425759043258192756736,
                50216813883093446110686315385661331328818843555712276103168,
            ),
            (
                6359114106063703798370219984742410466332205126109989319225557147754704702203399726411277962562135973685197744935448875852478791860694279747355800678568677946181447581781401213133886609947027230004277244697462656003657100713230572978176,
            ),
        ),
        (
            (),
            (
                40438332213938378681647749604523927988174577432926379805774761820206261354332266127116583971814151861950407256827974728135001947935310435529013390534248910734788828520886832827027961410153772739282367875853273132875443112484770766652841335407081818622488792542978308405536042447804436425829207636426960588951680194442738239892480550172102896072827101150565541766169390256620931487004613432708142468081823881575148191879576196166884779035637556486825129977240950172286976,
            ),
        ),
        ((), ()),
    ),
}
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
MINIMAL_RELATION_LAYERS = {
    orbit: gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    for orbit, signature in SIGNATURES.items()
}
TAIL_SLOT_HISTOGRAM = {
    4: 18,
    5: 6,
    6: 18,
    7: 3,
    8: 4,
}
FORCED_ZERO_PARAMETERS = {
    13: (1, 2, 8),
    14: (0,),
}
FLAT_PARAMETER_COUNTS = {
    13: 21,
    14: 24,
}


def slots(orbit: int):
    """Return the exact same-parity tail coordinates for one orbit."""

    return gf2_same_parity_tail_slots(
        SIGNATURES[orbit],
        MINIMAL_RELATION_LAYERS[orbit],
        ARROWS,
    )


def source_block(orbit: int) -> dict[str, object]:
    """Return exact structural provenance for every phase artifact."""

    return {
        "profile": "D36-S042-(2,4)-P9666",
        "homogeneous_orbit_index": orbit,
        "homogeneous_signature": [
            [list(component) for component in layer]
            for layer in SIGNATURES[orbit]
        ],
        "field": "GF(2)",
        "arrows": list(ARROWS),
        "layers": [list(layer) for layer in LAYERS],
        "minimal_relation_counts": [
            list(layer) for layer in MINIMAL_RELATION_COUNTS
        ],
        "tail_slot_count": len(slots(orbit)),
        "raw_tail_assignment_count": 1 << len(slots(orbit)),
        "tail_slot_target_degree_histogram": {
            str(degree): count
            for degree, count in TAIL_SLOT_HISTOGRAM.items()
        },
        "module": "M_x1",
        "module_side": "right",
        "path_multiplication": "left-to-right",
    }


for _orbit in SIGNATURES:
    if tuple(
        (len(left), len(right))
        for left, right in MINIMAL_RELATION_LAYERS[_orbit]
    ) != MINIMAL_RELATION_COUNTS:
        raise RuntimeError(
            f"the orbit-{_orbit} minimal-relation dimensions changed"
        )
    if len(slots(_orbit)) != 49:
        raise RuntimeError(f"the orbit-{_orbit} tail-coordinate count changed")
    if {
        degree: sum(
            slot.target_degree == degree for slot in slots(_orbit)
        )
        for degree in range(4, 9)
    } != TAIL_SLOT_HISTOGRAM:
        raise RuntimeError(
            f"the orbit-{_orbit} tail-coordinate histogram changed"
        )
