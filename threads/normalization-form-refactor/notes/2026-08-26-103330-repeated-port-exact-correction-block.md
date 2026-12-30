# A repeated port has the exact fold correction block

Date: 2026-08-26T10:33:30+09:00
Agent: codex
Status: proved/agent

## Result

Let `P=ray(A)` and choose the zero-detecting arrow lift of Claim 3.  At a
repeated-port site supplied by Claim 11, write products from left to right and
choose notation

```text
u=βu′δ,             u and ρ² have the same ray,
δβ=0,               ρ³≠0,               ρ⁴=0.          (1.1)
```

Put

```text
s=δρβ.                                                   (1.2)
```

Then the zero pair `(δ,β)` is critical—some representatives of these two
rays have nonzero product—if and only if `s≠0` in `P`.  After an initial
scalar normalization, its lifted return has the unique form

```text
U=r²+b r³.                                               (1.3)
```

The same-ray changes

```text
r_c=r+c r²,                 β_d=β+d rβ                  (1.4)
```

have the exact current-block action

```text
b ↦ b+d−2c,                 z ↦ z+εd,                   (1.5)
```

where `z` is the scalar seam coordinate, and `ε=0` when `s=0` and `ε=1`
when `s≠0` after choosing `δrβ` as the seam basis.  There are no suppressed
higher terms.  Moreover a simultaneous scalar change of `r` and `β` sends
`b` to `b/a` for any chosen `a∈k×`; hence every nonzero residual value can
be normalized to one.

Thus every repeated-port site realizes exactly the fold block assumed in
Claim 2.  A noncritical block clears in every characteristic.  A critical
block clears when `2≠0`; in characteristic two its zero/nonzero return class
is unchanged by zero-preserving additive gauges.

This is a local statement.  It does not assert that the site has been
completed or isolated, or that these changes fix correction blocks already
processed elsewhere.

## 1. Intrinsic criticality

Claim 11 identifies the base corner with a truncated polynomial algebra in
`r`.  Because the chosen lift detects zero paths, `δβ=0` literally.  Also
`δrⁿβ=0` for every `n≥2`: for `n=2`, replace the ray of `r²` by the cycle
`βu′δ` and expose the zero seam `δβ`; higher powers retain this zero factor.

Suppose first that `s=0`.  Zero detection gives `δrβ=0`.  Representatives of
the rays of `δ` and `β` differ by endpoint units, and their product therefore
has the form

```text
(outer unit) · δ h(r) β · (outer unit),                 (2.1)
```

where `h(r)` is a unit in the base corner.  Every term of `δh(r)β` is zero by
the preceding paragraph.  Hence every representative product is zero and
the pair is not critical.

Conversely, if `s≠0`, then `(1+r)β` represents the same ray as `β`, while

```text
δ(1+r)β=δrβ≠0.                                          (2.2)
```

Thus the pair is critical.  This also shows that criticality is determined
by `P`, independently of the chosen lift.

## 2. Exact matrix calculation

Claim 11 gives (1.3).  From `r⁴=0`,

```text
r_c²=r²+2c r³,                 r_c³=r³.                 (3.1)
```

Changing the first cycle arrow gives

```text
β_d u′δ
  =U+d rU
  =r²+(b+d)r³,                                         (3.2)
```

again exactly, because the possible remainder is a multiple of `r⁴`.  When
the right side of (3.2) is expressed as `r_c²+b′r_c³`, equations (3.1)–(3.2)
give

```text
b′=b+d−2c.                                              (3.3)
```

The seam changes by

```text
δβ_d=δβ+dδrβ=dδrβ.                                     (3.4)
```

If `s=0`, this is zero.  If `s≠0`, its value spans the one-dimensional seam
ray line, and using `δrβ` as basis makes its scalar coordinate increase by
`d`.  This proves (1.5).

Finally take `r_a=ar` and `β_a=a²β`.  The return obtained from the cycle side
is

```text
a²U=r_a²+(b/a)r_a³.                                    (3.5)
```

Both are legal ray rescalings, and the zero seam remains zero.  Choosing
`a=b` sends a nonzero residual coefficient to one.

## 3. Formalization interface

The whole local interface consists of five identities:

```text
δβ=0,        r⁴=0,        U=r²+b r³,
(r+c r²)²=r²+2c r³,       (β+d rβ)u′δ=U+d rU.
```

Criticality is the Boolean test `δrβ=0` or `δrβ≠0`.  No completed quiver
picture is required for the matrix calculation itself.

## Canonical implications

- Claim 11 now supplies the concrete local fold block required by Claim 2.
- The exceptional coefficient two is forced by the repeated square and the
  zero-preserving seam constraint.
- The remaining repeated-port tasks are completion, isolation, and ordering
  of its external effects—not another scalar calculation.
