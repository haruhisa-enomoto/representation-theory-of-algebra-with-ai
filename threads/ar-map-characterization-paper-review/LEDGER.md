# Thread: review of arXiv:2608.03856

Status: complete (v1 proof audit passed 2026-08-05)
Active mode: none
Last updated: 2026-12-30 (status sync)
Claim catalog: inline
Active state: none

## Paper attribution — 1 October 2026

arXiv:2608.03856v2 retains the AR-bijection characterization and adds conditional Coxeter applications. The existing v1 proof audit is not extended to v2 by this statement check.

Statement and version comparisons: [armap](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#armap). Proofs were not audited in this update.

## Owner direction

Audit Viktória Klász, Markus Kleinau, René Marczinzik, and Judith
Marquardt, *A new characterisation of Auslander-Gorenstein algebras*,
arXiv:2608.03856, and determine whether it settles the repository's
Auslander--Reiten-map characterization conjecture. Maintain the exact version
and proof audit so that later revisions can be compared without silently
inheriting the v1 verdict.

## Conventions

- Audit target: arXiv:2608.03856v1, announced 2026-08-05.
- The paper works over an arbitrary field and uses finitely generated right
  modules.
- A right Auslander--Reiten map is well-defined when every indecomposable
  injective has finite projective dimension and the last nonzero term in its
  minimal projective resolution is indecomposable projective. It is bijective
  when this assignment is a bijection onto the indecomposable projectives.
- Exact TeX line locators refer to
  `references/items/arxiv/2608.03856v1/source/new_main_file_revised_2_.tex`.

## Current theory map

The conjecture-settling part of v1 passes audit. For every finite-dimensional
algebra `A` over any field,

```text
A is Auslander--Gorenstein
    <=> its right Auslander--Reiten map is well-defined and bijective.
```

The difficult converse is proved by turning the terminal-projective bijection
into the simultaneous bounds

```text
id Omega^r(I) <= r,
id P <= r for every indecomposable summand P of P_r(I).
```

Dualizing the resulting finite projective resolution of `D(A)` gives the
Auslander condition on `A^op`; left-right symmetry and the finite
self-injective-dimension criterion then make `A` Auslander--Gorenstein. The
induction and the final side translation are sound. Two compressed passages
are expanded in the [v1 proof audit](notes/2026-08-05-121233-v1-proof-audit.md);
neither is a gap.

This proves Marczinzik's conjecture in a stronger field scope than the
algebraically closed formulation previously recorded in the repository. It
rules out the counterexample target in
[`ar-map-counterexample`](../ar-map-counterexample/LEDGER.md) and removed that
route from the now-dormant
[`phantom-counterexample`](../phantom-counterexample/LEDGER.md) campaign. It
does not prove project `AGC` or module `ARC`, which are different assertions
(both subsequently refuted over every field in `hexagon:2612.03817v1` /
`PALOMAR-2026-12-24-000158`).

The audit did not independently recheck the older sources needed only for the
paper's grade-bijection characterization, nor the separate incidence-lattice
application. Neither is needed for the displayed equivalence.

## Durable claims

| Claim | Status | Exact statement | Evidence |
|---|---|---|---|
| R1: Auslander--Reiten-map characterization | proved/literature | Let `A` be a finite-dimensional algebra over any field, with finitely generated right modules. Then `A` is Auslander--Gorenstein if and only if every indecomposable injective has a finite minimal projective resolution with indecomposable last nonzero term and the resulting assignment is a bijection to the indecomposable projectives. | Klász--Kleinau--Marczinzik--Marquardt, arXiv:2608.03856v1, TeX lines 192--230 and 363--520; [v1 proof audit](notes/2026-08-05-121233-v1-proof-audit.md) |

## Current opportunities

- Check any later arXiv version against the v1 induction and its two classical
  inputs before changing the evidence version.
- No counterexample search remains mathematically live for this
  characterization. Thread closure or another owner-priority change remains
  an owner disposition.
