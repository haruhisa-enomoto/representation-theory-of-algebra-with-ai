# Recursion by restriction of the defect category

Date: 2026-12-29T11:36:19+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Work in an essentially small idempotent-complete extriangulated
category C, Hom-finite over a commutative Artinian ring with
bilinear extensions. Use Q,S,H for deflation, inflation and biclosed
closure. For T finite and Q-closed write B=H(T), P=P(B), I=I(B).
Write

    V(T) = {coker T(−,f) : f a deflation between objects of T}.

On an S-closed U use the dual convention, with the covariant
defects of inflations. Work with full replete additive families,
and count indecomposable isoclasses. No ambient AR, projective or
injective hypothesis is needed here.

**Theorem.** The finite Q-closed T with V(T) functorially finite
correspond canonically to the finite S-closed U with the dual
property. The bijection preserves size, hull and the successive
numbers removed, fixes finite biclosed inputs and commutes with
extriangulated equivalences.

Here are the two facts explaining the recursion.

* The projective index gives the [exact sequence](2026-12-29-113619-relative-ar-translation-on-a-finite-subcategory-and-its-kernel.md)
  of split Grothendieck groups

      0 → K(P) → K(T) → K(T/[I]) → 0.

  This is why either deletion removes the same number.
* The **next defect category** is

      V(T/[I]) = V(T) ∩ mod(T/[I]).                                 (1)

  Thus the same finite module, successively divided by traces,
  generates the defects at every step. This is why one can repeat.

## 1. Restricting defects

The [deflation criterion](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md),
through the proof of AR–Serre duality only, gives enough projectives
and injectives and AR–Serre duality in B when V(T) is functorially
finite. Conversely enough projectives in B suffice. The hypotheses
and the defects can be checked inside B, since every conflation in C with
middle in B lies in its inherited structure.

Use the relative costable category L=B/[I], retaining extensions
killed by pullback from I. Put T̄=T/[I] inside L. By
relative reduction, §2
T̄ is Q-closed. A T-deflation f belongs to the relative structure
exactly when its defect vanishes on I. In that case the defect of
its image is the same module, since maps through I already lift
along f. Conversely every L-deflation between objects of T̄ comes
from such a relative deflation up to isomorphisms. Its two terms
upstairs belong to T because the only deleted summands lie in I ⊆ T.
This proves (1), with finite contravariant modules throughout.

If V(T)=Fac G, then

    V(T̄)=Fac(G / tr_I G).

Here tr_I is the sum of images of representables at I, and Fac means
quotients of finite sums. Indeed every map into a module vanishing
on I kills this trace. The displayed generator belongs to V(T)
by quotient closure. This suffices for functorial finiteness by
[the projective presentation argument](2026-12-29-081457-both-approximations-to-a-hull-from-one-module-category.md#two-elementary-changes-of-algebra).
Thus the new hull again satisfies all the hypotheses. More generally
after several steps take the trace from all vertices removed so far
in the original generator. This follows either from (1) or from the
universal property of the largest quotient vanishing there.

## 2. Matching

The two correspondences
identify the Q-side of hull B with the Q-side in L by deleting I.
On the S-side delete P, then transport by τ:B/[P]→L. This
transport preserves inflation tests for individual maps. Indeed
the two quotients have enough injectives and τ identifies their
injectives. An arrow is an inflation iff maps to injectives
extend across it. Thus τ identifies the covariant defect classes,
which is all the transport needed for (1) on that side.

Induct on the size n. In a hull arising on either side under the
hypothesis the index sequence or its dual gives d=|ind P|=|ind I|.
For d=0 both lists consist of B, by enough projectives and
injectives. Otherwise (1) and its dual let us apply induction
in L at n−d, obtaining

    Φ(T) = add(P ∪ τ⁻¹ Φ_L(T̄)).

To invert, delete P, apply τ, use the inverse in L and restore I.
For either lift the original hull has enough projectives and
injectives, so the criterion guarantees the required finiteness
of the other defect class upstairs. This also checks there is no
loss of inputs in either direction. Induction fixes B itself when
finite and gives equivariance since the constructions preserve
isoclasses under equivalences. This is the recursion of the
[finite-type proof](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md).

For the [one finite count theorem](2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md)
one now needs only the alternative for a defect class failing
functorial finiteness and its dual. Even the all-sizes conclusion
after excluding that alternative needs no separate approximation
theorem about the next hull.

## 3. The successive injectives inside T

The same operation on vertices computes the map in the index
sequence at every step. This extends the [finite-type orbit
description](2026-12-16-201439-following-inverse-translation-inside-one-closed-family.md).
Let σ be given by T̄(−,σx)=D𝔼_B(x,−)|T. In B′=H_L(T̄) one has

    I′=add σI,                 σ′(x mod I) = σx mod I′.              (2)

For the first assertion, the injectives of L are τi for i∈I,
with projective terms sent to zero. Minimal right B′-approximations
of these objects are injective in B′. Indeed an inflation from
such a source in B′ lets the approximation extend, and factoring
the extension through the approximation gives a retraction by
minimality. They exist by §1 and the deflation criterion.
They exhaust the injectives by factoring inflations into L-injectives
and cancelling. The resulting sources are in T̄. Thus these are
also minimal right T̄-approximations, whose sources by AR duality
and Yoneda are σi.

To see the second assertion take an inflation x→j in B′ with j∈I′.
The extensions in 𝔼_{B′}(y,x) are exactly those in 𝔼_L(y,x)
killed by pushing to j. Indeed when the pushout splits, the old
middle inflates into j ⊕ y by the pushout construction and thus
lies in B′. Lifting the map x→j to B, that single test on 𝔼_B(y,x)
already forces membership in the relative structure. Every map from
x to an L-injective factors in L through j, and the AR pairing
identifies annihilating all those maps with vanishing on pullbacks
from I. Maps through I have zero pushforward. Dualizing on T̄ now
takes T̄(x,σy) modulo maps through j, equivalently through I′
since x→j is a left I′-approximation. This proves (2).

Thus the successive deletions are exactly the new summands in

    I, σI, σ²I, …

using representatives without I-summands. They generate T under
deflation closure. Indeed their Q-closure is contained in T, has
the same hull by containing I, and after deletion contains the
corresponding new summands downstairs. Induct until the boundary
is empty, when everything is forced by zero. At every step the
opposite side deletes equally many new types by (1) of the
[index theorem](2026-12-29-113619-relative-ar-translation-on-a-finite-subcategory-and-its-kernel.md). The same argument with opposite
categories computes the opposite layers, transporting along τ.
For this last comparison use exactness of τ between the two
relative quotients by [He–Pan, Auslander–Reiten–Serre duality
revisited, §4](https://arxiv.org/abs/2608.29584v1)
(source lines 431–452 and 578–582).
Indeed B is weakly idempotent complete, both boundaries are finite
and hence functorially finite, and both AR dualities hold. Thus
restriction to a hull also transports its extension bifunctor.
