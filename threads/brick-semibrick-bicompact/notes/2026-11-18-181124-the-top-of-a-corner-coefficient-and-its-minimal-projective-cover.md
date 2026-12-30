# The top of a corner coefficient and its minimal projective cover

Date: 2026-11-18T18:11:24+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Fix a brick on a generating corner and an indecomposable R on a
cogenerating corner, and consider A-bricks with these two restrictions
up to multiplicity, over an algebraically closed field. Write F=End(R)
and V for the left F-module of row maps between the two labels. Put
f=dim F and v=dim V. The same argument applies to the Grassmannian
of cogenerated lifts over a power of one indecomposable at a loopless
vertex deletion, with V its coinduction quotient.

**Theorem.** If infinitely many bricks in these systems occur and

    v > f max(dim soc({}_F F), dim soc(F_F)),

then A admits an infinite semibrick of one ordinary dimension vector.
The socles are those of the regular module on its two sides. More
precise necessary conditions in a brick-discrete algebra involve the
number of generators of V or its dual and the socle of the kernel
of its projective cover. They distinguish coefficients of the same
ordinary dimension.

## Choosing the smaller root

Assume brick-discreteness and an unbounded sequence in the given
class. The scalar multiplicities s and endomorphism algebra
multiplicities t satisfy

    s²−vst+ft²=1.

The discriminant Δ=v²−4f is nonnegative. If Δ were a positive
square then (2s−vt−√Δ t)(2s−vt+√Δ t)=4 would bound both sizes.
Write ρ=(v−√Δ)/2. By taking the annihilator of the column at the
scalar vertex on the large-root side, we obtain brick matrices
Z of sizes (s,t) over a left module W for an algebra B, where
(B,W)=(F,V) or (Fᵒᵖ,V*). We reuse s for the reflected size when
needed. The ratios s/t are strictly less than ρ and approach it.
For each brick Z the regular-module evaluation

    Bᵗ → Wˢ,        (hⱼ) ↦ (Σⱼ hⱼ zⱼᵢ)ᵢ

is injective. [The embedding, the quadratic form and the orientation](2026-11-18-180836-splitting-the-regular-module-from-a-large-corner-coefficient.md#an-embedding-of-regular-modules).

## Orthogonal pairs on the top of W

Let g=dim(W/(rad B)W). If

    g ≥ ρ+1/ρ,                                                       (1)

there is an infinite fixed-vector semibrick. For a matrix over W its
reduction to the top is an arbitrary g-arrow Kronecker tuple of
sizes (s,t). Two such top tuples with zero Hom force the scalar map
of any morphism between their lifts to vanish. If regular-module
evaluation is injective for the source lift, its target matrix
then vanishes as well, one row at a time.

The sizes admitting injective regular-module evaluation up to a
common multiple form a rational closed cone. In fact let E be the
space of operators B→W, h↦hw for w∈W. Its criterion is

    t dim H ≤ s dim E(H)    for all vector subspaces H⊆B.

This follows from the rectangular tensor blowup criterion applied
to an s by t block matrix in E. The cone of sizes which are
admissible for the original algebra up to a common multiple is also
rational and closed. In the reflected orientation this latter cone
is carried by the integral change (s,t)↦(vt−s,t); back in the
original orientation the only issue is to meet its admissible open.
At a single deletion the cone is just 0≤s≤vt.
[The admissible cone for two corners](2026-11-18-180651-reflecting-arbitrary-free-corner-coefficients-and-their-duals.md#returning-to-admissible-modules)
and [tensor blowups for matrix spaces](https://arxiv.org/abs/1512.03531v6).

Both ratio intervals contain ρ by the original brick sequence.
Condition (1) puts ρ in the closed interval r²−gr+1≤0. If Δ is
nonsquare, ρ is interior to the first two rational intervals, so
there is a positive rational r in their intersection with
r²−gr+1≤0. The interval of this last condition has positive
length in the irrational case. If Δ=0 take r=ρ, which is rational.
Choose a common multiple of sizes realizing the two rank conditions.
On the space of pairs of W-matrices the condition of zero Hom on
the top in both directions is nonempty open at these sizes.
Indeed at negative quadratic form general Kronecker tuples are
stable and have positive-dimensional choice of orbits. At zero
form here one has g=2, s=t, and the pairs (I,0) and (I,I) suffice.
[The stability incidence inequality](2026-11-18-180252-brick-families-over-powers-of-two-corner-modules-and-a-frobenius-pairing.md#a-pair-with-zero-hom-at-the-new-size).
This open meets the nonempty open of injective regular evaluations
on both matrices. The resulting pair has zero Hom in both directions.

If the scalar vertex was reflected, the two joint k-columns are
injective, as a nonzero column kernel in either member would receive
a nonzero morphism from the other. Annihilators therefore give a
mutually orthogonal pair at the original sizes. At an admissible
multiple, orthogonality is now nonempty open in the original parameter
space of pairs and intersects the open of admissible pairs. Restrict
to the dense open of constant ordinary vertex ranks. The two modules
lie in a common irreducible component and give a fixed-vector
infinite semibrick by the [Mousavand–Paquette criterion](https://arxiv.org/abs/2407.20877v2).

## The kernel of the projective cover

In the remaining case g<ρ+1/ρ. The earlier reflection theorem excludes
a free W, since it gives a projective or injective coefficient in
the original orientation. Let K≠0 be the kernel of a minimal
projective cover Bᵍ→W and put h=dim soc({}_B B), j=dim soc({}_B K).
Lift the injection Bᵗ→Wˢ to a B-linear map Bᵗ→Bᵍˢ. The lift is a
split monomorphism. Indeed if its reduction modulo rad B failed to
be injective, a nonzero vector of scalars in that reduced kernel
would give a primitive source vector mapped into (rad B)ᵍˢ.
Multiplication on the left by a nonzero element annihilating rad B
on the right would then kill its image while preserving a nonzero
source vector. This contradicts injectivity. A matrix of full
column rank modulo the radical splits over the local algebra,
by extending the independent columns to a basis.

The image of the lift meets Kˢ trivially since its map to Wˢ is
injective. Projecting onto the free complement therefore embeds
Kˢ in Bᵍˢ⁻ᵗ, where the exponent is gs−t. Taking left socles gives

    sj ≤ (gs−t)h,         g ≥ t/s + j/h > 1/ρ + j/h.

Consequently the necessary inequalities for the small side are

    1/ρ + j/h < g < 1/ρ + ρ,         j/h < ρ.                      (2)

Writing c=dim K=fg−v also gives c<(f−1)ρ from the upper bound
on g and v=f/ρ+ρ. In particular ρ>1/h. Since x↦f/x+x is
strictly decreasing up to √f, and ρ≤√f, this yields

    v < f h+1/h,          hence v ≤ f h.

Using the larger of the left and right socle dimensions accounts
for both orientations. This proves the theorem. At a loopless
deletion the argument is identical because an injective column
already specifies a lift, as in [the deletion case of the regular
embedding](2026-11-18-180836-splitting-the-regular-module-from-a-large-corner-coefficient.md#one-deleted-vertex).
