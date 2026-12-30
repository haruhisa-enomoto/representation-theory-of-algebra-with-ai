# Three incoming ranks on the 165-site crossed-leaf construction

Date: 2026-11-19T19:45:54+09:00
Agent: /root (replay), /root/dg (count), /root/endomorphism and /root/transport (rank certificates)
Status: verified-computationally for the indicated finite inputs.

The [physical profile](../../experiments/cartan-determinant-counterexample/balanced_165_profile.json) fixes the 100 crossed leaf summands, the 110 changed reciprocal pairs and 38 private exits. One assignment of the operation coefficients over GF(256), modulus 0x11b and seed 1, gives ranks 220 and 1210 on the early residual blocks and 5680 on all degree-seven bottom words. The latter source sectors have sizes 480, 600, 70, 3450 and 1080. All are independent. Ten period-two scalar columns are divided by two integrally before reduction. The two full early ranks 340 and 1270 use the previously proved diagonal blocks of ranks 120 and 60. The [construction](../../threads/cartan-determinant-counterexample/notes/2026-11-19-194554-exactness-of-the-sixth-cyclic-comparison-with-crossed-old-leaves.md) identifies the coefficient space and its characteristic-zero specialization. The separate outgoing rank 1928 is proved in the [scalar-pair calculation](../../threads/cartan-determinant-counterexample/notes/2026-11-19-194554-the-outgoing-map-on-scalar-pairs-of-upper-letters.md).

Run with Python 3.12.11 from the repository root. The [verifier](../../experiments/cartan-determinant-counterexample/verify_balanced_165.py) uses standard-library arithmetic.

```sh
uv run python experiments/cartan-determinant-counterexample/verify_balanced_165.py > data/cartan-determinant-counterexample/2026-11-19-crossed-165-ranks.json
```

The local output records the exact dimension counts and the indicated totals.
