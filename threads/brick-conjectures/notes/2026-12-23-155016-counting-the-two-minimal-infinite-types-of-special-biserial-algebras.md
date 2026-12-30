# Counting special biserial algebras of the two minimal infinite types

Date: 2026-12-23T15:50:16+09:00
Agent: Codex
Status: proved/agent

We answer the three [fixed-rank questions](../MOUSAVAND-QUESTIONS.md#further-research-problems-stated-in-the-sources)
of [Mousavand](https://arxiv.org/abs/1904.11514v1),
TeX
lines 340–341 and 2294–2300. Fix any field k. Count k-algebra isomorphism
classes, with special biserial in the bound-quiver sense kQ/I with I
admissible. Rank n≥1 means n vertices. No scalar forms or matrix
amplifications are added to this class.

* C_n counts acyclic orientations of a cycle, allowing the Kronecker
  quiver at n=2. B_n counts generalized barbells. D_n counts those
  with a nonserial bar of positive length.
* R_n counts all minimal representation-infinite special biserials.
  Its formula is in [the companion note on node gluings](2026-12-23-155016-counting-node-gluings-of-cycles-barbells-and-wind-wheels.md).

The three answers, in the order τ-finite among minimal representation-infinite,
τ-infinite among minimal representation-infinite, and all minimal
τ-infinite, are

    R_n − C_n − D_n,       C_n + D_n,       C_n + B_n.

Here and below τ-finiteness means τ-tilting finiteness. Explicitly, using
brackets for indicators,

    C_n = ( Σ_{j=0}^{n−1} 2^gcd(n,j) + [2|n] (n/2) 2^(n/2) ) / (2n) − 1.

Put A_r = 2^max(0,r−2). Sum over ordered triples r,s≥1, b≥0,
r+s+b=n+1. The summand for B_n is

    ( A_r A_s 2^b + [r=s, 2|b] A_r 2^(b/2) − [b=0](1+[r=s]) ) / 2.

For D_n use only b≥1 and the summand

    ( A_r A_s (2^b−2) + [r=s, 2|b] A_r 2^(b/2) ) / 2.

In particular C_n+D_n and C_n+B_n are both asymptotic to n² 2^n/32.
Their difference is asymptotic to 3n 2^n/16. In contrast the first answer
is asymptotic to a positive constant times n! by the companion note.

## Quotients and fields

We give the details to keep track of isomorphism, arbitrary ground fields
and minimality against all proper quotients. Use the brick criterion of
Demonet–Iyama–Jasso, also recalled by Mousavand at lines 732–741.

A nonmonomial relation in a special biserial presentation, after killing
the individual zero paths and projecting to two endpoints, is a linear
combination of paths that are all nonzero in the algebra. Paths with a
common first arrow and fixed endpoints are linearly independent. Unique
successors make them nested prefixes, and a shortest term factors out
leaving a unit in the terminal corner. Likewise for a common last arrow.
On extending the relation by any one arrow the surviving terms would
have that common last arrow, so none survives. Similarly on the other
side. Thus there are exactly two terms p,q, both maximal, with different
first and different last arrows. Their common line in the quotient lies
in the two-sided socle.

The projective starting at their initial vertex i is also the injective
ending at their terminal vertex j. Indeed all paths from i are prefixes
and all paths ending at j are suffixes of these two paths, by unique
continuation in both directions. The only dependency on either list is
the endpoint identification just proved. The projective has simple socle
at j, since every shorter nontrivial prefix continues, and multiplication
by a fixed arrow cannot cancel two such continuations (common last
arrow). The trivial prefix contributes to the top. The injective has the
same dimension |p|+|q|. Any indecomposable on which that common socle
line acts nontrivially receives a map from this projective which is injective on its
socle. The map is a split monomorphism, giving the assertion. Consequently factoring out the
line cannot remove infinitude of either kind. This proves monomiality
under either minimality hypothesis. Compare Ringel, lines 169–178 below,
and Mousavand, lines 898 ff.

In a connected monomial presentation with arrows, **it suffices to test
deletion of each individual maximal path**. Indeed a nonzero ideal meets
the two-sided socle, by multiplying by radical powers on both sides.
This socle is spanned by maximal paths by independence of the path basis.
In a fixed corner there are at most two. If the ideal contains a nontrivial
linear combination of two, first quotient by that line alone. This
identifies the two paths, even if one was an arrow. The prefix and suffix
proof above still applies, since no other basis paths have been identified.
Deleting their common line preserves infinitude. Thus whenever a proper
quotient is infinite in the sense under consideration so is a quotient
deleting a single maximal path. The converse is immediate. A disconnected
algebra cannot be minimal infinite.

For string algebras representation-infinitude is equivalent to the
existence of a band. Arbitrarily long strings have a repeated state in
the finite graph remembering a bounded suffix long enough to test all
relations and cancellations, hence give a band. A band supplies infinitely
many indecomposables even over a finite field. For brick-infinitude one
tests the infinitely many possible strings and the existence of any
primitive band passing the brick test. This is independent of k by
[Enomoto-pool Claim 42, path test](../../enomoto-questions/notes/2026-12-23-120251-the-wide-lattice-of-a-string-algebra-from-walks-and-colors.md#path-test-from-x-to-y).
An admissible band yields one brick for every irreducible polynomial
other than t, with orientation fixed, and there are always infinitely many.
The same arguments apply to the single-path deletions, removing an arrow
from the quiver when necessary. Thus both minimalities transfer to and
from the algebraic closure in our monomial setting.

Finally, two monomial bound quivers here yield isomorphic algebras iff
they are isomorphic as quivers with permitted paths. An algebra
isomorphism induces an isomorphism of radical gradings, which are the
length gradings. After the vertex permutation the invertible maps on
parallel arrow spaces each admit a permutation supported on nonzero
entries, by the determinant. Use those permutations as the arrow map.
Every zero path must go to a zero path, since in expanding its graded
image a specified permitted arrow sequence would have a unique, nonzero
coefficient. Equality of the graded dimensions gives the converse.
This also treats extra symmetries of parallel arrows after gluing.

## The two types with infinitely many bricks

Use the classification theorem of
[Mousavand–Paquette](https://arxiv.org/abs/2209.05696v2),
TeX directory,
lines 452–485, 612–616 and 962–984. Applied over the algebraic closure,
it forces a minimal brick-infinite special biserial to be a hereditary
cycle or a generalized barbell. A barbell consists of two circuits of
lengths r,s through distinguished vertices joined by a path H of length
b, allowing b=0 when the joints coincide. Each circuit has one incoming
and one outgoing edge at its joint. Its turn through the joint is zero.
These are the only two defining zero relations. For b=0 exclude two
serial circuits together, since the alternating circuit traversal then
gives an infinite directed path. Loops are allowed.

Here is also a direct check of sufficiency. A cycle has the obvious
primitive brick band. In the barbell traverse each circuit L,R from its
joint along the outgoing edge and back along the incoming edge. Use the
cyclic walk

    L H R H⁻¹.

It is primitive by the singly traversed edges. In the path test the only
off-diagonal matches are along the two traversals of H. They give two
ordered paths, including the case of two isolated matches at b=0. Each
is marked. At the left joint one occurrence has an incoming L edge
absent from the other, and at the right joint it is the other traversal
that has the extra incoming R edge. For b=0 the incoming edges at the
two occurrences differ. Hence this band gives infinitely many bricks.
A proper monomial quotient of either shape cannot contain a minimal
brick-infinite quotient of either shape. Indeed take a minimal such
quotient if one exists. Its inherited presentation, deleting any killed
vertices and arrows first, is monomial by the preceding argument, and
the isomorphism test applies. The only undirected simple cycles available
in the barbell already have a forbidden turn. To retain two cycles and
connect them all edges must be kept, and the two forced forbidden turns
give precisely the original presentation. The cycle case is immediate.

Among minimal representation-infinite algebras, τ-infinitude already
implies minimal τ-infinitude. The hereditary cycles are minimal for
representation-infinitude. For a positive bar the additional necessary
and sufficient condition is nonseriality by
[Ringel](https://arxiv.org/abs/1102.4064v1),
TeX,
lines 643–652. One can see the necessity also for b=0. Exchange circuits
if necessary so H is direct (possibly empty). Kill the directed path
from the last edge of L through H to the first edge of R. The band
L H R⁻¹ H⁻¹ survives. With a nonserial bar every band must traverse both
circuits and cross H back and forth, since the turns around the circuits
are forbidden. It contains, up to inversion, all maximal directed paths.
Indeed none can span the bar, and each joint has just one continuation
between the bar and a circuit. Both sides of each joint occur in the
traversal. This proves the asserted split independently of the nody
and wind wheel τ-finiteness tests.

## Counting

For cycles use binary edge signs relative to a traversal, modulo rotation
and reversal with sign change. A reflection can fix words only if no
edge is fixed, and then fixes 2^(n/2) of them. Remove the single orbit
of serial words. The same signed action works at n=2 where it accounts
for edge exchange, and the formula gives zero at n=1.

Each rooted circuit has A_r possibilities by starting with its outgoing
arrow, which also fixes the sign of the last edge. This works for r=1,2.
The only remaining symmetry is exchange of the circuits with reversal
and sign change on H. The joints and circuits are intrinsic, by the
degrees and the bridges, also when the two joints coincide. An exchange
fixes exactly the equal rooted circuits with a reverse-complement invariant
bar word. This forces even b and gives 2^(b/2) choices. For b>0 such a
word is never serial. Burnside averaging gives B_n,D_n, including the
two corrections at b=0.

For the growth statements let A(z)=z+z²/(1−2z). The ordered part of
B has generating function A(z)²/(2z(1−2z)), prior to removing the
excluded zero bars. Those corrections have polynomial growth and the
exchange terms have radius of convergence greater than 1/2. The ordered
part of B−D uses A(z)²(1+2z/(1−z))/(2z), up to the same exclusions.
Taking the leading poles gives the two asymptotics since C_n=O(2^n).

## Source scope

The two classification results are inputs. The counts, isomorphism
and field arguments above and the node matching analysis in the
companion note are agent proofs. On December 23 the forward lookups for
arXiv:1904.11514v1, 2209.05696v2 and 1102.4064v1 returned respectively
20/32, 9/9 and 31/28 Semantic Scholar/OpenAlex records, with pagination
complete (37, 10 and 34 combined). OpenAlex totals were 36, 10 and 30.
Both providers identified the intended titles, including DOI
10.1007/s10468-022-10170-1 for the first despite an unrelated DOI in
the query metadata. The screening identified no prior
count formula. This is not a priority claim.
