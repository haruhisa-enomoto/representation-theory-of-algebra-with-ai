# Three-source hyperplanes survive every outgoing enlargement of the section pair

Date: 2026-11-19T23:16:55+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Fix the rational incoming generator M from the [high-endpoint construction](2026-11-19-230816-a-rational-high-endpoint-passing-the-elliptic-residues.md), taking the ample twist of the full point family of degree greater than four and sufficiently high for that construction. For **every** finite rational N with Hom(M,N)=0 there is a rational common orthogonal of dimensions (3,7,2). This does not require N to pass a residue test. If N is a direct sum of a module without a full middle fibre and copies of the zero-source last-cut sink injective, dimensions (2,7,2) suffice. The incoming generator must therefore change. There are also restrictions below on which additional incoming summands can help.

### A family of two-sink hyperplanes

Let W be the four last arrows, B a two-dimensional sink, and v:B→W injective. Take as middle the hyperplane H(v) in W*⊗B cut out by v under the trace pairing. Restrict to the nonempty open of v for which the image contains an invertible matrix in each of the two colour presentations C_i. For colour i the admissible pairs of corner values P_i form a two-space: writing v₁,v₂ for the basis images, the two sink-coordinate rows satisfy

    λ₁ C_i(v₁) + λ₂ C_i(v₂) = 0.

The equation onto a two-space is surjective by the invertibility hypothesis. Vary an s-plane of sources in P_X⊕P_Y; its first arrows are the corresponding first tuples in H(v). This parameter space is an irreducible Grassmann bundle over the open of v, with dense rational points. Indeed it is trivial over a dense affine chart after solving the displayed equations. The resulting modules have dimensions (s,7,2). All are sink-cogenerated.

For general v the projective line of its image misses the quartic curve of full point normals ν(p). The incoming section module then has **zero Hom already on the last cut** into H(v). Its middle bundle on the elliptic curve is Λ=ker(W*⊗O→ν*O(1)); its sink bundle is O. Evaluation on v₁,v₂ gives a surjection Λ→O², since dependence at p would place ν(p) on the chosen line. The kernel is a line bundle of degree −4, by taking determinants and the [quartic embedding](2026-11-19-183915-three-last-arrows-and-coinduced-quotients-of-the-elliptic-bricks.md#the-pullback-controlling-a-tensor-of-rank-one). After twisting by the chosen line bundle its first cohomology vanishes. Thus the combined last-arrow map on sections is onto the two copies of the section sink. A sink map into B given by a pair of functionals would have to annihilate its entire image and is zero.

The old coinduced endpoint projective has full middle above its entire sink. No line in H(v) supports a full middle fibre, since v is injective. Its Hom therefore vanishes as well. The incoming simples are killed by sink cogeneration. Consequently Hom(M,Z)=0 for every attachment Z over this dense open of v, in every source dimension s.

### An outgoing open for three sources

Fix a rational full point P(p) whose normal w=ν(p) has rank one in both colours. Take v₀ invertible in both colours, independent of w. In the hyperplane normal use the pair (τv₀,w), with parameter τ. Its middle has dimension seven even at τ=0. Write k_i for a nonzero left nullrow of C_i(w), and choose r_i with r_i C_i(w)≠0. Set d_i=r_i C_i(w) C_i(v₀)⁻¹. The two independent slot pairs

    (0,k_i),       (d_i,−τ r_i)

are defined for every τ and give the whole admissible two-space in each colour for τ≠0. Keep the two (0,k_i) and the second displayed slot in colour X as three sources. At τ=0 the native module splits as P(p) on the second sink line and a (1,4,1) module on the first line, with full middle and nonzero corner tuple. Both are quotients of M. For the first use evaluation of the full point sections. For the second, its endpoints are a quotient of the endpoint source projective, and coinduction sends that quotient to a surjection here because the full middle is W* tensored with the sink.

Thus Hom(Z₀,N)=0 for every N compatible with M. By openness the same holds for some nonzero τ. The general three-plane family above consequently has a nonempty outgoing open. Its intersection with the incoming open has a rational point, giving (3,7,2).

There is a second degeneration for N=N′⊕I^r, where I=(0,4,1) and N′ has no full middle fibre. In the two-source family take v=(v₀,w) and use both (0,k_i). The submodule on the second sink line is P(p); the quotient has zero source, full middle over the first line, and is I. Neither maps to N′, hence this member has zero Hom into N′. On the open where the corners together span B there is zero Hom into I. This open is nonempty, for example by the two-slot frames above, and hence meets both preceding opens. This proves the (2,7,2) assertion.

### Source ranks required in a failing enlargement

Suppose now that a compatible rational pair passes the two-length residues cofinally and has no finite common orthogonal. Work over the geometric generic field, where this gives a torsion pair (T,F) by finite-witness descent. Assume the middle simple, the coinduced endpoint source projective and the full elliptic points are torsion, and that I is torsion-free, as required when retaining the displayed summands. The mixed cyclic points are [necessarily torsion-free](2026-11-19-222828-all-mixed-cyclic-elliptic-points-are-torsion-free.md).

For each s=1,2,3 restrict the Grassmann bundle to the open where the four corner values of **each** nonzero source vector span B. These opens are nonempty. For a general v the line of normals meets each determinant quadric transversely in two points and misses their common quartic. A slot with output in a prescribed sink line b must annihilate the colour matrix C_i(v(b)). Only the four intersection points contribute, each furnishing one pure slot line. A general s-plane in the four slots avoids these four lines for s≤3.

Throughout such an open every module lies in one and the same half of the torsion pair. Its zero-source submodules on a one-dimensional sink have middle dimension at most three, and on two sinks at most seven. None is nonzero torsion by the [last-cut bound](2026-11-19-160842-kronecker-cut-restrictions-on-the-two-length-residue-bricks.md), which requires middle/sink>2+√3. Thus a nonzero torsion radical meets the source and contains the entire sink. Its quotient is supported on the first cut, whose two simples are torsion, so the whole module is torsion. The alternative is a zero torsion radical. The two placements are disjoint opens in an irreducible parameter space.

For s=1 the placement is F. At v=(v₀,w), take the single mixed slot given by the sum of the two (0,k_i). This is an extension of I by a mixed cyclic point and belongs to F. The incoming vanishing open at this specialization meets the open with every source spanning B. For s=3 the placement is T by the preceding specialization at τ=0, which used only the two forced quotients. For s=2 the placement must also be T if the outgoing generator splits as N′⊕I^r with N′ having no full middle fibre, by the two-source degeneration.

Let s be the smaller of 2 and 3 for which the placement is T, taking s=3 if the two-source family is in F. In a module on this open every proper source restriction, keeping the full middle and sink, lies in F, including the zero-source restriction by the last-cut bound. A nonzero morphism from a torsion object must therefore be surjective at the source, and hence also at the sink. In particular an indecomposable summand of the incoming generator must map onto both endpoints at a general member of this family. One summand works generically because a finite union of proper closed Hom loci cannot cover the open. The old section generator kills the entire general family. Adding only summands with at most one source to it cannot produce a failure, even with arbitrary compatible outgoing enlargements retaining I and the indicated residue vanishings.

### The high endpoint also excludes two-source additions

Retain N₀ of dimensions (401,550,150) from the high-endpoint construction. Even with arbitrary further compatible outgoing tests, a failing enlargement now needs an incoming summand with **at least three sources** mapping onto both endpoints of a general member of one of the two families above. This also excludes two-source summands with arbitrarily many middle generators.

Only the case s=2 and an incoming summand Q with exactly two sources needs proof. First, a general two-source member is generated at its source. Its source projects onto both two-dimensional colour slot spaces, so each contributes its whole first span. To see that their sum can have dimension seven, take v=(v₀,w) and the frames above at τ=1. The two (0,k_i) give the whole w-perpendicular three-plane over the second sink. Over the first sink the two remaining colour slots give the two ruling lines for d_X,d_Y. These lines can be chosen skew. Indeed let h_i span ker C_i(w). The linear map

    v₀ ↦ (C_X(v₀)h_X, C_Y(v₀)h_Y)

has rank three. Its kernel is the intersection of the two ruling planes through w in W, exactly the line kw since the determinant quadrics have no common projective line. Both projections are onto. Its image hyperplane therefore has a nonzero defining component in each colour, and meets a general pair of projective component values after rescaling them independently. Their annihilating rows are precisely the d_i, so these two projective rows vary dominantly even on the open where v₀ is invertible in both colours. The incidence of the two first ruling lines meeting is a proper curve in the product of their parameter lines. Choose skew lines; their projection spans all four dimensions over the first sink. This gives seven independent middle dimensions. Openness gives the assertion on the two-source family.

Write T_Q for the sink of Q and t for its dimension. Its four corners on the two sources span T_Q because Hom(Q,I)=0, so t≤8. Write K⊂W*⊗T_Q for its middle image under joint last evaluation, k=dim K, and h for the dimension in K generated by the first images of the sources. A map surjective on the source to one of the general two-source modules has h≥7.

Compatibility with N₀ gives

    2·401 ≤ (8−t)·150 + (k−h)·50.

Indeed arbitrary images of the two sources give 2·401 parameters. For their corners to specify a map on T_Q costs at most (8−t)·150 linear conditions, one sink equation per independent corner relation. The resulting joint middle evaluation already sends the first span into the target middle. The remaining k−h basis vectors must land there, each at cost at most 4·150−550=50. A solution gives a morphism because N₀ is sink-cogenerated, and any nonzero choice of source images gives a nonzero morphism. Hence k−h≥3t−7.

Normalize the target sink to the plane D=im v in W, with v the inclusion. Any endpoint-surjective morphism from Q then yields a rank-two tensor η:T_Q→W whose trace pairing annihilates K. Its projective class determines both D and the source plane of the target: the latter is the image of Q's source under the four corner maps followed by η. Conversely the family of choices of D and the two-source plane has dimension 4+4=8, by the two Grassmannians. A fixed Q dominating that family therefore needs projective dimension at least eight in K-perpendicular. The assignment is algebraic on the rank strata, since it takes images of linear maps of fixed rank. But

    dim K-perpendicular = 4t−k ≤ t+7−h ≤ 8.

Its projectivization has dimension at most seven. This contradiction proves the stronger necessity. The bound concerns additions to this pair; it does not exclude larger source multiplicities or other choices of generators.
