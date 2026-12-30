# The radical by cyclic words

Date: 2026-12-27T11:38:38+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

This gives a short substitute for the higher homology calculations in
positive characteristic. Only commutator quotients and ordinary tensor
products are used. The central observation is that nilpotent cyclic
words are functorial for partial traces and vanish on free factors.

Let k be a field of characteristic p>0, A a finite-dimensional
k-algebra, and X a finite bimodule. Write [X]=X/[A,X] and use products
over A. For n=pʳ let Cₙ act by rotation on [Xⁿ]. Define

    Φₙ : [X] → [Xⁿ]_{Cₙ},       [x] ↦ class of x⊗⋯⊗x,
    N(X) = { v ∈ [X] | Φₙ(v)=0 for some n=pʳ }.

Here the subscript means coinvariants. Expansion in two letters proves
additivity since every nonconstant necklace has size divisible by p.
The classes for ax and xa agree by balancing, including at the cyclic
seam. Thus Φₙ is well defined and n-power semilinear. A vanishing
persists under a further p-fold repetition. Indeed applying Φₚ to Xⁿ
and then taking all rotations identifies words differing by the
rotation of one letter of the repeated block. Thus N(X) is a subspace.

## Three properties

1. Bimodule maps preserve N. So does rotation [XY]→[YX], since on
   a repeated word this is the rotation of a single X across the
   whole circle, commuting with rotation of blocks.
2. N(U⊗ₖA)=0 for every left A-module U. In fact the [−] quotient
   of its n-th power is U^{⊗ₖn}, by absorbing each A into the next U,
   with ordinary rotation. For 0≠u∈U choose a linear functional taking
   u to 1. Its n-fold tensor detects the repeated word in coinvariants.
   This also proves the assertion for summands and by reversal for
   A⊗ₖV with V a right module.
3. For split A, N(A) is precisely the image of rad A in [A]. Here
   Φₙ([a])=[aⁿ]. Every radical element is nilpotent, and on the
   semisimple quotient the ordinary trace on each matrix factor takes
   this map to n-th powering, which has zero kernel.

## Partial traces

Let M be a finite bimodule projective separately on both sides. For
f:MX→YM the left partial trace T(f):[X]→[Y] is the composite

    [X] → [DMX] → [DYM] → [YMD] → [Y],

where D=Hom_A(M,A) for left modules. Use coevaluation, Df, rotation,
and evaluation in order. This is the degree-zero construction of
[/root/winding](2026-12-27-112442-two-transfers-by-cyclicity-and-dimension-shifting.md).
By property 1 it preserves N. If f factors through a projective
bimodule, the composite factors through sums of [D(A⊗ₖA)].
Since D(A⊗ₖA)≅D⊗ₖA, it kills N by property 2. The same is true
for the right partial trace by reversal.

Suppose ε:M→A has both contractions a=ε M, b=M ε equal and
invertible modulo maps through projective bimodules. Choose a common
inverse Δ:M→M² there. Write L=T(1_M) on [A] and S=T(Δ):[A]→[M].
Then on N one has

    ε_* S = T(aΔ) = L,            S ε_* = T(Δ b) = 1.

Indeed the second identity uses T(1_{M²})=1 on [M], directly the
dual basis identity with the scalar moved around the commutator
quotient. So L is a projection on N(A) onto ε_*N(M). The opposite
transfer is a projection onto exactly the same subspace.

In particular for split A the two transfers are projections onto the
same subspace on the radical part, their difference has square zero
there and the characteristic polynomials of the restrictions agree.
There is no bound on the Loewy length. The argument works over
imperfect fields as stated.
