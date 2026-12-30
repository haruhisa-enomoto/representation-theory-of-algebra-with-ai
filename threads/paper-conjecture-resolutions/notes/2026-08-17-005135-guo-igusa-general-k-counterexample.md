# Guo--Igusa's general-`k` comparison is false

Date: 2026-08-17T00:51:35+09:00
Agent: Codex (GPT-5)
Status: proved/agent; verified computationally over `GF(2)`, `GF(3)`, and
`GF(5)`

## Target

Guo--Igusa, *Derived Delooping Levels and Finitistic Dimension*,
arXiv:2311.00661v2, Question 5.1(1), TeX lines 1144--1153, asks whether

```text
k-ddell Lambda <= k-sub-ddell Lambda
```

holds for every Artin algebra and every positive integer `k`.  Claim 10 proves
the ordinary `k=1` inequality, even modulewise.  The construction below
refutes the general-`k` extension at `k=2` over each of `GF(2)`, `GF(3)`, and
`GF(5)`.

Modules are finite-dimensional right modules, and paths multiply from left to
right.  A module is called torsionless when it embeds in a finite direct sum of
copies of the regular module.

## The algebra and its unique simple

Let `k` be one of `GF(2)`, `GF(3)`, and `GF(5)`, and put

```text
A = k<x,y>/(x^2,y^2,yxy).
```

This is a six-dimensional local monomial algebra with basis

```text
1, x, y, xy, yx, xyx.
```

Write `S=A/rad A` for its unique simple right module.  The right socle of `A`
is

```text
soc(A_A) = k yx + k xyx,
```

so `S` is torsionless.

### Exact stable second-syzygy obstruction

The zero-stage condition in `2-dell S` is that `S` be a direct summand of a
second syzygy up to projectives.  This is stronger than merely asking whether
`S` itself occurs as the kernel of a projective cover.

The verifier therefore uses QPA's exact `IsNthSyzygy(S,2)` decision, rather
than a bounded module search.  The QPA manual specifies that this operation
returns true exactly when its input is a direct summand of a second syzygy or
is projective.  The source-faithful Rust port implements the standard
construction through `Omega^2 D Omega^2 D(S)` together with the projective
cover and an exact direct-summand test.  It returns false over `GF(2)`,
`GF(3)`, and `GF(5)`.  Thus, over each of these fields,

```text
2-dell S > 0.                                           (1)
```

## A field-independent zero-valued `2-sub-ddell` certificate

Embed `S` in `A` as the line `k yx` and set `X=A/(yx)`.  Its socle is

```text
soc X = k(y mod yx) + k(xyx mod yx) isomorphic to S^2.
```

Let `I=D(A)`, the unique indecomposable injective right module.  The injective
envelope of `X` is therefore `I^2`.  Splicing the quotient map with the
injective-envelope inclusion gives

```text
0 -> S -> A -> I^2 -> C -> 0.                           (2)
```

It remains to calculate the ordinary delooping level of `I`.  Let `U` be the
two-dimensional module with basis `u_0,u_1` and action

```text
u_0 x = u_1,    u_0 y = 0,    u_1 rad A = 0.
```

The projective cover `A^2 -> rad A`, `(a,b) |-> xa+yb`, gives

```text
Omega^2 S = xA direct-sum yA direct-sum xyA,
yA isomorphic to U isomorphic to xyA.                  (3)
```

For completeness, use the dual basis functionals `f_p` for the displayed
path basis of `A`.  The projective cover

```text
A^2 -> D(A),    (a,b) |-> f_xy a + f_xyx b
```

has kernel

```text
(y,0)A direct-sum (0,y)A direct-sum (xy,-xyx)A,
```

and each summand is isomorphic to `U`.  Consequently

```text
Omega I isomorphic to U^3,
Omega(I^2) isomorphic to U^6
    is a direct summand of Omega^2(S^3).                (4)
```

Thus `dell(I^2)<=1`.  Sequence (2) is now a `2-sub-ddell` certificate with
value `m=0` and length `n=2`: its terms satisfy

```text
2-dell A = 0,
1-dell I^2 <= 1,
0-dell C = 0 <= 2.
```

Therefore

```text
2-sub-ddell S = 0.                                      (5)
```

On the derived side, a value-zero certificate must have length zero, so
`2-ddell S=0` is equivalent to `2-dell S=0`.  Combining (1) and (5) gives

```text
2-sub-ddell S = 0 < 2-ddell S.
```

Because `A` is local, the algebra invariants are the invariants of `S`.
Hence, over each of the three recorded fields,

```text
2-sub-ddell A = 0 < 2-ddell A.
```

Any one of these exact field-specific examples refutes the universal
general-`k` comparison in Guo--Igusa Question 5.1(1).

## Exact computational audit

The linked Python-QPA verifier reconstructs the algebra and checks the
annihilator products, the non-second-syzygy decision for `S`, the injective
envelope of `A/(yx)`, and the decompositions

```text
Omega D(A) = U^3,
Omega^2 S = U^2 direct-sum V,    dim V=3
```

over `GF(2)`, `GF(3)`, and `GF(5)`.  All linear algebra in the verifier is
exact.  The zero-valued `2-sub-ddell` certificate is field-independent; the
stable non-second-syzygy assertion, and hence the counterexample, is assigned
only the three field scopes checked by the exact decision procedure.

## Current-literature audit

The local source catalog was checked first.  The exact current source is
arXiv:2311.00661v2, and the published article is *Advances in Mathematics*
464 (2025), 110152.  Targeted current searches for the invariant names, the
general-`k` comparison, and citations of Guo--Igusa found no later resolution.
The later locally available papers by Guo (arXiv:2506.02307v2) and Chen
(arXiv:2603.12974v1) use related delooping invariants but do not settle this
comparison.  This is a targeted priority check, not an exhaustive
bibliographic claim.

## Canonical implications

- Guo--Igusa's ordinary `k=1` inequality remains true by claim 10.
- The proposed extension to all `k` is false already for `k=2`, over each of
  `GF(2)`, `GF(3)`, and `GF(5)`, for a six-dimensional local monomial algebra.
- This strictly subsumes the previous claim-11 modulewise obstruction: the
  violating module can be chosen to be the unique simple module, so the
  algebra-level suprema also violate the inequality.
