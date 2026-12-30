# cyclotomic_law_sweep_v1 — palindromic ⟹ cyclotomic-product: 278/278 on the full stored corpus; q-integer refinement separates

- Script: `experiments/bh-campaign/cyclotomic_law_sweep.py`
- Command: `uv run python experiments/bh-campaign/cyclotomic_law_sweep.py`
  (repo root, 2026-07-12; pure exact integer arithmetic, no GAP)
- Data: `data/bh-campaign/cyclotomic_law_sweep_v1.json`
- Program note: `threads/bh-campaign/notes/2026-07-12-2330-claude-cyclotomic-law-sweep.md`

Conventions: corpus = all lists of nonnegative ints of length ≥ 3 with
first = last = 1 under keys containing `profile`/`rank_poly` in any JSON
under `data/` (recursively), EXCLUDING `data/bh-campaign/` (self-outputs
and abstract-geometry vectors — an earlier over-broad harvest that also
matched `whitney`/`poly` keys produced 316 spurious "violations", all
non-algebra vectors; the key restriction plus exclusion removes them).
Palindromic = reciprocal. Cyclotomic test = greedy exact division by
`Φ_d`, `2 ≤ d ≤ 600` (covers all `Φ_d` of degree ≤ 100). q-integer test =
greedy division by `[k]_q` with nonnegative quotients.

## Results

1. Corpus: 508 distinct stored profile vectors; 278 palindromic.
2. **Cyclotomic-product law (row 28): 278/278 confirmed, zero
   violations** — independent implementation and larger/deduplicated
   corpus vs the 2026-07-10 check (281 with repeats).
3. Refinement: ≥ 208 of the 278 are products of q-integers `[k]_q`
   (greedy lower bound); ≥ 70 are cyclotomic products that the greedy
   q-integer test rejects — the law's natural class is the full
   cyclotomic monoid, strictly larger than the Weyl-like `[k]_q` monoid.
4. Direction ⟸ of the law is a proof, not data: `R_A(1) = #closed
   sets > 0` excludes `Φ₁`, and every `Φ_d`, `d ≥ 2`, is reciprocal, so
   any cyclotomic-product profile is palindromic.
5. Equivalent open form (Kronecker): every palindromic profile has all
   roots on the unit circle (Mahler measure 1).
