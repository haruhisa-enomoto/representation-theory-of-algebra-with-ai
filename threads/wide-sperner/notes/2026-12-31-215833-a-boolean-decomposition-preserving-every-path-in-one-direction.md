# A Boolean decomposition preserving every path in one direction

Date: 2026-12-31T21:58:33+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

For an arbitrarily oriented path H on 1,…,h call a path used if
it acts nontrivially on a simple object of the wide subcategory
in question. Consider only paths of positive length.

**Theorem.** Over any field there is a symmetric Boolean decomposition
of wide(kH) on which the set of used leftward paths is constant on
each piece. Another choice works for rightward paths. Hence the
same decomposition restricts to all quotients killing paths in the
specified direction, and to differences between nested such lists.
In particular for alternating paths we can prescribe the exact
usage of the arrows of one parity.

The doubled-line argument of [Claim 56](2026-12-23-001229-quotients-of-a-doubled-line-and-successive-sign-choices.md)
requires a full directed path in the quiver. Here the orientation
can change arbitrarily often. We use the noncrossing recursion of
[Claim 54](2026-12-22-233601-attaching-a-type-a-path-at-a-sink-or-source.md)
with a choice of first point at each stage.


## One side of a polygon

Place N=h+1 labels on a polygon. The upper side goes from 1
through all internal j with arrow j−1→j in increasing order to N.
The lower side goes from 1 through the other internal labels in
increasing order to N. By [the interval model](2026-12-22-233601-attaching-a-type-a-path-at-a-sink-or-source.md#2-an-interval-model-for-the-marked-path),
wides are noncrossing partitions in refinement order. Each pair
a<b of consecutive **numerical** labels within one block gives
a simple object, the thin interval [a,b). Rank is N minus block
count. The endpoint and filtration arguments there work over any field.

For each nonempty numerical interval I of internal lower labels
record the test

    some block avoids I and contains a label below I and one above I.   (1)

Exactly these blocks have a consecutive pair spanning I.
For I=[u,v] this records use of the path v→v−1→…→u−1.

We prove by induction an SBD preserving any collection of tests (1).
The statement includes all smaller polygons with a linear numbering
and two monotone sides. A test with an empty lower or upper range is
constant false and may be dropped. With no tests use the ordinary
Simion–Ullman decomposition as recalled in Claim 54.

Arrange that the second label lies on the lower side. Indeed, before
the smallest tested label c all labels form a single cyclic interval,
with c immediately next to it on the lower side. Their order among
themselves is immaterial to every test. If there are at least two,
read them from the neighbor of c backwards along this interval.
Give that neighbor number 2, the next point number 1 and the
remaining points numbers 3,…,c−1 in that order. The latter points
are on the upper side. If c=2 nothing need be done.


Pair the partitions with 1 a singleton with those joining 1 to
the block of 2. This is the product of the smaller polygon with
a two-element chain. Tests containing 2 are false in both cases.
For all others 1 and 2 are both below I, so deletion of 1 leaves
exactly the same test on the smaller polygon.

Otherwise traverse from 1 along the lower side, continuing back on
the upper side, and let j be the first further point in its block.
In particular j≠2. The sector strictly between 1 and j in this
traversal is nonempty and partitions independently by noncrossing.
On the remaining polygon identify 1 with j, keeping the label j.
This is an ordinary product in refinement order with a shift of
one in rank. If the two factors have a and b points then a+b=N−1,
so the shifted center is (N−1)/2. Both polygons inherit two monotone
sides in the surviving numerical order.

If j belongs to the lower side, including the endpoint N, the open
sector consists of lower points strictly below j. Check every I.

* If max I<j the test is true by the block containing 1 and j,
  since none of the intervening labels in the traversal can belong
  to that block.
* If min I>j retain I in the remaining polygon. No sector block
  can witness the test, and j replaces 1 on the low side.
* If j∈I retain the terminal interval from j through max I on
  the remaining polygon. All earlier members of I have been removed.
  The distinguished block is excluded both before and after contraction,
  and no block of the open sector can witness the test. The low side
  in the remaining polygon may now be empty.


If j is an internal upper label, the open sector contains all
internal lower points and all labels above j. No I can straddle
j. For max I<j the test is again true by the distinguished block.
For min I>j only an open-sector block can witness the test, since
all labels outside that sector are at most j. Retain exactly the
same I in that polygon. This covers all cases.

Delete any constant tests and renumber in order. Every surviving test
is still a numerical interval of internal lower points in the relevant
polygon. Indeed a subpolygon inherits the original two boundary
chains after possibly moving its smallest and largest points to
the ends. Induction, taking products of Boolean pieces in the two
polygons, completes the proof.

## Quotients and attachments

Inflation identifies the wides of a quotient with the lists of
semibricks killed by its ideal. This is a statement about the lists.
Inclusion is tested by filtrations of one list by the other, and
every subquotient in such a filtration of an inflated module is
again inflated. Thus the order on the lists is induced. If the
ideal is generated by leftward paths, the test is exactly nonuse
of those paths. Selecting whole Boolean pieces proves all assertions,
including for rightward paths by reversing the numbering.


The attachment theorem of Claim 54 now permits a path quotient in
place of its hereditary path whenever the common vertex i is an
endpoint of that path and the path relations point the same way as
the incident edge. Indeed use of i by a nonsimple is exactly use of
the incident arrow. Both this marked part and the deletion of i have
SBDs, with their respective centers. The splitting at i and the
two products of Claim 54 are unchanged. In particular one may join
any two such path quotients at endpoints, one a source and one a
sink, killing the composition there. The argument requires only the
stated relations on the marked side and the two smaller positive
results on the other.

The side condition on simultaneous tests cannot simply be dropped.
For 1←2→3, exact use of both arrows gives just the full thin interval
and the pair of edge intervals in ranks one and two. They are
incomparable, since the two edge intervals cannot tile the full
interval. This does not obstruct an SBD without those restrictions.
