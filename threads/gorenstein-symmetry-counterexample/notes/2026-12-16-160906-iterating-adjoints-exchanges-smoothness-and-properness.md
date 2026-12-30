# Iterating a functor and its adjoint exchanges properness and smoothness

Date: 2026-12-16T16:09:06+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let 𝓒=per A be a smooth proper k-linear category over a field, in
a dg enhancement, with left modules. Take an adjoint pair G ⊣ F
of enhanced exact endofunctors. Write 𝓒_F and 𝓒_G for the stationary
filtered colimits under F and G respectively, allowing idempotent
completion. At a common stage one computes the maps in 𝓒_F by

    colim_n RHom_𝓒(Fⁿ X,Fⁿ Y),

and likewise for G. Neither functor is assumed fully faithful.
Proper means finite total cohomology of all mapping complexes.
Smooth means that the diagonal is a perfect bimodule.

**Theorem.** The following conditions are equivalent.

1. 𝓒_F is proper.
2. 𝓒_G is smooth.
3. The following finite witness exists. On perfect bimodules use
   ΓZ=G Z F, viewing Z as a functor. Set U_r=Γ^r A, with A the
   identity, and use the counit to form

       ⋯ → U₂ → U₁ → U₀=A,       U_{r+1}→U_r = Γ^r(GF→1).

   There exist r≥0, l>0 and a splitting U_r=X⊕Y such that the
   composite from U_{r+l} to U_r has matrix

       Γ^l X ⊕ Γ^l Y  →  X ⊕ Y,         [ α   0 ]
                                          [ 0   0 ]

   with α invertible.

If these conditions hold, the same perfect bimodule X controls the
maps in 𝓒_F and the diagonal of 𝓒_G. At any common stage,

    RHom_{𝓒_F}(P,Q) ≃ RHom_𝓒(X P,Q).                                  (1)

Inducing X along the stage-zero functor to 𝓒_G in both variables
gives its diagonal. With the indexing here, this last assertion uses
stage **zero**, even when the splitting uses U_r for large r.
Interchanging smooth and proper in the first two conditions gives
another equivalence.

In the [Gorenstein symmetry setting](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md), with A the
ordinary directed algebra and F the exact embedding, the result is

    Dᵇ(qgr T_A(F A)) is proper
              ⇔
    E = colim_m End_{right A}(F^m A) is homologically smooth.           (2)

The right side refers to an **ordinary** ring. The equivalence also
holds for any fully faithful exact F on a split directed algebra
with the stated generator condition in §4. It relates the Yoneda
question left by the [test for extra triangulated maps](2026-12-16-160302-the-first-maps-missed-by-the-heart-and-negative-cohomology-at-infinity.md)
to the ordinary algebra of infinite predecessors. This note does
not presume either condition for the original embedding.

## 1. One inverse system

Write G,F also for their kernel bimodules. On bimodules Γ is
derived tensor on the two sides. Finite-total bimodules over A are
perfect by smoothness: tensor a finite diagonal construction over
Aᵉ with the given module, using smoothness of Aᵉ obtained by tensoring
the diagonal constructions. Conversely perfect bimodules are finite
by properness. Similarly every exact finite-valued module on 𝓒 is
representable. In particular adjoints exist in both directions:
represent the two finite Hom functors with the other variable fixed,
using the opposite category for one of them. The usual kernel
description used here can be obtained by evaluating the functor
on the regular object with its endomorphism action and extending
back from the regular object by cones and retracts.

Let 𝓓=per(Aᵉ). Write D for k-duality, interchanging sides.
By adjunction

    RHom_𝓒(F^n P,F^n Q) ≃ RHom_𝓒(U_n P,Q).

The transition is precomposition with U_{n+1}→U_n by the counit.
In particular for P=A,Q=D A the complex on the right is D U_n.
Hence condition 1 is equivalent to compactness of

    M = colim_n D U_n       in D(Aᵉ).                                  (3)

Indeed if 𝓒_F is proper this complex is finite-total, hence compact.
For the converse the regular object and its k-dual each generate 𝓒,
the latter by perfectness on the opposite side and k-duality.
So finiteness for this pair propagates to all pairs at a common
stage. Retracts do not affect the criterion.

Put H=D Γ D on 𝓓, extended by colimits. This commutes with (3),
and H M≃M by removing the first term. We will compare the compactness
of this colimit with that of a second one going in the opposite
direction through the **same maps** of 𝓓.

## 2. The diagonal of the other colimit

Let j_s:𝓒→𝓒_G be the functor from stage s. It satisfies
j_s≃j_{s+1}G. Write J_s for induction of bimodules in both variables
along j_s. Then

    J_s Z ≃ J_{s+1}(Γ Z).

Indeed induction along G sends the exterior product
RHom(−,P)⊗RHom(Q,−) to RHom(−,G P)⊗RHom(G Q,−), which is the
kernel of G Z F for the original exterior-product kernel Z.
This computation is natural on exterior products with their
endomorphism actions and hence on all perfect kernels. Thus J_s
takes perfects to perfects, with the following calculation of maps:

    RHom(J_s Z,J_s Z′) ≃ colim_a RHom_𝓓(Γ^a Z,Γ^a Z′).                (4)

For exterior products this follows from the corresponding formula
on 𝓒_G and cofinality of the diagonal indexing the two factors.
Extend by exactness and summands.

There is an identification of bimodules

    diag(𝓒_G) ≃ colim_s J_s A,                                         (5)

with transitions given by the very same counit J_{s+1}(U₁→A).
Here are details of the comparison. The stage map J_s A→diag
is induced by j_s on mapping complexes. The adjoint presentation of
the map for G on the two slots of the diagonal is GF→1: restriction
in one slot uses RHom(G Q,V)=RHom(Q,F V), followed by evaluation.
To see that (5) is an equivalence, evaluate at j_b P,j_b Q, taking
only s≥b. In the coend for J_s A the two outer maps in 𝓒_G are
computed by passing to a common later stage s+t. At that stage
the resulting coend is the induction of A along G^t evaluated
at G^{s+t−b}P, G^{s+t−b}Q. This follows by commuting the coend
with filtered colimits and using the same later stage for both
outer terms. Equivalently index the calculation by pairs
s≤u=s+t, s≥b. Advancing u applies G to the outside maps. Advancing
s up to u composes through the stage functor on the inside by the
counit. These transitions commute by functoriality. The diagonal
s=u is cofinal in the coordinatewise order. There the ordinary
derived Yoneda composition gives RHom(G^{s−b}P,G^{s−b}Q).
Its colimit is the required diagonal value. This proves (5).
Alternatively one may use the bar presentation of the diagonal:
each finite string of maps comes from some common stage.

Translation in 𝓒_G is an autoequivalence, with inverse taking j_s
to j_{s+1}. The same translation of both slots takes J_s A to
J_{s+1} A and identifies their maps to the diagonal.

## 3. When a single summand survives

We first show how condition 3 suffices. Pass in (3) to the cofinal
terms numbered r,r+l,… . Under the given splitting each transition
is an isomorphism on the X part and zero on the Y part. This gives
M≃D X and proves (1) by using the same argument before specialization
to A,D A. Similarly in (5) take the cofinal indices 0,l,2l,… and
write J_s A=J_{s+r}U_r. In these coordinates each transition again
has an isomorphism and a zero block, so the diagonal is J_r X,
which is perfect. In fact the isomorphism also gives J₀ X≃J_l X.
To see directly that J₀ X is the same diagonal as J_r X, use the
translation invariance of the diagonal established in §2.

Conversely suppose (5) is compact. Its identity factors through one
stage J_m A, giving a section of the map to the colimit. Let e_m
be the resulting projector on J_m A. Translate the section to get
projectors e_{m+t} for all t≥0. By compactness of J_m A the
transition k:J_m A→J_{m+l} A kills 1−e_m for some l>0, since this
map is already killed on passage to the colimit. Moreover e_{m+l} k
identifies the two indicated summands, as both represent the diagonal
with the given projections. All this is a **finite** diagram with
equalities in homotopy categories, writing the inverse between
summands as a map between ambient objects.

By (4) all its arrows and equations hold at some common finite stage.
More explicitly choose r large so that e_m is represented by an
idempotent e on U_r at m+r. Then e_{m+l} is represented by the same
e on U_r at m+l+r, and e_m at this latter stage is Γ^l e. The arrow
k is represented by U_{r+l}→U_r. Increase r to represent the
inverse on the summands and the finite list of equalities.
In the decomposition by e this gives the matrix

    [ α  0 ]
    [ β  0 ]

with α invertible. Replace the first summand by the graph of
βα⁻¹. The matrix now has the form in condition 3: on the domain
the change just adds a vector in the column killed by the map.

Finally suppose (3) is compact. Split the projection D U_r→M at
one stage, and translate the section l steps by H^l using H M≃M.
As before a sufficiently long transition kills the complementary
summand since D U_r is compact. Its projection to the translated
summand is an isomorphism there. Dualizing gives on U_{r+l}→U_r
a matrix

    [ α  β ]
    [ 0  0 ]

with α invertible. In this case take one further step of size l.
The new map is Γ^l of this matrix. At the new target U_{r+l} keep
Γ^l X and replace Γ^l Y by the graph of −α⁻¹β into Γ^l X.
Its Γ^l translate is killed by the new map and the first summand
is still mapped isomorphically. This proves condition 3 and all
three equivalences. Applying the theorem to the opposite category
interchanges the two adjoints and gives the assertion with smoothness
and properness exchanged.

## 4. The ordinary rings in the self-embedding

Let A now be split finite-dimensional directed, C=F A with F fully
faithful exact on finite left modules, and suppose each C^{⊗m} is
a right projective generator. This holds for positive multiplicities.
The algebra A is smooth proper: its reduced bar resolution over
the vertex fields is finite since all radical tensors follow directed
paths. On 𝓒=Dᵇ(A-mod) the functors F,G are tensor with C and
Q=Hom_{right A}(C,A) respectively. Here C is right projective by
exactness. In particular G sends the vertex projectives to sums of
vertex projectives.

By the [tails description](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md#1-from-an-exact-functor-to-a-homogeneous-coordinate-algebra)
and finite diagrams of complexes and roofs,

    𝓒_F ≃ Dᵇ(𝓗),                 𝓗=qgr T_A(C).

For the other colimit the images of all vertex projectives in stage
zero generate. Indeed each later vertex projective occurs as a
summand of the translate of their sum by the corresponding power
of G, using the right generator condition on tensor powers of C.
On their sum the opposite endomorphisms are concentrated in degree
zero and are

    colim_m End_A(G^m A)ᵒᵖ = colim_m End_{right A}(C^{⊗m}) = E.

The transition is tensoring on the right with C under the indicated
duality. Hence 𝓒_G≃per E, proving (2). In particular when the three
conditions hold, the single finite diagram of condition 3 computes
**every** Yoneda extension between finite-stage objects, using (1)
and the perfect bimodule X there. Here bounded complexes of projectives may
be used for X, without any projectivity assertion on its cohomology.

## 5. A sufficient route to an ordinary asymmetric algebra

Suppose further that F preserves first extensions, has proper image
and acts unimodularly on classes. Assume that on all modules its
image is given by a finite list of three-term complexes of vertex
spaces with entries in A, as follows. Each object of the image makes
the complexes exact. Exactness at the **middle** of every complex
already forces membership in the image. These are the hypotheses
of the [matrix recognition and isolation argument](2026-12-12-gorenstein-symmetry-simplified-proof.md#recognizing-the-second-image)
in the form of three-term tests. For the application one may equally
use a list of imposed exactness tests with a separate complex
isolating each required middle condition.

If E is homologically smooth, these hypotheses alone suffice to
produce a finite-dimensional algebra with finite left and infinite
right regular injective dimension. Indeed take the full subcategory
𝓔 of Dᵇ(𝓗) generated by the original simples. Its objects are exactly
those with cohomologies in the initial stage. This follows by
truncations and the fact that the stage is wide and extension closed.
It is proper by (2), and the twist restricts to a fully faithful
endofunctor φ of 𝓔 with proper image. It acts by F on the initial
heart. Use the [finite lift theorem](2026-12-16-115112-the-quotient-on-finite-valued-functors-and-the-telescope-obstruction.md) for 𝓔. Its
Koszul dual L is connective smooth and locally finite with H⁰L=A,
and the induced unbounded f acts by F on cohomology. To see the
last assertion, the image under the left adjoint of a vertex
projective is perfect and its maps to simples are concentrated in
degree zero with precisely the multiplicities for F. Thus it is the
specified unshifted projective sum by minimality, and the action on
degree-zero maps is determined by F on the heart. This computes all
cohomology functors by testing from the projectives.

Each three-term test lifts to a perfect object using liftings of
its entries and a null homotopy of the zero composite. Orthogonality
to the lifted objects is equivalent to cohomology in im F. Indeed
filter maps out of the lifted object by its three terms: the middle
column of the second page survives, while exactness in all three
places gives zero. This works without boundedness on the tested
object. The unbounded image of f is exactly the cohomology condition:
on the heart this follows from the matrix formula, and the image
is closed under extensions, sums and products by full faithfulness
and the adjunction, with f preserving sums. Use truncations and
then their colimits and limits, computed on cohomology. Thus the
kernel of its left adjoint is generated by compact objects. Together
with unimodularity this proves the sufficient condition by the finite
lift theorem.

This is a conditional route from an **ordinary** embedding. The
known refutation uses a specified dg enhancement and does not rely
on the unresolved smoothness in (2).
