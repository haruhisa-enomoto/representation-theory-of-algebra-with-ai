# Four ways to recognize an adjacent arrow

Date: 2026-12-30T21:22:20+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. The characterization

Use the [graph of hereditary subcategories](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
of an essentially small idempotent complete extriangulated category C,
Hom-finite over a commutative Artinian ring with bilinear extensions.
Its vertices are finite additive families, closed under summands
and isomorphisms. One can in particular use modules over any
finite-dimensional algebra. The ambient category may have infinitely
many indecomposables.

Start with **an arrow** A → B between distinct vertices of size n.
The following conditions are equivalent.

1. A and B share exactly n−1 indecomposable types.
2. There is just one [distinct nonsplit minimal row](2026-12-30-210808-one-exchange-as-a-relative-syzygy.md#1-the-arrows-and-the-two-approximation-sequences).
3. There is no third vertex X with A → X → B such that **every**
   map b → a with b in B and a in A factors through X.
4. In H(A,B), the only rigid families of size n are A and B.

Here H(A,B) is the hereditary category whose injectives are A
and whose projectives are B. Here and below factorization through
a family permits arbitrary finite sums in that family. Condition 3
can equivalently use the ideal equality [A][X][B] = [A][B], with
the rightmost factor applied first.

In a [finite acyclic component](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md) these conditions characterize the
**covers for reachability**. With cycles one can still use covers
in the [lattice of lifts](2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md) under its hypotheses.
In a component containing both closed ends, including in infinite
type, they characterize the covers in the
[intrinsic order](2026-12-30-160108-the-order-between-the-closed-families-and-its-spaces-of-maps.md).
In each of these situations they characterize the single exchanges
independently of how the graph is drawn.

**Proof.** The equivalence of 1 and 2 is the one-exchange
calculation. For 3 and 4 we have a more precise identity. The
families X of size n in the following two lists coincide, including
A,B.

* There are arrows A → X → B and every map from B to A
  factors through X.
* The size-n rigid families in H(A,B).

Indeed use x → a₀ → a₁ for A → X. All maps B → a₁ lift, since
they factor through X. Thus x belongs to H(A,B), by the
first-row description. Its structure uses exactly the extensions
killed by pushing to A there, so X is rigid by A → X. Conversely
the boundary theorem inside H(A,B) gives both arrows. Its rows
for X → B include b → x₀ → x₁, so injectivity of A gives the
factorization.

Now any full-size rigid family contains all projective-injectives
of H(A,B), precisely A ∩ B, by the rigid bound. With one free
summand, the only possible outgoing exchange from A keeping
this intersection is the one to B by uniqueness. Conversely,
if at least two change, apply
[existence of a single exchange](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md#4-detecting-a-missing-subobject-by-exchanging-one-summand)
at the injectives inside H(A,B). The category is strictly larger
than A since it contains B. We obtain a third full-size rigid
family. This proves 1 ⇔ 4. The global order assertions follow
from the lattice theorem and [the cover theorem with closed ends](2026-12-30-162412-moving-inside-an-interval-by-changing-one-summand.md).

## 2. Two necessary qualifications

**Do we first need an arrow?** Yes. In linear type A₃ write Aᵢ
for the family of all indecomposables except the simple i. Then

    A₃ → A₂ → A₁

is a whole component by the [one-omission theorem](2026-12-30-163321-omitting-one-indecomposable-gives-the-auslander-reiten-chains.md).
Its endpoints differ by just one summand and are comparable.
They have no direct arrow. The test for a proposed exchange
without knowing there is an arrow is (1)–(2) of the
[relative syzygy rule](2026-12-30-210808-one-exchange-as-a-relative-syzygy.md#2-fix-n1-summands).

**Can the factorization test in 3 be omitted?** In general no.
In the radical-square-zero two-cycle, the two size-three
families U and V omitting either simple have arrows in both
directions. In linear A₂ write I and P for injectives and
projectives. Use the product algebra of the two examples.
Arrows for pairs are tested componentwise, directly from the
conflations. The single exchange

    (U,I) → (U,P)

also admits the detour (U,I) → (V,I) → (U,P). Even a detour
by single exchanges exists by inserting (V,P) in the second
step. The identity on the simple in U absent from V cannot
factor through V, so this does not contradict 3. The distinction
occurs in a finite cyclic component.

## 3. How close is the sequence to an almost split sequence?

Suppose A = R ∪ {x}, B = R ∪ {y} and A → B. The minimal
exchange row is

    y → r → x,           r in R.

In the full additive category generated by A and B the two maps
are left and right almost split, respectively, **if and only if**
`End(x)/[R](x,x)` is a division ring. This is also equivalent to
the analogous condition at y.

Indeed the maps to x from R and y lift. For endomorphisms of
x the ones that lift are precisely those factoring through R.
They form a proper ideal of the local ring End(x). The right
almost split condition therefore says that this ideal contains
the radical. Test on indecomposables and then on direct sums.
The dual argument and the quotient ring isomorphism for an
exchange give the other assertion.

For example, take the [category of maps of projectives](2026-12-30-211613-simultaneous-mutation-and-the-polygons-between-exchange-sequences.md#5-every-representation-finite-algebra-occurs-in-this-way)
over k[t]/(t²). Let L be the right regular module. The exchange
from injectives to projectives has row

    (0 → L) → (L → L) → (L → 0),

with the identity in the middle. The quotient endomorphism ring
at (L → 0) is k[t]/(t²), since no nonzero square from (L → 0)
to the identity exists. Multiplication by t fails to lift.
Thus even one exchange need not be almost split on these
objects. The same example works in an ordinary module category
by using maps of arbitrary modules over k[t]/(t²), with the
pointwise exact structure. This is the module category of a
triangular matrix algebra. The row is still exact and all
the Hom tests between the indicated objects are unchanged.

## Canonical implications

Replacing precisely one indecomposable is equivalent to
indecomposability under subdivisions preserving all maps,
without any finiteness of the component. The division ring
test measures the additional almost split property on the
two families.
