# Finite AR circuit implication verification

Date: 2026-09-15T21:12:13+09:00
Agent: /root
Status: verified-computationally

The integer signed-circuit construction agrees with the existing rational
mesh-weight criterion on every support in the following supplied AR graphs:

| Category | Indecomposables | All circuits | Retained rules | Minimal single-target implications | Supports checked | Closed supports |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Representations of 1→2→3 | 6 | 7 | 6 | 7 | 64 | 34 |
| Modules over k[t]/(t³) | 3 | 4 | 4 | 4 | 8 | 3 |
| Semisimple category with two simples | 2 | 0 | 0 | 0 | 4 | 4 |

The input consists solely of integer AR multiplicities and translations.
The examples use the usual interval representations and length-i local
modules; no coefficient-field module operation is executed or inferred from
finite-field tests. The matrices and vertex orders are preserved in the
script and output. The first graph is also an existing fixture of
`tests/test_finite_ar_extension_closure.py`.

The construction enumerates minimal column dependencies of [B|-I] by
integer cofactors, filters by signs of mesh coefficients, and stores the
resulting subset implications and primitive integer witnesses. Construction
does not call a rational feasibility solver. Verification calls the existing
`FiniteARGraph.extension_closure_test` on every support, reconstructs closure
by intersecting all closed supersets, and compares it with one-pass circuit
evaluation. It also checks all minimal single-target premises by deletion
tests against the closed family.

This checks two different algorithms for the same prior mesh-weight
characterization, not the characterization's representation-theoretic proof.
The general circuit completeness proof is in the
[research note](../../threads/enomoto-questions/notes/2026-09-15-211213-finite-ar-signed-circuit-classification.md).

## Reproduction manifest

- Program: `experiments/enomoto-questions/finite_ar_circuit_implications.py`.
- Command from repository root:
  `uv run python experiments/enomoto-questions/finite_ar_circuit_implications.py`.
- Local output: `data/enomoto-questions/finite-ar-circuit-implications.json`.
- Run timestamp: 2026-09-15T21:11:33.118331+09:00.
- Backend versions: Python 3.12.11, SymPy 1.14.0 (integer Bareiss
  determinants), z3-solver 5.0.0.0 (verification only, exact QF_LRA).
- Deterministic inputs; no random seed or sampling. The output timestamp is
  variable. The output records matrices, circuit counts, integer witnesses,
  minimal implications, all 76 closures, and package versions.
- Expected invariants: the table above; every direct closure and every
  minimal-premise comparison passes. No QPA backend is used: these are
  combinatorial calculations on given AR matrices.
