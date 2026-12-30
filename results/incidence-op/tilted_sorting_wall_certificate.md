# Tilted-heart Coxeter-sorting certificate

Date: 2026-07-12

Exact command:

```bash
bash tools/uv-run python experiments/incidence-op/tilted_sorting_wall_certificate.py
```

This is a fixed three-case certificate, not an algebra or Coxeter census.  It
compares the **deletion antimatroid** (complements of quotient-closed sets)
with Armstrong's lexicographically-leftmost reduced-subword antimatroid.

| heart | Q states | reduced word | Coxeter element | sorting interval |
|---|---:|---|---|---:|
| radical-square-zero `A3` | 18 | `12132` | `3421` in `S4` | 18 |
| hereditary APR target | 24 | `121321` | `4321` in `S4` | 24 |
| tilted-`A5` crossing | 504 | `2432143254324` | `564312` in `S6` | 504 |

In every row the script verifies equality of the two families after the
displayed ground-set permutation in the JSON, not merely equality of rank
polynomials.  The `A3` APR wall is word insertion `12132 -> 121321`; the
mixed object is absorbed by the new sorting position after a global relabeling.

For the crossing the selected-object Q profile is

```text
[1,5,14,30,51,71,83,82,69,49,29,14,5,1],
```

whereas the missing-set/sorting profile is its reversal

```text
[1,5,14,29,49,69,82,83,71,51,30,14,5,1].
```

The latter is exactly the principal Bruhat interval profile of `564312`.
Thus the older direct-profile test in
`results/op-invariance/coxeter_interval_profile_probe.md` used the wrong
grading for the sorting-antimatroid mechanism: its direct-profile no-match is
correct as stated, but it does not test the complementary/missing-set model.

The crossing Horn text embedded in the verifier has SHA-256
`cf44e2476b074fa5f9879d6c7fff1020ce2bc3151cbf4bdf9b5c0bf76c4822d5`,
matching the durable source certificate in
`data/op-invariance/projective_trace_flag_obstruction.json`.  FAC includes
quotients of arbitrary direct sums.
