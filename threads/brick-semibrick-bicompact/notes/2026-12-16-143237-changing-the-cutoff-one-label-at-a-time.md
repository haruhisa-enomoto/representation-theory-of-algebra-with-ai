# Changing the cutoff one label at a time

Date: 2026-12-16T14:32:37+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [weight cutoff](2026-12-16-095556-ordinary-filtrations-of-the-entire-tail-at-a-weight-cutoff.md)
of Claim 117 in the minimum model over algebraically closed k.
Write p for absolute weight on either side. Starting at a
sufficiently small cutoff, remove a retained label of greatest p
at each step. Ties can be broken arbitrarily. Each retained label
is eventually removed since there are finitely many above any
fixed positive weight. At every step use the two lists 𝒫,𝒩 of
extremal retained labels, called generators below. Write H for
their ordinary filtration category. Recall that these are separately
semibricks and are the exact simples of H. Their classes generate
the integral lattice and are exactly the extremal rays of the
cone of retained classes. We identify modules with their classes
in vector identities only.

## Result in rank three

In every such process at least one of the following occurs:

* The total generator count changes infinitely often between three
  and four.
* Infinitely often a removed positive generator P has
  Ext¹(P,Q)≠0 for a different current positive generator Q, or
  a removed negative generator U has Ext¹(V,U)≠0 for a different
  current negative generator V.

We give more precise transition rules, including when the count
changes. In particular the alternatives are restrictions on the
minimum model in the original module category. We do not require
the cutoff to be the label set of a finite stage.

## New generators in arbitrary rank

Suppose the removed label is positive, denoted P. It is a generator,
since any proper positive label quotient has strictly greater p.
All the other generators remain, and the negative list is unchanged.
Every new positive generator Y has an exact sequence

    0 → D → Y → P → 0                                            (1)

with D a **negative label**. Both D and Y are retained after the
step. The projection is unique up to scalar. Use the dual rules at
a negative removal throughout.

Indeed Y formerly had a proper retained positive label quotient,
necessarily P. Its kernel D lies in f with p(D)=p(P)−p(Y)<p(P).
If D has a proper nonzero f-quotient D' then push out (1) along it.
The new middle is a proper quotient of Y in t of weight
p(P)−p(D')<p(P). Filtering in t by positive labels and taking
the last factor gives a proper positive label quotient of Y still
retained, impossible. This gives the negative label test. Every
nonzero map Y→P is epic and all its kernels are isomorphic to D:
the same argument gives negative labels of its class, so use
the equal-class test in K and monicity. Two independent maps
would give an everywhere surjective pencil with kernels of
type D. The [projective pencil calculation](2026-12-16-093848-pencils-of-quotients-and-joint-injectivity-across-a-wall.md)
gives [P]=m[D] for m≥0, impossible by the signs.

In particular D is filtered by the negatives, the unchanged
positives and new positives strictly shorter than Y. If D is
not itself a negative generator, the last factor of this filtration
is a positive Q, since any proper quotient of D belongs to t. Then

    Ext¹(P,Q) ≠ 0,                                               (2)

by the injection Hom(D,Q)→Ext¹(P,Q) from (1) and Hom(Y,Q)=0.
For an unchanged Q the same injection applies when D is itself
a negative generator.

Conversely if U is a negative generator with Ext¹(P,U)≠0 then
the nonsplit middle of P by U is a retained positive label by
Claim 117. In fact p(P)>p(U), and it stays retained since its
weight is strictly smaller. If the old list has size n, this
middle is a new generator. Indeed the old multiplicities of
its filtration are exactly P and U by unimodularity. A nontrivial
filtration by the new list would refine to the old list with
these same two factors, one of which would have to be P itself
as a new-list member. This is impossible.

In particular at a transition from n generators to n, the
unique new generator has D filtered by the other old ones.
Either it is a single addition Y=P+U, or (2) holds for another
old positive Q. If Ext¹(P,Q)=0 for all other old positives
then we have the addition and

    Hom(U,Q)=0                  for all other old positives Q.    (3)

For every other negative V, Hom(V,Y) injects into Hom(V,P).
If Ext¹(V,U)=0 this is an isomorphism.

## Three generators at both ends

Now take rank three. The lists have one or two generators each.
When there are three generators there is at least one nonzero
map from the negative to the positive list. Otherwise all three
would be a semibrick in K. To recall the exclusion, express a
positive multiple of a negative ordinary simple as the difference
of nonnegative combinations on disjoint supports. The first
combination is nonempty and maps neither to the second nor to
that ordinary simple, contradicting equal class. Here all three
labels are nonsimple, so have no negative simple quotient.

Suppose there are always three generators on a tail, without
any more of the same-sign extensions in the second alternative
of the result. Each step is a single addition by (3) and its
dual. The counts on the two sides are constant. By duality take
two positives P,Q and a single negative U.

Consider the first future positive removal and call its generator
P. Then Ext¹(P,Q)=0, and just before this removal Hom(U,Q)=0 by
(3), with U denoting the then current negative. In fact Hom(U,Q)
was zero throughout from the initial triple, and no negative
replacement before this removal used Q. For a replacement of
U by U' via 0→U→U'→Q→0 there is a map U'→Q. For one via
0→U→U'→P→0 all maps U→Q extend because Ext¹(P,Q)=0.
Thus once present, a map to Q would persist up to the removal.
This proves the assertion.

Immediately after the positive removal there is a map from U to
the replacement of P by (1). Apply the argument again. The next
positive removal must be of this replacement, since otherwise
the map would persist and forbid it. Iteration keeps Q forever,
impossible. A future positive removal always exists since all
current generators are eventually removed.

## Four generators

With four generators the unique primitive integral relation has
the following form after naming the labels:

    a U + b P = c V + d Q,              a,b,c,d > 0,               (4)

where U,V are negative and P,Q positive. In fact by extremality
neither side can have a single term, and by θ neither side can
consist of both negatives. The gcd of the absolute maximal minors
of the matrix of the four columns is one by integral generation.
Thus the relation coefficients are the absolute minors for the
respective omitted columns. Equal class on the two sides gives

    Hom(U,Q) ≠ 0,                      Hom(V,P) ≠ 0.              (5)

Here we used the two semibricks and the cut signs.

At a removal of P with a new positive generator Y, there is
only one such generator. In (1) write D=iU+jV+kQ with nonnegative
integral coefficients. The new relation is

    (a−bi) U + b Y = (c+bj) V + (d+bk) Q.                         (6)

The first coefficient is positive by extremality of Y. The
relation stays primitive. In particular if Ext¹(P,Q)=0 then
D=V by (2), (3)'s Hom argument and (5). We have Hom(V,Q)=0
as well. This changes c to c+b, retaining the two pairings
(U,Q),(V,P) of (5), with Y in place of P.

If four generators persist on a tail with no more same-sign
extensions in the stated directions, the two pairings are thus
preserved forever, each replacement being an extension within
its own pair. At a positive removal as above there is no map
V→Q. Since also Hom(V,U)=0, the fixed negative label V has no
map to any future member of the pair (U,Q), by the filtration
by those two modules. Their lengths escape since p goes to zero
and there are finitely many labels of bounded length. This
contradicts the fixed-label embedding test of Claim 95. Use
duality at a negative removal. This finishes the proof of the
two alternatives.

## Changes of count

At a drop from four to three by removing P in (4), b=1 since
the remaining triple is a lattice basis. If moreover Ext¹(P,Q)=0
then a=1, and

    Ext¹(P,V)=0,                  Ext¹(P,U)≠0.                     (7)

In fact P+V cannot be a retained positive middle after removal,
since in the surviving basis it has coefficient −a at U. This
gives the first vanishing. There exists a sequence (1) with
D,Y labels of strictly smaller p than P, by the
[terminal-pair argument](2026-12-16-043341-uniqueness-at-the-least-weight-of-a-lost-label.md#proof),
without requiring Y to be a new generator. Its class in Ext¹(P,D)
is nonzero. Now D is filtered by the surviving triple, proving
the nonvanishing in (7). The middle with class P+U must have
nonnegative U-coefficient 1−a in that triple, giving a=1.

At an increase from three to four by removing a positive P,
the old list has just that positive and two negatives U,V.
Choose a shortest new positive Y. In (1) its kernel is filtered
by U,V and is a negative label, so Y=P+U after reordering.
For the other new positive Z its kernel D in (1) is filtered
by U,V,Y. Write D=iU+jV+kY with all coefficients nonnegative.
Extremality of Z precludes i≥1 by substitution for P. Thus

    Z+U = (k+1)Y + jV,              j≥1, k≥0.                     (8)

If k=0 then j=1 by the negative label property of D. For k>0
the last factor of the D-filtration must be Y, so (2) gives
Ext¹(P,Y)≠0. This forces Ext¹(P,P)≠0 since the connecting map
Hom(P,P)→Ext¹(P,U) is onto by Claim 117. These arguments and
their duals give the changes of count asserted here, including
the extra possibility in (8) involving self-extensions.

## Canonical implications

The three- and four-generator cases together force repeated
changes of count or same-sign extension obstructions. The
argument does not exclude either phenomenon.
