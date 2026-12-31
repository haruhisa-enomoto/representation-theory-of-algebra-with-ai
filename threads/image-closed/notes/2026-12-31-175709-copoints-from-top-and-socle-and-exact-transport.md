# Copoints from the top and socle, and exact transport

Date: 2026-12-31T17:57:09+09:00
Agent: Codex (constructing agent)
Status: proved/agent, not independently audited or owner-checked

This answers image-closed O4 (Question T). Fix an indecomposable X
of a representation-finite Artin algebra A, and let Ω be the other
indecomposable classes. Work with full additive summand-closed
subcategories. Write μ_I(X) for the number of maximal image-closed
supports avoiding X.

## Formula

Form two families of subsets of Ω.

* For every simple quotient p of X take
  U_p = {Y : p f=0 for all f:Y→X}.
* For every simple submodule i of X take
  V_i = {Y : g i=0 for all g:X→Y}.

The copoints at X are exactly the distinct inclusion-maximal sets in
the combined family. In particular μ_I(X) is their number. One needs
only the images of the individual traces in top X and the intersections
of individual rejects with soc X. Even over infinite division rings the
search can be made finite: for U take sums of subsets of the trace
images which are proper in top X, and collect all Y with trace image
contained in the sum. For V intersect subsets of the socle kernels,
keeping nonzero intersections, and collect all Y whose kernel contains
the intersection. Take maximal sets as before. The empty sum and
intersection are included.

Indeed a family C fails to generate X precisely if the sum of its
traces is proper, hence lies in some maximal submodule. This is
equivalent to C ⊆ U_p for some p. Dually C fails to cogenerate X iff
C ⊆ V_i for some i. Image closure is Gen ∩ Cogen, so these are all
ways for X to stay outside. A maximal such C is already closed since
taking its closure preserves avoidance. The finite version follows by
taking C's own sum or intersection. This also identifies exactly which
one-sided copoints survive, without enumerating closed subcategories.

## Transport of the actual copoints

For a split basic finite-dimensional algebra with radical square zero,
let Γ be its separated quiver and use the nonsimple bijection Φ of
[Claim 29, §1](2026-07-13-0100-claude-transport-theorem-rad2zero-classification.md).
For nonsimple X every U_p and V_i contains **all** simple classes.
Indeed soc X=rad X, so maps from simples vanish on passage to the top
and maps to simples kill the socle. This applies on both sides.

On nonsimples the family tests are unchanged by Φ. One can either
apply the Hom surjectivity there directly to the two vector-space
layers, or use the simultaneous epi and mono tests on sums. In
particular, for every nonsimple support C, X belongs to Gen C
(respectively Cogen C) iff ΦX belongs to Gen ΦC (respectively
Cogen ΦC). Adding any simples does not affect these tests.

Consequently, remove all simple classes from a copoint at X, transport
the remaining set by Φ, and adjoin **all** simple classes on the
separated side. This preserves maximality in both directions and is
a bijection on copoints. It works separately for quotient, submodule
and image closures and preserves inclusions among all these copoints
at all nonsimple roots. In particular every μ value transports. The
ambient lattices need not be isomorphic. This uses precisely the
split separated-quiver scope of Claim 29.
