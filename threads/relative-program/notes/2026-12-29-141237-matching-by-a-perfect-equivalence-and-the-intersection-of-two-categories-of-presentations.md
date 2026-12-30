# Matching in a dg realization and the common hereditary category

Date: 2026-12-29T14:12:37+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Two finite families in an extriangulated category may have very
different additive categories. In a dg realization, keep all their
nonpositive Hom complexes. For matched families these generate
**equivalent perfect categories over the given realization**.
Their common hereditary extriangulated category has the description

    objects with a resolution of length one by U
           ∩
    objects with a coresolution of length one by T.

Forgetting the resolution data gives a faithful exact functor to
the hull. This extends the [exact construction by compatible
maps](2026-12-29-135003-a-hereditary-exact-category-over-the-common-hull.md).
The [bijection itself](2026-12-29-140057-the-least-inflation-closure-among-tilting-equivalences-over-the-hull.md)
requires no enhancement or silting theory.

## 1. Statement

Take the idempotent-complete Hom-finite extriangulated setting of
the bijection. Assume C is realized as a full extension-closed
subcategory of a dg-enhanced triangulated category D, with its
extriangulated structure from D. We may idempotent-complete the
target. It suffices to have such a realization of the hull B
itself. When using the realization of C, a triangle with its
three terms in B gives a B-conflation by restriction. We do not
require B to be extension-closed in C.

This includes algebraic extriangulated categories in the sense of
[Xiaofa Chen, Exact dg categories II](https://arxiv.org/abs/2406.11226v1)
(source lines 1975–1985).
For A a finite additive summand-closed subcategory write 𝒜 for
the full dg subcategory on representatives truncated to degrees
≤0, keeping cycles in degree zero. Write

    ρ_A : per 𝒜 → D

for realization, using the inclusion into the enhancement. We
use cohomological degrees and identify A with the representables.
For subcategories the operation X∗Y gives the possible middle terms
of triangles with outer terms in X,Y in this order.

Take finite T,U. Consider the [condition on a subbifunctor
J⊆C(U,T)](2026-12-29-140057-the-least-inflation-closure-among-tilting-equivalences-over-the-hull.md#1-a-symmetric-condition-without-closure-assumptions).
In brief, take conflations

    u ─iᵤ→ aᵤ ─fᵤ→ bᵤ,        aᵤ,bᵤ∈T,
    cₜ ─gₜ→ dₜ ─pₜ→ t,        cₜ,dₜ∈U.                              (1)

Require that J(u,t) be both the maps extending along iᵤ and
those lifting along pₜ, and that

    J(−,aᵤ)→J(−,bᵤ),             J(dₜ,−)→J(cₜ,−)                    (2)

be onto.

**Theorem.** The following are equivalent.

1. Such a J exists.
2. There is a triangle equivalence G:per 𝒯→per 𝒰 with
   ρ_U G≅ρ_T and G(T)⊆U∗U[1].
3. There is a silting subcategory V⊆T[−1]∗T of per 𝒯 such that
   ρ_T takes V equivalently onto U.

A silting subcategory is additive and summand-closed, generates
the triangulated category as a thick subcategory, and has no
positive shifted Hom to itself. In 3 the only map condition to
check is fullness, since faithfulness is automatic here.

For a fixed deflation-closed T with hull B the choices (U,J)
correspond bijectively to the silting subcategories of 3 whose
images lie in B and on which realization is full. Use finite
additive generators. If B has enough projectives, **there is a
greatest such silting subcategory**, in the order V≥V′ given by
Hom(V,V′[j])=0 for j>0. Its image is the matched family. This
also identifies the partner as the unique inflation-closed U
in 2.

For matched T,U and the least J, identify the perfect categories
as above, so T and V are now in one category. Then

    H = (T[−1]∗T) ∩ (V∗V[1])                                        (3)

is hereditary extriangulated with injectives T and projectives V.
Realization identifies H additively with the category of maximal
compatible pairs over B and induces its forgetful functor. Its
conflations are exactly the underlying B-conflations for which
the allowed incoming maps lift and the allowed outgoing maps
extend.

In an exact category use D=Dᵇ(B) with its dg enhancement. Since
the negative Hom groups vanish, per 𝒯 and per 𝒰 reduce to Kᵇ(T)
and Kᵇ(U). This recovers the ordinary tilting description.

## 2. Two-term objects and maps

For X in T[−1]∗T use the triangle

    X ─i_X→ a_X ─f_X→ b_X → X[1]

and represent X by the twisted complex a_X⊕b_X[−1], differential
f_X. Its realization has the same triangle in D. Use the same
notation for Y. The map on Hom induced by ρ_T is an isomorphism
in strictly negative degrees, and is **injective in degree zero**
with image

    {h:ρ_T X→ρ_T Y | i_Y h factors through i_X in D}.                (4)

In fact the extra matrix entry of a closed degree-zero map of
realizations, from b_X[−1] to a_Y, is a degree-one cocycle on
b_X→a_Y. Its class is the composite through X,Y. It vanishes
exactly under the condition in (4), by the triangle of X.
Subtracting a homotopy then makes this entry zero. The two
diagonal entries become degree-zero cycles, and the remaining
entry has degree −1. This is precisely a closed map over 𝒯.
A homotopy between such maps has all entries of negative degree
except possibly the entry b_X→a_Y of degree zero. This last
entry is a cycle because its differential is the difference of
the two zero entries. This proves injectivity. The same inspection
gives the negative-degree assertion, since a cocycle of degree
−1 already has a cycle in that position. These calculations take
place on finite twisted complexes, so actual Hom complexes compute
the maps in the perfect categories.

In degrees above one there is no Hom in per 𝒯, and in degree one

    Hom(X,Y[1]) = T(a_X,b_Y) / (f_Y T(a_X,a_Y) + T(b_X,b_Y) f_X).   (5)

These are the only possible degree-one entries modulo boundaries.
If the realizations belong to B, put

    L_X = im(T(a_X,−) → B(ρ_T X,−)|T).

Then (4) is the condition that precomposition by h sends L_Y
into L_X, and (5) is the cokernel of L_X(a_Y)→L_X(b_Y).
For comparison, passage from a connective dg category to H⁰ on
two-term objects is studied by
[Fang–Gorsky–Palu–Plamondon–Pressland](https://arxiv.org/abs/2308.05524v2)
(source lines 990–1018, 1218–1232).
Here realization in D keeps the maps of negative degree used in
the matrix calculation.

We recall two details about the range of degrees. The subcategory
T[−1]∗T is closed under summands. The functor to ordinary
two-term complexes over H⁰𝒯 modulo homotopy is full. A square in
H⁰ lifts by choosing a homotopy of its two composites. Its kernel
is square zero, since after subtracting a homotopy any map in
the kernel has just the entry of degree −1 from a_X to b_Y.
In the ordinary category idempotents split on two-term objects,
by discarding identity summands and using Krull–Schmidt for
arrows. Each resulting summand lifts by lifting its differential.
An isomorphism from the direct sum lifts to an isomorphism since
the kernel is square zero. The original idempotent is conjugate
to the resulting split one since they agree modulo the kernel
(for idempotents e,e′ use e′e+(1−e′)(1−e)). This proves the
assertion. It also applies to shifts and to U.

For X∈per 𝒯 one has

    X∈T[−1]∗T   ⇔   Hom(T,X[j])=0 for j>1,
                      Hom(X,T[j])=0 for j>0.                        (6)

Indeed every perfect object is a summand of an iterated extension
of shifts of T in increasing order, since adjacent inversions
split by positive Hom vanishing. The right side first lets the
inclusion into this extension factor through the part of shifts
≤0. The projection to X from that part then factors through
its quotient of shifts ≥−1. Hence X is a summand in the indicated
range. The converse follows at once. The shifted version for
T∗T[1] has bounds j>0 and j>1 respectively.

## 3. Passing between the two families

Assume (1)–(2) with the two descriptions of J. In per 𝒯 take
the objects Û given by the fᵤ in degrees 0,1. Their realizations
are the u. Formula (4) gives full faithfulness since L_Û=J(u,−)
is a subbifunctor. Formula (5) and (2) give vanishing of all
positive shifted maps among them.

They generate. Indeed for each t, write c=cₜ,d=dₜ. As in the
[common-conflation argument](2026-12-29-133909-recognizing-matched-subcategories-by-a-bimodule-inside-hom.md#1-two-systems-of-conflations),
extend i_c to h∈J(d,a_c). Then a conflation

    d ─(h,pₜ)ᵗ→ a_c⊕t ─(f_c,w)→ b_c

realizes the same row J(d,−). Its two-term object is isomorphic
to the lift of d by (4). The triangular differential gives a
triangle in per 𝒯

    ĉ → d̂ → t → ĉ[1].                                               (7)

This proves generation and gives 3.

For 3 ⇒ 2 take the full dg subcategory on V in the perfect
enhancement, and truncate it to degrees ≤0. Its inclusion is a
quasi-equivalence onto the untruncated subcategory by positive
vanishing. Realization gives a quasi-equivalence of this truncation
with 𝒰 by (4) and the negative-degree comparison, choosing the
realizations as representatives. Passing to perfect categories
identifies per 𝒰 with per 𝒯 over D. Explicitly one extends these
dg functors by shifts, finite cones and summands. Quasi-isomorphisms
on Hom complexes persist there, and the images generate. The
comparison of realizations holds on the dg functors before
extension, hence also after it. The inverse G sends T to U∗U[1]
by (6) shifted, since V⊆T[−1]∗T gives both required vanishings.

Conversely in 2 we have G⁻¹U⊆T[−1]∗T by (6), since Gt lies in
U∗U[1]. The triangles at T and U realize to (1). Take the image

    J(u,t) = im(Hom(u,Gt) → C(u,t)).

Chain maps, or the triangles and positive vanishing on T and U,
give the two descriptions. The surjections (2) follow by applying
Hom(G⁻¹U,−) and Hom(−,GT) to the triangles and using positive
vanishing on the respective silting subcategories. This proves 1.

The subcategory V determines J by (4) using maps into T.
Conversely its rows determine all the lifts up to isomorphism
by the same formula. In particular no choice of an equivalence
or its natural identification with the realization is counted.

## 4. Extremality and the intersection

Let T be deflation-closed and work in its hull B. Use the
[correspondence with torsion classes, §2](2026-12-29-140057-the-least-inflation-closure-among-tilting-equivalences-over-the-hull.md#2-classifying-the-choices-from-t)
to write Θ for the class of V. Explicitly

    Θ = Fac{M_{fᵤ}} = {M | M⊗_T J(u,−)=0 for all u},
    M_f = coker T(−,f).

For any X∈T[−1]∗T, (5) gives

    Hom(V,X[1])=0    ⇔    M_{f_X}∈Θ.                                (8)

Indeed the groups for Û are M_{f_X}⊗_T J(u,−) by the two
presentations. Thus V≥V′ iff Θ⊇Θ′. The greatest class Λ of
the [direct matching](2026-12-29-133909-a-direct-bijection-by-iterating-the-defect-of-a-conflation.md)
gives the greatest silting subcategory in the question when B
has enough projectives.

The other vanishing in the shifted (6), Hom(X,V[j])=0 for j>1,
is automatic for X∈T[−1]∗T. Therefore (8) cuts out exactly
the intersection (3). Every such object realizes in B, since its
defect belongs to Θ and hence is the defect of a deflation.
Both ranges in (3) are extension-closed by (6). They contain
T and V in their intersection. Thus the triangles of the two
presentations of any object of H give enough injectives T and
enough projectives V, and resolutions of length one. Indeed the
required extension vanishings follow at once from the two ranges.
This proves heredity for the structure inherited from per 𝒯.

Now take Θ=Λ and J the least bimodule. By [the description of
maximal pairs, §2](2026-12-29-135003-a-hereditary-exact-category-over-the-common-hull.md#2-objects-described-by-ordinary-compositions)
the objects of H are precisely the objects X of B equipped with
submodules

    R_X⊆B(−,X)|U,       L_X⊆B(X,−)|T

maximal together subject to L_X R_X⊆J. Here we use X also for
the lift. The pair is determined by L_X and (4) identifies its
maps exactly, proving the equivalence of additive categories.
In particular the forgetful functor has the two fully faithful
adjoints there, and is extriangulated by realization. Objects
of T are lifted with all outgoing maps and those of U with all
incoming maps.

## 5. An intrinsic test on pairs of arrows

For X ─j→ Y ─q→ Z in H the following are equivalent.

* It is a conflation of H.
* Underneath it is a B-conflation and the two maps

      R_Y → R_Z,        L_Y → L_X

  are onto.

Necessity follows from projectivity and injectivity. We include
the dg argument for sufficiency, since arbitrary maps of triangles
need not be coherent lifts of each other.

Write X=[a→b] with maps i_X,f_X as above. For a B-conflation
with the two surjections choose w:Y→a in L_Y(a) extending i_X.
Then L_Y is generated by w and L_Z q. Indeed after correcting
the restriction to X a remaining map is l q by exactness in B.
Every allowed incoming map to Z lifts to Y, so l is in L_Z by
maximality.

In D take the cone model with underlying graded sum Y=X⊕Z with off-diagonal differential
δ:Z→X of degree one for the given triangle. The two maps are
the inclusion and projection up to the triangle isomorphism.
Use twisted complexes throughout, identifying X and Z with their
two-term models. Choose a closed representative of w with
restriction literally i_X. This is possible by subtracting the
boundary of a homotopy on X extended by zero on the graded
summand Z. In this model the degree-zero map (w,q) identifies
the graded object of Y with

    a ⊕ b[−1] ⊕ Z

using w in place of projection to a and keeping the other two
components. This is an invertible triangular change of graded
coordinates. Since w,q are closed, the only new off-diagonal
differential in these coordinates is a closed map h:Z→b of
degree zero, viewed as a degree-one map into b[−1]. The original
component a→b is f_X. In particular f_X w+h q=0 in D.

The class of h belongs to L_Z(b). Indeed h q=−f_X w belongs to
L_Y and we have the surjection on R. Write h=h₀ i_Z in D with
h₀:a_Z→b. Replace the actual closed component by this representative.
The difference is a boundary, so an upper triangular change by
a homotopy from Z to b[−1] effects the replacement, keeping w,q
unchanged. Now the differential is a two-term differential over 𝒯

    [ f_X   h₀ ]
    [  0    f_Z ] .

It defines an extension of Z by X in H and gives the original
pair of arrows after realization. Its allowed outgoing maps
are generated by w and L_Z q, as required. Thus the middle
isomorphism respects the chosen submodules and gives the desired
conflation in H.

In particular the class of conflations as ordinary pairs of
arrows in the category of maximal pairs does not depend on the
chosen enhancement.

## 6. Scope

For a hull of finite type over a field with separable residue
division rings, the [classification by ordinary conflations](2026-12-16-173000-ordinary-conflations-and-algebraic-structures-from-the-minimal-relations.md)
provides a dg-realizable replacement on the same additive
category with the very same conflations as pairs of arrows.
This suffices for (1)–(2), the matched families, the least J
and the assertion on ordinary pairs of arrows in §5. Thus even
in that unenhanced finite-type setting the category of pairs
admits a hereditary extriangulated structure with the stated
conflations. The extriangulated functor to the hull in this
argument takes values in the replacement. We do not identify its
extension bifunctor with an arbitrary originally specified one.

In arbitrary type with no dg assumption, the intrinsic additive
category of pairs and the matching theorem remain available.
The proof here makes no assertion of a compatible dg realization
or of this additional extriangulated structure in that generality.
