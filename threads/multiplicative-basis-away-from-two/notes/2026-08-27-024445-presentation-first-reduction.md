# Presentation-first reduction to one scalar cocycle

Date: 2026-08-27T02:44:45+09:00
Agent: codex
Status: proved/agent

## Result

Let `A` be a basic representation-finite algebra over an algebraically closed
field, let `P=ray(A)`, and let `Q` be the ordinary quiver.  Choose an actual
representative in `A` of every arrow of `Q`; this gives a surjective path
evaluation

```text
ε:kQ→A.                                                   (0.1)
```

Suppose the representatives have the following two properties.

1. **Zero detection.**  For every quiver path `p`,

   ```text
   ε(p)=0    ⇔    the composite ray p̄ is zero in P.       (0.2)
   ```

2. **Contour proportionality.**  If two parallel paths have the same
   nonzero composite ray, their values are proportional:

   ```text
   p̄=q̄≠0    ⇒    ε(p)∈k×ε(q).                            (0.3)
   ```

Then `A` has a radical-compatible basis `{b_s}` indexed by the nonzero rays
of `P` for which

```text
b_s b_t = c(s,t)b_(st)      if st≠0,
b_s b_t = 0                 if st=0,                      (0.4)
```

where `c` is a normalized multiplicative `2`-cocycle with values in `k×`.
Consequently, if

```text
H²(P,k×)=0,                                                   (0.5)
```

then rescaling the `b_s` gives a normed multiplicative basis and an
isomorphism

```text
kP≅A.                                                       (0.6)
```

Thus the away-from-two theorem splits into two independent proof obligations:

```text
local arrow normalization:  (0.2) and (0.3),
global scalar normalization: H²(P,k×)=0.                   (0.7)
```

The first stage uses actual presentations and is therefore unaffected by the
moving-presentation-ideal gap of Claim 10.

## 1. One path for each ray

For every nonzero ray `s` choose a path `p_s` whose composite ray is `s`, and
put

```text
b_s=ε(p_s).                                               (1.1)
```

By `(0.2)`, `b_s` is nonzero.  It represents the successive top labelled by
`s` in the endpoint-uniserial Hom chain.  Claim 9 therefore shows that one
such representative for every ray, together with the primitive identities,
is a basis of `A`, compatible with every radical power.

For composable rays `s,t`, evaluate the concatenated path `p_s p_t`.

- If `st=0`, zero detection gives `b_s b_t=0`.
- If `st≠0`, the paths `p_s p_t` and `p_(st)` have the same nonzero ray.
  Contour proportionality gives a unique `c(s,t)∈k×` with
  `b_s b_t=c(s,t)b_(st)`.

This proves `(0.4)`.

## 2. Associativity is exactly the cocycle equation

For a nonzero triple product `stu`, associativity gives

```text
c(s,t)c(st,u)=c(t,u)c(s,tu).                              (2.1)
```

Taking the identity representatives to be the primitive identities makes
`c` normalized.  Equation `(2.1)` is precisely the multiplicative
`2`-cocycle equation on the nonzero composable simplices of `P`.

If `(0.5)` holds, there are scalars `d_s∈k×`, with `d_(1_x)=1`, such that

```text
c(s,t)=d_(st)/(d_s d_t).                                 (2.2)
```

Set `b'_s=d_s b_s`.  Then `(0.4)` and `(2.2)` give

```text
b'_s b'_t=b'_(st)
```

for every nonzero product, while zero products remain zero.  The identities
and the `b'_s` form the required normed multiplicative basis.  Sending the
standard ray basis of `kP` to this basis proves `(0.6)`.

## Why this route is legal

Changing an arrow representative changes the kernel of `(0.1)`, but the
argument never freezes that kernel.  It reevaluates paths in `A` after every
change.  The invalid fixed-relation Fox columns of the Claim 10 audit are
therefore not used.

The automorphism gauge of Claims 16--19 remains an exact alternative
formulation for minimal socle induction.  It is not needed as a load-bearing
input for the presentation-first route `(0.7)`.

## Canonical implications

- Local semi-normalization and global scalar normalization may be proved
  separately.
- The local campaign may work directly with contours, singular paths, and
  actual arrow changes without a fixed relation ideal.
- After local normalization, the only remaining datum is the ordinary scalar
  class in `H²(P,k×)`.
