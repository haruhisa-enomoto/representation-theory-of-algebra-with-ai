# Bricks between powers of two fixed modules

Date: 2026-11-28T03:12:41+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Fix nonzero modules U,Q over a finite-dimensional algebra A over an algebraically closed field. Write u=dim End(U), v=dim End(Q), e=dim Ext¹(Q,U) and Δ=e²−4uv. Consider the bricks B admitting an exact sequence

    0 → Uᵃ → B → Qᵇ → 0,       a,b>0.

If Δ≤0, infinitely many nonisomorphic such bricks imply E-infinitude. The same holds for positive square Δ when the indicated layer is the unique submodule of its isomorphism type with the indicated quotient type in every sequence being counted. For example, Hom(U,Q)=0 guarantees uniqueness. No assumption on either endomorphism algebra is needed.

More precisely, under this uniqueness hypothesis an infinite collection in E-finite type would require positive nonsquare Δ and unbounded positive solutions of

    u a² − e ab + v b² = 1.

Each solution permits at most one brick middle term in E-finite type. Even over an arbitrary non-strictly-wild A, among sequences with unique layer at most two multiplicity vectors (a,b) can contribute a family of different brick middle terms. These are primitive integral zeros of the displayed quadratic form with right side changed to zero.

## The two multiplicities

The endpoint action on Ext¹(Qᵇ,Uᵃ) has orbit dimension ua²+vb²−1 at a brick sequence. Indeed compatible endpoint endomorphisms lift to endomorphisms of B preserving the layer. Their only possible pairs are the simultaneous scalars. The same holds for automorphisms. Comparing with the affine space of dimension eab gives

    p(a,b) = ua²−eab+vb² ≤ 1.

This inequality holds whether or not the layer is unique. If Δ<0 the form is positive definite, so the multiplicities are bounded. In E-finite type there are only finitely many bricks with bounded dimension. If Δ=0 the form is u(a−e b/(2u))². Along any unbounded sequence satisfying the inequality the normalized multiplicities tend to the rational direction (e,2u). The [hereditary-source direction bound](2026-11-27-201414-hereditary-source-directions.md) excludes precisely such a rational limit for unbounded brick extensions in E-finite type. To apply it, take the e-arrow quiver and the exact functor given by a basis of Ext¹(Q,U) tensored with its arrow matrices. Every extension in the statement is in its image. Equivalently the multiplicities stay a bounded distance from integral multiples mγ of the primitive vector γ on this rational ray. The direction estimate then gives dim End(B)≥m²−O(m).

When the layer is unique, the entire isomorphism locus of B in the extension space is its endpoint orbit. In fact two sequences with the same brick middle term differ by endpoint automorphisms once their submodule images coincide. Its codimension is 1−p(a,b). By the [fixed-ends theorem](2026-11-28-024557-extensions-with-fixed-ends-through-a-brick.md) this gives p(a,b)=1 at E-finiteness. For Δ=s²>0 the equality factors as

    (2ua−(e+s)b)(2ua−(e−s)b) = 4u.

There are only finitely many integral pairs of factors of this nonzero integer, each determining a,b. This proves the second finiteness assertion. For Δ positive and nonsquare the equality instead gives a Pell-type necessary condition. Its positive solutions alone give no existence statement about modules.

The [strict wildness theorem](2026-11-28-030624-a-single-brick-extension-detects-strict-wildness.md) bounds the codimension by one for every non-strictly-wild A. Thus p(a,b) is zero or one at a brick with unique layer. If it is one, this orbit is dense in the extension space, so all brick middle terms with those multiplicities are isomorphic. If it is zero, the two-copy theorem, in its version for every m≥2, gives gcd(a,b)=1. A nonzero binary quadratic form has at most two isotropic rays in the positive quadrant, each containing at most one primitive positive integral point. At any of these multiplicity vectors the [one-parameter theorem](2026-11-28-030741-one-parameter-families-of-brick-extensions-with-prescribed-ends.md) applies.

## Canonical implications

If all but finitely many bricks of A lie in finitely many classes of these extensions satisfying the discriminant and, where needed, uniqueness hypotheses above, Démonet holds for A. For arbitrary A the conclusion concerns only the specified ends.
