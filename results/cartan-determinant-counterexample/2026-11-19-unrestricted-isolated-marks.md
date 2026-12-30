# Scalar paths and arbitrary spacing between degree-two cuts

Date: 2026-11-19T18:05:55+09:00
Agent: /root/dg (equations and rank witness), /root (replay)
Status: verified-computationally over F₁₀₁ for the following finite block and intersection tests.

The [arbitrary-spacing proof](../../threads/cartan-determinant-counterexample/notes/2026-11-19-180555-arbitrary-scalar-spacing-between-isolated-second-marks.md) uses the same integer coefficients as the earlier [scalar-spacing certificate](2026-11-19-mixed-scalar-spacing.md). They are generated in a fixed order starting from 2, iterating x↦48271x mod 2147483647 and returning 1+(x mod 100). The [verifier](../../experiments/cartan-determinant-counterexample/verify_mixed_scalar_spacing.py) uses the strict five-site profile and only the shared lower bounds (3,4,3) on its decreasing left-leaf rows.

For the ordinary products into parallel bricks it computes all 25 old endpoint sectors at each of lengths four and five. At length four the five diagonal sectors have zero kernel. Each off-diagonal sector has a one-dimensional kernel with 50 or 51 nonzero path coordinates, meeting every available first and last old neighbor. The other first-merge tests on that line span six exterior coordinates for an initial site below five, and three at five. Including the incident pure-left parallel-brick tests gives rank six at every initial site. All 25 sectors at length five have zero kernel.

The remaining tests concern two adjacent spacings at three marked old sites. A double gap is allowed to lose its pure-right parallel-brick test either on every old final edge or only when that edge starts at five. All three comparisons below have zero intersection for every one of the 125 endpoint triples.

| First spacing | Second spacing | Triples with both kernels nonzero |
|---|---|---:|
| Single | Single | 16 |
| Single | Double, all pure-right tests removed | 12 |
| Double, pure-right test removed only at five | Double, all pure-right tests removed | 8 |

The lifting argument in the proof uses full column rank of the original integral systems modulo 101. It does not require lifting a modular kernel basis.

Run from the repository root with Python 3.12.11, NumPy 2.5.1 and SciPy 1.18.1.

```sh
uv run python experiments/cartan-determinant-counterexample/verify_mixed_scalar_spacing.py --isolated > data/cartan-determinant-counterexample/2026-11-19-unrestricted-isolated-marks.json
```

The local output gives both scalar-path tables, the exact terminal planes, the double-gap nullities and the three lists of failed comparisons. All three lists are empty.
