# Locally uncrossed double-fork nerve counterexample

Date: 2026-07-13

## Conventions and scope

Finite-dimensional right modules; kept-set grading q^{|C|}. The ORT calculation uses the four maximal hereditary type-A lines over an algebraically closed field and the direct-sum-safe clean-tree inverse limit. The independent QPA control is over GF(2), with quotient closure from arbitrary-direct-sum trace Horn rules and submodule closure from arbitrary-direct-sum joint-kernel Horn rules.

The minimal unit-arm K2,2 double fork: six vertices, five arrows, relations bc=fg=0, four maximal A4 strings, and all compatible four-line ORT states; independently, exact Q/S/Q(A^op) QPA Horn profiles over GF(2).

```bash
bash tools/uv-run python experiments/op-invariance/uncrossed_double_fork_nerve_counterexample.py
```

## Exact result

- Indecomposables: `19`
- Quotient-closed subcategories: `3720`
- Nerve prediction at `q=1`: `3750`
- Nerve expression: `[5]!_q^4 [3]!_q / [4]!_q^4 = [3]!_q [5]_q^4`
- Exact defect: `R_Q - R_nerve = -q^8 [2]_q [3]_q [5]_q`
- OP control: `R_Q=R_S=R_Q(A^op)` is `True`
- Nonpalindromic witness: `[q^4]=99` and `[q^15]=98`
- All checks: `{"exact_defect": true, "nerve_formula_fails": true, "nonpalindromic": true, "ort_equals_qpa_quotient": true, "ort_opposite_equals_qpa_opposite": true, "q_s_qop_equal": true, "self_opposite_profile_control": true}`

Actual profile:

`[1, 6, 20, 49, 99, 172, 262, 355, 432, 475, 473, 427, 349, 257, 169, 98, 49, 20, 6, 1]`

The ORT inverse-limit contraction and the independent QPA Horn calculation
agree exactly.  This is a counterexample to the locally defined uncrossed
nerve formula, not to OP.
