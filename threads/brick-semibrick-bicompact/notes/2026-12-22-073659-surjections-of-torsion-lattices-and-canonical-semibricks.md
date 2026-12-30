# Surjections of torsion lattices and canonical semibricks

Date: 2026-12-22T07:36:59+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

[Correction on the lower cover](2026-12-22-154709-nonzero-hom-by-two-semibricks-of-proper-sections.md#correction-on-the-lower-cover)
on December 22. The label argument below has been repaired.

Suppose A,B are finite-dimensional algebras, A is E-finite,
and q:tors A→tors B is any surjective lattice homomorphism.
Use the [canonical label set](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md)
Ω of finite bricks and one infinite almost torsion brick
G_I per maximal interval I=[u_I,s_I] avoiding functorially
finite points. Write 𝔐 for these intervals and F(t) for
those containing t. For a label X write

    j_X = tors{finite quotients of X},       m_X={}^⊥X∩mod.

Then j_{G_I}=u_I and m_{G_I}=s_I. Use Ω_A,Ω_B where needed.
A label will be called retained if it is in the following
embedding, which is intrinsic up to the choices of the G_I.

## Lifting labels

1. B is E-finite. The map q is complete and has left and
   right adjoints l,r, the least and greatest lifts.
   All three maps preserve functorial finiteness.
   There is a unique injection i:Ω_B→Ω_A respecting finite
   and infinite types such that

       j_{iX}=l j_X,                m_{iX}=r m_X.              (1)

2. Finite labels in its image are exactly the labels of
   uncontracted covers. For K∈𝔐(B) the entire inverse
   image is the interval I∈𝔐(A) of its lifted label:

       q⁻¹ K = [l u_K, r s_K] = I.                            (2)

   Write iK=I. Then i F(qt)=F(t)∩i𝔐(B). A label I is
   retained iff q u_I is not functorially finite, equivalently
   q s_I is not functorially finite. Equivalently infinitely
   many common finite labels of [0,u_I] are retained. One
   may dually use [s_I,1]. Here common means occurring on
   every maximal chain of the indicated interval.
3. For all labels i preserves and reflects vanishing of Hom
   and of finite-rank Hom. It embeds the full canonical
   semibrick complex as the induced subcomplex on the
   retained vertices, including the subcomplex on infinite
   vertices. It takes the canonical join semibrick of t
   to that of l t and the canonical meet semibrick to that
   of r t. In particular for the extended kappa map Kp,

       Kp_A l = r Kp_B.

   The image of l is given by canonical join semibricks
   using only retained labels, and dually for r. All these
   embeddings compose along successive quotients.

## Proof

Finite breadth passes to surjective lattice images, so B
is E-finite by Claim 196. The [congruence theorem](2026-12-22-045741-ordinary-congruences-of-torsion-intervals-and-their-complete-closures.md)
gives completeness of the kernel congruence. Hence q is
complete. Indeed arbitrary joins in the quotient are
computed on representatives, as seen by meeting representatives
with a lift of any common upper bound. Dually for meets.
The adjoints follow. By adjunction l preserves compact
elements and r preserves cocompact elements, since q
preserves directed joins and filtered meets. Both kinds
of elements are the functorially finite ones. Moreover q
maps covers to covers or equalities since it maps intervals
onto intervals. Use the [Hasse component theorem](2026-12-22-033932-hasse-components-of-all-torsion-classes-and-links-of-infinite-semibricks.md)
at zero to see that q preserves functorial finiteness.

The least lift l preserves join-irreducibility and complete
join-irreducibility. Indeed apply q to a proposed representation
as a join and then use minimality in the fiber. Dually for r.
These maps also send noncompact and noncocompact elements,
respectively, to such elements, since q preserves functorial
finiteness. We check the pairing of the two lists.

For a finite label X let j=j_X, with lower cover j_*.
Its lifted lower cover (l j)_* maps to j_*, since it lies
above l j_* and cannot map to j. Recall that m_X is the
greatest element above j_* not above j. For clarity, the
lower cover of tors X consists of the members with no maps
to X, by the simple test for the semibrick {X}. Any class
containing this lower cover and having a nonzero map into
X must contain X. Indeed a proper nonzero image would belong
to that class, and X modulo the image is a proper quotient
of X, in the lower cover. Thus r m_X has exactly this same
maximality for l j by adjunction and the cover calculation.
This proves (1) on finite labels.

Every cover v⋖w with finite brick label Y has

    j_Y≤w,      (j_Y)_*≤v,       v≤m_Y,     w⊈m_Y.

Indeed j_Y⊆w and v⊆m_Y by the label test. Every member
of (j_Y)_* belongs to w and has zero Hom to Y. Its free
quotient by v lies in w∩v^⊥=Filt Y, so must vanish.
This proves v∩j_Y=(j_Y)_*. Also v∨j_Y=w by the cover.
This argument needs no generation of (j_Y)_* by proper
quotients, which can [fail even with four bricks](2026-11-28-180105-shorter-quotients-and-the-lower-cover-of-a-nonrigid-brick.md#an-explicit-length-reversal).
The cover is contracted iff the cover below j_Y is, by
taking joins and meets. If it survives, j_Y is least in
its fiber since any smaller class is below its lower
cover. Its image is completely join-irreducible: in a
join representation apply l and minimality, using l qj_Y=j_Y.
Hence Y=iX for a finite label X. Conversely the cover below
any l j_X survives by the preceding paragraph. The image of
a surviving Y-cover has label X by the inequalities above,
since qv≤m_X and j_X≤qw, so X∈qw∩(qv)^⊥. This category is
the filtration category of the image label, in which the
only brick is the simple by the top-to-socle test.

For K∈𝔐(B) the inverse image is [l u_K,r s_K], avoiding
functorially finite classes by preservation under q. It is
contained in some member of 𝔐(A) by [interpolation](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md).
By the irreducibility assertion l u_K is the lower endpoint
of some such member and r s_K the upper endpoint of one.
Each endpoint belongs to exactly that one member by the
component theorem. This forces (2) and completes (1).
The formula for F and both endpoint tests follow.

For the assertion on common labels, on any interval [a,b]
a finite brick L downstairs is common in [qa,qb] precisely
when iL is common upstairs. Here iL belongs to b∩a^⊥
iff L belongs to qb∩(qa)^⊥ by (1). For each x the tests
L∈qx and L∈(qx)^⊥ pull back to the corresponding tests
for iL. Now use [the criterion on maximal chains](2026-12-22-050023-two-valued-lattice-maps-and-bricks-on-every-maximal-chain.md#the-finite-brick-part-for-arbitrary-a).
That theorem gives infinitely many common labels in
[0,q u_I] precisely for a non-functorially finite q u_I.

Finally j_X≤m_Y is exactly vanishing of finite-rank Hom
from X to Y. By (1) this is equivalent to j_{iX}≤m_{iY}.
For the chosen labels ordinary Hom vanishing has only
one exception to this test, equal infinite labels. The
canonical semibrick theorem gives all the remaining
assertions using preservation of joins by l and meets
by r. This proves functoriality even when q is not given
as restriction to a quotient algebra.
