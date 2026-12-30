# Rank-four seven-phase cap certificate

Date: 2026-08-13

The exact symbolic transfer certificate checks every parity chamber for an
interior deviation word with seven phases.  Endpoint phase lengths
`(1,1)`, `(1,2)`, and `(2,2)` are checked directly; reflection supplies
`(2,1)`.

For phase lengths

```text
L_j=2a_j+epsilon_j,  a_j>=0,  epsilon_j in {1,2},
```

the certificate constructs the contracted rank-four cross polynomial and
subtracts the symmetric cap `(2,sum_j L_j-4,2)` of equal total length.  In
all `3*2^7=384` checked endpoint/parity chambers:

- the resulting ordinary polynomial has degree at most four;
- all coefficients are nonnegative;
- the constant coefficient is strictly positive.

The three directly checked endpoint types contain `126122` nonzero
coefficients.  Their exact coefficient digest is

```text
207322b50846266d8b95accac324f681540322e39b1a31d09a9182bb81777cf8
```

The global smallest nonzero coefficient is `9/8`.  The smallest constants
for endpoint types `(1,1)`, `(1,2)`, and `(2,2)` are respectively
`5328`, `10304`, and `19204`.

Consequently the symmetric cap strictly minimizes the ordinary endpoint
cross throughout every seven-phase chamber, for all phase lengths.  Together
with the positive cap formulas in Claim 75, this proves the unsharpened
endpoint-cross inequality for seven-phase interiors.

## Reproduction

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/rank_four_seven_phase_cap.py
```

Machine-readable summary:
`rank_four_seven_phase_cap_v1.json`
