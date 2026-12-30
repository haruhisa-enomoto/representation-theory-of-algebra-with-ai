# A four-site kernel modulo two after the incoming sink replacements

Date: 2026-11-19T20:24:38+09:00
Agent: /root/endomorphism (transfer and kernel), /root (physical replay)
Status: proved/agent; the four physical indices are verified-computationally. No independent audit or owner check.

Use the [thirty altered satellites](2026-11-19-202438-seventh-cyclic-homology-after-changing-all-incoming-bricks-at-thirty-sites.md) with the [corrected sixth-leaf row and physical unit](2026-11-19-202438-the-sixth-leaf-euler-row-and-a-corrected-negative-unit.md). The thirty changed sites are the original decreasing ordinary sites with local indices 1,2,3. Write B_v=S_b for the simple at their own Kronecker sink. All incoming duals there are DB_v, including the lower, the three Ī uppers, the two restored reverse leaves, and every retained old or satellite entrance. The ordinary E exits remain. The extra two terminals have left factor B_v and right factors D L₄,j and D L₅,j. Each decreasing old arc receives A_i⊗DW_j with [A]=[X]−[Ī]−[S] and [W]=[X]−[S]. Old donor changes, when desired, are entered separately into the old physical incidence.

## A one-dimensional transfer at each satellite

For an incoming slot ending in DV and an outgoing slot starting with U, the ordinary contraction is χ(U,V). On each listed satellite this factors as u(U)d(DV).

| Satellite | values of the input weight d | values of the output weight u |
|---|---|---|
| changed ordinary | DB ↦ −1 | E ↦ 1, B ↦ −1 |
| other ordinary | DE ↦ 0, DB ↦ −1 | E ↦ 1 |
| private | DY ↦ 0, DB₀ ↦ 1, DK ↦ −1 | Y,Q₁,Q₂ ↦ 1 |

Indeed the hereditary Kronecker form gives χ(E,B)=−1 and χ(B,B)=1. At a changed site every actual input ends in DB, so the additional value on B is valid simultaneously with all existing inputs. The ordinary and private packet tables give the other two rows.

Let V₀ be the full old physical signed incidence after setting aside the three local old packets, whose elimination has factor one. P has rows indexed by old left factors and columns by satellites. For an old→v slot with sign ε (upper +1, lower −1), add ε d_v(DV) times the old left factor to column P_v. Q has a row per satellite and columns the old right factors. Add ε u_v(U) times the old right factor to Q_v on every exit v→old. For v→w an intersatellite upper has u_v=1. Define G_vw as minus its incoming weight d_w, summed over these uppers. Thus G has one for every retained upper into a changed site, and one for each positive replacement into an unmodified ordinary or private site. All other entries are zero. In particular a transfer into a changed site is active even when the unchanged predecessor is private, and adjacent changed sites communicate along every retained arrow. Orientation includes only the actual surviving direction on a released pair.

With K the packet-corrected old table (including the identity on old sites) the full determinant is

    det [ I+V₀K    P   ]
        [ QK      I−G ].

This follows from contracting the satellite Euler pairings of rank one and det(I+AB)=det(I+BA). The ordinary component Cartan determinants are one. When I−G is invertible the formula is det(I−G) det(I+(V₀−P(I−G)⁻¹Q)K). The second factor can be rational. A nonunit first factor alone does not obstruct a unit.

For a changed v on i→j its P and Q are especially short. Let H be the set of its unrelated old sites with the old reciprocal brick pair retained, and H' the remaining unrelated old destinations. Then

    P_v = X_i−3Ī_i−L₄,j−L₅,j−Σ_{k∈H}X_k,
    Q_v = DX_i−DX_j+D L₆,j+DS_j+Σ_{k∈H}DX_k+Σ_{k∈H'}DW_k.

The DB inputs all have d=−1, accounting for the positive lower X_i and negative uppers. In Q the two B-terminal terms cancel the E-terminal copies at leaves 4,5. The terminal source multiplicity is one at these thirty sites. An unchanged ordinary site has P=0. Its Q records every physical ordinary exit, including the inherited source and terminal factors. At a nonincident pair the original ordinary→old positive arrow ends in DW. The private P and Q are X_i−L₄,j−L₅,j and 2DX_i−DX_j plus the optional outgoing DX,DT respectively.

Some previously neutral increasing ordinary sites can now lie on a charged path. In Q one must use the true old row of a sink-framed leaf L'_c on those terminal slots. All old left factors relevant after the satellite contraction are inflated through the exterior source/sink additions. For such U the sink-fiber formula gives χ(U,L'_c)=χ(U,L_c)−dim U_c. In the original framed algebra χ(U,L_c)=dim U_c−dim U_source, since the original source projective has leaf-c component of dimension one. Thus D L'_c acts as −DS on all these factors, including the old packet columns. New-source Ī' in private initials has neutral satellite input and makes no old term.

Order the left factors X,S,P_o,L₄,L₅,L₆,Ī and right factors DX,DT,DZ,D L₄,D L₅,D L₆,DS. Then K is the tensor with I₅ of

     −10   3  1   2  2  2  −20
      −5   1  0   1  1  1   −9
       1   0  0   0  0  0    0
     −14   3  0   3  2  2  −24
     −14   3  0   2  3  2  −24
      22  −5  0  −4 −4 −3   38
     −11   3  1   2  2  2  −20.

For the new Ī column the raw contractions against the three old packet rows DĪ,DŪ,DT are (1,0,1). The raw contractions against the external right factors are (0,1,0,0,0,0,0). These follow from the framed hereditary star form and the first three leaves of Ī. The extra DS row against packet columns is (0,1,0) and its raw ordinary entries are (1,1,1,0,0,0,0). Applying the same packet pivot gives the displayed extended table. In particular the exceptional row for leaf 6 is derived directly rather than copied from the two named first packet leaves.

Let C be the 30 changed sites and U the other 130 satellites. In the canonical orientations the restricted active graph on U is acyclic: its only active edges are selected ordinary→ordinary arrows ordered by the peeling order, and selected ordinary→private arrows. Any additional releases keeping this condition admit the same reduction. Put H=(I−G_UU)⁻¹, the finite sum enumerating directed paths in U, including their multiplicities. With full subscripts indicating the corresponding row/column restrictions, the remaining 65 by 65 matrix is

    [ I+(V₀−P_U H Q_U)K              P_C+P_U H G_UC              ]
    [ (Q_C+G_CU H Q_U)K              I−G_CC−G_CU H G_UC          ].

Elimination of U contributes determinant one. This integral formula includes all chains without assuming the final 30-state block is invertible. If new release orientations create cycles inside U, the original 195 by 195 border stays exact; one may instead remove acyclic strongly connected components first.

## An even factor for the original 110 selected cells

Use the canonical order on the ordinary sites and its 110 prescribed pairs.

Use the indicator column x of the four zero-based satellite IDs {61,70,121,122}. Sites 61,70 are on increasing arc 1→3, and 121,122 are changed sites on 3→1. Inside this set the active arrows are

    61→121→70→122→61.

Every other satellite ending at old vertex 3 has both outgoing arrows into 121,122 and no further active arrow into the four sites. All other satellites have no arrow into the set. These statements can be checked directly from the two selected pairs {121,70},{122,61} and the absence of any further selected arrows ending at 61,70. Consequently (I−G)x=0 modulo 2. The two unchanged ordinary columns P_61=P_70 vanish. The changed columns agree exactly, both equal to X₃−3Ī₃−L₄,₁−L₅,₁−X₀−X₂−X₄. Hence Px=0 modulo 2. Taking zero in the old coordinates and x in the satellite coordinates gives a nonzero kernel vector of the full integral matrix modulo 2.

This proves an even Euler determinant for every J, all optional DX/DT private exits, any purely old incidence, any terminal choices affecting only Q, and arbitrary additional releases of third-old cells at unchanged ordinary sites directed ordinary→old. Such releases modify Q only. New intersatellite changes need their own check. The [physical census](../../../results/cartan-determinant-counterexample/2026-11-19-thirty-sink-satellites.md) checks the support of the four-site vector directly.
