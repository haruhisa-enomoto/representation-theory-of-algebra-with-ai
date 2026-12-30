# Rank-four boundary Fourier types

- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/rank_four_boundary_fourier_types.py`
- Python: `3.12.11`
- Scope: all order-compressed four-set boundary types with 2 through 8 distinct boundary arrows.
- Method: Claim 49 exact source/sink-cover truth tables and integral Walsh transforms.
- Every local nonclosure indicator has Fourier degree at most six.
- All global quadratic coefficients are positive, all quartic coefficients are negative, and all sextic coefficients are positive.

| boundary size | four-set types | maximum local degree histogram | nonzero aggregate sextic placements |
|---:|---:|:---|:---|
| 6 | 1065 | -1:244, 0:21, 2:483, 4:298, 6:19 | [] -> 3/32 |
| 7 | 525 | -1:91, 0:8, 2:206, 4:182, 6:38 | [7] -> 3/32; [1] -> 3/32 |
| 8 | 105 | -1:14, 2:34, 4:38, 6:19 | [1, 8] -> 3/32 |

The unique nonzero aggregate residue is `3/32`: with seven
boundary positions the extra point must be at an exterior end,
and with eight positions the two extras must occupy both exterior
ends.  Each residue is the same signed collection of 19 local
types: `1*(1/8)+2*(1/16)-3*(1/16)+7*(1/32)-6*(1/32)=3/32`.

The exact binomial-gap kernels simplify to
`(g0+1)(g2+1)P2/7680`, `-(g0+1)(g4+1)P4/384`, and
`3(g0+1)(g6+1)/32` in Fourier degrees two, four, and six.
Every monomial coefficient of `P2` and `P4` is strictly positive;
their complete coefficient lists are stored in the JSON certificate.
The Fourier constant is `sum_(m=2)^8 kappa_m binom(n-1,m)`,
where `kappa_m` is `3/2,163/4,909/4,8299/16,18543/32,2537/8,2187/32`.
The linear-word charging capacity is
`(g0+1)(g2+1)C(g0,g1,g2)/23040>0`; the JSON certificate stores
the 35 strictly positive coefficients of `C` and verifies the
pair-versus-incident-quartic identity on an exact unisolvent grid.
