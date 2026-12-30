# Computing the ideal by tensor powers and traces

Date: 2026-12-29T20:46:55+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The least ideal has a finite formula for each space of maps.
It needs no list of indecomposables of the ambient category or
even of the hull. The only projective input is a single deflation.

## 1. The recipe

Work in the setting of [the corrected construction](2026-12-29-201952-one-deflation-and-one-inflation-generating-the-same-least-ideal.md).
Let T=add t be deflation-closed with n indecomposable types.
Assume n is finite and positive, as the answer for n=0 is zero.
Take a deflation P→t in the hull B from a B-projective P.
Use Artin duality D. With multiplication by composition set

    A = End(t),        L = D𝔼_B(t,t),       H_X = C(X,t).

Here H_X is a left A-module by postcomposition. In the bimodule
L the left action is dual to pullback in the first variable, and
the right action is dual to pushforward in the second. Form one
finite left A-module

    W = ⨁_{0≤r<n} L^{⊗r} ⊗_A H_P,          L^{⊗0}=A.

All tensor powers are over A. For each X start with K₀=0 in H_X.
Given Kⱼ, take the inverse image Kⱼ₊₁ of the trace of W in H_X/Kⱼ.

    Kⱼ₊₁/Kⱼ = sum of the images of all A-maps W → H_X/Kⱼ.

Stop at equality, writing K_X for the final submodule. There are
at most length H_X strict steps, independently of the bound n on
the tensor powers.

**Theorem.** The least ideal I of claim 176 is given by

    I(X,t) = K_X,             I(X,Y) = C(t,Y) K_X,                 (1)

where the second expression allows finite sums. Thus testing an
arrow in C only uses finite modules on the original input T and
composition. To read the inflation sources, take a generating set
of K_X and use it as the components of X→tᵐ. The object X belongs
to the output exactly when this map is an inflation. Indeed it
is a left I-approximation by (1), so cancellation applies.

## 2. Why this works

The finite contravariant modules on T are the finite right
A-modules. For a presentation M=coker C(t,g) with g between
members of T, the tensor product M⊗_A H_P is coker C(P,g).
It vanishes exactly when g is a deflation. Indeed P lifts
through such a deflation, and conversely a deflation from a
sum of copies of P onto the target then factors through g.
Use cancellation.

The operation of taking the other defect and dualizing is

    F(M) = D Hom_A(M,𝔼_B(t,t)) ≅ M ⊗_A L.

Therefore the [finite stopping theorem](2026-12-29-140057-stopping-defect-iteration-by-exchanging-injectives-and-projectives.md)
identifies the greatest class Θ of iterable defects with

    Θ = {M | M⊗_A W = 0}.

In particular DΘ = W^⊥ on the left, where the perpendicular
denotes vanishing of Hom. By [the radical formula](2026-12-29-201952-one-deflation-and-one-inflation-generating-the-same-least-ideal.md#5-why-the-universal-choices-exist-and-stop)
the row of I on T is the torsion radical of H_X for the torsion
pair with torsion-free class DΘ. Each trace step adds a quotient
of a finite sum of W, so K_X lies in the torsion class. The final
quotient lies in W^⊥. This is the torsion sequence and proves the
first equality of (1). Generation into T gives the second.

Equivalently this torsion class is the **smallest torsion class
containing H_P and closed under L⊗_A−**. Indeed it is generated
by W, and L⊗_A W lies in it since FΘ⊆Θ and tensor products
associate. Right exactness then preserves membership for quotients
and successive extensions, and the trace calculation gives every
member this way. Conversely stability and the initial term force
all the displayed powers.

The formula is independent of the projective deflation. In the
presence of a projective generator one may of course just take
that generator up to finite sums.

## 3. Why one trace can be too small

Take finite-dimensional representations over a field of

    1 → 2 → 3,       with the composite zero,

and T the whole category. The indecomposables are the intervals
1,2,3,12,23. Indeed split the middle vector space along the
image of the first map inside the kernel of the second. The
projectives are 12,23,3 and the injectives are 1,12,23. Take
t to be the sum of all five intervals.
One can take P=12² ⊕ 23² ⊕ 3, using the projective covers.
Write Sₓ for the covariant simple functor supported at x.

For Y in T the module L⊗_A H_Y corresponds to D Ext¹(−,Y).
Thus L⊗_A H_P is S₂. Indeed 12 and 23 are injective and the
only nonzero Ext¹ from an indecomposable to 3 is the copy of
the field from 2. For the next step use the presentation
H₁₂→H₂→S₂→0 arising from 2→12. It gives L⊗_A S₂=S₁.
This follows also from the projective presentations

    3 → 23 → 2,           2 → 12 → 1.

Finally S₁=H₁ and 1 is injective. Thus W=H_P ⊕ S₂ ⊕ S₁.

Now H₂ has the nonsplit sequence of covariant modules

    0 → S₁₂ → H₂ → S₂ → 0.

The trace from H_P is exactly S₁₂ by Yoneda. The inclusion
2→12 factors through a projective while the identity of 2 does
not. Neither S₂ nor S₁ maps nontrivially to H₂, since the
inclusion sends the identity to a nonzero element and H₂
vanishes at 1. Thus K₁=S₁₂. In the quotient S₂ the trace
of W is everything. The second step gives K₂=H₂, recovering
the identity in the least ideal.

## Canonical implications

The least ideal and membership in its inflation-source family
can be evaluated at an individual object using the single finite
algebra End(t). The two bounds concern different operations.
The number of types bounds the number of tensor powers used.
The length of H_X bounds the number of trace steps.
