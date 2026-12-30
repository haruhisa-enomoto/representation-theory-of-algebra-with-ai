# Complete Cartan arithmetic for the encoded regular-family construction

Date: 2026-10-25T00:58:12+09:00
Agent: /root
Status updated: 2026-10-25T01:23:30+09:00
Status: verified-computationally for the complete eleven-by-eleven integer
Hom matrix assembled from the symbolic construction. Algebra, module, Hom
and basicness arguments are proved/agent, not independently audited or
owner-checked. The original output has infinite global dimension by its
separate loop proof; the idempotent repair also has infinite global dimension by its attached-row return.

The [construction](../../threads/cartan-determinant-counterexample/notes/2026-10-25-004405-a-two-generator-morita-encoding-gives-an-explicit-eleven-simple-negative-unit-algebra.md)
starts from the ordinary 69-dimensional full-row algebra, applies a one-point
extension, a controlled Morita enlargement and two-generator encoding, then
the balanced evaluation construction with the single tensor carrier adjoined.
It is over Q, uses right modules and source-row Hom matrices, and has no
parameter or module census. The [idempotent-action repair](../../threads/cartan-determinant-counterexample/notes/2026-10-25-005812-an-idempotent-terminal-action-removes-the-loop-but-retains-a-derived-socle-defect.md)
changes the left terminal actions to f,h and chooses the nonzero diagonal
eigenvalues of x at least2. Both source choices satisfy the same Hom-block
hypotheses, so the matrix verified here applies to both. The [original
loop obstruction](../../threads/cartan-determinant-counterexample/notes/2026-10-25-005812-an-actual-new-vertex-loop-closes-the-original-encoded-negative-unit.md)
does not apply to this repair. Its later [attached-row return](../../threads/cartan-determinant-counterexample/notes/2026-10-25-012243-the-idempotent-repair-returns-its-attached-augmentation-row.md) supplies a different obstruction, also proving infinite global dimension of the repaired ordinary source R.

| Algebra | Dimension | Global dimension | Cartan determinant |
|---|---:|---:|---:|
| Ordinary full-row input | 69 | 4, symbolic proof | +1 |
| One-point coefficient input | 71 | 5, symbolic proof | +1 |
| Encoded coefficient T | 318351 | 5, Morita equivalence | +1 |
| Repaired three-vertex ordinary R | 2865170 | infinite, symbolic return proof | −1 |
| Original eleven-simple Lambda | 13468285894425 | infinite, symbolic loop proof | −1 |
| Idempotent-action repair | 13468285894425 | infinite, symbolic return proof | −1 |

The program verifies every entry of the final matrix from the actual Hom-block
formulas, its Schur complement, determinant, rank and total dimension. It also
checks the two input Cartan matrices and the controlled multiplicity vector
(74,74,74,74,74,1,1). It does not verify projective resolutions or certify a
CDC counterexample. The source-level assertion follows from the actual two projective sequences,
not from the negative determinant alone. The original nilpotent-action
ordinary source is outside that source-level return assertion.

Regenerate from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/encoded_regular_tor_carrier_cartan.py
```

The [program](../../experiments/cartan-determinant-counterexample/encoded_regular_tor_carrier_cartan.py)
embeds all matrix inputs and writes
`data/cartan-determinant-counterexample/2026-10-25-encoded-regular-tor-carrier-cartan.json`.
No scratch or ignored data input is required.
Backend: Python 3.12.11, SymPy 1.14.0, exact integer arithmetic.

Program SHA256: `d71e4a9d39e09ecb6db04444cf50bd2eaff785c428d168daf0cea1e490ed5d6f`.
Output SHA256: `f8c7e94c4c5e64b9abe2efda5a7c3a2f3a236ae61f9e6fb5ff6de32cbfc0047a`.

The seven coefficient-projective rows and the carrier row have Schur matrix
[[H+t c^tr,c-t],[c^tr,0]], with determinant1; the eliminated three-projective
block has determinant−1. The complete output matrix has rank11 and entries
summing to13468285894425. Its exact entries are embedded through deterministic
formulas in the tracked program and serialized in the local output.
