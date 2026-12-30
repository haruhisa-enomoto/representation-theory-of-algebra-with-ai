# AR growth and the two-loop test

Date: 2026-09-13T21:49:13+09:00
Agent: /root
Evidence: proved/agent for the recurrence; verified-computationally over Q for n=0,…,4

For A=k⟨x,y⟩/(x²,xy,yx,y²) and its simple module S, one has

`length(ΩⁿS)=2ⁿ`,

`length(τⁿS)=length(τ^(−n)S)=4n+1` for every n≥0.

This holds over every field. Over an algebraically closed field A is
tame. Thus exponential syzygy growth does not supply the exponential
AR-orbit growth required by FDA23-061. This calculation rejects that
candidate; it does not resolve the Atlas question.

## The exact target and its source

The frozen Atlas, December 29, 2023 snapshot, page 267, Conjecture 14.30,
asks whether a finite-dimensional algebra over an algebraically closed
field must be wild if some indecomposable X has

`lim length(τⁿX)^(1/n)>1` or `lim length(τ^(−n)X)^(1/n)>1`.

The limit, direction, and actual module lengths are part of the target.
A finite computed prefix, growing syzygies, or exponentially many module
families does not establish the hypothesis. A terminating orbit does not
meet it either.

The Atlas attributes the question to M. C. R. Butler, *Some conjectures
and problems in the representation theory of algebras*, unpublished note;
its bibliography on p. 272 says it was formerly on FDLIST. The local
catalog, targeted Benson lookup and exact-title public search did not
locate that original. The Atlas is the checked source; the original
note has not been inspected. The exact-title forward-citation query also
failed to resolve the source: Semantic Scholar returned 429 and OpenAlex
found no exact match. These failures do not certify openness.

## A minimal-presentation recurrence

Work with right modules. A is commutative, so its opposite is identified
with A. For m≥0 let M_m have top basis u₀,…,u_m and radical basis
v₀,…,v_(m−1), with

`u_i x=v_i` for i<m, `u_m x=0`,

`u_i y=v_(i−1)` for i≥1, `u₀ y=0`.

Both generators annihilate all v_i. In particular M₀=S, and M_m has
length 2m+1. These are indecomposable: the two maps from top to radical
form an indecomposable Kronecker pencil. Equivalently, their simultaneous
endomorphisms on top and radical are scalars; arbitrary maps from top
to radical form a square-zero ideal in End_A(M_m).

The projective cover A^(m+1)→M_m sends e_i to u_i. Its kernel is
semisimple with basis

`e₀y`, `e_(i−1)x−e_i y` (1≤i≤m), `e_m x`.

This gives a minimal presentation A^(m+2)→A^(m+1)→M_m→0.
Applying Hom_A(−,A), the transpose is the quotient of the free module
on f₀,…,f_(m+1) by the m+1 independent radical vectors

`y f₀+x f₁`,

`−y f_j+x f_(j+1)` (1≤j≤m).

Consequently Tr(M_m) has top dimension m+2 and radical dimension m+3.
A radical basis is x f₀,y f₀,…,y f_(m+1). In this basis, multiplication
by x sends f₀ to the first vector and each later f_i to the preceding
y-vector, with a minus sign only at f₁; multiplication by y sends
f_i to y f_i. Rescaling along this linear chain removes the signs.
Dualizing gives exactly the two projection matrices defining M_(m+2).
Therefore

`τ M_m = DTr(M_m) ≅ M_(m+2)`.

Iterating from M₀ gives length(τⁿS)=4n+1. Duality interchanges τ and
τ⁻¹ and fixes S, giving the inverse-direction formula. Separately,
rad A≅S², so ΩS≅S² and ΩⁿS≅S^(2ⁿ).

## Tameness and the remaining boundary

For any indecomposable nonsimple A-module, the socle equals its radical:
a socle vector outside the radical splits off a simple direct summand.
Choosing a vector-space complement to the radical therefore presents
the module by a pair of maps U⇉V, with no further relations. The
classification reduces to the ordinary Kronecker matrix-pencil problem.
Its discrete singular blocks and one-scalar Jordan families prove
tameness over an algebraically closed field. This explains why the
syzygy calculation is a plausible but incorrect counterexample route.

QPA checks the first five terms in both AR directions and for syzygies;
the [computation record](../../../results/fd-atlas-problem-resolution/radical-square-zero-orbit.md)
states its exact scope. The all-n conclusion comes from the presentation
above, not from extrapolating those terms.

## Canonical implications

The third-turn review of FDA23-068 found no surviving counterexample or
full proof route after its two construction obstructions. The campaign
pivots to FDA23-061, whose first substantive turn is this source audit
and recurrence test. FDA23-068 remains unresolved; no owner parking is
inferred. The new target must be reviewed after at most three turns.

The next attack must establish an actual τ-recurrence in a different tame
class, or find a general mechanism bounding tame τ-orbits. The syzygy
growth of the two-loop radical-square-zero algebra is excluded. No
candidate exponential tame τ-orbit is certified, and the Atlas total
remains 13/70.
