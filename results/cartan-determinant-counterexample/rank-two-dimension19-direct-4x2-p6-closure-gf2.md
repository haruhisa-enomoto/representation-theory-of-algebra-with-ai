# Dimension-19 direct-`(4,2)` P6 closure over `GF(2)`

Date: 2026-07-24T10:04:57+09:00
Status: verified-computationally

## Result

For the dimension-19 Cartan target

```text
[[4,3],[7,5]]
```

on the direct-`(4,2)` quiver, every algebra in

```text
P6=(4,2)|(2,3)|(3,1)|(1,1)
```

has infinite global dimension over `GF(2)`.

The six cubic-tensor orbits give `632` homogeneous orbits and `65,176`
tail-gauge cosets. Characteristic-free right-module splits, gradings, and a
quadratic top-socle test leave `3,507` basis-dependent residual cosets.
Exact stabilizer saturation reduces these to `442` wholly residual orbits.

The linked QPA package reconstructs all `442` presentations. It certifies
`377` root-simple syzygy cycles and `65` generic indecomposable
syzygy-summand cycles, directly or over the opposite algebra. Thus every
residual has infinite global dimension.

The binary dimension-19 frontier falls from `16` to `15` profiles. The
arbitrary-field frontier remains `28`.

## Verification

```text
uv run python tools/research_preflight.py --profile qpa

RAYON_NUM_THREADS=1 uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-4x2-p6-cycles-gf2.py
```

The exact tensor reductions, finite scope, counts, verifier boundary,
conventions, programs, and timings are recorded in
[`2026-07-24-100457-dimension19-direct-4x2-p6-gf2-closure.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-24-100457-dimension19-direct-4x2-p6-gf2-closure.md).
