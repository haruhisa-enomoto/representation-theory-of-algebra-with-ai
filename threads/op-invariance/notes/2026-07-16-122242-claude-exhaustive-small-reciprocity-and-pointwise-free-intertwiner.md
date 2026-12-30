Date: 2026-07-16T12:22:42+09:00
Agent: claude
Type: computation
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot
Related strands: mesh-pivots

# Exhaustive small-n reciprocity; the intertwiner is pointwise-free

## Exhaustive verification (agent-built, self-checked)

`experiments/op-invariance/exhaustive_small_tq_reciprocity.py` enumerates
ALL valid valued translation quivers with `n <= 5` vertices (valuations
`(1,1)`, loops included) up to isomorphism, via sigma-orbit closure of the
incidence pairing, with brute-force cross-checks at `n <= 3`, an OEIS
count check for the empty-tau classes, and Bareiss/fraction determinant
cross-validation.  Result:

| n | valid up to iso | unimodular K | IT A-D | reciprocity failures |
|---|---:|---:|---:|---:|
| 1 | 4 | 2 | 1 | 0 |
| 2 | 30 | 11 | 2 | 0 |
| 3 | 348 | 100 | 4 | 0 |
| 4 | 9,043 | 2,046 | 7 | 0 |
| 5 | 687,004 | 125,069 | 14 | 0 |

**The valid-mesh reciprocity conjecture holds exhaustively at `n <= 5`:
zero failures on 127,228 unimodular valid quivers.**  Side observation
from the raw data: every IT-A-D specimen was automatically unimodular.
Combined with the 660-specimen random sweeps at caps 8 and 11
(`2026-07-16-115905-...md`), the conjecture now has exhaustive small
scope plus randomized mid scope, with every known failure ever produced
lying outside Definition-1.7 validity.

## The intertwiner is pointwise-free at quiver level

Probing the three slide-unbalanced specimens of
`2026-07-16-120443-...md` for vertex permutations exchanging the two
numerical families:

- specimen 0 (`n=6`): exactly two permutations work, `(2 5)(3 4)` and
  `(0 1)(2 5)(3 4)`;
- specimen 2 (`n=7`): six permutations work, all containing
  `(1 5)(3 4)`;
- **specimen 1 (`n=7`): NO permutation exchanges the families.**

So even for the numerical families of valid translation quivers, the
reciprocity is not induced by any vertex bijection in general — the
mechanism must transport configurations, not vertices, matching both
claim 77 and the recorded tau-mesh program's prediction
(`2026-07-12-1352-...md`, section 5) that the intertwiner is the ladder
pairing "along characteristics".  An eta-ladder (Nakayama-pairing)
computation on specimen 0 is consistent: the working involution pairs
vertices through composites of `tau` and the eta-endpoint map; but
specimen 1 shows any such law must act on subsets/configurations, not
pointwise.

## State of the two gates

- **Reciprocity gate**: reduced to the valid-mesh conjecture; evidence
  exhaustive (`n <= 5`) + randomized (caps 8, 11) + all real controls;
  proof search redirected to graded/characteristic-transport arguments in
  the recorded phi-calculus, with the additive-cone description
  (projective `H`-rows freely generate) as the sharpest algebraic handle.
- **Knitting gate**: unchanged; attack with the [I3] ladder theorems per
  the tau-mesh program.

## Reproduction

- `uv run python experiments/op-invariance/exhaustive_small_tq_reciprocity.py`
  -> `data/op-invariance/exhaustive_small_tq_reciprocity.json`,
  `results/op-invariance/exhaustive_small_tq_reciprocity.md` (runtime
  about four minutes; all self-checks printed).
- Permutation probe: inline (recorded in this note); specimens listed in
  `data/op-invariance/mesh_pivot_reciprocity_sweep.json` and
  `2026-07-16-120443-...md`.

## Proposed ledger changes

1. Extend the O14/claim-93 evidence with the exhaustive `n <= 5`
   verification (verified-computationally, exact scope above) and the
   pointwise-freeness of the intertwiner (specimen 1).
2. Record the side observation IT-A-D implies unimodular `K` on the
   enumerated scope as a lead for the knitting gate.
