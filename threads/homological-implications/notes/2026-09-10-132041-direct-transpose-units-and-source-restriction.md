# Direct transpose units and source restriction

Date: 2026-09-10T13:20:41+09:00
Agent: /root
Status: proved/agent for the construction and obstruction refinements; allocation 45 unresolved

The exact tensor question and iterated obstruction theorem remain in
[the allocation note](2026-09-10-121718-iterated-approximations-and-the-ordinary-tensor-question.md).
This continuation supplies a smaller construction of its approximations.
It adds no resolution to the union.

## One resolution gives all the projective approximations

Let Gamma be an Artin algebra, M a finite right module, and d>=1.
Choose a projective resolution Q_* of Tr M on the opposite side.
Write delta_i:Q_i->Q_(i-1) for its differentials and use star for
Hom(-,Gamma), changing sides. Put

    X_i = coker(delta_(i+1)^*:Q_i^* -> Q_(i+1)^*),   i>=0.

Then X_0=Tr Tr M is stably isomorphic to M, and X_i represents
Sigma^i M, where Sigma=Tr Omega Tr. The map

    X_i -> Q_(i+2)^*

induced by delta_(i+2)^* is a left projective approximation. Indeed,
a map X_i->P with P projective lifts to a map Q_(i+1)^*->P killing
im(delta_(i+1)^*). Dualizing gives a map P^*->Q_(i+1) with image
in ker(delta_(i+1))=im(delta_(i+2)). Projectivity of P^* supplies a
lift through Q_(i+2). Dualizing that lift gives the required extension
Q_(i+2)^*->P. Finite projectives are canonically isomorphic to their
double stars, so all these identifications respect the maps.

Consequently the dual complex

    X_0 -> Q_2^* -> ... -> Q_(d+1)^* -> X_d -> 0

gives the usual iterated unit X_0->Omega^d X_d after comparison lifts
into projective resolutions. This complex need not be exact at its
intermediate projectives. No such exactness is used: consecutive maps
compose to zero, and each comparison lift factors through the next
kernel. The left-projective-approximation property above identifies the
resulting stable map with the successive adjunction-unit construction.
Thus it is universal, in the stable category, for maps to stable
summands of d-th syzygies.

There is no reason to compute a new projective cover of X_d first.
The image of delta_(d+1)^* already is a first syzygy of its cokernel.
Starting with that image projection leaves only d-1 comparison lifts.
For minimal Q_*, the last dual differential has radical image, so the
entered last projective is already a projective cover of X_d.
Using other finite projective presentations would change only the
projective stabilizations.

To obtain a map from M, add back its projective summands and choose an
isomorphism M ~= X_0 direct_sum P. Precompose the constructed map on
X_0 with the projection. A different choice of isomorphism does not
change universality. Adding an ordinary left projective approximation
of M then captures all maps through projectives, producing a left
Z_d approximation in the ordinary module category. Removing redundant
target summands preserves that property.

The stable adjunction and its iterated units are the previously checked
input from Vincent Gelinas, *The depth, the delooping level and the
finitistic dimension*, arXiv:2004.04828v1, `source/depth.tex`, lines
439-480. The local catalog was checked and these lines were reread.
This note spells out the dual-resolution realization used by the code;
it does not claim a new adjunction theorem.

## The stronger restriction test

For the forty-dimensional candidate C=A tensor B, retain the entire
A-module at the source vertex s of B:

    F(V)=V(1_A tensor e_s).

This is an exact additive functor. A projective P tensor Q restricts
to P tensor_k Qe_s, hence to a finite direct sum of copies of P.
It therefore preserves projectives. In the recorded quiver this means
keeping vertices (a_s,b_s) and arrows (h_s,u_s), at indices 8 and 10.

For M_0=Omega_C^2 Y, F(M_0) is the nonprojective A-simple at b.
The certified D_0 restricts to the projective at b. The obstruction
of Claim 119 therefore applies if the two further approximation targets
also have projective F-images. It is unnecessary to require their b_s
corners alone to be projective over the dual numbers: the A-projective
at a has a nonprojective such corner. This is a sufficient test only;
failure of it would not prove a value-two upper bound.

## An obstruction from maps through injectives

There is also a stronger alternative to requiring projective target images.
Keep M_i, f_i and the universal maps u_(i,r) from Claim 119's proof.
Let F be any exact additive functor to a module category. If every
F(f_i), for 0<=i<=m, factors through an injective and F(M_0) is not
injective, then ddell Y>m. F need not preserve projectives or injectives.

Here is the proof. Induct on r to show that F(u_(i,r)) factors through
an injective. The case r=1 is the assumption on f_i. In the next step,
the extension H of K_i by V_(i+1,r-1) is the pushout of the projective
cover sequence along u_(i+1,r-1). After applying F this is a pushout
along a map factoring through an injective I. Pushing out first to I
gives a split extension, since Ext^1(F(K_i),I)=0; its subsequent pushout
is also split. Thus F(H) is a split extension.

Its pullback along F(D_i)->F(K_i) identifies F(V) with
F(V_(i+1,r-1)) direct_sum F(D_i). Under such an identification the
map F(v) from F(M_i) is (0,F(f_i)): the H-coordinate of v is zero,
and the composite M_i->D_i->K_i is zero. Therefore F(v) factors
through an injective. So does the additional correction component
F(u_(i,r-1)) by induction. Their direct sum factors through a finite
direct sum of injectives, proving the induction.

If ddell Y<=m, the original syzygy-filtration argument makes M_0 a
direct summand of an E_(m+1)-object. Its split inclusion factors
through u_(0,m+1), making that universal map split monic. The identity
of F(M_0) would then factor through an injective, forcing F(M_0)
itself to be injective. This is the required contradiction.

For restriction to the dual-number b_s corner, injectives and projectives
coincide. Thus the alternative asks whether the restricted approximation
maps are zero in the stable category, rather than requiring their targets
to be projective. This does not remove the need to check every required
approximation stage.

## Implementation and exact checks

`lib/delooping_qpa.py` provides `transpose_syzygy_unit` and the optional
`construction="transpose"` route for `left_syzygy_approximation`.
The previous iterated construction remains the default. The new route
uses QPA's projective matrices, matrix-to-projective-map constructor,
image projections, covers, kernels and comparison lifts. Sparse column
assembly avoids constructing a large list of full-size zero maps.
Separating scalar coefficients handles the matrix constructor's documented
coefficient-bearing-tip limitation. No engine code is changed.

Eleven focused tests pass with qpa-rust 0.1.0. They check depths one,
two and three; periodic and finite-projective-dimension boundaries;
zero and projective summands over F_5 and Q; and the nontrivial
second-syzygy summand which is not a third-syzygy summand. The first
40-dimensional tensor approximation is also rebuilt by the maintained
transpose route. Its target is in Z_3, all 31 Hom-basis maps factor,
and both restriction tests pass. The saved certificate has vectors
(0,3,1,9)->(0,6,2,26), as before. Its restricted map also passes the
injective-factorization test, using a split pushout along an injective
envelope of its restricted source.

The projective-cokernel reduction now computes its Hom spanning sets only
once. When K->P is a surjection to an indecomposable projective, its kernel
K' is a direct summand. Restriction Hom(K,Q)->Hom(K',Q) is therefore
surjective for every Q. Transporting the existing spanning sets retains
all subsequent surjective maps to indecomposable projectives. Since such
a projective has simple top, a spanning set contains a surjection whenever
its span does. This justifies the cached reduction; QPA still performs
the Hom, kernel, image and composition operations. The additional test
removes four redundant projective summands.

## The completed second unit

For M_1=Omega(coker f_0), of vector (0,3,1,43), the direct construction
now gives a unit

    eta_3:M_1 -> Q_3(M_1),    dim Q_3(M_1)=(0,300,21,676).

Its b_s component is the zero map. The saved-map check reconstructs the
modules and morphism, checks the source against the first certificate,
and confirms that all 24 basis maps M_1->P_(a_s) are zero at b_s.
The other indecomposable projectives either vanish at b_s or restrict
to a free dual-number module. Consequently every projective-factor map
from M_1 becomes an injective-factor map after b_s restriction.

Stable universality of eta_3, established by its dual-resolution
construction above, now implies that every map M_1->Z with Z in Z_3
becomes an injective-factor map under that restriction. In particular,
any left Z_3 approximation of M_1 meets the new obstruction criterion.
The first approximation already meets it because its target restriction
is free. The third stage is still required, and its input depends on
the cokernel of the second approximation.

These statements extend to every characteristic-five field. Base extension
preserves the finite projective-resolution segments, their duals and
comparison maps. The constructed unit therefore remains universal over
the extended algebra, for all its modules, by the same argument. The finite
Hom spaces to projectives commute with scalar extension, so the 24-map
vanishing check also extends. This uses the construction proof; the saved
corner-check program explicitly does not claim to verify universality by
itself.

Exact commands and the local certificate/output paths are in the
[updated manifest](../../../results/homological-implications/ordinary-tensor-candidate.md).
The first certificate is reverified and the second unit is new partial
evidence. Both use the same QPA engine; neither supplies a complete
third-stage obstruction or an independent software verification.

The proposed short tensor certificate using the B-module N=(1,1), with
p the identity, fails its third-syzygy condition in the scratch diagnostic:
Omega(S_b tensor N), of vector (0,0,1,5), is not in Z_3 over F_5.
This rejects that particular certificate, not all value-two certificates.
The large second approximation is being reduced. Live process
state belongs in the [active record](../../auslander-reiten-smalo-book-problems/ACTIVE.md).

## Canonical implications

- The existing ordinary tensor counterexample retains its exact scope.
- The general obstruction now has a direct transpose construction and a
  second sufficient criterion using factorization through injectives,
  together with the whole-source restriction test for this candidate.
- Guo's ordinary-equality tensor alternative remains unresolved. The
  goal stays active, with 45 allocations and 33 resolutions; all parallel
  pool exclusions remain in force.
