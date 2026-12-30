# Computation: P9666 orbits 13 and 14 symbolic syzygy recurrence

Date: 2026-07-30T08:22:10+09:00

Agent: codex

Status: verified-computationally

## Scope and conventions

This computation exhausts all filtered completions over `GF(2)` of the two
homogeneous orbits identified by
`P9666_ORBIT13_HOMOGENEOUS_SIGNATURE` and
`P9666_ORBIT14_HOMOGENEOUS_SIGNATURE` in profile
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
- Coverage caps: none.

The result covers these two exact orbits, not another P9666 orbit, another
field, or the complete dimension-36 box.

## Maintained program

Run from the repository root:

```bash
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit13-14-recurrence/verify.py
```

Audit the preserved symbolic output with:

```bash
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit13-14-recurrence/verify.py --reuse
```

The QPA session preflight passed. Ignored machine-readable outputs are:

```text
data/cartan-determinant-counterexample/p9666-orbit13-14-recurrence/
  symbolic_rank.json
  certificate.json
```

## Exact result

```text
                                  orbit 13        orbit 14
raw filtered-tail assignments         2^49            2^49
flat assignments                      2^21            2^24
quotient dimension                       36               36
relation multiples checked          169,058          169,058
selected pivot rows                  37,412           37,412
dependent rows checked              131,646          131,646
nonconstant residuals checked        10,223           10,223
dim Omega(M_x1)                       (7,8)            (7,8)
dim Omega^2(M_x1)                   (10,11)          (10,11)
```

The declared map `e0A direct_sum e1A -> e0A`, with generator images
`x1*y0,x0`, is certified as the actual minimal presentation of
`Omega(M_x1)` on every flat tail.

The exact coordinate-block reductions are:

```text
orbit 13:
  C ~ I6 direct_sum [z4*z9+z17], D ~ I7, T ~ I16

orbit 14:
  C ~ I7 direct_sum [z1+z8+z12*z17+z14*z18]
  D ~ I7 direct_sum column(z2+z9,z10,z11)
  T ~ I17.
```

They give the complete composition-pairing distributions

```text
orbit 13: rank 2 on 2^20; rank 3 on 2^20
orbit 14: rank 1 on 7*2^20; rank 2 on 2^23; rank 3 on 2^20.
```

Thus `M_x1` is a direct summand of `Omega^2(M_x1)` on every flat tail of
both families.

## Verification boundary

The verifier reconstructs both literal signatures, every flatness stage
through degree nine, the complete Boolean quotient, the actual minimal
presentation, its polynomial kernel and arrow actions, and Claim 57's three
rank blocks. It mechanically derives the distributions by enumerating eight
residual-active assignments for orbit 13 and 1,024 for orbit 14, then scales
over the free variables.

Symbolic generation took `204.89` seconds for orbit 13 and `187.38` seconds
for orbit 14. The source-faithful QPA reference oracles check the homogeneous
members and agree on quotient and syzygy dimensions, endomorphism dimension,
Hom dimensions, and pairing rank. A fresh `--reuse` audit passed in `0.46`
seconds. No hash comparison was used or needed.

The mathematical account is
[`2026-07-30-082210-p9666-orbits13-14-symbolic-recurrence.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-082210-p9666-orbits13-14-symbolic-recurrence.md).
