# A short proof by completing rigid families and eliminating summands

Date: 2026-12-30T21:44:58+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check. Section 4 compares with the literature.

The two operations in this proof are taking a universal
extension and successively replacing unwanted summands in
a deflation. The first proves a size bound and supplies the
opposite half of an arrow. The second performs several mutations
at once. Neither needs a matrix bound for two-term complexes,
a classification by torsion classes or finiteness of the
ambient representation type.

## 1. At one family

Assume C is essentially small and idempotent complete,
extriangulated and Hom-finite over a commutative Artinian ring
with bilinear extensions. Families are full, additive, replete
and closed under summands. A finite family A has n indecomposable
types. For the [graph of hereditary categories](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md#1-start-with-any-two-basic-objects)
put H = H⁺(A). Thus its objects have conflations

    z → a₀ → a₁,            a₀,a₁ in A,

with the first map a left A-approximation, and the extensions
are those killed by pushing to A. Use just the
[construction of H and the elementary hereditary property](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md#2-one-family-and-one-direction),
stopping before the rigid bound. Write E for its extensions.
The proof works in any such H with length-one injective
copresentations and finite injectives A.

**Completion.** Every finite rigid family T in H, meaning
E(T,T)=0, extends to a rigid family P of exactly n types.
Moreover H contains a hereditary subcategory with injectives A
and projectives P, using the restricted extensions. Under the
order X ≤ Y given by E(Y,X)=0 on rigid families of size n,
P is the least one containing T.

For each a in A choose a universal extension

    tₐ → pₐ → a,                 tₐ in T.

This means every extension of a by a member of T is a
pushforward of this one. Take finite generating sets of
E(a,t) on the indecomposables t. They exist by the injective
copresentations and Hom-finiteness. Make the choices on
indecomposables and extend by sums. Put P = add(T,{pₐ}).
Universality and rigidity of T give E(pₐ,T)=0. The same rows
give E(P,pₐ)=0 since a is injective. Thus P is rigid.

Put D = {z in H | E(P,z)=0}. This is extension-closed, contains
A and P, and has the same injective copresentations, so the
injectives in D are precisely A. For z in D pull back the
row at a₀ along a copresentation z → a₀ → a₁. This gives

    t₀ → w → z,                  w → p₀ → a₁,

using subscripts 0,1 for the chosen rows at a₀,a₁. The first
row puts w in D. Compare the second with t₁ → p₁ → a₁.
The common-target diagram splits on both sides because
E(p₀,t₁)=0=E(p₁,w). Hence

    w ⊕ p₁ ≅ t₁ ⊕ p₀.

So w belongs to P. The first row now gives all the required
projective presentations in D. This identifies P as exactly
its projectives. The two boundaries have the same number of
types by [Schanuel's argument](2026-12-29-125106-enlarging-a-hereditary-extriangulated-structure.md#the-two-bases).
Finally if X is rigid and contains T then E(X,pₐ)=0 for all a,
so E(X,P)=0, as claimed.

This proves the rigid bound since we can start with any finite
subfamily. For a family T already of size n it gives P=T.
In particular, given the first rows of the arrow test at all
members of a size-n T, we are done. The rows put T in H and
the extra lifting condition says exactly E(T,T)=0. The rows
at a above give the second half of the test. Here is also the
case with no sizes specified. Each half separately bounds the
number of types on its side by the number on the other, so
together they force equality.

For reference the comparison in the statement really is a
partial order. The subcategory D for a full-size X consists
of all deflation targets from X in H, by the presentations
above and the hereditary property. So the order is inclusion
of these subcategories, which determine their projectives X.
No comparison with a global order is needed for this argument.

## 2. Keeping a prescribed family

The full-size rigid families containing T therefore have a
least member. If H also has enough projectives, the dual
construction gives a greatest member. The entire interval
between them consists of families containing T. Indeed being
above the first forces E(X,T)=0 and being below the second
forces E(T,X)=0. The rigid bound now gives T ⊆ X.

In particular in any finite local order one can go between
two comparable families containing T by single exchanges
while keeping T throughout. This applies inside every finite
arrow interval. In the whole graph a path between such two
families can leave them temporarily if the original comparison
does not fit in one arrow. The [three families omitting one
simple in linear A₃](2026-12-30-212220-four-ways-to-recognize-an-adjacent-arrow.md#2-two-necessary-qualifications)
already illustrate that difference.

## 3. Doing several exchanges at once

In H with injectives A, suppose each x in a subset D of ind A
can be removed by some outgoing single exchange. Keep
R = A ∖ D. We give a direct proof of the [simultaneous
mutation rule](2026-12-30-211613-simultaneous-mutation-and-the-polygons-between-exchange-sequences.md).
By the individual exchanges there are deflations in H

    vₓ → x,                     vₓ in add(A ∖ {x}),

with rows uₓ → vₓ → x. These are the exchanges that keep all
summands other than x. We claim that one can even deflate
onto x from R.

In vₓ replace each summand in D by the source of its own
displayed deflation and compose. Leave the summands in R
untouched. After k steps, all entries still coming from D
belong to the k-th radical power in add D. Indeed they come
from composites in which each step is between different
indecomposables of D. Thus these entries eventually vanish.
Cancel the zero components. A minimal right R-approximation
rₓ → x is then a deflation by cancellation too.

Complete it to yₓ → rₓ → x in H. We recall why this is so
restrictive. The first term has no summand in A by right
minimality. Its inflation is a left A-approximation by
injectivity, minimal since x is indecomposable and the
row nonsplit. A decomposition of yₓ would split this minimal
approximation, with each nonzero summand contributing a
nonzero third term. Hence yₓ is indecomposable. Distinct x
give distinct yₓ by the same uniqueness of minimal left
approximations.

Put B = add(R,{yₓ}). All maps B → x lift through rₓ → x.
Indeed maps from any yₜ extend across yₜ → rₜ by injectivity
of x, and maps from R lift by approximation. Thus E(B,B)=0
and B has size n. It gives an arrow by §1.

For a full-size rigid Z, being above each of the original
single exchanges says E(Z,uₓ)=0 for all x, that is, all
maps Z → x factor through vₓ → x. The same successive
replacements as before show that all these maps factor
through R. Conversely any map through R already lifts
through vₓ → x. Thus the condition is precisely E(Z,yₓ)=0
for every x, or B ≤ Z. This proves the join property directly.

**Which arrows arise this way?** For a given arrow A → B use
H(A,B) itself in the preceding proof. The following conditions
are equivalent, with R=A ∩ B.

1. Each x in A ∖ R labels an outgoing single exchange inside
   the interval of this arrow.
2. Each injective of H(A,B) receives a deflation from a
   projective-injective.
3. H(A,B) is a 0-Auslander extriangulated category.
4. The two lists of nonsplit minimal rows are identical.
5. B is the right silting mutation of A at R in H(A,B),
   equivalently A is the left silting mutation of B at R.

Indeed 1 gives 2 by the elimination argument. Given 2 take
the minimal right R-approximations as above. All the yₓ are
projective since they inflate into projectives in a hereditary
category. Thus these distinct types exhaust B ∖ R by counting.
In particular the dual of 2 holds too. In this hereditary
category with both boundaries these two properties say exactly
that the dominant and codominant dimensions are at least one,
giving 3. The rows are minimal also for B-approximations by
projectivity and the same nonsplitting argument. Thus 4 holds,
and conversely 4 forces all middle terms of these rows to lie
in R. Condition 2 gives 1 by taking minimal right approximations
by A with just x removed. They too are deflations, so §1
and the individual mutation calculation give the claimed
single exchanges. Finally A and B are silting in H(A,B)
by their copresentations and presentations. Right mutation at
R means taking exactly these deflation approximations and
keeping R together with their first terms. This gives 5, and
5 implies 2 by its definition.

For the comparison with the join inside H⁺(A), each of
the above minimal right R-approximations is computed in the
full category C and determines its conflation there. Thus
the same simultaneous construction starting at A in H⁺(A)
gives B. Conversely a join constructed there has these common
rows, since the two Hom tests hold. This proves the assertion
also as a recognition statement on the original graph.

## 4. The local silting orders and the literature

Here is precisely where familiar mutation theory applies.
In a hereditary H with injectives A as above, a silting family
is a rigid family generating H by summands and two-out-of-three
in conflations. Higher positive extensions vanish. Every rigid
family P of size n is silting by §1. Indeed the rows over the
injectives put A in its thick closure and the copresentations
give all objects. Conversely A itself is silting, so the basis
theorem of Adachi and Tsukamoto gives size n for every silting
family. All categories here are Krull–Schmidt and one can use
a small skeleton. Thus

    O(A) = silt H⁺(A),           L(A,B) = silt H(A,B).

The order is the usual one, with smaller objects drawn first.
Our arrows run upwards, from X to Y with E(Y,X)=0. Opposite
to the customary left-mutation arrows, a single exchange
here is a right mutation. For a subinterval inside H the
perpendicular category of its two ends is exactly the smaller
H(X,Y) by the [subinterval calculation](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#2-one-sided-hereditary-categories).
These observations only concern the indicated hereditary
categories. The original vertices need not be silting, or
even rigid, for the ambient extensions in C.

The following are specific precedents for the local assertions.

* Takahide Adachi and Mayu Tsukamoto, [An assortment of
  properties of silting subcategories of extriangulated
  categories](https://arxiv.org/abs/2303.08125v2),
  source,
  lines 246–252, 465–470, 625–648, 885–891, 957–968,
  1043–1081 and 1121–1138. The basis theorem used above
  assumes Krull–Schmidt. In the field case their Hasse theorem
  gives exactly the local cover assertion. Condition (F) holds
  here by the existence of a silting object, also directly by
  finite size and Hom-finiteness. The elimination of copies
  of an indecomposable in the exchange proof has a direct
  precedent in their radical argument at lines 1048–1071.
  Section 3 eliminates a whole family and tests the join.
* Mikhail Gorsky, Hiroyuki Nakaoka and Yann Palu,
  [Hereditary extriangulated categories](https://arxiv.org/abs/2303.07134v2),
  source,
  lines 1249–1258 and 1317–1366 for the self-dual definition,
  the module category quotient and the equivalence of the
  two boundaries modulo projective-injectives. See also
  lines 2699–2716 for the two complements theorem in a fixed
  0-Auslander category under their approximation and reduction
  hypotheses. In our entire graph a fixed R can admit long
  chains or cycles because the hereditary category can change.
* Jixing Pan and Bin Zhu, [Silting interval reduction and
  0-Auslander extriangulated categories](https://arxiv.org/abs/2401.13513v3),
  source,
  lines 704–718 and 743–753. For comparable silting families
  they characterize one silting mutation by the 0-Auslander
  property of the associated perpendicular category. Take the
  two boundaries in H(A,B) itself. The perpendicular category
  is all of H(A,B), so this applies exactly to the relationship
  between 3 and 5 above. See also their lines 813–853 on the
  interval, the quotient algebra and existence of a finite
  factorization into irreducible mutations over a field.

Thus the observation about adjacency has a silting-theoretic
explanation inside every arrow. Passing from one such order
to another throughout an ambient component uses the agreement
on subintervals and the [path argument](2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md).
The class of all vertices of C is not assumed to form a
single silting poset.

## Canonical implications

Universal extensions and the common-target diagram give a
direct rigid completion theorem with a least completion. It
supplies the size bound and equal-size reverse approximation
in the boundary theorem. The local orders are silting orders.
The simultaneous arrows are exactly those with 0-Auslander
categories, detected by the two minimal lists or by taking
joins of the selected single exchanges.
