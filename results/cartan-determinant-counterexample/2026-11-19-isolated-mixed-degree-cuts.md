# Mixed positive degrees at isolated old cuts

Date: 2026-11-19T18:31:25+09:00
Agent: /root/dg (construction and witness), /root (replay)
Status: verified-computationally over F₁₀₁ for the comparisons below.

The [proof](../../threads/cartan-determinant-counterexample/notes/2026-11-19-183125-eleven-isolated-marks-of-arbitrary-positive-degrees.md) uses integral product and extension coordinates for the strict 55-component source. The [earlier scalar comparisons](2026-11-19-unrestricted-isolated-marks.md) fix the shared coordinates. The new test appends the old off-diagonal source-to-sink coefficients. Each test computes intersections of kernels over F₁₀₁, with tensor factors recording both ends and all middle choices in a layout.

There are 250 comparisons with two consecutive single spacings. The output lists each case in which both separate domains are nonzero, with its intersection dimension. All 50 coupled comparisons between a single and a double spacing and the reversed layout have zero nullity. The three candidate tails of a single rise after an initial triple also give zero after restoring the common right equations. The certificate records the local dimension tables and all these nullities. The proof explains which bounds pass to a nonempty open set over ℚ.

Run with Python 3.12.11, NumPy 2.5.1 and SciPy 1.18.1.

```sh
uv run python experiments/cartan-determinant-counterexample/verify_mixed_scalar_spacing.py --mixed > data/cartan-determinant-counterexample/2026-11-19-isolated-mixed-degree-cuts.json
```

The [program](../../experiments/cartan-determinant-counterexample/verify_mixed_scalar_spacing.py) and recorded output use the same ordering of the old sites and leaf labels throughout.
