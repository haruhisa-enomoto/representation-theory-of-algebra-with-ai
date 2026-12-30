# The shortest brick crossing a torsion pair and a converse splitting test

Date: 2026-12-22T15:19:18+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be any finite-dimensional algebra over any field. Let
J=[a,b] and I=[u,s] be two intervals of tors A with a common
point. Write H=b∩a^⊥, and say a brick of H is mixed at I if
it belongs neither to s nor to u^⊥. Thus for I a point it
has a nonzero proper torsion radical.

## The extension test

The following conditions are equivalent.

1. No brick of H is mixed at I.
2. Ext¹_A(N,P)=0 for each Hom-orthogonal pair of bricks of
   H with P∈s∖u^⊥ and N∈u^⊥∖s.
3. For all x≤y in J one has

       (x∨u)∩y ⊆ x∨(s∩y).

4. The map x↦(x∩s,x∨u) from J to the product of two copies
   of tors A reflects order.

If there is a mixed brick, **every** shortest one fits in
a nonsplit exact sequence

    0 → P → B → N → 0                                             (1)

as in 2. In fact for **each** mixed B there are such
P,N occurring as sections of B with

    Hom(P,B) ≠ 0,    Hom(B,N) ≠ 0,    Ext¹(N,P) ≠ 0,
    ℓ(P)+ℓ(N) ≤ ℓ(B).

Here ℓ is composition length. We make no claim that (1)
works for every B. The equivalence 1 ⇔ 2 for the whole
lattice J and a single torsion pair I supplies the converse
of [Asai–Iyama–Mousavand–Paquette, Lemma 3.8, source lines
728–741](https://arxiv.org/abs/2506.13602v2). In this case
3 is left modularity as in their Theorem 1.1.

## Proof of the extension test

A nonsplit extension as in (1) is a brick by the usual
two-simple argument of that lemma. Each endomorphism
preserves P, and its maps on P,N are both invertible or
both zero by nonsplitting. In the second case the map
vanishes by Hom(N,P)=0. This brick belongs to H by
extension closure, and is mixed by the inclusion and
projection. This proves 1 ⇒ 2.

Given a mixed B narrow J to [a′,b′] by putting

    b′ = a∨u∨tors B,           a′ = s∩b′∩{}^⊥B.

Indeed a⊆s and u⊆b. The new interval still contains
t=a′∨u in I, and B belongs to H′=b′∩(a′)^⊥. At t this
brick has nonzero proper torsion part. By the
[common-label test](2026-12-22-050023-two-valued-lattice-maps-and-bricks-on-every-maximal-chain.md)
and the [pair filtration theorem](2026-12-22-050922-pair-filtrations-and-forcing-in-every-torsion-interval.md#consequences-for-building-bricks),
B has a filtration by two smaller Hom-orthogonal bricks
of H′, both used. If one is mixed, repeat on that brick
inside the new interval. The process ends since lengths
decrease. All subsequent factors are sections of B and
belong to H′.

Denote the last mixed brick by C. Its two factors cannot
both lie in s or both in u^⊥ by extension closure. Thus
they have the two indicated types P and N. There are
nonzero maps P→C and C→N. In fact apply the narrowing
formulas for C. Vanishing of the first Hom would put P
in the lower endpoint and its right perpendicular, while
vanishing of the second would put N in the upper endpoint
and its right perpendicular, since it receives no maps
from u or from the previous lower endpoint. The same
argument with the **first** narrowing gives the asserted
two maps involving B.

In the wide length category Filt(P,N), the first map to
C is monic and the second is epic. If Ext¹(N,P)=0, one
can interchange adjacent factors P below N and get an
N-subobject of C. Together with the N-quotient this
contradicts the brick condition. Thus Ext¹(N,P)≠0. The
length bound follows since both factors are used. For
a shortest B one has C=B and equality in the bound
by the existence of a mixed brick from any nonsplit
extension. This gives (1) with the asserted orientation.

## Lattice forms

If 3 fails, take the nonzero quotient by the right-hand
torsion radical of a member of the left side outside the
right side. In the intersection of the left side with
the right perpendicular of the right side there is a
brick, by taking a nonzero object of minimal length
(the intersection is image closed). It belongs to H.
It cannot be in s or in u^⊥, by the two sides of the
inequality. For 4, given x⊈y in J take in the same way
a brick in x∩y^⊥. If comparison holds in both coordinates,
membership in s or in u^⊥ is again impossible.

Conversely for a mixed B take

    x=b∩{}^⊥B,                   y=x∨tors B.

They lie in J with x<y. Every nonzero map from y to B
is epic by filtering by x and quotients of B, so
x∩s=y∩s since B∉s. Moreover B/τ_u B is a proper quotient
and has no maps to B by the brick property. It belongs to
x, so B∈x∨u and x∨u=y∨u. These two equalities contradict
both 3 and 4.
