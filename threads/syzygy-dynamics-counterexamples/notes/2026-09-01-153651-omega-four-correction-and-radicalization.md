# The Omega-four correction block and the return-radicalization obstruction

Date: 2026-09-01T15:36:51+09:00
Agent: codex
Type: construction obstruction and computational checkpoint

## Outcome

No Extension-Conjecture counterexample was found in this stratum. The main
advance is an exact description of the marked correction block in the first
Xi funnel. The derivative-zero `GF(2)` specialization has only two marked
minimal generators in `Omega^4`, and in the degree-three cover

```text
P_1 direct-sum P_2 direct-sum P_2 direct-sum P_2
```

they are represented by

```text
(a,0,0,0),       (0,c*a,0,0).                       (1)
```

This corrects the degree indexing in the preceding checkpoint. The tested
funnel has a marked projective in degrees zero through three; its desired
handoff condition is that the kernel of the degree-three cover have no marked
top, equivalently that `Omega^4` be generated away from vertex one. It is not
the assertion that `ker(d_2)` is already away-supported.

The same computation over `Q` finds four marked generators. Besides
`(a,0,0,0)`, the other three are combinations of `x_i*c*a` in the vertex-two
summands. Their exact normalized coordinates are recorded by the updated
[`xi-funnel-near-miss` verifier](../../../experiments/syzygy-dynamics-counterexamples/verify_xi_funnel_near_miss.py).

## Characteristic-two differential block

Put `w=x0+x1+x2`. In the `GF(2)` corner, the defining relations give
`w^2=0`; the bridge equations therefore reduce to `a*b=0`, `b*w=0`, and
`c*b=0`. QPA chooses the following minimal columns after the first cover:

```text
Omega^2:  (a,c), (b,0), (0,w),

Omega^3:  (0,c*a,0), (b,0,0), (0,w,0), (0,0,w).
```

The first column of `Omega^3` is marked. Its multiplication by `a` vanishes
because `c*a^2=c*b*c=0`. The second marked generator in (1) comes from the
complementary factorization of the same nilpotent overlap. Thus
inseparability removes two rational correction directions but leaves a
two-sided bridge overlap, rather than making the Xi annihilator orbit start.

## Full-radical reverse transport

The proposed reverse relation `c*a+u*c` was tested for every element `u` in
the five-dimensional radical of the `GF(2)` Xi corner. Across all 32 cases,
the minimum degree-four marked multiplicity is one. Eight cases have marked
profile constantly one through degree seven; the remaining cases either keep
the two-generator correction or begin marked growth. Exact profile counts
and scope are
[`verified-computationally`](../../../results/syzygy-dynamics-counterexamples/bridge-correction-strata.md).

This closes the entire radical choice for a single reverse-transport equation
over this corner and field. It does not close matrix transports, additional
bridge columns, other fields, or other corner algebras.

## Why radicalizing the return moves it earlier

The degree-three escape packet has minimal columns

```text
d_2: (x,b), (a,y),
d_3: (a,y),
```

and its degree-four return is generated inside `P_2` by `y*b*x`. A natural
attempt introduces `c:2->3` and `d:3->1`, kills `a*c` and `y*c`, and rewrites
the old return as `y*b*x=c*d`. This does put `c` in the annihilator of the
away column `(a,y)`, but it simultaneously creates the marked relation among
the preceding columns

```text
(x^2,b*x,d).                                        (2)
```

Indeed, applying the degree-two differential to (2) reduces its first entry
by `(x^2+a*b)*x` and its second by `b*a=0` and
`y*b*x+c*d=0`. Hence the old degree-four class has not been buried: its
factorization is itself a new degree-three marked kernel generator.

A 28-case coefficient census replaced `y*b*x+c*d` by every nonzero
`GF(2)` combination of `y*b*x`, `b*x`, and `y*b`, and varied both the
`z*d` transport and `d*a`. Every case retained a marked projective in every
checked degree through eight. This bounded result is recorded in the same
verification record.

## Next construction stratum

Single-column reverse transport has reached diminishing value. The next
credible route is resolution-driven matrix design: prescribe at least two
away kernel columns whose radical span contains the would-be marked correction
as a whole vector. Factoring only its final scalar path is insufficient,
because (2) shows that the factorization lifts one step earlier. The design
equations must therefore be imposed simultaneously on the degree-two and
degree-three matrices before a bound-quiver presentation is generated.

## Canonical implications

- The Extension Conjecture remains open and remains the sole allocated target.
- For the first Xi funnel, the exact obstruction is the marked top of
  `ker(P_3 -> Omega^3)`, not an away-support condition on `ker(d_2)`.
- The full `GF(2)` radical family `c*a+u*c` contains no handoff in the checked
  single-transport architecture.
- Rewriting a final marked socle as an auxiliary radical multiple can create a
  marked relation one degree earlier. Future splices must factor the entire
  correction vector, not only its last path component.
