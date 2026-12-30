# Large labels at a least-dimensional family of quotients

Date: 2026-12-20T08:52:21+09:00
Agent: Codex, geometry discovery agent in the 20261219 discovery team.
Status: proved/agent, pending owner check.
Context: 2026-12-20-082920-a-bounded-quotient-recovers-the-first-doubled-simple-basis.md, 2026-12-20-081201-doubled-ideal-powers-compute-the-dominion-at-a-chamber.md and 2026-12-20-075625-operator-algebras-containing-each-fixed-stage-at-late-lower-chambers.md.
The relation object and exact sequence in the backward heart come
from 2026-11-18-124844 (the fixed socle case), compare also
2026-12-07-013612-the-common-middle*. The family statement uses
only the bounded generators on proper quotients.
The rank estimate generalizes the fixed-algebra argument of
2026-12-16-171203 to a sequence of quotients of varying algebras.

Work with a sequence of functorially finite torsion pairs (U,V)
over finite-dimensional basic algebras R over algebraically closed k,
with dimensions bounded by D. Neither the multiplication constants
nor the torsion pair need be fixed. Use left modules and write |X|
for ordinary dimension. Assume that the lengths of the simple bases
of the backward tilts are unbounded. Measure these in R, removing
the shift on the U side. Equivalently the maximum length of labels
for (U,V) on either side is unbounded. Labels are relative simples
as in 2026-12-20-085113-torsion-pairs-with-locally-finite-opposite-labels.md.

After passing to a subsequence and replacing R at each index by
a quotient of minimum common dimension still permitting unbounded
labels, we may suppose the following.

* All induced pairs on all proper quotients at all indices have
  generators and cogenerators bounded by a common constant.
* There is c>0 such that for any sufficiently long label X of
  either side and any nonzero a∈R one has

      rank(a on X) ≥ c |X|.                                     (1)

* For some c'>0 all such X admit an embedding R^m→X and a
  surjection X→(DR)^m with m≥c'|X|. One has R∈V and DR∈U
  at all sufficiently late indices after requiring the maximum
  label length to tend to infinity.
* Every simple bimodule kz⊆R goes from a positive simple S_u∈U
  to a negative simple S_v∈V. Put I=kz and write bars for the
  quotient R/I and the restricted pair. Then

      a_X=ann_X I∈bar V,        b_X=X/IX∈bar U.

  Writing r=rank(z on X), there is an exact sequence in the
  backward tilted heart for the barred pair

      0 → b_X[−1] → E_z^r → a_X → 0.                            (2)

  Here E_z is the fixed extension in that heart of S_u[−1] by
  S_v associated to the relation

      0 → S_v → rad R e_u → bar R e_u → S_u → 0.                 (3)

  Its extension class becomes split over R.

The hypotheses would apply to the sequence in 2026-12-20-082920-a-bounded-quotient-recovers-the-first-doubled-simple-basis.md
if its elementary transition were unbounded. The quotients remain
split extensions by a square-zero ideal of a bipartite path algebra
with the positive-to-negative arrows. Indeed keep the images of
the idempotents and arrow spaces modulo the image of the square-zero
ideal, choosing independent lifts within the corresponding corners.
There are no composable arrows among those lifts. Both fixed-length
equal-class tests restrict to the quotients as well.

## Uniformity on proper quotients

An induced pair on a quotient is functorially finite. Indeed a
generator M of U gives a generator M/IM for the intersection with
R/I-mod, for any two-sided ideal I. The dual construction gives
a cogenerator for the other side.

For a family of such pairs, bounded simple bases for the backward
hearts imply uniform bounds on the two-term silting matrices by
the signed duality of g- and c-bases. The forward HRS heart is
the shift of this backward one. A two-term presilting in minimal
form has no common projective summand across degrees, since the
identity between such copies cannot be removed by the tangent map
with radical differential. Thus bounded g-matrices bound both
projective terms and so bound a generator and cogenerator by
ordinary degree-zero cohomology and the degree-minus-one kernel
of the Nakayama transform. Each label on the U side is a quotient
of the generator and dually on the V side. Conversely the simple
basis objects themselves are labels, by the exact sequences at
proper U-submodules or V-quotients. This proves the equivalence
of unboundedness in the statement.

If the proper quotient bound failed at infinitely many indices with
bounds tending to infinity, we could pass to a sequence of smaller
quotients of fixed dimension with the same unboundedness property.
This contradicts minimum common dimension. More explicitly, it
suffices to take the supremum at each index first. At one fixed
index all quotient pairs are bounded by the generator and
cogenerator for R itself. Passing to a subsequence with maximum
length tending to infinity completes the uniformity assertion.

## Rank and socle

Write I for any nonzero ideal. If X is a sufficiently long positive
label, X/IX is generated by a bounded generator M over R/I and
Hom_R(M,X)=0 by the length bound and the label property. Thus

    |X/IX| ≤ |M| hom_R(M,X/IX) ≤ |M| ext¹_R(M,IX) ≤ C |IX|.

Here C is uniform since the first syzygy of M has bounded dimension
by a free presentation. For I=RaR one has |IX|≤D rank(a on X).
This proves (1) for positive labels. Dualizing proves it for the
opposite labels. To get the embedding, consider m-tuples (x_i)
in X for which Σ a_i x_i=0 at a fixed nonzero tuple (a_i) in R^m.
This condition has codimension at least c |X| by (1). The projective
parameter space for the (a_i) has dimension m dim R−1, so the union
is proper for m=floor(c|X|/D). The dual gives the surjection.
For positive X every proper submodule lies in V, and every quotient
lies in U. For negative X every proper quotient lies in U and
every submodule lies in V. This gives the asserted signs of R and
DR using a sufficiently long label at each index.

A simple bimodule in a basic algebra here is a line, represented
by z=e_v z e_u. The left socle of R has only V simple types by
R∈V, and its right socle dually has U types. Hence S_v∈V and
S_u∈U and they are distinct. In particular I²=0. By (1), IX is
nonzero and ann_X I is proper, giving the claimed signs. The
sequence

    0 → S_v^r → a_X → b_X → S_u^r → 0                           (4)

is exact using z:X/ann_X I→IX to identify the two multiplicity
spaces. It represents the sum of r copies of (3) in Ext² over
bar R. Indeed lift a basis of X/ann_X I by elements of e_u X and
use the resulting map (R e_u)^r→X. It induces a map of (3) to
(4), with r copies on the source, since rad R e_u goes to a_X.
It is the identity at the two ends with the chosen identifications.

Take [a_X→b_X] in degrees 0 and 1. Its cohomology triangle makes
it the extension E_z^r in the backward heart by (4). The triangle
for the two terms gives (2). Over R the first extension in (3)
already extends across the projective resolution of S_u in the
sense that the composite two-extension vanishes. Concretely the
short exact sequence 0→S_v→rad R e_u→rad bar R e_u→0 is the
pullback of 0→S_v→R e_u→bar R e_u→0. Hence E_z splits under
derived restriction to R as asserted.
