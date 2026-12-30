# Exact Cartan arithmetic for the triangular coefficient constructions

Date: 2026-10-24T23:46:21+09:00
Agent: /root
Status: verified-computationally for the three displayed Hom matrices only.
The module constructions, Hom calculations, basicness and projective-resolution
arguments are proved/agent, not independently audited or owner-checked.

The coefficient algebra is the upper triangular two-by-two algebra over Q.
The matrices use source-row Hom dimensions of right modules, with the same
object ordering in rows and columns. The symbolic constructions supply the
matrices; this calculation checks their integer arithmetic.

| Generator | Algebra dimension | Rank | Determinant |
|---|---:|---:|---:|
| R plus J_e | 48 | 4 | −1 |
| R plus J_e plus Z | 58 | 4 | 0 |
| R plus E_e plus E_f plus E_s plus J_e plus Z | 412 | 7 | 0 |

The first algebra has infinite global dimension by its explicit simple-module
return. The other two have singular Cartan matrices and thus cannot have finite
global dimension. The eight-object construction also has an explicit return
of a different row module. No CDC counterexample is obtained.

Regenerate from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/triangular_coefficient_cartan_arithmetic.py
```

The [program](../../experiments/cartan-determinant-counterexample/triangular_coefficient_cartan_arithmetic.py)
embeds all inputs. It checks the three determinants, ranks and dimensions,
the evaluation Hom-block assembly, and both nullvectors for the eight-object
matrix. It does not calculate module Hom spaces or projective resolutions.
No scratch or ignored data input is needed.

Output: `data/cartan-determinant-counterexample/2026-10-24-triangular-coefficient-cartan-arithmetic.json`.
Backend: Python 3.12.11, SymPy 1.14.0, exact integer arithmetic.

Program SHA256: `e9ef258e4b5dcdaa062425e6eafbface2b0360c8c97c59fc5ccc506d093b24de`.
Output SHA256: `4ab06e73816f74744f9e822638d9b299700ad6e188952ad272c44b6008bc8fb0`.

Symbolic evidence:

- [Coefficient source and unbuffered evaluator](../../threads/cartan-determinant-counterexample/notes/2026-10-24-234621-a-hereditary-coefficient-algebra-and-its-balanced-simple-return.md)
- [Direct adjunction and its simple return](../../threads/cartan-determinant-counterexample/notes/2026-10-24-234621-direct-row-adjunction-retains-a-negative-unit-and-a-simple-return.md)
- [Eight-object Hom matrix and basicness](../../threads/cartan-determinant-counterexample/notes/2026-10-24-234621-the-triangular-balanced-image-completion-has-a-singular-cartan-matrix.md)
- [The completed generator's complementary-row return](../../threads/cartan-determinant-counterexample/notes/2026-10-24-234621-the-triangular-image-completion-returns-the-complementary-row.md)
