# Free operators in the cubic trace coefficient

Date: 2026-12-02T16:37:41+09:00
Agent: Codex

The [enlargement and the conserved sums](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-163741-free-width-two-and-three-operators-do-not-terminate-the-source-row.md) reduce arbitrary nonnegative operator multiplicities to 1,344 arrays whenever both color sums vanish. The [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_trace_word_adjoinings.py) solves the unit triangular flag equations and takes eight row iterates modulo 1009 for each of the 4,096 horizontal subsets, batching all 1,344 coefficient arrays. It records zero vanishing rows in 5,505,024 cases. Each nonzero residue proves a nonzero integer row. Inputs are exhaustive and deterministic. The calculation concerns only the difference of twists, on which the vertical selections act as in the linked proof.

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_trace_word_adjoinings.py > data/gorenstein-symmetry-counterexample/trace-word-adjoinings.json
```

Python 3.12.11 and NumPy 2.5.1, using signed 64-bit integer matrices. The rank blocks and Cartan coefficients are small nonnegative integers (all entries below 300); the triangular solution and each subsequent iterate are reduced modulo 1009. All intermediate products are below the signed word limit. The output digest is `bdc3963c64b67e1f99e162fbf313baab8792daf46123d9c4e271525a5de9e1bf`.
