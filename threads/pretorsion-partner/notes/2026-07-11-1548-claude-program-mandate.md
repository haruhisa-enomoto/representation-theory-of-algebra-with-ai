# Pretorsion research program: owner mandate and proposed phases

Date: 2026-07-11
Time: 15:48 JST
Agent: claude
Type: handoff

## Owner directive (2026-07-11, conversation)

The owner lifted the pause on this thread and entered RESEARCH PROGRAM mode
(docs/RESEARCH-MODES.md sec. 3): the agent works as an independent researcher
on pretorsion theories, choosing intermediate questions, definitions, proofs,
and experiments, returning at mathematical milestones. The owner's seed
questions, verbatim in intent:

1. What kind of category appears as the intersection `Z = T ∩ F` of a
   pretorsion theory?
2. Is a pretorsion theory "2-out-of-3" in the triple `(T, F, Z)` — do two
   determine the third? Classify pretorsion theories with fixed T, F, or Z.
3. How many pretorsion theories are there for Dynkin path algebras?
4. What is the relation between `L_Q` and a "canonical" lattice of pretorsion
   THEORIES, if one exists?

Session default effort set to medium by the owner; the agent's stated
recommendation for autonomous program sessions is high (proof-commit moments
higher).

## Triage against the existing ledger (read before working)

- Q1: fragments in rows 3 (canonical flag, K_0 identity) and Frontier 7;
  note Z is an intersection, NOT a bi-closed set (bi-closed = mod(A/I), the
  op-invariance localization theorem) — the gap between these is the content.
- Q2: `(T,F) => Z` is definitional; the real object is the fixed-(T,Z) FIBER
  of the partner relation. Extremes known: `(T, mod A)` is always pretorsion
  with `Z = T` (row 12); minimal partners phi(T) exist computationally
  (row 13; intersection-closure is Frontier 1, the missing theorem).
- Q3: counts exist for A2-A5 + controls (rows 9-10, orientation-dependent,
  op-invariant row 11); NO type D/E counts yet; census machinery + regression
  targets in Frontier 0; A5 needs oracle caching (~14 min).
- Q4: at the CLASS level answered by CFY (row 0: L_t(A) = L_Q(A),
  exact-source matched). The PAIR poset ((T,F) <= (T',F') iff T ⊆ T',
  F ⊇ F') is untouched: lattice-ness, projections, phi/psi as sections,
  position of tors A.
- Standing warnings: row 14b (phi∘psi∘phi = phi is REFUTED by the repo's own
  certificates — do not trust the handoff memo HM on this); no further rad²
  enumeration; no quiver-free CFY distributivity route (owner constraints in
  the dead-ends section).

## Proposed phases (proposed by claude 2026-07-11; owner had not yet given an
explicit go when the session ended — confirm before sustained work)

- P0 resume gate: Frontier 0 regression battery; oracle-payload caching;
  extend the census to record Z per pretorsion pair.
- P1 the middle: Z-structure, realizable Z's on small Dynkin cases,
  fixed-(T,Z) fibers (Q1 + Q2; absorbs Frontier 7).
- P2 the pair-poset: order theory of pretorsion theories (Q4).
- P3 Dynkin census + combinatorics: D4/D5 (E6 if feasible), orientation
  sweeps, count profiles by |Z|, formulas/OEIS; folds in the Bell projection
  conjecture (row 21) and Frontier 5.
- P4 structure theorems: partner intersection-closure (Frontier 1), intrinsic
  phi (Frontier 2), the psi-phi core (Frontier 6).

## Proposed ledger changes

- Thread status: parked -> active (research program, owner 2026-07-11); add
  the four seed questions to the Statement or Frontier; Frontier 0 stays the
  entry gate.
- standing research conventions pretorsion-partner directive updated accordingly (done in the
  same commit, under the lasting-instruction clause).
