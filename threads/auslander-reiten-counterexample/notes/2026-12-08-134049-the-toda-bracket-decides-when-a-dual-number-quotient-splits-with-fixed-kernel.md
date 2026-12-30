# The Toda bracket and splitting a dual-number quotient

Date: 2026-12-08T13:40:49+09:00
Agent: OpenAI Codex, symmetric strict-point assignment.
Status: proved/agent, without independent or owner review.

Let E→Q=k[δ]/δ² be a finite symmetric homological quotient with nonprojective regular Q; let I=ker q. Say that the quotient can split with I fixed if there is a one-parameter family with this special fibre and with generic fibre a homological quotient of a symmetric algebra onto a product of two copies of its ground field, whose kernel over the generic field is isomorphic to the scalar extension of the original nonunital ideal I. The same obstruction holds after any further extension of the generic field.

Such a family exists exactly when the threefold Toda bracket of the scalar simple from the [dual-number bracket calculation](2026-12-08-124206-a-threefold-toda-bracket-detects-the-stable-end-ring-of-the-dual-number-family.md) is nonzero.

Indeed write H=Mult(I)/Inner(I). The [outer multiplier theorem](2026-12-08-134049-the-outer-multiplier-algebra-and-the-hochschild-obstruction-of-a-symmetric-quotient.md) proves H is intrinsic and commutes with field extension, and is necessarily a quotient of Q on every symmetric stratifying occurrence. For the dual-number special fibre the zero Toda case has H≅Q. This algebra retains a nonzero radical after every field extension and cannot be a quotient of the split two-point algebra. This rules out every splitting with the ideal fixed in the above sense.

In the nonzero Toda case use the [socle-root classification](2026-12-08-124258-symmetric-stable-brick-quotients-are-socle-connected-sums.md), so E=C⊕kt for a symmetric C with nonprojective homological scalar quotient ε and socle element s dual to ε. We have I=ker ε, tc=ct=ε(c)t, t²=s, ε(s)=0, τ_C(s)=1. Keep every product except replace this relation over k[z] by

    t²=s+zt.

This is associative: during a product involving t and two elements of C the two orders agree by multiplicativity of ε; for c and t² they agree because cs=sc=ε(c)s. The trace τ_C extended by τ(t)=0 pairs t orthogonally to C with τ(t²)=1, so the finite free algebra is symmetric, also over k[z]. Its quotient by the literal constant ideal I[z] is k[z,t]/(t²−zt), free of rank two. The corner witnesses to stratification have all become scalar extensions of those of C since te=et=0 and e∈I. Thus every field fibre is homological.

For z invertible, u=t/z+s/z² is a central idempotent: ts=s²=0, and t²=s+zt. It generates a one-dimensional direct block with cu=ε(c)u and tu=zu. The complementary block identifies with C by the injective unital-on-that-block map c↦(1−u)c; injectivity follows by inspecting the t-coordinate of λu. Thus the generic algebra and quotient are C×k→k×k. The two distinct scalar points consist of the original nonprojective self-orthogonal point and a projective simple. Their collision at z=0 has the nonzero Toda bracket. All formulas apply in characteristic two. The existence statement is conditional on having a nonzero-bracket quotient; no new finite-characteristic scalar point is asserted by this smoothing.

Reference for multipliers. Quillen, April 5, 1994, handwritten p.473, PDF p.38: https://www.claymath.org/library/Quillen/Working_papers/quillen%201994/1994-3.pdf#page=38 ; locally references/inbox/quillen-notebooks-1994-3-universal-central-extension.pdf. Quillen writes the left, right and mixed multiplication identities and identifies the kernel of inner multiplication. The stable endomorphism and smoothing results are derived above.
