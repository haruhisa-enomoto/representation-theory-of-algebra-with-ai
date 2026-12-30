Date: 2026-07-16T18:15:50+09:00
Agent: codex
Type: synthesis
Campaign: representation-directed graded OP

# Absorption of the ChatGPT counterexample-search package

## Request and permanent artifact

The owner asked for the recent ChatGPT counterexample note, its README, and
the supplied ZIP to be read and absorbed into the current OP campaign.  The
archive has SHA-256

`5f303670ddd36d417dc00019e3f6a8efd3ffc5b6115b70b7b33a25acdf65bbf3`

and is now extracted permanently, not in a temporary directory, at

`references/derived/chatgpt-op-counterexample-search/op_counterexample_search/`.

The owner-level `ChatGPT_readme.md` and the extracted `README.md` are bytewise
identical.  The README reports 613 full-polynomial runs and 196 additional
nonoverlapping coefficient profiles, with no OP failure
(`references/derived/chatgpt-op-counterexample-search/op_counterexample_search/README.md`
lines 9--28).  It explicitly describes the characteristic-two and
classification limitations at lines 50--55.

## What the closure engine actually tests

The core engine solves the full module-homomorphism equations over `GF(2)`
(`op_search.py` lines 163--185).  For every ordered pair `(X,Y)`, it spans all
images of all maps `X -> Y` and all row functionals of all maps `X -> Y`
(lines 188--215).  For a selected additive subcategory `E`, it then tests:

- quotient closure by whether the sum of traces from all `X in E` fills an
  omitted target `Y`;
- submodule closure by whether the row functionals of all maps from an omitted
  source `Y` to all `X in E` span `Y*`, equivalently whether their joint kernel
  is zero.

The subset dynamic program at lines 222--260 uses these full spans.  Thus the
test is direct-sum-safe: it includes collective epimorphisms and collective
monomorphisms and is not an arrow-reachability proxy.

For a gentle presentation, the transition graph is required to be acyclic,
so the string language is finite, and strings are enumerated modulo inversion
(`op_search.py` lines 31--79).  Within the standard string-algebra
classification this gives the complete indecomposable list and remains valid
after extension from `GF(2)` to its algebraic closure.  The hereditary-Dynkin
representatives used in the tilted `D_n` construction are Schur root
representations and likewise have the expected absolute behavior.  The
preprojective and Brauer scripts instead enumerate all `GF(2)` orbits only in
dimension vectors with coordinates at most two and test idempotents over
`GF(2)` (`preproj_a3_search.py` lines 60--118 and
`brauer_line3_search.py` lines 13--62).  Their asserted completeness and
absolute indecomposability after scalar extension therefore still use the
README's stated standard 12-object classifications; the scripts alone do not
prove those two facts.

## Retained evidence and independent reruns

The archive does not retain a per-run output for every headline run.  Its
retained JSON and the present independent audit give the following exact
scope.

| family | evidence now checked | result |
|---|---|---|
| gentle/string | retained full polynomials for 300 distinct presentations, `7 <= n <= 18` | zero Q/S polynomial mismatches |
| tilted `D4` | retained full polynomials for all 20 tilting choices, `11 <= n <= 12`; independently rerun | all 20 reproduce exactly, ignoring timings; zero mismatches |
| tilted `D5` | retained ranks and coranks 3 and 4 for all 77 tilting choices, `14 <= n <= 20` | zero profile mismatches |
| preprojective `A3` | independently rerun the package's bounded orbit enumeration | 12 objects, `R_Q=R_S`, 147 closed sets on each side, 42 common |
| three-edge Brauer line | independently rerun the package's bounded orbit enumeration | 12 objects, `R_Q=R_S`, 147 closed sets on each side, 44 common |

Both 12-object reruns produce

`[1,3,7,13,18,23,23,21,17,11,6,3,1]`.

In particular, the preprojective control confirms the note's useful
adversarial feature: the common polynomial is nonpalindromic, while the Q- and
S-closed families have only 42 common members.  Equality is not caused by
the two closure systems being identical or nearly identical.

The cycle-focused gentle, Nakayama, radical-square-zero, eleven full tilted
`D5`, larger-gentle profile, and sampled tilted `D6` runs are supported here by
code and the README report, but not by retained per-run output.  They are
therefore recorded as reported scope, not upgraded to independently verified
computation by this absorption.

The reproducible audit is

- `experiments/op-invariance/chatgpt_counterexample_package_audit.py`;
- `data/op-invariance/chatgpt_counterexample_package_audit.json`;
- `results/op-invariance/chatgpt_counterexample_package_audit.md`;
- command: `uv run python experiments/op-invariance/chatgpt_counterexample_package_audit.py`.

## The Hom-matrix criterion claim

The ChatGPT note reports a pointwise check of the Hom-matrix principal-pivot
criterion on 127 module categories.  In the supplied archive, however, the
only implementation of that criterion is `numerical_sets` in
`tilted_d4_search.py` lines 301--325.  It uses `astype(float)`,
`numpy.linalg.det`, a tolerance, and `numpy.linalg.inv`; the archive contains
no retained output for this test and no supplied implementation of the other
reported 107 categories.  Hence the package does not by itself certify the
127-category pointwise claim as an exact computation.

This does not reopen the current representation-directed theoretical gate.
Claim `op-invariance:93` already proves the numerical closure criterion over an
algebraically closed field by the Hom-order/Zwara degeneration argument and
uses exact rational arithmetic in its independent fixed-control computation.
The unverified portion of the ChatGPT package concerns additional evidence,
especially outside the directed scope, rather than a missing premise of the
current proof campaign.

## Campaign absorption

The package is valuable as a permanent regression battery and as evidence that
nonpalindromicity, self-injective behavior, collective generation, and very
different Q/S closure families do not immediately break OP.  It does not give
a proof, a counterexample, or a new number-free mechanism.  It therefore does
not alter the current owner-directed route: the bounded searches remain
controls, while the active proof gate is still the marked occurrence-window
covering/ownership and categorical overlap-coherence problem in complete
Iyama characteristics (claims 99--106).

In particular, this absorption should not trigger another progression through
larger indecomposable counts.  The preprojective and Brauer controls are useful
stress tests if the occurrence-pushout construction is later implemented
outside the directed setting; the `D4` and `D5` data can serve as directed
regressions for any proposed AR-combinatorial identity.

## Proposed ledger changes

1. Add a durable computational package claim recording exactly the retained
   and independently rerun scopes above, while marking the README-only runs and
   the 127-category numerical-criterion statement as reported/unverified.
2. Add the package to the active campaign only as a regression battery; do not
   change the occurrence-window/AR-combinatorial lead or revive size-by-size
   counterexample hunting.
3. Synchronize `LEDGER.md`, `CLAIMS.md`, and `ACTIVE.md` through this note.
