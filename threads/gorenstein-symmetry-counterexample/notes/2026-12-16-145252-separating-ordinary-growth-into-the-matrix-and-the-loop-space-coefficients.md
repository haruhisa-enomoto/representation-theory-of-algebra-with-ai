# Separating ordinary growth into the matrix and the coefficient object

Date: 2026-12-16T14:52:52+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use the [coefficient classification](2026-12-16-144903-all-gorenstein-projectives-as-representations-with-loop-space-coefficients.md) over any field
with the one-step embedding. Write B=C_*(ΩY;k) for the loop algebra
of the closed simply connected oriented manifold of dimension a,
𝒬_B=per B/D_fd(B), c=d+a and R_Y for the ordinary algebra. Assume
c>2. If W is a T-representation in 𝒬_B, let G(W) be its
projective-free finite Gorenstein-projective left R_Y-module, unique
up to isomorphism. Write

    g(W) = dimₖ G(W),           b_W(j) = Σ_i dimₖ Hom_{𝒬_B}(B,W_i[j]),

with W_i the vertex objects. Put V=v⊗id on representations and
τ=V[c−2], the relative Auslander–Reiten translation. Let λ be the
Perron eigenvalue of the positive multiplicity matrix T₀. Use ≍ for
two-sided bounds by fixed strictly positive constants.

**Theorem.** There is an integer l≥0 such that for every W, m≥0
and j∈ℤ,

    g(Vᵐ W[j]) ≍ λᵐ g(W[j]) ≍ λᵐ Σ_{|u|≤l} b_W(j+u).               (1)

The constants are independent even of W and j. For any larger fixed
l one can change the constants. In particular

    dimₖ G(τᵐ W) ≍ λᵐ dimₖ Ω^{−(c−2)m} G(W),                       (2)

where negative syzygies are in a minimal complete resolution.
Thus for every nonzero W the exponential rate of relative
Auslander–Reiten translation is the contribution λ times the
(c−2)-th power of the negative syzygy rate. One may take a limsup
or a liminf on both sides, using n-th roots of dimensions.

The two syzygy sequences have a separate description. Choose perfect
B-lifts X_i of W_i, and set X=⊕ X_i and X^∨=RHom_B(X,B). For n≫0,

    dimₖ Ωⁿ G(W)    ≍ Σ_{|u|≤l} dimₖ H^{−n+u} X,
    dimₖ Ω^{−n} G(W) ≍ Σ_{|u|≤l} dimₖ H^{a−1−n+u} X^∨.             (3)

In particular for one simple T-module tensored with B the ordinary
growth in either direction is the growth of the homology of ΩY,
with the indicated bounded windows. For a product of r≥1 spheres
of dimensions ≥2 both orders are exactly n^{r−1}. For this object
the order under τᵐ is λᵐ m^{r−1}. The estimates also apply to
coefficients whose two ordinary growth rates are different.

## 1. Fixed tests in the singularity category

Write 𝒮 for the ordinary left singularity category, S for the
semisimple quotient of R_Y, and U_i for the images of T e_i⊗B.
Objects G(W) will be identified with W there. For any fixed C∈𝒮
there is a constant C₀ with

    dim Hom_𝒮(C,W) ≤ C₀ g(W).                                       (4)

Indeed represent C up to shift by a module and take sufficiently
many syzygies to obtain C≃Z[q], q≥0, with Z a module having zero
positive regular Ext, by finite left regular injective dimension.
Thus the map space is stable Hom from Z to Ω^q G(W), by the
[evaluation formula](2026-12-16-120921-one-ordinary-module-remembers-the-self-embedding.md#3-from-projectives-over-t-to-ordinary-modules).
The dimension of any fixed syzygy of a finite module is at most a
constant times its dimension using projective covers. Applying (4)
to shifts of the U_i gives the bound on any finite sum of b_W(j)
by the [vertex formula](2026-12-16-144903-all-gorenstein-projectives-as-representations-with-loop-space-coefficients.md#3-testing-from-the-ambient-generators).

Conversely, every map from G(W) to S factoring through projectives
vanishes. A map to an indecomposable projective has image in its
radical, since otherwise it would split onto a projective summand.
Thus Hom_𝒮(W,S) measures the ordinary top, whose dimension controls
g(W) by the projective cover. By the right Serre formula on (1)
of the coefficient classification,

    g(W) ≍ dim Hom_𝒮(W,S) = dim Hom_𝒮(S,VW[c−1]).

The U_i generate 𝒮 by finite cones, shifts and summands. A fixed
expression for S therefore bounds the last dimension by a fixed
finite sum of b_{VW}(j), allowing multiplicities. The unshifted
action on the vertices gives the exact formula

    b_{Vᵐ W}(j)= 𝟙ᵗ T₀ᵐ b⃗_W(j),

where the vector lists the individual nonnegative dimensions. This
is comparable to λᵐ b_W(j) uniformly by a positive left eigenvector.
Using m=1 gives the remaining bound on g(W) by a fixed window.
Applying the window identity to VᵐW[j] now proves (1).

## 2. Shifts, complete resolutions and the two ends

Shifts in the stable Gorenstein-projectives give negative syzygies.
Minimal representatives on either side of a complete resolution
have no projective summands: a summand would split off a contractible
pair by exactness of Hom into projectives, or dually on the other side.
This proves (2) by (1). For the rate assertion, any fixed positive
or negative number of shifts changes g(W) by bounded factors in
both directions uniformly, by (1) and its window bound for larger l.
Thus sampling at multiples of c−2 preserves both n-th root rates
with n the original index. Passing to m-th roots introduces the
power in the assertion. The same conclusions hold for the term
dimensions of the complete resolution, since adjacent cycles give
the dimension of the intervening term by addition.

Apply the [quotient triangle](2026-12-16-144716-the-domain-and-image-of-serre-duality-in-the-singularity-category.md#1-pairings-and-truncations)
for B, with Θ_B≃B[−a]. In degrees j sufficiently negative,
Hom_{𝒬_B}(B,X[j]) is Hʲ X. In degrees j sufficiently positive it
is D H^{a−1−j} X^∨. These claims follow because X and X^∨ are
bounded above, as they are perfect on their respective sides.
This proves (3). Changing the lifts does not change the tails.

For a simple with coefficient B we have X=B and X^∨=B on the
right. For a product of spheres S^{p_i+1}, p_i≥1, the dimensions
of homology of the loop space count tuples of nonnegative integers
satisfying Σ p_i u_i=n, by the one-generator sphere calculation and
Künneth. In a sufficiently large fixed window these counts have
order n^{r−1}: the first r−1 entries have O(n^{r−1}) choices and
the last has boundedly many, while restricting the first r−1 to a
small fixed fraction of the range allows filling to within p_r of
n by the last. This proves the example. The object is indecomposable.
Indeed B has endomorphism ring k in 𝒬_B by the quotient triangle
for a≥2. The endomorphisms of the representation are the degree-zero
part of the tensor of the graded endomorphisms of the simple over T
and of B in 𝒬_B, by perfection of the simple and the diagonal formula.
Positive T-degrees form a nilpotent ideal because the simple has bounded
self-Ext and no negative self-Ext. The residue ring is k.
