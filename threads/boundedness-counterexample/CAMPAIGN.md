# Campaign: finite-projective-dimension Boundedness counterexample

Date: 2026-10-07T16:12:16+09:00
Agent: /root
Status: resolved on 2026-12-02, with a counterexample at proved/agent level. See the [construction](notes/2026-12-02-212456-finite-interval-counterexample.md) and [field scope](notes/2026-12-02-213437-finite-intervals-in-positive-characteristic.md).
Authorization: the owner's 2026-10-07 request to attack the finite-pd
Boundedness proposal as a campaign, use a suitable existing thread or create
one, set a goal, and begin.

## Exact target

Construct an ordinary finite-dimensional algebra A over a specified field k
and a finite basic right A-module T such that

```text
pd_A T < infinity,
Ext_A^i(T,T)=0 for every i>0,
|T| > n(A).
```

Here |T| counts pairwise nonisomorphic indecomposable summands and n(A)
counts simple right modules. All ordered pairs of summands must satisfy
the positive Ext vanishing. This is the finite-projective-dimension
restriction of the Boundedness Conjecture already recorded in this thread,
not the unrestricted assertion refuted by the OpenAI symmetric example.
Current claim 1 gives an equivalent construction target over an
algebraically closed field: an oversized presilting object in K^b(proj A),
followed by the explicit finite-pd module conversion.

## Scope and initial approach

The owner resumes this thread for a full-resolution refutation campaign.
There is no field, algebra-dimension, vertex-count, or projective-dimension
bound. The September 13 stop no longer applies to this exact target; the
other parked campaigns are not resumed.

Use the abstract methods of the OpenAI constructions as initial inputs:
design homological cancellation data, realize the finite diagram with its
relation homotopies, and pass to an ordinary finite-dimensional algebra.
The local source is ../openai-math at the frozen commit recorded in the
OpenAI audit thread. Begin by deriving a perfect-object version of the
triangular conversion and testing its effects on all pairwise Ext groups,
finite projective dimension, and the summand excess |T|−n(A). The existing
polarized NRS and naturality obstructions are inputs, not a search queue.
Changing construction methods within the exact target is authorized.

Source verification, literature checks for this existing target, scratch
mathematics, implementation, exact QPA computations, and durable research
records are permitted. The source exclusions in standing research conventions apply.
Independent proof audits remain deferred. No manuscript editing, broader
theory program, or different conjecture is authorized by this contract.
No numerical token or elapsed-time budget was requested.

## Resolution standard

Completion requires defining A and T and proving finite dimension, the
finite projective resolution, vanishing of every positive self-Ext, and
the strict summand-count excess. A symbolic family or construction theorem
is sufficient when its defining choices and proofs supply such a witness.
For a computational witness, preserve the mathematical note, local
machine-checkable certificate and small verification program required by
docs/COMPUTATIONS.md. A finite Ext calculation is complete only when an
independently established projective-dimension bound covers all remaining
degrees. Establish indecomposability and distinctness before counting.

An oversized presilting object counts only after the hypotheses and actual
module output of claim 1's conversion have been supplied. A new reduction,
excluded family, realization theorem missing the rank inequality, or
unverified candidate is progress. An existing literature resolution is a
target-eligibility correction and requires returning to the owner, not
declaring campaign success.

## Persistence and return conditions

Continue while a credible in-scope construction or discriminating test has
worthwhile expected value. Failure of one route calls for a materially
different in-scope route. Keep the goal active until the exact target is
achieved or its tool-defined status conditions apply; do not equate a
checkpoint or a narrower theorem with completion.

Return for a genuine owner dependency, an established exact resolution,
or a precise obstruction with diminishing expected value after meaningful
alternatives. An unresolved handoff states the strongest reliable result,
the remaining mathematical gap, and the next discriminating construction.
Preserve shared work and commit scoped canonical checkpoints under
docs/RECORDS.md.
