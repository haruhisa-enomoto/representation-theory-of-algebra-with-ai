Date: 2026-07-16T07:30:56+09:00
Agent: claude
Type: counterexample
Campaign: universal-op-algebraically-closed
Strand: auslander-coordinates

# The two-sided perpendicular-support skeleton starves in middle layers

## Outcome

The purely combinatorial candidate skeleton for the universal Q/S
correspondence — pair quotient-closed `E` with submodule-closed `F` of the
same size subject to the two-sided support-perpendicularity constraints

    F subset of E union Eperp(E),    E subset of F union coPerp(F),

with `Eperp(E)` the objects receiving no nonzero map from `add E` and
`coPerp(F)` the objects admitting none into `add F` — is **refuted**: the
bipartite layer graphs have NO perfect matching in middle layers on almost
every control.  Exact per-layer perfect-matching counts (GF(2) scope,
fifteen controls): already linear `A3` dies at layers 4-5, inward `A3`
likewise; lollipop, loop-two-exits, the string 2-cycle, bowtie, the
commutative square, hereditary D4, crossing, star-tail all starve in their
middle layers, while the small Nakayama-type controls (A2, `k[x]/x^2`,
cyclic C3 `rad^2`, Nakayama A4 `rad^2`) survive.  Where matchings do
exist the counts are astronomically non-unique (e.g. commutative square
layer 3: 844,566,008), so the skeleton also has no rigidity.

Two consequences:

1. The module-level zero-kill law
   (`2026-07-16-072508-claude-syzygy-repaired-dual-rotation-partial-law.md`)
   resolves many `E` in exactly the layers where this skeleton starves, so
   the working mechanism genuinely uses module data — the syzygy repair
   moves support beyond the perpendicular envelope, and that movement is
   essential, not an artifact.
2. Middle layers are again the hard zone (the boundary layers 0, 1, n-1, n
   always match), consistent with the coefficient boundary of claims
   10/29/35 and the violation-distribution failure geography of claim 77.

## Reproduction

- Script: `experiments/op-invariance/perpendicular_support_matching.py`
- Command:
  `uv run python experiments/op-invariance/perpendicular_support_matching.py`
- Certificate: `data/op-invariance/perpendicular_support_matching.json`
- Summary: `results/op-invariance/perpendicular_support_matching.md`
- Exact scope: the fifteen listed fixed algebras over GF(2); matching
  counts exact for layers of width at most 22, Hall feasibility exact
  everywhere.

## Proposed ledger changes

- Append to claim 77's failure map: the two-sided perpendicular-support
  skeleton admits no perfect matching in middle layers (linear A3 minimal;
  fifteen-control scope), so no support-perpendicularity-only mechanism can
  realize the correspondence; `verified-computationally`.
