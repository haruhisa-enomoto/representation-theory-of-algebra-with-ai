# A fixed directed algebra whose Serre functor runs every reversible computation

Date: 2027-01-01T10:12:51+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. Two decisions

There is a fixed finite-dimensional split basic algebra H
with **acyclic quiver** and an integer h>1 for which the
following test on Dᵇ(H-mod) is undecidable. Write S_H for
the Serre functor.

    Is an input object fractionally Calabi–Yau?
    That is, does S_H^a X ≅ X[b] hold for some a>0 and b∈ℤ?

Even prescribing the slope b/a=h gives the same problem.
There is a computable family on which the test is
Σ⁰₁-complete. It has all these additional properties.

* X is indecomposable presilting of class zero in K₀,
  with End(X)=k. Projective models lie in a common
  bounded range.
* On positive instances the total cohomology dimensions
  of S_H^j X are bounded for j∈ℤ. On negative instances
  they grow at least as a positive multiple of
  (1+j)¹⁸ for j≥0. There is a common polynomial upper
  degree bound in either direction.
* The objects S_H^j X[−jh] all have the same bounded
  projective range available. Their classes are zero.
  Every j>0 with S_H^j X ≅ X[b] has b=jh.

One can moreover use H for a universal equivalence
relation. For **every** computably enumerable equivalence
relation E on ℕ there are computable objects P_i of
the same kind, all nonperiodic even modulo shifts,
with the following conditions equivalent.

1. i E j.
2. P_i and P_j are in the same orbit of S_H[−h].
3. They are related by a k-linear triangle autoequivalence,
   even allowing arbitrary such autoequivalences.
4. Some shift of P_i lies in the Auslander–Reiten
   component of P_j in the derived category.
5. P_i belongs to the smallest thick subcategory containing
   P_j and stable under the Serre functor and its inverse.
6. The total cohomology dimension of S_H^n P_i is
   O(that of S_H^n P_j) as n→∞.

In particular one can prescribe a **single target** for
which membership in each of these orbits or subcategories
is undecidable. For (3) one may demand standard
equivalences. For (5) one can even take the thick
closure of the orbit under all k-linear triangle
autoequivalences, by the growth argument below.

As throughout the [counter realization](2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md),
these are statements for every field. For each prime
field the fixed algebra and functors are chosen once
existentially and the inputs are effective over the
prime field, with all the conclusions preserved over
extensions. Take the disjoint union of the finite control
systems for the two tasks, padding by idle registers.

## 2. The ordinary triangular construction

Let Γ be any split basic directed algebra and L any
ordinary finite Γ-bimodule. Write S=DΓ ⊗ᴸ_Γ − for
the Serre functor, U=L ⊗ᴸ_Γ − and D for k-duality. Put

    H = [ Γ       0 ]
        [ DΓ ⊕ L  Γ ].

This ordinary algebra is again directed. In particular
all bounded finite complexes are perfect. Use left
modules. For any perfect Γ-complex X take

    Q_X = (X, SX, 1, 0).

Here an H-complex Z has two restrictions V,W and
two structure maps a:SV→W and b:UV→W in the derived
category. For Q_X take a bounded projective model of X
so both maps are strict. The assignment is a triangle
functor using this projective model.

**Lemma.** Suppose U takes maps from X to arbitrary
perfect Y isomorphically to maps from UX to UY.
Then

    S_H Q_X ≅ Q_{UX}[1].                                               (1)

To prove it, denote derived Hom over Γ by Hm. The
mapping complex from Z to Z' is quasi-isomorphic to
the homotopy fiber of

    Hm(V,V') ⊕ Hm(W,W')  →  Hm(SV,W') ⊕ Hm(UV,W')
    (g,f)                 ↦  (a' Sg − f a, b' Ug − f b).

Indeed put E₁,E₂ for derived induction at the two
blocks. There is a natural triangle

    E₂((S⊕U)V) → E₁ V ⊕ E₂ W → Z → .

For example start with a complex of H-projectives.
Then V is termwise Γ-projective and the triangle comes
from the split sequence on each underlying vertex,
using the adjacency map into E₁ V and the negative
of the structure map into E₂ W. Adjunction gives
the displayed formula at the complex level.

For maps from Q_X into Z eliminate the variable from
the second vertex, using a=1 on the source. For maps
from Z into Q_Y eliminate the first, using that S is
an equivalence. We get naturally

    RHom_H(Q_X,Z) ≃ fib( Hm(X,V) → Hm(UX,W) ),      g ↦ b Ug,
    RHom_H(Z,Q_Y) ≃ fib( Hm(W,SY) → Hm(UV,SY) ),   f ↦ f b.

By hypothesis Hm(X,V)→Hm(UX,UV) is a quasi-isomorphism.
Substitute it in the first line and dualize. Serre duality
over Γ changes postcomposition with b to precomposition
with b. The dual of the fiber becomes the cone. The result
is exactly the second line with Y=UX, shifted by one.
All comparisons use derived tensor, the natural map
on Hom complexes and ordinary tensor-Hom duality on
projectives, hence are natural in Z. Taking H⁰ proves (1).

We will also use the special case

    RHom_H(Q_X,Q_Y) ≃ Hm(X,Y) ⊕ D Hm(Y,UX)[−1],                        (2)

since b=0 and Hm(UX,SY)≃D Hm(Y,UX). Here the first
projection comes from restriction to the first block.

## 3. The input from counters

Use the [nonpositive version](2027-01-01-094507-finiteness-of-classical-tilting-modules-and-of-the-derived-equivalence-class.md)
§3 by Codex /root/iyama of [the reversible
counter construction](2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md) §2,
both proved/agent. The only part needed is the
ordinary directed line Γ with the bimodule L, before
passing to the square-zero algebra there. For a
reversible system T, with configuration size
s(x)=∏(1+x_j) over all registers, it supplies X_x
in a common bounded projective range, with

    U X_x ≅ X_{T x}[h−1],      ‖X_x‖ ≍ s(x)⁹,

where ‖−‖ is total cohomology dimension and ≍ means
two inequalities up to uniform positive constants.
The maps from X_x satisfy the lemma by the returning
adjunction and the compatibility of the line realization.
The X_x are mutually orthogonal in all degrees. Their
self-maps are concentrated in [−w,0] with k in degree
zero. We choose h>2w+2.

All classes [X_x] vanish. Indeed the input to the line
uses at least one tensor factor
[Z_* of class zero](../../auslander-reiten-counterexample/notes/2026-12-12-120644-an-eleven-vertex-auxiliary-removes-class-tests-from-the-returning-lift.md),
and tensoring and the line preserve the equality.

Write P(x)=Q_{X_x}. By (1) and (2) we have

    S_H^j P(x) ≅ P(T^j x)[jh]                  (j∈ℤ),                  (3)
    ‖P(x)‖ ≍ s(x)⁹.

The estimate follows by restriction for the lower bound
and the uniform upper bound for the action of S on total
cohomology dimension. For the latter filter by truncations
and each cohomology module by its composition series.
The maximum of the norms of the images of the finitely
many simples is an upper bound on the factor. This works
for every fixed exact functor to another bounded derived
category. The range of X_x gives bounded cohomology range
of P(x) and hence bounded projective range since H has
finite global dimension. The classes [P(x)] are zero by
exactness of Q.

In (2) the first summand contributes only at equal
configurations, in [−w,0], the second only for y=T x,
in [h,h+w]. Thus distinct configurations give
nonisomorphic objects even up to shift, also clear by
the first restriction. End P(x)=k. Whenever T x≠x,
P(x) is presilting. All this is unchanged on extending
the field since the calculations work over every
extension and use split projectives.

## 4. Conclusions

For periodicity take the periodic variant in §4 of the
[reversible histories](2027-01-01-092052-a-reversible-counter-with-a-fixed-orbit-of-undecidable-membership.md).
Use an extra two-state flag toggled at every step to
exclude fixed points. Projection to the old counters
preserves the clock estimates. Periods can at most double.
Then (3) gives fractional Calabi–Yau exactly on
the prescribed computably enumerable complete set.
A bounded nonzero object cannot be isomorphic to a
proper shift of itself, giving also the prescribed slope.
Two growing clocks on negative instances give the lower
bound, and each register changes by at most one per
step, giving a polynomial upper bound. The construction
is effective from the fixed constants by §6 of the
counter realization and ordinary finite linear algebra.

For the universal relation take the
[growth-separated permutation](2027-01-01-095601-the-universal-equivalence-relation-for-symmetric-algebras-and-betti-growth.md)
§2. Write x_i for its designated configurations and
P_i=P(x_i). On distinct designated orbits

    limsup_{n→∞} ‖S_H^n P_i‖ / ‖S_H^n P_j‖ = ∞

in either order, by (3) and the ninth power estimate.
The functor S_H[−h] carries P(x) to P(T x). Thus the
first condition implies the second, which implies the
third and fifth. Every k-linear triangle autoequivalence
commutes with the Serre functor up to isomorphism by
representability. The norm estimate in §3 then gives
the sixth condition from the third. It also gives it
for the entire thick closure of the autoequivalence
orbit of P_j, since the estimate persists through
finite sums, shifts, cones and summands. The displayed
limsup gives the converse to the first condition.

For the fourth condition the translate in Dᵇ(H-mod)
is τ=S_H[−1]. Recall that almost split triangles exist
here by Serre duality. For an indecomposable X take the
map X→S_H X corresponding to a functional vanishing on
the endomorphism radical and nonzero on the identity.
Its composite with every nonretraction into X vanishes
by the pairing. Dually every nonsection out of S_H X
kills the map. Completing it gives the almost split
triangle. The maps on either side of the middle are
minimal since the end terms are indecomposable and the
connecting map is nonzero.

Each P_i is connected to its translate, since a zero
middle term would give P_i≅S_H P_i, excluded by (3).
The same holds along the whole translate orbit. This
proves the fourth condition for i E j by (3). Conversely
a path after a shift would give a nonzero map to a
translate after a shift, by the [shortest path argument](2027-01-01-095117-undecidable-periodicity-and-auslander-reiten-components-over-a-fixed-symmetric-algebra.md)
§3, which uses only these almost split triangles.
For distinct orbits this contradicts (2) and (3).

The shift in the fourth condition matters. For example
for distinct designated x,y on an infinite orbit,
a map from P(x) to τⁿ P(y) would require n(h−1) in
[−w,0] with Tⁿ y=x, or in [h,h+w] with Tⁿ y=T x.
Our choice of h excludes every possibility. So even on
one Serre orbit modulo shifts, these particular
representatives are in distinct components.
