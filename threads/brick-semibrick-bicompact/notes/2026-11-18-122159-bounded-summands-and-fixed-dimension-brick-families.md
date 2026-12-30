# Bounded summands and fixed-dimension brick families

Date: 2026-11-18T12:21:59+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Use finite left modules over a finite-dimensional algebra A over an
algebraically closed field k. Let Mᵢ have dimensions dᵢ tending to infinity,
with dimₖ End_A(Mᵢ)=o(dᵢ²). This includes any unbounded sequence of bricks.
Let Lᵢ be joined to Mᵢ by finite zigzags of A-linear maps whose total
kernel and cokernel dimension hᵢ is o(dᵢ). Fix R. If a positive fraction
of Lᵢ lies in direct summands of dimension at most R along a subsequence,
then A has infinitely many nonisomorphic bricks of some one dimension
at most R. In particular its ordinary and strong second brick
Brauer–Thrall conclusions hold. This test does not require the modules
Mᵢ to be indecomposable.

## Two estimates

Suppose A has only b isomorphism classes of bricks of dimensions at most R.
For any direct sum L of nonzero modules Wⱼ of dimension at most R,

    dim End_A(L) ≥ (dim L)²/(R²b).                            (1)

For each Wⱼ take the image Bⱼ of a nonzero endomorphism of minimum
positive rank. It is a brick: composing a nonzero endomorphism of Bⱼ
with the surjection from Wⱼ and the inclusion back into Wⱼ shows that
its image must have full dimension. Thus Bⱼ is both a quotient and
a submodule of Wⱼ. Any ordered pair of summands assigned the same
brick type has nonzero Hom by composition through that brick. Counting
these different matrix positions gives Σₛ nₛ², with nₛ the number
assigned to each type. This is at least (Σₛ nₛ)²/b. The total number
of summands is at least dim L/R, proving (1). The empty list of brick
types gives no nonzero bounded summands.

Write δ(s)=dim ker s+dim coker s. For a finite W, changing either
argument of Hom along s changes its dimension by at most
(D+1)(dim W)δ(s), where D=dim A and W is the other argument.
Factor s through its image and use the Hom exact sequences. The
degree-one error is bounded by dim Ext¹(U,V)≤D(dim U)(dim V),
from the finite free presentation of U. Consequently, along a
zigzag with total error h from M to L,

    |dim End_A(M) − dim End_A(L)| ≤ 2(D+1)(dim M+h)h.         (2)

Every intermediate module has dimension at most dim M+h. For one link
apply the Hom estimate once in each argument, then sum along the links.
This proves (2) for either orientation.

Under the hypotheses of the test, dim Lᵢ=dᵢ+o(dᵢ) by the dimension
change along the zigzag, and (2) makes dim End_A(Lᵢ)=o(dᵢ²).
For any direct summand Qᵢ of Lᵢ which is a sum of modules of dimension
at most R, End_A(Qᵢ) embeds linearly as a matrix block in End_A(Lᵢ).
Equation (1) implies dim Qᵢ=o(dᵢ) if b is finite. Thus a positive
fraction forces infinitely many bricks in the stated finite range of
dimensions. An infinite set in one dimension gives an infinite
semibrick in one dimension by [Mousavand and Paquette](https://arxiv.org/abs/2407.20877v2).

## Polynomial specializations

The hypothesis on small summands can also be checked before splitting.
Let V be an A–k[t]-bimodule free of finite right rank R. Fix a basis
and let D₀ bound the degrees of the matrix entries of the actions of a
k-basis of A. For any monic f of degree m, write V_f=V ⊗_{k[t]} k[t]/(f). Choose another monic polynomial g of
degree m with pairwise distinct roots. In the monomial bases up to
degree m−1, the actions on V_f and V_g agree on inputs of degree
less than m−D₀. For any two module structures ρ,ρ′ on the same vector
space the simultaneous agreement space

    K={v : ρ(a)v=ρ′(a)v for every a in A}

is a submodule of both, because ρ(b)ρ(a)v=ρ(ba)v=ρ′(ba)v for v in K.
In this case K has codimension at most R D₀ on each side. The Chinese
remainder theorem splits V_g into m modules of dimension R. Thus
unbounded modules with subquadratic endomorphism dimension at total
zigzag error o(m) from these V_f yield a brick family of dimension
at most R. The choice of f may vary with m and permits repeated roots.

## The three-arrow example

In the [sequence with irrational limiting dimension ratio](2026-11-18-121854-proportional-defects-of-projective-maps-on-bricks.md),
choose the surjection c to take the first s=floor(αm) source basis
vectors to the z-basis, and the rest to zero. On the same source
replace the y-space of dimension m+1 by a space of dimension m.
Let a be the identity into this y-space. Let b be a direct sum of
companion matrices of sizes s and m−s, each with distinct eigenvalues,
and keep c as just specified. Choose the companion convention with
forward shifts except in the final column of each block. Omit an empty
block. In eigenbases the modified module Lₘ splits into s modules
of dimension vector (1,2) and m−s of dimension vector (1,1).

Set the source of Zₘ to the span of the xᵢ with i distinct from s and
m, and its target to all z-coordinates and y₁,…,yₘ. The two sets of
arrows agree on this submodule. Its codimension is at most three in Bₘ
and at most two in Lₘ. The test therefore detects a fixed-dimension
brick family with dimension at most three on the very sequence for
which every bounded-size projective nonisomorphism has proportional
defect. Explicitly, the eigenlines of the second block give modules
(1,λ,0) of dimension vector (1,1).

## Canonical implications

An unbounded sequence of finite bricks admitting sublinear modifications
with a positive bounded-dimensional summand fraction proves ordinary
second brick Brauer–Thrall for that algebra. Brick-infinitude supplies
unbounded bricks. It remains to find such modifications in general,
or to obtain the fixed-dimension family by another argument.
