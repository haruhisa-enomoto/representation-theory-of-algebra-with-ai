# Looking backwards and forwards along syzygy

Date: 2026-12-24T08:40:24+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional over any field k. Use finite left
modules, the stable category C_A modulo projectives and the
singularity category T_A=Dᵇ(A-mod)/per A. Write q:C_A→T_A and
use Ω for syzygy. Write

    K_A=K_ac(A-proj)

for the homotopy category of acyclic complexes with finite
projective terms, with no boundedness condition. Here degrees
are homological, so [1] raises homology degrees.

The following comparison has a description by modules, one by
pointwise finite homological functors, and one by dg diagrams:

    E_A : K_A → T_A.                                                   (1)

It is the comparison from the **inverse limit** under Ω to the
**direct limit** under Ω. We spell out the limits and which maps
are used. The first sees compatible choices through the entire
past and the second sees agreement far enough in the future.
The kernel on objects is exactly the part giving the [actual
sequences of finite predecessors](2026-12-24-012707-compatible-strings-of-syzygies-in-the-opposite-singularity-category.md).

## 1. The two limits

For P in K_A put P(n)=coker(P_{n+1}→P_n). The maps of P give
ΩP(n)≅P(n+1) stably. Define E_A P=qP(0). This is the functor
on maps too, since homotopies on the cokernel factor through a
projective. Equivalently take maps on the tail in high degrees
and use a truncation at 0. This is a triangle functor. Indeed
taking tails preserves shifts and mapping cones, as in the
[model of the quotient by tails](2026-12-24-062320-quasi-functors-to-a-singularity-category-are-represented-by-bimodules.md#1-maps-on-tails-of-projective-resolutions).

There is an additive equivalence of K_A with the category of
systems

    X_n∈C_A,          ΩX_n ≅ X_{n+1}        (n∈ℤ),

with the isomorphisms part of the data and maps commuting with
them. In particular the degree zero Hom comparison on P,Q is

    lim_{n→−∞} Hom_{C_A}(P(n),Q(n))
          → Hom_{C_A}(P(0),Q(0))
          → colim_{n→+∞} Hom_{C_A}(P(n),Q(n)).                         (2)

In the first expression take compatible families with transition
maps from n to n+1. In the last, take eventual classes with the
same transitions. The last space is Hom_{T_A}(E_A P,E_A Q).
The direct limit category allows an arbitrary starting module
at any integer stage n, sent to qX[n], with maps taken at a
common later stage. This is the usual stabilization formula,
also proved in [the family calculation](2026-12-24-063337-families-in-a-singularity-category-and-the-two-finitistic-dimensions.md#2-maps-and-objects).
In particular the image on each Hom space in (2) has finite
dimension even if one or both limits do not.

Here is a proof for the first limit. Replace each X_n by a
projective-free representative L_n. To realize a system by
minimal covers take the actual module at n to be Y_n=ΩL_{n−1},
with the given stable identification α_n:Y_n→L_n. Then
Ωα_n:ΩY_n→ΩL_n=Y_{n+1} can be represented by an actual
isomorphism. Indeed the restriction to the projective-free
part of Y_n is an isomorphism to L_n after choosing a lift,
by Krull-Schmidt and the radical property of maps through
projectives on projective-free modules. The projective summands
have zero syzygy. Splice the resulting covers. The diagrams
with the α_n commute stably by construction.

Given a compatible system of maps on cokernels, lift one of
them at any starting degree to a map of the projective
resolutions from there on. This gives the prescribed stable
maps in every higher degree. The equations for a chain map in
all degrees with these stable values are a system of scalar
linear equations in the matrix entries. Indeed the induced
maps on cokernels are linear on the subspace satisfying the
chain equations, and the space of maps through projectives is
a subspace. Conditions on a given cokernel use just the next
differential as well. Every finite subsystem has just been
solved. A system of scalar linear equations with finite rows
is solvable if every finite subsystem is, by extending the
linear functional on the row span. This gives fullness.

If a chain map is zero on all stable cokernels, its restriction
to the resolutions starting at any degree a is homotopic to
a map zero above a. Indeed lift the factorization at a through
a projective viewed as a stalk resolution and use comparison
of resolutions. Every finite set of the homotopy equations for
the original map is therefore solvable by starting low enough.
The same argument gives a global homotopy. This proves faithfulness.

For a minimal P, E_A P=0 iff P(0) has finite projective dimension,
equivalently P_n=0 for n≫0. A nonzero such P gives the successive
predecessors from its last nonzero projective. This proves the
kernel assertion.

## 2. Pointwise finite functors and duality of the evaluations

For Q∈K_{Aᵒᵖ} define

    h_Q(qM)=H₀(Q⊗_A M)

on bounded left complexes. This is a pointwise finite covariant
homological functor on T_A. The [finite-value theorem](2026-12-24-012600-what-pointwise-finite-homological-functors-remember.md)
gives an equivalence Q↦h_Q, including all natural transformations.
Use h_P(qN)=H₀(N⊗_A P) on T_{Aᵒᵖ} for P∈K_A. There is a natural
identification

    h_Q(E_A P) ≅ h_P(E_{Aᵒᵖ} Q).                                       (3)

In fact both are Tor₁^A(Q(−1),P(0)) after a dimension shift,
or symmetrically Tor₂^A(Q(−1),P(−1)). For example the resolution
of Q(−1) starting with Q_{−1} computes the first expression.
To compare the two Tor₁ formulas shift using the short exact
sequences for the projectives in degree −1. This proof also
gives naturality on homotopy classes. For shifts use the same
identity with shifted complexes.

The enhanced version of (1) is intrinsic to either dg singularity
category. Indeed by [the diagram formula](2026-12-24-063017-duality-by-taking-tails-of-complexes-of-vector-spaces.md#1-a-general-formula)
with the trivial filter and then with the filter of tails, it
is postcomposition

    rep_dg(𝒮_{Aᵒᵖ},𝒱) → rep_dg(𝒮_{Aᵒᵖ},𝒢),

where 𝒱 consists of complexes of termwise finite vector spaces
with all maps and 𝒢 uses germs in high homological degrees.
Here 𝒮 denotes the enhanced singularity category. The second
category is equivalent to 𝒮_A and gives the other-side
description too.

## 3. A uniform comparison when T_A is Hom-finite

Assume T_A Hom-finite. Then **E_A is fully faithful**. Its image
consists of the objects Z for which every shift of Z is represented
by an unshifted module. Equivalently, in the product ∏_{j∈ℤ} T_A
the family (Z[j]) belongs to the thick subcategory generated by
all families of finite sums of one fixed classical generator of
T_A, with multiplicities allowed to vary.

For the proof use the [family comparison](2026-12-24-063337-families-in-a-singularity-category-and-the-two-finitistic-dimensions.md)
π from the singularity category of families to families in T_A.
It is fully faithful. In particular for all pairs M,N of finite
modules and all maps qM→qN there is one a≥0 such that all these
maps lift to stable maps Ω^a M→Ω^a N. Take the family of **all**
such maps. Similarly every family of equalities between lifts
at a common stage becomes equality in the stable category after
one further common number of syzygies. This follows by faithfulness
and equality in the filtered colimit of products. We take small
skeleta when indexing such families.

Given a singular map E_A P→E_A Q, shift it to maps on all
qP(n)→qQ(n) by the transition isomorphisms. Lift simultaneously
at stage a, and impose compatibility with the transitions using
a common further stage. The result is a map of actual systems
of stable modules, since a uniform translation of ℤ omits no
index. This gives fullness in (2). A map in the kernel has all
its coordinates zero after q. A common further stage kills them,
so the map is zero already by compatibility. This gives faithfulness.

For the image, necessity follows from qP(n)≅E_A P[−n]. Conversely
choose qM_n≅Z[−n] for all n. Lift the family of isomorphisms
qΩM_n≅qM_{n+1} with their inverses and the two equations at a
common stage. This gives a system as in Section 1, after a fixed
reindexing, realizing Z. Finally by [the image of π](2026-12-24-065540-when-an-ordinary-singular-equivalence-gives-an-equivalence-on-the-opposite-side.md#2-recovering-coherent-lifts-from-ordinary-categories)
the stated thick generation means that all shifts have module
representatives after one common shift, and this is the same
condition since the shifts run through ℤ.

## 4. A criterion on one side for Hom-finiteness on both

**Theorem.** The following conditions are equivalent.

1. T_A and T_{Aᵒᵖ} are Hom-finite.
2. T_A is Hom-finite and q:C_A→T_A is essentially surjective.
3. For an infinite index set the comparison π on finite modules
   on the left is an equivalence.
4. T_A is Hom-finite and all sufficiently high minimal syzygies
   of finite left modules occur as cokernels of acyclic complexes
   of finite projectives, with one common threshold.

Any condition can instead be imposed on the right. Under these
conditions there is a **duality**

    D_A : T_Aᵒᵖ ≃ T_{Aᵒᵖ},                                             (4)

induced by a dg quasi-equivalence. The inverse duality is the
same construction on the other side. Both evaluations (1) are
equivalences. On both singularity categories every pointwise
finite k-linear homological or cohomological functor is representable.
In particular there is a Serre autoequivalence.

**Proof of 1⇒2 and duality.** For X∈T_A the covariant representable
Hom_{T_A}(X,−) is pointwise finite. Write J_A X for the corresponding
object of K_{Aᵒᵖ} by Section 2 and put D_A X=E_{Aᵒᵖ} J_A X. The
definition on arrows is contravariant Yoneda. Similarly use D_{Aᵒᵖ}.
Both are fully faithful by Section 3 applied on both sides. By (3),

    Hom_{T_A}(X,D_{Aᵒᵖ}Y) ≅ Hom_{T_{Aᵒᵖ}}(Y,D_A X)

naturally in X,Y. This is an adjunction after taking one opposite
category, so full faithfulness on both sides gives an equivalence.
In particular E_A and E_{Aᵒᵖ} are dense. By Section 3 this proves
2. It also gives density of both J's by full faithfulness of E.
Thus all pointwise finite covariant homological functors are
representable. By (4) this also holds in the contravariant
direction. Representing the pointwise duals of Hom in both
variances gives the two inverse Serre functors by Yoneda.

For the dg assertion send X to the diagram of derived maps
from X on 𝒮_A. It takes values in complexes with pointwise
finite cohomology. In the derived category of vector spaces such
complexes are represented by objects of 𝒱. More explicitly a
complex V represents the right 𝒱-module Homₖ(−,V) restricted
to 𝒱 whenever each cohomology is finite-dimensional, since it
is homotopy equivalent to its cohomology. Thus the dg Hom
bimodule gives a quasi-functor to rep_dg(𝒮_A,𝒱) by resolving
the diagrams, with the indicated Yoneda action on H⁰. Here
one can use the functorial bar resolution of diagrams, which
is dg in the extra variable. Postcompose with the tail functor.
This induces D_A by Section 2. It is an equivalence on H⁰, so
is a quasi-equivalence because the categories are pretriangulated
and all shifted Homs are computed by H⁰. In particular (4)
is exact with the opposite triangulation.

**Proof of 2⇒1.** We supply the converse since the opposite
singularity category need not be Hom-finite just because the
left one is. Write T=T_A, C=C_A. Keep the common lift a from
Section 3. There exists a k-linear additive functor H₀:T→C with

    H₀ q ≅ Ω^b

for some b≥a. Here the isomorphism is natural on stable maps.
To see this, take a category with the objects of C and morphisms
Hom_T(qM,qN). It is equivalent to T by 2. Choose the lifts at
a, then impose in one family all the equations for sums, scalar
multiplication, identities and composition, and equality with
the given Ω^a f on each stable map f sent by q. These equations
hold after q, so they hold after one further common number of
syzygies by Section 3. This gives H₀.

Set H(Z)=H₀(Z[−a]). For any finite right A-module W the functor

    Z ↦ Tor₁^A(W,H(Z))                                                  (5)

is pointwise finite homological. Indeed for a triangle X→Y→Z→
use 2 to write Y,Z as module images. Shift down by a and lift
the arrow Y→Z as a stable module map. Add a projective to its
source to make the map onto. Its kernel sequence represents
the shifted triangle up to isomorphism. Thus applying H to
the three terms and two maps gives the corresponding sequence
of b-th syzygies in C. Exactness in the middle after Tor₁ is
the ordinary Tor sequence by dimension shifting. Rotating
triangles gives the assertion on all terms.

On qM the functor (5) is naturally Tor_{a+b+1}^A(W,M).
For a representing Q∈K_{Aᵒᵖ} on the functor side of Section 2,
this is also Tor₁^A(Q(−1),M). By the stable transpose formula

    Tor₁^A(U,−) ≅ Hom_{C_A}(Tr U,−),

natural transformations here are exactly stable maps on the
right, in the original direction. This formula follows by
dualizing the first projectives of a presentation and factoring
out the maps through projectives, as in [the adjoint proof](2026-12-24-065248-a-left-adjoint-after-a-bounded-number-of-syzygies.md).
Hence Q(−1)≅Ω^{a+b}W stably. Since E_{Aᵒᵖ} Q is the singular
image of Q(0), all right modules occur up to shift and E_{Aᵒᵖ}
is dense.

It remains to control maps in its target. Take Q,Q' in K_{Aᵒᵖ}.
Each stable map Q(n)→Q'(n) gives by the same transpose formula
a natural transformation, on M∈C, between

    h_Q(qM[−n−1])    and    h_{Q'}(qM[−n−1]).

Going one step further under Ω corresponds to precomposition
by Ω on M, using dimension shift on both sides of Tor. Concretely
the two identifications use the boundary maps for the two
projective covers. They commute up to the fixed boundary sign,
which cancels in conjugating a map. After a steps this
transformation is natural with respect to **all** maps in T
between the qM[−n−a−1]. Indeed shift a given map by n+a+1,
lift it at a and use naturality there. By 2 these objects cover
T up to isomorphism, so the transformation extends uniquely to
one between h_Q and h_{Q'}. By Section 2 this is a map in
K_{Aᵒᵖ}, with the prescribed stable map at n+a. This proves
fullness in (2). Faithfulness also follows, since a transformation
zero on a whole shift of qC is zero.

Finally Nat(h_Q,h_{Q'}) embeds by restriction into the natural
transformations on qC, finite-dimensional by the stable transpose
formula at n=−1. Thus T_{Aᵒᵖ} is Hom-finite, as required.

**The remaining criteria.** The equivalence with 3 follows
directly from the [family theorem](2026-12-24-063337-families-in-a-singularity-category-and-the-two-finitistic-dimensions.md). Condition 4
implies 2 by shifting the chosen acyclic complexes. Conversely in
2, E_A is dense by Section 3. For all finite modules at once
choose singular isomorphisms to cokernels of acyclic complexes
and lift these isomorphisms stably after one common power of Ω.
One more syzygy makes the isomorphisms actual, using minimal
representatives for the acyclic complexes. This gives 4.

The result detects a property of the **two categories**, without
a hypothesis on regular injective dimensions. In particular one
should distinguish the acyclic complexes in (1) from the totally
acyclic ones, where exactness of the projective dual is also
required.
