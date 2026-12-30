# Triangular matrices in the endomorphisms of both tensor inputs

Date: 2026-12-16T07:34:40+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the minimum model of the
[uniform bound theorem](2026-12-15-232025-uniform-bounds-on-tensor-images-and-faithfulness-on-finite-diagrams.md)
over ℂ with strict cut (t,f), finite tilted heart h and simple
target F. Write 𝒫 for projectively trivial maps in h and ℐ for
the dual ideal. Let N_m denote the nonunital algebra of strictly
triangular m by m matrices. A subquotient means a quotient of a
subalgebra, allowing nonunital subalgebras.

## Statement

For each m≥2 there is a finite stage A in F with the following
properties.

* If 𝒫(W,A[1])≠0 for W∈h, then 𝒫(W,W) has N_m as a
  subquotient. Dually the same holds for ℐ(W,W) if
  ℐ(D(A_A),W)≠0.
* For T∈t, U∈f and a B-bimodule map

      α : T⊗ₖD U → F/B

  with image outside A/B, both 𝒫(T,T) and ℐ(U[1],U[1])
  have N_m as a subquotient. In fact smaller one-sided ideals
  of dimension at most dim Ext¹_B(T,U), defined by the individual
  map α, already have this property.

In particular dim Ext¹_B(T,U) ≥ m(m−1)/2 in the second assertion.
For a fixed nonzero noncommutative polynomial there is one finite
stage bounding the images of **all** tensors for which either
endomorphism algebra satisfies this identity. This includes all
bricks on either side. It also implies uniform vanishing in the
first test for all bricks of h.

## Functors from individual tensor maps

For the second assertion take the transformation

    d : D Hom_h(−,U[1]) → Hom_h(T,−)

corresponding to α under the
[tensor description](2026-12-12-224121-the-image-of-the-interval-limit-and-maps-between-tilting-generators.md)
and the [adjunction](2026-12-16-005006-an-adjoint-pair-and-idempotence-of-the-lifting-ideal.md).
Both descriptions use the map τT→U, which factors through fτT.
Use J=im d and W=T. Then J⊆𝒫(W,−), and J(T) is a left ideal
of End(T) of dimension at most dim Hom_h(T,U[1]). At B[1]
the values of d are the connecting classes of the slices of α,
by the tensor formula at B[1]. In particular

    im α ⊈ A/B     ⇒     J(A[1])≠0.                               (1)

Indeed if J(A[1])=0 each connecting class pushes to zero along
B→A, so each slice lifts to A/B. The lift agrees with the slice
in F/B by Hom_B(T,F)=0. The opposite construction uses the
corresponding map on the other side, with the same bound on
dimension by duality.

We prove the result together with the first assertion, for which
we simply take J=𝒫(W,−). In either case J sends monomorphisms
to injections and epimorphisms to surjections. In the image case
use that the domain of d sends epimorphisms to surjections. For
𝒫 use the [lifting property](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md#the-criterion).
All 𝒫(W,W) are in the endomorphism radical. Indeed an invertible
component between indecomposable summands would give a nonzero
projective in h. In the stationary case this contradicts nilpotence
of 𝒫. In the escape case its identity would factor through a
finite lower tilting generator by lifting across a cover. Such a
summand belongs to t, has projective dimension at most one, and
has zero Ext¹ against t. A nonzero finite such module is excluded
by the [finite summand argument](2026-12-16-072257-pure-extensions-between-the-countable-torsion-modules-at-escape.md).

We can consider a sequence (W_i,J_i) with J_i(A_i[1])≠0 at
increasing cofinal stages A_i. This suffices by contradiction
for the uniform assertions. We are necessarily in the escape
case by the uniform bound theorem applied to the universal tensor
for H⁰W_i. Here 𝒫(W_i,−) agrees with 𝒫(H⁰W_i,−) by the
[source test](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md).

## Growth on every fixed finite diagram

For each b, J_i is eventually faithful on the full subcategory of
objects of total ordinary cohomology dimension ≤b. Indeed any
fixed nonzero X has finite sums surjecting in h onto A_i[1] for
all large i by [generation at late stages](2026-12-13-054512-testing-maps-by-the-regular-module-and-generating-all-late-modules-after-tilting.md).
Thus J_i(X)≠0. As in the
[bounded diagram argument](2026-12-15-232025-uniform-bounds-on-tensor-images-and-faithfulness-on-finite-diagrams.md#faithfulness-on-bounded-objects),
the image of any nonzero map on the indicated subcategory has
a subquotient on a fixed finite list of nonzero objects. The
rank on the map equals the dimension on its image and hence is
bounded below by the dimension on that subquotient.

For fixed Y,Z∈h we have eventually

    J_i(Z) 𝒫(Y,W_i) = 𝒫(Y,Z),                                     (2)

where products take sums. For a nonzero linear functional λ
on the right side, use the natural injection of Claim 103

    D𝒫(Y,Z) ↪ Hom_h(Z,𝕃Y),        𝕃Y=(fτH⁰Y)[1].

Write β for its image. For u∈J_i(Z) the functional v↦λ(uv)
on 𝒫(Y,W_i) corresponds to βu by naturality. Thus the pairing
(u,v)↦λ(uv) has rank exactly rank J_i(β), eventually positive
uniformly in λ≠0. This proves (2).

In fact dim J_i(Z) tends to infinity for every nonzero Z.
Fix r≥1 and choose a nonzero composite of r+1 maps in 𝒫 ending
at Z by idempotence and nonvanishing in Claim 103. Apply (2)
at all of its finitely many pairs of adjacent objects. In each
expanded product every intermediate pair v u lies in J_i(W_i)
by functoriality. Thus

    J_i(Z) J_i(W_i)^r ≠ 0.

The action here is by composition in Hom_h(W_i,Z). Even if
J_i(Z) is only viewed as a vector space, it is stable under this
right action by functoriality applied to maps W_i→Z. The acting
algebra is nilpotent, so each of the first r inclusions in the
chain of images of successive powers is strict. This proves
the growth assertion. Returning to the fixed finite list of
subquotients, all the ranks in the preceding paragraph now tend
to infinity uniformly for λ≠0.

## One map and a triangular action

Consequently for all sufficiently large i there is **one** map
a∈𝒫(Y,W_i) with

    J_i(Z) a = 𝒫(Y,Z).                                           (3)

Indeed maximize the rank of u↦ua. If it is below dim 𝒫(Y,Z),
take a nonzero λ killing the image. For every v∈𝒫(Y,W_i) and
u in the kernel we have λ(uv)=0. To see this vary a to a+c v
and take the linear coefficient in the wedge of the images of a
basis modulo the kernel with the image of u. This uses the
infinite field. Thus the pairing above has rank at most dim 𝒫(Y,Z),
contrary to the uniform growth.

Choose a chain of m successive ordinary monomorphisms in 𝒫

    0 ≠ Y₁ → Y₂ → ⋯ → Y_m → Y_{m+1}

in t by the [union result](2026-12-16-072257-pure-extensions-between-the-countable-torsion-modules-at-escape.md).
These are monic in h too. Set Y equal to the sum through Y_m and
Z equal to the sum through Y_{m+1}. Use (3) for this pair. The
map a is monic since the sum of the m inclusions into the next
terms factors through it. Every endomorphism p of Y in 𝒫 is the
composite u a for some u∈J_i(Y), by projecting from Z. Hence a u
belongs to J_i(W_i) and acts on the subobject a(Y) by p.

Inside 𝒫(Y,Y) the elementary matrices given by the inclusions
Y_j→Y_l for j<l, composing along the chain, span a copy of N_m.
In J_i(W_i) take the subalgebra preserving a(Y) and inducing
operators in this copy. Restriction surjects onto N_m by the
previous paragraph, as required. Apply the argument in the
opposite heart for the second input. Taking a common later stage
preserves the bounds since the transition maps A[1]→A'[1] are
epic in h.

Finally any nonzero polynomial identity of the stated endomorphism
algebras has zero constant term. Such a polynomial fails on some
N_m. For example act by concatenation on the words of lengths
zero through its degree, truncating all longer words and ordering
by length. Evaluation on the empty word is nonzero. Identities
pass to subquotients, proving the assertion.

## Canonical implications

This strengthens the tensor bounds of Claim 103. It gives no upper
bound on polynomial identities of the varying inputs.
