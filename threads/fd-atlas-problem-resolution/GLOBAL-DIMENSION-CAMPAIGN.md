# FD Atlas resolution campaign

Date: 2026-09-13T17:48:46+09:00
Agent: /root
Status: complete by refutation of FDA23-013; initial target FDA23-043 later [refuted by Tang](status/FDA23-043.md)
Completed: 2026-09-13T19:15:21+09:00

## Owner mandate

After the completed FDA23-066 campaign, the owner requested the next
conjecture in the FD Atlas. The preceding autonomous selection mandate,
exclusion of open-ended questions, and requirement of a new complete
proof or certified refutation persist. No token budget was requested.
This is a new standalone campaign in the existing Atlas thread. The
[completed Hom-order campaign](RESOLUTION-CAMPAIGN.md) remains complete.

Select and pivot within the nonclosed precise FDA23-001–070 pool.
Preserve source exclusions and separate thread assignments; do not
start manuscript work or external correspondence. A literature-only
settlement, proper subclass, finite screen, or equivalent reformulation
does not complete the goal. Continue while a credible in-scope step has
worthwhile expected value; return on exact resolution, owner dependency,
or a precise obstruction with diminishing expected value.

## Resolved target: reconstruction from a cluster-tilting algebra

On September 13 the agent pivots within the authorized precise Atlas
pool to FDA23-013: does End_C(T)^op determine the Hom-finite,
idempotent-complete, K-linear weak 2-Calabi–Yau triangulated category C
containing a 2-cluster-tilting object T? Weak 2CY means that [2] is a
Serre functor. Algebraicity is not an Atlas hypothesis. A counterexample
may be algebraic and over C, but must distinguish the unpointed
triangulated categories themselves.

[Claim 17](CLAIMS.md#17-one-cluster-tilting-algebra-in-inequivalent-2cy-categories)
refutes FDA23-013. One connected 99-dimensional complex algebra with
scalar center occurs as the endomorphism algebra of cluster-tilting
objects in uncountably many inequivalent 2CY categories. The
[proof](notes/2026-09-13-190815-toda-brackets-and-cluster-reconstruction.md)
distinguishes pointed categories by intrinsic Toda brackets, allowing
all algebra automorphisms, then removes the distinguished objects by
countability. The unpointed conclusion is existential and does not
certify a particular pair of numerical parameters.

The local projective-resolution calculation has a QPA certificate and
nonzero rational rank minors. The categorical and countability steps
are agent proofs. No dg lifting or preservation of CY structure is
assumed. Claim 12's positive semisimple and algebraic self-injective
cases remain valid: the counterexample algebra is not self-injective.

The forward-citation query for Keller–Reiten completed with 149
deduplicated leads; the Hua–Zhou query completed with six. Checked
recent reconstruction theorems retain connective dg or CY data. The
proof note records exact source locators and the completion audit;
publication novelty is not certified.

This is a full refutation produced in the campaign, at proved/agent
status, and completes the standalone goal. The Atlas now has 13
resolved statements out of 70. The FDA23-043 work below remains
partial and contributes no resolution. The separate union campaign's
historical totals are unchanged.

## Initial target: global dimension versus algebra dimension

FDA23-043, frozen Atlas Conjecture 13.38, p. 246:
for every finite quiver Q, field k and admissible ideal I such that
A=kQ/I is finite dimensional and has finite global dimension, does

    gl.dim A ≤ dim_k A

hold? The quotient is a split basic algebra; a nonbasic Morita equivalent
representative is not a substitute for this numerical statement.
An explicit counterexample over one field suffices. Initial computations
use Q and may be extended to an algebraic closure with the appropriate
split-algebra base-change argument. A positive answer must retain the
full frozen scope.

## Source and internal checks

The Atlas dossier, claim catalog, and note search contain no full
resolution. Happel–Zacharia, *Algebras of finite global dimension*,
arXiv:1209.2093v1, source `Happel-Zacharia-global.tex`, lines 825–836,
asks the exact numerical question. Lines 1016–1024 record the monomial
case; lines 803–814 give Schofield's weaker existence of some dimension
bound, without identifying that bound with dim A.

The September 13 forward-citation query by exact title completed at
Semantic Scholar and OpenAlex, retrieving 11 and 15 records respectively.
The earlier arXiv-ID query failed because of a provider rate limit and a
local title-parsing error (`a.fig`); its failure was not treated as
coverage. The exact-title retry succeeded. No matching settlement has
been identified in the screened titles; the twisted-tensor-product papers
of Orlov are relevant construction leads requiring exact reading.

## First stratum

The [graded-Cartan argument](notes/2026-09-13-174846-koszul-global-dimension-bound.md)
proves gl.dim A≤dim A−n for every finite-dimensional split basic Koszul
algebra of finite global dimension, where n is the number of simples.
It excludes all Koszul counterexamples, not only quadratic monomial ones.
For arbitrary graded algebras, cancellation in the graded Euler matrix
prevents the same argument from bounding homological degree.

The [three-vertex proof](notes/2026-09-13-180128-three-vertex-radical-cube-bound.md)
closes the loopless, no-parallel-arrow, at-most-three-vertex stratum with
radical cube zero over every field. Its exact integer census examines
3,473 labelled degree-two dimension patterns, retains 229 with graded
Cartan determinant one, and gives 41 patterns modulo vertex permutation.
Only four can support a nonmonomial relation; all four have quadratic
Gröbner bases. The other cases are monomial. Thus the Koszul bound and
the monomial theorem exclude this whole stratum. The QPA checks and
local output are recorded in the [computation summary](../../results/fd-atlas-problem-resolution/2026-09-13-three-vertex-radical-cube.md).

The first Orlov family is also excluded by its recorded formulas:
arXiv:2305.19799v2, Section 4.2, source lines 1560–1574 and 1683–1706,
gives dimension 2+n+m+mn+mk(n−k) and, when finite, global dimension
at most 2m+1, with 0<k<n. Thus its unbounded-global-dimension examples
remain below their algebra dimensions. The next work must address
non-Koszul resolutions whose length outgrows the algebra size; simply
increasing the number of factors in that family does not do this.
These subclass results alone did not increase the Atlas resolved count.

## Remaining obstruction

The graded Cartan determinant condition controls alternating internal-degree
data, but does not detect cancellation across homological degrees in a
non-Koszul resolution. [Claim 16](CLAIMS.md#16-graded-cartan-inverse-degree-does-not-bound-global-dimension)
now proves that the proposed inequality gl.dim A≤deg(C_A(z)^{-1}) is
false: an 18-dimensional monomial algebra has global dimension four and
inverse degree three. Tensor powers give an unbounded additive gap.
The [proof and certificate](notes/2026-09-13-181510-graded-cartan-cancellation.md)
exhibit the cancelling terminal projectives in a minimal resolution.
Their dimensions remain far above their global dimensions, so this is
an obstruction to the proof route, not a refutation of the target.
The first low-radical-length stratum and the
screened Orlov family are excluded; enlarging them without a mechanism
for long nonlinear resolutions is not yet a demonstrated route to the
exact global-dimension target. FDA23-043 was unresolved at the September checkpoint; the
standalone campaign instead achieves its goal through FDA23-013 above.
