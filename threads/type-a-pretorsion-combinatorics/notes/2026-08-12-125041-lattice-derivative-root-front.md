# Lattice-derivative cancellation and the event-root front

Date: 2026-08-12T12:50:41+09:00
Agent: codex
Type: proof and asymptotic route
Strand: EAP-ROOT

## Summary

Claim 28's confluent dual-Hahn formula has a hidden exact derivative form.
For integers `n>=0` and `s>=1`, put

```text
Lambda_s={delta in Z: |delta|<=s-1, delta congruent s-1 mod 2},

C_s(delta)
 =Gamma(s)/[
    Gamma((s+1-delta)/2) Gamma((s+1+delta)/2)],

X_s(delta)=((s+1)^2-delta^2)/4,
W_(n,s)(delta)=C_s(delta)X_s(delta)^(n+1),
g_(n,s)(delta)=delta W_(n,s)(delta).
```

Then the exact negative-fugacity value is

```text
F_n(-s)=sum_(delta in Lambda_s) g'_(n,s)(delta).       (1)
```

Thus an alternating sum of event numbers is a parity-lattice sum of the
ordinary derivative of one explicit odd bell-shaped function.  This makes
the unexpectedly small signed values a quadrature-cancellation phenomenon.

The cancellation persists at the first bulk scale.  If `s/n->alpha>0`, put

```text
sigma_alpha^2=alpha^2/(alpha+2).
```

Uniformly for `u` in compact real sets,

```text
W_(n,s)(sqrt(n)u)/W_(n,s)(0)
 ->exp(-u^2/(2sigma_alpha^2)),                         (2)

g'_(n,s)(sqrt(n)u)/W_(n,s)(0)
 ->(1-u^2/sigma_alpha^2)
   exp(-u^2/(2sigma_alpha^2)).                         (3)
```

The integral of the right side of (3) is exactly zero.  Hence the central
Gaussian saddle gives no leading continuum contribution to (1); lattice
Fourier modes are the natural surviving mechanism.  Establishing their
uniform dominance is the open step stated below.

The fundamental Fourier phase has a sharp double-saddle value

```text
alpha_*=0.4344672564224433148... .                     (4)
```

More intrinsically, let `theta_*` be the unique solution in `(0,pi/2)` of

```text
cot(theta_*)+theta_*=3pi/2;
```

then

```text
alpha_*=2sin(theta_*).                                 (5)
```

Equations (1)--(5) are `proved/agent`.  What is not yet proved is the
global saddle-dominance statement needed to turn (4) into a root theorem.
The precise conjecture suggested by the analysis is that the first failure
of the alternating integer signs occurs at `s/n->alpha_*`.  If true, the
rightmost proportion `alpha_*` of the roots forms a macroscopic
unit-lattice phase, while the remaining roots lie beyond a sharp
crystallization front.  This conjectural consequence is recorded as `open`,
not as part of the theorem.

The interpretation through pretorsion events remains conditional on Claim 1.

## 1. Reindexing the confluent formula

For a positive member of `Lambda_s`, set

```text
j=(s+1-delta)/2,
C=C_s(delta)=binom(s-1,j-1),
X=X_s(delta)=j(s+1-j).
```

Claim 28 writes the paired contribution as

```text
-C delta [n delta+X L]X^n,                            (6)
```

where

```text
L=H_(s-j)-H_(j-1)+1/j-1/(s-j+1)-2/delta.             (7)
```

The reciprocal terms simplify exactly:

```text
1/j-1/(s-j+1)=delta/X.                                (8)
```

Regard `C_s(delta)` as the displayed gamma quotient.  Logarithmic
differentiation gives

```text
d/d(delta) log C_s(delta)
 =-[H_(s-j)-H_(j-1)]/2,

d/d(delta) log X_s(delta)=-delta/(2X).                (9)
```

Consequently, for `W=CX^(n+1)`,

```text
2(delta W)'
 =C X^n[2X-delta X(H_(s-j)-H_(j-1))-(n+1)delta^2]
 =-C delta[n delta+XL]X^n.                            (10)
```

This is exactly (6).  The function `W` is even, so `(delta W)'` is even.
For odd `s`, `Lambda_s` contains zero and

```text
(delta W)' at delta=0
 =W(0)
 =binom(s-1,(s-1)/2)((s+1)/2)^(2n+2),                (11)
```

which is precisely Claim 28's unpaired central term.  Summing (10) over
positive and negative `delta`, with (11) when present, proves (1).

## 2. The cancelling Gaussian core

Let `A=(s+1)/2`.  From the gamma quotient,

```text
log[C_s(delta)/C_s(0)]
 =-delta^2/(2s)+O(delta^2/s^2+delta^4/s^3)            (12)
```

uniformly for `delta=O(sqrt(n))` when `s/n` stays in a compact subset of
the positive real axis.  Also,

```text
(n+1)log[X_s(delta)/X_s(0)]
 =-(n+1)delta^2/(s+1)^2+O(n delta^4/s^4).             (13)
```

Take `s/n->alpha` and `delta=sqrt(n)u`.  Equations (12)--(13) give

```text
log[W(delta)/W(0)]
 ->-u^2[1/(2alpha)+1/alpha^2]
 =-u^2/(2sigma_alpha^2),                              (14)
```

which proves (2).  Differentiating the same uniform expansions gives (3).
Finally,

```text
integral_R (1-u^2/sigma^2)exp(-u^2/(2sigma^2))du=0,   (15)
```

because the integrand is the derivative of
`u exp(-u^2/(2sigma^2))`.  This is the continuum shadow of the exact
derivative in (1).

## 3. The fundamental Fourier saddle

The lattice in (1) has spacing two, so its first nonconstant Fourier
frequency is `pi`.  On the macroscopic scale `delta=nu`, `s=alpha n`, the
exponential part of

```text
W_(n,s)(delta)exp(-i pi delta)
```

is, up to constants independent of `u`,

```text
Phi_alpha(u)
 =alpha H((alpha-u)/(2alpha))
  +log((alpha^2-u^2)/4)-i pi u,                       (16)
```

where `H(p)=-p log p-(1-p)log(1-p)`.  Its saddle equation is

```text
-1/2 log((alpha+u)/(alpha-u))
-2u/(alpha^2-u^2)-i pi=0.                            (17)
```

On the negative imaginary axis, write `u=-i alpha r`, `r>0`.  Equation
(17) becomes

```text
arctan(r)+2r/[alpha(1+r^2)]=pi.                       (18)
```

The two imaginary saddles coalesce when the left side of (18) has a
stationary point at height `pi`.  Differentiation gives

```text
r^2=(alpha+2)/(2-alpha).                              (19)
```

Write `alpha=2sin(theta)`.  Then

```text
r=tan(pi/4+theta/2),
arctan(r)+2r/[alpha(1+r^2)]
 =pi/4+theta/2+cot(theta)/2.                          (20)
```

Equating (20) to `pi` gives (5).  The function
`cot(theta)+theta` is strictly decreasing from infinity to `pi/2`, so the
solution is unique.  This proves the critical-phase calculation (4)--(5).

## 4. What remains open

To turn the phase calculation into a theorem about the roots, one must
justify a uniform Poisson or residue representation for the compactly
truncated derivative sum (1), then prove:

1. the boundary terms are negligible on every compact `alpha`-interval;
2. below `alpha_*`, the accessible smaller imaginary saddle of the
   `k=+/-1` modes dominates with sign `(-1)^(s+1)`;
3. all modes `|k|>=2` are exponentially smaller;
4. at and above `alpha_*`, the off-axis saddle pair gives the predicted
   oscillatory Stokes regime.

The endpoint values of `W` are superexponentially smaller than its central
value when `s` is proportional to `n`, so item 1 is plausible but still
needs a uniform contour implementation.  Items 2--4 are the load-bearing
gap; equations (16)--(20) identify the exact discriminating calculation.

A scoped search of the local catalog and public primary literature found
work on other Gandhi-polynomial specializations and on zeros of classical
polynomials with varying negative parameters, but no matching derivative
identity or event-fugacity root front.  This is a scoped literature boundary,
not an exhaustive novelty claim.

## Canonical implications

- Add the exact lattice-derivative identity (1).
- Add the cancelling Gaussian core (2)--(3).
- Record the explicit double-saddle constant (4)--(5) as the sharp candidate
  for the macroscopic root front, while retaining the dominance theorem as
  open.
