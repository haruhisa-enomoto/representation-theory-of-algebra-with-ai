# Campaign parked: proof wall and handoff

Date: 2026-08-05T21:11:39+09:00
Agent: Codex (GPT-5)

## Disposition

The owner parked the full-resolution campaign on 2026-08-05. The conjecture
has neither been proved nor refuted. The campaign reached a sharply localized
but genuinely nontrivial wall: regular-coresolution purity must be used to
prevent cancellation of the terminal homological contribution of an
indecomposable injective.

## Strongest reusable position

Assume the regular right injective coresolution is pure. Every simple `S` is
perfect, and injective composition factors satisfy

```text
[I(S):T] != 0  =>  pd T >= pd S.
```

The grade-image modules have a perfect matching on their full composition
supports. A perfect matching using only their tops would prove Auslander
regularity through the Auslander--Reiten-map theorem of
arXiv:2608.03856v1. The unresolved promotion from composition factors to top
factors is one exact form of the wall.

Equivalently, let `I` be an indecomposable injective which is pure of grade
`g` and has `pd I=d`. Purity would imply Auslander regularity if one could
prove either of the following:

1. `d=g` directly;
2. if `d>g`, then `I` contains a nonzero submodule of grade `d`.

The second formulation is strongly supported by the exact four-vertex audit:
all 188 indecomposable-injective occurrences over simple-perfect algebras in
that census contain a grade-`pd I` submodule. This is Claim 5, not a universal
proof.

## Why standard machinery does not cross the wall

- In the bidualizing spectral sequence, the terminal corner
  `Ext_{A^op}^d(Ext_A^d(I,A),A)` is the natural source of the desired
  grade-`d` submodule, but its survival requires control of incoming
  differentials. Björk obtains that control from the Auslander condition, so
  importing his purity criterion here would be circular.
- Ajitabh--Smith--Zhang require two-sided essential purity and an exact
  dimension function, neither supplied by the one-sided hypothesis.
- Gélinas's higher Auslander--Bridger sequence isolates the higher evaluation
  map
  `I -> Ext_{A^op}^g(Ext_A^g(I,A),A)`, but the needed injectivity (already on
  the essential socle) is not automatic. The closely related triple-evaluation
  retraction is conjectural in that source.
- Miyachi, *Injective Resolutions of Noetherian Rings and Cogenerators*,
  Proc. AMS 128 (2000), Theorem 2.2 and Corollary 3.10, shows that injectives
  of projective dimension at most `n` are summands of the first `n` terms of
  the regular injective resolution. Theorem 4.1 characterizes the Auslander
  condition by `fdim E(M) <= fdim M`. In the finite-dimensional setting this
  reformulates the missing upper bound `pd I^i<=i`; it does not establish it.

## Search evidence accumulated after the last promoted census

The following searches found no counterexample. Except for Claim 5, they are
recorded as exploratory handoff evidence rather than promoted claims because
their disposable scripts or complete stdout were not retained.

- Three targeted `GF(2)` extension strata of the unique four-vertex near miss
  closed 3,704 presentations: 923 sink extensions, 923 source extensions, and
  1,858 presentations obtained by duplicating one base arrow. All failed a
  necessary purity test.
- Linear Nakayama algebras through eight simples gave 7 hereditary
  Auslander-regular cases and 618 nonhereditary failures of simple perfection.
  In the bounded cyclic sweep, 415 cases had infinite or over-bound projective
  dimension and all 297 finite cases failed simple perfection.
- The completed five-vertex forward-monomial mask ranges `[0,896)` comprise
  14,196 labeled presentations over `GF(2)` at dimension cap 10. There were
  13,444 `SIMPLE_FAIL`, 724 `TERM_FAIL`, 25 `SUMMAND_FAIL`, and 3
  `AUSLANDER` outcomes, with no `UNENUMERATED`, error, or candidate. Hence the
  cap did not truncate any completed case. Mask range `[896,1024)` was not
  completed and must not be counted as searched.
- Across the 190-presentation exact four-vertex census, all actual modules
  `Ext_A^q(I,A)` arising from positive-projective-dimension injectives in the
  47 simple-perfect algebras satisfied the ordinary lower bound
  `grade Ext_A^q(I,A)>=q`. Pure nonperfect modules did occur at grade zero,
  but none was injective; thus the injectivity hypothesis cannot simply be
  discarded.

The five-vertex sweep is reproducible with
`experiments/pure-coresolution-auslander-regularity/monomial-n4-sweep.py`, whose
mask-range options were retained. The completed exclusive-end ranges were
`0:128`, `128:256`, `256:384`, `384:512`, `512:640`, `640:768`, and
`768:896`, using `--vertices 5 --dimension-cap 10`.

## Best restart point

The highest-value restart is theoretical, not a wider undirected census:
prove the local terminal-grade-submodule lemma under simple perfection, first
for a pure injective envelope of grade zero and then by induction on the grade.
An alternative is to show that the higher evaluation map is nonzero on the
essential socle and has no kernel there. A new computational stratum is useful
only if it distinguishes one of these mechanisms; the unfinished five-vertex
range is not, by itself, a reason to resume.

## Canonical implications

- The thread is parked with the conjecture open.
- Claim 5 preserves the exact finite support for the terminal-grade-submodule
  mechanism.
- `ACTIVE.md` is removed because there is no live complex run; this note and
  the ledger are the restart state.
