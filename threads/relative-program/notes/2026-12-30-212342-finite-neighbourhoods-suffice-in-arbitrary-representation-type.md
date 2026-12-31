# Finite neighbourhoods suffice in arbitrary representation type

Date: 2026-12-30T21:23:42+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. How much finiteness is needed?

Assume C essentially small, idempotent complete and extriangulated,
Hom-finite over a commutative Artinian ring with bilinear extensions.
Use the [hereditary graph](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
on families of n indecomposable types. There is no assumption
on the number of indecomposables of C in this note.

* The [lattice theorem](2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md) holds for **any finite
  component**, including the two tests after n steps for
  the occurrence of closed ends.
* If each vertex in the component has finitely many incoming
  and outgoing arrows, there is still a locally finite lattice
  of lifts. The path relations, single exchanges, adjunction
  and distance formula hold. A source or a sink suffices to make
  projection an isomorphism. An infinite component need not
  supply either. The finiteness assumption here concerns all
  arrows, not just single exchanges.
* Without **any** local finiteness, the [simultaneous mutation
  construction](2026-12-30-211613-simultaneous-mutation-and-the-polygons-between-exchange-sequences.md) still gives the join in the
  local outgoing order. The interval for this join is the
  poset of functorially finite torsion classes of the same
  quotient algebra. Representation finiteness of that algebra
  is no longer asserted. Under the preceding local finiteness
  hypothesis this is its whole torsion lattice, and the polygon
  theorem still applies.

For example the [Kronecker component](2026-12-30-162412-moving-inside-an-interval-by-changing-one-summand.md#3-a-component-where-the-cover-graph-is-disconnected)
between injectives and projectives has infinitely many outgoing
arrows from its source. Its two single exchanges there have
a join but there are two infinite chains of covers instead of
a finite polygon. One cannot recover that component by taking
finite paths of single exchanges.

## 2. One-sided hereditary categories

Put H = H⁺(A), with extensions E and injectives A, as in
[the local lattice argument](2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md#2-the-lattice-at-one-vertex).
We use just its length-one injective copresentations. The
outgoing neighbours are exactly its full-size rigid families.
For such an X the boundary theorem in H gives

    Q_H X = {z in H | E(X,z)=0} = H(A,X),                         (1)

with the restricted extensions. In fact H(A,X) is given by
the middle expression and has enough projectives X. Conversely
a deflation from X has target in that expression by heredity.
Thus X ≤ Y defined by E(Y,X)=0 is inclusion of the classes (1),
and X is recovered as the projectives in (1).

We also have

    G_X = {z in H | E(z,X)=0}
        = {z in H | z → x → c is a conflation with x,c in X}.   (2)

To see the forward inclusion, choose z → a → a′ with both
later terms in A, then x₁ → x₀ → a in H(A,X) with the
first two terms in X. The inflation lifts through x₀ by the
vanishing. This lift is an inflation by cancellation. Append
a left X-approximation to get z → x → c. Relative to H we have
E(c,X)=0 by approximation and E(X,c)=0 by heredity. Likewise
E(c,c)=0 since E(c,x)=0. The rigid bound puts c in X.
Conversely use heredity and rigidity of X.

In particular G_X has the inherited structure, is hereditary
and has injectives X. If X ≤ Y, then Y lies in G_X and is
rigid there. The boundary theorem in G_X gives the arrow
X → Y with category

    H(X,Y) = {z in H | E(z,X)=0=E(Y,z)}.

It has the restricted extensions. This proves exactly the
agreement on subintervals needed in the lattice theorem,
whether or not the local orders have greatest elements. The
order on one arrow interval is always the extension-vanishing
order of its own hereditary category.

## 3. A step toward any larger class

Suppose D is full additive and summand-closed in H, contains A,
and is closed under extensions and deflation targets in H.
If X is full-size rigid in D with Q_H X strictly contained
in D, then there is a **single exchange** X → Y in H with

    Q_H X ⊊ Q_H Y ⊆ D.

Indeed take z in D outside Q_H X. Choose a universal extension
x′ → w → z with x′ in X, meaning that all extensions of z
by members of X are pushforwards of this extension. Use finite
generating sets of E(z,x) for the indecomposables x in X.
These groups have finite length by the injective copresentations
and Hom-finiteness. Then E(w,X)=0 by rigidity, and w lies in D
by extension closure. Also w does not belong to X by the choice
of z.

Now D ∩ G_X has the inherited extensions and all the
copresentations in (2) for its objects. Thus it is hereditary
with injectives X. It contains w outside X. The
[one-exchange argument](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md#4-detecting-a-missing-subobject-by-exchanging-one-summand)
inside this category supplies Y. It is rigid in H since the
structure is inherited on this extension-closed subcategory,
and belongs to G_X. Formula (1) gives the asserted inclusions.

Consequently if O(A) is finite, every D is Q_H X for some X.
Start at A, which is closed under deflation targets in H, and
repeat the step. Thus O(A) is a finite lattice since intersections
preserve the conditions on D. Taking D = H also proves that
H has enough projectives, exactly the terminal X. The same
proof works if there is no infinite succession of strict
single exchanges from A **in this local order**. In that
case every X is reached by taking D = Q_H X, and finite
branching then gives finiteness of O(A).

Apply this in both directions. The grid argument, cancellation,
finiteness of the set of prefixes of one path, and construction
of the lattice in [§§3–5 of the lattice theorem](2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md#3-comparing-paths-by-joins)
use only the finite local lattices and agreement of intervals
proved here. A fixed bound on word length gives finitely many
words at a given starting vertex by finite branching. A lift
of a sink is greatest and a lift of a source is least, so either
still implies uniqueness of lifts. For a finite component this
gives the stated dichotomy.

Finally, in a finite component with a deflation-closed T,
the unique sink U satisfies the approximation condition by
[transport from T](2026-12-30-171229-intersect-the-object-ideals-in-a-component.md#5-a-short-proof-that-the-approximation-test-propagates)
in the opposite direction. Thus H⁺(U) = Sub U, and since it
has no outgoing exchange this is just U. Both closed ends
therefore occur, and dually if one starts with an inflation-closed
vertex. The [matching criterion](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md#5-components-without-a-chosen-closed-family)
ensures the hull hypotheses, so the same n-step tests apply.

## 4. Simultaneous exchanges without a greatest outgoing arrow

Let Δz=E(−,z)|A and N=ΔH. The defect equivalence, the characterization
of presentations and the torsion property in the
[direct argument](2026-12-30-211613-simultaneous-mutation-and-the-polygons-between-exchange-sequences.md#2-a-direct-description-by-defects)
use only the copresentations with terms in A. Put V_X=Δ(Q_H X).

In full generality the outgoing order O(A) identifies under
X ↦ V_X with the functorially finite torsion classes in mod A
contained in N. One way to see this is to apply the
[chosen-map classification](2026-12-29-140057-the-least-inflation-closure-among-tilting-equivalences-over-the-hull.md#2-classifying-the-choices-from-t)
to A in H. Here A is deflation-closed with hull H, and the
defect operation vanishes because A is injective. The chosen
maps are automatically all maps, since the first term of any
presentation inflates into an injective and every map from
that term to A extends. The classification gives exactly the
outgoing neighbours. The coordinate is V_X, since the tests
M(a₁) → M(a₀) onto for the copresentations of the x in X
say E(x,z)=0 for M=Δz. Also V_X is supported precisely on
the summands of A outside X by (1). If O(A) is finite, the
argument with D in §3 applied to the inverse image under Δ
of a torsion class shows that **all** torsion classes contained
in N occur.

An atom of this order is the class of modules supported on a
single simple Sₓ in N. Indeed any nonzero torsion class there
contains such a simple and then every module supported on it.
The latter class is functorially finite, generated under sums
and quotients by a quotient of the corresponding representable.
The atoms are exactly single exchanges by the
[subdivision criterion](2026-12-30-212220-four-ways-to-recognize-an-adjacent-arrow.md#1-the-characterization)
and the agreement of intervals in §2.

For any subset of these atoms freeze the complementary R in A.
Their join exists, since mod(A/[R]) is generated by the sum
of its representables and lies inside N by the simple test.
This proves the local join assertion and the description of
its interval. The calculation of common rows in
[§3 of simultaneous mutation](2026-12-30-211613-simultaneous-mutation-and-the-polygons-between-exchange-sequences.md#3-which-rows-coincide)
uses only H(A,B) for one arrow and the same defect tests. It gives
the simultaneous approximations in arbitrary type. In particular the
minimal row count equals the number removed exactly for these
joins. When the neighbourhoods are finite the proof of the
polygon relations applies verbatim, using finiteness of each
lifted interval.

## Canonical implications

A finite component suffices for the finite lattice dichotomy
even in infinite representation type. Local finiteness of the
whole arrow relation suffices for the lattice covering and
polygon results. The relative syzygies for simultaneous choices
and the order of a single arrow need neither assumption.
