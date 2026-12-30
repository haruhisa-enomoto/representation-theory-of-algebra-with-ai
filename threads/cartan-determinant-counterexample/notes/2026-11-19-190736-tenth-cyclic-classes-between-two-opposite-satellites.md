# Tenth cyclic classes between two opposite Kronecker satellites

Date: 2026-11-19T19:07:36+09:00
Agent: /root/transport
Status: proved/agent; no independent audit or owner check.

Work over ℚ on the [single-copy 130-component model](2026-11-19-183125-a-negative-source-on-five-old-and-125-kronecker-components.md).

## A one-upper projection with no surviving repeated-copy test

Consider a single decreasing triangle i→v→j→i. In the first-face complex keep the old return lower and allow each forward leg either its original lower or any of its designated forward uppers. Project away the other words. No product can enter either forward slot: the only lower out of v ends at j, and the only lower into v starts at i, while neither i nor j has a lower loop. A face changing the old return or merging two of the three slots leaves the projection. This gives a quotient complex of the ordinary-cut first-face complex. Filter it by the ordinary cut degree at v. In the associated graded only pure forward extensions act. The complex factors into two independent two-term complexes at the old endpoints tensored with D Ext*(Y,Y). At i the three initial uppers occur only with ordinary Hom(P_o,X) on their old cut and the three y functionals are independent on D Ext²(X,X). At j the three leaf scalar tests z₄,z₅,z₆ and t independent terminal-source y tests are onto the 3+t ordinary directions from D Ext²(X,X). The only positive target groups there are three first-cut directions at the leaves. The pure c_l test on D Ext³(X,X) reads the independent d_l=c_l b_l and fills all three. The source simple is injective, and X→S_l has no extension in degree two or higher. Thus each of the two endpoint complexes has homology only on its lower side. The tensor product does as well. Mixed terms decrease the satellite degree, so the full projected first complex has the same conclusion. Its zero-top Hilbert series, weighted by input ordinary degree with each converted top assigned residual degree plus two, is

    (1+s)(1+2s+3s²+3s³)(1+2s+(3−t)s²).

For increasing triangles there is no initial upper, so the middle factor is 1+2s+6s²+3s³. In particular a one-upper class on the single triangle with only these forward uppers is not detected by projection onto this whole family.

## A cyclic word through two opposite satellites

Let i<j and let v be the unique increasing satellite on i→j. Let w be any satellite on the reverse decreasing j→i. Take the cyclic word

    v → j (terminal Y_v⊗DS_j),
    j → w (initial P_o,j⊗DY_w),
    w → i (lower),
    i → v (lower).

There are two terminal source-simple copies at v and three initial projective copies at w. Use the scalar cuts at v and w, the scalar line dual to Hom(P_o,S_j) at j, and an arbitrary first mark in D Ext¹(X_i,X_i) at i. This gives 12 independent two-upper classes in total degree 10 at each choice of v,w. The cyclic labels distinguish all positions. Their only adjacent pair of lowers meets at the positive i cut; each lower has only one adjacent ordinary degree in total. Therefore the outgoing first face vanishes. There is no incoming first-face product into either of the two forward uppers. The terminal extension could enter the j scalar cut only from Ext²(P_o,X), which vanishes by projectivity. Any initial pure or mixed extension would require positive degree in Ext*(X,S), which vanishes by injectivity. Thus the 12 coordinates have zero projection of first boundaries.

A possible second incoming face could convert both forward lowers. No other slots or words can enter this coordinate through two conversions. In particular a product face cannot make either forward upper. A first-page rank test alone would miss the possible ordinary third extension at j, or possible mixed terms through a first mark at w. The following compatible nullhomotopies eliminate the secondary image as well.

Write f:P_o→X for the canonical projective map, π:X→S for the source quotient, and σ=π f. For each l=4,5,6 choose a vertexwise degree-zero cochain g_l:P_o→S_l equal to the identity at its l-th leaf and zero elsewhere. In the normalized bar cochain category,

    d g_l = ± b′_l σ.

Indeed the only nonzero radical entry in this differential is the source-to-l map: the target simple has trivial radical action and no other old vertex maps into the leaf. Thus c′_l σ is a boundary with degree-one primitive H_l=±a_l g_l.

For the initial extension use the cochain lifts from [the first-leg lift calculation](2026-11-19-183635-eighth-cyclic-classes-from-a-repeated-terminal-leaf.md). Let ã_r:S_r→P_o take α_r to a vector in the center of the old module L mapping to e₁. The pure lifts ρ_r=ã_r b_r have degree two, and the mixed lifts u_r=ã_r p_r have degree one. Every one of these cochains has output in the old center. Hence

    σρ_r=σu_r=0,       H_lρ_r=H_lu_r=0

strictly. The pure lifts cover the possible pure initial classes: the one-point source fiber computes Ext²(X,P_o) as the cokernel of the rank-one map Ext¹_D(X_old,L)→Ext¹_D(L,L) between four-dimensional spaces. Its dimension is three and the three lifts have independent images y_r. Similarly the u_r span all Ext¹(X,P_o). A mixed coordinate has additional satellite factor q_w, which does not change any of these vanishing identities. The terminal coefficients are the stipulated linear combinations of c′_l. At the target S-simple they have no mixed choice because Ext¹(S,X)=0.

Here is the filtered-complex interpretation. Dualize the cut complexes on this fixed component word, with the other two arrows kept lower and the two distinguished slots allowed to change. The primitive filtration-zero central functional is σ on the j cut and the specified identities and old first cocycle on the other cuts. Its backward terminal extension component is c′σ and the backward initial component is σρ or σu. The former is canceled by the one-slot correction H and the latter is zero. The only subsequent backward face of that correction is Hρ or Hu, which is strictly zero. There are no other backward faces: they must expand an upper, the other two letters are lower, and a product expansion into either forward upper is impossible. Thus the central degree-zero pairing lifts against both forward extension faces with zero secondary residue. Equivalently in the two-step filtered calculation the possible secondary term is the Toda composite of c′,σ and ρ (or u with its satellite class). The displayed simultaneous choices of primitive make it identically zero on cochains. One may realize each lower/upper slot as the twisted two-stage complex representing its chosen ordinary extension: on normalized projective bar resolutions the entries are the actual cup cochains above. Composition at j is their associative cup product, while factors at v,w,i are unchanged except for the explicit q_w in a mixed term. The map on a two-slot associated graded sends the dual observable to c′σ and σρ; changing its one-slot lift adds exactly the displayed primitive compositions. This also shows why changes in unrelated old upper slots do not contribute to the projected second face. The assertions hold independently for each pair of multiplicity coordinates and for both first marks at i.

No higher incoming differential reaches a two-top column after the second page. A higher outgoing differential from two tops in degree ten would need four tops in degree nine, below their minimum total degree eleven. Thus all 12 dimensions per pair are permanent. There are 115 decreasing satellites and each pairs with the unique increasing satellite on the reverse edge. Their projections are disjoint and the source groups have disjoint satellite labels. This gives dim HC₁₀(R relative to B)≥1380 in the specified single-copy 130-component construction. As usual nonzero relative cyclic homology excludes smoothness, and bounded total simple Tor in this split connective setting would imply smoothness. The argument does not require genericity in the initial mixed coefficients.

## Replacing the initial projective by the old three-leaf module

Replace each initial upper P_o⊗DY by Ī⊗DY, where Ī↪X is the supported submodule on the first three leaves and the central e₁-line. The group Hom(Ī,X) is generated by this inclusion. The first cochains a_l take values in that very submodule, and the one-arrow lifts ǎ_l:S_l→Ī are closed. Consequently ǎ_l b_l pushes to y_l and ǎ_l p_l to q_l. The three pure initial y tests and the optional two independent mixed first tests are retained, while the protected seam disappears in every degree. Indeed RHom_B(Ī,S)=0 by disjoint source support and injectivity of S. Also RHom_B(Ī,S_l)=RHom_D(I,S_l)=0 by convexity of the old star, injectivity of its old leaf simple and the absent l-th leaf in I. Thus no source-simple or old-leaf terminal has even a positive cut into one of the replacement initial uppers.

The satellite contractions χ(Y,Y)=0 still eliminate every correction through a satellite from the old determinant. The scalar initial triangle and reverse-brick mate counts stay unchanged by the one-dimensional Hom(Ī,X). The replacement has Ext¹_B(Ī,X) of dimension one and Ext²_B(Ī,X)=0. To see this, the sink coextension gives the map Ext¹_D(I,X_old)→Ext¹_D(I,Z) with no preceding sink Hom because Hom_D(I,Z)=0. It has rank one, since pushout along X_old→V is onto by heredity and then along V→Z is onto by heredity. Its two groups have dimensions two and one. There are no higher terms in the old hereditary star or paths from I through the source. Each decreasing satellite thus gains three one-mark pairs in C₂(6), all filled by expanding the unique reverse brick, with unchanged exterior maps. C₁(6) is unchanged, since the forward initial upper has no reciprocal lower. The C₂(5) scalar pairs are unchanged. This replacement repairs the indicated seam while leaving separate old-edge obstructions from other upper types to be addressed.
