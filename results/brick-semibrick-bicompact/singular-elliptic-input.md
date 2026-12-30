# Finite checks for the singular elliptic input

Date: 2026-09-23T09:08:05+09:00
Agent: /root
Status: verified-computationally over Q, for the specified finite inputs

The [mathematical note](../../threads/brick-semibrick-bicompact/notes/2026-09-23-090422-singular-elliptic-inputs-and-primitive-tail-corners.md)
defines two three-vertex algebras A^+, A^±, their augmentation brick B,
its proper tail V, and a square-zero two-by-two matrix. This deterministic
check constructs those algebras in QPA and verifies the following data.

| Invariant | A^+ | A^± |
|---|---|---|
| Algebra dimension | 37 | 36 |
| Indecomposable projective dimension vectors | (1,6,22), (0,1,6), (0,0,1) | (1,6,21), (0,1,6), (0,0,1) |
| dim End(B), dim Ext^1(B,B) | 1, 4 | 1, 4 |
| Projective-cover kernel K | (0,5,21) | (0,5,20) |
| dim Hom(K,V) | 4 | 4 |
| Images of the four QPA basis maps K->V | All equal V | All equal V |
| Entries of the square of the displayed matrix | All zero | All zero |
| Linear trace u_1-t_1 | Nonzero | Nonzero |

The coefficient field is Q. Modules are right modules with row matrices;
paths multiply in traversal order. Backend: QPA Rust port, Python binding
`qpa-rust` 0.1.0, Python 3.12.11. The QPA preflight passed before the run.
There is no randomized input and no module enumeration.

From the repository root, regenerate the certificate with:

```bash
uv run python experiments/brick-semibrick-bicompact/verify_singular_elliptic_input.py
```

Program: [verify_singular_elliptic_input.py](../../experiments/brick-semibrick-bicompact/verify_singular_elliptic_input.py).
Local output: `data/brick-semibrick-bicompact/singular-elliptic-input.json`.
That data file is ignored by Git; the program contains all inputs and
asserts every expected invariant listed above.

The check establishes only these finite statements over Q. The global
quadratic presentation, uniqueness of the finite-dimensional simple over C,
and singularity of the completed domain follow from the separate proof.
No bicompact torsion pair has been constructed or certified.
