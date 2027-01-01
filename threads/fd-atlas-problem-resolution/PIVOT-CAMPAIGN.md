# Atlas resolution campaign with scheduled pivots

Date: 2027-01-01T00:58:12+09:00
Agent: /root
Status: completed on FDA23-050, proved/agent, no independent audit or owner check
Final target turns completed: 2 of 3

## Owner mandate and goal

The owner explicitly requested a revised goal allowing pivots after several
turns and an immediate move to a different question. The new active goal is:
resolve one currently nonclosed precise FD Atlas question by a new complete
proof or certified refutation, distinct from FDA23-013 and FDA23-066.
Select and pivot autonomously within FDA23-001–070, preserving exact
hypotheses, source exclusions, the parallel classical pool and separate
assignments. Open-ended tasks and literature-only settlements are ineligible
as completion. Partial results do not complete the goal.

Review each target after at most three substantive research turns. If there
is no concrete, testable route to full resolution, pivot to another eligible
question. A new subclass theorem does not reset the three-turn count.
A bounded extension is appropriate only for finishing a specific candidate
proof or counterexample, with the remaining checks explicitly identified.
Do not use such extensions to continue an indefinitely expanding sequence
of subcases. Pivot sooner when a route has clearly diminishing value.
Count a source/allocation/initial-attack turn; do not count status-only replies.
The lead maintains the current count here at each substantive checkpoint.

FDA23-042 is released from active attack at the owner's direction. Its
[fixed-quiver record](FIXED-QUIVER-CAMPAIGN.md) and Claims 18–22 remain
partial results of the released attack. Tang subsequently refuted [FDA23-042](status/FDA23-042.md). The thread remains
active; no new thread or manuscript has been authorized.

## Resolution of FDA23-050

[FDA23-050](status/FDA23-050.md), frozen Atlas Problem 13.48, p. 249,
asks for an infinite family of pairwise nonisomorphic indecomposables
over a finite-dimensional algebra whose direct sum is rigid and whose
additive closure on finite modules equals both first Ext-perpendiculars.
Take an algebraically closed field as in the source. The prior union
allocation moved on after two subclass results. This was a precise existential question, distinct from
the question with approximations. The first turn in this exploration excludes
cluster tilting on the tubular tensor square and its trivial extension
in characteristic zero by [Claim 104](CLAIMS.md).

The [second turn](notes/2027-01-01-005746-infinite-maximal-ext-orthogonal-families-over-every-field.md) produces both perpendicular equalities
and a rigid infinite direct sum over every field. A simultaneous
shift of the remaining rigid objects after each finite reduction
detects the next missed module. The new agent proof by /root/iyama
settles all three conditions on page 249 and completes the pivoting
mandate. It leaves the finiteness question with approximations open.

## Released FDA23-061: third-turn review

FDA23-061, frozen Atlas Conjecture 14.30, page 267:

Let k be algebraically closed. If an indecomposable X satisfies
lim length(τⁿX)^(1/n)>1 or lim length(τ^(−n)X)^(1/n)>1,
must A be wild?

A positive resolution must cover every finite-dimensional algebra in
this scope. A negative resolution needs one certified tame algebra and
an actual infinite τ-orbit with a proved exponential rate. Growing
syzygies, exponentially many module families, or a finite prefix of
large translates are insufficient. Preserve the stated limit and both
allowed directions. No original source exclusion, parallel classical-pool
assignment, or separate active allocation was found to exclude this target.

## Source check and first attack

The [source audit and first test](notes/2026-09-13-214913-ar-growth-and-the-two-loop-test.md)
checks the Atlas statement and its attribution to Butler's unpublished
*Some conjectures and problems in the representation theory of algebras*.
The original note was not located in the local catalog, targeted Benson
lookup or exact-title public search. The forward-citation query did not
resolve it: Semantic Scholar returned 429; OpenAlex found no exact match.
The Atlas is the checked source. No comprehensive current-status audit
or proof of openness is claimed.

The first candidate test takes A=k⟨x,y⟩/(x,y)² and its simple S.
Although ΩⁿS has length 2ⁿ, an explicit minimal-presentation recurrence
proves length(τⁿS)=length(τ^(−n)S)=4n+1. The algebra is tame by the
Kronecker matrix-pencil classification. QPA checks n=0,…,4 over Q in
[the finite record](../../results/fd-atlas-problem-resolution/radical-square-zero-orbit.md).
The all-n argument is separate from those checks.

The [second-turn obstruction](notes/2026-09-13-215724-mesh-additivity-does-not-bound-orbit-growth.md)
gives a positive integral additive function on Z A∞∞ with finite
bounded-length sets, neighboring ratios at most two, and actual
exponential limits equal to two in both τ-directions. This is an
abstract numerical construction, not a module-category counterexample.
It excludes deriving a general upper bound from these mesh properties
alone. The next attack needs actual module-theoretic constraints or a
realized tame orbit.

At the third review [the kernel inequality](../representation-at-infinity/notes/2027-01-01-005426-kernel-bounds-and-linear-resolutions-over-tame-self-injective-algebras.md) proves linear growth
for every tame self-injective algebra. The general estimate still allows
exponential growth if all positive stable tests see a quadratic-dimensional
endomorphism action. No bound ruling this out is established. The
campaign pivoted to FDA23-050. FDA23-061 remains open in general.

## Released FDA23-068: third-turn review

Two turns excluded
[admissible initial-ideal degenerations of special biserial algebras](notes/2026-09-13-213235-domesticity-and-initial-ideal-degenerations.md)
and [parameter collisions in the canonical (2,2,2,2) family](notes/2026-09-13-213946-colliding-canonical-parameters-remain-nondomestic.md).
At the third-turn review, neither a domestic special fiber with accumulating
fibers outside its bound nor a full openness proof route was identified.
The campaign therefore actually pivots to FDA23-061. FDA23-068 remains
unresolved. This is an agent allocation decision, not owner parking.

## Released FDA23-023: third-turn review

The previous target asked for a minimal wild algebra with more than ten
simples. Its first turn checked Ringel's original Problem 2 and ruled out
extensions of wild bases. Its second turn
[excluded all nonzero projective extensions of C(2,3,6)](notes/2026-09-13-212529-projective-tubular-extensions-have-wild-quotients.md)
by proper wild ten-simple quotients. The third-turn review found no
specific surviving nonprojective candidate and no general negative proof
route. The availability of untested modules did not justify an extension.
The campaign therefore actually pivoted to FDA23-068. FDA23-023 remains
unresolved; this is an agent allocation decision, not owner parking.

No computation is running and no new resolution is counted. *(Historical 2026-09-13 checkpoint: the Atlas count was then 13 of 70 and FDA23-023 was unresolved. As of December 2026, `STATUS.md` records 53 of 70 resolved, including `FDA23-023` in fixed-field Atlas scope.)*
