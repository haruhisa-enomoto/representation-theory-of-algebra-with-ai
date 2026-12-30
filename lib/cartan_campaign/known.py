"""Certified canonical boxes that the autonomous hunt may reuse."""

from __future__ import annotations

from copy import deepcopy


def _b(index: int) -> int:
    return 1 << index


P9666_FIRST_HOMOGENEOUS_SIGNATURE = (
    ((1, 2), (1, 2, 4, 8)),
    ((16, 4, 2), (64, 32, 8, 1)),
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
    (
        (
            224945689727159819140526925384299092943484855915095831655037778630591879033574393515952034305194542857496045531676044756160413302774714984450425759043258192756736,
            50216813883093446110686315385661331328818843555712276103168,
        ),
        (158456325028528675187087900672,),
    ),
    ((), (50216813883093446110686315385661331328818843555712276103168,)),
    ((), ()),
)

P9666_ORBIT2_HOMOGENEOUS_SIGNATURE = (
    *P9666_FIRST_HOMOGENEOUS_SIGNATURE[:6],
    (
        P9666_FIRST_HOMOGENEOUS_SIGNATURE[6][0],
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
    P9666_FIRST_HOMOGENEOUS_SIGNATURE[8],
)

P9666_ORBIT3_HOMOGENEOUS_SIGNATURE = (
    ((1, 2), (1, 2, 4, 8)),
    ((16, 4, 2), (64, 32, 12, 1)),
    ((256, 32, 12), (1048576, 4)),
    ((1 << 34, 1 << 20), (1 << 40, 1 << 5)),
    ((1 << 69, 1 << 40), (1 << 162, 1 << 20)),
    ((1 << 276, 1 << 162), (1 << 325, 1 << 40)),
    ((1 << 552, 1 << 325), (1 << 162,)),
    ((), (1 << 325,)),
    ((), ()),
)

_P9666_ORBIT5_6_COMMON_SIGNATURE_PREFIX = (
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

P9666_ORBIT5_HOMOGENEOUS_SIGNATURE = (
    *_P9666_ORBIT5_6_COMMON_SIGNATURE_PREFIX,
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

P9666_ORBIT6_HOMOGENEOUS_SIGNATURE = (
    *_P9666_ORBIT5_6_COMMON_SIGNATURE_PREFIX,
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
)

P9666_ORBIT4_HOMOGENEOUS_SIGNATURE = (
    *P9666_ORBIT3_HOMOGENEOUS_SIGNATURE[:3],
    *P9666_ORBIT6_HOMOGENEOUS_SIGNATURE[3:],
)

P9666_ORBIT7_HOMOGENEOUS_SIGNATURE = (
    P9666_FIRST_HOMOGENEOUS_SIGNATURE[0],
    ((16, 4, 2), (66, 32, 8, 1)),
    *P9666_FIRST_HOMOGENEOUS_SIGNATURE[2:],
)

P9666_ORBIT8_HOMOGENEOUS_SIGNATURE = (
    *P9666_ORBIT7_HOMOGENEOUS_SIGNATURE[:6],
    *P9666_ORBIT2_HOMOGENEOUS_SIGNATURE[6:],
)

P9666_ORBIT9_HOMOGENEOUS_SIGNATURE = (
    P9666_FIRST_HOMOGENEOUS_SIGNATURE[0],
    ((16, 4, 2), (66, 32, 12, 1)),
    *P9666_ORBIT3_HOMOGENEOUS_SIGNATURE[2:],
)

P9666_ORBIT10_HOMOGENEOUS_SIGNATURE = (
    *P9666_ORBIT9_HOMOGENEOUS_SIGNATURE[:6],
    *P9666_ORBIT4_HOMOGENEOUS_SIGNATURE[6:],
)

P9666_ORBIT11_HOMOGENEOUS_SIGNATURE = (
    P9666_FIRST_HOMOGENEOUS_SIGNATURE[0],
    ((16, 4, 2), (66, 32, 24, 1)),
    *P9666_ORBIT5_HOMOGENEOUS_SIGNATURE[2:],
)

P9666_ORBIT12_HOMOGENEOUS_SIGNATURE = (
    *P9666_ORBIT11_HOMOGENEOUS_SIGNATURE[:6],
    *P9666_ORBIT6_HOMOGENEOUS_SIGNATURE[6:],
)

P9666_ORBIT15_HOMOGENEOUS_SIGNATURE = (
    P9666_FIRST_HOMOGENEOUS_SIGNATURE[0],
    ((16, 4, 2), (128, 32, 12, 1)),
    *P9666_ORBIT3_HOMOGENEOUS_SIGNATURE[2:],
)

P9666_ORBIT16_HOMOGENEOUS_SIGNATURE = (
    *P9666_ORBIT15_HOMOGENEOUS_SIGNATURE[:6],
    *P9666_ORBIT4_HOMOGENEOUS_SIGNATURE[6:],
)

P9666_ORBIT25_HOMOGENEOUS_SIGNATURE = (
    P9666_FIRST_HOMOGENEOUS_SIGNATURE[0],
    ((16, 4, 2), (132, 32, 28, 1)),
    ((256, 32, 28), (1048576, 4)),
    *P9666_ORBIT3_HOMOGENEOUS_SIGNATURE[3:],
)

P9666_ORBIT26_HOMOGENEOUS_SIGNATURE = (
    *P9666_ORBIT25_HOMOGENEOUS_SIGNATURE[:6],
    *P9666_ORBIT4_HOMOGENEOUS_SIGNATURE[6:],
)

P9666_ORBIT27_HOMOGENEOUS_SIGNATURE = (
    P9666_FIRST_HOMOGENEOUS_SIGNATURE[0],
    ((16, 4, 2), (192, 32, 8, 1)),
    *P9666_FIRST_HOMOGENEOUS_SIGNATURE[2:],
)

P9666_ORBIT28_HOMOGENEOUS_SIGNATURE = (
    *P9666_ORBIT27_HOMOGENEOUS_SIGNATURE[:6],
    *P9666_ORBIT2_HOMOGENEOUS_SIGNATURE[6:],
)

P9666_ORBIT29_HOMOGENEOUS_SIGNATURE = (
    P9666_FIRST_HOMOGENEOUS_SIGNATURE[0],
    ((16, 4, 2), (192, 32, 12, 1)),
    *P9666_ORBIT3_HOMOGENEOUS_SIGNATURE[2:],
)

P9666_ORBIT30_HOMOGENEOUS_SIGNATURE = (
    *P9666_ORBIT29_HOMOGENEOUS_SIGNATURE[:6],
    *P9666_ORBIT4_HOMOGENEOUS_SIGNATURE[6:],
)

P9666_ORBIT31_HOMOGENEOUS_SIGNATURE = (
    P9666_FIRST_HOMOGENEOUS_SIGNATURE[0],
    ((16, 4, 2), (192, 32, 24, 1)),
    *P9666_ORBIT5_HOMOGENEOUS_SIGNATURE[2:],
)

P9666_ORBIT32_HOMOGENEOUS_SIGNATURE = (
    *P9666_ORBIT31_HOMOGENEOUS_SIGNATURE[:6],
    *P9666_ORBIT6_HOMOGENEOUS_SIGNATURE[6:],
)

P9666_ORBIT33_HOMOGENEOUS_SIGNATURE = (
    P9666_FIRST_HOMOGENEOUS_SIGNATURE[0],
    ((16, 4, 2), (196, 32, 12, 1)),
    *P9666_ORBIT3_HOMOGENEOUS_SIGNATURE[2:],
)

P9666_ORBIT34_HOMOGENEOUS_SIGNATURE = (
    *P9666_ORBIT33_HOMOGENEOUS_SIGNATURE[:6],
    *P9666_ORBIT4_HOMOGENEOUS_SIGNATURE[6:],
)

P9666_ORBIT23_HOMOGENEOUS_SIGNATURE = (
    P9666_ORBIT5_HOMOGENEOUS_SIGNATURE[0],
    ((16, 4, 2), (132, 32, 24, 1)),
    *P9666_ORBIT5_HOMOGENEOUS_SIGNATURE[2:],
)

P9666_ORBIT24_HOMOGENEOUS_SIGNATURE = (
    P9666_ORBIT23_HOMOGENEOUS_SIGNATURE[0],
    P9666_ORBIT23_HOMOGENEOUS_SIGNATURE[1],
    *P9666_ORBIT6_HOMOGENEOUS_SIGNATURE[2:],
)

_P9666_ORBIT43_44_COMMON_SIGNATURE_PREFIX = (
    ((_b(0), _b(1)), (_b(0), _b(1), _b(2), _b(3))),
    (
        (_b(5), _b(0) | _b(4), _b(2)),
        (_b(0) | _b(7), _b(5), _b(2) | _b(3), _b(1)),
    ),
    (
        (_b(10) | _b(11), _b(1) | _b(9), _b(5)),
        (_b(8) | _b(12), _b(5)),
    ),
    (
        (_b(40) | _b(44), _b(5) | _b(37)),
        (_b(17) | _b(25), _b(10) | _b(11)),
    ),
    (
        (_b(81) | _b(89), _b(10) | _b(11) | _b(74) | _b(75)),
        (_b(69) | _b(101), _b(40) | _b(44)),
    ),
    (
        (_b(325) | _b(357), _b(40) | _b(44) | _b(296) | _b(300)),
        (_b(138) | _b(139) | _b(202) | _b(203), _b(81) | _b(89)),
    ),
)

P9666_ORBIT43_HOMOGENEOUS_SIGNATURE = (
    *_P9666_ORBIT43_44_COMMON_SIGNATURE_PREFIX,
    (
        (
            _b(650) | _b(651) | _b(714) | _b(715),
            _b(81) | _b(89) | _b(593) | _b(601),
        ),
        (_b(325) | _b(357),),
    ),
    ((), (_b(650) | _b(651) | _b(714) | _b(715),)),
    ((), ()),
)

P9666_ORBIT44_HOMOGENEOUS_SIGNATURE = (
    *_P9666_ORBIT43_44_COMMON_SIGNATURE_PREFIX,
    (
        (
            _b(650) | _b(651) | _b(714) | _b(715),
            _b(81) | _b(89) | _b(593) | _b(601),
        ),
        (_b(552) | _b(556) | _b(808) | _b(812),),
    ),
    ((), (_b(1105) | _b(1113) | _b(1617) | _b(1625),)),
    ((), ()),
)

_P9666_ORBIT17_18_COMMON_SIGNATURE_PREFIX = (
    ((_b(0), _b(1)), (_b(0), _b(1), _b(2), _b(3))),
    ((_b(4), _b(2), _b(1)), (_b(7), _b(5), _b(3) | _b(4), _b(0))),
    ((_b(8), _b(5), _b(3) | _b(4)), (_b(20), _b(2))),
    ((_b(34), _b(20)), (_b(40), _b(5))),
    ((_b(69), _b(40)), (_b(162), _b(20))),
    ((_b(276), _b(162)), (_b(325), _b(40))),
)

P9666_ORBIT17_HOMOGENEOUS_SIGNATURE = (
    *_P9666_ORBIT17_18_COMMON_SIGNATURE_PREFIX,
    ((_b(552), _b(325)), (_b(162),)),
    ((), (_b(325),)),
    ((), ()),
)

P9666_ORBIT18_HOMOGENEOUS_SIGNATURE = (
    *_P9666_ORBIT17_18_COMMON_SIGNATURE_PREFIX,
    ((_b(552), _b(325)), (_b(1300),)),
    ((), (_b(2600),)),
    ((), ()),
)

_P9666_ORBIT19_20_COMMON_SIGNATURE_PREFIX = (
    ((_b(0), _b(1)), (_b(0), _b(1), _b(2), _b(3))),
    (
        (_b(4), _b(2), _b(1)),
        (_b(2) | _b(7), _b(5), _b(3), _b(0)),
    ),
    ((_b(8), _b(5), _b(3)), (_b(12), _b(1))),
    ((_b(33), _b(12)), (_b(24), _b(3))),
    ((_b(67), _b(24)), (_b(97), _b(12))),
    ((_b(268), _b(97)), (_b(195), _b(24))),
)

P9666_ORBIT19_HOMOGENEOUS_SIGNATURE = (
    *_P9666_ORBIT19_20_COMMON_SIGNATURE_PREFIX,
    ((_b(536), _b(195)), (_b(97),)),
    ((), (_b(195),)),
    ((), ()),
)

P9666_ORBIT20_HOMOGENEOUS_SIGNATURE = (
    *_P9666_ORBIT19_20_COMMON_SIGNATURE_PREFIX,
    ((_b(536), _b(195)), (_b(780),)),
    ((), (_b(1560),)),
    ((), ()),
)

P9666_ORBIT21_HOMOGENEOUS_SIGNATURE = (
    ((_b(0), _b(1)), (_b(0), _b(1), _b(2), _b(3))),
    (
        (_b(4), _b(2), _b(1)),
        (_b(2) | _b(7), _b(5), _b(3), _b(0)),
    ),
    ((_b(8), _b(5), _b(3)), (_b(20), _b(2))),
    ((_b(34), _b(20)), (_b(40), _b(5))),
    ((_b(69), _b(40)), (_b(162), _b(20))),
    ((_b(276), _b(162)), (_b(325), _b(40))),
    ((_b(552), _b(325)), (_b(162),)),
    ((), (_b(325),)),
    ((), ()),
)

P9666_ORBIT22_HOMOGENEOUS_SIGNATURE = (
    *P9666_ORBIT21_HOMOGENEOUS_SIGNATURE[:6],
    ((_b(552), _b(325)), (_b(1300),)),
    ((), (_b(2600),)),
    ((), ()),
)

_P9666_ORBIT13_14_QUADRATIC_LAYER = (
    (16, 4, 2),
    (128, 32, 8, 1),
)

P9666_ORBIT13_HOMOGENEOUS_SIGNATURE = (
    P9666_FIRST_HOMOGENEOUS_SIGNATURE[0],
    _P9666_ORBIT13_14_QUADRATIC_LAYER,
    *P9666_FIRST_HOMOGENEOUS_SIGNATURE[2:],
)

P9666_ORBIT14_HOMOGENEOUS_SIGNATURE = (
    P9666_ORBIT2_HOMOGENEOUS_SIGNATURE[0],
    _P9666_ORBIT13_14_QUADRATIC_LAYER,
    *P9666_ORBIT2_HOMOGENEOUS_SIGNATURE[2:],
)

P9666_ORBIT56_HOMOGENEOUS_SIGNATURE = (
    ((1, 2), (1, 2, 4, 8)),
    ((32, 18, 4), (66, 32, 9, 4)),
    ((2308, 1024, 32), (2097152, 1024)),
    ((4398046511104, 2097152), (4398046511104, 2097152)),
    (
        (38685626227668133590597632, 4398046511104),
        (
            1496577676626844588240573268701473812127674924007424,
            38685626227668133590597632,
        ),
    ),
    (
        (
            4479489484355608421114884561136888556243290994469299069799978201927583742360321890761754986543214231552,
            1496577676626844588240573268701473812127674924007424,
        ),
        (
            4479489484355608421114884561136888556243290994469299069799978201927583742360321890761754986543214231552,
            1496577676626844588240573268701473812127674924007424,
        ),
    ),
    (
        (
            20065826040452474621738395244141115820123061381619162977212070095324448220432589806036630768881181530864650607514107580997541169167266097500334986765487216377087492641938951866881041556870737904629872328704,
            4479489484355608421114884561136888556243290994469299069799978201927583742360321890761754986543214231552,
        ),
        (
            805274749371401271389679231997430444748379394781298292886382938847080077890458601104123463298553871725144491419370731276805906829336268338525453296648707384415933450254100902936892204497651290050702470856267655481765758019882640173113358455857630105943357731822723692717729699998571773900173981173609732812137339612258581139315718049045082143067906686616124927019554305539042926025303771622758286597999644639232,
        ),
    ),
    (
        (),
        (
            648467421975173132331148553864357305323568146255957769586331353432388666874872574968955593721016729391557863280867351944655236795065093743708427773012365181213386432883980278813557148683699914128959059737060266457895875631195001744269399038847479567271485002026232071521915617502801779887884013750345651336040572829629035579423935367200872849888259665653499066288439675597444677668163624013170695694718649404961114803579895215732637247763511193556370129716130851440855536048640308738439156475309955701596848427979168240172936230431763293036358790096472138868768707345477232646778425086476548345029727193085044146424012175837608306951995628185596543085891413370124548243852814306762306854469709636851889389220499476753141751045832076503611373245794233127675353253980409863650906787851004205272093621992341351753275433549824,
        ),
    ),
    ((), ()),
)

P9666_ORBIT70_HOMOGENEOUS_SIGNATURE = (
    P9666_ORBIT56_HOMOGENEOUS_SIGNATURE[0],
    ((32, 18, 4), (192, 32, 9, 4)),
    *P9666_ORBIT56_HOMOGENEOUS_SIGNATURE[2:],
)

P9666_ORBIT55_HOMOGENEOUS_SIGNATURE = (
    *P9666_ORBIT56_HOMOGENEOUS_SIGNATURE[:6],
    (
        P9666_ORBIT56_HOMOGENEOUS_SIGNATURE[6][0],
        (P9666_ORBIT56_HOMOGENEOUS_SIGNATURE[6][0][0],),
    ),
    (
        (),
        (P9666_ORBIT56_HOMOGENEOUS_SIGNATURE[6][1][0],),
    ),
    P9666_ORBIT56_HOMOGENEOUS_SIGNATURE[8],
)

P9666_ORBIT69_HOMOGENEOUS_SIGNATURE = (
    *P9666_ORBIT70_HOMOGENEOUS_SIGNATURE[:6],
    *P9666_ORBIT55_HOMOGENEOUS_SIGNATURE[6:],
)

P9666_ORBIT35_HOMOGENEOUS_SIGNATURE = (
    P9666_FIRST_HOMOGENEOUS_SIGNATURE[0],
    ((32, 17, 4), (128, 32, 4, 1)),
    ((1024, 257, 32), (2097152, 1024)),
    *P9666_ORBIT55_HOMOGENEOUS_SIGNATURE[3:],
)

P9666_ORBIT36_HOMOGENEOUS_SIGNATURE = (
    *P9666_ORBIT35_HOMOGENEOUS_SIGNATURE[:6],
    *P9666_ORBIT56_HOMOGENEOUS_SIGNATURE[6:],
)

P9666_ORBIT73_HOMOGENEOUS_SIGNATURE = (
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


def _p9666_x0_plus_x1_omega2_spec(*, schema: str) -> dict[str, object]:
    return {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 1),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 43,
        "flat_parameter_dimension": 21,
        "recurrence": (
            "M_(x0+x1) is a direct summand of Omega^2(M_(x0+x1))"
        ),
        "module": {
            "dimension_vector": [1, 1],
            "arrow_scalars": {
                "x0": 1,
                "x1": 1,
                "y0": 0,
                "y1": 0,
                "y2": 0,
                "y3": 0,
            },
        },
        "certificate": {
            "schema": schema,
            "closure_route": "symbolic-coordinate-rank",
            "coordinate_module": "M_(x0+x1)",
            "syzygy_depth": 2,
            "omega2_dimension_vector": (2, 2),
            "symbolic_coordinate_rank_blocks": {
                "C": "I1",
                "D": "I1",
                "T": "I3",
            },
            "symbolic_coordinate_ranks": {
                "pairing_rank": 1,
                "residual_rank_upper_bounds": {"C": 0, "D": 0, "T": 0},
            },
            "qpa_oracle_sample_count": 2,
        },
    }


_P9666_CERTIFIED_ORBIT_SPECS = {
    P9666_FIRST_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 4),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 52,
        "flat_parameter_dimension": 24,
        "certificate": {
            "schema": "p9666-first-orbit-syzygy-recurrence-v1",
            "degree_five_lower_gauge_rank": 8,
            "degree_seven_top_gauge_rank": 2,
            "transversal_representatives": 16_384,
            "qpa_pairing_distribution": {
                "hom_3_3_pairing_rank_2": 8_192,
                "hom_3_2_pairing_rank_1": 8_192,
            },
        },
    },
    P9666_ORBIT2_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 4),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 52,
        "flat_parameter_dimension": 22,
        "certificate": {
            "schema": "p9666-orbit2-syzygy-recurrence-v1",
            "closure_route": "symbolic_coordinate_rank",
            "homogeneous_raw_weight": 30_240,
            "homogeneous_stabilizer_order": 4,
            "homogeneous_stabilizer_generators": (
                ((1, 2), (1, 2, 4, 9)),
                ((1, 2), (1, 2, 6, 8)),
            ),
            "degree_five_lower_gauge_rank": 8,
            "degree_five_lower_complement_dimension": 2,
            "degree_seven_top_gauge_rank": 2,
            "degree_seven_top_complement_dimension": 2,
            "over_transversal_representatives": 4_096,
            "minimal_full_action_component_count_claimed": False,
            "symbolic_coordinate_ranks": {
                "C": 8,
                "D_upper_bound": 9,
                "T": 18,
                "D_residual_column": ("z1+z7", "z8"),
                "pairing_rank_distribution": {
                    "rank_1": 3 << 20,
                    "rank_2": 1 << 20,
                },
            },
            "symbolic_ambient_ranks": {
                "C_hat": 15,
                "D_hat_upper_bound": 48,
                "T_hat": 64,
            },
            "qpa_pairing_distribution": {
                "hom_2_2_pairing_rank_1": 3_072,
                "hom_2_3_pairing_rank_2": 1_024,
            },
        },
    },
    P9666_ORBIT3_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 3),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 49,
        "flat_parameter_dimension": 23,
        "recurrence": (
            "on each of three exact strata, M_x1 or M_x0 is a direct "
            "summand of its second or third syzygy"
        ),
        "certificate": {
            "schema": "p9666-orbit3-coordinate-recurrence-v1",
            "closure_route": "symbolic_coordinate_rank_controlled_depth",
            "flat_family_parameter_dimension": 23,
            "recurrence_strata": (
                {
                    "equations": ("z8=0",),
                    "tail_count": 1 << 22,
                    "module": "M_x1",
                    "syzygy_depth": 2,
                    "pairing_rank": 1,
                },
                {
                    "equations": (
                        "z8=1",
                        "f=z0+z9+z15*z19+z18*z22=0",
                    ),
                    "tail_count": 1 << 21,
                    "module": "M_x0",
                    "syzygy_depth": 2,
                    "pairing_rank": 1,
                },
                {
                    "equations": (
                        "z8=1",
                        "f=z0+z9+z15*z19+z18*z22=1",
                    ),
                    "tail_count": 1 << 21,
                    "module": "M_x0",
                    "syzygy_depth": 3,
                    "pairing_rank": 1,
                    "independent_depth_three_detector": "M_x0_plus_x1",
                },
            ),
            "symbolic_rank_blocks": {
                "z8_zero_M_x1_omega2": ("I8", "I9", "I18"),
                "z8_one_f_zero_M_x0_omega2": ("I15", "I17", "I33"),
                "z8_one_f_one_M_x0_omega3": (
                    "I20",
                    "I21 direct_sum [z11]",
                    "I42 direct_sum [z11]",
                ),
                "z8_one_f_one_M_x0_plus_x1_omega3": (
                    "I12",
                    "I13",
                    "I26",
                ),
            },
            "qpa_oracle_sample_count": 6,
        },
    },
    P9666_ORBIT4_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 3),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 49,
        "flat_parameter_dimension": 21,
        "module_arrow_scalars": {
            "x0": 1,
            "x1": 0,
            "y0": 0,
            "y1": 0,
            "y2": 0,
            "y3": 0,
        },
        "recurrence": "M_x0 is a direct summand of Omega^4(M_x0)",
        "certificate": {
            "schema": "p9666-orbit4-coordinate-omega4-recurrence-v1",
            "closure_route": (
                "iterated-symbolic-projective-cover-coordinate-rank"
            ),
            "coordinate_module": "M_x0",
            "syzygy_depth": 4,
            "syzygy_dimension_vectors": (
                (7, 8),
                (18, 20),
                (32, 36),
                (76, 85),
            ),
            "top_multiplicity_vectors": (
                (2, 1),
                (4, 2),
                (9, 4),
            ),
            "symbolic_coordinate_rank_blocks": {
                "C_unit_rank": 58,
                "C_residual_rank_upper_bound": 4,
                "D_unit_rank": 67,
                "D_residual_rank_upper_bound": 2,
                "T_rank": 133,
            },
            "symbolic_coordinate_ranks": {
                "unit_rank_excess": 8,
                "pairing_rank_lower_bound": 2,
            },
            "qpa_oracle_sample_count": 2,
        },
    },
    P9666_ORBIT5_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 3),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 49,
        "flat_parameter_dimension": 23,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        "certificate": {
            "schema": "p9666-orbit5-syzygy-recurrence-v1",
            "closure_route": "symbolic_coordinate_rank",
            "coordinate_module": "M_x1",
            "syzygy_depth": 2,
            "presentation_generator_prefixes": ("x1*y0", "x0"),
            "symbolic_coordinate_rank_blocks": {
                "C": "I7",
                "D": "I8 direct_sum [z11]",
                "T": "I17",
            },
            "symbolic_coordinate_ranks": {
                "C_rank": "7",
                "D_rank": "8 + z11",
                "T_rank": "17",
                "pairing_rank": "2 - z11",
                "pairing_rank_lower_bound": 1,
                "pairing_rank_distribution": {
                    "rank_1": 1 << 22,
                    "rank_2": 1 << 22,
                },
            },
        },
    },
    P9666_ORBIT6_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 3),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 49,
        "flat_parameter_dimension": 21,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        "certificate": {
            "schema": "p9666-orbit6-syzygy-recurrence-v1",
            "closure_route": "symbolic_coordinate_rank",
            "coordinate_module": "M_x1",
            "syzygy_depth": 2,
            "presentation_generator_prefixes": ("x1*y0", "x0"),
            "symbolic_coordinate_rank_blocks": {
                "C": "I8",
                "D": "I8 direct_sum [z3+z10]",
                "T": "I18",
            },
            "symbolic_coordinate_ranks": {
                "C_rank": "8",
                "D_rank": "8 + (z3+z10)",
                "T_rank": "18",
                "pairing_rank": "2 - (z3+z10)",
                "pairing_rank_lower_bound": 1,
                "pairing_rank_distribution": {
                    "rank_1": 1 << 20,
                    "rank_2": 1 << 20,
                },
            },
        },
    },
    P9666_ORBIT7_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 2),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 46,
        "flat_parameter_dimension": 23,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        "certificate": {
            "schema": "p9666-orbit7-coordinate-omega2-recurrence-v1",
            "closure_route": "symbolic-coordinate-rank-residual-cap",
            "coordinate_module": "M_x1",
            "syzygy_depth": 2,
            "omega2_dimension_vector": (10, 11),
            "symbolic_coordinate_rank_blocks": {
                "C": "I7",
                "D": "I8 direct_sum two-by-one residual",
                "T": "I17",
            },
            "symbolic_coordinate_ranks": {
                "unit_rank_excess": 2,
                "residual_rank_upper_bounds": {"C": 0, "D": 1, "T": 0},
                "pairing_rank_lower_bound": 1,
            },
            "qpa_oracle_sample_count": 2,
        },
    },
    P9666_ORBIT8_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 2),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 46,
        "flat_parameter_dimension": 22,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        "certificate": {
            "schema": "p9666-orbit8-coordinate-omega2-recurrence-v1",
            "closure_route": "symbolic-coordinate-rank-residual-cap",
            "coordinate_module": "M_x1",
            "syzygy_depth": 2,
            "omega2_dimension_vector": (10, 11),
            "symbolic_coordinate_rank_blocks": {
                "C": "I8",
                "D": "I8 direct_sum two-by-one residual",
                "T": "I18",
            },
            "symbolic_coordinate_ranks": {
                "unit_rank_excess": 2,
                "residual_rank_upper_bounds": {"C": 0, "D": 1, "T": 0},
                "pairing_rank_lower_bound": 1,
            },
            "qpa_oracle_sample_count": 2,
        },
    },
    P9666_ORBIT9_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 1),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 43,
        "flat_parameter_dimension": 22,
        "recurrence": (
            "on each of three exact strata, M_x1, M_x0, or B_9 is a "
            "direct summand of its second syzygy"
        ),
        "module": {
            "selection": "by recurrence stratum",
            "names": ("M_x1", "M_x0", "B_9"),
        },
        "certificate": {
            "schema": "p9666-orbit9-stratified-omega2-recurrence-v1",
            "closure_route": (
                "symbolic-coordinate-rank-and-constant-split-atlas"
            ),
            "flat_family_parameter_dimension": 22,
            "stratifying_polynomials": {
                "p": "z3+z7+z8+z14*z18+z17*z21",
                "q": "z2+z6",
            },
            "recurrence_strata": (
                {
                    "equations": ("p=0",),
                    "tail_count": 1 << 21,
                    "module": "M_x1",
                    "syzygy_depth": 2,
                    "pairing_rank": 1,
                },
                {
                    "equations": ("p=1", "q=0"),
                    "tail_count": 1 << 20,
                    "module": "M_x0",
                    "syzygy_depth": 2,
                    "pairing_rank": 1,
                },
                {
                    "equations": ("p=1", "q=1"),
                    "tail_count": 1 << 20,
                    "module": "B_9",
                    "module_dimension_vector": (2, 2),
                    "syzygy_depth": 2,
                    "constant_split_pair_count": 136,
                },
            ),
            "symbolic_coordinate_rank_blocks": {
                "p_zero_M_x1_omega2": (
                    "I8",
                    "I9 direct_sum [p]",
                    "I18",
                ),
                "p_one_q_zero_M_x0_omega2": (
                    "I15 direct_sum [p]",
                    "I16 direct_sum [q]",
                    "I33",
                ),
            },
            "brick_omega1_dimension_vector": (6, 7),
            "brick_omega2_dimension_vector": (19, 21),
            "qpa_oracle_sample_count": 3,
        },
    },
    P9666_ORBIT10_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 1),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 43,
        "flat_parameter_dimension": 21,
        "module_arrow_scalars": {
            "x0": 1,
            "x1": 0,
            "y0": 0,
            "y1": 0,
            "y2": 0,
            "y3": 0,
        },
        "recurrence": "M_x0 is a direct summand of Omega^2(M_x0)",
        "certificate": {
            "schema": "p9666-orbit10-coordinate-omega2-recurrence-v1",
            "closure_route": "symbolic-coordinate-rank-residual-cap",
            "coordinate_module": "M_x0",
            "syzygy_depth": 2,
            "omega2_dimension_vector": (18, 20),
            "symbolic_coordinate_rank_blocks": {
                "C": "I14 direct_sum scalar residual",
                "D": "I16",
                "T": "I32",
            },
            "symbolic_coordinate_ranks": {
                "unit_rank_excess": 2,
                "residual_rank_upper_bounds": {"C": 1, "D": 0, "T": 0},
                "pairing_rank_lower_bound": 1,
            },
            "qpa_oracle_sample_count": 2,
        },
    },
    P9666_ORBIT11_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 1),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 43,
        "flat_parameter_dimension": 22,
        "module_arrow_scalars": {
            "x0": 1,
            "x1": 0,
            "y0": 0,
            "y1": 0,
            "y2": 0,
            "y3": 0,
        },
        "recurrence": "M_x0 is a direct summand of Omega^2(M_x0)",
        "certificate": {
            "schema": "p9666-orbit11-coordinate-omega2-recurrence-v1",
            "closure_route": "symbolic-coordinate-rank-residual-cap",
            "coordinate_module": "M_x0",
            "syzygy_depth": 2,
            "omega2_dimension_vector": (18, 20),
            "symbolic_coordinate_rank_blocks": {
                "C": "I15 direct_sum scalar residual",
                "D": "I16",
                "T": "I33",
            },
            "symbolic_coordinate_ranks": {
                "unit_rank_excess": 2,
                "residual_rank_upper_bounds": {"C": 1, "D": 0, "T": 0},
                "pairing_rank_lower_bound": 1,
            },
            "qpa_oracle_sample_count": 2,
        },
    },
    P9666_ORBIT12_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 1),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 43,
        "flat_parameter_dimension": 21,
        "module_arrow_scalars": {
            "x0": 1,
            "x1": 0,
            "y0": 0,
            "y1": 0,
            "y2": 0,
            "y3": 0,
        },
        "recurrence": "M_x0 is a direct summand of Omega^2(M_x0)",
        "certificate": {
            "schema": "p9666-orbit12-coordinate-omega2-recurrence-v1",
            "closure_route": "symbolic-coordinate-rank-residual-cap",
            "coordinate_module": "M_x0",
            "syzygy_depth": 2,
            "omega2_dimension_vector": (18, 20),
            "symbolic_coordinate_rank_blocks": {
                "C": "I14 direct_sum scalar residual",
                "D": "I16",
                "T": "I32",
            },
            "symbolic_coordinate_ranks": {
                "unit_rank_excess": 2,
                "residual_rank_upper_bounds": {"C": 1, "D": 0, "T": 0},
                "pairing_rank_lower_bound": 1,
            },
            "qpa_oracle_sample_count": 2,
        },
    },
    P9666_ORBIT15_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 2),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 46,
        "flat_parameter_dimension": 21,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        "certificate": {
            "schema": "p9666-orbit15-coordinate-omega2-recurrence-v1",
            "closure_route": "symbolic-coordinate-rank-residual-cap",
            "coordinate_module": "M_x1",
            "syzygy_depth": 2,
            "omega2_dimension_vector": (10, 11),
            "symbolic_coordinate_rank_blocks": {
                "C": "I7 direct_sum scalar residual",
                "D": "I8",
                "T": "I17",
            },
            "symbolic_coordinate_ranks": {
                "unit_rank_excess": 2,
                "residual_rank_upper_bounds": {"C": 1, "D": 0, "T": 0},
                "pairing_rank_lower_bound": 1,
            },
            "qpa_oracle_sample_count": 2,
        },
    },
    P9666_ORBIT16_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 2),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 46,
        "flat_parameter_dimension": 23,
        "recurrence": (
            "on each of three exact strata, M_x0, M_x1, or B_16 is a "
            "direct summand of its first or second syzygy"
        ),
        "module": {
            "selection": "by recurrence stratum",
            "names": ("M_x0", "M_x1", "B_16"),
        },
        "certificate": {
            "schema": "p9666-orbit16-stratified-recurrence-v1",
            "closure_route": (
                "symbolic-coordinate-rank-and-brick-unit-pairing"
            ),
            "flat_family_parameter_dimension": 23,
            "stratifying_polynomials": {
                "a": "z10",
                "c": "z0+z8+z15*z20+z17*z21",
            },
            "recurrence_strata": (
                {
                    "equations": ("a=0",),
                    "tail_count": 1 << 22,
                    "module": "M_x0",
                    "syzygy_depth": 2,
                    "pairing_rank": 1,
                },
                {
                    "equations": ("a=1", "c=0"),
                    "tail_count": 1 << 21,
                    "module": "M_x1",
                    "syzygy_depth": 2,
                    "pairing_rank": 1,
                },
                {
                    "equations": ("a=1", "c=1"),
                    "tail_count": 1 << 21,
                    "module": "B_16",
                    "module_dimension_vector": (2, 2),
                    "syzygy_depth": 1,
                    "pairing_unit_rank": 1,
                },
            ),
            "symbolic_coordinate_rank_blocks": {
                "a_zero_M_x0_omega2": (
                    "I15",
                    "I17 direct_sum [a]",
                    "I33",
                ),
                "a_one_c_zero_M_x1_omega2": (
                    "I8 direct_sum [c]",
                    "I8 direct_sum two-by-one residual containing a",
                    "I18",
                ),
            },
            "brick_omega1_dimension_vector": (6, 7),
            "qpa_oracle_sample_count": 3,
        },
    },
    P9666_ORBIT25_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 1),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 43,
        "flat_parameter_dimension": 21,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        "certificate": {
            "schema": "p9666-orbit25-coordinate-omega2-recurrence-v1",
            "closure_route": "symbolic-coordinate-rank-residual-cap",
            "coordinate_module": "M_x1",
            "syzygy_depth": 2,
            "omega2_dimension_vector": (10, 11),
            "symbolic_coordinate_rank_blocks": {
                "C": "I7 direct_sum scalar residual",
                "D": "I8",
                "T": "I17",
            },
            "symbolic_coordinate_ranks": {
                "unit_rank_excess": 2,
                "residual_rank_upper_bounds": {"C": 1, "D": 0, "T": 0},
                "pairing_rank_lower_bound": 1,
            },
            "qpa_oracle_sample_count": 2,
        },
    },
    P9666_ORBIT26_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 1),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 43,
        "flat_parameter_dimension": 22,
        "recurrence": (
            "on each of three exact strata, M_x0, M_x1, or B_26 is a "
            "direct summand of its second syzygy"
        ),
        "module": {
            "selection": "by recurrence stratum",
            "names": ("M_x0", "M_x1", "B_26"),
        },
        "certificate": {
            "schema": "p9666-orbit26-stratified-omega2-recurrence-v1",
            "closure_route": (
                "symbolic-coordinate-rank-and-constant-split-atlas"
            ),
            "flat_family_parameter_dimension": 22,
            "stratifying_polynomials": {
                "p": "z3+z6+z7+z8+z14*z19+z16*z21",
                "q": "z0+z9",
            },
            "recurrence_strata": (
                {
                    "equations": ("p=0",),
                    "tail_count": 1 << 21,
                    "module": "M_x0",
                    "syzygy_depth": 2,
                    "pairing_rank": 1,
                },
                {
                    "equations": ("p=1", "q=0"),
                    "tail_count": 1 << 20,
                    "module": "M_x1",
                    "syzygy_depth": 2,
                    "pairing_rank": 1,
                },
                {
                    "equations": ("p=1", "q=1"),
                    "tail_count": 1 << 20,
                    "module": "B_26",
                    "module_dimension_vector": (2, 2),
                    "syzygy_depth": 2,
                    "constant_split_pair_count": 51,
                },
            ),
            "symbolic_coordinate_rank_blocks": {
                "p_zero_M_x0_omega2": (
                    "I15",
                    "I17 direct_sum [p]",
                    "I33",
                ),
                "p_one_q_zero_M_x1_omega2": (
                    "I8 direct_sum [p]",
                    "I8 direct_sum [q]",
                    "I18",
                ),
            },
            "brick_omega1_dimension_vector": (6, 7),
            "brick_omega2_dimension_vector": (11, 12),
            "qpa_oracle_sample_count": 3,
        },
    },
    P9666_ORBIT27_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 2),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 46,
        "flat_parameter_dimension": 21,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        "certificate": {
            "schema": "p9666-orbit27-coordinate-omega2-recurrence-v1",
            "closure_route": "symbolic-coordinate-rank",
            "coordinate_module": "M_x1",
            "syzygy_depth": 2,
            "omega2_dimension_vector": (10, 11),
            "symbolic_coordinate_rank_blocks": {
                "C": "I7",
                "D": "I8",
                "T": "I17",
            },
            "symbolic_coordinate_ranks": {
                "pairing_rank": 2,
                "residual_rank_upper_bounds": {"C": 0, "D": 0, "T": 0},
            },
            "qpa_oracle_sample_count": 2,
        },
    },
    P9666_ORBIT28_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 2),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 46,
        "flat_parameter_dimension": 22,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        "certificate": {
            "schema": "p9666-orbit28-coordinate-omega2-recurrence-v1",
            "closure_route": "symbolic-coordinate-rank-residual-cap",
            "coordinate_module": "M_x1",
            "syzygy_depth": 2,
            "omega2_dimension_vector": (10, 11),
            "symbolic_coordinate_rank_blocks": {
                "C": "I8",
                "D": "I8 direct_sum one-column residual",
                "T": "I18",
            },
            "symbolic_coordinate_ranks": {
                "unit_rank_excess": 2,
                "residual_rank_upper_bounds": {"C": 0, "D": 1, "T": 0},
                "pairing_rank_lower_bound": 1,
            },
            "qpa_oracle_sample_count": 2,
        },
    },
    P9666_ORBIT29_HOMOGENEOUS_SIGNATURE: (
        _p9666_x0_plus_x1_omega2_spec(
            schema="p9666-orbit29-line-omega2-recurrence-v1",
        )
    ),
    P9666_ORBIT30_HOMOGENEOUS_SIGNATURE: (
        _p9666_x0_plus_x1_omega2_spec(
            schema="p9666-orbit30-line-omega2-recurrence-v1",
        )
    ),
    P9666_ORBIT31_HOMOGENEOUS_SIGNATURE: (
        _p9666_x0_plus_x1_omega2_spec(
            schema="p9666-orbit31-line-omega2-recurrence-v1",
        )
    ),
    P9666_ORBIT32_HOMOGENEOUS_SIGNATURE: (
        _p9666_x0_plus_x1_omega2_spec(
            schema="p9666-orbit32-line-omega2-recurrence-v1",
        )
    ),
    P9666_ORBIT17_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 2),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 46,
        "flat_parameter_dimension": 21,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        "certificate": {
            "schema": "p9666-orbit17-coordinate-omega2-recurrence-v1",
            "closure_route": "symbolic_coordinate_rank",
            "coordinate_module": "M_x1",
            "syzygy_depth": 2,
            "omega2_dimension_vector": (10, 11),
            "symbolic_coordinate_rank_blocks": {
                "C": "I6 direct_sum [c]",
                "D": "I7",
                "T": "I16",
            },
            "symbolic_coordinate_ranks": {
                "unit_rank_excess": 3,
                "residual_rank_upper_bounds": {"C": 1, "D": 0, "T": 0},
                "pairing_rank_lower_bound": 2,
            },
            "qpa_oracle_sample_count": 2,
        },
    },
    P9666_ORBIT18_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 2),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 46,
        "flat_parameter_dimension": 23,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        "certificate": {
            "schema": "p9666-orbit18-coordinate-omega2-recurrence-v1",
            "closure_route": "symbolic_coordinate_rank",
            "coordinate_module": "M_x1",
            "syzygy_depth": 2,
            "omega2_dimension_vector": (10, 11),
            "symbolic_coordinate_rank_blocks": {
                "C": "I7 direct_sum [c]",
                "D": "I7 direct_sum [d1;d2]",
                "T": "I17",
            },
            "symbolic_coordinate_ranks": {
                "unit_rank_excess": 3,
                "residual_rank_upper_bounds": {"C": 1, "D": 1, "T": 0},
                "pairing_rank_lower_bound": 1,
            },
            "qpa_oracle_sample_count": 2,
        },
    },
    P9666_ORBIT19_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 2),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 46,
        "flat_parameter_dimension": 21,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        "certificate": {
            "schema": "p9666-orbit19-coordinate-omega2-recurrence-v1",
            "closure_route": "symbolic_coordinate_rank",
            "coordinate_module": "M_x1",
            "syzygy_depth": 2,
            "omega2_dimension_vector": (10, 11),
            "symbolic_coordinate_rank_blocks": {
                "C": "I6 direct_sum [c]",
                "D": "I7",
                "T": "I16",
            },
            "symbolic_coordinate_ranks": {
                "unit_rank_excess": 3,
                "residual_rank_upper_bounds": {"C": 1, "D": 0, "T": 0},
                "pairing_rank_lower_bound": 2,
            },
            "qpa_oracle_sample_count": 2,
        },
    },
    P9666_ORBIT20_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 2),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 46,
        "flat_parameter_dimension": 23,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        "certificate": {
            "schema": "p9666-orbit20-coordinate-omega2-recurrence-v1",
            "closure_route": "symbolic_coordinate_rank",
            "coordinate_module": "M_x1",
            "syzygy_depth": 2,
            "omega2_dimension_vector": (10, 11),
            "symbolic_coordinate_rank_blocks": {
                "C": "I7 direct_sum [c]",
                "D": "I7 direct_sum [d1;d2]",
                "T": "I17",
            },
            "symbolic_coordinate_ranks": {
                "unit_rank_excess": 3,
                "residual_rank_upper_bounds": {"C": 1, "D": 1, "T": 0},
                "pairing_rank_lower_bound": 1,
            },
            "qpa_oracle_sample_count": 2,
        },
    },
    P9666_ORBIT21_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 2),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 46,
        "flat_parameter_dimension": 21,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        "certificate": {
            "schema": "p9666-orbit21-coordinate-omega2-recurrence-v1",
            "closure_route": "symbolic_coordinate_rank",
            "coordinate_module": "M_x1",
            "syzygy_depth": 2,
            "omega2_dimension_vector": (10, 11),
            "symbolic_coordinate_rank_blocks": {
                "C": "I6 direct_sum [c]",
                "D": "I7",
                "T": "I16",
            },
            "symbolic_coordinate_ranks": {
                "unit_rank_excess": 3,
                "residual_rank_upper_bounds": {"C": 1, "D": 0, "T": 0},
                "pairing_rank_lower_bound": 2,
            },
            "qpa_oracle_sample_count": 2,
        },
    },
    P9666_ORBIT22_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 2),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 46,
        "flat_parameter_dimension": 23,
        "recurrence": "M_22 is a direct summand of Omega^2(M_22)",
        "certificate": {
            "schema": "p9666-orbit22-brick-omega2-recurrence-v1",
            "closure_route": "boolean_constant_split_atlas",
            "module": "M_22",
            "module_dimension_vector": (2, 2),
            "syzygy_depth": 2,
            "omega1_dimension_vector": (6, 7),
            "omega2_dimension_vector": (11, 12),
            "active_parameter_count": 18,
            "constant_split_pair_count": 288,
            "covered_flat_tail_assignments": 1 << 23,
            "qpa_oracle_sample_count": 2,
        },
    },
    P9666_ORBIT23_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 1),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 43,
        "flat_parameter_dimension": 21,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        "certificate": {
            "schema": "p9666-orbit23-syzygy-recurrence-v1",
            "closure_route": "symbolic_coordinate_rank",
            "coordinate_module": "M_x1",
            "syzygy_depth": 2,
            "presentation_generator_prefixes": ("x1*y0", "x0"),
            "flat_family_equation": ("z9 = z7 + z10*z15 + z12*z17"),
            "symbolic_coordinate_rank_blocks": {
                "C": ("I6 direct_sum [z0*z10+z4*z10+z10*z11*z15+z10*z12*z16+z19]"),
                "D": "I7",
                "T": "I16",
            },
            "symbolic_coordinate_ranks": {
                "C_rank": ("6 + (z0*z10+z4*z10+z10*z11*z15+z10*z12*z16+z19)"),
                "D_rank": "7",
                "T_rank": "16",
                "pairing_rank": ("3 - (z0*z10+z4*z10+z10*z11*z15+z10*z12*z16+z19)"),
                "pairing_rank_lower_bound": 2,
                "pairing_rank_distribution": {
                    "rank_2": 1 << 20,
                    "rank_3": 1 << 20,
                },
            },
        },
    },
    P9666_ORBIT24_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 1),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 43,
        "flat_parameter_dimension": 22,
        "recurrence": (
            "the fixed (2,2)-dimensional brick M is a direct summand "
            "of Omega(M)"
        ),
        "module": {
            "dimension_vector": [2, 2],
            "arrow_matrices": {
                "x0": [[0, 1], [0, 1]],
                "x1": [[1, 0], [0, 0]],
                "y0": [[0, 1], [0, 0]],
                "y1": [[0, 0], [0, 0]],
                "y2": [[0, 0], [0, 0]],
                "y3": [[0, 0], [0, 0]],
            },
        },
        "certificate": {
            "schema": "p9666-orbit24-thin-omega1-recurrence-v1",
            "closure_route": "symbolic_thin_module_split_pairing",
            "module_dimension_vector": (2, 2),
            "syzygy_depth": 1,
            "omega1_dimension_vector": (6, 7),
            "flat_strata": (
                {
                    "equation": "p=0",
                    "tail_count": 1 << 21,
                    "hom_dimensions": (3, 2),
                    "split_pairing_unit_rank": 1,
                },
                {
                    "equation": "p=1",
                    "tail_count": 1 << 21,
                    "hom_dimensions": (2, 2),
                    "split_pairing_unit_rank": 1,
                },
            ),
            "qpa_oracle_sample_count": 4,
        },
    },
    P9666_ORBIT43_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 1),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 43,
        "flat_parameter_dimension": 23,
        "recurrence": (
            "the fixed (2,2)-dimensional brick M is a direct summand "
            "of Omega(M)"
        ),
        "module": {
            "dimension_vector": [2, 2],
            "arrow_matrices": {
                "x0": [[0, 1], [0, 0]],
                "x1": [[0, 1], [1, 0]],
                "y0": [[0, 0], [0, 0]],
                "y1": [[1, 0], [0, 0]],
                "y2": [[0, 0], [0, 0]],
                "y3": [[0, 0], [0, 0]],
            },
        },
        "certificate": {
            "schema": "p9666-orbit43-thin-omega1-recurrence-v1",
            "closure_route": "symbolic_thin_module_split_pairing",
            "module_dimension_vector": (2, 2),
            "syzygy_depth": 1,
            "omega1_dimension_vector": (6, 7),
            "hom_dimensions": (3, 2),
            "split_pairing_unit_rank": 1,
            "qpa_oracle_sample_count": 2,
        },
    },
    P9666_ORBIT44_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 1),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 43,
        "flat_parameter_dimension": 21,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        "certificate": {
            "schema": "p9666-orbit44-coordinate-omega2-recurrence-v1",
            "closure_route": "symbolic_coordinate_rank",
            "coordinate_module": "M_x1",
            "syzygy_depth": 2,
            "omega2_dimension_vector": (10, 11),
            "symbolic_coordinate_rank_blocks": {
                "C": "I6 direct_sum [c]",
                "D": "I8",
                "T": "I16",
            },
            "symbolic_coordinate_ranks": {
                "pairing_rank": "2-c",
                "pairing_rank_lower_bound": 1,
                "pairing_rank_distribution": {
                    "rank_1": 1 << 20,
                    "rank_2": 1 << 20,
                },
            },
            "qpa_oracle_sample_count": 2,
        },
    },
    P9666_ORBIT13_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 3),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 49,
        "flat_parameter_dimension": 21,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        "certificate": {
            "schema": "p9666-orbit13-syzygy-recurrence-v1",
            "closure_route": "symbolic_coordinate_rank",
            "coordinate_module": "M_x1",
            "syzygy_depth": 2,
            "symbolic_coordinate_ranks": {
                "C_rank": "6 + (z4*z9 + z17)",
                "D_rank": "7",
                "T_rank": "16",
                "pairing_rank": "3 - (z4*z9 + z17)",
                "pairing_rank_lower_bound": 2,
                "pairing_rank_distribution": {
                    "rank_2": 1 << 20,
                    "rank_3": 1 << 20,
                },
            },
        },
    },
    P9666_ORBIT14_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 3),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 49,
        "flat_parameter_dimension": 24,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        "certificate": {
            "schema": "p9666-orbit14-syzygy-recurrence-v1",
            "closure_route": "symbolic_coordinate_rank",
            "coordinate_module": "M_x1",
            "syzygy_depth": 2,
            "symbolic_coordinate_ranks": {
                "C_rank": ("7 + (z1 + z8 + z12*z17 + z14*z18)"),
                "D_rank": "7 + rank(column(z2+z9,z10,z11))",
                "T_rank": "17",
                "pairing_rank_lower_bound": 1,
                "pairing_rank_distribution": {
                    "rank_1": 7 << 20,
                    "rank_2": 1 << 23,
                    "rank_3": 1 << 20,
                },
            },
        },
    },
    P9666_ORBIT56_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 40,
        "flat_parameter_dimension": 21,
        "certificate": {
            "schema": "p9666-orbit56-syzygy-recurrence-v1",
            "lower_action_generator_count": 28,
            "lower_action_orbits": 2,
            "degree_seven_top_gauge_rank": 3,
            "top_quotient_classes": 2,
            "over_transversal_representatives": 4,
            "minimal_full_action_component_count_claimed": False,
            "qpa_pairing_distribution": {
                "hom_1_2_pairing_rank_1": 4,
            },
        },
    },
    P9666_ORBIT70_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 40,
        "flat_parameter_dimension": 21,
        "certificate": {
            "schema": "p9666-orbit70-syzygy-recurrence-v1",
            "lower_action_generator_count": 27,
            "lower_action_orbits": 2,
            "degree_seven_top_gauge_rank": 3,
            "top_quotient_classes": 2,
            "over_transversal_representatives": 4,
            "minimal_full_action_component_count_claimed": False,
            "qpa_pairing_distribution": {
                "hom_1_2_pairing_rank_1": 4,
            },
        },
    },
    P9666_ORBIT55_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 40,
        "flat_parameter_dimension": 22,
        "module_arrow_scalars": {
            "x0": 1,
            "x1": 0,
            "y0": 0,
            "y1": 0,
            "y2": 0,
            "y3": 0,
        },
        "recurrence": (
            "on every covering cell there exists d in {2,3} such that "
            "M is a direct summand of Omega^d(M)"
        ),
        "certificate": {
            "schema": "p9666-orbit55-mixed-syzygy-recurrence-v1",
            "lower_action_generator_count": 28,
            "lower_action_orbits": 4,
            "degree_seven_top_gauge_rank": 3,
            "top_quotient_classes": 2,
            "over_transversal_representatives": 8,
            "minimal_full_action_component_count_claimed": False,
            "qpa_pairing_distribution": {
                "omega2_hom_3_3_pairing_rank_2": 4,
                "omega3_hom_3_4_pairing_rank_1": 4,
            },
        },
    },
    P9666_ORBIT69_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 40,
        "flat_parameter_dimension": 21,
        "certificate": {
            "schema": "p9666-orbit69-syzygy-recurrence-v1",
            "lower_action_generator_count": 27,
            "lower_action_orbits": 2,
            "degree_seven_top_gauge_rank": 3,
            "top_quotient_classes": 2,
            "over_transversal_representatives": 4,
            "minimal_full_action_component_count_claimed": False,
            "qpa_pairing_distribution": {
                "hom_2_2_pairing_rank_1": 4,
            },
            "all_three_binary_coordinate_modules_recur_at_omega2": True,
        },
    },
    P9666_ORBIT73_HOMOGENEOUS_SIGNATURE: {
        "minimal_relation_counts": (
            (0, 0),
            (5, 4),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 0),
            (0, 1),
            (1, 0),
            (0, 0),
        ),
        "tail_slot_count": 40,
        "flat_parameter_dimension": 21,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        "certificate": {
            "schema": "p9666-orbit73-syzygy-recurrence-v1",
            "closure_route": "symbolic_coordinate_rank",
            "coordinate_module": "M_x1",
            "syzygy_depth": 2,
            "presentation_generator_prefixes": ("x1*y1", "x0"),
            "symbolic_coordinate_ranks": {
                "C": 8,
                "D": 9,
                "T": 18,
                "pairing_rank": 1,
                "pairing_rank_lower_bound": 1,
                "pairing_rank_distribution": {
                    "rank_1": 1 << 21,
                },
            },
        },
    },
}


def _serialize_signature(
    signature: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...],
) -> list[list[list[int]]]:
    return [[list(layer[0]), list(layer[1])] for layer in signature]


def certified_presentation_orbit_closure(
    *,
    field: str,
    dimension: int,
    cartan: tuple[tuple[int, int], tuple[int, int]],
    arrows: tuple[int, int],
    layers: tuple[tuple[int, int], ...],
    homogeneous_signature: tuple[
        tuple[tuple[int, ...], tuple[int, ...]],
        ...,
    ],
    minimal_relation_counts: tuple[tuple[int, int], ...],
    tail_slot_count: int,
) -> dict[str, object] | None:
    """Return an exact canonical closure for a certified terminal orbit."""

    if (
        field != "GF(2)"
        or dimension != 36
        or cartan != ((8, 9), (9, 10))
        or arrows != (2, 4)
        or layers != ((2, 4), (3, 4), (3, 2), (2, 2), (2, 2), (2, 2), (2, 1), (0, 1))
    ):
        return None
    spec = _P9666_CERTIFIED_ORBIT_SPECS.get(homogeneous_signature)
    if (
        spec is None
        or minimal_relation_counts != spec["minimal_relation_counts"]
        or tail_slot_count != spec["tail_slot_count"]
    ):
        return None
    flat_parameter_dimension = int(spec["flat_parameter_dimension"])
    certificate = deepcopy(spec["certificate"])
    module = deepcopy(spec.get("module"))
    if module is None:
        module_arrow_scalars = deepcopy(
            spec.get(
                "module_arrow_scalars",
                {
                    "x0": 0,
                    "x1": 1,
                    "y0": 0,
                    "y1": 0,
                    "y2": 0,
                    "y3": 0,
                },
            )
        )
        module = {
            "dimension_vector": [1, 1],
            "arrow_scalars": module_arrow_scalars,
        }
    certificate.update(
        {
            "field": "GF(2)",
            "module_side": "right",
            "path_multiplication": "left-to-right",
            "module": module,
            "flat_family_parameter_dimension": flat_parameter_dimension,
            "flat_tail_assignments": 1 << flat_parameter_dimension,
            "zero_pairing_representatives": 0,
            "recurrence": spec.get(
                "recurrence",
                "M is a direct summand of Omega^2(M)",
            ),
        }
    )
    return {
        "closure": "certified-flat-family-syzygy-recurrence",
        "evidence": "cartan-determinant-counterexample:56",
        "conclusion": "profile-mismatch-or-infinite-global-dimension",
        "homogeneous_signature": _serialize_signature(homogeneous_signature),
        "covered_raw_tail_assignments": 1 << tail_slot_count,
        "rejected_nonflat_tail_assignments": (
            (1 << tail_slot_count) - (1 << flat_parameter_dimension)
        ),
        "closed_flat_tail_assignments": 1 << flat_parameter_dimension,
        "certificate": certificate,
    }


def certified_global_dimension_floor(
    *,
    dimension: int,
) -> dict[str, object]:
    """Return the strongest canonical lower bound usable by the GF(2) hunt.

    The returned ``minimum`` applies only when the global dimension is finite.
    Partial profile frontiers are intentionally excluded: this registry uses
    only dimension-wide theorems from the canonical claim catalog.
    """

    if dimension <= 23:
        return {
            "minimum": 6,
            "claim": "cartan-determinant-counterexample:17",
            "scope": (
                "split-basic, two simples, any field, algebra dimension<=23: "
                "finite global dimension is at least six"
            ),
        }
    if dimension <= 30:
        return {
            "minimum": 6,
            "claim": "cartan-determinant-counterexample:18",
            "scope": (
                "split-basic, two simples, GF(2), algebra dimension<=30: "
                "finite global dimension is at least six"
            ),
        }
    return {
        "minimum": 4,
        "claim": "cartan-determinant-counterexample:11",
        "scope": (
            "split-basic, two simples, any field, every algebra dimension: "
            "finite global dimension is at least four"
        ),
    }


def certified_closure(
    *,
    dimension: int,
    global_dimension_bound: int,
) -> dict[str, object] | None:
    """Return a canonical closure covering one requested binary box."""

    if dimension == 16:
        return {
            "claim": "cartan-determinant-counterexample:16",
            "scope": (
                "split-basic, two simples, any field, algebra dimension=16: "
                "every determinant-minus-one algebra has infinite global "
                "dimension"
            ),
        }
    if global_dimension_bound <= 3:
        return {
            "claim": "cartan-determinant-counterexample:11",
            "scope": (
                "split-basic, two simples, any field, every algebra dimension, gldim<=3"
            ),
        }
    if global_dimension_bound <= 4:
        if dimension <= 30:
            return {
                "claim": "cartan-determinant-counterexample:15",
                "scope": (
                    "split-basic, two simples, any field, algebra "
                    f"dimension={dimension}, gldim<=4"
                ),
            }
    if global_dimension_bound <= 5:
        if dimension <= 23:
            return {
                "claim": "cartan-determinant-counterexample:17",
                "scope": (
                    "split-basic, two simples, any field, algebra dimension="
                    f"{dimension}, gldim<=5"
                ),
            }
        if dimension <= 30:
            return {
                "claim": "cartan-determinant-counterexample:18",
                "scope": (
                    "split-basic, two simples, GF(2), algebra dimension="
                    f"{dimension}, gldim<=5"
                ),
            }
    return None
