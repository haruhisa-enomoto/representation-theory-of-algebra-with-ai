# Exact shuffle-frontier orientation census: A4, D4, A5

- Date: `2026-07-20`
- Timestamp: `2026-07-20T17:35:32+09:00`
- Command: `bash tools/uv-run python experiments/image-closed/li_shuffle_orientation_frontier.py`
- Prospective permanent command: `bash tools/uv-run python experiments/image-closed/li_shuffle_orientation_frontier.py`
- Conventions: GF(2); left quiver representations; q(T)=ind Gen(add T), s(T)=ind Cogen(add T), h(T)=q(T) intersect s(T); a build-up support P is g-open iff its complement is g-closed; a shuffle colouring uses Q when the Q-coloured support remains q-open and S when the S-coloured support remains s-open. A-type orientation symbol '>' on edge v means v->v+1; for D4, hub=0 and I/O means leaf->hub/hub->leaf. Frontier BFS is exact on states (P,F), where F is the set of Q-supports of all surviving colourings; empty F is a non-shuffle prefix.
- Total runtime: `48.071944` seconds

## Conclusions

- Among all 8 labelled A4 orientations, every L_I basic word is a shuffle exactly for the alternating orientations `><>` and `<><`. Every other orientation has a shortest non-shuffle prefix of length 4.
- Among all 8 labelled D4 orientations, the property holds exactly for the source/sink stars `III` and `OOO`. Every mixed orientation has a shortest non-shuffle prefix of length 4.
- All 16 labelled A5 orientations fail. Twelve first fail at length 4; `>><<`, `><><`, `<><>`, and `<<>>` first fail at length 5. In particular, the alternating cases fail, so source/sink orientation is not a general hereditary criterion.

Positive statements are exact exhaustion of the reachable frontier state graph. Every negative row includes a shortest BFS witness, an explicit extension to a full h-word, and an exhaustive brute-force check of all colourings of that witness.

## Orientation results

| Type | Orientation | Quiver | #LQ | #LS | #LI | Result | Min bad | Processed states | Discovered states | Transitions | Max frontier | Witness | Extension |
|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|
| A4 | `>>>` | `0->1, 1->2, 2->3` | 120 | 120 | 608 | fails | 4 | 224 | 499 | 1225 | 5 | M[1,3], M[2,3], M[2,4], M[2,2] | M[1,1], M[1,2], M[1,4], M[3,3], M[3,4], M[4,4] |
| A4 | `>><` | `0->1, 1->2, 3->2` | 120 | 120 | 784 | fails | 4 | 316 | 673 | 1888 | 4 | M[1,4], M[2,4], M[2,3], M[2,2] | M[1,1], M[1,2], M[1,3], M[3,3], M[3,4], M[4,4] |
| A4 | `><>` | `0->1, 2->1, 2->3` | 120 | 120 | 880 | all shuffle | — | 3096 | 3096 | 10788 | 10 | — | — |
| A4 | `><<` | `0->1, 2->1, 3->2` | 120 | 120 | 784 | fails | 4 | 270 | 604 | 1616 | 4 | M[1,4], M[1,3], M[2,3], M[3,3] | M[1,1], M[1,2], M[2,2], M[2,4], M[3,4], M[4,4] |
| A4 | `<>>` | `1->0, 1->2, 2->3` | 120 | 120 | 784 | fails | 4 | 270 | 604 | 1616 | 4 | M[1,4], M[1,3], M[2,3], M[3,3] | M[1,1], M[1,2], M[2,2], M[2,4], M[3,4], M[4,4] |
| A4 | `<><` | `1->0, 1->2, 3->2` | 120 | 120 | 880 | all shuffle | — | 3096 | 3096 | 10788 | 10 | — | — |
| A4 | `<<>` | `1->0, 2->1, 2->3` | 120 | 120 | 784 | fails | 4 | 316 | 673 | 1888 | 4 | M[1,4], M[2,4], M[2,3], M[2,2] | M[1,1], M[1,2], M[1,3], M[3,3], M[3,4], M[4,4] |
| A4 | `<<<` | `1->0, 2->1, 3->2` | 120 | 120 | 608 | fails | 4 | 224 | 499 | 1225 | 5 | M[1,3], M[2,3], M[2,4], M[2,2] | M[1,1], M[1,2], M[1,4], M[3,3], M[3,4], M[4,4] |
| D4 | `III` | `1->0, 2->0, 3->0` | 192 | 192 | 2816 | all shuffle | — | 9540 | 9540 | 38800 | 10 | — | — |
| D4 | `IIO` | `1->0, 2->0, 0->3` | 192 | 192 | 2128 | fails | 4 | 385 | 861 | 2624 | 3 | M123, H2, M13, M1 | S1, S2, S3, M3, S0, M12, M2, M23 |
| D4 | `IOI` | `1->0, 0->2, 3->0` | 192 | 192 | 2128 | fails | 4 | 385 | 861 | 2624 | 3 | M123, H2, M12, M1 | S1, S2, S3, M2, S0, M13, M3, M23 |
| D4 | `IOO` | `1->0, 0->2, 0->3` | 192 | 192 | 2128 | fails | 4 | 385 | 861 | 2624 | 3 | M123, H2, M12, M2 | S1, S2, S3, M1, S0, M13, M3, M23 |
| D4 | `OII` | `0->1, 2->0, 3->0` | 192 | 192 | 2128 | fails | 4 | 385 | 861 | 2624 | 3 | M123, H2, M12, M2 | S1, S2, S3, M1, S0, M13, M3, M23 |
| D4 | `OIO` | `0->1, 2->0, 0->3` | 192 | 192 | 2128 | fails | 4 | 385 | 861 | 2624 | 3 | M123, H2, M12, M1 | S1, S2, S3, M2, S0, M13, M3, M23 |
| D4 | `OOI` | `0->1, 0->2, 3->0` | 192 | 192 | 2128 | fails | 4 | 385 | 861 | 2624 | 3 | M123, H2, M13, M1 | S1, S2, S3, M3, S0, M12, M2, M23 |
| D4 | `OOO` | `0->1, 0->2, 0->3` | 192 | 192 | 2816 | all shuffle | — | 9540 | 9540 | 38800 | 10 | — | — |
| A5 | `>>>>` | `0->1, 1->2, 2->3, 3->4` | 720 | 720 | 9440 | fails | 4 | 535 | 1461 | 4177 | 5 | M[1,4], M[2,4], M[2,5], M[2,3] | M[1,1], M[1,2], M[1,3], M[1,5], M[2,2], M[3,3], M[3,4], M[3,5], M[4,4], M[4,5], M[5,5] |
| A5 | `>>><` | `0->1, 1->2, 2->3, 4->3` | 720 | 720 | 13312 | fails | 4 | 723 | 1974 | 6221 | 4 | M[1,5], M[2,5], M[2,4], M[2,3] | M[1,1], M[1,2], M[1,3], M[1,4], M[2,2], M[3,3], M[3,4], M[3,5], M[4,4], M[4,5], M[5,5] |
| A5 | `>><>` | `0->1, 1->2, 3->2, 3->4` | 720 | 720 | 16432 | fails | 4 | 620 | 1834 | 5612 | 3 | M[1,3], M[1,5], M[4,5], M[2,5] | M[1,1], M[1,2], M[1,4], M[2,2], M[2,3], M[2,4], M[3,3], M[3,4], M[3,5], M[4,4], M[5,5] |
| A5 | `>><<` | `0->1, 1->2, 3->2, 4->3` | 720 | 720 | 15328 | fails | 5 | 1627 | 3959 | 13957 | 4 | M[1,3], M[1,4], M[1,5], M[2,5], M[2,4] | M[1,1], M[1,2], M[2,2], M[2,3], M[3,3], M[3,4], M[3,5], M[4,4], M[4,5], M[5,5] |
| A5 | `><>>` | `0->1, 2->1, 2->3, 3->4` | 720 | 720 | 16432 | fails | 4 | 837 | 2282 | 7584 | 3 | M[3,5], M[1,5], M[1,2], M[1,4] | M[1,1], M[1,3], M[2,2], M[2,3], M[2,4], M[2,5], M[3,3], M[3,4], M[4,4], M[4,5], M[5,5] |
| A5 | `><><` | `0->1, 2->1, 2->3, 4->3` | 720 | 720 | 18752 | fails | 5 | 1470 | 3873 | 13229 | 3 | M[1,2], M[1,4], M[1,5], M[3,5], M[2,5] | M[1,1], M[1,3], M[2,2], M[2,3], M[2,4], M[3,3], M[3,4], M[4,4], M[4,5], M[5,5] |
| A5 | `><<>` | `0->1, 2->1, 3->2, 3->4` | 720 | 720 | 16992 | fails | 4 | 598 | 1825 | 5461 | 2 | M[1,4], M[1,5], M[2,5], M[3,5] | M[1,1], M[1,2], M[1,3], M[2,2], M[2,3], M[2,4], M[3,3], M[3,4], M[4,4], M[4,5], M[5,5] |
| A5 | `><<<` | `0->1, 2->1, 3->2, 4->3` | 720 | 720 | 13312 | fails | 4 | 557 | 1617 | 4787 | 3 | M[1,5], M[1,4], M[2,4], M[3,4] | M[1,1], M[1,2], M[1,3], M[2,2], M[2,3], M[2,5], M[3,3], M[3,5], M[4,4], M[4,5], M[5,5] |
| A5 | `<>>>` | `1->0, 1->2, 2->3, 3->4` | 720 | 720 | 13312 | fails | 4 | 557 | 1617 | 4787 | 3 | M[1,5], M[1,4], M[2,4], M[3,4] | M[1,1], M[1,2], M[1,3], M[2,2], M[2,3], M[2,5], M[3,3], M[3,5], M[4,4], M[4,5], M[5,5] |
| A5 | `<>><` | `1->0, 1->2, 2->3, 4->3` | 720 | 720 | 16992 | fails | 4 | 598 | 1825 | 5461 | 2 | M[1,4], M[1,5], M[2,5], M[3,5] | M[1,1], M[1,2], M[1,3], M[2,2], M[2,3], M[2,4], M[3,3], M[3,4], M[4,4], M[4,5], M[5,5] |
| A5 | `<><>` | `1->0, 1->2, 3->2, 3->4` | 720 | 720 | 18752 | fails | 5 | 1470 | 3873 | 13229 | 3 | M[1,2], M[1,4], M[1,5], M[3,5], M[2,5] | M[1,1], M[1,3], M[2,2], M[2,3], M[2,4], M[3,3], M[3,4], M[4,4], M[4,5], M[5,5] |
| A5 | `<><<` | `1->0, 1->2, 3->2, 4->3` | 720 | 720 | 16432 | fails | 4 | 837 | 2282 | 7584 | 3 | M[3,5], M[1,5], M[1,2], M[1,4] | M[1,1], M[1,3], M[2,2], M[2,3], M[2,4], M[2,5], M[3,3], M[3,4], M[4,4], M[4,5], M[5,5] |
| A5 | `<<>>` | `1->0, 2->1, 2->3, 3->4` | 720 | 720 | 15328 | fails | 5 | 1627 | 3959 | 13957 | 4 | M[1,3], M[1,4], M[1,5], M[2,5], M[2,4] | M[1,1], M[1,2], M[2,2], M[2,3], M[3,3], M[3,4], M[3,5], M[4,4], M[4,5], M[5,5] |
| A5 | `<<><` | `1->0, 2->1, 2->3, 4->3` | 720 | 720 | 16432 | fails | 4 | 620 | 1834 | 5612 | 3 | M[1,3], M[1,5], M[4,5], M[2,5] | M[1,1], M[1,2], M[1,4], M[2,2], M[2,3], M[2,4], M[3,3], M[3,4], M[3,5], M[4,4], M[5,5] |
| A5 | `<<<>` | `1->0, 2->1, 3->2, 3->4` | 720 | 720 | 13312 | fails | 4 | 723 | 1974 | 6221 | 4 | M[1,5], M[2,5], M[2,4], M[2,3] | M[1,1], M[1,2], M[1,3], M[1,4], M[2,2], M[3,3], M[3,4], M[3,5], M[4,4], M[4,5], M[5,5] |
| A5 | `<<<<` | `1->0, 2->1, 3->2, 4->3` | 720 | 720 | 9440 | fails | 4 | 535 | 1461 | 4177 | 5 | M[1,4], M[2,4], M[2,5], M[2,3] | M[1,1], M[1,2], M[1,3], M[1,5], M[2,2], M[3,3], M[3,4], M[3,5], M[4,4], M[4,5], M[5,5] |

## Minimal equioriented A4 obstruction

The five-letter prefix previously recorded in claim 45 shortens to the BFS-minimal four-letter prefix

`M[1,3], M[2,3], M[2,4], M[2,2]`.

Its colouring frontier is `S`, then `SS`, then `SSQ`, then empty. The relevant rooted-circuit stems are:

```text
{
 "M[1,3]": {
  "q_stems": [
   [
    "M[1,4]"
   ]
  ],
  "s_stems": []
 },
 "M[2,3]": {
  "q_stems": [
   [
    "M[2,4]"
   ]
  ],
  "s_stems": [
   [
    "M[1,3]"
   ]
  ]
 },
 "M[2,4]": {
  "q_stems": [],
  "s_stems": [
   [
    "M[1,4]"
   ]
  ]
 },
 "M[2,2]": {
  "q_stems": [
   [
    "M[2,3]"
   ],
   [
    "M[2,4]"
   ]
  ],
  "s_stems": [
   [
    "M[1,2]"
   ]
  ]
 }
}
```

This is stem-transversal leakage: the global h-prefix removes every Q-blocker of the terminal module, but one necessary blocker was removed on the S-colour and is invisible to the Q-subword, while an S-blocker remains outside the prefix.

## Representative mixed D4 obstruction

For `IIO`, the shortest prefix is `M123, H2, M13, M1`. Its surviving frontiers are `S`, `SS`, `SSQ/SSS`, then empty. The relevant stems are:

```text
{
 "M123": {
  "q_stems": [
   [
    "H2"
   ],
   [
    "M13",
    "M23"
   ]
  ],
  "s_stems": []
 },
 "H2": {
  "q_stems": [
   [
    "M13",
    "M23"
   ]
  ],
  "s_stems": [
   [
    "M1",
    "M123"
   ],
   [
    "M2",
    "M123"
   ],
   [
    "M12",
    "M123"
   ]
  ]
 },
 "M13": {
  "q_stems": [],
  "s_stems": [
   [
    "M123"
   ],
   [
    "H2"
   ]
  ]
 },
 "M1": {
  "q_stems": [
   [
    "M13"
   ],
   [
    "H2"
   ]
  ],
  "s_stems": [
   [
    "M12"
   ]
  ]
 }
}
```

## Verification guards

```json
{
 "A4_orientation_count": 8,
 "D4_orientation_count": 8,
 "A5_orientation_count": 16,
 "A4_positive_orientations": [
  "<><",
  "><>"
 ],
 "D4_positive_orientations": [
  "III",
  "OOO"
 ],
 "A5_positive_orientations": [],
 "all_failure_witnesses_bruteforce_checked": true,
 "all_failure_witnesses_extended_to_full_h_words": true,
 "positive_cases_complete_frontier_state_exhaustion": true,
 "A4_stem_certificate_exact": true,
 "D4_IIO_stem_certificate_exact": true
}
```
