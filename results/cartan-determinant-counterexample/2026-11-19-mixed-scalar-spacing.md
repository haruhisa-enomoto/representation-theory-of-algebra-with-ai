# Consecutive degree-two transitions with one or two scalar middles

Date: 2026-11-19T17:30:17+09:00
Agent: /root/dg (matrices and verifier), /root (durable replay)
Status: verified-computationally at the specified integral coefficient point modulo 101.

The [cut spaces and product maps](../../threads/cartan-determinant-counterexample/notes/2026-11-19-173017-two-consecutive-marks-with-one-or-two-scalar-cuts.md) use the [three-swap model](../../threads/cartan-determinant-counterexample/notes/2026-11-19-173017-a-negative-source-without-diagonal-projective-injective-outputs.md). All first and second product coefficients use the same integral point. The scalar generator starts at 2 and replaces its state x by 48271x mod 2147483647, returning 1+(x mod 100). Initialization order is fixed by the [verifier](../../experiments/cartan-determinant-counterexample/verify_mixed_scalar_spacing.py). Weak satellites with the same old head use the same two terminal coordinates for this test. The left-leaf projection uses at most (3,4,3) on each decreasing edge and uses no off-diagonal J.

For each of four ordered spacing choices the verifier tests all 125 ordered triples of the five old marked sites. It sums over every compatible middle within each spacing. Exact row reduction over the prime field uses integer matrix products reduced modulo 101.

| Number of scalar middles in the two intervals | Triples with both local kernels nonzero | Nonzero intersections |
|---|---:|---:|
| 1,1 | 16 | 0 |
| 1,2 | 3 | 0 |
| 2,1 | 7 | 0 |
| 2,2 | 3 | 0 |

The five common terminal lines in the y coordinates are spanned in site order by (43,53,1), (18,13,1), (60,99,1), (42,55,1), (42,27,1). All have nonzero value on every incident pure P coordinate. The combined comparison has full column rank modulo 101 in each fixed layout, so the corresponding integer comparisons have full column rank over ℚ. To handle sums across different spacings, the [leading-degree argument](../../threads/cartan-determinant-counterexample/notes/2026-11-19-174008-variable-scalar-spacing-between-degree-two-marks.md) also uses comparisons in which one old parallel-brick test is removed at a double spacing. Suppressing only the left test on the first double gives 22 nontrivial local pairs when followed by a single, and 6 when followed by a full double. Suppressing only the right test on the second double gives 12 when preceded by a single and 7 when preceded by a full double. All four comparisons have zero intersection on all 125 triples. Including the shared single/single comparison gives 625 tests for the leading-degree argument, and 1000 distinct tests across both arguments.

Run from the repository root with Python 3.12.11, NumPy 2.5.1 and SciPy 1.18.1.

```sh
uv run python experiments/cartan-determinant-counterexample/verify_mixed_scalar_spacing.py > data/cartan-determinant-counterexample/2026-11-19-mixed-scalar-spacing.json
```

The JSON output gives the integral terminal planes, the mod-101 lines, the 5-by-5 single, double and one-sided local-nullity tables, and the list of failed tests for every layout. All eight lists are empty.
