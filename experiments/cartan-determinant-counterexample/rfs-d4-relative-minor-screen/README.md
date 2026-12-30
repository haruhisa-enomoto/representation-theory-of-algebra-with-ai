# Realizable RFS D4 relative-minor screen

This experiment tests the complementary-mesh-minor compiler on Asashiba's
standard representation-finite selfinjective algebra of type `(D4,1,1)`.
Its stable Auslander--Reiten quiver is `Z D4 / <tau^5>`.  The verifier:

- constructs the algebra over `GF(3)` from its quiver and relations;
- verifies that it has dimension 14, four projective-injectives, and 20
  nonprojective indecomposable modules;
- classifies the negative one-, two-, and three-object complementary mesh minors up
  to `C5 x S3`;
- checks one module representative of every negative orbit type; and
- certifies infinite relative projective dimension by finding an earlier
  relative kernel as a direct summand of a later kernel.

This exhausts every negative selected subset of cardinality at most three.
Run from the repository root:

```text
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  tools/research_preflight.py --profile qpa --json
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/rfs-d4-relative-minor-screen/verify.py
```

The coefficient field is `GF(3)` and QPA uses right modules.  The integer
mesh calculation is coefficient-independent.
