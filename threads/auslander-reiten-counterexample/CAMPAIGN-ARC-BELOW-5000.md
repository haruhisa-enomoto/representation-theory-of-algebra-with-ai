# ARC below dimension 5,000

Date: 2026-10-09T17:03:16+09:00
Agent: /root
Status: superseded by owner on 2026-10-09. A 2,480-dimensional rational construction was later recorded in `notes/2026-12-05-110216-a-2480-dimensional-rational-auslander-reiten-counterexample.md`.

On 2026-10-09 the owner replaced this threshold by any improvement on the
then-current dimension 9688. The replacement mandate was
[Improve the current ARC dimension](CAMPAIGN-ARC-REDUCTION.md). The bounds below
remain valid at their recorded scope; exceeding 5000 no longer excludes a
route from the active investigation.

## Owner mandate

The owner changed the active goal to: "make ARC counterexample dimension
smaller than 5k, next target." This replaces the immediate QPA-materialization
task with a sustained quantitative attack inside the existing ARC thread.

Construct a finite-dimensional algebra A over a suitable field and a finite
nonprojective module M such that

    dim A < 5000,
    Ext_A^i(M,M direct-sum A)=0 for every i>0.

The threshold concerns the ordinary algebra. One field suffices. Field and
construction changes are permitted; Q is the current starting field. A smaller
witness, an auxiliary algebra below the threshold, or a finite vanishing window
does not meet the goal. Completion requires a concrete finite construction,
a justified dimension, nonprojectivity, and an all-degree argument for both
Ext vanishings.

The starting construction has dimension 9688 and a displayed witness of
dimension 110, at proved/agent level, as recorded in the
[completed previous campaign](CAMPAIGN-SMALL-ARC.md). Its final action matrices
are not materialized. Inherited and new proofs retain their actual provenance;
independent audits remain deferred under standing research conventions.

Use Python QPA for algebra and module calculations. GAP remains permitted only
if a defect in the Python version is found. No such defect has been established.
There is no numerical token or runtime budget. This mandate neither allocates
another conjecture nor authorizes manuscript edits. Preserve shared work and
commit coherent checkpoints. Return with resolution, an owner dependency, or
an honest unresolved checkpoint; do not replace the target by an easier one.

## Starting reduction problem

The rational construction uses a 200-dimensional selfinjective algebra E and
a side-projective connecting bimodule F of dimension 10896. Its triangular
algebra has dimension 11296; the factor-swap corner has dimension 9688.
The main opportunity is another replacement of the derived induction object
that preserves its evaluation at the chosen simple, or a quotient satisfying
the existing complete-resolution exactness criterion. Other structural
constructions remain within scope. The previous dimension record is a
starting point, not a lower bound.

## Current checkpoint

The [first reduction constraints](notes/2026-10-09-174708-arc-five-thousand-reduction-obstructions.md)
show that the current unreduced F has no projective bimodule summands for any
branch extension. Keeping the current evaluated kernel forces unreduced
triangular dimension at least 5056. The specified one-step two-term core
mutations do not define a tilting receiver despite smaller Euler values.
The [corner projective-freeness argument](notes/2026-10-09-184811-corner-projective-freeness-and-perpendicular-module.md)
now excludes projective-summand cancellation after the factor-swap corner as
well. Relative quotients remain open. The core and its deleted-vertex module
have explicit QPA matrices, but the connecting bimodule is not materialized.
The [endomorphism-seed obstruction](notes/2026-10-09-194502-endomorphism-seed-degree-one-obstruction.md)
also rules out the specified replacement by a 60-dimensional core: its
long initial self-Ext vanishing still leaves Ext¹ in the two-branch
construction. Its full small coefficient is now a QPA object.
The [stable-transport calculation](notes/2026-10-09-204832-stable-transport-and-two-mutation-bounds.md)
justifies transporting the construction through a stable equivalence of the
core, independently of a full triangular tilting complex. The two specified
single-complement mutations nevertheless give raw triangular dimensions at
least 5152 and 9232. Further corners and other transports remain open.
The best dimension at this checkpoint remained 9688; see
[working state](ACTIVE.md) for the next discriminating work and completed
disposable probes.
