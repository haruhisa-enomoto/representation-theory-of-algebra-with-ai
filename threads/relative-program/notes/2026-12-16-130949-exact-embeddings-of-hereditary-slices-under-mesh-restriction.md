# Restriction of meshes induces exact embeddings of hereditary slices

Date: 2026-12-16T13:09:49+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The construction

Work over a field k with any integral graded mesh K as in the
[dg corner theorem](2026-12-16-121503-full-subcategories-of-graded-dg-mesh-categories.md). Use the infinite lift by internal
degree and representations of finite support. All dg calculations
can be made on finite intervals as in [derived gluing](2026-12-16-123313-closure-as-exact-gluing-and-the-coxeter-group-of-a-hereditary-slice.md).
Write M for the ordinary category H⁰Γ, the path category with its
mesh relations. Modules are contravariant. A pair is a start x and
an end σx in the occurrence order. The two sides of a cut are
called past and future.

Write Z(K) for the ends of pairs crossing a fixed cut. They represent
the active colours. Killing all other vertices in M gives the
ordinary path category on Z(K). Indeed there is no pair with both
ends in Z(K). Denote the category of finite representations of
this quiver by H(K), with the cut understood. For an M-module
write π_K for reading its spaces at Z(K) and the actions of the
ordinary arrows there. This is an exact functor. Paths with
intermediate visits elsewhere need not be read.

For B closed both ways put S equal to the Schur complement. Use
the full subcategory model for S with the indicated choice of
mesh tensors and isomorphism to M restricted to B. At the fixed
cut there is a functor

    H(S) → H(K),      X ↦ π_K j_! inflate(X).                        (1)

Here inflate puts zero on the other positions of S. Induction
j_! from B to K is exact by the gluing criterion. For a simple
at w in Z(S) the induced object has support inside the interval
of its pair a → w. Its multiplicities are precisely the expanded
column h_w. Thus one can compute (1) in any interval containing
all the crossing S-pairs. Independence of any enlargement follows
also by the path description of induction on simples and exactness.
All supports and paths between two fixed occurrences are finite.

**Theorem.** Formula (1) gives a fully faithful exact functor, with
extension-closed image. It induces a fully faithful functor of bounded
derived categories. Its image is intrinsic to the big mesh and the
retained set. There is a recognition test and inverse by kernels
and cokernels (§§2–3). The construction composes with further
restrictions and boundary deletions (§4).

In particular the smaller hereditary slice itself is present in the
larger one. For split categorical input its simple objects are sent
to the two radical layers of the actual embedded defects. The
[simultaneous result over division rings](2026-12-16-130743-simultaneous-reflection-of-defects-over-the-residue-division-rings.md) does not need
any choice of presentation of the new mesh by an ordinary quiver.

## 2. Propagation from the cut

Call the positions outside B omitted. Consider the modules H obtained
by induction in (1), before applying π_K. They have the following
properties.

* Their support lies on paired ends of K. At retained positions
  it lies on Z(S). In particular H(x) = 0 at retained x in the
  past. For a retained x in the future, H(σx) = 0 when defined.
* At every omitted x there is an exact sequence

      0 → H(σx) → ⨁_{x→z} H(z) → H(x) → 0.                          (2)

  An absent successor contributes zero. Use ordinary arrows for the
  sum, with the dual components given by the mesh.

For the first assertion use the paired endpoint identity in
[mesh restriction, §5](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#5-rigidity-of-a-positive-coefficient)
on simples and then exactness. A nonzero entry at σx with x retained
requires x to be the starting position of the corresponding S-pair.
The second assertion follows from vanishing of all derived maps
from an induced object to the simple at x. Indeed apply the opposite
of [the simple resolution](2026-12-16-123313-closure-as-exact-gluing-and-the-coxeter-group-of-a-hereditary-slice.md#2-finite-windows-simples-and-serre-pairs)
to the vector-space dual. For x before the chosen interval any
nonzero H(z) on an outgoing neighbour would require its paired
predecessor strictly before x, impossible by the support intervals.
The same interval bound excludes H(σx). Thus (2) makes sense on
the entire lift, even for infinite series on unmatched entries.

We explain why a map of the restricted representations extends
uniquely. Move the cut **forward** one position x at a time.
The only new value to find is at σx if present. Every contributing
z in (2) is already present, since its predecessor is strictly
before x by rotation. The value at x is also present if x has a
predecessor and is otherwise zero. For omitted x take the induced
map on the kernel in (2). At retained x the new space is zero.
Every new arrow map commutes, since the incoming arrows to σx are
the duals of precisely the arrows in (2). If the cut loses a colour,
there is no new value to find.

Move instead **backward** across x. The only value to recover
is at x itself. Take the induced map of cokernels in (2), or use
H(x) = 0 at a retained x. This works also for an absent successor.
Again the contributing neighbours z are already present just after
x. Every arrow u → v between two possibly nonzero terms appears on
some slice, namely just before u, since the predecessor of v is
earlier than u and u itself has a predecessor. The two sweeps
therefore give a morphism of the original modules, with no choices.
Its restriction recovers the given map. The induction functor itself
is fully faithful, as is inflation on the smaller slice. This proves
full faithfulness of (1).

## 3. Recognition and extensions

There is a test on a representation of the big slice using just
the generators of M, the cut, B and the set Z(S). Do the two
sweeps of §2 on spaces.

* Forward at an omitted position use the kernel in (2), requiring
  surjectivity. If there is no successor require zero kernel.
  At a retained position use zero for the new space.
* Backward at an omitted position use the cokernel in (2), requiring
  injectivity. If there is no predecessor require zero cokernel.
  At a retained position use zero for the old space.
* Require zero at unpaired ends and on retained positions outside
  Z(S), and support inside the union of the intervals of the crossing
  S-pairs. Here an unpaired end means a position with no predecessor.

An already specified value at x without predecessor is taken as
zero in the forward test, and likewise at a missing successor in
the backward test. The support bound makes this a finite test. To
test at the outer edges one can include the predecessors of all
potentially supported paired ends as well. Farther to the left all
three terms vanish by rotation, and farther to the right by order.

These rules produce all arrows between the spaces. At a kernel step
the inclusion gives their components in the dual coordinates and at
a cokernel step the projection does so. Only the new vertex and
its new incident arrows are added. Once a value is assigned it stays
on the slice until its position passes. Equivalently, the cuts on
which a particular vertex is present form an interval, and the same
is true for an arrow with both ends present. Thus there is no
ambiguity. The mesh relations at omitted starts are built into (2).
At retained starts one endpoint is zero by the rules for the two
sweeps. This gives a module H.

Conversely (2) puts the resulting H in the left orthogonal to all
the omitted simples, by the same dual resolution. In a finite
window containing the calculation it follows by gluing that

    H ≅ j_! rH,

where r is restriction to the full subcategory on B. As rH is
supported on Z(S), it is precisely an inflation from the smaller
slice. Hence the test is necessary and sufficient. In particular
the image is independent of the choice of presentation of the
smaller mesh.

Now take a short exact sequence of representations in the big
slice with both ends in the image. Both sweeps work on the middle
term. Surjectivity or injectivity follows from the two ends in
each step, and the resulting sequence of kernels or cokernels is
again exact. All the zero conditions persist by exactness. This
proves extension closure. Full faithfulness and exactness then
give a wide image. The categories are hereditary, so the isomorphisms
on Hom and Ext¹ give derived full faithfulness.

## 4. Why taking a slice commutes with iteration

On a module H' over the smaller mesh supported on its paired ends,
one has a natural isomorphism

    π_K j_! H'  ≅  (functor (1)) π_S H'.                             (3)

For a paired end w outside Z(S) its pair interval is wholly before
or wholly after the cut. Its induced simple has zero image under
π_K, since the original paired intervals in the expansion are
contained in that interval. Thus the left side of (3) kills all
modules supported on those positions.

To get naturality, take the quotient of H' by its past submodule.
In this quotient the values on Z(S) form a submodule. Indeed if
there is an arrow u → v of S between paired ends with v active and
u in the future, rotation gives τu < τv, so u is active as well.
Here τ denotes predecessor. This proves stability under the
contravariant action of all arrows. This submodule is the inflation
of π_S H'. The other two pieces are killed as just proved. Exactness
gives (3), including on maps. The calculations may be made in
a larger finite interval containing all pair intervals of the
support.

For a principal deletion, inflation by zero sends the smaller
slice to the Serre subcategory supported on its crossing ends in
the larger slice. Restricting to the slice after inflation of a
module supported on paired ends gives this same result. In fact
each remaining paired end retains its very same predecessor and
hence the same crossing condition. At a restriction the support
on paired ends persists by the endpoint identity, so (3) can be
iterated with either boundary deletion. In particular the composite
of the embeddings can be computed by taking the whole induced
graded object back to the original lift and applying π just once.

For split extriangulated input,
[the induction theorem](2026-12-16-123313-closure-as-exact-gluing-and-the-coxeter-group-of-a-hereditary-slice.md#5-induced-simples-serre-pairs-and-actual-defects)
identifies that object on a later simple with the associated graded
of its actual embedded defect. Thus (1) gives the wide subcategories
of [the simultaneous theorem](2026-12-16-130743-simultaneous-reflection-of-defects-over-the-residue-division-rings.md), with their entire exact
functors. In the abstract integral case (1) likewise gives the
reflection subgroup embeddings by the Euler form and the root
transport formula. For example, at cuts between heights the sum
of all pair degrees cannot increase on passing to a hull. The
number is the rank of the Grothendieck group of the slice.

## Canonical implications

In the integral setting of the dg corner theorem, restriction
induces fully faithful exact functors already on the hereditary
hearts at the cuts. Slice evaluation is compatible with all
further stages on paired support. This is stronger than the
identification of the Euler forms or of the individual roots.
