# Computation: P9666 orbit 73 symbolic syzygy recurrence

Date: 2026-07-30T09:19:47+09:00

Agent: codex

Status: verified-computationally

## Scope and conventions

This computation exhausts all filtered completions over `GF(2)` of the
homogeneous orbit identified by `P9666_ORBIT73_HOMOGENEOUS_SIGNATURE` in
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
- Coverage caps: none. The explicit optional work limits all pass; a limit
  miss aborts this certificate and has no closing force.

The result covers this exact orbit, not another P9666 orbit, another field,
or the complete dimension-36 box.

## Maintained program

Run from the repository root:

```bash
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit73-recurrence/verify.py
```

The QPA session preflight passed. The ignored machine-readable output is:

```text
data/cartan-determinant-counterexample/p9666-orbit73-recurrence/
  certificate.json
```

## Exact result

```text
raw filtered-tail assignments                 2^40
complete flat assignments                     2^21
quotient dimension                               36
relation multiples checked                  157,271
selected pivot rows                          37,412
dependent rows checked                      119,859
nonconstant residuals checked                 9,747
dim Omega(M_x1)                               (7,8)
dim Omega^2(M_x1)                           (10,11)
```

The exact flatness calculation reduces the degree-seven condition to a
17-variable active cube. Exactly 256 of its 131,072 states have the target
rank; nine further directions are inactive. Those 256 states form an exact
eight-parameter Boolean graph, and the four degree-eight tail coordinates
are free. One complete symbolic quotient calculation through degree nine
then proves the stated `2^21`-point flat locus and the required radical
layers.

Claim 60 mechanically selects the quadratic complement `x1*y1`. The map

```text
F:e0A direct_sum e1A -> e0A,
F(b0,b1)=x1*y1*b0+x0*b1
```

has image dimension vector `(7,8)`, kernel dimension vector `(10,11)`, and
kernel contained in the radical of the source. It is therefore the actual
minimal presentation of `Omega(M_x1)` on every flat tail.

Claim 57's ordinary coordinate blocks reduce identically to

```text
C ~ I8,       D ~ I9,       T ~ I18.
```

Thus the composition-pairing rank, and hence the multiplicity of `M_x1` in
`Omega^2(M_x1)`, is exactly one on all `2^21` flat tails. Every flat algebra
in this orbit has infinite global dimension.

## Verification boundary

The verifier reconstructs the literal homogeneous signature, every
flatness stage through degree nine, the complete Boolean quotient, the
quadratic top, the actual minimal presentation, its polynomial kernel and
arrow actions, and all three recurrence-rank blocks. The recorded complete
run took `30.80` seconds.

The source-faithful QPA oracle independently checks the homogeneous member.
It agrees on quotient dimension, both syzygy dimension vectors,
endomorphism dimension, Hom dimensions `(2,2)`, and pairing rank one.
Focused library, registry, and pre-tail tests also passed. No hash
comparison was used or needed.

The mathematical account is
[`2026-07-30-091947-p9666-orbit73-symbolic-recurrence.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-091947-p9666-orbit73-symbolic-recurrence.md).
