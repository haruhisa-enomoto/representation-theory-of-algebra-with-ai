# P9666 orbit 2 has a symbolic second-syzygy recurrence

Date: 2026-07-30T06:24:22+09:00

Agent: codex, with independent audits by `orbit2_certificate_audit` and
`orbit2_residual_rank`

Status: verified-computationally

## Exact scope

Work over `GF(2)`, with left-to-right path multiplication and right modules.
Consider the profile

```text
D36-S042-(2,4)-P9666
Cartan ((8,9),(9,10))
layers ((2,4),(3,4),(3,2),(2,2),(2,2),(2,2),(2,1),(0,1))
```

and the unique homogeneous census orbit whose exact runner fingerprint is
`P9666_ORBIT2_HOMOGENEOUS_SIGNATURE`. Its minimal-relation counts are

```text
(0,0),(5,4),(0,4),(0,0),(0,0),(0,0),(0,1),(1,0),(0,0),
```

and it has 52 same-parity filtered-tail coordinates. Every one of its
`2^52` raw tails is either outside the dimension-36 profile or defines an
algebra of infinite global dimension.

The homogeneous stabilizer has order four, raw homogeneous weight `30,240`,
and generators

```text
((1,2),(1,2,4,9)),   ((1,2),(1,2,6,8)).
```

All four stabilizer elements preserve the coordinate module used below. An
independent exhaustive audit caught and corrected the former synthetic
order-one metadata in the isolated first-orbit test fixture; that earlier
first-orbit recurrence certificate did not depend on those metadata values.

## Exact flat locus

The linear degree-four through degree-six charts have successive parameter
dimensions `18,16,26`. At degree seven there are 17 active and 13 inactive
coordinates. The active residual-rank distribution is

```text
rank 10:     256
rank 11:   5,632
rank 12:  39,168
rank 13:  86,016.
```

The 256 flat active states form an eight-variable quadratic graph, so degree
seven has exactly `2^21` flat prefixes. After adding the four degree-eight
coordinates, exact flatness is equivalent to

```text
inactive_0=0,   inactive_2=0,
inactive_3=u0*u1.
```

It leaves `2^22` full tails. Degree nine imposes no further condition.
Thus the exact progression is

```text
degree-7 prefixes     2^21
degree-8 flat tails   2^22
degree-9 flat tails   2^22.
```

## Symbolic family proof

Let

```text
M=M_x1,   dim M=(1,1),
x0=0, x1=1, y0=y1=y2=y3=0.
```

Write the complete flat chart as Boolean functions in independent variables
`z0,...,z21`. Over

```text
R=GF(2)[z0,...,z21]/(zi^2-zi),
```

the maintained verifier checks all `172,987` relation multiples through
degree nine. Filtration-triangular elimination selects `37,412` pivot rows;
among the `135,575` dependent rows, all `10,400` nontrivial tail residuals
reduce identically to zero. The resulting quotient is free of rank 36, with
radical-layer dimensions

```text
2; 6,7,5,4,4,4,3,1,0.
```

The first syzygy has the fiberwise minimal presentation

```text
F:e0A direct_sum e1A -> e0A,
F(b0,b1)=x1*y0*b0+x0*b1.
```

Its two vertex matrices have constant ranks `(7,8)`. Unit-pivot solution of
their symbolic kernels gives

```text
N=ker F=Omega_A^2(M),   dim N=(10,11),
```

and every arrow preserves the displayed polynomial kernel bases.

For Claim 57's coordinate matrices, polynomial row and column operations
with literal unit pivots give

```text
C ~ I_8,
T ~ I_18,
D ~ I_8 direct_sum column(z1+z7,z8).
```

The parallel ambient reductions are

```text
C_hat ~ I_15,
T_hat ~ I_64,
D_hat ~ I_47 direct_sum column(z1+z7,z8).
```

Consequently the ordinary ranks and composition-pairing multiplicities are

```text
rank(C),rank(D),rank(T)   pairing rank   number of tails
(8,8,18)                       2              2^20
(8,9,18)                       1            3 * 2^20.
```

The pairing rank is positive on every flat tail. Claim 57 therefore proves

```text
M_x1 | Omega_A^2(M_x1)
```

throughout the complete `2^22`-point flat family. Claim 44 then gives
infinite projective and global dimension.

## Independent checks

A targeted source-faithful QPA audit tested 42 deterministic flat-chart
points, reached both rank strata, and matched the symbolic `C,D,T` ranks
exactly.

Independently, the filtered-action calculation gives an exact
4,096-point over-transversal:

```text
256 active states * 2^2 lower classes * 2^2 top classes.
```

Each representative covers `2^10` flat tails. This is an over-transversal,
not a claim that there are 4,096 minimal full-action orbits. A maintained
QPA replay on all 4,096 representatives found

```text
3,072: Hom dimensions (2,2), pairing rank 1;
1,024: Hom dimensions (2,3), pairing rank 2;
    0: zero pairing or failed direct-summand test.
```

All quotients had dimension 36 and `dim End(M)=1`. The action/QPA route is
therefore independent exhaustive evidence for the stronger symbolic family
proof.

The adjacent first P9666 orbit has the same lower homogeneous presentation
but the opposite terminal arm. Its flat count is `2^24`, not `2^22`; this
orbit-2 calculation was derived from its own exact chart rather than
transported across the terminal switch.

## Verification

The maintained verifier is

```text
experiments/cartan-determinant-counterexample/
  p9666-orbit2-recurrence/verify.py
```

It reconstructs the canonical signature, stabilizer, exact flat chart,
symbolic quotient and second syzygy, coordinate-rank identity, action cover,
targeted QPA audit, and exhaustive over-transversal replay. Commands,
software, conventions, phase artifacts, and verification boundaries are in
[`p9666-orbit2-symbolic-recurrence.md`](../../../results/cartan-determinant-counterexample/p9666-orbit2-symbolic-recurrence.md).

## Canonical implications

- Strengthen Claim 56 from five to six exact P9666 homogeneous orbits.
- Strengthen Claim 58 with this exact residual-column identity.
- Register the orbit-2 shortcut as an additive schema-`v19` symbolic-rank
  certificate; previously complete covers remain reusable.
- In future uncatalogued families, try symbolic residual-rank reduction after
  the exact flat chart and before filtered-action enumeration or QPA. A miss
  falls through to the existing exact stages.
