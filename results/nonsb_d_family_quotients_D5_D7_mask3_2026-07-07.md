# Generated D-family non-SB quotient sweep

Date: 2026-07-07
Time: 11:56 JST

Script: `scripts/python/nonsb_d_family_quotient_sweep.py`

Machine-readable output:
`data/nonsb_d_family_quotients_D5_D7_mask3_2026-07-07.json`

## Scope

Generated outward-oriented `D_n` branch quivers

```text
0 -> 1, 0 -> 2, 0 -> 3 -> 4 -> ... -> n-1
```

and imposed every nonempty long-arm length-2 relation subset with mask at most
`3`, for `5 <= n <= 7`.

These are all non-hereditary quotients, genuine non-special-biserial by
out-degree 3 at vertex `0`, and representation-finite because they are
quotients of Dynkin hereditary algebras.

## Results

All 7 generated cases matched:

| case | indecs | profile sum | OP | direct duality |
| --- | ---: | ---: | --- | --- |
| `D5_quot_c0c1` | 14 | 576 | yes | yes |
| `D6_quot_c0c1` | 17 | 2304 | yes | yes |
| `D6_quot_c1c2` | 22 | 5760 | yes | yes |
| `D6_quot_c0c1_c1c2` | 16 | 1728 | yes | yes |
| `D7_quot_c0c1` | 21 | 11520 | yes | yes |
| `D7_quot_c1c2` | 25 | 23040 | yes | yes |
| `D7_quot_c0c1_c1c2` | 19 | 6912 | yes | yes |

Here `OP` means `profile_Q(A) = profile_Q(A^op)`, and `direct duality` means
`profile_S(A) = profile_Q(A^op)`.

## Note on the excluded D7 masks

The unbounded run reached the next D7 case, `D7_quot_c2c3`, but it was too
slow for this pass and was interrupted before writing JSON.  No negative
evidence was observed.  Future runs should either add per-case checkpoint
writing or run the remaining masks individually.
