# Noncommuting extreme-index limits and the factor-three exponent

Date: 2026-08-12T14:47:38+09:00
Agent: codex
Type: proof and quantile phase-transition theorem
Strand: EAP-ROOT

## Summary

Claim 37 determines every fixed extreme root, while Claims 48--51 reveal
three root branches on the square-root index scale.  The missing endpoint can
be calibrated.  The two limits do not commute.

Order the root magnitudes decreasingly:

```text
lambda_(n,1)>...>lambda_(n,n)>0.
```

For every sequence `j=j_n` with

```text
j->infinity,               j=o(sqrt(n)),             (1)
```

one has

```text
(j/n)log lambda_(n,j)->3.                            (2)
```

By contrast, Claim 37 gives

```text
lim_(r->infinity)lim_(n->infinity)
 (r/n)log lambda_(n,r)

 =lim_(r->infinity)r log(1+1/r)=1.                  (3)
```

Thus allowing the extreme index to grow, however slowly, changes the
exponential rate by the exact factor three.

The complete square-root quantile law is also explicit.  Put

```text
t_c=sqrt(kappa_c),
```

where `kappa_c` is Claim 49's transition.  If

```text
j/sqrt(n)->t in (0,infinity),                        (4)
```

then

```text
log lambda_(n,j)/sqrt(n) ->L(t),                     (5)

L(t)=3/t,                         0<t<=3t_c,
    =1/(t-2t_c),                  t>=3t_c.            (6)
```

The two branches meet continuously at

```text
t=3t_c approximately 0.623796380529080,
L=1/t_c approximately 4.80926163350854,              (7)
```

but their derivatives differ by a factor three.  Equations (1)--(7) are
`proved/agent`.  They identify a genuine index phase transition, not merely
the local density jump of Claim 50.  The pretorsion-event interpretation
remains conditional on Claim 1.

## 1. Uniform modular endpoint of the multi-mode saddle

Use Claim 48's coordinates

```text
x=n/u,
kappa=x^2/n.                                         (8)
```

Suppose

```text
1<<x=o(sqrt(n)).                                     (9)
```

Then `kappa->0`.  The Fourier modes contributing to Claim 48's partial theta
sum have size

```text
k=O(kappa^(-1/2))=O(sqrt(n)/x).                      (10)
```

The uniform large-saddle expansion is controlled not by `k` alone but by

```text
k^2/u=O(1/x),                                        (11)
```

which tends to zero under (9).  Expanding the saddle equation, action,
Gaussian Hessian, and exact gamma prefactor uniformly over (10), and summing
the Gaussian tail outside that range, extends Claim 48 to this endpoint.
In the phase boundary layers of width `sqrt(kappa)` it gives Claim 49's
Dawson profile in `C^1`; away from the integers it gives the Gaussian-summed
limit

```text
-cos(pi x)/[4sin^2(pi x)].                           (12)
```

Therefore every phase interval

```text
[m,m+1],                1<<m=o(sqrt(n)),             (13)
```

contains exactly three simple sign-transition classes, at

```text
m+z(m^2/n),
m+1/2,
m+1-z(m^2/n),                                   (14)
```

up to `o(1)` phase errors.  Claim 36 turns each transition into exactly one
polynomial root.

## 2. Calibration at a fixed lower phase

Let `N_n(x)` count root magnitudes exceeding the saddle threshold

```text
S_n(x)=n alpha(n/x).                                 (15)
```

For fixed `M`, Claim 37 determines how many roots exceed `S_n(M)` for all
sufficiently large `n`: compare the finitely many exponential bases

```text
log(1+1/r)
```

with `1/M`.  In particular,

```text
N_n(M)=O_M(1).                                       (16)
```

Now let `x=x_n` satisfy (9).  Choose `M` large but fixed.  Equations
(13)--(14) count

```text
3(x-M)+O(1)+o(x)                                     (17)
```

roots between `S_n(M)` and `S_n(x)`.  Combining (16)--(17), then letting
`M/x->0`, gives the calibrated tail count

```text
N_n(x)=3x+o(x),               1<<x=o(sqrt(n)).       (18)
```

This is the step unavailable from vague convergence alone: Claim 37 fixes
the otherwise undetermined `O(1)` phase origin, while the partial theta
supplies the factor three.

## 3. Growing sub-square-root indices

Let `j` satisfy (1).  The monotone count (18), evaluated at

```text
x=(1+/-epsilon)j/3,
```

brackets the `j`th largest root and gives its saddle coordinate

```text
x_j~j/3.                                             (19)
```

Claim 46's large-`u` relation is

```text
log S_n(x)=n/x+log x+o(1).                           (20)
```

Under (1), `log x=o(n/j)`.  Substituting (19) into (20) proves

```text
log lambda_(n,j)~3n/j,                               (21)
```

which is (2).

Equation (3) follows directly from Claim 37's fixed-index formula

```text
lambda_(n,r)
 ~[(r+1)^2/r](1+1/r)^n.
```

The constants one and three therefore describe two genuinely different
orders of limits.

## 4. Cumulative square-root count

Claim 50 gives the local phase density, and (18) calibrates its lower
endpoint.  Hence, uniformly for fixed `r>0`,

```text
N_n(rsqrt(n))/sqrt(n)->J(r),                         (22)

J(r)=3r,                         0<r<=t_c,
    =r+2t_c,                     r>=t_c.              (23)
```

The second line retains the `2t_c` roots contributed by the two secondary
branches before they merge; after the transition only the universal branch
continues.

If `j/sqrt(n)->t`, monotone inversion of (22)--(23) gives the phase coordinate

```text
r(t)=t/3,                        0<t<=3t_c,
    =t-2t_c,                    t>=3t_c.              (24)
```

Finally, (20) divided by `sqrt(n)` gives

```text
log lambda/sqrt(n)->1/r(t),                          (25)
```

which is precisely (5)--(6).

## 5. Nature of the transition

At `t=3t_c`, both formulas in (6) equal `1/t_c`.  Their derivatives are

```text
-3/t^2=-1/(3t_c^2),
-1/(t-2t_c)^2=-1/t_c^2,                             (26)
```

so the slope changes by a factor three.  This is the integrated quantile
form of Claim 50's density jump and Claim 51's triple-ladder cusp.

The theorem still leaves a singular endpoint: fixed `r` belongs to Claim 37,
whereas every diverging `j=o(sqrt(n))` belongs to (2).  Describing the
finite-to-diverging crossover requires convergence-rate information beyond
the leading fixed-index theorem; there is no intermediate power-law scale
left between the two established statements.

## Canonical implications

- Add the calibrated tail count (18).
- Add the factor-three growing-index exponent and noncommuting limits (2)--(3).
- Add the complete square-root quantile law (5)--(7).
- Replace O8's smaller-index modular endpoint by the finite-to-diverging
  convergence-rate problem.
