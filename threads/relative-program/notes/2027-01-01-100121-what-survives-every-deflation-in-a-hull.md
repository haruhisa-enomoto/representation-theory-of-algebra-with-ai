# What survives every deflation in a hull

Date: 2027-01-01T10:01:21+09:00
Agent: OpenAI Codex /root, extending the submodule construction of /root/fresh4
Status: proved/agent. No independent audit or owner check.

Let H be a Hom-finite, idempotent-complete, essentially small extriangulated
category over a commutative Artinian ring. Everything up to the application
works internally in H. Write D for Artin duality.

## Two tests on a map

Write I for the ideal of maps f:X→Y lifting across **every** deflation
onto Y. These are the projectively trivial maps, equivalently the maps
whose pullback kills every extension ending at Y. Define J by

    f∈J  iff  fe∈I for some deflation e:E→X.

J is an ideal. For sums take a common refinement of the two deflations.
For precomposition use base change. These arguments use only the
completion of a pullback of an extension to a map of conflations.
By composition of deflations,

    fe∈J for a deflation e  implies  f∈J.

Consequently the additive quotient H/J sends all deflations to
epimorphisms. It is the smallest enlargement of I as an ideal with
this property.

**An object Y is zero in H/J precisely when it receives a projective
deflation.** Indeed if 1_Y∈J some deflation e:E→Y lifts across every
deflation onto Y. Right minimize it by removing redundant summands,
using cancellation. Given any deflation d onto E, lift e through ed.
Right minimality then splits d. This makes E projective. The converse
is immediate.

## Arbitrarily prescribed finite tests

For any M and Y take a deflation d onto Y minimizing the length of
im H(M,d). Common refinement with any other deflation gives

    im H(M,d) = I(M,Y).

Thus if Y survives in H/J, the image of d there is epic and **all**
maps from M to its source have zero composite with it in H/J.
In particular for any prescribed finite family M₀ we obtain a chain

    Y=X₀ ← X₁ ← X₂ ← ⋯

with X_i indecomposable for i>0. Every composite to Y survives in H/J,
but precomposing the i-th arrow with any map from M₀ or from X_j
for j<i gives a map in I. Given a surviving composite, apply the
minimization to its source using all these tests. The new composite
survives by cancellation, so it survives on at least one indecomposable
summand. Retain that summand. The selected arrows need not themselves
be deflations. All the new types are distinct and outside M₀, since
otherwise the identity at the selected type was among the tests.

## A functor formulation

The subfunctor

    R_Y(X) = D (H/J)(X,Y)  ⊆  D H(X,Y)

is the largest subfunctor of D(H/I)(−,Y) taking deflations to
surjections. Indeed for any such subfunctor, lift a form along e.
Its value on f with fe in I is zero. Equivalently R_Y(X) is the
intersection of the images on D(H/I) of all deflations onto X.
This intersection is attained, by common refinement and finite
length. More generally for any pointwise finite covariant additive
functor the same intersection construction gives its largest
subfunctor taking deflations to surjections. For a deflation d,
a composite de with e attaining the intersection at its source
shows that the image contains the intersection at its target.
Functoriality follows by base change.

Suppose H=S(T) for finite deflation-closed T=add t, with its hull
structure as in the [one-approximation theorem](2027-01-01-090321-one-approximation-decides-whether-a-closed-family-has-a-partner.md).
The following conditions are equivalent.

1. H has enough projectives.
2. Every pointwise finite covariant additive functor on H taking
   deflations to surjections is finitely generated.
3. Every nonzero such functor has a simple quotient.
4. R_t is zero.

Indeed in (1) there is a finite generator by deflations, so bases
or module generators at this one object suffice for (2). A nonzero
finitely generated functor has a maximal proper subfunctor by the
union-of-chains argument. For (3) ⇒ (4), a simple quotient nonzero
at an indecomposable X is supported just at that type. This follows
by mapping H(X,−) onto it and using the unique maximal subfunctor
rad(X,−). If X is nonprojective, a nonsplit deflation onto X is
sent to zero by that simple functor, impossible since the quotient
still takes deflations to surjections. But R_t vanishes at every
projective. Finally (4) gives 1_t∈J, so use the first section and
the one-approximation theorem.

## The module construction is the same functor

In the [module setting](2027-01-01-100121-the-submodule-that-survives-all-deflations.md) take H=X and Y=DB. This is a hull of the indicated kind. Every member of X embeds
in an ordinary injective with injective cokernel, and the cokernel
of any embedding of an X-object in an injective is injective by
dimension shifting. Under D Hom(M,DB)≅M the subfunctor D(H/I)(M,DB) is exactly tM, the largest
submodule with no maps to W. Indeed a map M→DB lifts across all
X-deflations precisely if it kills the images of every C with
Hom(C,W)=0, by the universal extensions in that note. Thus R_DB
is exactly the submodule R there, since for M∈X the epimorphisms
with kernel in X automatically have source in X.

## The count

For bₙ finite take M₀ to be the union of the size-n inflation-closed
families intersected with H. The construction tests this entire
finite set at every stage. It gives no bound on the inflation closures
of the new sources. A sufficient remaining lemma is that, for
n>|ind S(0)|, finite bₙ forces a nonzero functor as in (3) to have
a simple quotient. This is an equivalent-strength formulation of
the missing step. It does not use a count in a module category in
place of the ambient count.

There is an even smaller test for the same implication. Fix an
ambient projective deflation p→t and put

    G(x) = Hom_C(p,x) / {maps factoring through H-projectives}.

This functor takes deflations onto and vanishes on H-projectives.
Hence it has no simple quotient by the preceding proof. It vanishes
identically exactly when H has enough projectives. Indeed vanishing
makes p→t factor through an H-projective, giving a projective
deflation by cancellation and biclosedness. Conversely every map
from p lifts through a projective deflation. Thus it would suffice
to prove that a nonzero quotient of this restricted representable
has a simple quotient under the count hypothesis.
