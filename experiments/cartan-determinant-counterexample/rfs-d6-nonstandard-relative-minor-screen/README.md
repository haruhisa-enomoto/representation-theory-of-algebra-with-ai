# Nonstandard RFS D6 relative-minor screen

This experiment tests the pathology-first complementary-minor compiler on
Asashiba's smallest nonstandard representation-finite selfinjective algebra,
of type `(D6,1/3,1)` in characteristic two.  Its stable AR quiver is
`Z D6/<tau^3>`, but its algebraic triangulated realization is nonstandard.

The verifier constructs the two-vertex algebra, checks its complete finite
module catalog and stable AR layout, classifies every negative selected pair
and triple under `C3 x C2`, and certifies a direct-summand recurrence for one
relative simple resolution in every orbit.  It also classifies all negative
principal mesh minors on omitted six-sets and, for their five symmetry
classes, checks the exact quotient-category factorization

```text
I + F = M[J,J] D.
```

Here `F` is the relative-kernel transition matrix and `D` is the Hom matrix
of the ideal quotient by the selected generator.

Run from the repository root:

```text
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  tools/research_preflight.py --profile qpa --json
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/rfs-d6-nonstandard-relative-minor-screen/verify.py \
  --output data/cartan-determinant-counterexample/nonstandard-rfs-d6-relative-minor-screen-gf2.json
```

The coefficient field is `GF(2)` and QPA uses right modules.  The integer
mesh-minor census is coefficient-independent.
