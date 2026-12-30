# Three-Kronecker relative-completion wall over `GF(5)`

Date: 2026-08-10T04:41:02+09:00

Updated: 2026-08-18T11:10:50+09:00

## Result

Let `T=T(H_3)` be the trivial extension of the three-arrow Kronecker path
algebra.  Use right modules.  Let `I_1,I_2` be the inflated hereditary
injectives and let `X` be the inflated `(1,1)` brick supported on the first
Kronecker arrow.  After basicizing the regular module, put

```text
M=T_1 direct_sum T_2 direct_sum I_2 direct_sum X
  direct_sum Omega(I_1) direct_sum Omega(X).
```

The exact Hom matrix is

```text
[2 3 3 1 1 1]
[3 2 1 1 3 2]
[3 1 1 0 3 3]
[1 1 1 1 1 1]
[1 3 3 3 1 0]
[1 2 2 2 1 1],
```

with determinant `-1`.  Thus `End_T(M)` is a 60-dimensional algebra with
six simples and the desired Cartan orientation.

QPA's relative simple-resolution operation gives projective dimension `2`
for simples `1,2,3,5`.  Let `U` and `V` denote the first stripped relative
kernels for simples `4` and `6`; their `T`-dimension vectors are

```text
dimvec(U)=(3,8),       dimvec(V)=(8,3).
```

Exact module-isomorphism tests give the first four kernels as

```text
simple 4: U, V^2, U^2, V^4,
simple 6: V, U,   V^2, U^2.
```

Minimal right `add(M)`-approximation is additive on finite direct sums, so
these identities iterate.  Both simples have infinite projective dimension,
and `End_T(M)` is not a Cartan counterexample.

The determinant wall is exact:

```text
det C(End_T(M direct_sum U))                 = 1,
det C(End_T(M direct_sum V))                 = 1,
det C(End_T(M direct_sum U direct_sum V))    = 1.
```

Hence adjoining either first missing relative kernel flips the Cartan
orientation before it can terminate the corresponding recurrence.  The
modules `U,V` are the actual stripped QPA kernels; only their dimension
vectors are used above, and they are not identified with standard modules of
the same dimension vectors.

## Indirect second-syzygy enlargement

The first indirect Schur-factor-`+1` candidate is

```text
M'=M direct_sum Omega^2(X),       dimvec Omega^2(X)=(5,2).
```

Its exact Hom matrix is

```text
[2 3 3 1 1 1 5]
[3 2 1 1 3 2 2]
[3 1 1 0 3 3 0]
[1 1 1 1 1 1 2]
[1 3 3 3 1 0 6]
[1 2 2 2 1 1 4]
[5 2 2 0 5 5 1],
```

with determinant `-1` and total dimension `99`.  Simples `1,2,3,5,7` have
projective dimensions `2,2,3,2,2`.  For the other two, exact module
isomorphism tests still give

```text
Omega(U) ~= V^2,       Omega(V) ~= U,
```

and the resulting alternating doubling recurrence.  Thus `M'` preserves the
negative orientation but its endomorphism algebra still has infinite global
dimension.

## Reproduction

From the repository root:

```text
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/three-kronecker-relative-completion-qpa.py \
  --prime 5 \
  --output data/cartan-determinant-counterexample/three-kronecker-relative-completion-gf5.json
```

The machine-readable output is ignored at
`data/cartan-determinant-counterexample/three-kronecker-relative-completion-gf5.json`.

## Provenance and conventions

- Engine: `qpa` Python binding, source-faithful Rust QPA port.
- Port commit reported by the binding:
  `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.
- Coefficient field: `GF(5)`.
- Module side: right.
- Path convention: QPA left-to-right path multiplication.
- The certificate uses QPA's exact
  `ProjectiveResolutionOfSimpleModuleOverEndo` translation, direct sums, Hom
  bases, kernels, and module-isomorphism tests; it does not depend on a
  bounded endomorphism-relation conversion.
