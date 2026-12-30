# Campaign: an Auslander–Reiten counterexample away from characteristic two

Date: 2026-10-07T19:52:13+09:00
Agent: /root
Status: approved; resolved by a constructing-agent proof on 2026-10-07
Authorization: the owner's 2026-10-07 request to create or use an ARC
counterexample thread, start a campaign, and set a goal, with arbitrary
field assumptions subject only to characteristic different from two.

## Exact target

Construct a field k with char k≠2, an ordinary finite-dimensional
k-algebra A, and a finite nonprojective left A-module M such that

    Ext_A^i(M,M⊕A)=0 for every integer i>0.

One example over one specified field suffices. The field may have
characteristic zero or any odd prime characteristic and may contain
transcendental parameters. Algebraic closedness, uniformity over several
characteristics, and existence over every field are welcome extensions,
not completion requirements. There is no algebra-dimension, simple-count,
Loewy-length, or module-dimension restriction.

The existing target is ARC, recorded in the homological implication map.
The audited OpenAI result resolves it over F₂(q,H₁,H₂) and extensions,
but does not resolve this characteristic restriction. See
../openai-homological-counterexample-audit/CLAIMS.md, claims 1–2.
The internal scope check and the preceding source/status check found no
recorded non-characteristic-two counterexample.

## Scope and initial attack

This is a full-resolution refutation campaign. Start from the local
OpenAI source at ../openai-math, frozen commit
adc7f1241b42e322a6451854ab7e4b4c146bf78a. Identify and replace the
characteristic-two inputs in its all-degree cancellation constructions.
The initial questions are whether the ten-dimensional seed and its
resolution survive with signs, whether even-degree Hochschild operators
can replace the degree-three operator, and whether the trace-based lift
admits a different construction.

Any materially different route to the same exact target is authorized.
A symmetric algebra with a nonprojective self-orthogonal module is a
stronger sufficient witness, but symmetry is not required. A change to
another conjecture, a manuscript, or a broader theory program is outside
this contract. The source exclusions and audit direction in standing research conventions
continue to apply. No numerical token or elapsed-time budget was requested.

## Completion and evidence

Completion requires a defined finite-dimensional algebra and module,
nonprojectivity, and proofs of both Ext vanishings in every positive
degree. A symbolic construction theorem is sufficient when it supplies
the actual finite witness under explicit field assumptions.

A bounded Ext computation, an eventual-vanishing example, a compatible
graded vector-space pattern, an obstruction to one route, or an unlifted
stable-category diagram is progress rather than completion. Computation
uses the repository QPA engine and the certificate requirements in
docs/COMPUTATIONS.md. Preserve constructing-agent proofs and provenance;
independent audits remain deferred.

An exact resolution discovered only in existing literature is a scope
correction, not a campaign achievement. Report it and return for target
direction unless an unresolved field scope remains within this contract.

## Persistence and handoff

Continue while an in-scope construction or discriminating test has
worthwhile expected value. A failed route calls for a materially different
attack. Keep the goal active until the exact objective is achieved or its
tool-defined status conditions apply.

Return for an owner dependency, an exact resolution, or a precise
obstruction with diminishing expected value after meaningful alternatives.
On an unresolved handoff, state the strongest established result, the
remaining mathematical gap, and the next discriminating step.
Preserve shared work and commit coherent checkpoints automatically.

## Outcome

[Claim 3](CLAIMS.md#3-symmetric-tachikawa-ii-and-arc-counterexamples-over-every-field-with-an-element-of-infinite-multiplicative-order)
supplies a finite ARC witness over Q(i), hence over Q and every
characteristic-zero field. Its fourth-root grading twist also gives
examples over odd-characteristic fields containing an element of
infinite multiplicative order. The full all-degree argument is recorded
at proved/agent level; independent audits remain deferred. The finite
QPA certificates check the seeds, not the full counterexample.
This completes the authorized one-field target. No further field scope,
manuscript, or new campaign is allocated by this outcome.
