# Finite-size semibrick uniqueness: October 16 campaign

This is the dated October allocation. The [current ledger](LEDGER.md) and
[November 10 mandate](NETWORK-CAMPAIGN-2026-11-10.md) govern present scope;
the starting obstructions below describe the position at that earlier allocation.

Date: 2026-10-16T23:34:50+09:00
Agent: OpenAI coding assistant
Status: active proof-first investigation; field scope broadened October 25

## Current owner mandate: October 25

Owner direction (2026-10-25, this finite-size uniqueness goal):

> Your job is to prove finite-size uniqueness conjecture in any field assumption you like, e.g. you can assume k = C or k = F_2 or k: alg-closed with char 0 etc.

Interpretation (agent): prove U(A)=>brick-finiteness for every nonzero
finite-dimensional algebra A under one explicitly stated field assumption.
The current attack takes k=C; the algebra class and number of simples
remain unrestricted. A proof over that field completes the current goal;
an equivalent reformulation, a two-simple theorem or another special class
is partial progress. Bricks retain the division-endomorphism convention
if a non-algebraically-closed field is chosen. This updates the earlier
requirement to cover algebraically closed fields in every characteristic.
The current objective is proof; the older four counterexample alternatives
are retained below as prior campaign context.

The exact contrapositive asks for a competing n-element semibrick in every
brick-infinite algebra. Requiring n+1 elements is sufficient, but the
recorded argument did not establish the converse. A general bounded-rank
family construction has Enomoto's strength; see the
[logical correction](notes/2026-10-25-111735-finite-size-target-and-bounded-rank-correction.md).
The new [paired-chain reduction](notes/2026-10-25-111608-torsion-chains-and-two-sided-brick-limits.md)
sharpens the rank-two obstruction without settling it. Continue substantive
proof work under the existing persistence direction and active user goal.

## Owner mandate

On October 16 the owner selected a proof of finite-size semibrick uniqueness
as the primary goal. The owner explicitly confirmed that a counterexample
to any of the following four assertions also completes the goal: Demonet,
second brick Brauer--Thrall, Enomoto, or finite-size uniqueness. Counterexamples
to other conjectures or auxiliary assertions do not complete it. This replaces
the October 11 Demonet-only allocation, retained in
[the previous mandate](COUNTEREXAMPLE-CAMPAIGN.md).

Let A be a nonzero finite-dimensional algebra over an algebraically closed
field k of arbitrary characteristic. Use finite left modules, passing to the
opposite algebra when a source has the other convention. A brick has division
endomorphism ring (hence k here); a semibrick is a set of isomorphism classes
of bricks pairwise Hom-orthogonal in both directions. If A has n simple
classes, write U(A) for uniqueness of its ordinary simples as an n-element
semibrick. The primary target is

    U(A) implies that A is brick-finite.

Completion requires a complete proof at this scope, or an explicit algebra
and a complete argument refuting one of the four named assertions at a field
allowed by its source. Demonet and second brick BT retain algebraically closed
fields. Demonet requires brick-infinitude together with coverage of every
integral g-vector by the two-term silting fan; density or finite sampling is
not a substitute. A partial class, equivalent-strength reformulation,
unverified candidate, auxiliary obstruction, or existing literature solution
does not complete this goal.

Use the two existing brick threads. Relevant source work and scratch
computations are permitted, but no manuscript edits, new durable thread,
independent proof audits, or resumption of the paused no-gap campaign are
authorized. Preserve the evidence level and provenance of inherited agent
arguments. No fixed computation, time, or token budget was supplied.

On October 17 the owner strengthened the persistence rule and confirmed a
proof-first investigation with autonomous changes of method. A failed route,
unresolved lemma, partial result, checkpoint, or subjective diminishing
expected value is not permission to pause. Diagnose the failure, choose a
materially different in-scope attack, and execute a substantive test. Follow
concrete counterexample leads to the four named assertions, but do not replace
the primary proof effort by a speculative standalone refutation campaign.
Maintain the concise [working route map](ACTIVE.md). A turn or context boundary
is a continuation handoff, not a mathematical stopping condition.

Pause only on explicit owner instruction or a genuine external dependency or
operational barrier that prevents all available in-scope work after attempted
workarounds. In that exceptional case preserve the exact missing input and
attempts, and ask one focused question without claiming completion. This
supersedes the initial execution's permissive diminishing-value pause rule.

## Eligibility and sources

The source is Mousavand--Paquette, *Hom-orthogonal modules and
brick-Brauer--Thrall conjectures*, arXiv:2407.20877v2, local
`source/arxiv-source.tex`, lines 227--241. Its introduction explicitly poses
this equivalence after Theorem A, rather than assigning it a separate numbered
Conjecture. The owner's explicit selection authorizes this exact target.
Theorem A gives the known brick-finite direction, not the direction at issue.

The owning ledgers, [finite-size prerequisites](CLAIMS.md#equivalent-conditions-for-a-fixed-algebra), and the settled-conjecture index retain it
as unresolved. The October 16 forward-citation query for arXiv:2407.20877v2
completed both providers: Semantic Scholar returned 11 works and OpenAlex
zero on its matched published record. All returned titles are already covered
by the brick source guide; no new settlement lead appeared. This is not an
exhaustive literature or publication-priority certification. The query output
is `data/brick-semibrick-bicompact/finite-size-20261016-citations.json`.

## Starting dependency map

Use the following as inherited results at their recorded evidence levels,
not as independently rechecked arguments:

- [Corner descent](../brick-conjectures/notes/2026-09-10-215114-corners-and-top-socle-supports.md): U descends to quotients and corners, bounds semibrick sizes,
  and forces open brick orbits and brick-discreteness. A minimal
  counterexample has brick-finite proper quotients and corners and almost
  all bricks faithful, with top and socle supports partitioning the simples.
- [Canonical cuts](../brick-conjectures/notes/2026-09-28-215823-canonical-extension-fibres-and-semibrick-uniqueness.md), [Proportional action ranks](CLAIMS.md#37-proportional-action-ranks-above-brick-finite-quotients): canonical cuts have zero extension excess and large
  faithful bricks grow proportionally at all vertices and nonzero action
  ranks. These are comparisons, not upper bounds.
- [Maximal semibricks reduce the finite-generator step to wide intervals](../brick-conjectures/notes/2026-09-29-034627-maximal-semibrick-intervals-and-finite-generators.md), [Stability certificates](../brick-conjectures/notes/2026-09-29-052403-stability-certificates-for-maximal-semibricks.md): maximal semibricks have exact stability/approximation
  criteria. U implies all-wide functorial finiteness in rank at most two,
  but the subsequent implication to brick-finiteness is still missing.
- [Hom-perpendicular models](../brick-conjectures/notes/2026-09-29-062036-hom-perpendiculars-as-torsion-classes-in-smaller-algebras.md): two-sided finite semibricks give smaller Hom-perpendicular
  models. Neither ambient exactness nor U for the smaller algebra follows.
  A two-simple reduced torsion class with no semibrick pair has a chain
  of torsion subclasses, but finiteness of that chain is unproved.

## Initial attack and precise missing steps

The preferred first attack is finite replacement, not construction of an
infinite family. For a brick B unstable at a weight with theta(B)=0,
extremal-slope extraction gives Hom-orthogonal proper bricks C contained in B
and Q a quotient of B. It retains the members of a semibrick that are already
stable for that same weight. It does not automatically retain unstable members.
The exact inherited argument is
[relative instability](../brick-conjectures/notes/2026-09-29-055805-relative-instability-and-large-semibricks.md).

The first proof obligation is to control this loss of other members: find a
replacement or descent invariant that either increases semibrick cardinality
without losing the existing nonsimple witness, or decreases a well-founded
quantity while preserving the cardinality needed for a competing n-element
semibrick. Existence of such an invariant is not established.

The first continuation gives a more direct
[projective-generated formulation](notes/2026-10-16-235601-projective-generated-torsion-classes-and-finite-size-uniqueness.md).
For basic A, U(A) is equivalent to the absence of n-element semibricks in
each K_i=Fac A(1-e_i). Every brick belongs to one of these classes when
n>=2. For n=2 both lower torsion intervals must be chains; proving their
finiteness would close that restricted case. Their relative simples have
explicit finite epimorphism-chain models, but a known nine-dimensional
local-Nakayama extension shows that finite relative-simple chains alone do
not control all filtered bricks. The no-pair condition must be used on the
whole category, not merely on its relative simples. The known finite t^3
example also rules out assuming that every brick has simple ordinary top.

A complementary test remains the reduced two-simple torsion class K in
[Hom-perpendicular models](../brick-conjectures/notes/2026-09-29-062036-hom-perpendiculars-as-torsion-classes-in-smaller-algebras.md). K is functorially finite and contains no semibrick pair; all compact
members of [0,K] are functorially finite, but noncompact limits are not
excluded. Neither compactness of K nor local finiteness of its mutation graph
alone supplies finiteness. The projective-generated case above avoids
arbitrary perpendicular-model descent as the first test.

For the cut route, a necessary new ingredient is uniform control of the
varying endpoints. At an arbitrary cut N of a brick B, positive extension
excess may only measure submodules moving inside the same B; canonical-cut
identities alone do not supply that control. Do not restart the already
excluded positivity-only argument.

The projective-generated formulation is an equivalent-strength reformulation,
not a solution. The other proposed steps remain concrete missing lemmas and
construction tests. The campaign has no full mathematical resolution.

## Initial execution handoff: October 17

Recorded: 2026-10-17T00:08:19+09:00. The agent paused this execution on
clearly diminishing expected value, without settling the goal or changing
the owner's target. The thread and owner mandate remain active. This pause
was subsequently acknowledged as premature. The strengthened October 17
mandate above resumes sustained work and supersedes its stopping rationale;
the following paragraph preserves the original mathematical handoff.

The durable output is the projective-generated reformulation and explicit
relative-simple models linked above, at proved/agent status. The remaining
problem already in rank two is finiteness of the whole torsion chains, not
finiteness of their relative-simple labels. Finite generation of their top
elements does not exclude noncompact limit classes. No argument was obtained
that controls all bricks built by extensions while preserving the no-pair
condition. General finite replacement likewise still lacks a way to retain
other unstable semibrick members.

Two tempting strengthenings are unavailable: the existing t^3=0 example
satisfies U but has a brick with repeated simple ordinary top; the t^4=0
example has finite relative-simple chains but an infinite stable semibrick.
The existing cofinite-rigidity theorem would imply finiteness in rank two,
but U has not been shown to imply cofinite rigidity. The October 4 two-point
simple-top/simple-socle theorem assumes representation-finiteness, so it
cannot be applied to this residual case. These are scope checks of existing
results, not independent proof audits or new refutations.

A continuation needs a new mechanism for extension control or for finite
replacement retaining orthogonality; simply reasserting the finite-label
bounds or the canonical-cut equalities will not advance the proof. No
candidate counterexample to any of the four named assertions emerged.
The constructing-agent proof remains unaudited, and all four targets remain
open. No computation was run in this follow-up; the only data output of the
initial execution is the citation query identified above.
