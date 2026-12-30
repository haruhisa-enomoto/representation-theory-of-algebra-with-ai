# Finite-dimensional conventions in the magnitude paper

Date: 2026-09-13T13:29:45+09:00
Agent: Codex (GPT-6)

The owner authorized the checked finite-dimensional specialization and removal
of routine left/right conversion commentary. The revised manuscript source is
`1d64437830ee8242d26f84c8983de8275c5c2d8b`; writer compilation and reference checks pass. Independent review
remains pending under the writer-only instruction. No subagent was used.

## Source check and correction

Osamu Iyama, *The relationship between homological properties and representation
theoretic realization of Artin algebras*, Algebras and Representation Theory 8
(2005), 1–45; checked in versioned source math/0307392v1,
`references/items/arxiv/math0307392v1/source/TAU4new.tex`:

- Lines 474–500, Section 2.2 and its proof: the realization is obtained from a
  finitely generated projective Q as End_Gamma(Q), with functor Hom_Gamma(Q,-).
- Lines 642–675, Section 3.2: the faithful realization and its projective
  objects are identified using this construction.
- Lines 679–736, Sections 3.3–3.4: the projective-socle realization uses that
  construction and the indicated equivalences of conditions.

Consequently, when Gamma is finite-dimensional over k, the constructed algebra
is finite-dimensional over k and the Hom functor is k-linear. Taking opposites
and k-duals does not change this conclusion. The fixed-field specialization
is justified directly by the source construction. The writer's initial concern
that extra reconstruction was needed merely to return to k was unnecessary.

The paper now uses finite-dimensional k-algebras and k-linear equivalences
in its realization statements, and a k-basis in the annihilator argument.
The existing Yoneda lemma still identifies the specific functor used for
subspace representations. Routine remarks about the sources using left
modules were removed. The two beta invariants remain distinct because both
bounds are used. No main theorem, F1, Lean, or computation status changed;
no data file was produced.
