Date: 2026-07-16T17:58:23+09:00
Agent: claude
Type: theory+experiment
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# The BUDGET LEMMA: one inequality now implies the knitting converse

Coverage census on hereditary A3: ALL 37 non-closed subsets are
covered by branch (a) (u(Q) negative), branch (c) (unimodularity), or
the PROVED budget trigger [A,Q] + [Q,T] < [X,Q] of note 202815 — the
dichotomy's open case is EMPTY on A3 (zero instances).

## The reduction

    BUDGET LEMMA (target): Lambda rep-finite, E passing unimodularity
    and gate 1 at a first-missing quotient Q = X/A (X in E, all
    intermediate quotients in add E), T = the fake trace of Q.  Then
        [A, Q] + [Q, T]  <  [X, Q].

Given the proved factoring inequality (Schur(A,Q) <= [A,Q] + [Q,T]
- [X,Q]), the BUDGET LEMMA makes Schur(A,Q) < 0.  Consequently: if E
passes ALL gates and were not quotient-closed, a minimal-dimensional
missing quotient Q would exist, and the budget lemma would force a
Schur violation — contradiction.  I.e.

    BUDGET LEMMA  ==>  full knitting converse (gates => closed),
                       for every representation-finite algebra.

The entire E-layer program — singleton theorem, absorption dichotomy,
mixed-E, directed and periodic strata alike — collapses into this one
Hom-counting inequality about a short exact sequence against its own
fake trace.  Intuition for its truth: [X,Q] counts maps landing in
the missing module; [Q,T] counts maps back into E-material, [A,Q]
maps from the kernel; if the two RHS terms could carry [X,Q], the
composite ledger would exhibit Q as numerically E-absorbable, making
u(Q) register Q's self-class — which gate 1's integrality then denies.
Proof attempts should start from the minimal E-cover exactness
(note 201510) and Q-minimality (tops of Q in E).

Status: implied-by data 37/37 on A3; open in general.  This is now
gate A's single sharpest target.

## Proposed ledger changes

- Record the BUDGET LEMMA reduction (coverage census + implication
  chain); gate A's E-layer program pivots to proving it.
