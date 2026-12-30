Date: 2026-07-11 23:27 JST
Agent: codex
Type: handoff

# Campaign correction: field-flexible representation-finite resolution

Owner approved the Codex ultra campaign in conversation on 2026-07-11 and
corrected the field quantifier before saying "Go for it!".  This note is a
control-plane addendum to
`2026-07-11-1905-claude-campaign-mandate.md` and
`2026-07-11-2025-claude-scope-correction-rep-finite.md`.

## Exact corrected target

It is enough to settle the conjecture in **one coherent field setting**.
Thus either of the following completes the campaign:

1. prove that `wide(A)` is strongly Sperner (equivalently Peck, using the
   known rank symmetry and unimodality input) for every representation-finite
   finite-dimensional algebra `A` in a specified field setting, for example
   for algebras over algebraically closed fields; or
2. give one representation-finite counterexample over any field, including a
   finite field, with the required algebra/antichain certificate and
   re-verification script.

A theorem uniform over all fields is not required.  A stronger SBD theorem is
allowed but not required.  The completion exclusions and route/tooling
guardrails of the approved mandate remain in force: bounded verification or a
narrower algebra class does not complete; the Exchange-Rule Problem is not a
committed route; the banned FDB fork and suspect 231-case dataset are not
evidence.

## Conventions (copied verbatim from the ledger)

Conventions: Λ τ-tilting finite, n = #simples. wide(Λ) ≅ semibricks via W ↦ S(W), graded by rk(W) = |S(W)|, Whitney numbers w_k; ≅ core label order (CLO) of tors Λ; = shard order Ψ(W) for preprojective Π(W); = NC(W) for hereditary Dynkin. SBD = symmetric Boolean decomposition in the SUBPOSET sense (SBD ⇒ SCD ⇒ Peck ⇒ strongly Sperner). Core = wide with no free simples; hermit = brick Hom-connected to all other bricks; μ(B) = Filt(B ⊕ S_{m(B)}) (n=3); coatoms are Serre/mixed/deep. Socle step: I = kx 1-dim two-sided socle ideal, induction Λ/I → Λ; arrow step: x = maximal arrow a: i→j; a coatom is NEW iff its defining semibrick PAIR meets the new (x-active) bricks. Hall(H) = Hall on the new-layer graph alone. (H*) = "every new brick of length ≥ 4 at the step lies in a coatom whose defining pair contains a new brick". Tooling (owner directives, CODEX.md entries 188/189/193/204): ONLY the owner's Kotlin FD-applet (`archive/2026-07-11-structural-reset/agents/fd_applet_api.md`; enumerators special-biserial-only) or QPA (cyclic quivers: GBNPGroebnerBasis idiom); the FDB-Applet fork is banned; no hand-rolled algebra arithmetic. Cited "memo NNN"/"entry NNN" = CODEX.md milestone numbers (the 314–324 fork does not affect the 51–56/144/179–209 range used here); evidence is cited by filename.

## Campaign stance and return contract

The stance is SPLIT, prove-major.  Multi-agent routes remain independent until
they produce concrete statements, and inherited `proved/agent` inputs are
audited before final use.  A campaign return must contain an exact resolution,
a concrete rigorous intermediate result, or a forced handoff with exact gaps;
one failed wave is not a stop condition.

## Proposed ledger changes

- Campaign control only: replace any universal-field reading of the active
  target by the field-flexible completion contract above.  No mathematical row
  changes.
