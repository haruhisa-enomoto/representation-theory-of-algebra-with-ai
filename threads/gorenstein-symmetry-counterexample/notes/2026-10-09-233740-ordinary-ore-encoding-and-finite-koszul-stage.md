# An ordinary Ore extension contains a perfect weight encoding

Date: 2026-10-09T23:37:40+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

Let P be the graded five-generator algebra of claim25 over Q, and let
δ be its degree derivation. Form the ordinary Ore extension

    B=P[h;δ],       h a=a h+δ(a).

This is a six-generator, ten-relation ordinary finitely presented algebra:
the five relations of P, and the five commutation relations with h. The
relations of P are homogeneous, so δ respects them. The Ore normal form
B=⊕_(i≥0) P h^i establishes that right multiplication by h is injective.

## A cyclic perfect module of zero Euler class

Put N=B/Bh. It has the specified projective resolution

    K=[B --right multiplication by h--> B],   degrees -1,0.

Thus N is perfect and [N]=0 in K_0(Perf B). As a left P-module N=P,
and h acts on P_d by the scalar d. The internal grading is therefore
encoded by an ordinary operator, with no generalized inverse added.

For every degree-zero idempotent r∈R=P_0, the right action of r commutes
with the differential. The summand

    Kr=[Br --h--> Br]

is a projective resolution of Nr, so [Nr]=0 as well. In particular each
primitive coordinate idempotent r_n from claim25 gives the ordinary
weight module W_n=Nr_n. It is perfect and has zero ambient Euler class.
These are the underlying Fock modules with h recording their integer
weights. Distinct Fock labels remain distinct as B-modules.

## The complete derived endomorphism algebra

The ordinary endomorphism algebra of the left B-module N is R^op:
an endomorphism is determined by the image of 1, which must lie in
ker(h:N→N)=P_0. Applying Hom_B(K,N) gives the two-term complex

    N --h--> N,                       degrees 0,1.

The degree decomposition of P and invertibility of nonzero integers in
Q imply that its cohomology is R in degrees0 and1 and zero elsewhere.
This calculation has a strict multiplicative representative. Let
E=Q[η]/(η²), with |η|=1 and zero differential. On K, let r∈R act on the
right in both terms, and let η act by the identity map from degree-1 to
degree0 and by zero from degree0. This is a right action of the dg algebra

    S=R tensor_Q E.

It commutes with the differential with the graded signs. The induced map
S^op→End_B^dg(K) is a quasi-isomorphism: the classes of r and rη map to
the two displayed copies of R, and there is no other cohomology. Here the
sign in the dg opposite does not change η²=0. Consequently the explicit
functor

    K tensor_S^L - : Perf(S) → Perf(B)

is fully faithful with essential image thick(N). One can verify full
faithfulness first on the regular generator S using the quasi-isomorphism
above, and then extend over shifts, cones and direct summands in each
variable. Its image is perfect because K is left B-perfect.

## Compact reset inside the ordinary ambient category

The source isomorphism R≅Q×M_2(R) extends to

    S≅E×M_2(S)

as dg algebras. Projection to the matrix factor followed by Morita
compression defines H_S; column inflation defines its right adjoint G_S.
They are exact on dg modules, preserve perfect objects, and H_S G_S=Id
with the actual adjunction counit. The projective objects

    Z_n=S tensor_R Y_n

have exact H_S-lifetime n+1 and G_S Z_n=Z_(n+1). Under the fully faithful
functor above they map to W_n: K tensor_R Y_n is the corresponding
idempotent summand Kr_n (up to the chosen primitive coordinate label).
Thus thick(N), a full triangulated subcategory of the perfect category
of an ordinary finitely presented algebra, carries the compact reset and
its actual compact adjoint, with compact Euler-zero ordinary witnesses.

This avoids the noncompact ordinary coinduction in the generalized-inverse
marker model. No assertion extends these functors to all of Perf(B).
Nor is thick(N) asserted to be admissible there.

## Boundary for the next enlargement

This is an intermediate ordinary encoding, not a finite-dimensional
algebra and not a GSC counterexample. Its ambient Euler cancellation is
explicit at the level of projective resolutions. However, merely changing
the ambient category does not remove every intrinsic K_0 obstruction.
A proposed finite functor landing entirely in thick(N), globally
intertwining H_S and carrying the regular S class, can still be tested in
K_0(Perf S), where the regular class is nonzero and H_S acts by doubling.
It is nonzero because pairing against the augmented coordinate module
Y_0 (η acts by zero) takes [S] to dim_Q Y_0=1. Claim26 therefore still
excludes that particular global finite lift.

A later construction must change the global extension, or encode selected
witnesses through complexes while controlling its additional defect
objects. The present result supplies a concrete perfect ordinary module,
its strict dg endomorphism model, and an actual compact adjunction on its
thick category for that staged construction. No computation is used.

## A finite ordinary stage with actual cancelling witness complexes

There is also a single explicit finite-dimensional algebra feeding this
ordinary encoding. Enlarge the presentation of B by two redundant
symbols u=x1*y2 and v=x2*y1. Retain the five relations of P and the five
weight commutation relations, and add

    u=x1*y2,  v=x2*y1,  hu=uh,  hv=vh.

These fourteen relations present the same B; every monomial has length
at most four in the eight generators x1,x2,y1,y2,t,h,u,v.

Define a finite k-linear category C with objects 0,1,2,3,4. Between each
successive pair put nine arrows, labelled a and the eight generators.
Impose a_i g_(i+1)=g_i a_(i+1) for every generator and every adjacent
pair of levels. For each of the fourteen defining relations of B, let d
be its maximal word length. Replace each monomial of length l by the
corresponding labelled path followed by d−l copies of a. Impose this
homogeneous path relation at every starting level where the resulting
length-d path fits. The empty monomial is the all-a path. This is a
finite explicit quiver-and-relations prescription.

The category algebra is ordinary and finite-dimensional. Before taking
relations its dimension is

    5+4·9+3·9²+2·9³+9⁴ = 8303,

so dim C≤8303. All nonidentity paths strictly increase the vertex. An
induction on the vertices in a projective resolution of the simples
therefore gives global dimension at most four. No exact dimension or
minimal presentation is needed for this construction.

Send each vertex projective to the left B-module B; send a to its
identity and a generator arrow g to right multiplication by g. The
relations hold by their definition, so this specifies an exact functor

    L:Perf(C)→Perf(B).

Here projectives mean the representable right modules of the path
category; an opposite convention for the category algebra changes all
source module sides consistently. This specifies the arrow maps without
relying on a matrix-action convention. L preserves perfect objects.
Localizing all four a-arrows identifies the vertices and recovers B
(up to the resulting five-by-five matrix algebra). No homological
localization assertion is used.

The two-term source complex given by the h-arrow between levels0 and1
has image K and hence N. More generally, use the polynomials w_n(u,v,t)
for the primitive coordinate idempotents r_n from [the finite-linearization note](2026-10-09-230958-finite-linearizations-and-integral-counit-obstruction.md). Let Λ_n be its affine-linear Higman matrix for 1−w_n. Thus invertible
row and column operations over R identify Λ_n with diag(1−r_n,I).
All its entries commute with h in B. The corresponding commutations
already hold as length-two paths in C: these use ht=th, hu=uh, hv=vh,
and the relations moving the a-arrow between levels.

Take the ordinary two-direction Koszul complex for the matrices hI and
Λ_n, using vertex-projective sums at levels0,1,2 and external degrees
−2,−1,0. The middle term has twice the rank of the outer terms. The
commutation relations make the composite differential zero, so this is
an actual three-term perfect object X_n of the finite ordinary C.
Its image is the same Koszul complex over B. The Higman row and column
operations commute with h, because all their entries lie in R. They
therefore reduce this image to the Koszul complex of h and 1−r_n,
plus contractible summands. Since right multiplication by h is injective,
first taking that cohomology leaves cone(1−r_n:N→N). The actual
idempotent splitting then gives

    L(X_n) ≅ W_n direct_sum W_n[1].

In particular, all these images lie in thick(N) and have the exact reset
lifetime n+1 under the compact reset transported from Perf(S). This is
an explicit finite ordinary stage carrying the selected cancelling
witnesses, with a uniform three-term shape and no bound on their ranks.

The vertex projectives themselves map to B, outside the specified reset
category thick(N). No finite C-bimodule extending that reset is asserted.
The unsolved next step is to construct such a finite-stage endofunctor
on the relevant witness complexes and control its actual regular counit
defect. A global finite lift factoring wholly through thick(N) would
still encounter the intrinsic K_0 restriction above. This staged
construction does not silently make that stronger assertion.
