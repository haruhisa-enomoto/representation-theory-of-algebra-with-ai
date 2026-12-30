# Campaign: complete audit of arXiv:2608.20722v1

Status: complete

Completed: 2026-08-24T11:38:12+09:00<br>
Evidence: [`notes/2026-08-24-113514-v1-complete-proof-audit.md`](notes/2026-08-24-113514-v1-complete-proof-audit.md)

The campaign ended in a pass: no mathematical gap was found in v1.  The
report records the full internal dependency audit, all load-bearing source
checks, the exact repository consequences, and the finite-dimensional versus
all-Artin scope guard.

## Exact target

Audit every mathematical argument in Wen Chang and Quanyu Tang, *Tilting
Completion and Full-Rank Self-Orthogonal Modules*, arXiv:2608.20722v1.  Decide
whether all four principal claimed constructions and all stated consequences
are correct:

1. a faithful full-rank pretilting module with no tilting completion;
2. counterexamples to the Self-orthogonal Wakamatsu-tilting and
   Self-orthogonal Faithful Conjectures;
3. the universal equivalence of those two conjectures; and
4. an almost-full-rank pretilting module with no tilting completion.

The audit uses the paper's finite-dimensional left-module conventions and
checks every passage to opposite algebras against the cited right-module
formulations.

## Scope and exclusions

- The exact target is v1, with later versions compared separately rather than
  silently inherited.
- The campaign covers every proof in the paper, including supporting lemmas,
  rank and indecomposability arguments, homological identifications,
  functoriality, generation arguments, side conventions, and all claimed
  permanence properties.
- Every external result that is logically load-bearing must be checked at its
  exact hypotheses and conclusion in an identified source.  Background-only
  historical citations need bibliographic identification but not a proof
  audit unless they become load-bearing.
- Literature search, scratch reconstruction, and discriminating computations
  are authorized.  A computation can check a bounded identity or example but
  cannot replace a proof of an unrestricted theorem.
- The campaign includes the exact consequences for the repository's frozen FD
  Atlas questions and homological-implication nodes.  It does not broaden into
  proving any neighboring conjecture left open by the paper.
- No manuscript editing, author contact, publication action, or change to
  `proved/owner-checked` is authorized.

## Resolution standard

The campaign is complete only after producing a checkable owner-facing report
that does one of the following.

- **Pass:** verifies every load-bearing argument and citation at the paper's
  stated scope, records any non-load-bearing corrections separately, and
  justifies each repository implication.
- **Fail or partial fail:** identifies every located mathematical gap or false
  claim with exact source locators, explains which downstream theorems and
  conjecture consequences do or do not survive, and audits any independent
  unaffected branches rather than stopping at the first defect.

Absence of an obvious error, numerical plausibility, or verification of only
the main construction is not completion.  The final verdict must survive a
whole-paper dependency regression.

## Return conditions

Return on a complete pass/fail report; on a genuine owner dependency such as a
material scope choice outside this mandate; or on a precise obstruction only
after all safe source, reconstruction, and comparison routes have been
exhausted.  Otherwise continue while a credible in-scope audit step has
worthwhile expected value.
