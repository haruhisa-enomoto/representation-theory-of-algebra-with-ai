# P9666 orbit 69 is recurrence-closed

Date: 2026-07-30T05:22:25+09:00

Agent: codex, with independent audit by `orbit69_certificate_audit`

Status: verified-computationally

## Exact scope

Work over `GF(2)`, with left-to-right path multiplication and right
modules. Consider the profile

```text
D36-S042-(2,4)-P9666
Cartan ((8,9),(9,10))
layers ((2,4),(3,4),(3,2),(2,2),(2,2),(2,2),(2,1),(0,1))
```

and the homogeneous census orbit whose exact runner fingerprint is
`P9666_ORBIT69_HOMOGENEOUS_SIGNATURE`. It has 40 filtered-tail
coordinates and exact minimal-relation counts

```text
(0,0),(5,4),(0,0),(0,0),(0,0),(0,0),(0,1),(1,0),(0,0).
```

Every one of its `2^40` raw tails is either outside the dimension-36
profile or defines an algebra of infinite global dimension.

## Exact flat locus and action cover

The homogeneous stabilizer has order two and raw homogeneous weight
`60,480`. At degree seven the flatness calculation has 17 active and nine
inactive parameters. Its active-rank distribution is

```text
rank 10:    256
rank 11:  6,656
rank 12: 38,656
rank 13: 85,504.
```

The 256 flat active states form an eight-variable quadratic graph. Degrees
eight and nine impose no further conditions, so precisely

```text
2^17 * 2^4 = 2^21
```

tails are flat.

The 27 lower filtered-action generators have two components, each of size
`2^16`, represented by tails `0` and `135184`. The eight degree-seven
lifts have top translation rank three, leaving one residual top class.
Consequently the four tails

```text
0, 2^37, 135184, 135184 xor 2^37
```

form an exact over-transversal. Each cell has set-theoretic weight `2^19`,
so the four cells cover all `2^21` flat tails. This does not assert that
the four representatives are four distinct full filtered-action orbits.

## Syzygy recurrence

All 35 filtered-action generators preserve each of the three binary
coordinate modules

```text
M_x0, M_x1, M_(x0+x1),
dim M=(1,1), y0=y1=y2=y3=0.
```

QPA tested every module at every over-transversal representative. For
`M_x0` and `M_x1`, uniformly,

```text
dim Omega(M)=(7,8), dim Omega^2(M)=(10,11),
Hom dimensions=(2,2), coordinate ranks=(8,9,18),
composition-pairing rank=1.
```

For `M_(x0+x1)`, uniformly,

```text
dim Omega(M)=(7,8), dim Omega^2(M)=(2,2),
Hom dimensions=(1,1), coordinate ranks=(1,1,3),
composition-pairing rank=1.
```

The coordinate rank formula, the explicit composition pairing, and QPA's
direct-summand test agree in all twelve tests. Hence every one of these
modules splits from its second syzygy on every representative. Transport
by the module-preserving action proves recurrence on the full flat family;
Claim 44 then gives infinite projective, and therefore global, dimension.

## Verification

The maintained verifier is

```text
experiments/cartan-determinant-counterexample/
  p9666-orbit69-recurrence/verify.py
```

It reconstructs the canonical runner signature, minimal relations,
flatness chart, action cover, module preservation, and QPA recurrence
tests. The first exact run and an independent full replay both completed;
the independent replay included a 389.6-second action phase, fresh QPA
tests, the final audit, and 64 focused library tests. The promoted verifier
then accepted the preserved phase outputs in reuse mode. Exact commands,
software, conventions, outputs, and audit boundaries are recorded in
[`p9666-orbit69-syzygy-recurrence.md`](../../../results/cartan-determinant-counterexample/p9666-orbit69-syzygy-recurrence.md).

## Canonical implications

- Strengthen Claim 56 by adding this exact homogeneous orbit.
- Register the orbit-69 closure as an additive schema-`v19` shortcut;
  previously complete presentation covers remain reusable.
- Retain the three-module result in the certificate, although any one of
  the three recurrences suffices for the runner closure.
