# P9666 orbits 5 and 6 have exact second-syzygy recurrences

Date: 2026-07-30T10:04:12+09:00

Agent: codex, with independent mathematical and implementation audits by
internal agents

Status: proved/agent (unit-pivot rank budget); verified-computationally
(the two exact `GF(2)` families)

## Exact scope

Work over `GF(2)`, with left-to-right path multiplication and right modules.
Consider profile

```text
D36-S042-(2,4)-P9666
Cartan matrix       ((8,9),(9,10))
radical layers      (2,4);(3,4);(3,2);(2,2);(2,2);(2,2);(2,1);(0,1).
```

The two homogeneous families are the exact census fingerprints
`P9666_ORBIT5_HOMOGENEOUS_SIGNATURE` and
`P9666_ORBIT6_HOMOGENEOUS_SIGNATURE`. Each has 49 same-parity tail
coordinates and minimal-relation counts

```text
(0,0),(5,4),(0,3),(0,0),(0,0),(0,0),(0,1),(1,0),(0,0).
```

Every one of the `2^49` raw tails in either orbit is outside the profile or
defines an algebra of infinite global dimension.

## Unit-pivot rank budget

In Claim 57's coordinate-module setup, suppose simultaneous unit reductions
of the three ordinary recurrence blocks have the form

```text
C ~ I_c direct_sum S_C,
D ~ I_d direct_sum S_D,
T ~ I_t direct_sum S_T.
```

Since the unit and residual blocks occupy disjoint rows and columns, Claim
57 gives the exact identity

```text
mult(M_ell,Omega^2(M_ell))
 = (t-c-d)+rank(S_T)-rank(S_C)-rank(S_D).
```

Consequently, if throughout a family

```text
rank(S_C)<=p,  rank(S_D)<=q,  rank(S_T)>=r,
```

then the multiplicity is at least `(t-c-d)+r-p-q`. This is a useful
hostile-pivot budget: strict positivity closes the entire family without
Krull--Schmidt decomposition or fiberwise QPA. It is an exact corollary of
Claim 57, not a semicontinuity argument.

## Exact flat charts

For both orbits, linear flatness through degree six leaves a 26-parameter
family. The first nonlinear condition occurs in degree seven.

For orbit 5, the degree-seven active/inactive dimensions are 16 and 13.
Exactly 256 active states have the target residual rank ten. Their exact
Boolean graph, followed by the degree-eight and degree-nine conditions,
gives a `2^23`-point flat locus.

For orbit 6, the degree-seven active/inactive dimensions are 17 and 12.
Exactly 256 active states have the target residual rank ten. The later
conditions impose

```text
z0=0,  z2=0,  z1=z12*z13,
```

and give a `2^21`-point flat locus.

For each orbit, one complete symbolic quotient audit through degree nine
checks `169,058` relation multiples, selects `37,412` pivot rows, and
reduces all `131,646` dependent rows to zero, including `10,163`
nonconstant residuals. The quotient dimension is 36 with the required
radical layers.

## Actual presentation and recurrence

Let

```text
M=M_x1,   dim M=(1,1),
x0=0, x1=1, y0=y1=y2=y3=0.
```

Claim 60 derives the same quadratic complement `x1*y0` on both families.
Hence the common actual minimal presentation is

```text
F:e0A direct_sum e1A -> e0A,
F(b0,b1)=x1*y0*b0+x0*b1.
```

The maintained verifier checks that its image has dimension vector `(7,8)`,
its kernel has dimension vector `(10,11)`, and the kernel lies in the
radical of the source. Thus `ker(F)=Omega^2(M)` fiberwise.

The three ordinary coordinate blocks reduce to

```text
orbit 5: C ~ I7, D ~ I8 direct_sum [z11],     T ~ I17;
orbit 6: C ~ I8, D ~ I8 direct_sum [z3+z10], T ~ I18.
```

The exact multiplicity of `M_x1` in `Omega^2(M_x1)` is therefore two on
one half of either flat family and one on the other half. It is positive
everywhere. Hence `M_x1` has infinite projective dimension for every flat
completion in both orbits.

## Verification

The maintained verifier reconstructs the literal signatures, all flatness
conditions through degree nine, the complete symbolic quotient, Claim 60's
actual presentation, the polynomial kernel and arrow actions, and the three
recurrence blocks. Its two complete recorded runs took `139.37` and
`141.29` seconds.

Five fibers selected across the residual-rank strata were checked with
`qpa-rust 0.1.0` through the Python `qpa` API. QPA agrees on quotient
dimension, both syzygy dimension vectors, endomorphism dimension, Hom
dimensions, and composition-pairing rank.

The program, commands, conventions, exact output manifest, and verification
boundary are recorded in
[`p9666-orbits5-6-symbolic-recurrence.md`](../../../results/cartan-determinant-counterexample/p9666-orbits5-6-symbolic-recurrence.md).

## Canonical implications

- Strengthen Claim 56 from nine to eleven exact P9666 homogeneous orbits.
- Strengthen Claim 58 with the exact residual unit-pivot rank budget.
- Register both exact fingerprints as additive pre-tail closures; no
  presentation-schema bump is required.
- Reduce the uncertified P9666 homogeneous-orbit remainder from 66 to 64.
