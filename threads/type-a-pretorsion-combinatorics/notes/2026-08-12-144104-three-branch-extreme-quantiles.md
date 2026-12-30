# Three branchwise extreme-root ladders and their universal cusp

Date: 2026-08-12T14:41:04+09:00
Agent: codex
Type: proof and branchwise quantile theorem
Strand: EAP-ROOT

## Summary

Claim 50 proves a factor-three jump in the local density of roots with
`log lambda asymp sqrt(n)`.  The three root families can be located
individually.

Let `z(kappa)` be Claim 49's unique secondary zero in `(0,1/2)` for
`0<kappa<kappa_c`, and define the branch set

```text
X(t)= {z(t^2),1/2,1-z(t^2)},       0<t<t_c,
      {1/2},                       t>t_c,             (1)

t_c=sqrt(kappa_c).
```

Fix a compact set of positive `t`-values avoiding `t_c`.  Uniformly for
integers `m` with `m/sqrt(n)` in that set and every `xi in X(m/sqrt(n))`,
there is a root magnitude `Lambda_(n,m,xi)` of `Q_n` such that

```text
log Lambda_(n,m,xi)
 =n/[m+xi]+log(m+xi)+o(1).                           (2)
```

All roots whose logarithms lie in the corresponding compact square-root
window occur exactly once in these branchwise lists.  Below `t_c`, they form
three interlaced ladders; above it, only the universal half-integer ladder
survives.

The merger has a universal cusp:

```text
z(kappa)
 =1/2-sqrt[3(kappa_c-kappa)]
  +O(kappa_c-kappa)             as kappa up to kappa_c.  (3)
```

The coefficient `sqrt(3)` is independent of every unknown derivative of the
partial theta function.  It is forced by its heat equation.  Equations
(1)--(3) are `proved/agent`; the pretorsion-event interpretation remains
conditional on Claim 1.

At the opposite endpoint, Claim 49's Dawson boundary layer gives

```text
z(kappa)=c_D sqrt(kappa)+O(kappa),
c_D=sqrt(2)z_D=1.306929727719281...,
2z_D Dawson(z_D)=1.                                  (3')
```

Thus the two secondary ladders approach integer phase positions at an
explicit square-root rate.

## 1. Frozen branch positions

Claim 49 gives, modulo integers, the complete simple zero classes

```text
z(kappa),              1/2,              1-z(kappa) (4)
```

for `0<kappa<kappa_c`, and only `1/2` for `kappa>kappa_c`.  Away from
`kappa_c`, the implicit function theorem makes every class real analytic in
`kappa`.  The ordering in (4) is strict.

For a phase period indexed by an integer `m`, put

```text
kappa_m=m^2/n.                                        (5)
```

Across the period `m<x<m+1`, the actual saddle parameter is `x^2/n`, which
differs from `kappa_m` by `O(n^(-1/2))` when `m asymp sqrt(n)`.  Therefore the
zeros of the slowly varying profile

```text
x ->Psi_(x^2/n)(x)                                   (6)
```

have positions

```text
x_(n,m,xi)=m+xi+o(1),
xi in X(m/sqrt(n)),                                  (7)
```

uniformly on the stated compact sets.  Claim 48's `C^1` saddle asymptotic
transfers these simple profile zeros to sign changes of the exact
negative-integral evaluations.  Claim 36's reality and unit separation then
give one and only one polynomial root at each position in (7).  Claim 50's
local count shows that the lists exhaust the window rather than merely
injecting into it.

## 2. From phase position to root magnitude

Let

```text
x=x_(n,m,xi),
u=n/x.                                               (8)
```

Claim 46's exact saddle parametrization associates to it the magnitude

```text
s=n alpha(u),
alpha(u)=2sinh u cos y(u)/u.                         (9)
```

For `x asymp sqrt(n)`, one has `u asymp sqrt(n)` and

```text
alpha(u)=e^u/u[1+O(u^(-2))].                         (10)
```

Since `n/u=x`, equations (8)--(10) give

```text
log s=n/x+log x+o(1).                                (11)
```

The root supplied by the integer sign crossing differs from `s` by at most
one, and translating between roots of `F_n` and `Q_n` also changes the
magnitude by one.  Both changes are exponentially negligible in the
logarithm.  Substitution of (7) into (11) proves (2), including its uniformity.

Within each subcritical phase period, the smaller `x` gives the larger root.
Thus the three descending magnitudes correspond in order to

```text
z(kappa),              1/2,              1-z(kappa).
```

This is the promised three-ladder refinement of Claim 50's aggregate density.

## 3. Heat-forced cusp at the merger

The profile PDE from Claim 49, in the original `(kappa,x)` variables, is

```text
partial_kappa Psi
 =1/2 partial_xx Psi+pi^2/2 Psi.                     (12)
```

Write `h=x-1/2`, `delta=kappa-kappa_c`, and

```text
A(kappa)=partial_x Psi_kappa(1/2),
B=partial_xxx Psi_(kappa_c)(1/2).
```

Claim 49's exact triple-zero theorem says

```text
A(kappa_c)=0,              B !=0.                    (13)
```

Differentiating (12) in `x` and using (13) gives the cancellation

```text
A'(kappa_c)=B/2.                                     (14)
```

Odd symmetry about the half-integer therefore yields the local normal form

```text
Psi_(kappa_c+delta)(1/2+h)
 =B h[delta/2+h^2/6+O(delta^2+|delta|h^2+h^4)].      (15)
```

Besides the persistent solution `h=0`, equation (15) has for `delta<0` the
two solutions

```text
h=+/-sqrt(-3delta)+O(delta).                         (16)
```

The left solution is `z(kappa)-1/2`; equation (16) proves (3).  The exact
coefficient `sqrt(3)` arises because the same third derivative `B` controls
both parameter motion and cubic spatial curvature through (14).

At `kappa->0`, Claim 49's boundary coordinate is

```text
z_Dawson=x/sqrt(2kappa).
```

Its unique zero `z_D` satisfies `1/2-z_D Dawson(z_D)=0`.  The differentiated
boundary-layer convergence and the implicit function theorem give

```text
z(kappa)=sqrt(2)z_D sqrt(kappa)+O(kappa),             (17)
```

which is (3').

## 4. Spectral meaning of the cusp

At `t=t_c`, three roots in one phase cell merge at leading phase resolution
and only the universal ladder continues.  Formula (2) turns the phase
separation in (3) into a square-root separation of their logarithmic
magnitudes.  More explicitly, since `kappa=t^2`, the two secondary branches
split from the universal branch by

```text
|Delta log Lambda|
 ~sqrt[6t_c(t_c-t)]/t_c^2                           (18)
```

as `t` approaches `t_c` from below, at the leading nested limit.  This is a
deterministic cusp catastrophe inside the real-root spectrum.

## Canonical implications

- Add the three branchwise root ladders (1)--(2).
- Add the universal square-root merger (3) and Dawson endpoint (3').
- Replace O8's square-root branch-labeling problem by the smaller-index
  endpoint and finite-rank corrections to the cusp.
