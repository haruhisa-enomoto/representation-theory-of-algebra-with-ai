# abstract_convex_sperner_v1 + jp_sperner_hunt — strongly Sperner FAILS for abstract convex geometries; all ≤4-point geometries pass

- Scripts: `experiments/bh-campaign/abstract_convex_sperner.py` (exhaustive
  ≤ 4-point census), `experiments/bh-campaign/jp_sperner_hunt.py`
  (witness verification + seeded random hunt over ideal lattices)
- Commands: `uv run python experiments/bh-campaign/abstract_convex_sperner.py 4`,
  `uv run python experiments/bh-campaign/jp_sperner_hunt.py 200`
  (repo root, 2026-07-12; no GAP — pure combinatorics via
  `subcat.sperner.dk_flow`)
- Data: `data/bh-campaign/abstract_convex_sperner_v1.json`,
  `data/bh-campaign/abstract_sperner_failures_v1.json`
- Program note: `threads/bh-campaign/notes/2026-07-12-2245-claude-abstract-sperner-refuted.md`

Conventions: convex geometry = intersection-closed family with ∅ and E,
upward-accessible, graded by cardinality; strongly Sperner ⟺ Greene–
Kleitman `d_k` = sum of the `k` largest Whitney numbers for every `k`.

## Results

1. **Exhaustive small census** (m = ground-set size): every convex
   geometry with m ≤ 4 is strongly Sperner — 3 (m=2) + 22 (m=3) + 485
   (m=4), zero failures. Enumerator cross-check against ledger row 6:
   485 geometries, 64 BH failures, 6 unimodality failures — exact match.
2. **Refutation at larger size**: strongly Sperner FAILS for abstract
   convex geometries, already for DISTRIBUTIVE lattices `J(P)`:
   - `p = 7` poset witness with 18 ideals, Whitney `[1,2,3,3,2,3,3,1]`:
     **plain Sperner (k = 1) fails** — max level 3, explicit 4-antichain
     (verified by brute force, independent of the flow code);
   - `p = 6` witness (18 ideals) failing at k = 2; `p = 8` witness
     (36 ideals) failing at k = 5.
   - Seeded random hunt (seed 20260712): 11 failures in 200 random ideal
     lattices — failures are not rare at this size.
