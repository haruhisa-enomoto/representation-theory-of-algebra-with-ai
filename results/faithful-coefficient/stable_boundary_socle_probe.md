# Stable-boundary socle/top probe: hereditary D4

Date: 2026-07-11T19:27:55+09:00

Command: `bash tools/uv-run python experiments/faithful-coefficient/stable_boundary_socle_probe.py`

Conventions: GF(2); right A-modules; pB right B, Bt left B.

Method: QPA Hom matrices modulo the span of maps factoring through all injectives; all coordinate products and radical joint kernels computed by exact GF(2) row reduction.

The costable boundary vertices are `[1, 2, 3, 4, 9, 10, 11, 12]`, with
`p=[1, 2, 3, 4]` and `t=[9, 10, 11, 12]`.

| u | dim pBe_u | mult S_u in soc(pB) | dim L_u e_9 | dim e_uBt | mult left S_u in soc(Bt) |
|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 0 | 5 | 5 | 0 |
| 2 | 1 | 0 | 1 | 3 | 3 |
| 3 | 1 | 0 | 1 | 3 | 3 |
| 4 | 1 | 0 | 1 | 3 | 3 |
| 9 | 5 | 5 | 5 | 1 | 0 |
| 10 | 3 | 0 | 3 | 2 | 0 |
| 11 | 3 | 0 | 3 | 2 | 0 |
| 12 | 3 | 0 | 3 | 2 | 0 |

Exact coordinate-ideal orders:

```text
row dominator edges:    [[1, 9], [1, 10], [1, 11], [1, 12]]
row minima:             [2, 3, 4, 9, 10, 11, 12]
column dominator edges: [[1, 2], [1, 3], [1, 4]]
column minima:          [2, 3, 4, 9, 10, 11, 12]
```

Thus `f_Q^1=f_S^1=7`.  By contrast,

```text
soc(pB): support={'9': 5},
          support count=1,
          composition length=5,
          actual simple submodules over GF(2)=31;

top(Bt): support={'9': 1, '10': 1, '11': 1, '12': 1},
         support count=4,
         composition length=4,
         simple quotient kernels over GF(2)=4;

soc(Bt): support={'2': 3, '3': 3, '4': 3},
         support count=3,
         composition length=9,
         actual simple submodules over GF(2)=21.
```

Six of the seven row-minimal coordinate ideals are nonsimple.  Their terminal
socle images `L_u e_9` have dimensions `1` or `3`, proper subspaces of the
five-dimensional full coordinate `L_9 e_9=pBe_9`.  Hence the nonzero radical
inside `L_u` does not contain the full coordinate ideal `L_9`; minimality is
controlled by full factorization spans, not by simple socle support or
multiplicity.

This refutes simple-socle/top formulas for the special D4 FL1 boundary pair; it does not refute FL1, which holds here 7=7.
