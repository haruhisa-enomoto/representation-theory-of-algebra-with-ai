# Computation: P9666 orbits 5 and 6 symbolic syzygy recurrence

Date: 2026-07-30T10:04:12+09:00

Agent: codex

Status: verified-computationally

## Scope and conventions

This computation exhausts all filtered completions over `GF(2)` of the two
homogeneous orbits identified by `P9666_ORBIT5_HOMOGENEOUS_SIGNATURE` and
`P9666_ORBIT6_HOMOGENEOUS_SIGNATURE` in profile
`D36-S042-(2,4)-P9666`.

- Cartan matrix: `((8,9),(9,10))`.
- Arrow counts: `(2,4)`.
- Radical layers:
  `(2,4);(3,4);(3,2);(2,2);(2,2);(2,2);(2,1);(0,1)`.
- Coefficient field: `GF(2)`.
- Path multiplication: left-to-right.
- Module side: right.
- Python: `3.12.11`.
- Algebra/module engine: `qpa-rust 0.1.0` through the Python `qpa` API.
- Nondeterminism: none.
- Coverage caps: none. Explicit optional work limits all passed; a limit miss
  aborts the certificate and has no closing force.

The result covers these two exact orbits, not another P9666 orbit, another
field, or the complete dimension-36 box.

## Maintained program

Run from the repository root:

```bash
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbits5-6-recurrence/verify.py
```

The QPA session preflight passed. The ignored machine-readable output is:

```text
data/cartan-determinant-counterexample/p9666-orbits5-6-recurrence/
  certificate.json
```

## Exact result

```text
                                                   orbit 5       orbit 6
raw filtered-tail assignments                        2^49          2^49
complete flat assignments                            2^23          2^21
quotient dimension                                     36            36
relation multiples checked                        169,058       169,058
selected pivot rows                                37,412        37,412
dependent rows checked                            131,646       131,646
nonconstant residuals checked                      10,163        10,163
dim Omega(M_x1)                                     (7,8)         (7,8)
dim Omega^2(M_x1)                                 (10,11)       (10,11)
```

The exact active/inactive Boolean charts reduce both raw 49-dimensional
tail cubes to 256 successful degree-seven active states. Complete
degree-eight and degree-nine rank conditions then produce the two stated
flat loci. One symbolic quotient calculation for each family verifies all
relation dependencies and the required radical layers.

Claim 60 mechanically selects the quadratic complement `x1*y0`. The map

```text
F:e0A direct_sum e1A -> e0A,
F(b0,b1)=x1*y0*b0+x0*b1
```

is the actual minimal presentation of `Omega(M_x1)` on every flat tail.
Claim 57's ordinary coordinate blocks reduce to

```text
orbit 5: C ~ I7, D ~ I8 direct_sum [z11],     T ~ I17;
orbit 6: C ~ I8, D ~ I8 direct_sum [z3+z10], T ~ I18.
```

Thus the composition-pairing rank, and hence the multiplicity of `M_x1` in
`Omega^2(M_x1)`, is one or two on every flat tail. Every flat algebra in
either orbit has infinite global dimension.

## Verification boundary

The verifier reconstructs both literal homogeneous signatures, every
flatness stage through degree nine, both complete Boolean quotients, the
quadratic top, the actual minimal presentations, their polynomial kernels
and arrow actions, and all recurrence-rank blocks. The recorded complete
runs took `139.37` seconds for orbit 5 and `141.29` seconds for orbit 6.

Five QPA oracle fibers cover both residual-rank values in both families.
They agree on quotient dimension, both syzygy dimension vectors,
endomorphism dimension, Hom dimensions, and composition-pairing rank.
Focused library, registry, and pre-tail tests also passed. No hash
comparison was used or needed.

The mathematical account is
[`2026-07-30-100412-p9666-orbits5-6-symbolic-recurrence.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-100412-p9666-orbits5-6-symbolic-recurrence.md).
