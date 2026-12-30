# A compactness and Brauer–Thrall theorem for arbitrary families of IE-closed subcategories

Date: 2026-12-22T14:21:14+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over an arbitrary field k. Use finite modules
and any family H_i=b_i∩a_i^⊥ of IE-closed subcategories, with
a_i,b_i torsion classes **without** any inclusion hypothesis.
The family may be uncountable. Write 𝔐 for the maximal
intervals of tors A avoiding functorially finite points.
Use the sign convention of the
[compact space of bricks](2026-12-22-141934-the-compact-space-of-bricks-seen-by-image-and-extension-closed-subcategories.md).
For I=[u,s]∈𝔐 put W_I=s∩u^⊥, and denote by 𝓜_I the least
category of [Claim 245](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md).
For any family 𝒞 of modules write Def 𝒞 for its definable
closure in all modules, specified by all coherent vanishings
holding on 𝒞. Write Br H for its finite bricks.

## Compactness for simultaneous membership

The following are equivalent.

1. Every finite intersection of the H_i contains infinitely
   many brick types, including the empty intersection mod A.
2. There is a sequence of bricks of strictly increasing
   dimensions belonging to each H_i eventually.
3. There is I=[u,s]∈𝔐 for which

       a_i ⊆ s,         u ⊆ b_i                      for all i

   and at least one of the alternatives

       (−)    b_i ⊈ s for all i,
       (+)    u ⊈ a_i for all i.                                  (1)

4. Some 𝓜_I is contained in Def(Br H) for every finite
   intersection H of the family, including mod A. One
   may also use Def H throughout.

For (−) one can take any sequence of simultaneous negative
labels at I tending to infinity in dimension. One may
ensure monomorphisms from each term to the next. For (+)
use simultaneous positives, with epimorphisms from each
term to the preceding one. Both sequences can be chosen
Hom-orthogonal to W_I in both directions and made to grow
arbitrarily fast. In fact 4 uses precisely the I of 3.
There is no assertion here that a single finite brick satisfies
an infinite list.

### Proof

The truth set of each H_i in ∂X is clopen. By density and
isolation of finite bricks, the truth set of any finite
intersection meets ∂X exactly when that intersection has
infinitely many brick types. Thus 1 gives a common point
of ∂X, by compactness. Pass to any maximal point above it,
preserving all truths. The signed table is precisely 3.
The same table gives 2 and the directional choices by
[Claim 314](2026-12-22-134258-a-directional-brauer-thrall-theorem-for-every-torsion-interval.md), and 2 implies 1.

Suppose 3 holds. Every nonzero coherent test on 𝓜_I is
nonzero on all sufficiently large labels of either sign
by Claim 245. Hence every coherent vanishing on a tail of
one of the indicated sequences holds on 𝓜_I. This proves 4.

Conversely suppose 𝓜_I⊆Def H for each finite intersection H. Choose any
nonzero member of this category. It belongs to the common
core D(I) and the endpoint Hom tests from a_i and to b_i^⊥
hold, because they are coherent vanishings. By
[the two-sided test](2026-12-22-025519-two-sided-tests-and-orthogonality-in-common-cores.md)
we have a_i⊆s and u⊆b_i. If both alternatives in (1)
failed, choose i,j with b_i⊆s and u⊆a_j. Then H_i∩H_j⊆W_I, whence
Def(H_i∩H_j)⊆Ind W_I. This misses D(I) away from zero
by the [wide support theorem](2026-12-22-025837-minimal-wide-supports-of-cores-and-restriction-to-wide-subcategories.md).
This proves 3.

One cannot simply use the separate definable closures in
4. Given a maximal I, use the two subcategories u and s^⊥.
Their intersection is zero, but each of their brick lists
generates a definable category containing 𝓜_I, one by (+)
and the other by (−).

## A finite intersection bound and two converses

Let n be the number of ordinary simple types, n≥1. Condition 1
need only be tested on intersections of at most max(n,2n−2)
members. More generally every **finite** intersection of the H_i
equals an intersection of at most this many members. Indeed use

    H(⋁ a_i, ⋀ b_i).

Each of the two expressions on a finite list uses at most n
terms by [Claim 196](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md).
If either requires n terms the result is zero and those n
suffice. In fact an irredundant join with n terms requires
at least n canonical labels by refinement, since assigning
each label to one term that dominates it must use every term.
Then the join must be top by the rank bound on infinite labels
and full-size semibrick uniqueness. The meet case is dual.

Over arbitrary finite-dimensional algebras **each** of the
following implies E-finiteness, even when stated only for
families of wide subcategories:

* a uniform finite bound on the number of members needed
  to give a finite intersection,
* condition 1 implies 2 for arbitrary families.

Indeed in E-infinite type take a countably infinite semibrick
S. The categories Filt T for T⊆S are Serre subcategories of
Filt S. Their intersections correspond to set intersections.
Deleting one point at a time from an arbitrarily large finite
subset gives the first contradiction. For the second take all
T in a free ultrafilter on S. Any proposed sequence in 2
eventually lies in Filt S. Choose one simple factor there
from each such term. This gives a sequence in S eventually
belonging to every member of the ultrafilter. No point can
occur infinitely often, by the cofinite tests, and one can
split the infinite range into two infinite subsets. One side
of that partition of S belongs to the ultrafilter and is
missed infinitely often.

## An individual IE-closed subcategory

For H=b∩a^⊥ the following are equivalent.

* H has infinitely many brick types.
* For some I=[u,s]∈𝔐 one has a⊆s and u⊆b, with at least
  one of a,b outside I.
* Def(Br H), or equivalently for this test Def H, contains
  𝓜_I for some I.
* Def H contains a nonzero module without nonzero finite-rank
  endomorphisms.
* The closure of H under filtered colimits, or that of DH
  over the opposite algebra, contains an infinite brick.
  Here D is ordinary duality on finite modules.

Precisely the I of the second condition give the inclusions
in the third. Existence of an I as in 3 with the negative
alternative in (1) is necessary and sufficient for the filtered-colimit assertion on the
given side, and the positive alternative is the criterion
on the opposite side. On each working side one can realize
a semibrick of |k|^ℵ₀ such countably infinite bricks, with
pure and ordinary first extension dimension |k|^ℵ₀ on
every ordered pair. They are unions along a single list
of finite bricks of the corresponding category. There is
also a colimit-preserving fully faithful exact embedding of
all modules over a free algebra on two generators over a
finite extension of k, with all its exact sequences pure
over the ambient algebra.

If H has only finitely many brick types then **every**
nonzero module in Def H has a nonzero endomorphism of rank
at most the maximum dimension of those bricks, and this
bound is sharp for nonzero H.

### Proof

For the fourth condition, take a witness M, and use the
torsion classes

    l=tors{finite quotients of M},        r={}^⊥M∩mod A.

By Claim 183 one has l⊆r and a maximal I=[u,s] containing
[l,r]. The endpoint tests persist in Def H. Thus a⊆r
and l⊆b. If a,b∈I then H⊆W_I and M∈Ind W_I. In that case
the two finite tests defining Ind W_I vanish on M, hence
also throughout D(I) by the inclusions u⊆l and r⊆s.
This is impossible. Conversely 𝓜_I supplies such a witness
by its common core tests.

For the filtered-colimit condition, the closure is
(Gen b)∩a^⊥ even without a⊆b, by taking sums of finite
images. Apply Claim 314 in [0,b] with additional input
tests a. This proves the directed assertion, including
the sequences since the simultaneous negatives lie in
s^⊥⊆a^⊥ from the start. The dual argument gives (+).
The other equivalences now follow by the compactness
result for the singleton family.

For the bound take a nonzero endomorphism of smallest
positive finite rank. Its image is a brick by composition
with any nonzero nonunit of the image, and belongs to H
by the inherited input and output vanishings. Each brick
itself requires its full dimension. A nonzero H has at
least one brick, by the same minimum-rank argument on a
finite member.

## Arbitrary Hom lists imposed all at once

Take a=tors 𝒳 and b={}^⊥𝒴∩mod A, with two arbitrary lists
of finite modules. For a maximal I=[u,s] the finite sublists
of tests can have arbitrarily large brick solutions when

    𝒳⊆s,                   𝒴⊆u^⊥.

Indeed existence of any such I is precisely the criterion
of Claim 183. For arbitrarily large solutions to the **whole**
two lists one needs and suffices that **some** such I also
satisfy

    u⊈tors 𝒳     or     {}^⊥𝒴∩mod A ⊈ s.

This extra condition follows from the preceding theorem
without comparability assumptions. More generally one
may impose (1) on a specified family H_i and just eventual
vanishing for additional Hom tests. Adjoin a separate
IE-closed subcategory per additional test to the family.
The corresponding one-sided test subcategories have
functorially finite endpoints so impose no new sign choice.
