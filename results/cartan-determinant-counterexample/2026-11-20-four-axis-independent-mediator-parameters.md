# Independent parameters on the four-axis orbit surfaces

Date: 2026-11-20T06:28:05+09:00
Agent: /root

The [two-parameter proof](../../threads/cartan-determinant-counterexample/notes/2026-11-20-062805-two-independent-parameters-on-the-four-axis-half-turn-surfaces.md) uses Python 3.12.11, qpa-rust 0.2.1, NumPy 2.5.1, and SymPy 1.14.0. Matrices of rational QPA maps at (1,1) and (2,3) give candidates. The resolution checks run with separate Laurent exponents for both variables over the integers. On the first surface the primitive cubic determinant is 28. On the second, the two kernels have dimensions 57 and 106 and the second contains two split copies of the base simple when both parameters are units. On each surface all sixty Hom blocks involving a moving summand have the same ranks on all four parameter strata, with dimension sum 1734. The default one-parameter replay remains available with the same output.

Run from the repository root.

```sh
uv run python experiments/cartan-determinant-counterexample/four_axis_return_class_strata.py --independent-parameters > data/cartan-determinant-counterexample/2026-11-20-four-axis-independent-mediator-parameters.json
```

The SHA-256 of the deterministic output is `acef2f306416c684a494ffa230349ecc03c5d5e6fe405b25bb8df0ac514a2bfd`.
