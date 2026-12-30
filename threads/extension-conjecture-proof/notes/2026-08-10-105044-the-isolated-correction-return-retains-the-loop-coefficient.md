# The isolated correction return retains the loop coefficient

Date: 2026-08-10T10:50:44+09:00
Agent: codex
Type: proof; filtered-ancestry input for the generalized-Pagoda branch

## Statement

Retain Claim 78's one-interval branch over a characteristic-zero field.  Thus

```text
Ext_A^*(S_p,S_p)=k[alpha]/(alpha^(M+1)),
M is odd,
A/AfA=k[x]/(x^2),
```

where `f=1-p` and `x in p rad(A)p` represents `alpha`.  Let

```text
K=ker(p rad(A)->S_p)
```

be the one-loop universal kernel.  Its minimal projective resolution
`Q_bullet->K` has exactly one marked projective:

```text
Q_(M-1)=pA direct-sum F,       F in add(fA),
Q_i in add(fA)                 (i!=M-1).               (1)
```

Claim 78 also identifies `K=pAfA`, the factor-through-complement ideal.

Let `L_x:K->K` be left multiplication by `x`, and choose any comparison
lifting `X_bullet` of `L_x` to `Q_bullet`.  If `w in pAp` is the diagonal
coefficient of the `pA->pA` block of `X_(M-1)`, then

```text
w = x mod pAfAp.                                      (2)
```

In particular, the isolated correction return retains the original loop
with coefficient one at the first radical layer.  It is not an arbitrary
off-diagonal obstruction of the kind left unconstrained by Claim 72.

## Localized trace calculation

For a module whose minimal resolution contains only finitely many copies of
`pA`, define its `p`-localized Hattori--Stallings trace by taking the finite
alternating sum of the diagonal `pA` coefficients in

```text
HH_0(A/AfA).
```

The standard comparison-homotopy argument makes this independent of the
lifting, and the horseshoe construction makes it additive in a compatible
short exact sequence.  This is the localized trace construction of
Igusa--Liu--Paquette, arXiv:1103.5361, source lines 251--387, specialized to
the primitive idempotent `p`.

All modules below have `p`-bounded resolutions.  First use

```text
0 -> p rad(A) -> pA -> S_p -> 0
```

with left multiplication by `x` on the first two terms and zero on `S_p`.
The trace on `pA` is the class of `x`, so additivity gives

```text
tr_p(L_x | p rad(A))=x in HH_0(A/AfA).                (3)
```

Next use

```text
0 -> K -> p rad(A) -> S_p -> 0.
```

Left multiplication by `x` induces zero on the quotient because
`x p rad(A) subset p rad(A)^2 subset K`.  Additivity and (3) give

```text
tr_p(L_x | K)=x.                                      (4)
```

By (1), only degree `M-1` contributes to the trace of a lifting on the
minimal resolution of `K`.  Since `M` is odd, `M-1` is even, and hence

```text
tr_p(L_x | K)=bar(w) in HH_0(A/AfA).                  (5)
```

The quotient `A/AfA=k[x]/(x^2)` is commutative.  Comparing (4) and (5)
gives `bar(w)=x`, which is exactly (2).

## Boundary exposed

Claim 72 showed that a first radical cross-block by itself has no quadratic
propagation identity.  In the one-interval branch the full ancestry supplies
more: the unique marked correction block carries the same loop coefficient
as the original simple resolution.  The remaining operation is now the
homotopy square of this lifted endomorphism.  Since `L_x^2` factors through
the projective `pA`, its square on positive resolution degrees is
null-homotopic; adjacent terms in (1) are all away-supported.  A closing
strictification must retain (2) while absorbing that homotopy through the two
away-supported sides.  Merely forgetting the comparison homotopy returns to
Claim 72 and loses the new information.

## Canonical implications

- The generalized-Pagoda correction return is an isolated marked projective
  with a canonical loop-linear endomorphism block.
- The missing recurrence identity is carried by the null-homotopy of the
  square of that lift, not by the isolated first radical cross-matrix.
