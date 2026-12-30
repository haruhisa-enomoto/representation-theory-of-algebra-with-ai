# A zero-or-one law for decreasing one-sided ideals

Date: 2026-12-16T18:06:40+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the simple target F of Claim 95. For a projective state μ,
normalized by μ([F])=1, let ρ_μ be its
[least matrix rank](2026-12-13-002435-ranks-on-the-simple-target-and-limits-along-negative-labels.md).
For any right submodule L of a finite free column module use

    s_μ(L)=sup {ρ_μ(x) : x a finite matrix with columns in L}.

## The dichotomy

Take a decreasing system I_A of right ideals of F indexed by
stages, with A I_A⊆I_A. For each extreme projective state μ,

    lim_A s_μ(I_A) ∈ {0,1}.                                       (1)

It suffices to have a sequence along an exhaustion. One may
also take left ideals with the opposite invariance.

In fact one has

    s_μ(L)=sup { μ([eF^m]) : e²=e∈Mat_m(F), eF^m⊆L }              (2)

for L⊆F^m. The inequality needed for (2) follows by taking the
invertible block of x at any late stage as in the minimum-rank
proof of Claim 100. More explicitly, modulo the stage radical
take a largest isomorphism between summands of the source and
target, lift the summands and compress x between them. This
compression is invertible, so the image under x of the lifted
source summand splits off in the target. Its state is the
corresponding weighted sum of ranks on the stage simples. Those
sums increase to ρ_μ(x). This proves (2).

The size s_μ is additive on external direct sums by the block
sum equality and vertical concatenation inequality for ρ_μ.
Matrices inducing mutually inverse maps of submodules preserve
size, by the product inequality. The function is also affine in
μ: use concatenation of finitely many test matrices to approach
any prescribed finite list of suprema simultaneously.

For each matrix idempotent e set

    ν([eF^m]) = lim_A s_μ(e I_A^m).

One can work past a stage containing the entries of e, and any
matrices needed to compare equivalent idempotents. The preceding
properties give a positive homomorphism on K₀ dominated by μ.
Thus ν=cμ by extremality, with c the limit in (1).

Fix a stage A and an idempotent e∈I_A. At all sufficiently late
stages S⊇A, the direct sum of eF and (1−e)I_S lies in I_A.
Consequently

    s_μ(I_A) ≥ μ([eF]) + c(1−μ([eF])).

Use (2) to take the supremum over e. If c>0 this forces
s_μ(I_A)=1, for every A, proving (1).

## Application to double derivations

Use the finite-dimensional spaces of double derivations

    D_A = {d:F→F⊗ₖF : d(A)⊆A⊗ₖA}.

They are increasing with union all double derivations, by
[Claim 97](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md).
Indeed the extension proof applies starting with any stage.
Use the right ideals

    I_A = {u∈F : d·(u⊗1) is inner for every d∈D_A}.

Since D_A is stable under multiplying the first coefficients on
the right by A, the hypotheses hold. Each I_A is essential,
containing all V_S of [Claim 129](2026-12-16-174942-double-derivations-are-inner-after-one-sided-multiplication.md)
for S⊇A. When the limit at μ is zero, even the sum of those
V_S over S⊇A has size tending to zero there.

For the extension length use the common projective weight b
of [Claim 101](2026-12-13-005445-the-common-limiting-weight-on-the-two-sides-of-the-simple-target.md)
and write b=Σ b_μ μ with nonnegative coefficients at extreme
states. Use the zero expansion when b=0. There are finitely many
extreme states since the state space is a finite-dimensional
simplex. Write m(d) for the infimum of the lengths of
[Claim 96](2026-12-12-235028-subobjects-quotients-and-two-lengths-in-the-tilted-heart.md#the-length-of-an-extension)
using V=W=F and restricting d to B. Then

    m(d) ≤ Σ { b_μ : lim_A s_μ(I_A)=0 }.                          (3)

There is also the bound using the second-side ideals.

To prove this take A with d∈D_A. For any idempotent e∈I_A,
the restriction of d·(e⊗1) is already inner with coefficients
in F⊗ₖS for sufficiently large S. Thus the heart map from
D(S_B) to F[1] of Claim 96 followed by right multiplication
by e vanishes, as is seen by taking the implementing tensor
in that extension. Its image is therefore in (F(1−e))[1].
The length formula of Claim 96 gives

    m(d) ≤ b([F])−b([eF]),

using the common weight on the two projective sides. By (2)
and simultaneous approximation the supremum of b([eF]) for
these e is Σ b_μ s_μ(I_A). Indeed one can approximate the
weighted rank sum of a single concatenated matrix using the
same stage summand for all states. Now use (1) to obtain (3).

In particular a strictly positive m(d) requires an extreme
state with positive coefficient and limit zero on the first
side, and one on the second side. These states need not be
the same by this argument. The statement concerns double
derivations on F, without asserting that the derivations with
other coefficients in Claim 96 can be replaced by these.
