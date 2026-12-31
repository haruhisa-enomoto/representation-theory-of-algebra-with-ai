# Serre complements and all lattice congruences of wide subcategories

Date: 2026-12-31T21:30:49+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

For [ENO-035](../QUESTIONS.md#eno-035) let A be any essentially small
abelian length category. Write L = wide A for the complete lattice
of its full replete additive subcategories closed under kernels,
cokernels and extensions. The results include all Artin algebras,
with no finiteness assumption on their torsion lattices.

1. Every interval [0,V] is complemented. Given W ≤ V, a complement
   can always be chosen Serre inside V.
2. For V with n ≥ 2 internal simple types, the order complex of
   (0,V) admits a retraction onto the subdivided boundary of the
   (n−1)-simplex on these types.
3. Every complete lattice congruence on L is the kernel of a
   projection forgetting a set of components of the undirected
   Ext¹ graph of the simple types of A. The choice is unique.
   When A has finitely many simple types this holds for **every**
   lattice congruence, including those assumed compatible only
   with binary joins and meets.

In particular the lattice congruences of wide subcategories of
finite modules over an Artin algebra form a Boolean lattice on
its blocks. A connected algebra has a simple wide lattice in the
sense of congruences. The block conclusion strengthens the direct
indecomposability in [Claim 43](2026-12-23-120723-finite-length-torsion-classes-over-arbitrary-rings.md#intrinsic-factors).

## Serre subcategories omitting one simple

For a set J of simple types write A_J for the Serre category on
those types, and supp X for the set of composition factors up to
isomorphism. For a simple type i outside J, A_J is a coatom in
the wide lattice of A_{J∪{i}}.

Indeed suppose a wide category between the two contains an object
outside A_J, and take one X of least length. No simple subobject
or simple quotient of X can have type in J. Otherwise passing to
its cokernel or kernel yields a shorter example. Thus X has both
a subobject and a quotient of type i. The corresponding endomorphism
of X has image of type i, which the wide category therefore contains.
All simple types in J ∪ {i} are now present, proving equality.

## Complements in every principal interval

A wide category V is itself abelian of finite object lengths, and
wide subcategories of V are exactly the elements of [0,V]. Work
inside V, taking its own simple types and supports.

Choose a maximal subset J of those types containing the support
of no W-simple. This is possible since supports are finite and
unions of chains preserve the condition. An object of W has a
filtration by W-simples, so the condition is equivalent to
W ∩ V_J = 0. For any i outside J, maximality gives a W-simple
supported on J ∪ {i} with i occurring. By the coatom observation,
V_J together with this one object generates V_{J∪{i}} as a wide
category. Hence W ∨ V_J contains every V-simple, so equals V.
This gives the complement and describes all maximal Serre
subcategories disjoint from W. When V has finitely many simple
types, a greedy scan adding a type whenever the condition persists
suffices.

The assertion concerns intervals with bottom zero. In particular
it requires no finiteness, approximation or simple-minded completion
hypothesis on W or V.

## Retraction onto the proper part of the Serre sublattice

For W ≤ V let q(W) be the set of V-simple types that occur as
simple quotients in V of objects of W. This is inclusion preserving,
and q(V_J) = J. For W nonzero the set is nonempty. For W proper
it is proper. Indeed if every V-simple occurred, take a simple
object B of W and a V-simple subobject S of B. By assumption some
object in W surjects onto S. The composite to B has image S, so S
belongs to W by wideness. Thus B = S. Every W-simple is then
V-simple, and q(W) contains exactly these types by filtrations.
This forces W = V.

Consequently W ↦ V_{q(W)} is a retraction of the open interval
onto the proper part of the Boolean lattice on V-simple types.
One can equally use simple subobjects by duality. With n ≥ 2
types the induced simplicial retraction exhibits a direct
summand ℤ in reduced integral homology in degree n−2. This
works even if W inside the interval can have infinitely many
simple types. For the stronger wedge description when the algebra
is E-finite see
[brick-semibrick-bicompact:140](../../brick-semibrick-bicompact/CLAIMS.md#140-cl-shellability-and-the-spheres-indexed-by-sincere-semibricks).

## Congruences

Use the atoms a_B = Filt{B} of L indexed by bricks B, and the
description of W as the join of the atoms for its internal simples
from [Claim 41](2026-12-23-120251-neighborhoods-of-bricks-and-inclusion-of-wide-and-ie-classes.md#the-length-filtration-of-the-wide-lattice).
Here a brick is a nonzero object with division endomorphism ring,
and Filt denotes finite filtrations. Each a_B has just B as simple
type, and different bricks give distinct atoms.

Let ≡ be a congruence. If W ≡ W' and B is a brick in W outside W',
meeting with a_B gives a_B ≡ 0. For any simple type i occurring
in B let H_i be the Serre subcategory on all types except i.
Then a_B ∨ H_i = A by the coatom result, hence H_i ≡ A. Meeting
with a_i gives a_i ≡ 0.

If simple types i and j are adjacent, take a nonsplit extension
E of one by the other. Its unique nonzero proper subobject is
the given simple subobject, so E is a brick. Any two of the
three atoms a_i, a_j, a_E generate A_{ {i,j} }. For the pairs
involving E use kernel or cokernel to recover the missing simple.
Thus a_i ≡ 0 forces a_j ≡ 0. Indeed joining with a_E and then
meeting with a_j gives this implication. It follows that the
simple types whose atoms collapse to zero form a union K of
components.

Write K' for the complementary union. By the
[component decomposition](2026-12-23-120723-finite-length-torsion-classes-over-arbitrary-rings.md#intrinsic-factors),
every object decomposes into its two components and

    L ≅ wide(A_K) × wide(A_{K'}).

If the congruence is complete, joining the collapsed simple atoms
gives A_K ≡ 0. For finitely many simple types this already uses
only finite joins. Hence each W is congruent to its component
W ∩ A_{K'}. Conversely two different such components differ on a
brick because they are generated by their internal simples. If
they were congruent, the first step would collapse an atom of a
simple type in K', a contradiction. This proves the classification.
Every such projection does give a complete congruence by the product
description. Distinct K give distinct congruences, and inclusion
of K is exactly inclusion of congruences.

The finite simple count matters for the version using ordinary
congruences. For finite-dimensional representations of a discrete
infinite set of vertices, with finite total dimension, the lattice
is a power set. Equality modulo a finite symmetric difference is a
proper ordinary congruence collapsing every atom.

## Canonical implications

This supplies three order properties for ENO-035 throughout the
τ-tilting infinite range. It applies as well to the internal
lattice below any wide subcategory, using its own simple types
and Ext¹ components.
