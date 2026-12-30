# Campaign: refute Gorenstein symmetry

Date: 2026-10-07T09:41:47+09:00
Agent: /root
Authorization: owner request on 2026-10-07 to begin a refutation campaign,
write its contract, set the goal, and start work.

Renewed authorization: on 2026-10-09 the owner selected this exact target
after a comparison of the remaining classical conjectures, explicitly
requested a campaign and an agent-created goal, and allowed any suitable
field, including C, Q, finite fields, and extension fields such as F_3(t).
There is no field, algebra-size, or self-injective-dimension bound.

Scope clarification and resumption, 2026-10-10: the owner explicitly allows
an abstractly specified algebra obtained by any finite sequence of justified
constructions, however large. An existence proof establishing finite
dimensionality and the required regular injective dimensions suffices. An
expanded presentation, multiplication table, explicit resolution, numerical
dimension, or computational certificate is not a completion requirement.

Mechanism-first renewal, later on 2026-10-10: after discussing what made the
OpenAI construction effective, the owner explicitly selected the new strategy
and started the active goal. Design the finite regular side and the surviving
opposite obstruction before ordinary realization, rather than relying on
unconstrained enlargement. This is a research strategy, not a restriction to a
particular algebra family; the exact target and evidence requirements below
are unchanged.

Renewed attack, 2026-10-13: after the ARC construction-mechanism discussion
and its GSC comparison, the owner explicitly requested an attack to find the
counterexample. The owner then explicitly set the goal: construct a GSC
counterexample over any field of the agent's choice. The exact target,
unrestricted finite-construction scope and independent-audit deferral remain
unchanged.

## Outcome on 2026-12-12 (updated after publication & Lean formalization)

[Claim 255](CLAIMS.md#255-gorenstein-symmetry-fails-over-every-field) refutes Gorenstein symmetry over **every field** (`proved/literature`, published as [`hexagon:2612.01488v1`](https://hexagonmath.org/2612.01488v1) Theorem A alongside Tang v2 audit [`hexagon:2612.01633v2`](https://hexagonmath.org/2612.01633v2); Lean 4 formalization of Theorem A registered as [`PALOMAR-2026-12-23-000024`](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000024&version=1)). The uniform-ℤ-algebra refinement remains `proved/agent`.

## Exact target

Construct a finite-dimensional algebra R over a specified field such that
exactly one of id(_R R) and id(R_R) is finite. By passage to the opposite
algebra, normalize the target to

```text
id(_R R) = n < infinity,       id(R_R) = infinity.
```

Equivalently, the right module DR has finite projective dimension and
the left module DR has infinite projective dimension. Here D is field
duality. An infinite finitistic dimension on one side, infinite dominant
dimension, or weak-Gorenstein asymmetry alone does not meet the target.
The existing target is recorded in this thread and in
gorenstein-symmetry-proof.

The [December 1 field clarification](LEDGER.md#owner-direction) applies
to the current Tang-inspired search, which works in characteristic zero.

## Scope and initial approach

The owner's November 18 direction following the small-dimension tests is
quoted in the [thread ledger](LEDGER.md#owner-direction).

The owner authorizes a full-resolution counterexample campaign, over any
field and without a dimension, vertex-count, or presentation-size bound.
Start from the frozen OpenAI finitistic-dimension construction and its
left/right variant, then investigate whether derived tensor termination can
be controlled separately on the two dual regular modules. The ARC and
Tachikawa constructions, existing repository transfers, and materially
different constructions are permitted ingredients. Routes may change while
the exact target remains fixed.

Strategy clarification, 2026-10-07: the owner asked to emphasize the abstract
construction methods of the OpenAI proofs rather than continue concentrating
on their particular examples. New conversion principles, control of graded
Ext through cones and twists, and realization of a selection operation together
with its adjunction are within the existing mandate. Published algebras are
test cases, not a required starting algebra for subsequent attacks.

First distinguish the homological properties of the raw square-zero algebra,
the Cummings asymmetric enlargement, and the symmetric endomorphism example.
Derive the actual dual-regular-module resolutions before searching numerical
instances. Use finite searches only for concrete discriminating questions;
the old census is background, not an automatic queue to restart.

The renewed attack starts from the established exclusions and seeks a
construction with the finite regular injective dimension built in. The
initial independent strands investigate oriented regular-Ext cancellation,
an adjunction-compatible partial shift, and cotilting or relative
endomorphism realizations. These are agent-selected routes, not additional
owner restrictions; unsuccessful routes may be replaced within this target.

Literature verification, scratch mathematics, implementation, exact QPA
computations, and durable research records are authorized. Current source
exclusions in standing research conventions apply. This campaign does not allocate another
conjecture, resume other parked threads, or authorize manuscript editing.
Independent audits remain deferred under standing research conventions. No numerical token or
elapsed-time budget was requested.

## Resolution and evidence

Completion requires a mathematical proof that an ordinary finite-dimensional
algebra with the displayed profile exists. The algebra may be specified
through structural existence theorems and arbitrarily many finite
construction stages; its size and defining matrices need not be expanded.
Prove finiteness on one side and infinitude on the other, retaining the
hypotheses and maps needed for every transfer. An explicit resolution or
computation is one possible proof method, not a required deliverable.

If a conclusion depends on a computation, preserve that computation's exact
scope and evidence under docs/COMPUTATIONS.md. A theoretical counterexample
requires no computational certificate. Bounded nontermination without the
accompanying finite-side argument does not prove infinity. Claims retain
their actual evidence grades; no owner verification is inferred.

Narrow theorems, new reductions, excluded construction families, and
unverified candidates are progress, not completion. An existing literature
resolution is an eligibility correction and requires returning to the owner,
not marking this campaign successful.

## Persistence, checkpoints, and return conditions

Continue through credible in-scope construction and obstruction tests. Record
reusable mathematical results and synchronize their canonical consequences
at coherent checkpoints, committing explicit owned paths. Preserve concurrent
work. Keep the goal active until the exact counterexample is established or
the owner's direction changes; use the goal tool's own rules for any other
status transition.

An unresolved handoff identifies the strongest result, the precise remaining
gap, and the next discriminating construction. Return for a genuine owner
dependency or a demonstrated impasse; failure of one proposed route requires
considering a materially different in-scope route before stopping.
