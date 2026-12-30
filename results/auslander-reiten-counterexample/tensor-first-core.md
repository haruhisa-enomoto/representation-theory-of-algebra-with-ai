# The 200-dimensional tensor-first Tachikawa core

Date: 2026-10-09T09:40:49+09:00
Agent: /root
Status: verified-computationally, for the stated finite presentation and embedding

Python QPA over Q verifies the four-vertex, thirteen-arrow, 26-relation
presentation of

    E=(C⊗C)⋉(D(C⊗C))_(beta⊗beta),

where C has dimension 10 and beta(x)=−x, beta(u)=u, beta(t)=−t.
The complete quiver and the mathematical reason this core can replace the
old 400-dimensional core are in the
[construction note](../../threads/auslander-reiten-counterexample/notes/2026-10-09-094049-tensor-first-tachikawa-core.md).

## Manifest

- Program: `experiments/auslander-reiten-counterexample/check_tensor_first_core.py`.
- Local output: `data/auslander-reiten-counterexample/tensor-first-core.json`,
  ignored by Git.
- Exact invocation from the repository root:

  ```text
  uv run python experiments/auslander-reiten-counterexample/check_tensor_first_core.py --output data/auslander-reiten-counterexample/tensor-first-core.json
  ```

- Backend: Python QPA binding, `qpa-rust` 0.1.0; Python 3.12.11.
- Run: 2026-10-09T09:39:50+09:00; elapsed 13.60 seconds for the computation,
  checks and in-memory certificate construction.
- The Python QPA preflight passed in this session. No GAP call was used.
- Field: Q, q=2, exact rational coefficients, deterministic input.
- Paths multiply in traversal order; QPA right modules are used for
  dimensions of indecomposable projectives. The homological proof uses
  left modules separately.

## Exact checks

1. The quotient has dimension 200 and Loewy length 10.
2. Its indecomposable projectives have dimensions (72,48,48,32), in vertex
   order (ee,ef,fe,ff).
3. Its canonical basis has 100 paths without the new w and 100 paths
   containing w exactly once.
4. All 26 relations map to zero in T⊗T, where T is the previously certified
   20-dimensional quotient C⋉(DC)_beta and the new w maps to w_old⊗w_old.
5. The 200 canonical-basis images have rank 200. Their coordinates lie in
   (C⊗C)⊕((DC)_beta⊗(DC)_beta), of dimension 200. This certifies the
   presentation's identification with the stated twisted extension.

Each path image is a pure tensor. Its two factors are multiplied and reduced
by QPA; Python only forms scalar sums and tensor coordinates. The comparison
rank is also checked by QPA, as a map of vector-space modules over Q. The
output retains the quiver, relations, normal basis, ordered factor basis,
and sparse coordinates of all 200 images.

## Arithmetic consequences and scope boundary

The output additionally records, by integer arithmetic from the existing
[certified minimal seed prefix](minimal-seed-bimodule-prefix.md), the new
induced bimodule term dimensions

    (10816,34944,63168,91392,119616,147840,176064).

Section 6 of the construction note proves the induction homology dimensions
(381,0,18,0,1), and hence the fifth cokernel dimension 66864. These are
mathematical inputs to the dimension arithmetic, not homology or rank
computations of the large induced matrices in this run.

For the same full-coinduction and free-cover recipe, the resulting symmetric
algebra dimensions are

    new: 1600+2·39999^5·66864,
    old: 3200+2·159999^5·267456.

The old dimension exceeds 4096 times the new one. The output checks the
integer inequality and records the analogous bar-prefix comparison.
Neither comparison concerns smallest representatives. No connecting
bimodule, final Tachikawa algebra, final module, or all-degree Ext group
has been computed here. The counterexample argument has proved/agent
status and is not upgraded by these finite checks.
