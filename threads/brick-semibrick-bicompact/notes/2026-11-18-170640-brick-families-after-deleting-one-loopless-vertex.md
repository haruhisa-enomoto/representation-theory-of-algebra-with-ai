# Brick families after deleting one loopless vertex

Date: 2026-11-18T17:06:40+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a basic finite-dimensional algebra over an algebraically
closed field k. Modules are finite left modules. Delete a vertex i,
put e=1−eᵢ and B=eAe, and let Sᵢ be the simple at i.

**Theorem.** Suppose i has no ordinary loop. If infinitely many
pairwise nonisomorphic A-bricks X have eX in the additive closure
of a fixed finite list of B-bricks, A has infinitely many pairwise
Hom-orthogonal bricks of one ordinary dimension vector. In particular,
ordinary brick Brauer–Thrall II and the fixed-vector semibrick assertion
hold for A whenever B has finite representation type and every
indecomposable B-module is a brick. This includes representation-directed
B. There is no condition on arrows between i and the remaining vertices,
on paths that return to i, or on the relations among such paths.

If B is brick-finite and the indecomposable summands of eX for each
of infinitely many such X are pairwise Hom-orthogonal up to isomorphism,
the family can be chosen stable at one integral A-weight. Here the
summands are still required to be bricks.

When the restrictions are powers of just one fixed corner brick V,
the loopless assumption can also be dropped. The conclusion is a
fixed-vector semibrick, stable at one integral weight whenever V is
stable. It follows from the two-simple theorem applied to a local
framing at i.

## Submodules over the corner

Put R=A/AeA, a local algebra. For a B-module M use the additive
functors J(M)=Hom_B(eA,M), I(M)=AeJ(M) and W(M)=J(M)/I(M). If
X has no Sᵢ in its socle, its unit embeds it in J(eX). For a fixed
identification eX=M the lifts are precisely the preimages in J(M)
of the R-submodules of W(M). A map X→X' is uniquely determined by
h:M→M' on the corner. It exists exactly when W(h) takes the chosen
submodule into the target submodule. This follows by naturality of
the unit and exact restriction to e. [Corner comparison and fibres](2026-11-18-170245-corner-restriction-and-the-top-socle-multiplicities-of-large-bricks.md#the-fibres-over-one-corner-module).

Here is a form that also applies when i carries loops. Fix s≥0 and
let W₋(M)=rad(R)ˢ⁺¹ W(M), W₊(M)=rad(R)ˢ W(M) and F(M)=W₊(M)/W₋(M).
This is a vector space at i. Consider cogenerated lifts whose
submodule in W(M) lies between W₋(M) and W₊(M). Write X(M,U)
for the lift defined by a subspace U⊆F(M), and write X₋(M)=X(M,0).
Then

    Hom_A(X(M,U),X(M',U')) = {h∈Hom_B(M,M') : F(h)U⊆U'}.

Both inclusions on either side of the radical layer are functorial,
which proves the formula. It also shows that all subsequent
ordinary-family conclusions apply to infinitely many cogenerated
bricks in any one such layer. Duality gives the corresponding
statements for generated bricks. When i is loopless, R=k and s=0
includes every cogenerated lift. Every nonsimple brick has either
no Sᵢ in its socle or no Sᵢ in its top, since a nonzero map through
a common simple top and socle would be a noninvertible endomorphism.
Dualizing an infinite subfamily in the latter case returns to the
cogenerated case over the opposite algebra.

## The poset of summands and the Kronecker family

Write the corner modules as direct sums from the finite list of
pairwise nonisomorphic bricks Vₐ. If dim F(Vₐ)≥2 for a listed brick,
the inverse images of distinct lines already give a fixed-vector
semibrick. Every nonzero map between two such objects must restrict
to a scalar isomorphism and hence preserves the line. If Vₐ is stable,
the [lifted weight](2026-11-18-170245-corner-restriction-and-the-top-socle-multiplicities-of-large-bricks.md#the-fibres-over-one-corner-module)
stabilizes all these inverse images.

Assume therefore that every F(Vₐ) has dimension at most one. Retain
an infinite subfamily in which exactly the same set P of summand
types occurs. Each of their multiplicities nₐ is positive. If
F(M)=0 there is only the lift X₋(M) and its endomorphism algebra
is End_B(M). A brick among these must have M equal to just one Vₐ,
so this accounts for only finitely many. For the remaining objects
the kernel of End_B(M)→Endₖ F(M) is zero. Indeed its elements
preserve U and therefore lift to endomorphisms of the brick. The
only scalar acting as zero on the nonzero space F(M) is zero.

Every F(Vₐ) for a∈P is thus one-dimensional, by applying this
injectivity to a summand projector. Each map space Hom_B(Vₐ,V_b)
injects into Homₖ(F(Vₐ),F(V_b)), by taking one matrix entry of
End_B(M). Define a≤b when that map space is nonzero. Composition is
transitive since the composite on the one-dimensional spaces is
nonzero. Comparability in both directions makes both composites
nonzero scalars, whence a=b. Choosing bases of the lines identifies
the allowed maps with scalars and their composition with scalar
multiplication.

Consequently X(M,U) is described by an inclusion
U↪⊕ₐ kⁿᵃ. Its maps are linear squares whose ambient blocks from
a to b are arbitrary for a≤b and zero otherwise. This describes
all subspaces and multiplicities on P, including zero multiplicities.
It is important that the maps between the summands act faithfully.
Taking a poset of nonzero maps without this property would lose
endomorphisms of the lifts.

Adjoin a greatest element ω to P. Use the right incidence modules
of Göbel and Simson, represented by vector spaces with maps from
smaller to greater vertices. A prinjective module here restricts to
a projective on P and has an arbitrary vector space at ω. Write
Pₐ for the projective on P supported on the upper set of a. One
has Hom(P_b,Pₐ)=k for a≤b and zero otherwise. The canonical basis
maps compose as the incidence maps. If the projective part is
⊕ₐ Pₐ⊗Eₐ, all maps to the peak are determined by a single linear
map f:⊕ₐ Eₐ→H, where H is its space at ω. This follows by choosing
the map to ω on the generating copy of Eₐ at a. A complement of
im f in H splits off a sum of copies of the peak simple. Thus f is
surjective for each indecomposable other than the peak simple.

Dualizing f gives exactly the inclusion used above, with Eₐ dual
to the multiplicity space for Vₐ. Dualizing its morphism square
likewise transposes the allowed blocks. This gives a contravariant
equivalence between the peak-surjective prinjectives and the lifts
on P. The infinitely many input bricks therefore give infinite
prinjective type. Göbel and Simson's Theorem 1.7(a),(d) gives a
full faithful exact embedding of the Kronecker module category into
these prinjective modules before the peak-surjectivity restriction.
[Göbel–Simson, *Embeddings of Kronecker modules into the category of prinjective modules and the endomorphism ring problem*, pp. 216–217](https://matwbn.icm.edu.pl/ksiazki/cm/cm75/cm7527.pdf).

Take the Kronecker modules of dimension (1,1) with arrow pair (1,λ).
They have scalar endomorphisms and zero Hom between distinct λ.
Every image is indecomposable and is an extension of the images
of the two simple Kronecker modules, both nonzero. In particular
it is not the peak simple, so f is onto. Exactness fixes the poset
dimension vector. This fixes dim H and every projective multiplicity
on P, by triangularity of the projective dimension vectors in any
linear extension of P. The corresponding A-lifts thus have the
same M and dim U. Their classes are [X₋(M)]+dim(U)[Sᵢ]. The Hom
description gives the asserted fixed-vector semibrick.

For a brick-infinite, brick-discrete A and a loopless i with
brick-finite B there is a concrete necessary failure of the
hypothesis. All but finitely many A-bricks have a nonbrick
indecomposable summand V in eX. In the cogenerated case End_B(V)
acts faithfully on W(V), so dim W(V)≥2. In the generated case
the dual statement holds for the kernel of Ae⊗_B V→I(V).
Indeed a zero layer for the entire module leaves only a corner
brick, and otherwise the endomorphism kernel argument applies
also to summands with nonscalar endomorphisms.

## A common stability weight for four incomparable summands

Suppose V₁,…,V₄ are pairwise Hom-orthogonal B-bricks with F(Vₐ)≠0.
Suppose they are stable for a common integral weight θ and their
classes are linearly independent over ℚ. Both hypotheses hold if B
is brick-finite, by the [equal-class test and simultaneous stability](2026-11-18-120607-equal-composition-classes-characterize-all-wide-approximation.md#from-the-finite-test-to-simultaneous-stability).
If some F(Vₐ) has dimension at least two the single-brick construction
above suffices. Otherwise choose a basis of each of the four lines.
For λ∈k outside {0,1}, put M=⊕ₐVₐ and take Uλ to be the image of

    k² → k⁴,        (x,y) ↦ (x,y,x+y,x+λy).

A morphism X(M,Uλ)→X(M,Uμ) acts diagonally on the four coordinates.
On the parameter plane its first two coordinates specify a diagonal
matrix. The third forces both diagonal values to agree, and the
fourth forces the common value times λ−μ to vanish. This gives
scalar endomorphisms and zero Hom between different members.

Put dₐ=dim eᵢX₋(Vₐ). By independence choose a rational B-weight χ
with χ[Vₐ]=−2dₐ−1 for each a. On e use Nθ+χ and at i use weight
2. All X(M,Uλ) have weight zero. Their common composition vector
bounds all submodule vectors, so a single integer N suffices to
give negative weight to every submodule Z with θ[eZ]<0.

Every nonzero Z has eZ≠0 by cogeneration and θ[eZ]≤0 by
semistability of M. At equality eZ is a subobject in the abelian
category of θ-semistable modules. M is a sum of four pairwise
nonisomorphic simples there, so eZ=⊕ₐ∈T Vₐ inside M for a
nonempty subset T. The module Z lies in J(eZ)∩X(M,Uλ), whose
dimension at i is

    Σₐ∈T dₐ + dim(Uλ ∩ kᵀ).

Indeed all the functors used split on this coordinate direct sum.
Every two coordinate forms of Uλ are independent. For m=|T|≤3
the intersection dimension is max(0,m−2). The weight of Z is
therefore at most −m+2max(0,m−2), strictly negative. For T full
a proper Z loses dimension at i and again has negative weight.
Clearing denominators gives one integral stability weight, in
every characteristic. Duality supplies a weight with the reversed
sign in the generated case.

Finally, if the infinitely many input bricks use only corner
semibricks, brick-finiteness allows us to fix their common finite
support and orientation. In the scalar-line case P is an antichain.
With at most three elements its one-peak quiver is a Dynkin star
(types A or D₄), of finite representation type. Thus infinite
input in this case forces at least four elements and the preceding
construction applies. The argument also works for any fixed finite
corner semibrick with independent classes and a common stability
weight, without further assumptions on B.

## One corner brick with arbitrary loops at the deleted vertex

Fix a B-brick V, put W=W(V) and write w=dimₖ W. Use the triangular
algebra with diagonal blocks k,R and lower left bimodule W. Its
left modules are triples (E,N,f) with E a k-space, N an R-module
and f:W⊗ₖE→N an R-map. It has exactly two simples. For f surjective
put U=ker f. Maps between such triples are precisely the linear
maps g:E→E' with (1⊗g)U⊆U'. Since End_B(V)=k these are precisely
the maps between the corresponding A-lifts with corner V⊗E and
submodule U⊆W⊗E of the full coinduction quotient. In particular
this correspondence preserves all Hom spaces and isomorphism
classes. It uses arbitrary submodules of W⊗E.

Every brick of the triangular algebra with E,N both nonzero has
f surjective. A nonzero cokernel would have a quotient isomorphic
to the unique R-simple, which embeds in N. The composite gives a
nonzero endomorphism with component zero on E. The only bricks with
one part zero are the two ordinary simples. Hence infinitely many
distinct cogenerated A-brick lifts with restriction in add(V) imply
that this triangular algebra is brick-infinite. The [two-simple
theorem](../CLAIMS.md#1-demonets-conjecture-and-its-network-consequences-hold-for-algebras-with-two-simples)
gives a common-vector, common-integral-weight stable family there.
Discarding the two ordinary simples gives surjective framings of
common dimensions n=dim E and m=dim N. Their kernels have dimension
u=wn−m. The A-lifts consequently have one vector and give an infinite
semibrick even when stability of V is unknown.

Suppose V is stable at θ. The value of the framing weight at the
R-simple is strictly negative, since it occurs as a proper
submodule of every mixed triple. For 0≠H⊊E, form the generated
submodule with source H and R-part f(W⊗H). Using total weight zero
and the sign at R, the strict stability inequality reads

    n dim(U ∩ (W⊗H)) < u dim H.

Write a=|V|, d=dim eᵢI(V) and ℓ_B for corner composition length.
Take weight na at i and N₀θ−(nd+u)ℓ_B on e. Its value on each
lift is zero. For large N₀ it is strictly negative on submodules
Z with θ[eZ]<0, uniformly by the fixed vector. At θ[eZ]=0 the
nonzero corner submodule has the form V⊗H inside V⊗E, since V is
simple in the θ-semistable category. For proper H its dimension
at i is at most d dim H + dim(U∩(W⊗H)), by restricting the lift
to J(V⊗H). The displayed inequality gives strictly negative weight.
For H=E a proper Z loses dimension at i, which gives the same sign.
Cogeneration excludes a nonzero Z with eZ=0. This gives the claimed
common A-weight. Applying the proof to duals deals with generated
lifts and the dual induction kernel.

In particular, when A has no fixed-vector infinite semibrick, for
every corner brick V both the coinduction quotient and the dual
induction kernel define brick-finite two-simple framing algebras.
The same necessity holds under absence of a stable family whenever
V is stable. This tests one coefficient module even if restrictions
of the large A-bricks involve many different corner modules.
