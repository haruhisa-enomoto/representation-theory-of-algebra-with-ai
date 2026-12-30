# Cartan arithmetic for the enlarged evaluation construction

Date: 2026-10-24T20:59:44+09:00
Agent: /root
Status: `verified-computationally` for the exact integer matrices below.
The module constructions and Hom calculations are separate `proved/agent`
arguments, not independently audited or owner-checked.

The constructed algebra is split basic over Q with seventeen simples,
dimension 10234 and Cartan determinant -1. At the arithmetic checkpoint its global dimension was
undetermined; the subsequent symbolic proof establishes that it is infinite. This calculation checks the matrix arithmetic, not a
projective resolution or a CDC counterexample.

The program contains the full original sixteen-object Hom matrix. It checks
two explicit rank-one modifications induced by adding evaluation targets D
and D plus Z, their integer column-operation witnesses, their unchanged
primitive nullvectors and cofactor, and the full seventeen-object border
of the specified 31-dimensional module.

| Checked quantity | Exact result |
|---|---:|
| Host dimension with target D | 9352 |
| Host dimension with target D plus Z | 9497 |
| Both host ranks | 15 |
| Both normalized cofactors | 1 |
| New incoming-column sum | 342 |
| New outgoing-row sum | 379 |
| New endomorphism dimension | 16 |
| Full matrix size | 17 by 17 |
| Full algebra dimension | 10234 |
| Full determinant | -1 |

Regenerate from the repository root:

```bash
uv run python experiments/cartan-determinant-counterexample/enlarged_evaluation_cartan_arithmetic.py
```

Program: [enlarged_evaluation_cartan_arithmetic.py](../../experiments/cartan-determinant-counterexample/enlarged_evaluation_cartan_arithmetic.py).
Backend: SymPy 1.14.0 exact integer matrices, Python 3.12.11.
No QPA operation, module search, randomized input, or numerical approximation
is used. The field of the symbolic construction is Q; the arithmetic is over Z.
The source-row Hom convention differs from the standard Cartan convention
by at most a simultaneous transpose, which leaves the determinant unchanged.

Local, untracked output:
`data/cartan-determinant-counterexample/2026-10-24-enlarged-evaluation-cartan-arithmetic.json`.
It contains the full matrix, ordering, dimensions, pairings and version data.
The checked-in program contains all deterministic inputs and regenerates the
output without requiring any earlier local data file.

Symbolic evidence:

- [Enlarged host and exact Hom comparison](../../threads/cartan-determinant-counterexample/notes/2026-10-24-211137-adding-an-ideal-active-evaluation-preserves-the-cartan-cofactor.md)
- [Actual module, incoming maps and basicness](../../threads/cartan-determinant-counterexample/notes/2026-10-24-211137-a-terminal-augmentation-correction-restores-the-negative-unit-after-enlarging-the-bimodule.md)
- [Complete incoming and outgoing borders](../../threads/cartan-determinant-counterexample/notes/2026-10-24-211137-the-enlarged-evaluation-algebra-has-dimension-10234-and-cartan-determinant-minus-one.md)
- [Exact current homological frontier](../../threads/cartan-determinant-counterexample/notes/2026-10-24-211137-the-enlarged-evaluation-has-an-exact-137-dimensional-relative-kernel.md)

Homological continuation (2026-10-24T21:52:48+09:00): [actual radical recurrence](../../threads/cartan-determinant-counterexample/notes/2026-10-24-213841-a-full-generator-cover-returns-the-radical-in-the-enlarged-evaluation.md). This conclusion is independent of the arithmetic certificate.
