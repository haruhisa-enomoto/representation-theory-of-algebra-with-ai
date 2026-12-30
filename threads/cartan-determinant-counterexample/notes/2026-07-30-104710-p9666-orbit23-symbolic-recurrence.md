# P9666 orbit 23 has an exact second-syzygy recurrence

Date: 2026-07-30T10:47:10+09:00

Agent: codex, with independent implementation and mathematical checks by
internal agents

Status: verified-computationally

## Exact scope

Work over `GF(2)`, with left-to-right path multiplication and right modules.
Consider profile

```text
D36-S042-(2,4)-P9666
Cartan matrix       ((8,9),(9,10))
radical layers      (2,4);(3,4);(3,2);(2,2);(2,2);(2,2);(2,1);(0,1).
```

The homogeneous family is the exact census fingerprint
`P9666_ORBIT23_HOMOGENEOUS_SIGNATURE`. It has 43 same-parity tail
coordinates and minimal-relation counts

```text
(0,0),(5,4),(0,1),(0,0),(0,0),(0,0),(0,1),(1,0),(0,0).
```

Every one of its `2^43` raw tails is outside the profile or defines an
algebra of infinite global dimension.

## Exact flat chart

Linear flatness through degree six leaves 26 parameters. The first nonlinear
condition occurs in degree seven. Its active/inactive dimensions are 17 and
ten, and exactly 256 active states have the target residual rank ten. They
form an exact Boolean graph on eight parameters.

After adjoining the four degree-eight tail coordinates, the degree-eight and
degree-nine flatness conditions coincide:

```text
z9 = z7 + z10*z15 + z12*z17.
```

This leaves an exact `2^21`-point flat locus. One symbolic quotient
calculation through degree nine checks `161,200` relation multiples, selects
`37,412` pivot rows, and reduces all `123,788` dependent rows to zero,
including `9,776` nonconstant residuals. The quotient dimension is 36 with
the required radical layers.

## Actual presentation and recurrence

Let

```text
M=M_x1,   dim M=(1,1),
x0=0, x1=1, y0=y1=y2=y3=0.
```

Claim 60 derives the quadratic complement `x1*y0` and gives the common
actual minimal presentation

```text
F:e0A direct_sum e1A -> e0A,
F(b0,b1)=x1*y0*b0+x0*b1.
```

Its image has dimension vector `(7,8)`, its kernel has dimension vector
`(10,11)`, and the kernel lies in the radical of the source. Thus
`ker(F)=Omega^2(M)` on every flat fiber.

Put

```text
p=z0*z10+z4*z10+z10*z11*z15+z10*z12*z16+z19.
```

Claim 57's three ordinary coordinate blocks reduce exactly to

```text
C ~ I6 direct_sum [p],       D ~ I7,       T ~ I16.
```

The multiplicity of `M_x1` in `Omega^2(M_x1)` is therefore `3-p`: it is
three on `2^20` flat tails and two on the other `2^20`. Hence it is positive
throughout, and every flat algebra in this orbit has infinite global
dimension.

## Verification

The maintained verifier reconstructs the literal signature, every flatness
stage through degree nine, the complete symbolic quotient, Claim 60's
presentation, the polynomial kernel and arrow actions, and all three
recurrence blocks. The complete recorded run took `156.97` seconds.

Two fibers with `p=0` and `p=1` were checked using `qpa-rust 0.1.0` through
the Python `qpa` API. QPA agrees on quotient dimension, both syzygy
dimension vectors, endomorphism dimension, Hom dimensions, and
composition-pairing ranks three and two.

The program, exact command, conventions, machine-output manifest, and
verification boundary are recorded in
[`p9666-orbit23-symbolic-recurrence.md`](../../../results/cartan-determinant-counterexample/p9666-orbit23-symbolic-recurrence.md).

## Canonical implications

- Strengthen Claim 56 from eleven to twelve exact P9666 homogeneous orbits.
- Register the exact fingerprint as an additive pre-tail closure; no
  presentation-schema bump is required.
- Reduce the uncertified P9666 homogeneous-orbit remainder from 64 to 63.
- Orbit 24 is not covered by this certificate.
