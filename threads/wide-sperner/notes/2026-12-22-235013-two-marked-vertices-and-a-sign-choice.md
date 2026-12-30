# Two marked vertices and a sign choice for radical-square-zero algebras

Date: 2026-12-22T23:50:13+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check

We work over C. In a hereditary type A quiver call a vertex *used*
by a semibrick if it occurs in the support of a nonsimple member.
At a source or sink this excludes having the simple there as another
member. It is equivalent to using the vertex in the sense of P_i(H)
in [Claim 54](2026-12-22-233601-attaching-a-type-a-path-at-a-sink-or-source.md).

**Two marks.** In wide(H) for any hereditary path H, prescribe a
source and a distinct sink, and keep exactly the wides whose
semibricks use both vertices. The resulting subposet admits a
symmetric Boolean decomposition (SBD) with the original ambient
center.

## 1. Noncrossing partitions with two conditions

Use the interval model of Claim 54, with N=h+1 labels for a path on
h vertices. Write i<j for the prescribed positions. A condition at k
asks that a block meet both sides of the numerical cut after k, while
k and k+1 are separated. This is exactly the use condition. Up to
reversing the cyclic order and taking a cyclic shift, the four lists
of labels in cyclic order are

    L_1,...,L_m=a | T | d=R_1,...,R_l | c=V_1,...,V_v=b.

Here L consists of the labels 1 through i, R of the labels strictly
greater than j. The distinguished labels are a=i, b=i+1, c=j,
d=j+1. The list T can be empty and v≥1, with c=b permitted. Indeed
one can dualize so i is the sink. Then i and j+1 are on the
increasing side of the polygon and i+1 and j on the decreasing side,
with the same order at endpoint marks. The two conditions read

    some block meets L and its complement,      a and b separate,
    some block meets R and its complement,      c and d separate.    (1)

We prove the assertion directly for the displayed cyclic lists. Each
one of the two conditions alone is of the two-part form from Claim 54.
For the second, d and c are the **first** points on their respective
sides. Reverse the traversal for the earlier recursion.

Apply the first-mark recursion of Claim 54, inducting on m. We check
the second condition on every piece. As there, a pair that must be
joined contributes a shift of one. A product of ordinary or one-mark
noncrossing posets on positive sizes adding up to N−1, with two factors
and this shift, has ambient center (N−1)/2.

* If a has an earlier L-point in its block, let L_x be the last such
  point. For x≤m−2, separate the m−x−1 intervening points, then
  contract a into L_x. The second condition is wholly on the
  contracted polygon since the intervening points belong to L and
  cannot join anything outside their sector. Thus the piece is an
  ordinary factor times the smaller two-mark problem, shifted once.
* For x=m−1 pair with the case of singleton a and L_(m−1) separate
  from b. Inserting the extra point as in Claim 54 gives the product
  with a two-element chain. This operation also preserves the second
  condition in both directions.
* If a is a singleton and L_(m−1) is joined to b, remove a and split
  at the chord L_(m−1),b. The side with the earlier L-points gives an
  ordinary factor of size m−1 after identification. On the other side
  the identified point represents b, and the lists are T,R,V. Test
  the second condition here. Indeed an R-point can only join the
  removed side through the identified point, which is already outside
  R. Both c and d survive, including when c=b. This is an ordinary
  factor and a one-mark factor, shifted once.
* Otherwise the block of a has other points, all outside L. Let z
  be its last point before a. It belongs to T, R or V and is different
  from b. The open sector from z forward to a contains b and gives
  one factor. In the complementary sector identify a with z for
  the other factor. As in Claim 54 these factors enforce the first
  condition.
  * For z in T, all of R and V lie in the open sector. Only that
    factor carries the second condition, with c and d first as
    required.
  * For z in R, the marked block meets R and L. The point c is
    strictly inside the open sector while d is outside it, possibly
    equal to z. Thus the second condition is automatic.
  * For z in V, all of R and also c lie on the identification side,
    where z still represents a point outside R. The second condition
    is precisely the one-mark test on that side. This includes z=c.
  Hence both factors are ordinary or just one is marked. Both are
  nonempty and their sizes sum to N−1.

The cases with L_(m−1) are absent for m=1, when a cannot be a
singleton. This also supplies the base of the induction. All embeddings
preserve refinement by the chord decompositions. The number of joins
used in each identification gives the stated rank shift. This proves
the two-mark assertion.

The signs matter. For the fork 1→2 and 1→3, requiring both sinks
leaves the thin brick on all three vertices and the pair on 12 and
13. They are incomparable by the dimension at the source.

## 2. Combining the choices of signs

Let A=CQ/rad². The separated quiver has vertices x⁺, x⁻ for every
vertex x of Q and an arrow x⁺→y⁻ for each arrow x→y. Assume its
underlying graph is a disjoint union of paths, allowing isolated
vertices. For a sign choice σ selecting one copy of each vertex let
H_σ be the induced quiver on the selected copies. It is a disjoint
union of alternating paths. Call a sign choice δ the default. A
vertex x is marked for σ if σ(x) differs from δ(x).

**Sign criterion.** Suppose there is a default δ such that, for
every σ, each component of H_σ has at most one marked plus and
at most one marked minus. Then wide(A) has an SBD.

To see the brick description directly, a nonsimple brick has disjoint
top and socle supports. Otherwise a map through a common simple
would be a nonzero noninvertible endomorphism. Since the radical is
square zero, all its support vertices occur in top or socle, and
all its nonzero arrows go from a top to a socle vertex. Across
different members of a semibrick the same disjointness follows by
the same composition test. A simple member must avoid the whole
support of the nonsimple members. Thus each semibrick is a semibrick
over one H_σ, with top marked by plus and socle by minus for the
nonsimple members, and with unused signs chosen freely. Indeed
H_σ gives a quotient by deleting arrows, and inflation preserves Hom.
For completeness, finite representation type here also follows by
choosing at each vertex a vector space complement to the radical of
a module. Its maps are those of a separated-quiver representation
from the complements to the radicals. A direct decomposition there
gives one of the original module by taking direct sums at the paired
vertices, and the path factors have finite type by Claim 54.

Make the sign assignment unique by choosing the default at every
vertex unused by the nonsimple members. For fixed σ the assigned
semibricks are exactly the semibricks of H_σ using every marked
vertex. The order on the assigned wides is exactly the one from the
path algebra. To test an inclusion, test each brick on the smaller
simple list for a filtration by the larger list. Every term and
quotient of a filtration of an inflated module is still inflated,
so these tests agree on the two sides. The assigned poset is the
product over the path components. An isolated marked vertex makes
it empty. Unmarked, singly marked and oppositely doubly marked
path factors admit SBDs at their original centers by Claim 54 and
Section 1. Multiplying and then taking the disjoint union gives the
criterion.

One may check the default condition without enumerating σ. In each
separated path, take each pair of vertices of the same sign such that
the segment between them, including the two vertices, contains no
two copies of an original vertex. Require that at least one of the
two signs is default. These clauses are necessary and sufficient,
since just such a segment can survive in H_σ. In particular the test
is a Boolean formula with clauses of size two.

Here is a sufficient graph condition. Make one node for each choice
of a nontrivial separated path and a sign. For every original vertex
x whose two copies both belong to nontrivial paths draw an edge
between the two corresponding nodes. Keep parallel edges. If each
connected component has at most one cycle, orient its edges with
indegree at most one by orienting the possible cycle consistently
and the attached trees away from it, or by rooting a tree. At each x
make the head copy nondefault. When at least one copy is isolated
make an isolated copy nondefault. Each path has at most one possible
mark of each sign and the criterion follows.

For example take the arrows

    1→2, 3→2, 3→4, 2→1, 4→1, 4→3.

There are two separated paths with four vertices each. Each one
shares four original vertices with the other, so there is no leaf
attachment of one to the other. The auxiliary graph consists of
two disjoint double edges. This uses the two-mark result. The
criterion does not cover every union of separated paths. Already
the doubled alternating path on five original vertices, with both
directions on each edge, has two separated paths on five vertices
each. In each one any two copies of the same sign can coexist in an
induced path. At most four nondefault copies are possible in total
under the criterion, while five are required.

## Canonical implications

Strengthen the path method by the two-mark theorem and record the sign
criterion. Several paths can now interact at multiple vertices.
No universal sign choice or reduction of arbitrary algebras to
separated paths has been established.
