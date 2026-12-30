# P9666 orbits 13 and 14 have exact second-syzygy recurrences

Date: 2026-07-30T08:22:10+09:00

Agent: codex, with independent implementation and mathematical audits by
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

The two homogeneous families are the exact census fingerprints
`P9666_ORBIT13_HOMOGENEOUS_SIGNATURE` and
`P9666_ORBIT14_HOMOGENEOUS_SIGNATURE`. Each has 49 same-parity tail
coordinates, homogeneous raw weight `15,120`, stabilizer order eight, and
minimal-relation counts

```text
(0,0),(5,4),(0,3),(0,0),(0,0),(0,0),(0,1),(1,0),(0,0).
```

Every one of the `2^49` raw tails in either family is outside the profile or
defines an algebra of infinite global dimension.

## Exact flat charts

The maintained program reconstructs flatness through degree nine from each
literal homogeneous signature. At degree seven, orbit 13 has 17 active and
12 inactive parameters, while orbit 14 has 16 active and 13 inactive
parameters. In both cases exactly 256 active states have the required rank.

For orbit 13 the subsequent exact chart initially has 24 parameters and
flatness forces original parameters `1,2,8` to vanish. For orbit 14 it has 25
parameters and flatness forces original parameter `0` to vanish. Degrees
eight and nine independently reproduce these coordinate loci. Thus

```text
                         raw tails       flat tails
orbit 13                    2^49             2^21
orbit 14                    2^49             2^24.
```

## Actual-presentation calculation

Let

```text
M=M_x1,   dim M=(1,1),
x0=0, x1=1, y0=y1=y2=y3=0.
```

On each complete Boolean flat chart, filtration-triangular quotient
construction checks `169,058` relation multiples through degree nine,
selects `37,412` pivot rows, and reduces all `131,646` dependent rows to
zero, including `10,223` nonconstant residuals. The quotient has dimension
36 with the required radical layers.

The displayed map

```text
F:e0A direct_sum e1A -> e0A,
F(b0,b1)=x1*y0*b0+x0*b1
```

has source dimension vector `(17,19)`, image dimension vector `(7,8)`, and
kernel dimension vector `(10,11)`. Its generator images annihilate `M`, and
its kernel is contained in the radical of the source. Hence it is the actual
minimal projective presentation of `Omega(M)` on every fiber, and

```text
ker F = Omega^2(M).
```

Exact Boolean unit-pivot reduction of Claim 57's ordinary coordinate blocks
gives, on orbit 13,

```text
C ~ I6 direct_sum [z4*z9+z17],   D ~ I7,   T ~ I16.
```

The resulting multiplicity of `M` in `Omega^2(M)` is two on `2^20` tails
and three on `2^20` tails. On orbit 14 the reductions are

```text
C ~ I7 direct_sum [z1+z8+z12*z17+z14*z18],
D ~ I7 direct_sum column(z2+z9,z10,z11),
T ~ I17.
```

The multiplicity distribution is

```text
multiplicity 1       7 * 2^20 tails
multiplicity 2           2^23 tails
multiplicity 3           2^20 tails.
```

The verifier derives these distributions by enumerating only the variables
appearing in the residual blocks and scaling over the remaining free
variables. In particular,

```text
M_x1 divides Omega^2(M_x1)
```

on every flat tail of both families. Claim 57 gives infinite projective
dimension, and Claim 44 gives infinite global dimension.

The differing flat dimensions and rank distributions show that this is not a
transport from one orbit to the other; both actual families were calculated.

## Independent checks and verification

The source-faithful QPA engine checks the homogeneous member of each family.
It confirms quotient dimension 36, `dim End(M)=1`,
`dim Omega(M)=(7,8)`, `dim Omega^2(M)=(10,11)`, and composition-pairing rank
three. The Hom dimensions are `(4,4)` on orbit 13 and `(3,4)` on orbit 14.

The maintained verifier is

```text
experiments/cartan-determinant-counterexample/
  p9666-orbit13-14-recurrence/verify.py
```

The full symbolic generation took `204.89` seconds for orbit 13 and `187.38`
seconds for orbit 14. A fresh `--reuse` audit, including both QPA oracles,
passed. Commands, software, conventions, outputs, and the verification
boundary are recorded in
[`p9666-orbits13-14-symbolic-recurrence.md`](../../../results/cartan-determinant-counterexample/p9666-orbits13-14-symbolic-recurrence.md).

## Canonical implications

- Strengthen Claim 56 from six to eight exact P9666 homogeneous orbits.
- Register both exact fingerprints as additive pre-tail closures under
  presentation schema `v19`; no schema bump is required.
- Reduce the uncatalogued P9666 homogeneous-orbit remainder from 69 to 67.
