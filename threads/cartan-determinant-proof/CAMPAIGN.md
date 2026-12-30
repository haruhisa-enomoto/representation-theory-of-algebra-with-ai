# Campaign: Cartan determinant proof

Status: active, proof or counterexample
Started: 2026-07-23T22:05:51+09:00
History: parked 2026-07-24 for token-priority reasons; resumed 2026-08-18 by
owner direction as a full proof-or-counterexample resolution campaign; parked
2026-10-24 for a counterexample hunt and resumed 2026-12-12 for either outcome

## Current mandate, renewed 2026-12-29

Owner direction (2026-12-29, renewing the target): “Resolve CDC and any field assumption you like. You can use as many subagents as you like.”

Owner direction (2026-12-29, extending the base): “You can assume over any comm artinian base ring case if it is suitable”

Owner direction (2026-12-29, reaffirming the target): “Note that do not pursue e.g. "rad^4=0 case closed" "Loewy-length 5 case closed" "rank 4 rad^5=0 case closed" etc lots of small case analysis which never closes the goal.”

Interpretation (agent): prove det C(A)=1 for every algebra A finite over
a chosen nonzero commutative Artinian base with gldim A finite, or give
one certified counterexample over any such base. Fields remain available.
The same conventions and evidence requirements below apply. Count simple
composition factors even when the ground ring is not a field. A counterexample
in mixed characteristic would settle the Artin algebra question and leave
the field question separate.
Keep the proof and construction work aimed at full resolution. Do not
treat successive small cases as research targets.

## December 20 mandate

Owner direction (2026-12-20, renewing the shared target): “settle Cartan determinant conjecture. You can assume any field assumption.”

Owner direction (2026-12-20, during this run): “Use as many as subagents as you like.”

Owner direction (2026-12-20, directing the investigation): “Note that you should not pursue "this algebra this case is excluded", where any of such observations never close the goal. In every 30 minutes from now on, re-consider and assess method and explore repo's other threads and literature searches for fresh air.”

Owner direction (2026-12-20, superseding the cadence above): “Okay from now on review time is 1 hour, instead of 30 minutes”

Interpretation (agent): pursue routes to a field-wide proof or an actual
counterexample. Use examples to test these routes. Do not allocate further
case exclusions as targets. During this run reassess the methods and seek
new ideas from other threads and the literature at hourly intervals.

Owner direction (2026-12-12, allowing either outcome): “Settle Cartan determinant conjecture. You can assume any field assumption like proof for k=F_2 or counterexample for k=C(t) etc.”

Interpretation (agent): prove det C(A)=1 for every finite-dimensional algebra
of finite global dimension over a freely chosen field, or exhibit one such
algebra over any field with det C(A)=−1. Count composition factors of simple
left modules in the columns of their projective covers in matching order.
A proof over a nonclosed field must include nonsplit algebras. Field changes
are free. Earlier restrictions to a single direction no longer apply.

Keep proof work here and constructions in the
[counterexample campaign](../cartan-determinant-counterexample/CAMPAIGN.md).
A solution needs a complete argument, including a checkable finite global
dimension proof. Computational witnesses require the three artifacts in
`docs/COMPUTATIONS.md`. No paper changes. Independent audits are deferred.
Return on resolution, owner dependency or a sustained obstruction with the
strongest reliable result and the precise remaining gap.

## Earlier mandates

### Unrestricted proof goal renewed 2026-10-24

Owner direction (after comparing CDC with the recent homological refutations):
“Okay good. Set the proof goal by youreself for CDC for any field assumption you like: you may prove it only for F_2 or for Q or C or F_3 etc. Good luck!”

Owner direction (clarifying that the goal must not fix a field):
“No. in goal do not specify field because I want you to freely pivot field assumption etc in any time”

Interpretation (agent): prove the Cartan determinant conjecture under any
genuine field assumption, freely chosen and revised during the investigation.
For every finite-dimensional algebra A of finite global dimension over that
field or class of fields, prove det C(A)=1. There is no restriction on the
number of simples, algebra dimension, global dimension, or representation
type. C(A) uses composition multiplicities of projective left modules, with
the same simple ordering on rows and columns. A non-algebraically-closed
field choice includes nonsplit algebras unless a further reduction is proved.

The persistent goal specifies no field. A field change needs no new owner
approval. The prior `(2,4)` and `(3,3)` problems remain useful intermediate
targets, but settling one alone no longer completes the active goal.
The separate counterexample campaign remains parked; no counterexample hunt
or manuscript edit is authorized. Preserve an unexpected certified
counterexample and report its exact field scope rather than claiming the
proof goal complete. Independent audits remain deferred under standing research conventions.

### Prior frontier enlargement authorized 2026-10-01

The owner subsequently asked the agent to set a persistent goal: prove either
the `(2,4)` case or the `(3,3)` case. Do not hunt for counterexamples. An
explicit, certified counterexample encountered unexpectedly during proof work
is a decisive alternative outcome, not an authorized search strategy. The
then-active goal had this exact scope; the October 24 mandate above now
sets the completion target.

The owner broadened the foreground campaign to enlarge the established region
in `(number of simple modules, global dimension)`, and requested the current
frontier. Work in the existing thread, initially over an algebraically closed
field of characteristic zero; stronger field scope is welcome. The objective
is a new determinant-one theorem for a whole parameter cell beyond the
baseline below, without an algebra-dimension cap or an extra restriction such
as representation finiteness, or a certified counterexample in that scope.

The established region, with `n` the number of simples and `g` finite global
dimension, is `n=1`, or `g<=2`, or `n=2,g<=3`. The one-simple case follows
already from the positive one-by-one Cartan matrix and unimodularity; the
all-rank `g<=2` case is Zacharia's theorem ([the general lower bounds](../cartan-determinant-counterexample/CLAIMS.md#1-necessary-source-checked-envelope-for-a-split-elementary-counterexample)); the
two-simple `g<=3` case is [the rank-two theorem](../cartan-determinant-counterexample/notes/2026-07-24-152612-rank-two-gldim3-maximal-loewy-obstruction.md) (`proved/agent`, split basic
over every field). Thus the two adjacent open cells are `(2,4)` and `(3,3)`.
They are the initial allocations, with freedom to switch between them or
prove a larger region. This supersedes the exclusive foreground allocation
to `(2,4)`, while retaining its existing arguments.

The exact finite-dimensional exclusions are supporting boundaries, not closed
cells: `(2,g<=4)` through algebra dimension 30 over every field in split-basic
scope; `(3,g<=3)` through dimension 32 in the same scope; `(2,g<=5)` through
dimension 23 over every field and through dimension 35 over `GF(2)`.
Evidence: [rank two through dimension 30](../cartan-determinant-counterexample/notes/2026-07-24-161108-rank-two-gldim4-through-dimension23.md), [dimension 23 at bound five](../cartan-determinant-counterexample/notes/2026-07-23-101103-rank-two-dimension-thirteen-closure.md), [the corrected binary frontier](../cartan-determinant-counterexample/../../results/cartan-determinant-counterexample/rank-two-gf2-gldim5-through-dimension35-corrected.md), [the rank-three bound](../cartan-determinant-counterexample/notes/2026-07-25-075219-rank-three-dimension31-gldim3-closure.md). The representation-finite
theorem ([the algebraically closed-field proof](notes/2026-08-18-204337-representation-finite-algebras-have-cartan-determinant-one.md)) cuts across every cell but does not close a new
unrestricted cell.

An initial comparison of the two allocations must retain the exact deletion
boundary: [the general lower bounds](../cartan-determinant-counterexample/CLAIMS.md#1-necessary-source-checked-envelope-for-a-split-elementary-counterexample)3 sends a hypothetical `(3,3)` negative
algebra to `(2,g<=4)` only when a Loewy-peak complementary minor is `-1`.
The other peak branches have singular corners and are not reduced by a
solution of `(2,4)` alone. See the current route map in `ACTIVE.md`.

Use theory-first work and bounded discriminating calculations. The separate
counterexample runner remains parked and manuscript editing is not authorized.
Completion requires a complete constructing-agent proof or a certified
counterexample; finite boxes and auxiliary lemmas are progress only. Independent
audits remain deferred under standing research conventions; new proofs retain `proved/agent`
status until owner checking. Return under the campaign's existing conditions
on resolution, owner dependency, a precise sustained obstruction, or clearly
diminishing expected value. The frontier report establishes the baseline and
does not claim an enlargement.

### Foreground subcampaign authorized 2026-09-16

The owner originally selected the two-simple, global-dimension-four case and explicitly
requested a resolution campaign. The foreground target is:

> Let `k` be algebraically closed of characteristic zero and let `A` be a
> finite-dimensional `k`-algebra with exactly two isomorphism classes of
> simple modules and `gldim A=4`. Prove `det C(A)=1`, or construct and certify
> a counterexample at this scope.

Morita reduction to split-basic algebras is permitted. A proof over more
general fields is welcome but not required. The broader target below remains
open; resolving this subcampaign does not resolve the unrestricted conjecture.
The initial work audits the inherited terminal-ideal and extension-lifting
reductions before attacking them. Methods may change within this target.

Use theory-first work and bounded computations that distinguish concrete
mechanisms. Do not restart the separately parked counterexample runner or edit
the manuscript. Completion requires a complete, audited argument or an explicit
finite-dimensional algebra with certified Cartan matrix and global dimension.
An auxiliary lemma, finite exclusion, or reformulation is not completion.
Return on resolution, an owner dependency, a precise sustained obstruction, or
clearly diminishing expected value; preserve a checkable unresolved handoff.

### Broader campaign target

Prove the following statement.

> Let `k` be an algebraically closed field of characteristic zero and let `A`
> be a finite-dimensional `k`-algebra. If `A` has finite global dimension,
> then `det C(A)=1`.

Here the columns of `C(A)` record the composition multiplicities of the
indecomposable projective left `A`-modules, with the same ordering of simples
on rows and columns.

The owner explicitly permits a different genuine assumption on the base field
if it yields the unrestricted theorem for all finite-dimensional algebras over
fields satisfying that assumption. Restrictions on the algebra itself do not
resolve this campaign.

## Scope and exclusions

- The owner authorized a standalone full-resolution campaign and this new
  durable thread on 2026-07-23, parked it on 2026-07-24, and explicitly
  resumed it on 2026-08-18.
- Literature search, theoretical constructions, exact examples, and
  computations used to test or discover proof mechanisms are in scope.
- The owner-parked
  [`cartan-determinant-counterexample`](../cartan-determinant-counterexample/LEDGER.md)
  campaign remains a source of established reductions. Its August 24 pause
  remains in effect. This proof campaign may use its canonical state but
  does not resume or redirect that separate hunt.
- A proof for a proper subclass of algebras, a finite verification, or an
  equivalent-strength reformulation is progress rather than resolution.
- The campaign does not authorize paper editing or publication claims.
- Long or broad computation must be preceded by a bounded pilot and must use
  memory and time guards; theory-first attacks and sharply discriminating
  finite strata are preferred to open-ended enumeration.

## Resolution standard

Resolution requires a complete constructing-agent proof at the October 24
scope, with all load-bearing reductions, field hypotheses, determinant
conventions, and external dependencies identified and justified. Independent
audits remain deferred under standing research conventions; do not commission or substitute
a lead recheck for them. An agent proof is recorded as `proved/agent`, not
independently audited or owner-checked, until the relevant checks occur.

A certified counterexample refutes CDC at its exact field scope and requires
reporting to the owner; it does not count as completion of the requested proof
goal or rule out every other permitted field assumption.

## Return conditions

Continue while a credible in-scope proof route has worthwhile expected value.
Return unresolved only with the strongest durable reductions, the exact
remaining obstruction, and the next credible attack. Return earlier if a step
requires authority beyond this finite-dimensional-algebra target or if a
certified counterexample refutes the target.
