# The degree of the two-input cascade

Date: 2026-12-16T16:47:41+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

**Theorem.** With h=2 inputs and n≥1 states the generic degree of the cascade D in the commutator chart modulo state bases over any field is

    4 binom(2n,n)² ( 1 + n(n−1) + binom(n,3) ).

The geometric generic lengths are one outside characteristic two and four in characteristic two, by [the parity theorem](2026-12-16-164303-the-cascade-is-dominant-in-all-ranks-and-its-generic-multiplicity-only-sees-parity.md). The last factor begins 1,3,8,17,31,51. Its cubic term is the count of jump points for a family of rank two bundles.

## 1. Projectivizing the frame

Use [the frame reduction](2026-12-16-163917-pasting-two-grassmannian-maps-and-the-remaining-frame-in-the-cascade.md#4-the-matrix-equation-for-the-frame) and the independent generic parameters of the parity theorem. We have already counted the binom(2n,n)² allocations. Use the notation F,e,c,β,T,Φ,N,q,K of [the bundle calculation](2026-12-16-164638-a-three-dimensional-family-of-bundles-on-the-line-in-the-two-input-cascade.md#1-the-map-to-the-quadric). At q≠0 let M=N/q=Φ(0), with det M=K. The remaining frame map is

    X ↦ U = M⁻¹ X².

Write δ=det X. This factors as

    X  ↦  (δ,[X])  ↦  (δ,B=M⁻¹ X²/δ)  ↦  δ B.

The first and last arrows have generic degree two each, including inseparable degree, by scalar normalization and det B=1/K. The middle map on projective matrices is dominant by the parity theorem. We need its degree at a general B with this determinant.

Cayley–Hamilton says exactly that its solutions are projective fixed points of

    γ_B : [X] ↦ [G(X)],           G=N B+q I,                                (1)

on the open det X ≠ 0, q≠0, tr X≠0. Indeed det G=q tr G. If G=λ X with λ nonzero on this open then λ=q tr X/det X and (1) gives M B=X²/det X. Conversely this last equation gives (1). These are scheme identities there. Trace zero matrices in the domain of the middle map have smaller-dimensional image, so do not occur over general B.

The graph degrees of γ_B in ℙ³ × ℙ³ are

    1,       n,       n²−n,       binom(n,3).                               (2)

In fact γ_B is the map to the [quadric Z](2026-12-16-164638-a-three-dimensional-family-of-bundles-on-the-line-in-the-two-input-cascade.md) followed by projection from its general point [−B⁻¹,1]. This projection is birational, since the line from the centre meets the quadric in one other point generically. Equivalently recover q from G by det G=q tr G. Thus the top degree is as in (2). The projection creates at most isolated base points away from the previous base since its centre is general. Off the invertible matrices the graph of the old map over the singular divisor has dimension at most two, so its image misses the general centre. On the blowup of the base lines the first two target hyperplane counts therefore stay unchanged. This also follows by intersecting successively with a general source plane and a general source line.

## 2. Fixed points on the boundary

We check the graph of the rational map, including its values over indeterminacies. The sole fixed points outside the open of §1 are the n distinct points

    [X]=[xᵢ cᵢ B],            xᵢ spans ker cᵢ.                              (3)

First consider invertible X. At q=0 and N≠0 the value of (1) is singular. Over each of the finitely many jumps the graph of the old map has a fibre of dimension at most two, so the centre of projection avoids it. A point of this fibre with q=0 still gives a singular matrix. For the others a fixed point at the given X would determine B=M⁻¹ X²/det X by §1, or be impossible when tr X=0 by det G=q tr G. The general B avoids this set of dimension at most two. At q≠0 the only other issue is G=0. The trace zero divisor in the domain of the old map has image of dimension at most two, so any such preimage of the centre has tr X≠0. All limiting projective values of G at the centre have trace zero by det G=q tr G after rescaling to first nonzero order. Equivalently they belong to the projected tangent plane. This excludes fixed points there.

Now take rank one X=x y. At a point off the n exceptional lines the transformed columns all lie in the line of x. We have

    G = q(I+B) + X β adj(T) F⁻¹ c B.

The matrix I+B is generically invertible, so a fixed point requires q=0. By the Cauchy determinant this means cᵢ x=0 for a unique i. The left kernel of T is then spanned by coordinate i. Hence the nonzero matrix N has image x and row direction cᵢ. This gives exactly (3), which generically avoid the exceptional lines.

Over a line X βⱼ=0 use the [blowup computation](2026-12-16-164638-a-three-dimensional-family-of-bundles-on-the-line-in-the-two-input-cascade.md#5-the-rank-one-matrices-and-the-degrees) and write q,N for the transformed coordinates. All columns p_l have direction x except for pⱼ, which can be arbitrary. If q≠0 then a singular fixed point forces tr X=0. This fixes x as the line βⱼ, leaving only one parameter for the exceptional direction. At that X a fixed point requires B=M⁻¹(λ X−I) after normalizing q=1. This gives at most two parameters for B, which has dimension three.

If the transformed q vanishes then T has corank one and the kernel vector a has nonzero j-th coordinate by independence of the other n−1 columns. The image of N is the line of Σ p_l a_l. It can be the line of x only when pⱼ is also in that line. This returns us to the Cauchy determinant with all directions equal. We again need x=xᵢ and y proportional to cᵢ B, contradicting X βⱼ=0 for general B. This exhausts the graph over rank one since the old map is resolved there by the blowup and its values miss the general projection centre.

## 3. The n points are simple

Fix one of (3), write c=cᵢ in this paragraph when used as a single row, and take the representative X=x y with y=c B. Put

    H=β adj(T) F⁻¹ (matrix of all rows) B,      G=q(I+B)+X H.

At the point H=v y and λ=y v≠0 where G=λ X. We show an infinitesimal fixed point has δq=0. For any fixed solution near it the identities

    λ det X=q tr X,        q adj(X)(I+B)=det X (λ I−H)

follow by determinants and by multiplying G=λ X on the left by adj(X). If δq≠0, taking the linear terms and using adj(X)=(tr X) I−X forces at the point

    adj(X) B + (tr X) v y/λ = X.                                          (4)

Now adj(x y)=w(y) c for a column w(y) linear in y, since c x=0. So (4) requires

    w(y) + (y x) v/(y v) = x.

This fails for a general row y. To see it, the kernel of T is given by entries aⱼ/(y βⱼ) where all aⱼ are nonzero constants independent of y, from the maximal minors of the Cauchy matrix with row i omitted. Therefore

    v/(y v) = (Σ aⱼ βⱼ/(y βⱼ))/(Σ aⱼ).

The denominator Σ aⱼ is nonzero since λ≠0. The right side has genuine poles at the distinct directions y βⱼ=0, and the generic x is parallel to none of the βⱼ. Thus multiplication by y x leaves the poles, precluding the proposed identity. With fixed c the row c B is general among nonzero rows as B varies with fixed determinant. This proves δq=0.

Then δ(det X)=0 since λ≠0, so the variation stays tangent to the smooth rank one divisor. There q is a nonzero constant times ∏_l(c_l x) ∏_j(y βⱼ), and only cᵢ x vanishes. The condition δq=0 thus keeps the projective x fixed. With this x the value of (1) is projectively constant in y, namely (3). A fixed variation therefore also keeps [y] fixed. This proves simplicity.

## 4. Degree

The graph meets the diagonal properly. On the desired open this follows from generic finiteness, and §§2–3 handle the complement. All intersections lie where the rational map is defined, so their local intersection numbers are the lengths of the fixed schemes, by the regular diagonal equations on the smooth graph there. The diagonal class on ℙ³ × ℙ³ sums the four complementary products of hyperplanes. Summing (2) and removing the n simple boundary points gives

    1 + n(n−1) + binom(n,3).

The two degree-two arrows in §1 and the two independent spectral allocations now give the theorem.
