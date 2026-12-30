# Annihilator ideals of infinite labels and corank under algebra quotients

Date: 2026-12-22T07:38:44+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional E-finite over any field k. Let
I=[u,s] be a maximal torsion interval avoiding functorially
finite classes. Put W=s∩u^⊥ and f=s^⊥, in finite modules.
Use the following lists of relative simples, including those
that are not simple in the tilted heart:

    P(u) = {0≠P∈u : all proper submodules belong to u^⊥},
    N(s) = {0≠N∈f : all proper quotients belong to s}.

For an ideal J let B=A/J and q:tors A→tors B be intersection
with mod B. This is a complete surjection: torsion radicals
restrict, and filtrations by quotients of generators restrict
since those factors are already B-modules. The generators may
be replaced by their largest B-quotients. Meets are immediate,
and any B-torsion class is recovered by generating it over A.
Finite retained bricks for q are just those annihilated by J.
Indeed the least lift of tors_B X is tors_A X for a B-brick.
Use the [lifting theorem](2026-12-22-073659-surjections-of-torsion-lattices-and-canonical-semibricks.md). Write π for the
map on wide subcategories, here W′↦W′∩mod B by the
[wide adjunction](2026-12-22-073729-wide-subcategories-and-the-kappa-order-under-lattice-surjections.md).

## Which infinite labels survive

There is a two-sided ideal

    J_I = ⋂_{P∈P(u)} ann_A P = ⋂_{N∈N(s)} ann_A N.             (1)

It is the annihilator of **each** infinite almost torsion
brick at any t∈I with finite left Hom annihilator s, and of
each nonzero member of its [category B_s(t)](2026-12-22-021523-the-largest-subcategory-with-pure-heart-subquotients.md)
with pure heart subquotients. This is the largest ideal
annihilating any one nonzero object of the common core

    D_A(I)={Y∈Mod A : Hom_A(s,Y)=0=Hom_A(Y,u^⊥)}.

For an arbitrary J, the following are equivalent.

1. I is retained, i.e. I=q⁻¹K for a maximal interval K of
   the analogous kind over B.
2. J⊆J_I.
3. Infinitely many labels in N(s) are annihilated by J.
4. Infinitely many labels in P(u) are annihilated by J.
5. D_A(I) contains a nonzero B-module.

Under these conditions K=[qu,qs],

    D_B(K) = D_A(I) ∩ Mod B,       P(qu)=P(u),    N(qs)=N(s).   (2)

In fact the ideals ann_A N for N∈N(s) and ann_A P for
P∈P(u) are eventually J_I as the dimensions tend to infinity.

## Proof of the tests

For every torsion interval [a,b], the common core over B
at [qa,qb] is the intersection with Mod B of the one over
A. A map from a finite b-module to a B-module factors through
the largest B-quotient. In the other direction the finite
image in a^⊥ is in (qa)^⊥ inside mod B, which equals
a^⊥∩mod B by the same quotient argument. Thus 1 implies
5 by [interpolation](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md).
Conversely 5 puts qI inside some K by that theorem, hence
I=q⁻¹K by maximality.

Any nonzero object of D_A(I) contains each N∈N(s) and
surjects onto each P∈P(u) by [the two-sided tests](2026-12-22-025519-two-sided-tests-and-orthogonality-in-common-cores.md).
Thus 5 implies annihilation of **all** members of both lists.
They are unbounded by interpolation. Conversely either
3 or 4 implies 1 by the common label criterion of the
lifting theorem, since the two lists belong to the common
labels of [s,1] and [0,u], respectively. This proves the
equalities of ideals and all the equivalences. It proves
(2) since subobjects and quotients of B-modules are unchanged.

For any of the asserted pure subquotient categories all
members have the same finite submodule types off zero, by
the [transport theorem](2026-12-22-020426-transport-of-infinite-bricks-across-a-maximal-wide-interval.md)
and the pure subquotient theorem. These types embed into
members of N(s), by [interpolating with bricks](2026-12-22-012045-varying-an-infinite-simple-with-its-finite-submodules-fixed.md#interpolating-with-bricks).
Every N in turn embeds, by the two-sided tests. This proves
the assertion about their annihilator ideal.

For eventual equality on N(s), fix E∈N(s). At every
sufficiently large N∈N(s) there is a nonzero map E→N
by the [profile tests for the two lists](2026-12-22-063236-relative-simples-at-both-ends-of-a-wide-coatom.md)
and the [exact zero sets of common profiles](2026-12-22-062053-orthogonal-products-and-convex-joins-of-profiles-at-infinity.md).
Indeed a contrary sequence would have a cluster profile
vanishing on E although E∉s. The map is monic by the label
test. A finite sublist of E already computes (1) by finite
dimension of A. Apply duality for the P's.

## Unbounded multiplicity measured by ordinary quotients

A W-simple X is simple in degree zero in the small tilted
heart h_s=f[1]∗s. It has **unbounded multiplicity** there
iff X occurs as a quotient of arbitrarily large N∈N(s).
Dually X[1] has unbounded multiplicity in h_u iff X embeds
in arbitrarily large P∈P(u). Here unbounded means that
some fixed small heart object has filtrations with arbitrarily
many factors isomorphic to the given simple.

For the forward implication use a [coatom separator](2026-12-22-063043-wide-intervals-and-multiplicities-of-simples-in-the-tilted-heart.md)
θ and the corresponding size on h_s with kernel W.
Write p=|θ| on each side. The objects of finite X-multiplicity
form a Serre subcategory containing W, so under the hypothesis
it equals W by maximality. Take arbitrarily large simultaneous
positive labels P of u and s with Hom(P,W)=0. They exist
by the [bounded changes and small weights](2026-12-22-063236-relative-simples-at-both-ends-of-a-wide-coatom.md),
with p(P) tending to zero. They are outside W so some
subobject T⊆P in h_s surjects onto X. It is in degree
zero, with ordinary map to P epic by relative simplicity
and kernel F∈f. Thus

    0 → F → T → P → 0     in mod A,        p(F)≤p(P).

The nonzero T→X is nonzero on F by Hom(P,X)=0.
Filter F by N(s), to find a factor N with Hom(N,X)≠0.
Its size p(N) is positive and at most p(P), so its
dimension tends to infinity by finiteness of the bounded
lists of bricks. The map N→X cannot be monic for large N.
Its image then belongs to s by relative simplicity and
to u^⊥ by subobject closure. Thus it is a nonzero
W-subobject of X, proving the epimorphism assertion.

Conversely, if X has finite multiplicity on every small
object, its multiplicity function m_X is a nonnegative
integral size there. For any size on h_s the values on
N[1] tend to zero as N∈N(s) grows. Indeed the size is
given by an ordinary weight nonnegative on s and nonpositive
on f. The [small weight proof](2026-12-22-063236-relative-simples-at-both-ends-of-a-wide-coatom.md#the-two-finite-semibricks-at-small-weights)
works for these weak signs: for any r>0 the torsion class
generated by s and the negatives of size ≤r is functorially
finite. All large negatives belong to it by monicity
against a fixed finite cogenerator of the perpendicular.
A negative in it has size ≤r by the relative simple test
there. This last step also follows directly since some
retained negative maps into it nontrivially, hence monically
with quotient in s. Thus m_X vanishes on long negatives
after shifting. For an epimorphism N→X with N large, the
kernel N′ is again a negative by the
[bounded change argument](2026-12-22-063236-relative-simples-at-both-ends-of-a-wide-coatom.md#bounded-changes-make-the-labels-simultaneous).
The sequence in h_s is

    0 → X → N′[1] → N[1] → 0.

Since N′ is also large this is impossible. Duality proves
the other assertion.

## Corank and the exact change in the two lists of simples

If I is retained then

    rank A − rank W = rank B − rank W_K.                      (3)

More precisely, every ordinary simple not annihilated by J is
a W-simple. These are **all** the W-simples removed on passage
to B. In particular reduction by a nilpotent ideal retaining
I removes none. There is an isomorphism of ordered groups

    K₀(h_{qs}(B)/W_K)  →  K₀(h_s(A)/W)                         (4)

induced by restriction of scalars, in ordinary composition
coordinates. The positive monoids used here are the actual
classes of objects.

First suppose the [least wide support](2026-12-22-025837-minimal-wide-supports-of-cores-and-restriction-to-wide-subcategories.md)
V_I is all of mod A. Each W-simple X then has unbounded
multiplicity at s. Otherwise by the [multiplicity criterion](2026-12-22-063043-wide-intervals-and-multiplicities-of-simples-in-the-tilted-heart.md#which-simples-must-be-added)
there is a wide coatom through s obtained by omitting its
isolated point alone. This is a corank-one coatom, with
functorially finite endpoints. Indeed the open includes
the nonsingleton class at s, so the coatom is distinct
from I. No other maximal interval avoiding functorially
finite points passes through s. A wide interval meeting
functorially finite points has functorially finite endpoints
by the component theorem or the interval isomorphism at
compact elements. Thus a proper wide category would contain
V_I, since the coatom meets I, impossible. By the ordinary
quotient test just proved, J kills every W-simple.
It also kills every ordinary simple since V_I is the
lift of V_K by the wide adjunction and the lifted simple
list is retained. This proves (3) in that case.

In general restrict to V_I and its subcategory
V_K=V_I∩mod B by the wide adjunction. In their finite algebra
models this is again restriction along an algebra quotient.
Indeed the smaller category is closed under finite sums and
all subobjects and quotients in the larger one. Such a
subcategory is exactly the modules over the quotient by
its annihilator: take a finite sum with that annihilator,
embed the quotient regular module into finitely many copies
by evaluation and take sums and quotients. The internal
maximal intervals of the two supports correspond under
this new quotient. To see this use V_I as the category of
a wide interval with functorially finite endpoints. Its
image has category V_K. The interval isomorphisms by
intersection identify the quotient map there with the
internal map. Intersecting with I gives the inverse image
of the intersection with K. By the least support theorem
these are the corresponding maximal intervals of the same
respective coranks as before. Their internal least supports
are the whole categories by minimality and identification
of the common cores. Thus (3) follows from the first case.

Finally any ordinary simple lost in passing to B occurs in
neither u nor f. Indeed these are filtered by P(u), N(s)
respectively and the two lists are annihilated by J.
It must therefore be in s∩u^⊥ by the torsion decompositions
and is W-simple. By (3) and (1) of the wide adjunction the
number of lost W-simples is exactly the number of lost
ordinary simples, proving the precise description. For (4)
use ordinary composition groups modulo the respective
W-simple classes. The additional coordinates and additional
relations on the A side are the same ordinary simples, so
this is an isomorphism. Restriction is exact on the small
hearts since the torsion pair restricts. It is onto on the
positive monoids after passing to classes, since u and f
are filtered by the two retained lists and s=u∗W. This
proves the order assertion.
