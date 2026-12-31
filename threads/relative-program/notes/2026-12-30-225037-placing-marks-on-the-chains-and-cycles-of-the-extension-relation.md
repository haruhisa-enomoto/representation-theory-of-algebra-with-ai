# Placing marks on the chains and cycles of the extension relation

Date: 2026-12-30T22:50:37+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. All components from one picture

Here is a class of possibly infinite extriangulated categories
in which we can describe every arrow, every component and
both closure tests. As for the [hereditary graph](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md),
assume C essentially small, idempotent complete and Hom-finite
over a commutative Artinian ring with bilinear extensions E.
Families are full and additive, closed under isomorphism and
summands, and have finitely many indecomposable types.

Draw a diagram on the indecomposable types by

    x ⇒ y     when     E(x,y) ≠ 0.

Assume each type has **at most one outgoing and at most one
incoming** edge of this diagram, allowing loops. We do not
require enough projectives, almost split sequences, a field
or a bound on the number of types.

Call the projective-injectives P. These are exactly the
isolated types. For every diagram edge there is a canonical
nonsplit row

    y → pₓ → x,                  pₓ in add P.                    (1)

For x≠y it is almost split in C. We prove this in §2.
Allow pₓ=0.

Here is the rule for the whole graph of subcategories.

* Choose the finite subset J of P present in the families.
  It is constant on a component. Set P aside and on the
  remaining diagram retain x ⇒ y exactly when pₓ is in add J.
  We call these the enabled edges. Keep all remaining vertices,
  including newly isolated ones.
* A family with this J is a placement of finitely many marks on
  the remaining vertices, at most one at each. A directed arrow
  moves any subset of marks forward by one enabled edge each,
  provided **all their destinations were empty at the start**.
  Moving the empty subset gives the identity. The single
  exchanges move just one mark and their rows are (1).
* An undirected connected component is given by the numbers of
  marks on each of the resulting paths and cycles, including
  isolated vertices. Only finitely many numbers are nonzero.
* A family is deflation-closed exactly when all the tails of
  the enabled edges are marked. It is inflation-closed exactly
  when all their heads are marked. Include the enabled loops
  in both tests, even though a movement along a loop is impossible.

Thus the picture distinguishes failure of closure from absence
of a source or sink. For example an empty enabled loop causes
failure of both closures and contributes no moves at all.

## 2. Why (1) exists

Fix x ⇒ y. Start with any nonsplit extension of x by y. All
middle summands outside {x,y} are projective-injective. Indeed
let w be such a middle summand. For E(w,z) to be nonzero
the extension sequence would require
E(x,z) or E(y,z) nonzero. Uniqueness of the predecessor of z
would force w=x or w=y. The argument for E(z,w) is dual. This
also works with any multiplicity of either end.

In a deflation onto x as above, replace all copies of x in
the source by the same deflation, and compose. Repeat until
the entries from copies of x vanish, by radical nilpotence of
End(x). Cancel zero components and minimize. This gives a
deflation onto x from a sum of projective-injectives and,
if distinct from x, copies of y. Append a right approximation
by copies of y when x≠y and minimize again. The resulting
deflation r → x is still nonsplit, with no x in its source.
Its first term is a nonempty sum of y's, by the support
hypothesis and right minimality. A summand on which the
extension vanishes would split off the middle term.

We show r has no y summand if x≠y. Write i:yᵈ → r and g:r → x.
Any map j:yᵈ → r satisfies

    j = h i + i k

for endomorphisms h,k. Indeed g j extends over i since E(x,x)=0.
The extension r → x lifts through g since r is a sum of
projective-injectives and copies of y. Subtract and use the
weak kernel property. But i is radical by right minimality.
Taking a j with an identity entry would give a contradiction.

Now r is projective-injective. The map i is a minimal left
approximation by projective-injectives, by injectivity and
since x has no such summand. A minimal approximation of yᵈ
is the sum of d copies of the minimal one at y, so d=1 by
indecomposability of the nonzero third term. This applies
to a loop too. The last map is the minimal right approximation
by projective-injectives, proving uniqueness of (1).

For completeness, in the off-diagonal case the canonical row
is almost split. Use an overline for maps modulo [P].
The row gives

    E(x,y) ≅ End(x) / [P](x,x) = Γ,        C̅(y,x)=0.

Here the last assertion uses E(x,x)=0. Suppose Γ has a nonzero
radical element u. Pull (1) back by a representative, obtaining
a nonsplit row y → m → x with m a sum of copies of x,y and
projective-injectives. In the exact segment

    C̅(x,y) → C̅(x,m) → Γ → E(x,y)

the last map is left multiplication by u under the displayed
identification. Exactness after dividing out [P] holds since
a composite to x through a projective-injective can be lifted
through m using that same object. The first map has zero
components to all the copies of x in m by C̅(y,x)=0. Thus
on the corresponding summands Γᵃ the map to Γ is injective.
Its entries are radical by nonsplitting. This forces a=0,
by nilpotence of the radical, multiplying on the right by
a nonzero element in its last nonzero power. All remaining
summands map to zero in Γ. This contradicts the nonzero
kernel of multiplication by u. Hence Γ is a division ring.
The argument is dual on y. Every non-retraction to x from
an indecomposable now lifts through pₓ, by the division
property for x itself and the support hypothesis otherwise.
Dually one has the left almost split property.

## 3. The rules for arrows and closures

A member of P cannot enter or leave in an arrow since the
corresponding row would split. For a single exchange the
middle term is projective-injective by the first paragraph
of §2 since it has neither end as a summand. Thus it is
exactly (1). Conversely an enabled edge with marked tail
and empty head gives an exchange. The two Hom tests hold
by the support hypothesis, since the starting family omits
the head and the resulting family omits the tail.

In fact the [fixed-middle argument](2026-12-30-224901-when-pairs-of-mutations-commute-acyclicity-gives-a-distributive-lattice.md#5-when-every-exchange-uses-only-permanently-fixed-summands)
shows every arrow is a simultaneous mutation with Boolean
local interval. All exchanges have fixed middle terms on the
component. The outgoing choices are precisely these enabled
steps to initially vacant destinations. This proves the
rule for arbitrary arrows.

If the source of a deflation belongs to the family, each
indecomposable summand of its target is also a deflation
target from the family. Consider a missing summand x. A
deflation onto x from the family can be minimized and is
nonsplit, so its first term is a sum of copies of the unique
y with x ⇒ y. Its middle terms are in J or are copies of y,
by §2 and absence of x. In the construction of (1) from
this deflation no projective-injective summand need be added.
Only copies of y need possibly be appended. Hence pₓ belongs
to add J. Conversely if this holds, (1) itself gives x as a
deflation target. This proves the tail test, and the head
test follows by duality.

## 4. Orders, cycles and the two ends

A diagram with in- and out-degrees at most one consists of
oriented paths and cycles, allowing paths infinite on either
or both sides. Take a path with k marks and number the sites
by consecutive integers increasing along the arrows. Write
the positions as

    p₁ < p₂ < … < pₖ.

Reachability here is exactly coordinatewise comparison.
To reach a larger tuple, first move the last mark to its
new site, then the previous one, and so on. This also
shows undirected connectivity, since coordinatewise minimum
and maximum of any two tuples are still allowed. The order
is a locally finite distributive lattice.

On a cycle of length t with 0 < k < t use increasing integer
lifts of the positions with

    p₁ < … < pₖ < p₁+t.

A change of first mark replaces this tuple by
(p₂,…,pₖ,p₁+t). The lifts again have coordinatewise order,
meet and join. To move to a larger tuple, choose any mark
still short of its target. If blocked by the next mark,
the latter is short of its target as well, using the periodic
convention at the last mark. Some such mark can move since
k<t. Repetition proves the order assertion. Each movement
upstairs projects to the prescribed movement on the cycle,
and vice versa after choosing a lift. Shifting any target
lift up by a large multiple of t makes it reachable. Thus
all configurations on a partially occupied cycle are
mutually reachable. A full or empty cycle has a single
configuration.

Take the product over components of the diagram, leaving
all empty factors fixed. Only finitely many factors can
vary. This proves the connectedness rule and gives the
following conclusions.

* The component of families is acyclic iff no cycle is
  partially occupied. In this case the path lattices above
  give its reachability lattice. Even in the cyclic case,
  identifying mutually reachable vertices leaves precisely
  the product of these path lattices.
* A source exists iff there is no partially occupied cycle
  and every occupied path has a first site. It is unique,
  with each path packed from that end. The sink criterion is
  dual.
* A closed end exists iff both exist. Every enabled cycle
  must be full and every enabled path with t sites must
  have at least t−1 marks. An infinite path is impossible
  for a closed end since there are only finitely many marks
  in total. Apply the tail and head tests. If the conditions
  hold, the component is a finite product of chains. Each
  path with one vacancy moves that vacancy backwards from
  the last site to the first, going from the deflation-closed
  source to the inflation-closed sink.

## 5. Examples

For modules over an oriented path or cycle with all length-two
paths zero, the only non-simple indecomposables are the
length-two projectives, which are injective too. This follows
by splitting each arrow kernel into the preceding image and
a complement and choosing a complement to the kernel. Use
the length-two rows to compute E. For the simple modules one
has the corresponding oriented path or cycle in the extension
diagram, and each edge requires its length-two middle term.
In an oriented finite line with at least two vertices the
simple at the source is injective and the one at the sink is
projective. Neither is projective-injective.

For an infinite example take Dᵇ(k) with the usual triangles
over any field. All indecomposables are k[i], i in ℤ, by
splitting finite complexes of vector spaces. The only edges
are i ⇒ i−1, with zero middle term. The component at every
positive finite size is the lattice of increasing tuples on
a two-sided infinite line. It has no source, no sink and no
closed family. The extension-closed subcategory on i ≥ 0
has a sink at each positive size, but still no closed family.
This also shows why the tests for extrema and for closure
should be distinguished in an infinite extriangulated category.

## Canonical implications

Under the single-partner hypothesis on the ambient extensions
one obtains the whole graph at every finite size from the
canonical rows (1). The exchange rule, reachability, sources,
sinks, closed vertices and directed cycles are given explicitly
on paths and cycles, with no finiteness hypothesis on C.
