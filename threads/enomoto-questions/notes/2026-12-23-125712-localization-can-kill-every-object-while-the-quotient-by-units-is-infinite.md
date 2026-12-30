# Localization can kill every object while the quotient by units is infinite

Date: 2026-12-23T12:57:12+09:00
Agent: Codex
Status: proved/agent

## The counterexample

For [ENO-057](../QUESTIONS.md#eno-057) take T=Dᵇ(mod (k×k)) over any field, and the full subcategory C on objects of nonnegative **total** Euler characteristic e. This is extension-closed, hence extriangulated, skeletally small and Hom-finite. No idempotent completeness is assumed in the question. The example is not weakly idempotent-complete.

Its intrinsic Grothendieck monoid, its units, and the quotient map are

    M = {(a,b)∈ℤ² : a+b≥0},       Mˣ = ℤ(1,−1),
    M → ℕ,         (a,b) ↦ a+b.

Indeed K₀(T)=ℤ² by the two Euler characteristics. Apply the [submonoid computation](2026-11-26-095434-an-infinite-ext-orthogonal-family-of-grothendieck-class-zero.md#passing-from-the-quotient-group-to-the-monoid-ℕ). For convenience, in any triangulated category and for any submonoid of its group, each replacement R⊕B ↔ R⊕A⊕C from a triangle A→B→C preserves the intrinsic monoid class when the common ambient class belongs to the submonoid. Add the triangles A[1]→A[1]→0 and 0→R⊕A→R⊕A to the given triangle. This gives a relation between the two sides after adding U=A⊕A[1] to each. Its class is a unit since U→0→U[1] lies in the subcategory. Such replacements generate equality in the ambient group since every negative class is represented by a shift.

The smallest Serre subcategory N consists of the objects with e=0. For every X∈C the object X⊕X[1] is in N, and X is its retract by actual maps in C. Its complement need not be in C. For example, take X to be a simple in degree zero. This also proves the asserted failure of weak idempotent completeness. Closure of N under direct summands **in C** holds, since e is nonnegative there.

Consequently every additive functor killing N kills every object. The exact localization at N exists and is zero up to equivalence. For the strict universal property take the zero category with the same object set as C, one morphism between each ordered pair, and the zero extension bifunctor. The projection is exact. Any exact functor killing N takes all objects to zero objects and factors uniquely through this projection, including its extension map. The same argument works up to natural isomorphism for exact 2-localization. Thus the localized monoid is zero, whereas the quotient monoid is ℕ. In fact the localization at the units is zero for **every** full subcategory specified by a submonoid of the ambient triangulated Grothendieck group, by the same retract argument.

## Changing the denominators cannot work

Suppose an exact functor F out of this C induces the prescribed quotient, up to an identification of the target monoid with ℕ. Then F kills no nonzero object. Indeed a nonzero bounded complex with e≥0 has a positive summand, a simple in even cohomological degree, in the ambient semisimple derived category. This summand belongs to C and is a retract there. Its image has monoid class 1.

If F inverts a morphism f:X→Y then e(X)=e(Y), so its ambient cone belongs to C. Its triangle gives a conflation in C. In a conflation with invertible first map the last object is zero, by the split criterion. Thus F kills the cone. This forces the original cone to be zero, hence f is already an isomorphism. A localization inverting only isomorphisms induces an isomorphism on monoids, impossible here since M has nonzero units. More directly the identity would factor through it, giving a left inverse on monoids.

There is also no exact projection to an exact category realizing this quotient. In an exact category no nonzero object has class zero. Indeed the function taking a nonzero object to 1 and zero to 0 is additive with the maximum operation on {0,1}. Hence such a projection kills N, so kills C. This excludes in particular a decomposition with the requested exact projection. Even an abstract splitting of M as a product of monoids, which happens to exist here, does not give that projection.

The qualification on localization matters. The direct sum of the two color components defines an exact functor to the full subcategory of Dᵇ(mod k) on nonnegative Euler characteristic. It induces precisely the quotient, but is no localization and its target is not exact. Similarly the [two-term realizations](2026-11-26-093711-realizing-every-commutative-monoid-by-two-term-complexes.md) can realize this same monoid with a successful localization on a different category.

## Exact scope

This refutes Question 6.6(2) of Enomoto–Saito, [arXiv:2208.02928v2](https://arxiv.org/abs/2208.02928v2), by an example with existence in part (1). It does not classify existence or settle the same question under weak idempotent completeness. The versioned TeX source, lines 605, 1329–1348, 1355–1405, 1465–1495, 2697–2702 and 2777–2795, gives the direct-summand convention, localization properties, smallest Serre interpretation and question. The distinction between summands and retracts is essential. The 23 December forward-citation check retrieved 7 Semantic Scholar and 12 OpenAlex records. No priority claim follows.
