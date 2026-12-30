Date: 2026-07-16T08:06:10+09:00
Agent: claude
Type: computation
Campaign: universal-op-algebraically-closed
Strand: auslander-coordinates
Related strands: long-pivots, faithful-endpoint

# Legal approximation exchange, third iteration: results

## Construction

Implements the synthesis of
`2026-07-16-073213-claude-repair-is-approximation-exchange-synthesis.md`:
for quotient-closed `E` and candidate submodule-closed `F` of the same
size, the rotated module (Tr pieces plus stalk projectives off `F`) is
normalized by **legal exchanges**: a piece with `F`-support or projective
dimension two is replaced by the kernel of a right-minimal epi
approximation from the *remaining summands plus the projectives at
`F`-vertices* (the latter are legal because their shifted stalks are
summands of the ambient two-term object).  Right-minimality is enforced by
dropping any source generator whose top splits into the kernel.
Acceptance: all pieces `F`-support-free with `pd <= 1`, total top count
`n - |F|`, direct sum faithful over `Gamma/(F)`.

New shared machinery (unit-tested): quotient-module Hom solver,
subquotient presentation, pd certificate
(`lib/python/subcat/auslander_category.py`).

## Results (exact, GF(2), stated controls)

| control | #L_Q | unique | none | multi | previous law (v2) |
|---|---:|---:|---:|---:|---|
| A2 | 6 | 6 | 0 | 0 | 6/0/0 |
| linear A3 | 24 | 15 | 5 | 4 | 14/7/3 |
| inward A3 | 24 | 18 | 4 | 2 | 16/6/2 |
| lollipop r3 | 20 | 3 | 17 | 0 | 2/18/0 |

A2 remains a complete unique size-preserving bijection; the unified rule
subsumes the v2 syzygy repair (cover exchange through an `F`-vertex stalk)
and the rest-approximation exchange in one legality discipline, and
right-minimalization removed most spurious summand-count failures.

Failure modes now:

1. **stuck** dominates on lollipop (53 of 60 option attempts): no epi
   approximation exists from the current source set.  On the loop control
   the mechanism needs more sources — the natural candidates are
   left-sided exchanges (cokernels of left approximations, the other
   mutation direction) or honest two-term-complex mutation where
   `H^(-1)`-level maps participate.
2. Residual faithfulness losses and 2-fold ambiguity pairs on the `A3`
   controls, as before but fewer.

## Assessment

The mechanism is converging on the acyclic controls (A2 complete, inward
A3 at 18/24) but the loop sector needs the other exchange direction.
This matches the campaign's standing geography: loops/cycles are exactly
where the general case exceeds the representation-directed one, so the
missing left exchange is not a technicality — it is the cyclic-sector
content of the universal problem.

## Next discriminators

1. Add left exchanges (coker of a left-minimal mono approximation into the
   remaining summands plus `F`-projectives) and alternate directions;
   retest lollipop.
2. If lollipop resolves, run the full battery (loop-two-exits, string
   2-cycle, bowtie, comm-square, crossing, D4) — the machinery is fast
   after signature caching (about 2 seconds per small control).
3. Then attack termination/uniqueness abstractly on the two-term silting
   fan of the Auslander algebra, where the exchange is a walk in the fan
   constrained by the claim-76 acceptance region.

## Reproduction

- Script: `experiments/op-invariance/legal_exchange_normalization.py`
- Command:
  `uv run python experiments/op-invariance/legal_exchange_normalization.py`
- Certificate: `data/op-invariance/legal_exchange_normalization.json`
- Summary: `results/op-invariance/legal_exchange_normalization.md`
- Scope: A2, linear A3, inward A3, lollipop r3 over GF(2); top-count
  summand proxy recorded as such.

## Proposed ledger changes

- Update O13/G3 progress to the v3 table above; record the loop-sector
  left-exchange gap as the exact next obstruction.  No claim-status
  changes.
