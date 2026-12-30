# Targeted n=6 risk-extension symmetric-linkage census

- Date: 2026-07-12T00:09:19+09:00
- Agent: codex/n6_extensions
- Script: `experiments/wide-sperner/n6_risk_extension_linkage.py`
- Command: `bash tools/uv-run python experiments/wide-sperner/n6_risk_extension_linkage.py`
- Status: complete
- Source bases: `data/wide-sperner/sb_zoo_sweep_v1.json` cases [26185, 37694, 83877, 134102, 158550]

## Conventions

wide(A) is ordered by inclusion of its indecomposable-member sets; rk(W)=|S(W)| through the applet semibrick<->minimal-wide bijection; A is retained only after the owner Kotlin FD-applet reports Representation-finite; field is the applet default. Peckness is tested by the campaign-central symmetric-rank linkage flows: for every i<6/2, |wide(A)_i| vertex-disjoint saturated cover paths must join ranks i and 6-i.

## Closed family

For every listed five-vertex base, vertex 6 is attached by every legal oriented arrow. The base nonzero quadratic continuations are retained. At the old endpoint, the new arrow is either unmatched or matched to each still-free incident arrow in turn; every other composable pair is a monomial zero relation. Thus this is the complete labelled one-arrow continuation family, followed by exact six-vertex presentation deduplication. No random selection is used.

- Maximum added arrows requested: 1
- Canonically distinct generated presentations: 49
- Presentations actually processed: 49
- Generator statistics: `{"canonical_duplicates": {}, "degree_legal_arrow_multisets": {"base134102_add1": 6, "base158550_add1": 5, "base26185_add1": 6, "base37694_add1": 4, "base83877_add1": 6}, "raw_arrow_multisets": {"base134102_add1": 10, "base158550_add1": 10, "base26185_add1": 10, "base37694_add1": 10, "base83877_add1": 10}, "raw_continuation_presentations": {"base134102_add1": 11, "base158550_add1": 10, "base26185_add1": 12, "base37694_add1": 6, "base83877_add1": 10}, "string_fd_presentations": {"base134102_add1": 11, "base158550_add1": 10, "base26185_add1": 12, "base37694_add1": 6, "base83877_add1": 10}, "unique_by_added_arrow_count": {"1": 49}}`

## Applet certification and linkage verdict

| applet/result status | count |
|---|---:|
| checked | 49 |

- Applet-certified representation-finite cases: 49
- Rank/semibrick validation passes: 49/49
- All symmetric-linkage passes: 49/49
- Failed-linkage candidates: 0
- Exact d_k counterexamples: 0

No symmetric-rank linkage failed in the certified scope.

## Hardest flow diagnostics

A saturated linkage has forced endpoint min-cut value equal to its target, so its ordinary numerical flow margin is always zero. The nontrivial robustness column makes endpoints free and counts only a minimum interior vertex separator; `interior slack` is that capacity minus the required linkage size.

The automatic `i=0` bottom--top linkage is excluded below. Exact algebra bodies and full canonical keys are stored with the named extension records in the paired JSON.

Smallest interior slack separately for each nontrivial linkage:

| i | extension | exact algebra identifier | attachment data | Whitney | flow / target | interior separator | interior slack |
|---:|---:|---|---|---|---|---:|---:|
| 1 | 24 | `3c5333365a32ea294c9b3fe6c17aa9e620363b741d7e8641a5262c8bd5e8e04b` | base 83877; add [[5, 0]]; new allowed [] | [1, 37, 204, 346, 204, 37, 1] | 37 / 37 | 204 | 167 |
| 1 | 26 | `af47a5891018db002d6f9842d5b1e750a1c2701b786ac1ab8b19f5f2470810ef` | base 83877; add [[2, 5]]; new allowed [] | [1, 37, 204, 346, 204, 37, 1] | 37 / 37 | 204 | 167 |
| 2 | 24 | `3c5333365a32ea294c9b3fe6c17aa9e620363b741d7e8641a5262c8bd5e8e04b` | base 83877; add [[5, 0]]; new allowed [] | [1, 37, 204, 346, 204, 37, 1] | 204 / 204 | 346 | 142 |
| 2 | 26 | `af47a5891018db002d6f9842d5b1e750a1c2701b786ac1ab8b19f5f2470810ef` | base 83877; add [[2, 5]]; new allowed [] | [1, 37, 204, 346, 204, 37, 1] | 204 / 204 | 346 | 142 |

Twenty smallest nontrivial interior slacks:

| extension | base provenance | wides | Whitney | i | flow / target | interior separator | interior slack |
|---:|---|---:|---|---:|---|---:|---:|
| 24 | [83877] | 830 | [1, 37, 204, 346, 204, 37, 1] | 2 | 204 / 204 | 346 | 142 |
| 26 | [83877] | 830 | [1, 37, 204, 346, 204, 37, 1] | 2 | 204 / 204 | 346 | 142 |
| 7 | [26185] | 908 | [1, 41, 226, 372, 226, 41, 1] | 2 | 226 / 226 | 372 | 146 |
| 27 | [83877] | 864 | [1, 38, 213, 360, 213, 38, 1] | 2 | 213 / 213 | 360 | 147 |
| 35 | [134102] | 904 | [1, 40, 223, 376, 223, 40, 1] | 2 | 223 / 223 | 376 | 153 |
| 11 | [26185] | 932 | [1, 41, 231, 386, 231, 41, 1] | 2 | 231 / 231 | 386 | 155 |
| 34 | [134102] | 984 | [1, 45, 245, 402, 245, 45, 1] | 2 | 245 / 245 | 402 | 157 |
| 37 | [134102] | 966 | [1, 42, 239, 402, 239, 42, 1] | 2 | 239 / 239 | 402 | 163 |
| 46 | [158550] | 1020 | [1, 46, 254, 418, 254, 46, 1] | 2 | 254 / 254 | 418 | 164 |
| 24 | [83877] | 830 | [1, 37, 204, 346, 204, 37, 1] | 1 | 37 / 37 | 204 | 167 |
| 26 | [83877] | 830 | [1, 37, 204, 346, 204, 37, 1] | 1 | 37 / 37 | 204 | 167 |
| 45 | [158550] | 1002 | [1, 44, 248, 416, 248, 44, 1] | 2 | 248 / 248 | 416 | 168 |
| 8 | [26185] | 972 | [1, 41, 239, 410, 239, 41, 1] | 2 | 239 / 239 | 410 | 171 |
| 44 | [158550] | 960 | [1, 41, 235, 406, 235, 41, 1] | 2 | 235 / 235 | 406 | 171 |
| 9 | [26185] | 1012 | [1, 43, 250, 424, 250, 43, 1] | 2 | 250 / 250 | 424 | 174 |
| 27 | [83877] | 864 | [1, 38, 213, 360, 213, 38, 1] | 1 | 38 / 38 | 213 | 175 |
| 35 | [134102] | 904 | [1, 40, 223, 376, 223, 40, 1] | 1 | 40 / 40 | 223 | 183 |
| 7 | [26185] | 908 | [1, 41, 226, 372, 226, 41, 1] | 1 | 41 / 41 | 226 | 185 |
| 47 | [158550] | 1090 | [1, 46, 269, 458, 269, 46, 1] | 2 | 269 / 269 | 458 | 189 |
| 11 | [26185] | 932 | [1, 41, 231, 386, 231, 41, 1] | 1 | 41 / 41 | 231 | 190 |

## Scope limitation

This is a deterministic closed extension family around five selected high-risk bases. It is bounded counterexample evidence, not a proof of the campaign conjecture.

## Timing

- elapsed_s: 36.066
- total_wall_s: 36.066
