# One boundary return gives the all-height successor

Date: 2026-12-08T11:20:25+09:00
Agent: OpenAI Codex, one-state construction.
Status: proved/agent, without independent or owner check.

A single transfer equation suffices on both of the binary odd-cycle charts. The free arrows prescribe data on one half of the outgoing boundary. Transferring these data back splits them according to the wall they reach. Those four possible walls give exactly the four terms in the interval-subdivision calculation. This also realizes the successor as a compact localization on arbitrary slices of the punctured product.

## The chart

Use the two-vertex binary graph X=P⊕O⊕I. The two nonroot colors O,I are identified copies of the second vertex, and P is the root vertex. T identifies O with I by their fixed isomorphism, and is an arbitrary invertible map P⊕I→P⊕O on the other summands. D fixes the root on both sides and is an arbitrary automorphism of V=O⊕I. Write A=(DT)⁻¹T²D.

Introduce just z=OzP and w=PwO. Their outgoing data H=z+wT⁻¹ fill the odd root column and the nonzero even root row. Take one interior matrix Q=VQV, its degree −1 interior matrix cell, and the single backward return

    dψ = Q − V T⁻¹(H+Q) T V,
    B  = T⁻¹(H+Q) T − V T⁻¹(H+Q) T V.

Thus VBV=0. On ordinary modules Ad_T(B+Q)=H+Q. On a pair of standard permutations the interior survivor is nilpotent, and B carries each outgoing unit back to the last boundary unit. Set

    L = O B P + D⁻¹ I B P + P B P,
    M = P B I T + P B O T⁻¹ D T.

These have LP=L, PM=M, and MT⁻¹P=0 on free variables. In the common chart adjoin a root unit g, extended by the identity on V, and impose 1−T⁻¹g⁻¹T A=L+M with a full degree −1 matrix cell. In the full chart take g=1. On both charts invert the two root maps

    K₊ = P−MP−PBP−M D⁻¹ I B P,       K₋ = P−MP.

These finite presentations are smooth by the same hereditary graph and finite matrix-cell argument as the [five-state presentation](2026-12-08-101903-subdivision-and-the-holonomy-component-of-a-rooted-cycle.md).

## The four walls of a rectangle

Let the source and target marks have lengths 2x+1 and 2y+1. Positions in the rectangle are integers 0≤i≤2y and 0≤j≤2x. T translates both coordinates cyclically by +1 and D doubles cyclically in each. Marks give H=Q=0 and g=1. Linearizing H, an odd-column unit begins at (2h−1,0) with 1≤h≤y. Running backwards it reaches

    (0, 2(x−h+1))       for h≤x,                 in P×I,
    (0,0)                for h=x+1,               in P×P,
    (2(h−x−1),0)        for h≥x+2,               in I×P.

An even-row unit begins at (0,2j) with 1≤j≤x, and reaches

    (2(y−j)+1,0)        for j≤y,                 in O×P,
    (0, 2(j−y)−1)       for j≥y+1,               in P×O.

There is no tie in the second table. These formulas follow by taking the smaller of the backward times to the corresponding coordinate axes. The four nonroot boundary blocks are disjoint; the root-root unit appears only in the first table when y>x.

On the difference row e_r, r=i−j, the L and M terms now give the following pivots. O×P remains the odd positive difference. P×I followed by right T gives the odd negative difference, advancing the difference by one. I×P followed by left D⁻¹ gives half its even positive difference. P×O followed by right T⁻¹DT sends a source position 2k−1 first to 2k, then to k, then to k−1, giving difference 1−k. P×P gives e₀. In detail for t=y−x>0 one obtains every negative odd exterior row, the positive odd exterior rows 2k−1 for k>t, and the entire positive core 0,…,t−1. Its zero comes from the single tie, and its other rows from I×P. For t<0 the reflected list is the same: all positive odd exterior, the negative odd exterior beyond 2|t|, and differences 0,−1,…,1−|t| from P×O. At t=0 all nonzero odd rows occur and there is no tie. In every case the remaining g variation supplies e_(2t) because its matrix is, up to sign, T⁻¹ δg T. The degree-one D variations identify the interior paths with these difference rows, and the T variations are the original subdivision columns δ_h=e_(2h)−e_h−e_(h+t). Thus the [integer unit pivot proof](2026-12-08-101903-subdivision-and-the-holonomy-component-of-a-rooted-cycle.md) applies without any exceptional distance, including x or y zero. The Euler characteristic is unchanged. H⁰ is scalar only on the diagonal. This proves the desired total off-diagonal orthogonality, the common circle and the full exceptional mark. The common root holonomy g=λ on the weighted last-edge family and PTᴺP=λ give the actual degree-one class at all heights, as in the [single root twist](2026-12-08-110017-two-boundary-returns-and-a-single-return-on-the-marked-cycles.md).

## Strict subdivision

Let X′=iX⊕uP⊕vP be the [raw binary insertion](2026-12-08-054344-inserting-two-positions-on-orthogonal-marked-odd-cycles.md), with old projection π, and use the old root inclusion p and its projection p*. We have O′=iO⊕uP, I′=iI⊕vP, T′i=(iV+up*)T, T′u=v and T′v=p. The standard forward transport of a boundary matrix J₊H is given on the root-root, nonroot-column and nonroot-row blocks by old inclusion, T′²i times the column, and the row times πT′⁻², respectively. Here take

    z′=T′² i z π,         w′=i w T⁻¹ π T′⁻¹.

Then H′=J₊H. These are arrows of the required colors. Indeed T′²i preserves old color into the corresponding new color because T′iO⊂iI, T′iI⊂iO⊕u and T′u=v. On old O rows multiplication by πT′⁻² kills I′ because T′⁻²I′⊂P⊕I′. On old I rows it kills O′ because T′⁻¹O′⊂P⊕I′ and T′⁻¹(P⊕I′)⊂v⊕O′. Both shifted old rows kill P since T′⁻²p=u. Thus the shifted old even row times T′ is odd as required. The [strict backwards-state formula](2026-12-08-075949-strict-state-transport-relative-cochains-and-predecessors-for-odd-cycle-insertion.md) on J₊H gives B′=iBπ, with its residual and degree −1 cell transported by old inclusion.

For the common chart let D′=D₀ diag(1,g,g), where D₀ is the untwisted raw insertion. The [root-twist calculation](2026-12-08-110017-two-boundary-returns-and-a-single-return-on-the-marked-cycles.md) gives strict inclusion of the twisted normalized defect. D′⁻¹iI=iD⁻¹I, IπD′=IDπ and IπT′=ITπ. Also OπT′⁻¹=OT⁻¹π, as T′ identifies O′ with I′ and preserves the old identification there. The row (PBO)T⁻¹ is supported on I, so it transports by old inclusion before multiplication by D′; its D factor kills the root, whence VπT′=VTπ transports the last T. Thus L,M and both K are strict, giving the full dg substitution, compatible with g=1. This reuses exactly one independent interior state.

## Two root residuals

On the raw full chart put Z=1−A, E=Z−L−M, r=PTP, s=PT⁻¹P, m=MV, b=P−PL−MP−mL, and θ=P−PBP. There are identities on the free generators

    PT E(P+D⁻¹I B P) = r(K₊−r θ),                    (1)
    −(P+m) E A⁻¹T⁻¹P = (K₋−b s)s.                   (2)

In fact PTBP=P(H+Q)TP=0 since PHTP=wT⁻¹TP=wP=0. Consequently PTIBP=−rPBP since PTO=0. From PT A D⁻¹=PT² and PT²I=rPTI we get

    PT D⁻¹I = r(PTI + M D⁻¹ I) + PT E D⁻¹ I.

Here L D⁻¹I=0, as D⁻¹I has image in V. Expand PT E P using PT A P=PT²P=r², then substitute the preceding two identities. This yields (1), keeping the displayed order of root operators. For (2), the V,V part of L+M is zero, (P+m)(1−L−M)=bP, and MT⁻¹P=0 gives (P+m)T⁻¹P=(P−MP)s. Also PA⁻¹T⁻¹P=PT⁻²P=s². These imply (2) directly as in the [original root criterion](2026-12-08-101903-subdivision-and-the-holonomy-component-of-a-rooted-cycle.md#a-root-criterion-and-the-five-state-ordinary-predecessor). On ordinary modules E=0, so b is the Schur complement of the invertible A with identity V,V block. Inverting the two further maps K₊−rθ, K₋−bs therefore forces r=s=0. On every inserted object these further maps are already invertible by the initial K inversions, since its root compressions vanish.

## The predecessor on arbitrary full slices

With r=s=0, use v=T⁻¹p∈I, u=T⁻²p∈O, v*=p*T and u*=p*T². The [raw graph predecessor calculation](2026-12-08-101903-subdivision-and-the-holonomy-component-of-a-rooted-cycle.md#a-root-criterion-and-the-five-state-ordinary-predecessor) only uses the root support of L,M, invertibility of b and r=s=0 to give v*D⁻¹=u*, Dv=u, u*D⁻¹=e₋₄*, Du=e₋₄ and u*L=Mu=0, where e₋₄=T⁻⁴p. Hence the raw T,D are insertions from the ordinary old complement of u,v. We show B is an old block. First v*BP=0 because PTBP=0. On I∩ker v*, the row e₋₄*=p*T⁴ vanishes. Indeed one T step takes that subspace into O (the entire root row is v*), and the next three images lie in I,P⊕O,V respectively. Thus u*D⁻¹IBP=0 and u*L=u*BP, showing u*BP=0. Furthermore

    0=Mu=P B v + P B O T⁻¹ Dv = P B v,

since T⁻¹u belongs to P⊕I. To handle the remaining row, Tu=v and the backward equation give PBu=PT⁻¹(H+Q)v. Hv∈P is killed by PT⁻¹, and the survivor identity yields Qv=VT⁻¹(H+Q)p=VT⁻¹z p. Thus PBu=PT⁻¹VT⁻¹z p=PT⁻²z p. The row p*T⁻¹ is supported on O, since it kills P by s=0 and I by T⁻¹I=O; therefore p*T⁻² is supported on I, and the displayed expression vanishes. This proves B has no new u or v entries on either axis.

On ordinary modules the backward state equation and its output are precisely Ad_T(B+Q)=H+Q. This is the forward equation on the recovered old-block input B, with Q as its very same interior state. The [strict forward block equations](2026-12-08-075949-strict-state-transport-relative-cochains-and-predecessors-for-odd-cycle-insertion.md) recover its old interior and express H as J₊ of the uniquely recovered old forward output. Because J₊ is injective on each boundary type and preserves its color, that old output has exactly the free outgoing form z₀+w₀T₀⁻¹. Reversing the old equation gives the required old backwards state. Its reinsertion coincides with the given state. In the explicit backward insertion the new interior equals l′H′r′+I₀H₀I₀*+iQ₀π, where l′=V′T′⁻¹, r′=T′V′ and I₀=iV+up*. The first term has a v on at least one side because H′ is boundary, T′⁻¹p=v and p*T′=v*. The second has a u on at least one side because H₀ is boundary. Thus the old-old interior is indeed Q₀, just as in the recovered forward state. Fixing that old block and H′ determines all complementary backward interiors by the unit triangular complementary state equations from the strict-state proof. The full residual compresses to the old full residual, and both initial inversions are preserved. All recoveries use canonical row and column splittings and commute with arbitrary other coordinate actions.

## Relative cochains and the compact successor

Use split cochains on ordinary full slices, including slices of common faces in the ordinary heart of the punctured product. Their common holonomy acts there by g=1. The comparison is old inclusion on all equation rows; on the root-state and graph variables it is split injective exactly as in the [strict comparison](2026-12-08-075949-strict-state-transport-relative-cochains-and-predecessors-for-odd-cycle-insertion.md). At fixed raw data the outgoing z and wT⁻¹ are embedded by the shifted column and row, each a split inclusion. The old-old backward state variation at fixed outgoing data is precisely δQ; the common δg slot is identical at the old root and can be eliminated before the relative variables. The relative T and vertex-gauge pivots, and the complementary state pivots at fixed inputs, are unchanged. Because L+M is root supported on free variables, the same nilpotent nonroot-block D pivot removes all complementary D entries. On images write e_j=T′^j p and e_j*=p*T′^(−j).

It remains to compute perpendicular outgoing arrow slots. In O′, the image of the old odd outgoing columns is T′² iO=T′iI and its direct complement is e₁P: indeed iO⊕u=T′(pP⊕iI). In the space of I′ rows the old even outgoing rows are IπT′⁻²; their complement is the row e₂*. To check this last assertion, multiply the row space on the right by T′². I′ rows times T′ are exactly O′ rows. On multiplying once more, O′ rows times T′ are precisely the old P and old I rows, since T′(pP⊕iI)=O′ while T′(iO⊕u⊕v)=I′⊕P. The missing row is therefore p* before undoing T′². These splittings work for arbitrary inserted ordinary source and target, not just standard marks.

The extra variation e₁αp* in z returns backwards in one step to pαv*. It has only the P×I component of B, and hence contributes precisely pαu* to M. The other extra outgoing variation pαe₂* first translates backwards to vαe₁* in I×O, then to uαp*. It has only the O×P component of B and gives exactly uαp* in L. These computed interiors solve the corresponding relative state equations, so the two explicit outputs give unit pivots at (P,u) and (u,P). They exchange the two arrow directions; either order of the summands is permissible integrally.

For the last two full equation rows take the two functionals (1) and (2) on a free formal row E. They vanish on old-block rows, since p*T′i=0 and on full inserted data A′⁻¹T′⁻¹p=v. On vαp* and pαv* the positive functional takes α and 0 because p*D′⁻¹I′=0; the negative functional takes 0 and −α since (P+m)v=0 on these images. Thus this is a unimodular row replacement keeping the earlier pivots. Differentiation of the genuine residual gives the maps β↦βK₊,X and α↦K₋,Yα up to the choice of sign, where β and α are the two remaining raw root variations. Terms differentiating coefficients of the residual vanish on ordinary modules, and r=s=0 at both images. Both indicated pivots are invertible by the two initial root inversions. This proves the required relative quasi-isomorphism in every characteristic.

The predecessor and comparison commute with each independent coordinate, so the usual heart and truncation argument on the full and punctured diagram applies verbatim. The further localization cones are finite compact root cones. In a finite directed window the chart map simply specializes the root unit g=1; the relative finite mapping cylinder also works. For the integral compact-lift calculation the two new frame decompositions of the outgoing variables are one-sided changes of basis: they are the restriction of T′ on the old P⊕I column space and of right T′² on the new I row space, as explicitly split above. They give classes in the separated subgroup of the [direct Whitehead calculation](2026-12-08-104133-whitehead-torsion-and-the-direct-compact-lift-of-a-single-sphere.md#recognizing-the-clutch-on-a-based-diagonal). The other changed pivots are the interchange of the two direct unit root–root slots just computed, and right K₊ and left K₋ at the last two slots. The former is a basis permutation of two copies of the root pair and the latter are one-sided invertible root maps. Thus each changed class is separated individually; no equality between the two root units is needed. All unchanged state, raw and layer pivots have the separated torsion established in that note. Its finite face filtration then gives the unstabilized integral lift. Thus the signed compact construction and its ordinary realization may use this one-state successor and all consecutive heights, with every earlier integral coefficient. In particular the construction over F₂ uses precisely the same equations and the same one-step increase as over any field.
