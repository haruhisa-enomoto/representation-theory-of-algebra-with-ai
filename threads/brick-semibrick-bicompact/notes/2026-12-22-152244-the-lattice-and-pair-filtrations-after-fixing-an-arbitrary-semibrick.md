# The lattice and pair filtrations after fixing an arbitrary semibrick

Date: 2026-12-22T15:22:44+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional over any field and J=[a,b]
an interval of tors A. Fix **any** semibrick S in H=b∩a^⊥.
No finiteness assumption on S or approximation property
is required. Put

    W=Filt S,          E=H∩{}^⊥W∩W^⊥.

Use finite modules throughout. Consider the set C of wide
intervals [u_x,s_x]⊆J of category W, ordered by inclusion on
the upper endpoints. Thus s_x∩u_x^⊥=W. This generalizes
the [completion lattice](2026-12-22-031924-completion-lattices-and-a-brauer-thrall-test-for-mixed-semibrick-pairs.md)
and its [description by a smaller algebra](2026-12-22-032358-the-completion-lattice-as-a-torsion-interval-in-smaller-rank.md)
for a left finite semibrick. In the present generality we
will need only E with its Hom relation.

## The lattice

C is a complete lattice. Both endpoint maps preserve and
reflect order, and preserve nonempty joins and meets. The
lattice is canonically the lattice of pairs of classes in
E each the Hom-perpendicular of the other inside E, ordered
by inclusion on the first side. The formulas are

    x ↦ (E∩s_x,E∩s_x^⊥) = (E∩u_x,E∩u_x^⊥),
    (T,F) ↦ s_x=a∨tors(S∪T).

It suffices to use just the bricks of E in this assertion.
An interval [x,y] of C is the same construction in [u_x,s_y]
with S unchanged. The new E is u_y∩s_x^⊥. A cover x⋖y
is characterized by there being exactly **one** brick B
in this intersection. The labels are all the bricks of E.

Here are details. One has

    u_x=s_x∩{}^⊥S,                 s_x=u_x∨tors S.

Indeed divide members of s_x by their u_x-radicals. Conversely
s∈J is an upper endpoint iff s contains S and every nonzero
map from an object of s to a member of S is epic with kernel
in s. Necessity follows by the same division, using simplicity
in W and wideness. For sufficiency use u=s∩{}^⊥S. Every
nonzero member of s∩u^⊥ maps nontrivially to some member
of S and the kernel stays in s∩u^⊥. This gives W by induction.
The test passes to intersections and joins by filtering, as
in the [pair theorem](2026-12-22-050922-pair-filtrations-and-forcing-in-every-torsion-interval.md).
In particular a∨tors S is the minimum upper endpoint. Duality
gives the assertion on lower endpoints and the interval
assertion follows from the formulas.

The two displayed pairs agree since Hom(W,E)=0=Hom(E,W).
For M∈E outside s_x, its nonzero s_x-free quotient is in
E∩s_x^⊥. For M∈E outside u_x^⊥, its nonzero u_x-radical
is in E∩u_x. The first and second components are therefore
mutual perpendiculars. For the reverse construction the
formula for s_x passes the positive simple test, contains
T and has F in its right perpendicular. This proves the
recovery of both sides. In these arguments the nonzero
quotient can be further mapped nontrivially to a brick
of the same class by taking images of endomorphisms. Dually
a brick there maps nontrivially to the nonzero radical.

To see that upper endpoints are determined even on the
bricks, let y,x∈C with y≰x. Choose M∈u_y outside s_x
by the endpoint formulas. Its nonzero s_x-free quotient
belongs to u_y∩s_x^⊥. This class is closed under images,
hence contains a brick and that brick belongs to E. This
also proves the claimed recovery if using bricks alone.

If x⋖y, each brick B of u_y∩s_x^⊥ satisfies

    s_y=s_x∨tors B

by the positive simple test. Hence for any other brick D in
that intersection we have Hom(B,D)≠0, and likewise in the
other direction. Use for B one of shortest length in the
intersection. A nonzero map from it to D is monic and one
back to B epic, by image closure and minimality. Composing
on D forces D≅B. Conversely for any intermediate z with
x<z<y both smaller intervals would contribute a brick,
necessarily different since one is in u_z and the other
in s_z^⊥. This proves the cover test.

## Occurrences and contraction

For any semibrick T of E there is a wide subinterval
[l,h] of J of category Y=Filt(S∪T). Take h=a∨tors(S∪T)
and l=h∩{}^⊥(S∪T) by the same simple test. By the
[wide interval correspondence of Asai–Pfeifer, source
lines 745–759](https://arxiv.org/abs/1905.01148v2)
one can work inside tors Y. The occurrences of W in this
interval are exactly the same as those in tors Y, using
intersection with Y for the upper and lower endpoints.
Indeed the category between two endpoints in [l,h] lies
in Y, and testing maps from the lower one to this category
only needs its free quotients by l. These occurrences form
an interval in C, with extremes given inside Y by upper
endpoints W,Y since W is Serre there. The associated E
for this interval consists of objects of Y orthogonal to
W on both sides.

For T={B} the only brick of this last class is B. Indeed a
nonzero object has a simple subobject and quotient in Y,
both necessarily B, so if a brick it is B. This proves
occurrence of every label. Conversely any cover x⋖y with
label B has

    s_y∩u_x^⊥=Filt(S∪{B})

by s_y=u_x∨tors(S,B) and the same simple test. Its two
upper endpoints in this latter category are W and the top.

For any ordinary congruence of tors A, contraction of these
two upper endpoints is equivalent to contraction of an
ordinary B-cover. In tors Y for T={B} the join of W with
Filt B is the top, and the meet is zero. Use these two
operations and the ordinary labelling of 0⋖Filt B. All
ordinary occurrences of B are forcing-equivalent by the
[ordinary pair theorem](2026-12-22-050922-pair-filtrations-and-forcing-in-every-torsion-interval.md).
Thus forcing between C-edges implies forcing of the same
labels in tors A by restricting congruences. In particular
mutual forcing implies equality of labels.

Conversely all the C-edges of a single label B force each
other **in C**. Write j for the point with upper endpoint
a∨tors(S,B). It has a greatest proper predecessor j_*.
In fact in the occurrence above with T={B} the lower
C-point has upper endpoint l∨tors S, and this is j_*.
For z<j we have B∉s_z. Every map from s_z to B is zero
by the positive simple test at j. Thus u_z⊆l, as required.
If x⋖y has label B, then x∨j=y, j∧x=j_* since j_*≤x
by the same formula (use l⊆u_x, as proved just below).
It follows that this edge is congruence-equivalent to
j_*⋖j. To check l⊆u_x, recall that
s_y∩u_x^⊥=Filt(S,B). A member of l belongs to s_y
and has no maps to S,B. Its free quotient by u_x must
be zero.

## Forcing after fixing S

The following orders on bricks of E agree.

* Forcing of C-edges by ordinary congruences.
* The transitive closure of B→D when D is a brick of E
  filtered by S∪T for a semibrick T of E, with B∈T used.
* The same closure using just |T|=2, allowing equality
  in the resulting order.

One can equivalently test complete congruences, or only
continuous complete finite quotients for the subspace
topology on upper endpoints. Strict forcing increases
length and endolength and each label has finitely many
predecessors, by the implication to forcing in tors A and
[Claim 210](2026-12-22-045906-automatic-continuity-of-torsion-lattice-quotients-over-every-field.md).

For the filtration implication use the interval in tors Y
constructed for T. Work in its lattice of W-occurrences.
Contract the edge from W to Filt(S,B), using upper endpoints.
Joining with V=Filt(S∪(T∖{B})) identifies V and Y. Thus
every upper endpoint is identified with its intersection
with V. An edge of label D outside V has the same
intersection at both ends. Otherwise the two intersections
would have a brick of V by the cover test. Explicitly, for upper
endpoints p<q the new brick belongs to q∩V∩{}^⊥W and receives no
maps from p∩V. Any map from p has image in p∩V, so
also vanishes. This contradicts D∉V. There is a D-edge
in this interval by the occurrence result. This proves
the implication, including infinite T.

For the reverse implication use the marking and lifting
argument of the [ordinary pair theorem](2026-12-22-050922-pair-filtrations-and-forcing-in-every-torsion-interval.md#two-finite-lattice-observations).
We detail the inputs. Restrict a complete finite quotient
of tors A to C and its image. It remains complete. The
finite covers carry well-defined labels from lifts by
the common-endpoint lifting argument, since mutually
forcing edges have equal labels. Mark the finite covers
whose labels belong to any set closed upwards for the
third rule. Two different covers of x in C, with labels
B,D, satisfy

    s_{y∨z}∩u_x^⊥ = Filt(S,B,D)         (x⋖y, x⋖z).

Indeed every proper quotient of D belongs to u_x.
Otherwise its nonzero u_x-free quotient would be a proper
quotient of D in Filt(S,D), where D is simple. Hence a
nonzero map B→D would put D in s_y, using its image and
the quotient by it. This would give z≤y. Thus B,D are
Hom-orthogonal and the assertion follows from the simple
test applied to the join. The dual argument applies at a
common upper endpoint.

After lifting two covers at a common lower endpoint, each
finite edge on the side [q(z),q(y)∨q(z)] lifts inside
[z,y∨z]. Its label belongs to Filt(S,B,D) and cannot
be D. Hence it uses B, since D is the only brick
orthogonal to W on both sides in Filt(S,D). The upper
marking rule follows if B is marked. Duality gives the
other rule. Thus marked-path equivalence is a congruence
contracting exactly the marked edges.

If B cannot reach D by such pairs, take the set reachable
from B, including B. Start with a continuous complete
finite quotient of tors A retaining membership of D by
[finite observation](2026-12-22-045906-automatic-continuity-of-torsion-lattice-quotients-over-every-field.md#keeping-one-brick-in-a-small-quotient).
It separates the ends of any D-edge of C. Apply the marking
argument to the restriction. This gives a continuous
complete finite quotient of C retaining D and contracting B.
This finishes the proof of the three orders.

## Bricks at every cut

A brick B of E is minimal in this order iff for every x∈C

    B∈s_x   or   B∈u_x^⊥.                                         (1)

Equivalently it occurs on every maximal chain in C. Indeed
under (1) membership of B on the upper endpoints is a
complete lattice map to the two-element chain, by the
endpoint formulas on both sides. The usual supremum and
infimum argument on any maximal chain gives a cover of
label B. This map contracts every edge of a different
label, proving minimality. Any chain through an x failing
(1) misses B.

For a minimal B start with a finite quotient retaining B
and mark every other label. This is allowed by minimality.
The resulting complete finite quotient has a single edge.
Indeed two covers at a common endpoint would lift to
different labels by the join formula. Two consecutive
edges are impossible as well. Lift the first ending at
the least point of the common fiber, and the second starting
at its greatest point. Then B belongs to the upper endpoint
at that least point, and receives no maps from the upper
endpoint at the greatest. This proves the assertion.
Both fibers have extrema, so the same supremum and infimum
argument gives a B-edge on each maximal chain.

Consequently **every** brick B failing (1) at some x
has a filtration by

    S∪{P,N}

where P,N are two smaller Hom-orthogonal bricks in E
and both occur. Take a final strict pair step. A brick
using only S and one other type would equal that type
by the top and socle argument above, so both are used.
One can iterate the construction within E, terminating
at labels satisfying (1). The intermediate factors in
S need no further step.
