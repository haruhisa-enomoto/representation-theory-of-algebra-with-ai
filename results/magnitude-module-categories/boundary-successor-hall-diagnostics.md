# Boundary-successor Hall diagnostics

The verifier
[`verify_boundary_successor_hall_diagnostics.py`](../../experiments/magnitude-module-categories/verify_boundary_successor_hall_diagnostics.py)
tests the two-sided successor augmentation of the terminal Hall graph.

Run:

```text
uv run python experiments/magnitude-module-categories/verify_boundary_successor_hall_diagnostics.py \
  --output data/magnitude-module-categories/boundary-successor-hall-diagnostics.json
```

Conventions: QPA right modules over `GF(2)`, left-to-right path composition,
uncapped knitting.  The exact scope consists of every terminal state of all
131 positive-definite incidence algebras of connected unlabelled posets on
five or six points, plus the counterexamples of Claims 37 and 39.

Results:

- successor-augmented Hall matching: 133/133;
- projective-to-projective one-arm label check: 133/133;
- dual injective-to-injective one-arm label check: 133/133;
- mixed Hall slack in the 131-state incidence census: at least one;
- Claim 39 endpoint-only matching: 8/9;
- Claim 39 successor matching: 9/9.

The projective-only successor graph fails in seven census states, and the
injective-only graph fails in seven. Both fail in `incidence_6_90_0`, while
their two-sided union has no failure in this scope.

The complete machine-readable output is
`boundary-successor-hall-diagnostics.json`.
This is bounded computational evidence, not a proof of universal Hall.
