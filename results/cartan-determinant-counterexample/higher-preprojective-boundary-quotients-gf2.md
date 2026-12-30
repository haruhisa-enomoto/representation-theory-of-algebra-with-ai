# Vertex-boundary quotients of the smallest tensor precluster category

Date: 2026-08-10
Agent: codex

## Exact question

Work over `GF(2)` with the 9-vertex, 26-dimensional algebra

```text
Gamma = Pi_5((A_2^2)^op tensor A_2^2)
```

and its fifteen-object `2`-precluster category `C` from Claim 94.  For every
nonempty subset `V` of the nine vertices, form the idempotent quotient

```text
Gamma_V = Gamma / Gamma(1-e_V)Gamma
```

and the inherited category

```text
C_V = C intersect mod(Gamma_V).
```

The computation asks exactly when `C_V` is again `2`-precluster.  It covers
all `2^9-1=511` nonempty vertex subsets.  It does not classify other
precluster categories in these quotients, and it does not cover boundary
extensions obtained by adding new vertices.

## Construction and checks

For each vertex subset, the verifier constructs the quotient presentation by
deleting the complementary vertices and arrows and projecting every relation
to the surviving full subquiver.  An original module lies in
`mod(Gamma_V)` exactly when its dimension is zero at every deleted vertex;
its surviving arrow matrices give the corresponding `Gamma_V`-module.

The verifier then checks the three defining conditions directly:

1. `C_V` contains every indecomposable projective and injective
   `Gamma_V`-module;
2. `C_V` is closed under both `tau_2` and `tau_2^{-1}` after indecomposable
   decomposition;
3. `Ext^1(C_V,C_V)=0`.

For every successful category it also computes the complete Hom matrix and
its integer determinant.

## Complete result

Only four of the 511 quotients pass:

| Retained vertices | Quotient dimension | Objects in `C_V` | Hom determinant |
|---|---:|---:|---:|
| `{1}` | 1 | 1 | `1` |
| `{9}` | 1 | 1 | `1` |
| `{1,9}` | 2 | 2 | `1` |
| `{1,2,3,4,5,6,7,8,9}` | 26 | 15 | `0` |

The first three are semisimple: the end vertices become isolated after the
other vertices are killed.  The last is the unchanged ambient algebra.
Therefore no proper nonsemisimple vertex-idempotent quotient inherits a
`2`-precluster category from `C`, and no proper inherited quotient supplies a
negative Hom determinant.

## Reproduction

From the repository root:

```bash
CARGO_TARGET_DIR=/tmp/cartan-hpp-durable-target \
  cargo +1.89.0 run \
  --manifest-path experiments/cartan-determinant-counterexample/higher-preprojective-precluster-boundary/Cargo.toml \
  --offline --quiet -- \
  --boundary \
  --output data/cartan-determinant-counterexample/higher-preprojective-boundary-quotients-gf2.json
```

The deterministic run took about seven seconds.  The local machine-readable
output is
`data/cartan-determinant-counterexample/higher-preprojective-boundary-quotients-gf2.json`
(5,329 bytes in the recorded run).  It contains all four Hom matrices and
the exact retained/deleted vertex lists.  The `data/` directory is ignored by
Git.

Backend and conventions are the same as the companion Claim-94 audit:
Rust/Cargo `1.89.0`, `qpa-core 0.1.0`, `qpa-gbnp 0.1.0`, `numerica 2.1.0`,
right modules, and exact specialized `GF(2)` coefficients.  QPA performs all
algebra, module, Ext, translation, decomposition, Hom, and isomorphism
computations; Bareiss elimination only takes determinants of the resulting
integer Hom matrices.
