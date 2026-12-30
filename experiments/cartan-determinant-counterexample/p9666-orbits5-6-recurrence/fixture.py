"""Exact literal homogeneous fixtures for P9666 census orbits 5 and 6."""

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
    ((16, 4, 2), (64, 32, 24, 1)),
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
)
SIGNATURES = {
    5: (
        *COMMON_SIGNATURE_PREFIX,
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
    ),
    6: (
        *COMMON_SIGNATURE_PREFIX,
        (
            (
                14742040721959145907193572581985425355144223517251720423344555860334469384344331453461432520225229560708860839963921269139728846210643721220943102544658968920505450496,
                68351585149469122636640694597425667667286544715412888638305331450311031224980497600734786781970432,
            ),
            (
                21827015817904833863457681603012246715478074452379864515884587103873627449560106895696963969707827128890654172547448324051715628724804051079035421417909404592607864048874622226578923008109489266041467794720428782962225818417335587552808143703377466447327078929528071553890997418125176297836982738649704147131182816329760549952182677382067300396177662137568983831207677967583314011706544357376,
            ),
        ),
        (
            (),
            (
                476418619515067823588714793638656202201857139291083867959899955667653856265612022291529050965698956954980403301461703015038614868574193962397485499515664041394986281501470694218497988307090612350614568889981811581986638138356992766991125087684991039263797693265785104917948470363624188015370806861100688624248678603221354110605494242806696770917600281683633644108236805349374738136918815731368582599191891954042154031640578510234055103862187476613117399488481460317825611407737894256555037882572203580919569719825554820635703945122525655142867259335210893272327056051927519150227161849803955583483422130016277366149645187225958439976324236745223185422914992006460893085523949518747052097319358193378697931652326752042142239336421790958496682974373076635520836784028919211864805605376,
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
INITIAL_PARAMETER_COUNTS = {
    5: 25,
    6: 24,
}
FLAT_PARAMETER_COUNTS = {
    5: 23,
    6: 21,
}


def slots(orbit: int):
    """Return the exact same-parity tail coordinates for one orbit."""

    return gf2_same_parity_tail_slots(
        SIGNATURES[orbit],
        MINIMAL_RELATION_LAYERS[orbit],
        ARROWS,
    )


def source_block(orbit: int) -> dict[str, object]:
    """Return exact structural provenance for one certificate."""

    return {
        "profile": "D36-S042-(2,4)-P9666",
        "homogeneous_orbit_index": orbit,
        "homogeneous_signature": [
            [list(component) for component in layer] for layer in SIGNATURES[orbit]
        ],
        "field": "GF(2)",
        "arrows": list(ARROWS),
        "layers": [list(layer) for layer in LAYERS],
        "minimal_relation_counts": [list(layer) for layer in MINIMAL_RELATION_COUNTS],
        "tail_slot_count": len(slots(orbit)),
        "raw_tail_assignment_count": 1 << len(slots(orbit)),
        "tail_slot_target_degree_histogram": {
            str(degree): count for degree, count in TAIL_SLOT_HISTOGRAM.items()
        },
        "module": "M_x1",
        "module_side": "right",
        "path_multiplication": "left-to-right",
    }


for _orbit in SIGNATURES:
    if (
        tuple(
            (len(left), len(right)) for left, right in MINIMAL_RELATION_LAYERS[_orbit]
        )
        != MINIMAL_RELATION_COUNTS
    ):
        raise RuntimeError(f"the orbit-{_orbit} minimal-relation dimensions changed")
    if len(slots(_orbit)) != 49:
        raise RuntimeError(f"the orbit-{_orbit} tail-coordinate count changed")
    if {
        degree: sum(slot.target_degree == degree for slot in slots(_orbit))
        for degree in range(4, 9)
    } != TAIL_SLOT_HISTOGRAM:
        raise RuntimeError(f"the orbit-{_orbit} tail-coordinate histogram changed")
