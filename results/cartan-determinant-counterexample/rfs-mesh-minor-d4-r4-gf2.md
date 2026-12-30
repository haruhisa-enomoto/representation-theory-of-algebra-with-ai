# `D4/<tau^4>` complementary mesh-minor screen

Status: verified-computationally over `GF(2)` for the exact finite scope
described below.

Date: 2026-08-10T06:08:56+09:00

## Scope and conventions

The calculation uses the standard mesh category of
`Z D4 / <tau^4>`.  The bipartite orientation has centre `1` and leaves
`0,2,3`; vertex `(i,p)` has index `4*p+i`, with `p` modulo four.  QPA builds
the quotient of the 16-vertex repetition quiver by all mesh relations over
`GF(2)` and computes its Hom matrix.  SymPy computes exact integer
determinants of principal submatrices of the stable mesh matrix.

The Python QPA preflight passed with the source-faithful port at commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.  The module-side issue is only
a convention transpose of the Hom matrix and does not affect any principal
determinant; the cluster-orthogonality test imposes both directions.

## Exact result

The mesh algebra has dimension `112`, and the full stable mesh matrix has
determinant zero.  Among all `C(16,4)=1820` four-subsets `T`, the
complementary principal minor distribution is

```text
-2:    8
-1:  258
 0: 1396
+1:  158
```

Since `[1]=tau` on this quotient, the exact Hom matrix identifies precisely
`50` cluster-tilting four-subsets, the known type-`D4` cluster count.  Every
one of those 50 subsets has complementary mesh minor `+1`.

The canonical slice `{0,1,2,3}` has minor `+1`.  Two explicit negative
non-cluster-tilting atoms are

```text
T={0,1,2,9}: complementary minor -1,
T={0,2,3,5}: complementary minor -2.
```

Thus negative orientation is abundant in the stable mesh, but ordinary
cluster-tilting geometry excludes it in this category.

## Verification

Run:

```text
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  tools/research_preflight.py --profile qpa --json
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/rfs-mesh-minor-screen/verify.py
```

The verifier asserts the algebra dimension, full determinant, complete
four-subset distribution, cluster count, cluster-minor distribution, and
both displayed negative atoms.
