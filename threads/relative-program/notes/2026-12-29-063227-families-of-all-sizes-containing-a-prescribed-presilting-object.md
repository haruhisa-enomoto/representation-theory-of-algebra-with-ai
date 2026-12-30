# Families of all sizes containing a prescribed presilting object

Date: 2026-12-29T06:32:27+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the notation and hypotheses of the
[reduction at a presilting vertex](2026-12-29-054753-lifting-through-a-presilting-ray-with-one-prescribed-object.md).
Thus D=D(W) is the two-term category of a sincere W over a
finite-dimensional algebra over a field. Fix an indecomposable
presilting P in D such that W_p is sincere in J(p), p=[P].
Assume in addition that every triangle in D with middle in
add P splits. Both requirements hold for a covered extreme
ray of the submodule inequalities by
[the rank of the tight rows](2026-12-28-222303-lifting-a-missing-weight-from-a-semistable-category.md)
and [extreme-ray splitting](2026-12-27-195936-marked-quotients-and-a-reduction-of-the-submodule-cone.md#3-splitting-on-an-extremal-ray).

**Theorem.** For every positive finite n at most the number of
indecomposable types of D there is an S-closed family of that size
containing P. Here S means closure under inflation sources.

Write ρ for the restriction to J(p), with target two-term category
D₀ for W_p. Use D₁={X in D : Hom(X,P[1])=0}. It is S-closed in D
by the two-term degrees. In the other direction every object of
D is a deflation target from D₁ by the universal extension
P_X→X'→X from the presilting reduction. An S-closed family in D₁
containing P is S-closed in D by the same argument as in §3 there.
For an inflation into this family replace its third term X by X'
and add P_X to its middle, using the split pullback.

## 1. Presentations in D₁

Take a finite S-closed family E₀ in D₀ with indecomposables
X₁,...,X_m. In D₁ consider E={X : ρX in E₀}. By the presilting
reduction there are unique indecomposable lifts Rᵢ in D₁ with
Hom(P,Rᵢ[1])=0, off P itself. Put T=add(P,Rᵢ).

For each X in E take a triangle

    X ─i_X→ F_X ─d_X→ P' → X[1],              P' in add P,            (1)

using generators of Hom(P,X[1]) for the last map. Applying
Hom(P,−) and Hom(−,P[1]) gives both vanishings for F_X. Since
ρF_X ≅ ρX the correspondence on objects puts F_X in T. The
first map is a left T-approximation by Hom(P,T[1])=0, and we
choose it left minimal by removing identity components from d_X.
For the inverse image of zero, F_X is in add P, so (1) splits by
our extra hypothesis. Thus that inverse image is add P.

On T use the test

    N = Dₖ H⁰(−) ⊕ Hom(−,W[1]) ⊕ ⨁ simples at Rᵢ.

The first two summands test deflations in D₁ as in the presilting
reduction, and N(P)≠0 by sincerity of W when H⁰P=0.
The last summands require any radical differential in D(N) to have
target in add P. Hence these differentials are precisely (1), since
any such deflation has first term in E by ρP=0. This gives an
additive bijection on isoclasses between E and D(N) by uniqueness
of the minimal approximations, taking the P shift to P.

## 2. The chain

First take n within the size of D₁. If n=1 use add P. Otherwise
take a chain of S-closed families in D₀ starting at zero and adding
one indecomposable at a time, up to size n or all of D₀ if it
has fewer types. This uses [the shift theorem](2026-12-29-063227-all-finite-sizes-with-prescribed-projective-shifts.md) with
empty prescribed list and [deletion](2026-12-29-063227-filling-sizes-and-returning-through-a-finite-subcategory.md). Take the first step
whose inverse image has at least n types, which exists by the
lifts Rᵢ. In the notation above E₀ is the upper family of the
step, X_m the new type and E⁻ the preceding inverse image. Thus
E⁻ is finite and contains P.

We verify that any S-closed family in D(N) containing all the
objects corresponding to E⁻ gives an S-closed family in D₁.
This is the same lifting argument as in
[the shift theorem, §4](2026-12-29-063227-all-finite-sizes-with-prescribed-projective-shifts.md). For an inflation Y→X with
X selected, Y belongs to E by reduction. Append an approximation
Y→H from the left to E⁻. The induced map

    F_Y → F_X ⊕ F_H

is split monic on multiplicity spaces for P and the older Rᵢ by
that approximation, since the difference of two extensions
factors through the radical d_Y. On R_m apply ρ and use that
an inflation between sums from E₀ has full column rank on the
new X_m modulo the radical. Otherwise iterating a radical inflation
would put X_m in the preceding S-closed family. A radical
endomorphism of R_m is nilpotent and so acts by zero on the
residue division ring of X_m. Thus the displayed map is split
monic. Composition now factors d_X ⊕ d_H through d_Y with an
identity added, by two deflations in T passing N. The triangle
of the composable maps in D(N) proves that Y is selected.

The part of D(N) corresponding to E⁻ consists exactly of
complexes on P and the old Rᵢ, by (1). It is finite and closed
both ways by the new multiplicity in negative degree. Together
with R_m shifted it is Q-closed with full hull by the argument
in [§5 of the shift theorem](2026-12-29-063227-all-finite-sizes-with-prescribed-projective-shifts.md). Apply
[the correspondence over that finite subcategory](2026-12-29-063227-filling-sizes-and-returning-through-a-finite-subcategory.md)
and the shift theorem to get size n retaining the whole preceding
part. This gives the result in D₁ and hence in D. If D₁ is
finite of size less than n, use it as a starting family in D
and [fill sizes](2026-12-29-063227-filling-sizes-and-returning-through-a-finite-subcategory.md), since its hull is D.

## Scope

When applying this to deflations in an ambient category, distinct
complexes can still give isomorphic first terms. The theorem
preserves size in D itself.
