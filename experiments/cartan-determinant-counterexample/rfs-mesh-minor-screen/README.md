# RFS mesh-minor screen

This experiment checks the complementary-minor compiler on the standard
mesh category of `Z D4 / <tau^4>` over `GF(2)`.  It constructs the mesh
algebra with QPA, obtains its exact Hom matrix, identifies the 50 ordinary
cluster-tilting four-subsets using `[1]=tau`, and computes the relevant
integer principal minors of the stable mesh matrix with SymPy.

Run from the repository root:

```text
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  tools/research_preflight.py --profile qpa --json
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/rfs-mesh-minor-screen/verify.py
```

The vertex convention is `4*p+i`, where the bipartite `D4` orientation has
centre `i=1`, leaves `i=0,2,3`, and `p` is taken modulo four.
