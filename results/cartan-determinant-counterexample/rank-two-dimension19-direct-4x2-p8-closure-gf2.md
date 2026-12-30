# Dimension-19 direct-`(4,2)` P8 closure over `GF(2)`

Date: 2026-07-24T07:44:46+09:00
Status: verified-computationally

## Result

For the dimension-19 Cartan target

```text
[[4,3],[7,5]]
```

on the direct-`(4,2)` quiver, the profile

```text
P8=(4,2)|(3,2)|(3,1)|(0,2)
```

has infinite global dimension over `GF(2)`.

A characteristic-free argument closes every filtered algebra whose first
quadratic quotient-dual space has proper left support. In the binary census
this removes `40` of `49` homogeneous orbits. The remaining nine have
`1,152` tail-gauge cosets. Grading and top-socle screens leave `498`
basis-dependent residuals; exact stabilizer saturation reduces them to
`55` wholly residual orbits covering `202` cosets.

The linked QPA verifier reconstructs all `55` presentations. On right modules
over the opposite algebra, `S0` splits from its own second syzygy in `17`
cases and from its third syzygy in `38`. Thus every residual has infinite
global dimension.

The binary dimension-19 frontier falls from `17` to `16` profiles. The
arbitrary-field frontier remains `28`.

## Verification

```text
uv run python tools/research_preflight.py --profile qpa

RAYON_NUM_THREADS=1 uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-4x2-p8-cycles-gf2.py
```

The exact scope, tensor reduction, counts, conventions, regeneration
commands, and timing are recorded in
[`2026-07-24-074446-dimension19-direct-4x2-p8-gf2-closure.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-24-074446-dimension19-direct-4x2-p8-gf2-closure.md).
