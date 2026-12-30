# A chain of submodules of two arbitrary generators at negative sign

Date: 2026-12-29T13:56:58+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Use finite left modules over an Artin algebra A, composition columns d,
top columns t and the Cartan matrix C with columns dPᵢ. A generator
contains all the indecomposable projectives as summands. A weight u
has value u·dM on M.

## The assertion

Assume det C < 0. Choose any generators V and Z and any strictly
positive real column a. Put b = Ca. For each nonzero proper submodule
U of Z choose a nonzero nonnegative column q(U) supported on the
labels in tU. In particular q(U) may select just one of these labels.

There exist a nonzero weight u perpendicular to b and a chain of
length at most n−1, where n is the number of simple labels,

    W₁ ⊕ U₁ ⊊ ⋯ ⊊ Wₘ ⊕ Uₘ ⊂ V ⊕ Z.

Each Wᵢ is a nonzero proper submodule of V maximizing u among all
submodules of V. Each Uᵢ has the same properties in Z. They satisfy

    Hom_A(Wᵢ ⊕ Uᵢ, (V ⊕ Z)/(Wⱼ ⊕ Uⱼ)) = 0     for i ≤ j.         (1)

Each Wᵢ and each Uᵢ is unique in its own ambient module with its
composition column. For positive real xᵢ, s, r with Σ xᵢ = 1 one has

    D + s C Q = r b,    D = Σ xᵢ dWᵢ,    Q = Σ xᵢ q(Uᵢ).           (2)

In particular the maximum of (C⁻¹D)ⱼ / aⱼ is r, attained exactly off
the support of Q. Some entry of C⁻¹D is strictly below this maximum.
The top labels of all Wᵢ and Uᵢ miss every socle label of the last
quotient in (1). Those missing socle labels attain the maximum.
Also u·D > 0 and u·CQ < 0.

For V = Z one has Wᵢ = Uᵢ, by applying (1) to the two identity maps.
If A is basic and V = Z is the regular module, these are two-sided
ideals, since (1) gives invariance under every endomorphism.

## Projected submodule columns

Write |v| for the sum of coordinates, also on signed columns, and
let H be the hyperplane |v| = 0. For any b > 0 write

    π_b v = v − b |v| / |b|.

Take ε > 0. In H let K be the convex hull of the finite set of
projected columns

    π_b (dW + ε dU),      W ⊆ V,   U ⊆ Z.

The origin is an interior point. Indeed, a nonzero functional on H
extends uniquely to a weight u perpendicular to b. The numbers
u·dPᵢ have both signs since C is invertible and a is positive.
Thus the maximum on each generator is strictly positive, using a
positive projective summand. It also strictly exceeds the weight of
the whole generator, by omitting a negative projective summand.
This proves the interior assertion and shows that every pair in a
supporting face consists of nonzero proper maximizing submodules.

## Choosing a chain continuously

For every x on the boundary of K take a convex combination projecting
to x. Over all such combinations maximize the average of

    (|dW| + ε |dU|)² + η(dW,dU).

Here η is sufficiently small and generic on the finite list of pairs
of composition columns. The coefficients are continuous functions of
x. Indeed on each minimally affine-dependent set of projected columns
avoid the single hyperplane of costs that annihilate its dependence.
An optimum then has affinely independent support. Two optima would
also give their union as the support of an optimum, proving uniqueness.
By linear programming duality each optimal support has an affine
majorant of the costs agreeing there. Hence the coefficients are
affine on its convex hull, and these formulas agree on overlaps.
This gives continuity on the finite closed cover. Each support lies
in a proper supporting face, so it has at most n−1 pairs.

Order the active pairs by their weighted lengths Lᵢ = |dWᵢ| + ε |dUᵢ|
in increasing order. Suppose a summand of the source in (1) has a
map to a quotient summand on the right with nonzero image B. Let
α and β be the weights of these two components, either 1 or ε.
In the earlier pair replace the source by the kernel, and in the
later pair enlarge the relevant submodule by the preimage of B.
Apply the first replacement to coefficient βδ and the second to
coefficient αδ for sufficiently small δ > 0. Even at the same pair
one can take two portions of its coefficient. The weighted average
column is unchanged. Before perturbation the gain is

    αβδ |dB| (2(Lⱼ−Lᵢ) + (α+β)|dB|).

The finitely many numerical possibilities permit η so small that
every such gain remains positive. This proves (1) for any choices of
representatives. Applying the argument to two representatives of
one pair, with the identity map of an ambient module followed by
the quotient, proves uniqueness by composition length. Applying
(1) in the same way between successive pairs gives the chain, with
strict inclusion on their sums since the pairs are distinct.

## Degree on the boundary

Let D_ε(x) be the average of dW + ε dU and Q(x) the average of q(U)
in this continuous choice. Thus π_b D_ε(x) = x. Fix any supporting
weight u perpendicular to b at x. Each simple quotient of an active
U has nonnegative weight, by maximality applied to its kernel. So
u·Q(x) ≥ 0, and Q(x) is nonzero and misses all strictly negative
coordinates of u. Such coordinates exist because b is positive.

As maps from the boundary of K to H avoiding the origin, x and
π_b Q(x) are homotopic by the straight segment, since u·x > 0 and
π_b Q(x) is nonzero. Moreover π_b Q(x) is homotopic to π_a Q(x)
by varying the strictly positive projection direction along the
segment from b to a. The missing coordinate keeps this homotopy
away from zero.

The invertible map L = π_b C restricted to H has determinant sign
equal to that of C. Use the same basis of H in source and target,
completed respectively by a and b, and note Ca = b. Both completions
give the same orientation. Also L π_a Q = π_b C Q. Thus x and
π_b C Q(x) have opposite degrees after radial normalization, using
the boundary of K as a sphere about the origin. For n = 2 the
same argument uses reduced degree on the two-point sphere. The case
n = 1 cannot arise. The straight segment between the maps therefore
hits zero, giving

    D_ε(x) + s C Q(x) = r b                                      (3)

for s > 0 and r > 0. The latter sign follows from nonnegativity
and the nonzero columns.

## Removing the auxiliary weight

Take ε tending to zero. There are only finitely many pairs that can
be active, by uniqueness for their composition columns. Pass to a
subsequence with fixed ordered support and convergent coefficients,
and take convergent unit supporting weights u. All selected submodules
are still maximizers in the limit. The limit of π_b D_ε is nonzero
by the strictly positive maximum on V at the limiting weight. The
limit of Q is nonzero, and misses a negative coordinate of the limiting
weight. Hence π_b C Q has nonzero limit because C⁻¹b = a is strictly
positive. In (3) the ratio s of the two projected norms thus has a
strictly positive finite limit. Discarding zero coefficients gives
(1) and (2). Pairing (2) with u gives the strict inequality on CQ.
A shared top and socle label would give a nonzero map in (1), proving
the description of the maximum after applying C⁻¹ to (2).

## Where finite global dimension enters

Suppose V = Z, q(U) = tU, and A has finite global dimension. For
each label j missing from Q we have

    Σᵢ xᵢ Σₖ (−1)ᵏ [top ΩᵏWᵢ : Sⱼ] = r aⱼ > 0.

The degree-zero term vanishes. Thus some positive even syzygy of
some Wᵢ has Sⱼ in its top. This follows by taking the Euler sum of
the minimal resolutions. The chain condition gives no identification
of that syzygy with another member of the chain, so this does not
yet contradict termination.

## Canonical implications

This gives a simultaneous test on any two generators at a negative
Cartan sign. It also supplies a projection argument for retaining
the nesting and the common supporting weight while choosing the
generators independently.
