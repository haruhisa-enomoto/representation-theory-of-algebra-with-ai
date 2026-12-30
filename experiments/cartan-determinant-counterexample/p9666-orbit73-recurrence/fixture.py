"""Exact literal homogeneous fixture for P9666 census orbit 73."""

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
    ((32, 20, 8), (128, 48, 4, 3)),
    ((1024, 816, 128), (536870912, 2048)),
    ((8796093022208, 536870912), (288230376151711744, 8388608)),
    (
        (154742504910672534362390528, 288230376151711744),
        (
            55213970774324510299478046898216203619608871777363092441300193790394368,
            9903520314283042199192993792,
        ),
    ),
    (
        (
            1146749307995035755805410447651043470398282494584140561868794419693461438044242404035009276555062843277312,
            55213970774324510299478046898216203619608871777363092441300193790394368,
        ),
        (
            6097165137335922326917182089439777940915230747392521779021790936768304177382354726797472857545882756171536974846497310342671827498609932238848,
            98079714615416886934934209737619787751599303819750539264,
        ),
    ),
    (
        (
            1315033975387093376810247470720032166387584950705793464874570225767183038574270205528416634069397112806745742214044554428254858062545950965781953692662970212488805917782111149547915939471080679317823312933945344,
            6097165137335922326917182089439777940915230747392521779021790936768304177382354726797472857545882756171536974846497310342671827498609932238848,
        ),
        (
            740298315191606967520227188330889966610377319868419938630605715764070011466206019559325413145373572325939050053182159998975553533608824916574615132828322000124194610605645134711392062011527273571616649243219599128195212771328,
        ),
    ),
    (
        (),
        (
            1096083190951063710863362123758776812297625496260338400752368688274717620330103818864283777705780289426660950212357422418727954654420936242317844966187646901496561140166534289515212584736983217079271318260629332170354858070779573203918238105916092520145782892242232572984664036667535323618628428433924396072311069069301807732269586272906398539853662254177334486355399478032562288345395729177140936000005470417360283090013568204324584860115116037767168,
        ),
    ),
    ((), ()),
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
MINIMAL_RELATION_LAYERS = gf2_minimal_bipartite_relation_layers(
    SIGNATURE,
    ARROWS,
)
TAIL_SLOT_HISTOGRAM = {
    4: 18,
    6: 18,
    8: 4,
}
FLAT_PARAMETER_COUNT = 21


def slots():
    """Return the exact same-parity tail coordinates."""

    return gf2_same_parity_tail_slots(
        SIGNATURE,
        MINIMAL_RELATION_LAYERS,
        ARROWS,
    )


def source_block() -> dict[str, object]:
    """Return exact structural provenance for the certificate."""

    return {
        "profile": "D36-S042-(2,4)-P9666",
        "homogeneous_orbit_index": 73,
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
    raise RuntimeError("the orbit-73 minimal-relation dimensions changed")
if len(slots()) != 40:
    raise RuntimeError("the orbit-73 tail-coordinate count changed")
if {
    degree: sum(slot.target_degree == degree for slot in slots())
    for degree in range(4, 9)
    if any(slot.target_degree == degree for slot in slots())
} != TAIL_SLOT_HISTOGRAM:
    raise RuntimeError("the orbit-73 tail-coordinate histogram changed")
