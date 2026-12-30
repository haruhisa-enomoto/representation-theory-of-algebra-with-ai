# Two-sided slope cutoffs in the simple target

Date: 2026-12-20T05:06:12+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument at the 2026-12-19 Démonet campaign. Use
Claims 71, 95, 100 and the sign tests for the stages. In both branches.
This is a global estimate, not a settlement.

Let B⊂F be the simple target of the minimum model, over algebraically
closed k, with primitive idempotents e_a of the basic B. For a finite
B-bimodule Y write C_Y=(dimₖ e_a Y e_b) and

    d(Y) = dimₖ Y,       w_L(Y) = θᵀ C_Y 1,       w_R(Y) = −1ᵀ C_Y θ,

where 1 here is the all-ones column. Use left θ-slopes and right
−θ-slopes, in each case weight divided by ordinary dimension. The stage
signs on A/B mean that every nonzero left and every nonzero right
quotient has strictly positive slope for the respective convention.
This description follows from strict separation and the torsion
decomposition.

## Result

For r>0 let A(r)/B be the sum in F/B of the finite B-subbimodules
whose nonzero left and right quotients all have slope >r. Then
A(r) is a finite stage. These stages exhaust F as r decreases to zero.
With q(A)=θᵀ C_A θ one has

    r d(A(r)) → 0,           0 < q(A(r)) = o(r).

In particular q(A(r)) d(A(r)) → 0.

## Construction and weights

The condition on quotients on either side separately is closed under
quotients, finite sums and extensions, by additivity. Thus the family of
bimodules in the definition is directed. Each such bimodule N has
preimage a stage. Indeed N⊗_B N=0 by Hom_B(t,f)=0 after dualizing the
first factor. Multiplication modulo the preimage is therefore zero on
its square, proving closure under multiplication. For each stage A,
the left regular module lies in f on restriction and the right regular
module in D t, since each embeds in F. Consequently w_L(A) and w_R(A)
are strictly negative. Thus r d(N) ≤ w_L(N) < −w_L(B), and the sum
stabilizes at a finite member. Each fixed stage occurs inside A(r)
eventually since only finitely many quotient vectors occur on each side.

For stages A let b_L(A)=−w_L(A), b_R(A)=−w_R(A). Both decrease with
stage enlargement, since a stage difference has both positive signs
as a quotient of a stage modulo B. Write b_L,b_R for their limits.
The vectors C_A θ likewise decrease coordinatewise to a nonnegative
limit v. If v≠0 its normalization belongs to the state simplex J.
Indeed on any projective right summand of a finite free F-module
represented by an idempotent over a stage, take its θ-weight in the
old coordinates as a right module, without the minus sign, as the
stage increases. This is nonnegative by the right regular sign.
It decreases since each successive difference is a right summand of
copies of a stage difference, having nonpositive θ-weight with this
convention. The limits are additive and invariant under isomorphisms
by descent of finite matrices, giving a positive functional on right
projective K₀. Its coordinates are v. Use Claim 100, identifying the
left and right projective groups by duality. Hence θ·v=0 in either
case, and q(A)→0. Positivity of q(A) follows from the finite-image
argument in 2026-12-12-210451-positive-quadratic-values-tending-to-zero-on-the-interval-images,
which uses only the two stage signs, local integral coverage and
injectivity of the projective K₀ map, also available here.

For any fixed earlier stage D, the difference A(r)/D eventually has
all left and right quotient slopes >r, being a quotient of A(r)/B.
Therefore

    r(d(A(r))−d(D)) ≤ b_L(D)−b_L(A(r)).

First let r decrease to zero and then let D exhaust F. This proves
the size assertion.

## A bimodule inequality

Temporarily let α be any weight on the left and β any weight on the
right. Suppose for a finite bimodule Z that

* every left submodule has α-weight ≤0,
* every right quotient has β-weight ≥0.

Then αᵀ C_Z β ≤ 0.

Indeed take the left Harder–Narasimhan filtration by decreasing α-slope.
For completeness, choose the largest submodule of maximal slope, then
repeat on the quotient. A sum of two maximal-slope submodules has the
same slope by inclusion-exclusion. Every endomorphism preserves the
largest such submodule, since an image of it has at least this slope
if nonzero. The next maximal slope is strictly smaller by taking
preimages. Thus this is a filtration by subbimodules, of slopes
0≥λ₁>⋯>λ_m. In each factor Z_i the summands Z_i e_a all have slope
λ_i when nonzero, by semistability and additivity. Hence

    αᵀ C_Z β = Σ_i λ_i 1ᵀ C_{Z_i} β
              = λ₁ t₁ + Σ_{i>1} (λ_i−λ_{i−1})t_i ≤ 0,

where t_i is the β-weight of the suffix quotient from index i,
nonnegative by hypothesis. There is a symmetric assertion with the
two sides interchanged.

## The tail estimate

Let Y=A'/A(r) for a later finite stage A'. Thus both unshifted signs
hold on Y and Y contains no nonzero subbimodule with both strict
quotient slope bounds >r. Otherwise its preimage modulo B would also
have those bounds by extension closure.

Starting with Y repeatedly take the largest left submodule with all
nonzero quotient slopes >r, then the corresponding right submodule
inside it, and so on alternately. These torsion radicals exist by
closure under sums and quotients and are preserved by endomorphisms.
The resulting chain of subbimodules terminates at zero since two
successive equalities would give both bounds on the remaining
submodule. In each successive factor Z the side just tested has all
submodule slopes ≤r, by maximality of the radical. For example if
a submodule has larger slope, the largest one of maximal slope has
all its nonzero quotient slopes >r. The opposite side has all nonzero
quotient slopes >r by the preceding step, except in the first factor.

Apply the inequality with α=θ−r1, β=−θ−r1 or its symmetric assertion
to every factor after the first. It gives

    −θᵀ C_Z θ ≤ r(w_L(Z)+w_R(Z)) − r²d(Z).

For the first factor instead take α=θ−r1 and β=−θ. Both original
unshifted signs hold on this quotient of Y, so

    −θᵀ C_Z θ ≤ r w_R(Z) ≤ r(w_L(Z)+w_R(Z)).

Adding and letting A' exhaust F gives

    q(A(r)) ≤ r ( b_L(A(r))−b_L + b_R(A(r))−b_R ).

This proves the remaining assertion.
