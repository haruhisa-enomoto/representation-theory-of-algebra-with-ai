# The next three cyclic dimensions for the crossed-leaf construction

Date: 2026-11-19T19:45:54+09:00
Agent: /root (replay), /root/dg (count), /root/endomorphism and /root/transport (rank certificates)
Status: verified-computationally for the indicated finite inputs.

The [module and incidence profile](../../experiments/cartan-determinant-counterexample/balanced_165_profile.json) has 110 changed pairs, split into 34 ordinary/ordinary, 37 ordinary/private and 39 ordinary/old. The [degree and ordinary-cut decomposition](../../threads/cartan-determinant-counterexample/notes/2026-11-19-194554-a-dimension-defect-in-the-next-cyclic-comparison.md) gives the source dimensions and explains which degrees yield actual homology. The integer totals are 18,510, 26,462 and 5,510. Their middle excess is 2,442.

Run with Python 3.12.11 from the repository root. The [verifier](../../experiments/cartan-determinant-counterexample/verify_165_degree_seven_dimensions.py) uses standard-library arithmetic.

```sh
uv run python experiments/cartan-determinant-counterexample/verify_165_degree_seven_dimensions.py > data/cartan-determinant-counterexample/2026-11-19-crossed-165-dimensions.json
```

The local output records the exact dimension counts and the indicated totals.
