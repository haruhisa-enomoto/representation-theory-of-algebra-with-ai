# An integral Cartan matrix with negative determinant on a swapped tensor square

Date: 2026-12-03T05:19:31+09:00
Agent: /root/descent (matrix and initial calculation), /root (certificate and permutation-based verification)
Status: verified-computationally for this 49-label matrix, the subgroups of its specified order-48 group, and its specified tensor-square action.

The certificate contains a 49-by-49 integer matrix C and four permutations in image-list convention, using labels 0 through 48. Rows index simple left modules and columns index projective covers. The permutations generate H of order 48. The [quaternionic construction](../../threads/cartan-determinant-counterexample/notes/2026-12-03-051824-an-integral-cartan-matrix-with-negative-swapped-square.md) gives the two integral lattice gluings used to generate C.

From the repository root, generate the certificate and check the determinants with

```sh
uv run python experiments/cartan-determinant-counterexample/integral_swap_detector.py
```

To check the existing JSON directly run

```sh
uv run python experiments/cartan-determinant-counterexample/integral_swap_detector.py --verify
```

The [program](../../experiments/cartan-determinant-counterexample/integral_swap_detector.py) uses deterministic integer and rational arithmetic. The run used CPython 3.12.11, SymPy 1.14.0 and uv 0.13.7 on x86_64 GNU/Linux. It writes `data/cartan-determinant-counterexample/integral-swap-detector.json`, SHA-256 `93e4bb2ee83fc2f519a608c9310bfa8ded0d6bf254548a7d4d39aaa4e148741e`.

All entries lie between 1 and 18. The check enumerates the subgroups directly in the generated permutation group. All 80 fixed determinants are +1, including det C itself. On ordered pairs the diagonal action and transposition have 64 orbits. For orbit sums, a matrix entry is the sum along the column orbit at any representative of the row orbit. Applying this formula to C⊗C gives determinant −1. The [proper-subgroup and local-field theorem](../../threads/cartan-determinant-counterexample/notes/2026-12-03-051931-a-negative-cartan-determinant-positive-at-every-completion.md) gives the other subgroup signs of the enlarged group.

Label 48 is the unique scalar vertex. Its crossing dimensions are four on both sides. The off-diagonal entries in its inverse Cartan column take the four values 28, 44, 364 and 564, and the diagonal entry is −38015. The checks of the product ranks and inverse column give lower bounds 6932 for the dimension of the scalar-vertex multiplication kernel and 286832 for its positive even extensions to the right scalar simple in any finite-global-dimension realization. These are necessary conditions on an algebra with these dimensions.
