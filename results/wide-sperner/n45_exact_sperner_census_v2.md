# Exact n=4,5 strong-Sperner census (risk-prioritized independent rerun)

- Date: 2026-07-11  Agent: codex  Thread: wide-sperner
- Status: complete
- Script: `experiments/wide-sperner/n45_exact_sperner_census_v2.py`
- Command: `bash tools/uv-run python experiments/wide-sperner/n45_exact_sperner_census_v2.py`
- Data: `data/wide-sperner/n45_exact_sperner_census_v2.json`
- Source corpus: `data/wide-sperner/sb_zoo_sweep_v1.json`
- Risk source: `data/wide-sperner/n4n5_deviant_core_census_v1.json`
- Owner applet: `http://127.0.0.1:8080/api` (client `wsp-codex-n45-exact-v2`)

## Conventions and exactness

wide(Lambda) is ordered by inclusion of its indecomposable-member set; rank is |semibrick| (cross-gated here by graded inclusion rank and by the source census's semibrick<->wide bijection); d_k is the maximum union of k antichains; strong Sperner means d_k equals the sum of the k largest Whitney numbers for every k. Algebra enumeration is solely by the owner's Kotlin FD-applet; field is the applet default.

For every case and every k, the Greene--Kleitman min-cost-flow d_k was independently cross-checked as width(P x C_k) by Hopcroft--Karp. All products lie below the checker's cutoff; the largest was 704*6 = 4224 vertices. Every newly computed Whitney vector and d_k list was also compared with the earlier zoo record.

## Exact verdict

| vertices | cases rerun | exact strong-Sperner passes | failures | source disagreements |
|---:|---:|---:|---:|---:|
| 4 | 654 | 654 | 0 | 0 |
| 5 | 183 | 183 | 0 | 0 |

No d_k failure was found.

## Highest structural-risk cases (processed first)

Risk counts are inherited only as ordering/diagnostic metadata from the independent deviant-core census; the d_k values here are fresh applet reruns.

| idx | n | wides | stuck deviant | rank-1 stuck | doubly deviant | all deviant | Whitney | d_k |
|---:|---:|---:|---:|---:|---:|---:|---|---|
| 26185 | 5 | 436 | 64 | 6 | 21 | 109 | [1, 39, 178, 178, 39, 1] | [178, 356, 395, 434, 435, 436] |
| 37694 | 5 | 704 | 58 | 2 | 35 | 122 | [1, 62, 289, 289, 62, 1] | [289, 578, 640, 702, 703, 704] |
| 160912 | 5 | 518 | 54 | 1 | 23 | 140 | [1, 44, 214, 214, 44, 1] | [214, 428, 472, 516, 517, 518] |
| 124280 | 5 | 296 | 45 | 5 | 10 | 56 | [1, 28, 119, 119, 28, 1] | [119, 238, 266, 294, 295, 296] |
| 88370 | 5 | 292 | 40 | 5 | 11 | 52 | [1, 29, 116, 116, 29, 1] | [116, 232, 261, 290, 291, 292] |
| 158550 | 5 | 420 | 40 | 3 | 18 | 87 | [1, 39, 170, 170, 39, 1] | [170, 340, 379, 418, 419, 420] |
| 44118 | 5 | 432 | 38 | 1 | 19 | 112 | [1, 38, 177, 177, 38, 1] | [177, 354, 392, 430, 431, 432] |
| 134102 | 5 | 412 | 36 | 1 | 18 | 96 | [1, 38, 167, 167, 38, 1] | [167, 334, 372, 410, 411, 412] |
| 153994 | 5 | 330 | 35 | 2 | 12 | 66 | [1, 31, 133, 133, 31, 1] | [133, 266, 297, 328, 329, 330] |
| 115142 | 5 | 408 | 35 | 1 | 16 | 101 | [1, 36, 167, 167, 36, 1] | [167, 334, 370, 406, 407, 408] |
| 118739 | 5 | 402 | 33 | 1 | 14 | 84 | [1, 36, 164, 164, 36, 1] | [164, 328, 364, 400, 401, 402] |
| 160545 | 5 | 280 | 32 | 3 | 9 | 48 | [1, 27, 112, 112, 27, 1] | [112, 224, 251, 278, 279, 280] |
| 167209 | 5 | 276 | 32 | 3 | 9 | 47 | [1, 27, 110, 110, 27, 1] | [110, 220, 247, 274, 275, 276] |
| 171144 | 5 | 402 | 32 | 1 | 15 | 81 | [1, 36, 164, 164, 36, 1] | [164, 328, 364, 400, 401, 402] |
| 109198 | 5 | 468 | 32 | 0 | 21 | 115 | [1, 41, 192, 192, 41, 1] | [192, 384, 425, 466, 467, 468] |

## Largest wide posets

| idx | n | wides | stuck deviant | Whitney |
|---:|---:|---:|---:|---|
| 37694 | 5 | 704 | 58 | [1, 62, 289, 289, 62, 1] |
| 155238 | 5 | 526 | 23 | [1, 46, 216, 216, 46, 1] |
| 160912 | 5 | 518 | 54 | [1, 44, 214, 214, 44, 1] |
| 51343 | 5 | 512 | 22 | [1, 45, 210, 210, 45, 1] |
| 109198 | 5 | 468 | 32 | [1, 41, 192, 192, 41, 1] |
| 157151 | 5 | 450 | 22 | [1, 40, 184, 184, 40, 1] |
| 155301 | 5 | 448 | 19 | [1, 42, 181, 181, 42, 1] |
| 92149 | 5 | 442 | 14 | [1, 40, 180, 180, 40, 1] |
| 26185 | 5 | 436 | 64 | [1, 39, 178, 178, 39, 1] |
| 44118 | 5 | 432 | 38 | [1, 38, 177, 177, 38, 1] |

## Sharpest near-failure diagnostic

There is no useful d_k slack among passes: graded rank levels give the lower bound, so a pass forces d_k to equal the Whitney bound exactly. The recorded stress invariant is therefore the exact adjacent-rank normalized-matching defect. It measures failure of the standard NMP certificate, not failure of strong Sperner.

- Cases failing NMP at some adjacent rank: 3/837
- Failing adjacent rank pairs: 3
- Cases failing even an ordinary matching saturating the smaller adjacent rank: 0/837

Worst exact normalized defects:

| idx | n | ranks | sizes | max-flow / total | deficit fraction | min-cut witness | stuck deviant |
|---:|---:|---|---|---|---|---|---:|
| 83877 | 5 | 1--2 | 35--148 | 5172 / 5180 | 2/1295 | A=1, N(A)=4 | 12 |
| 134102 | 5 | 1--2 | 38--167 | 6339 / 6346 | 7/6346 | A=3, N(A)=13 | 36 |
| 158550 | 5 | 1--2 | 39--170 | 6627 / 6630 | 1/2210 | A=3, N(A)=13 | 40 |

## Scope and limitation

This is an exact full check of the existing 837-case corpus, not an exhaustive classification of all representation-finite algebras on four or five simples. The source generator is the sampled quadratic-monomial special-biserial/string zoo described in `results/wide-sperner/sb_zoo_sweep_v1.md`. Bounded verification does not complete the full-proof campaign.

## Timing

- avg_s_per_case: 0.0875
- elapsed_s: 73.21
- total_wall_s: 73.21
