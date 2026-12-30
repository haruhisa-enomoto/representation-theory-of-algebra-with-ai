# Terminal walk-chain certificate

Date: 2026-07-13

## Conventions

Finite-dimensional right modules, computed over GF(2) by QPA; kept-set grading q^{|C|}; quotient closure uses arbitrary-direct-sum trace Horn rules, and submodule closure uses arbitrary-direct-sum joint-kernel Horn rules. The displayed theorem is over an algebraically closed field; this finite-field run is an independent exact control, not proof input.

## Scope and command

One seven-vertex terminal chain with maximal-line vertex lengths (3,5,3), overlap lengths (2,2), two monomial dead turns, 21 indecomposables, and exact Q/S/Q(A^op) Horn profiles.

```bash
bash tools/uv-run python experiments/op-invariance/terminal_walk_chain_certificate.py
```

## Result

- Indecomposables: `21`
- Quotient-closed subcategories: `11520`
- Prediction: `[4]!_q [6]!_q [4]!_q / ([3]!_q)^2`
- Exact checks: `{"opposite_quotient_equals_prediction": true, "quotient_equals_prediction": true, "submodule_equals_prediction": true, "triple_profile_equal": true}`
- Profile: `[1, 7, 27, 76, 172, 329, 548, 810, 1076, 1295, 1419, 1419, 1295, 1076, 810, 548, 329, 172, 76, 27, 7, 1]`

All four checks pass.  This is a hostile finite control for the unbounded
proof in `2026-07-13-1340-codex-terminal-walk-chain-peeling-theorem.md`.
