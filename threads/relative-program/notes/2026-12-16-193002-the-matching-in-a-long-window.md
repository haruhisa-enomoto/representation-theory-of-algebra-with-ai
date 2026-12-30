# The matching in a long window

Date: 2026-12-16T19:30:02+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. A finite-window theorem

Use arbitrary [graded mesh data](2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md), including
infinite arrow series at I × P. Let D be a period-one omission
mask passing the left sign test. On the integer lift this
is precisely a left greedy mask. Use the
[sign matching](2026-12-16-192601-paths-from-the-boundary-and-paths-from-infinity.md#5-a-bijection-for-all-the-signs)
with paths from infinity. Write

    n = number of labels,
    w = max(1, sum of the degrees of the translation pairs),
    r = (6n + 6)w,           R = (2nw + 2)r.

**Theorem.** Cut out any finite window in the total order
and apply ordinary finite boundary recursion to the restricted
mask, using just the boundaries of the window. Throughout
the window at distance at least R in height from both ends,

* the right greedy answer is the periodic sign answer,
* the finite recursive matches agree with the periodic matches,
  for every start or end in this interior.

In particular the sign recursion always gives the
[middle-sorting bijection](../../op-invariance/notes/2026-12-16-190459-periodic-coxeter-sorting-without-a-finiteness-condition.md).
Here the assertion includes an explicit, deliberately loose
polynomial bound. It uses no wall or parabolic finiteness
assumption. For the ordinary boundary recursion without paths
from infinity the analogous identification is false in general,
even for a four-vertex mesh with finite translation chains,
as seen in [the example](2026-12-16-192601-paths-from-the-boundary-and-paths-from-infinity.md#6-the-two-bijections-really-differ).
With a finite Hom realization the two problems coincide.

One can also group any number of heights into one period and
apply the theorem with the resulting labels. In detail, for a
mask of period m replace each label by its copies at residues
modulo m, keeping the actual positive increments as degrees
and sending each arrow and pair to the corresponding residue.
The lift is a disjoint union of m copies of the original, indexed
by residue minus height. Finite and periodic matching run
componentwise, so the same conclusion holds. Alternatively the
proof works directly with counts and degrees over a period.

## 2. Width across a cut

In an ordered triangular mesh, count the pairs crossing a cut.
This number cannot increase under a principal restriction or
under elimination of omissions U passing both sign tests.
This has a short matrix proof. Write C for the Schur complement
on B. Use the row k_a and column h_y of
[two-endpoint rigidity](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#5-rigidity-of-a-positive-coefficient)
for each new crossing pair a to y. They are extensions of the
individual basis vectors on B, supported on old matched rows
and columns respectively. The row k_a K and the column K h_y
are zero on U. For **any** crossing start a and crossing end y
in the new mesh,

    C_ay = k_a K h_y
         = (past part of k_a) K (future part of h_y).                (1)

Indeed we can first drop the future part of k_a against K h_y
and the past part of h_y against k_a K, independently. Their
mutual term vanishes by triangularity. In (1) only starts of
old crossing pairs and ends of old crossing pairs can contribute
by the pair rule. But the displayed submatrix of C is invertible.
After identifying the new ends with their starts it is the
transpose of the triangular matrix on those starts. This
proves the assertion.

For a periodic mesh, at a cut between two heights the number
is exactly the sum of the pair degrees. Thus at every stage
on the periodic side, including after any eliminations and
principal steps, every pair spans at most w. This works even
if some arrow sizes are unbounded in degree. For comparison
see [simultaneous reflection](2026-12-16-130743-simultaneous-reflection-of-defects-over-the-residue-division-rings.md) and the stronger
categorical [embedding of slices](2026-12-16-130949-exact-embeddings-of-hereditary-slices-under-mesh-restriction.md).

## 3. Removing all the stationary positions first

Let J be the finite window. The finite right answer on J is
the right greedy expression for the product on its left
omissions. Indeed it passes the right sign test, and the
matching gives equal products, by
[restriction and transport](2026-12-16-104941-what-the-reflections-remember-about-restriction.md#5-a-matching-with-a-product-identity-on-every-interval).
Here one uses all the finite matches, with the original colours
restricted to J. The two sign arguments in
[§4 there](2026-12-16-104941-what-the-reflections-remember-about-restriction.md#4-the-two-sign-tests-give-the-two-sorted-words)
work in these colours. In particular no hypothesis on the
parabolic subgroup at infinity is used.

First eliminate the periodic stationary omissions U, that is,
the complement of the sign hull of the given kept set. Do the
same with U ∩ J on the finite side. This leaves all matches
unchanged on either side, with just the fixed positions U
set aside. Indeed U ∩ J passes both tests in J. It lies inside
the largest such submask of D ∩ J. The remaining part of
that largest submask is the corresponding largest submask
after elimination, by the
[block formulas](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#6-why-the-recursion-is-reversible).
Eliminations compose. This proves the assertion on the finite
side. On the periodic side the new input F = D ∖ U has full
sign hull, hence full ordinary hull and the ordinary matching
by [the full hull criterion](2026-12-16-192601-paths-from-the-boundary-and-paths-from-infinity.md#4-the-determinant-and-the-full-hull)
and the sign construction.

The resulting finite problem is the window restriction of
the new periodic one. All inverse and Schur entries are local
to the interval between their two indices, by triangularity.
Write C for this first periodic Schur complement. Crucially,

    (C_FF)⁻¹ has degree at most w.                                   (2)

Indeed F avoids I_C. The determinant is one by the full hull
criterion, the entries in each row have degrees bounded by the
span of its pair, and their row bounds sum to at most w
by §2. Use cofactors. The finite inverse is the corresponding
part of (2).

We have removed every possible source of unbounded length
on the periodic omitted set. In the rest of the proof both
sides run the ordinary recursion.

## 4. One step in the interior

During the comparison retain the original heights, and at
every finite stage measure depth as the minimum distance in
height from the two ends of the **original** J. Each height
has at most n positions. Say that the two problems agree at
depth b if they have the same positions, left selection,
and pair data there and deeper, and all entries between such
positions agree. Agreement of pair data at a position includes
the presence and location of both predecessor and successor
when defined. At the end of §3 we have agreement at depth 2w,
even if an end of J cuts a block.

At a new stage use K,D for the current matrix and left
omissions on either side. Suppose they agree at depth b and
the two triangular inverse matrices on D have width at most
w, meaning every entry across a height difference greater than
w is zero. Periodic matrices here are read on the lift.
Assume the current periodic set of labels is nonempty.

1. Let U now be the largest ordinary common omission submask
   of D on each side separately. They agree at depth b+w.
   Indeed by [the path test](2026-12-16-192601-paths-from-the-boundary-and-paths-from-infinity.md#2-finite-witnesses-and-windows)
   this is just the support of the nonzero paths through
   the specified position from a projective to an injective
   in the category on D. The inverse counts path dimensions
   there, so any such path spans at most w. Both endpoints
   are therefore in the range of agreement, and the path
   spaces agree by the interval property. For valuations
   one can make identical choices of copies and tensors on
   these intervals. The test is independent of the choices.
2. Remove U. The entries of the two Schur complements C agree
   between positions of depth at least b+w. The presence
   of pairs needs a separate argument. The inverse G_U on
   U has width at most w, by the nonnegative upper-left
   block formula for G_D. Consider a finite start a at
   depth at least b+4w, paired in C. It was already a paired
   row in K by rigidity. Hence every entry in that old row
   has span at most w by agreement with the periodic problem.
   The correcting row

       L_a = −K_aU G_U

   reaches at most 2w forward. A positive off-diagonal
   term in C_a either came from the old row or uses a positive
   term of an old row in the support of L_a, since L_a is
   nonnegative. These rows still agree in their pair data,
   so the new pair reaches at most 3w forward. In particular
   its endpoint is in the range of agreement of the Schur
   entries. It must be a periodic pair too. Every periodic
   pair starting this deep is seen on the finite side since
   its span is at most w. The argument for columns is dual.
   This proves agreement of both pair data at depth b+4w.
3. When the periodic boundary is nonempty, delete the
   injectives of C on each side, and take the remaining
   left omissions D ∖ U. No omissions are lost in deleting
   the boundary, by the full ordinary hull property.
   The two inputs for the next problem agree at depth b+5w.
   Indeed we retain precisely the pairs with both endpoints
   present. The new inverses on omissions still have width
   at most w since they are the corresponding diagonal
   subblocks of G_D, again by block inversion.

If the periodic boundary is nonempty the finite one also
exists whenever the given interior includes a whole height
in the range of agreement in step 2. We need only consider
windows having an interior as in §1. Each continuation
strictly reduces the number of periodic labels, so there
are at most n such steps. The intervention of finite
boundary effects is thus confined so far to depth less
than r. The argument applies unchanged if one of the finite
sets of omissions becomes empty, by continuing its trivial
matching recursively.

## 5. An empty periodic boundary

If there are no periodic labels left, the finite problem
has no positions at depth r. Otherwise we may stop after
step 2 with no boundary in the periodic C. The periodic
remaining omission set there is empty, by the ordinary
boundary test. The finite remaining left omissions can
be confined only to depth less than r, and therefore
number at most

    M = 2nr.

The finite right omissions after setting aside U have the
same cardinality as the finite left ones. In the finite
C each such right omission reaches an injective by a
nonzero path using just these right omissions. No such
path can start at depth at least r + M w. Indeed wherever
it is at depth at least r, it is still at a paired row
of span at most w. It can have fewer than M arrows since
it visits distinct positions. Thus it cannot reach the
boundary. This excludes both kinds of remaining endpoints
in that interior, regardless of how far some of the finite
matches may have travelled between the end regions.

Now return up the recursion. The fixed positions agree in
the indicated interior. At a nontrivial step every other
recursive match is followed by the current successor on
its end. For a given end one checks its predecessor, and
for a given start one uses the already matched recursive
end. Near the middle all such shifts are the periodic ones
of size at most w. More explicitly, for a periodic trajectory
starting or ending at depth at least R, every position on it
has depth at least R − nw ≥ r + Mw. Descending through
the steps for a given start it either becomes fixed there,
or there is no omission at the last stage. Lifting back
follows exactly the same successors. For a given end run
the predecessor tests down to a fixed position or to the
absence of a match. Thus membership as well as the individual
partners agree. This proves the theorem.

## Canonical implications

The matching itself has a finite-window meaning. For arbitrary
graded meshes it is the sign version that recovers periodic
Coxeter sorting, and an elementary quantitative bound works
also when the repeated letters have infinite parabolic group.
