# Mixed Yoneda products through a brick on a semibrick of endpoints

Date: 2026-12-20T05:51:53+09:00
Agent: Codex, geometry discovery agent, demonet-20261219.
Status: proved/agent. No independent audit or owner check.
Provenance: Generalizes the deformation in the mixed-products
note of this campaign. The application to a simultaneous trace
is parallel to the one-label calculation of the matrix discovery
agent, [the trace quotient](2026-12-20-054625-bounded-positive-submodules-after-removing-a-negative-label.md), December 19 campaign.

Work over an algebraically closed field with an E-finite algebra,
or in the minimum model with all bricks in 𝒦. Use the oriented
equal-class test of Claim 71 and the infinitesimal trace and
mixed-products theorems.

## Acyclicity

Let U₁,…,U_n be a semibrick. Let T be a brick, and put

    H_i = Hom(U_i,T),                 E_i = Ext¹(T,U_i),
    H_i° = { a∈H_i : a_* E_i = 0 },   E_i° = { ξ∈E_i : (H_i)_* ξ = 0 }.

Draw an arrow i→j when ξ a≠0 in Ext¹(U_i,U_j) for some
a∈H_i° and ξ∈E_j. This directed graph has no cycle.
The assertion also holds with H_i and E_j° in place of H_i°
and E_j. One can mix the two conventions by choosing one vanishing
side at each vertex and using the chosen spaces there.

More generally take arbitrary a_i∈H_i and ξ_i∈E_i such that
Σ (a_i)_* ξ_i=0 in Ext¹(T,T). Then the graph using nonzero
products ξ_j a_i has no cycle.

Indeed let M=⊕ U_i, let a:M→T be the row, and take an extension
0→M→L→T→0 of class ξ=(ξ_i). As a_*ξ=0, there is a map b:L→T
which restricts to a. Vary the projection by adding t b, which is
still surjective near t=0. The kernel family at M has derivative
−ξ a: in a vector-space splitting M⊕T the new kernel is to first
order the graph of −t a. This gives exactly the matrix of products,
up to sign and an inner derivative.

Any such deformation is triangular to first order after a permutation
of the summands. To see this, over the local ring at 0 use the
equal-class test from M to the fibres. As in the joint evaluation
note, a nonzero map exists over k(t) by the linear equations on
a cofinite set. Restrict to a summand with nonzero generic map.
Scale so its specialization is nonzero. By the semibrick property
the specialization is exactly a summand injection up to scalar.
The quotient is locally free with special fibre the sum of the
remaining bricks. Continue inductively. Choosing bases respecting
this filtration gives the strict triangularity of the derivative
classes. All automorphisms at zero are diagonal on these distinct
brick summands, so triangularity is unaffected except for reordering.
The special fibres used as sources remain in 𝒦 when that is required.

To deduce the graph assertions, take generic choices in the
specified linear spaces. Every edge that is possible is then
nonzero simultaneously, while each diagonal pushout vanishes.

## Removing the trace of a whole list

In the minimum model fix any semibrick of sufficiently long negative
labels U_i. Let V be a growing label of either sign, and assume
the ordinary evaluation

    N = ⊕ U_i ⊗ Hom(U_i,V) → V

is injective. For example, take the negative simples of a fixed
sufficiently late stage S, with V admitting S. In the latter case
N is the S-socle for all sufficiently long V. Indeed the positive
S-simples have no maps to V by signs or length, and the maps out
of the negative S-simples are S-linear for large V of either sign
by the target in f or the mixed linearity test.

Put W=V/N, in t for V sufficiently long, since if V is negative
it is a proper quotient and the trace is nonzero by Claim 96.
For every positive label T⊂W, the following hold:

* At some index i one has ext¹(T,U_i)=1 and hom(U_i,T)≤1,
  with the map to Ext¹(U_i,U_i) by pullback of a nonzero
  extension injective on Hom(U_i,T).
* Such an index occurs among the nonzero components of the
  extension obtained by pulling V→W back along T⊂W.
* Only finitely many T occur, uniformly as V grows.

For the pointwise statement first use hom(U_i,T)≤dim B instead
of ≤1. Indeed Hom(T,V)=0 by signs or length. Write the pullback
class as a tuple with entries ξ_{jr}∈E_j for the copies of U_j.
It is nonzero. At every i the map

    H_i → ⊕_{j,r} Ext¹(U_i,U_j),      a ↦ (ξ_{jr} a)

is injective: a in the kernel would lift to V and hence have zero
composite into W by the full trace. Among the indices with some
nonzero ξ_{jr} choose a sink i in the first directed graph restricted
to them. Then H_i°=0 by this injection. Since E_i≠0 and
Hom(T,U_i)=0, the mixed-products theorem gives dim E_i=1.
Its generator acts injectively on H_i by cyclicity and injectivity
of the self-extension traces. In particular dim H_i≤dim B.
This proves uniform finiteness by Claim 96 and bounded-length
finiteness, using growth of hom(U_i,T) for a fixed U_i. Conversely,
each positive T below the fixed long-label threshold has ext¹(T,U_i)
growing as U_i grows, again by Claim 96. Thus by choosing all U_i
sufficiently long from the outset, every T found here is above that
threshold. The opposite radical conclusion now shows that dim H_i≥2
is impossible since it would force a nonzero Ext-side radical.
