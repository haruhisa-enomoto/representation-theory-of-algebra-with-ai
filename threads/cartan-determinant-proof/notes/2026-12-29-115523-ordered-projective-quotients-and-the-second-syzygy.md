# Ordered projective quotients and the second syzygy

Date: 2026-12-29T11:55:23+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be an Artin algebra. Use finite left modules, their composition
columns dM, the indecomposable projectives P_i with tops S_i and
the matrix C with columns dP_i. Write tM for the composition column
of the top and ΩM for the kernel of a projective cover. Fix any
order of the n labels. Neither the statement below nor its proof
requires a splitting field.

## A necessary condition

Suppose det C < 0. There are modules T_r, positive real numbers x_r
and a real number c > 1 with the following properties. Each T_r is a
nonzero quotient of some P_i. Write i(r) for this label and
U_r = ΩT_r. Set

    f = Σ x_r dT_r,     p = Σ x_r tT_r,     q = Σ x_r tU_r.

Then

    Σ x_r dΩ²T_r = c f,                |f| = 1,                       (1)
    supp p ∩ supp q = ∅,              p,q ≠ 0,                       (2)
    Hom_A(U_r,T_l) = 0                for r ≤ l.                     (3)

Here |f| is the sum of the entries. The list is ordered by the
prescribed label order, then by strictly decreasing module length
at each label. The pairs (dT_r,tT_r) are linearly independent.
In particular the list has at most n + |supp p| elements, hence
at most 2n−1. Each U_r is the unique submodule of P_{i(r)} giving
its quotient composition column. Condition (3) also gives
Ext¹_A(T_r,T_l)=0 for r ≤ l.

In projective coordinates one has

    C⁻¹ f = (q−p)/(c−1).

Thus taking the positive and negative parts recovers both lists of
top multiplicities up to a common factor. When A has finite global
dimension, the left side of (1) has a realization by modules of
strictly smaller projective dimension than the largest one on the
right. The equality only involves composition counts. Iterating it
as an isomorphism of modules would be unjustified.

## Continuous choices of quotients

For each i take one quotient of P_i for every possible nonzero
composition column v. Use the finite list of columns z=(v,e_i) so
obtained. Allow nonnegative real combinations and denote their two
components by (f,p). Restrict to f in the simplex Δ of nonnegative
columns of sum one. There is always a choice, using the simples, and
all coefficient vectors lie in a compact set since |v| ≥ 1. We have
0 ≤ p ≤ f and |p| ≥ 1/max_i |dP_i|.

Choose coefficients continuously in the feasible (f,p), as follows.
Maximize a linear function of the coefficients, with value on a
single column (v,e_i) given by

    R_i |v| + |v|² + ε_{i,v}.

The R_i decrease in label order with consecutive gaps greater than
4 max_i |dP_i|. Choose generic perturbations of absolute value less
than 1/10. More precisely, for each minimally dependent subset of
the finite column list exclude the hyperplane of costs annihilating
its dependence. Every maximizing support is then independent, since
one could otherwise vary coefficients in both directions. Two optima
would give their union as the support of a third by averaging, so the
optimum is unique.

For continuity, by finite linear programming duality the columns
in an optimal support lie on a common linear functional majorizing
the costs. Thus on the whole cone on that support the linear
coefficient formula is optimal. These finitely many closed cones
cover the feasible set and the formulas agree on intersections.
For the chosen representatives let q and N be the corresponding
weighted sums of tΩT and dΩ²T. They are continuous and

    C(p−q) = f−N.                                                  (4)

## A minimization that separates the tops

Let h be any continuous map from Δ to real n-space with

    Σ h_i(f) > 0,       h_i(f) ≤ 0 whenever f_i = 0.

For s ≥ 0 and f in Δ minimize, over the feasible p,

    ‖p + s C⁻¹ h(f)‖².

This gives a unique continuous p=p_s(f) by strict convexity and
compactness. For the continuity assertion, any feasible combination
at f can be approximated at f' tending to f. Multiply its coefficients
by min(1,min_{i:f_i>0} f'_i/f_i) and fill the remaining vector by
simples. Thus limits of minimizers are minimizers. Use the continuous
choice above for the remaining data.

At a minimizer put w=p+s C⁻¹ h(f). Linearization shows that the same
p minimizes w·p' at fixed f. The dual problem gives a column u with

    u·dT ≤ w_i  for every nonzero quotient T of P_i,
    u·f = w·p.                                                       (5)

In particular u_i ≤ w_i, by testing S_i. Every quotient used with
positive coefficient gives equality in (5). If j occurs on top of
its kernel U, take U' ⊂ U with U/U' ≅ S_j. The larger quotient P_i/U'
gives u_j ≤ 0. Consequently

    u_j ≤ 0 whenever q_j > 0.                                        (6)

Two facts follow. At s=0 one cannot have q ≥ p, since that would
give u ≤ 0 and u·f = ‖p‖² > 0. At any s where w=q, one has u ≤ 0
by (5)–(6), hence 0 ≥ u·f = q·p ≥ 0. This proves disjointness at
such a point.

## Comparing degrees

Extend maps on Δ by positive homogeneity to the closed positive
orthant. We show that for some s>0 and f in Δ one has

    C(p_s−q_s) + s h(f) = 0.                                         (7)

At s=0 the straight homotopy from f to p₀−q₀ avoids zero on Δ by
the first fact above. Every component at a missing coordinate of f
is nonpositive. Thus the degree of p₀−q₀ on the open simplex
cone segment {f_i>0, Σ f_i<1} at a sufficiently small strictly
positive target is one. Indeed the side faces miss the target and
compactness on the outer face Δ bounds the norms away from zero.

Suppose (7) never holds. By (4) the maps on its left have nonpositive
components at missing coordinates. For s sufficiently large their
coordinate sums are strictly positive, uniformly on Δ, since N
is bounded. At that s join the map to the identity by the straight
homotopy. The same degree argument on this compact parameter
interval gives degree one for C(p₀−q₀) at every sufficiently small
strictly positive target. But we may take the target Cb with b
sufficiently small and strictly positive, since C has positive
diagonal. Postcomposition by C multiplies the degree at b by
sign det C = −1. This contradiction proves (7).

At (7) we have w=q, so (2) holds, with q nonzero by the positive
sum of h and (7). Equation (4) gives N=f+s h(f). In particular
h(f)=f gives (1) with c=1+s.

## Ordering the maps

At (7) order the active quotients first by their labels, then by
decreasing length. Suppose a nonzero map U_r → T_l exists in
the indicated direction, with image W. This image lies in the
radical of T_l by (2), since otherwise it would map onto the
simple top. Replace U_r by the kernel of this map and U_l by
the preimage of W in P_{i(l)}. Both quotients remain nonzero.
This transfers dW from the second quotient column to the first,
preserving (f,p) when applied to equal small amounts of the two
coefficients. For r=l use two portions of the same coefficient.

The linear part of the objective increases by
(R_{i(r)}−R_{i(l)}) |dW|. The change in the square terms is

    2 |dW| (|dT_r|−|dT_l|+|dW|).

For distinct labels the first change dominates any possible loss.
At the same label the second change is at least two. The small
perturbations preserve the strict gain, contradicting optimality.
This proves (3), including in either direction for tied lengths.
Two kernels at a tied label and length must therefore be equal,
by composing each inclusion with the other quotient map. The same
argument works with any alternative kernel giving the same column,
since costs and (f,p) depend only on the columns. Use the original
kernel as source and the alternative as target, splitting the coefficient.
Inclusion in one direction suffices by equality of lengths.
This proves the uniqueness and strict length assertions.

## Variants

* One may take h(f)=f−b for any fixed strictly positive b of sum
  less than one. This gives N=(1+s)f−s b and forces f to have full
  support. The equality N=c f is a separate choice.
* In the argument one may replace q on an individual quotient by
  any nonnegative column supported on tU with Cq ≥ dU. In (4)
  replace the second syzygy column by Cq−dU. The support condition
  preserves (6) and (2) still implies that the actual kernel tops
  avoid the chosen labels if the replacement is positive on all of
  their support.

## Canonical implications

This gives an ordered family of projective quotients required by a
negative Cartan sign, over arbitrary Artin bases. It leaves open
whether finite global dimension rules out the simultaneous conditions.
