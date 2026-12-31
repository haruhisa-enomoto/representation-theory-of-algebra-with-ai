# Cyclic Nakayama counts by rank and leaves

Date: 2026-12-31 JST
Agent: Codex
Status: verified-computationally for the finite ranges below

These are checks on the monotone-word formulas of [Nakayama algebras, Claims 5 and 6](../../threads/nakayama-algebras/CLAIMS.md). Use the numbered oriented cycle and right projective lengths. Leaves are the repeats f(i)=f(i+1) for the lift f(i)=i+cᵢ. We exclude cuts cᵢ=1 at the output. The two columns within each class distinguish labelled series and orbits under rotations.

Run from repository root using Python 3.12.11, standard library, exact integers and fractions. All inputs are deterministic.

```sh
uv run python experiments/nakayama-algebras/cyclic_counts.py --limit 30 --direct 10
uv run python experiments/nakayama-algebras/cyclic_counts.py --limit 30 --direct 10 --verify
```

The first command writes `data/nakayama-algebras/cyclic-counts.json`. The second recomputes and compares. The unrestricted recurrence inserts leaves and subtracts the contribution of cut words. The two binomial formulas for the total and the leaf refinement agree with that recurrence in ranks 1–30. The regular counts use the log recurrence, evaluated with the Euler derivative for the log.

Through rank ten the program also enumerates all monotone lifts with differences a weak composition of n into n parts and minimum displacement between 2 and n. It tests the final translation and the leaf rule on iterated images, builds the least rotation of every accepted word, and compares the entire labelled histogram and both orbit counts with the formulas. This compares two counting methods for the same word criteria. No module calculations or separate verification of the homological reduction are involved.

| n | finite labelled | finite rotation | regular labelled | regular rotation |
|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 | 0 |
| 6 | 1124 | 190 | 251 | 44 |
| 10 | 339532 | 33980 | 13362 | 1346 |
| 20 | 411909285068 | 20595481268 | 203145210 | 10157944 |
| 30 | 458196170738562064 | 15273205704033320 | 2812152217746 | 93738464371 |

Both commands passed. The JSON stores the full histograms and orbit counts.
