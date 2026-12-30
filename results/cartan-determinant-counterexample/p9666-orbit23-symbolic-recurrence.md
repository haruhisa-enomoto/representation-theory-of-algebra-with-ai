# Computation: P9666 orbit 23 symbolic syzygy recurrence

Date: 2026-07-30T10:47:10+09:00

Agent: codex

Status: verified-computationally

## Scope and conventions

This computation exhausts all filtered completions over `GF(2)` of the
homogeneous orbit identified by `P9666_ORBIT23_HOMOGENEOUS_SIGNATURE` in
profile `D36-S042-(2,4)-P9666`.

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
  aborts this certificate and has no closing force.

The result covers this exact orbit, not orbit 24, another P9666 orbit,
another field, or the complete dimension-36 box.

## Maintained program

Run from the repository root:

```bash
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit23-recurrence/verify.py
```

The QPA session preflight passed. The ignored machine-readable output is:

```text
data/cartan-determinant-counterexample/p9666-orbit23-recurrence/
  certificate.json
```

## Exact result

```text
raw filtered-tail assignments                 2^43
complete flat assignments                     2^21
quotient dimension                               36
relation multiples checked                  161,200
selected pivot rows                          37,412
dependent rows checked                      123,788
nonconstant residuals checked                 9,776
dim Omega(M_x1)                               (7,8)
dim Omega^2(M_x1)                           (10,11)
```

The exact active/inactive Boolean chart reduces the raw 43-dimensional tail
cube to 256 successful degree-seven active states. The common degree-eight
and degree-nine condition leaves the stated `2^21` flat tails. One complete
symbolic quotient audit verifies all relation dependencies and the required
radical layers.

Claim 60 mechanically selects the quadratic complement `x1*y0`. The map

```text
F:e0A direct_sum e1A -> e0A,
F(b0,b1)=x1*y0*b0+x0*b1
```

is the actual minimal presentation of `Omega(M_x1)` on every flat tail. If

```text
p=z0*z10+z4*z10+z10*z11*z15+z10*z12*z16+z19,
```

then Claim 57's ordinary coordinate blocks reduce to

```text
C ~ I6 direct_sum [p],       D ~ I7,       T ~ I16.
```

Thus the composition-pairing rank, and hence the multiplicity of `M_x1` in
`Omega^2(M_x1)`, is two or three on every flat tail. Every flat algebra in
this orbit has infinite global dimension.

## Verification boundary

The verifier reconstructs the literal homogeneous signature, every
flatness stage through degree nine, the complete Boolean quotient, the
quadratic top, the actual minimal presentation, its polynomial kernel and
arrow actions, and all recurrence-rank blocks. The recorded complete run
took `156.97` seconds.

Two QPA oracle fibers cover both residual-rank values. They agree on quotient
dimension, both syzygy dimension vectors, endomorphism dimension, Hom
dimensions, and composition-pairing rank. Focused registry and pre-tail
tests also passed. No hash comparison was used or needed.

The mathematical account is
[`2026-07-30-104710-p9666-orbit23-symbolic-recurrence.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-104710-p9666-orbit23-symbolic-recurrence.md).
