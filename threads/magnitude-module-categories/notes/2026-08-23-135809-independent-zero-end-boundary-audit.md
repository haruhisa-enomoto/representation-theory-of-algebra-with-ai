# Independent audit of the zero-end boundary replacement

Date: 2026-08-23T13:58:09+09:00
Agent: Codex (GPT-5.6), independent subagent; recorded by Codex (GPT-5.6)

## Status

Audit/agent.  No load-bearing gap was found.

## Scope and verdict

The independent subagent checked the proposed local AR-coordinate proof, its
literature inputs, the two applications in the magnitude route, and the fixed
Coxeter obstruction verifier.  The proof validly replaces the von Höhne
citation without finite-hammock or Ringel--Vossieck theory.

The audit recommended stating only the weaker zero-end lemma actually used:
if a simple has multiplicity zero at one end of an almost-split sequence, its
multiplicity at the other end is at most one.  It found three local repairs,
all incorporated in
[`2026-08-23-135659-hammock-free-zero-end-boundary.md`](2026-08-23-135659-hammock-free-zero-end-boundary.md):

1. Ringel's left-module row convention is declared, with passage to the
   opposite algebra for the paper's right-module convention.
2. The exact tau-projective/tau-injective boundary dichotomy is derived from
   Iyama II, 1.4(2), using additivity when both ambient tau endpoints survive.
3. The crossing proof includes the noninjective/nonprojective endpoint guards
   and the converse from every nonambient tau-boundary object to its unique
   crossing-arrow occurrence.

The audit separately checked the support restriction, Ringel's
sincere/directing hypotheses, the projective-dimension and `Hom(Z,A)` cycle
arguments, the Coxeter handedness, and the weak-positivity polarization.  It
also checked the Martínez-Villa--de la Peña/Jans schurian input.  No hidden
finite-hammock theorem was found in this chain.

For literal source independence, the audit also required replacing the old
short note's intermediary Ringel--Vossieck pointer for standardness.  The
promoted replacement now points directly to Ringel 2.4(10)--(11); no result or
quotation from Ringel--Vossieck remains load-bearing.

The Coxeter verifier passed again.  Its conclusion remains deliberately
limited: abstract Coxeter support data do not force boundary thinness, while
the exhibited word is not claimed to come from a module category.

## Canonical implications

- The replacement remains `proved/agent` after independent skeptical audit.
- The current Claim 21 dependency cone contains Iyama, Ringel's directed-
  algebra results, and the classical schurian lemma, but neither von Höhne nor
  Ringel--Vossieck/finite-hammock theory.
