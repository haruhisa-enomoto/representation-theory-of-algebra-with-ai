# Rank-three numerical census

Date: 2026-09-06T06:40:44+09:00
Agent: Codex
Status: verified-computationally

The program exhausts all `7⁶ = 117,649` numerical data in the notation of
Aoki–Higashitani–Iyama–Kase–Mizuno III, arXiv:2508.18678v1.
It applies Table 1 and every symmetry of Propositions Gen A and Gen X,
then compares the surviving orbit representatives with all 61 numerical
matrices in the versioned source table. Exact locators are
`Tables/table_15list.tex` and `5_proof_mainthm.tex:32–241`.

```sh
uv run python experiments/g-fan-classification/rank_three_data.py --out data/g-fan-classification/rank-three-data.json
```

Backend: deterministic Python 3.12.11; integer and string combinatorics.
Input: `references/items/arxiv/2508.18678v1/source/`.
Output: `data/g-fan-classification/rank-three-data.json` (local, ignored).
Pairs are ordered `01,02,10,12,20,21`; each three-digit code is `(l,r,h)`.
Opposite transposes the pair and interchanges `l,r`. Table 1 is oriented;
its reverse is tested by another permutation.

The decisive invariants are 546 labelled candidates, 66 candidate orbits,
five excluded orbits, 61 admitted orbits, and 486 admitted labelled data.
Every admitted orbit matches a unique source-table entry, numbered 1–61.
The run took approximately 0.39 seconds.

This reproduces the numerical classification. It does not independently
prove the paper's realization or nonrealizability arguments. The complete
scope and all orbit records are included in the JSON output.
