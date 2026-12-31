# A self-dual poset of families in finite type

Date: 2026-12-31T00:28:58+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. One condition on a family, one comparison of two families

Let C be an essentially small idempotent complete extriangulated
category of finite type, Hom-finite over a commutative Artinian
ring with bilinear extensions. Fix n. A family A means the
additive closure, including isomorphisms and summands, of an
object a with n distinct indecomposable types. We generally
take a basic. In an exact category read the conflations as
short exact sequences.

For two such families use conflations

    b ─i→ v ─f→ w,              v,w in A,    add b = B.            (1)

Impose the following two conditions.

* Every endomorphism of b extends across i to an endomorphism of v.
* The morphism f is rigid. This means that every map v → w
  is of the form f r + t f for endomorphisms r of v and t of w.

Call (1) with these conditions a presentation. One can always
take b basic. We allow repeated summands.

Here are the set and the order. They use only conflations and
morphisms in C.

**Which families to keep.** For every presentation (1) in A
and every inflation s:x → bᵐ which is a left add b-approximation,
require

    the third term of  x ─iᵐs→ vᵐ → z  belongs to A.               (2)

The approximation means that every map from x to b factors
through s. Equivalently, take a list of generators of C(x,b)
as a column, apply i to each entry, and, if the resulting column
is an inflation, require its cone to belong to A. This includes
the case i = 1 on a, so in particular we are requiring closure
under cones of ordinary left A-approximations that are inflations.
The general case tests this same operation after a change of
presentation. We give a finite procedure in §2.

**How to compare them.** Put A ≤ B if there exists a presentation
(1). Use all sizes by requiring equal sizes in every comparison.

**Theorem.** Condition (2) is equivalent to its exact opposite.
On the families satisfying it, ≤ is a partial order. Taking
opposites gives the opposite poset. Its Hasse quiver has the
following properties.

* Every connected component is the Hasse quiver of a finite
  lattice. Its least family is deflation-closed and its greatest
  family is inflation-closed.
* Every deflation-closed family occurs as such a least family,
  and every inflation-closed family as such a greatest family.
  Thus either end determines the component and there is a
  size-preserving bijection between the two kinds of families.
* The vertices are exactly all the vertices of the components
  of the [hereditary graph](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
  containing either kind of closed family. The covers are
  precisely the single exchanges in these components. The full
  graph arrows are obtained by strengthening the first condition
  on (1) to extension of **all maps b → A** across i.

In particular, one can impose both (2) and its opposite in the
definition to make symmetry literal. Neither the set nor the
comparison calls for a graph, a closed subcategory, a specified
component or a pre-existing bijection.

We first prove the result with the finite procedure as the
definition of the set. The proof of the bijection itself uses
only presentations, the elementary matrix bound, and hereditary
categories in finite type. We then identify the comparison and
prove the equivalent single condition (2).

## 2. A finite test at A alone

The following computation uses maps to the **original A** in
every round. Keep additive groups I(x,a) of maps x → a for
arbitrary x in C, a in A, closed under precomposition in C
and postcomposition in A.

Start with all maps. In a round do the following.

1. For each indecomposable x of C take a left I-approximation
   eₓ:x → vₓ with vₓ in A. Its components belong to I and
   generate all maps out of x in I. For example use a column
   of generators of I(x,a) for the basic a.
2. If eₓ is an inflation complete it to

       x ─eₓ→ vₓ ─fₓ→ wₓ.

   Require wₓ in A. If this fails at even one x, reject A.
   When eₓ is not an inflation it supplies no test in this round.
3. Retain the maps h:y → a in I for which every composite
   u h with u:a → wₓ lifts through fₓ, for every test in step 2.
   Use the retained groups as the new I.

Accept when a round leaves I unchanged. These rules are
independent of choices. A generator is the sum, up to an
isomorphism of its target, of the minimal generator and zero
components by projective covers over A. Deleting such a
component preserves being an inflation by cancellation and
deletes an identity summand of fₓ, which affects neither test.
Direct sums of minimal generators give the minimal generators
on sums. In particular one can use arbitrary objects x in the
test. An inflation of a direct sum has inflation summands.
Finiteness of the list of types and the finite length of the
Hom modules imply termination.

This is the positive test. The negative test uses Cᵒᵖ. In the
positive test every deflation-closed family passes immediately
at each step 2. Dually every inflation-closed family passes
the negative test. The substance of the result is that the
two tests are equivalent and include all intermediate vertices.

## 3. What the maps in a round mean

We recall a few facts about presentations. For (1) let I be
the two-sided ideal generated by i, writing the same letter
for its restriction to maps into A. Write [A] for the ideal
of maps through A. Products of ideals use composition order.

By the [presentation lemma](2026-12-30-235718-one-order-on-all-families-above-a-deflation-closed-family.md#2-why-one-presentation-suffices)
and its opposite, (1) is equivalent to the two systems

    b ─i_b→ v_b ─f_b→ w_b,           c_a ─g_a→ d_a ─p_a→ a,      (3)

for b in B and a in A with v,w in A and c,d in B. Here i_b and
p_a are left and right I-approximations, respectively. All
I-maps into w_b lift through f_b by I-maps, and all I-maps
out of c_a extend along g_a by I-maps. Either list of
approximation maps generates I. The statements extend to
arbitrary objects at the free end of the maps by ideal
generation. We call such an I a presentation ideal from A to B.
For example [A] is one from A to itself. The case [A][B]
is exactly an arrow A → B of the hereditary graph when the
systems hold for this ideal.

For clarity, the two conditions in §1 say first that i
generates a bimodule on Bᵒᵖ × A and second that its maps to w
lift along f within that bimodule. Indeed writing a map b → w
in it as h i, write h = f r + t f. Conversely subtract f r
from h and use the weak cokernel of i. Decompose into minimal
generators on summands of b and apply [completion by equal
size](2026-12-30-153530-one-direction-of-approximation-suffices-on-a-whole-chain.md#6-the-other-direction-is-forced-by-equal-size).
This proves (3) and gives the opposite presentation with
rigid g and all endomorphisms of a lifting along p.
All comparisons in §1 are therefore dual before restricting
the vertex set.

Here are three useful consequences.

* The objects admitting inflations in I are exactly Sub B,
  the inflation sources into B. Indeed every map of I factors
  through B, and one can follow any inflation into B by i_b.
  Given x in Sub B, a left B-approximation s:x → b is an
  inflation by cancellation. Then i_b s is a left
  I-approximation, by generation. This also explains the
  column formulation in (2). One may add summands to b,
  with zero components on s, to use a power of a generator.
* Given A and I, the family B is determined. Minimize the
  right I-approximations p_a at indecomposable a. All first
  two terms remain in B and together generate it. Indeed
  [the two changes of basis](2026-12-29-133909-recognizing-matched-subcategories-by-a-bimodule-inside-hom.md#1-two-systems-of-conflations)
  show that the differences [d_a]−[c_a] form a basis of
  the split Grothendieck group of B. It suffices to know the
  restriction of I to maps into A.
* For any h:y → a with a in A one has

      h in I    ⇔    every u h with u:a → w_b lifts along f_b
                       for every b in B.                         (4)

  To see sufficiency, take the second row in (3) for a.
  Extend i_{c_a} along g_a by an I-map and complete to a
  morphism to the first row for c_a. Its last map u:a → w_{c_a}
  pulls that extension back to the class of the second row.
  Thus u h lifting implies h lifts through p_a. Necessity
  follows from (3).

## 4. Taking the cone in two stages

Here is the main calculation. Fix I from A to B as in (3).
Take any inflation s:x → b into B. Use the composition axiom
to form the conflations

    x ─s→ b ─p→ z,                  b ─i_b→ v_b ─f_b→ w_b,
    x ─i_b s→ v_b ─fₓ→ wₓ,          z ─j→ wₓ ─d→ w_b.            (5)

Thus f_b = d fₓ and j p = fₓ i_b. Write δ_b,δₓ for the classes
with last arrows f_b,fₓ. The class of the first row starting at x
is j*δₓ and s_*δₓ = d*δ_b. A star after a map denotes pullback.

**Lemma.** Suppose wₓ is in A and that for every c in B,

    i_c h factors through i_b s   ⇒   h factors through s,
                                      for h:x → c.               (6)

Then z is in B and j is a left I-approximation. In particular
the conclusion holds for a left B-approximation s.

To prove this, the arrows f_c are pairwise compatible in the
following sense. Each map v_b → w_c is a sum f_c H + r f_b.
This follows from rigidity on direct sums. We verify the
same condition after adjoining d to this list. As target it
follows at once from f_b = d fₓ. As source, take m:wₓ → w_c
and write

    m fₓ = f_c H + r f_b.

Complete the square with H and m−r d to a morphism of
conflations from the row for x to that for c. Its first map
h:x → c satisfies i_c h = H i_b s. By (6) write h = h′ s.
Now i_c h′ extends across i_b. Complete that square from
the row for b to that for c, with last map r′. We get

    (m−r d)*δ_c = h_*δₓ = d*(h′_*δ_b) = (r′ d)*δ_c.

So m−(r+r′)d lifts through f_c, as required. Taking c=b
and using f_b = d fₓ also gives compatibility of d with itself.

The f_c for indecomposable c give n distinct indecomposable
arrows up to identity summands. In fact a decomposition into
deflations decomposes the first term, and a zero first term
means an isomorphism. By the [matrix bound](2026-12-30-153530-one-direction-of-approximation-suffices-on-a-whole-chain.md#2-an-elementary-fact-about-two-term-complexes),
d is a sum of these arrows up to identity summands. Taking
first terms proves both assertions. ∎

We will also use the following part of the [product
calculation](2026-12-29-204326-multiplication-of-ideals-with-two-approximation-properties.md#the-product-theorem).
Suppose s in (5) generates K(x,−) for an ideal K generated
by maps into B, and all K-maps into z lift through p within K.
Then i_b s generates IK(x,−) and every IK-map into wₓ lifts
through fₓ within IK. To see the lifting, take a composite
l k with l in I and k in K. Lift d l along f_b within I,
say d l = f_b m. Write l−fₓ m = j h. Lift h k through p
by r in K. Then l k = fₓ(m k + i_b r). This uses no
membership assumption on wₓ.

## 5. One successful round

In the [hereditary category H⁺(B)](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md#2-one-family-and-one-direction)
the objects are those x admitting x → b → z with b,z in B and
first map a left B-approximation. Keep the extensions killed
by pushing along maps to B. The injectives are B, and by
[finite type](2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md#2-the-lattice-at-one-vertex)
there are enough projectives, forming a family E of size n.
There is a hereditary arrow B → E, written E = s(B) below.

**Round lemma.** Suppose the maps at the beginning of a
round are given by a presentation ideal I from A to B.
If the round succeeds then

    H⁺(B) = Sub B,                 I_new = I [E],                 (7)

and I_new is a presentation ideal from A to E. Thus a
successful round with no change implies B is inflation-closed.

Indeed, for x in Sub B use a left B-approximation s in (5).
Step 2 of the round says exactly wₓ is in A. By §4, z is in
B, giving the first equality in (7). In particular every map
from E to z lifts through p by projectivity in H⁺(B).
The lifting holds for the ideal [B][E] within this ideal by
factoring through E and using b in B. The first map s
generates the maps out of x in [B][E] when x is in E.
The product calculation
for x in E therefore gives the left system for I[E] from
A to E. Equal size supplies both systems.

For general x in Sub B the same lifting calculation still
applies. Only the lifting through p is needed for that part,
so all I[E]-maps pass step 3. Conversely step 3 includes the
tests at x in E. By (4) for the new presentation ideal
these force membership in I[E]. This proves (7).
At equality of the ideals we have B = E by recovery in §3.
Then H⁺(B) = B since a copresentation by its injectives has
projective last term. The first equality of (7) proves the
last assertion. ∎

## 6. Why this gives the two closed ends

First, **a family passing the positive test has a directed
path to an inflation-closed family**. Start with I = [A].
The successive rounds give exactly the successive projective
families B → s(B) of §5. Each change of family strictly
decreases the ideal by (7). The computation must stop, and
the last family is inflation-closed. The negative test gives
the corresponding path from a deflation-closed family.

Here is the short existence and uniqueness proof of the
matching. Start at any deflation-closed T. Every round succeeds
since every wₓ is a deflation target from T. The preceding
argument reaches an inflation-closed U. Conversely the opposite
argument applies to every U. A deflation-closed vertex is a
source, since an arrow X → T puts X among the deflation
targets of T and the sizes are equal. An inflation-closed
vertex is a sink.

Recall the [local lattice](2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md#2-the-lattice-at-one-vertex)
at a vertex. In particular two outgoing arrows can be
completed to a square of arrows, by taking their local join.
Allow identities. A rectangular grid gives a common successor
of any two paths from one vertex. Having a common successor
is therefore transitive, by filling the rectangle on the two
paths out of the intermediate vertex. This gives common
successors throughout a component, and dually common
predecessors. Consequently a sink is unique and reachable
from everywhere, and a source is unique and reaches every
vertex. This proves the bijection without assuming the old
matching theorem, a classification by torsion classes, or
AR duality.

We must still show that the positive test passes at every
intermediate family. This matters because the poset is meant
to retain the entire component.

## 7. Moving the test past an arrow

Consider a path starting at a deflation-closed T. Write X → Y
for one arrow on the path, B for the final vertex, L = [X][Y],
and K for the product of object ideals along the remaining
segment Y → ⋯ → B, including both ends. For a segment of
length zero take [Y]. The [segment lemma](2026-12-30-153530-one-direction-of-approximation-suffices-on-a-whole-chain.md#1-the-statement)
in the opposite category gives the presentation systems (3)
for both K and LK. This lemma uses just the closed initial
vertex and the matrix bound.

Here is a division rule at arbitrary sources. For y in Y use
the first map i_y of its L-row. Then for any x in C,

    i_y h in LK    ⇒    h in K,                 h:x → y.        (8)

Indeed, for b in B take its left K-row b → y₀ → y₁.
Compose the first arrow with i_{y₀} as in (5). The composite
is a left LK-approximation of b into X. Its cone w_b lies in
X by the presentation for LK and uniqueness up to redundant
summands. We have j:y₁ → w_b. For every k:y → y₁ the map
j k extends along i_y since L is full on Yᵒᵖ × X. Thus j k h
belongs to LK, and lifts along the last map of the composite
row for b. Pullback along j gives the class of b → y₀ → y₁.
It follows that k h lifts to y₀. Now (4) gives (8).

Take x in Sub B. Follow a left B-approximation of x backwards
by the left approximations along the path, down to T. At each
Y the composite x → y generates K(x,−) and is an inflation.
Its further composite with i_y generates LK(x,−). The cone
at T belongs to T by deflation closure. Suppose we know the
cone at X belongs to X. In (5) use L in place of I and
s:x → y the indicated composite. Condition (6) is exactly
the implication supplied by (8) and generation by s.
Section 4 gives membership of the cone at Y in Y. This proves
membership all along the path.

Now take any A in the component of T. Prepend a path T → ⋯ → A
to any initial part of the rounds A → s(A) → ⋯ → B. The result
just proved says step 2 succeeds at A for that round, since the
left approximation into A is exactly the composite from x.
Induction using (7) proves that A passes. Taking opposites gives
the negative test throughout the same component, since it also
contains U. This proves the equivalence of the two finite tests
and the exact assertion about vertices.

## 8. A single test using arbitrary presentations

We already see one direction of the equivalence with (2).
Every ideal met during the positive test is a presentation
ideal. Thus (2) ensures success in every round.

For the converse we give a stronger version of (8). In
contrast to the finite procedure this uses the earlier
[calculus of all choices](2026-12-30-160108-the-order-between-the-closed-families-and-its-spaces-of-maps.md#5-all-choices-and-the-order).
Suppose A is in the component of T and U as above, and let
K be **any** presentation ideal from A to B. Let L be the
product from T to A along a path, so L is the greatest
presentation ideal for that pair. Then LK is a presentation
ideal from T to B by the product calculation, since the last
terms are in T by closure. In particular B belongs to the
component by the [one-sided order theorem](2026-12-30-235718-one-order-on-all-families-above-a-deflation-closed-family.md#1-define-the-order-before-drawing-any-graph).

For every a in A and arbitrary x in C we claim

    i_a h in LK    ⇒    h in K,                 h:x → a,         (9)

where i_a is the first map of the L-row. To use the proof
of (8) it suffices to see that in (5), applied to the K-row
b → a₀ → a₁ followed by the L-row at a₀, the map
j:a₁ → w_b belongs to L. Indeed then j k extends across i_a
for any k:a → a₁, as required there.

By the identity j p = fₓ i_{a₀} in (5) and lifting K-maps
through p within K, we have j K ⊆ LK. Write R for the path
product from B to U and D = L K R. In the notation of
[(9) and (11) of the calculus](2026-12-30-160108-the-order-between-the-closed-families-and-its-spaces-of-maps.md#3-the-difference-between-two-choices),
K R = R_A(D). Hence j R_A(D) ⊆ D, which lies in the greatest
choice from T to U. The cited implication (9) of that note
gives j in L, proving our (9). The point of the argument is
that the source x of h may be outside B.

Given any x in Sub B take its left K-approximation s:x → a
by composing a left B-approximation with the K-row. Its
further composite i_a s is an inflation into T, with cone
in T by deflation closure. Since i_a s generates LK(x,−),
(9) gives (6) for L and this s. Apply §4 to conclude that
the cone of s belongs to A. This is (2) for K. Thus (2),
its opposite, and the two tests of §2 are all equivalent.

## 9. The order as factorization of ideals

By [the presentation order theorem](2026-12-30-235718-one-order-on-all-families-above-a-deflation-closed-family.md)
the comparison of §1 on the set we have found is an order,
its covers are the single exchanges and its full arrows are
given by the indicated strengthening. Since the category has
finite type, the order is reachability by its covers. Every
component is a lattice by the [finite lattice theorem](2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md).
This finishes the theorem of §1.

Here is a second way to give the **entire poset** using
the computation in §2, including the comparison. At a passing
family A take the two ideals generated in C by the terminal
map spaces of the negative and positive tests respectively,
written L(A) and R(A). Set

    A ≤ B    ⇔    there is a two-sided ideal K of C with
                   L(B) = L(A) K,       R(A) = K R(B).            (10)

In fact either equation suffices. Indeed by (7), L and R
are products along the paths from the source and to the
sink. Thus they are the greatest presentation ideals for
these pairs. The [divisibility criterion](2026-12-30-235718-one-order-on-all-families-above-a-deflation-closed-family.md#3-one-order-by-divisibility-of-ideals-in-c)
gives the first equation as a criterion, including across
different components. Its opposite gives the second.
For comparable A,B the product along any path A → ⋯ → B
satisfies both equations, by concatenation.

Consequently A determines a factorization

    L(A) R(A) = J.

The product J is constant on a component and determines it.
Indeed the targets of deflations in J are precisely T and
the sources of inflations in J are precisely U, by (3),
factorization through both families and cancellation. The
two extremes of these factorizations are

    ([T], J)                and                (J, [U]).

For (10) the extent of the order can also be seen without
a classification. The two equations compose, and comparisons
in both directions force equality of the two ideals at A
and B by inclusion. The common L determines its deflation
targets T, and the recovery in §3 at T determines the family
itself. At fixed size equalities here are equalities of
ideals of the single original category.

## 10. Two small checks

**An interior vertex.** For right modules on 1 → 2 → 3,
let Aᵣ omit the simple r from the six indecomposables.
Use ij for the interval from i to j. The component is

    A₃ < A₂ < A₁.

At A₂, the only nontrivial first positive test is the minimal
approximation 2 → 12 with cokernel 1. Thus the new maps into
A₂ are those whose composites to 1 lift through 12 → 1.
This removes precisely the maps with a nonradical component
1 → 1. Indeed 12 → 1 is right almost split. In particular
the new approximation at 1 is the zero map into zero, which
is not an inflation here. At 2 the same test remains and
the other indecomposables retain their identity maps. The
positive test stabilizes. The negative test is the reflection
of this calculation at vertex 2. The family passes both
although 12 has submodule 2 and 23 has quotient 2.

**Why another round is needed.** For right modules on
1 ⇄ 2 with both paths of length two zero put A = add(1,P₁,P₂)
where Pᵢ has top i. The only other indecomposable is 2,
as is seen by splitting the two vector spaces along images
and kernels of the arrows. The first positive test at 2 uses

    2 → P₁ → 1.

This is a left approximation, since the only nonzero maps
from 2 to the three types in A land in the socle of P₁.
The other three tests split. The next rule requires lifting
through P₁ → 1, so it removes the identity of 1. At 1 the
remaining maps into A are generated by the socle inclusion
1 → P₂. Its cokernel is 2, which is missing from A. Thus A
fails at the second round. Indeed the two families obtained
by omitting 1 or 2 admit arrows in both directions. The
ordinary approximation condition alone would retain both.

## Canonical implications

For finite-type extriangulated categories there is a single
self-dual poset on the original families, defined before any
graph or choice of a closed family. Its elements can be
recognized inside one family by a finite sequence of
approximation and lifting tests. Equivalently the rule is
closure under (2) for all rigid presentations. Either test
alone gives the same vertex set as its opposite. The terminal
ideals give the factorization order (10). The proof of the
bijection in §§3–6 is independent of the previous matching
theorems.
