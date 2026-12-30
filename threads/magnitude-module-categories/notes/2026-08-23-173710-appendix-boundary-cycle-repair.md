# Appendix boundary-cycle repair

Date: 2026-08-23T17:37:10+09:00
Agent: Codex (GPT-5.6)

## Status

Repair complete/agent. Appendix A of `paper/magnitude-conjecture/main.tex`
now contains the nondegenerate middle-summand cycle argument from the durable
zero-end proof. The repaired manuscript source has SHA-256
`db0eddb13d65783c2f75713d55b9a8b00ba328f6b3b6ef184f6f067147e66b23`.

## Exact repair

After replacing the algebra by the support algebra of the almost-split middle
term `Y`, the proof keeps the sincere indecomposable directing module `W` only
for Ringel's weak-positivity and positive-root inputs. Since the whole `Y` is
sincere over its support algebra, it supplies the summands needed for the two
cycle contradictions.

If `pd Z>1`, Ringel 2.4(1) gives a nonzero map `Q->X` from an indecomposable
injective. Sincerity of `Y` gives a summand `Y_i` with a nonzero map
`Y_i->Q`, and the component `X->Y_i` of the minimal left almost-split map is
irreducible. Thus

```text
Q -> X -> Y_i -> Q
```

contains a forbidden cycle of nonisomorphisms. If a displayed map is an
isomorphism because two terms coincide, that map is omitted; the irreducible
component remains. Hence `pd Z<=1`.

Dually, if `Hom_A(Z,A)` is nonzero, an indecomposable projective `P'`, a
summand `Y_j`, and the irreducible component `Y_j->Z` give

```text
Z -> P' -> Y_j -> Z.
```

The same coincidence guard leaves a forbidden cycle, so `Hom_A(Z,A)=0`.
The support reduction, the Coxeter identity and its handedness calculation,
and the two zero-end conclusions are unchanged.

## Checks

- A fresh Luna-medium proof-focused audit passed the support restriction, both
  cycle arguments including coincident terms, the Coxeter handedness, and the
  final zero-end implications. Its scratch report is
  `.research-scratch/magnitude-module-categories/boundary-cycle-repair-2026-08-23/proof-audit.md`.
- A separately isolated Luna-medium delta reader passed all four bounded
  exposition criteria on the frozen source hash above. Its scratch report is
  `.research-scratch/magnitude-module-categories/boundary-cycle-repair-2026-08-23/delta/report-luna-delta-2026-08-23.md`.
- Every vocabulary flag was inspected. The two new narrow-corpus words,
  `coincident` and `omission`, state the local coincidence guard and introduce
  no paper-specific terminology.
- Two `pdflatex -interaction=nonstopmode -halt-on-error main.tex` runs
  succeeded. The final 18-page build has no document warning, undefined
  reference, or overfull/underfull box report.

## Canonical implications

- The transcription gap recorded in
  `2026-08-23-172139-manuscript-boundary-cycle-transcription-gap.md`
  is closed.
- Appendix A now gives the intended proof of the weak boundary lemma without
  von Höhne, Ringel--Vossieck, or finite-hammock theory.
- The main-body literature shortcut remains part of the approved exposition,
  but it is no longer load-bearing for the logical completeness of the
  manuscript as a whole.
- Claim 21 remains `proved/agent`; no statement or proof organization changed.
