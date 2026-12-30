# ChatGPT inbound migration and audit boundary

Date: 2026-08-06T20:42:46+09:00
Agent: codex
Thread: beligiannis-nakayama-audit
Status: inbound triage; no new mathematical claim

## Provenance

The owner supplied a ChatGPT response about a remembered source concerning
homological conjectures. The response is preserved at
`chatgpt-homological-conjectures.md`,
with a provenance header added on receipt. Its response body was otherwise
left unchanged.

The owner authorized a new thread whose eventual target is the exact audit of
Beligiannis Lemma 6.19(3) and the reported implication to the Nakayama
conjecture. A fresh inspection of that lemma was not required for this initial
migration.

## What the inbound reports

The response attributes the following narrative to secondary sources:

1. Marczinzik observed that Beligiannis Lemma 6.19(3) would imply the Nakayama
   conjecture (`NC`).
2. The lemma or its derivation has a gap, so it cannot presently be used as a
   proof of `NC`.
3. A counterexample to the lemma would produce a counterexample to the
   generalized Nakayama conjecture (`GNC`).
4. Kvamme--Marczinzik isolate an intermediate `KMC`/Co-Gorenstein condition
   and obtain a chain summarized in the inbound as
   `GNC => KMC => NC`.
5. Sauter's handout and Kvamme's talk abstract are proposed as the most direct
   historical accounts; Grevstad and Chen are proposed to explain other parts
   of the owner's remembered source description.

Every item in this list remains attributed to the inbound unless independently
identified below.

## Audit against existing canonical state

This migration did not inspect Beligiannis Lemma 6.19(3). Accordingly, the
lemma's exact statement, proof, and alleged consequence for `NC` remain
`unverified`. The claimed counterexample consequence for `GNC` also remains
`unverified`.

The repository does already contain two useful pieces of state:

- The bibliographic identity and a prepared derivative of Beligiannis's 2000
  paper are recorded in the earlier
  [`expanded implication-map audit`](../../homological-implications/notes/2026-07-21-040114-expanded-map-and-source-audit.md#35-co-gorenstein-symmetry-and-refuted-converse).
  That earlier work checked other portions of the paper; local availability and
  those checks do not certify Lemma 6.19(3).
- [`homological-implications:9`](../../homological-implications/CLAIMS.md#9-kvamme--marczinzik-co-gorenstein-chain)
  source-checks the adjacent fixed-algebra chain
  `GNC_L(A^op) => KMC_L(A) => NC(A)` for Artin algebras. The passage to `A^op`
  is essential, and the cited primary source does not establish the inbound's
  unqualified same-side arrow `GNC_L(A) => KMC_L(A)`.

Thus the inbound is useful as a map of questions and source leads, but its
central Beligiannis narrative is not yet mathematical evidence. In particular,
the existing Kvamme--Marczinzik audit cannot be used as a substitute for the
paper-level audit requested for this thread.

## Disposition

The new thread owns the exact Beligiannis-lemma and Nakayama-implication audit.
The broader source-checked conjecture graph remains owned by
`homological-implications`; this thread should cite and, if necessary, propose
corrections to that primary catalog rather than duplicate its claims.

No claim catalog is created at this checkpoint. A future source audit should
admit a claim only after it fixes the exact statement, hypotheses, module side,
logical scope, proof status, and checkable source locator.
