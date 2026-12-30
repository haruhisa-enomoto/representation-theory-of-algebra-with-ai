# The square-root partial-theta crossover

Date: 2026-08-12T14:19:13+09:00
Agent: codex
Type: proof and crossover theorem
Strand: EAP-ROOT

## Summary

Claim 47 matches the off-axis bulk law to the exponential staircase when the
root index is much larger than `n^(2/3)`.  At the square-root extreme scale,
single-Fourier-mode dominance genuinely fails.  All modes survive and sum to
one explicit partial-theta profile.

For `kappa>0`, define

```text
Psi_kappa(x)
 =sum_(k>=1) k exp[-2pi^2 kappa k(k-1)]
   cos[2pi(k-1/2)x].                                  (1)
```

Let `s=s_n`, put `alpha=s/n`, and let `u=u(alpha)` be Claim 46's real
coordinate of the fundamental off-axis saddle.  Suppose

```text
u->infinity,
kappa_n=n/u^2 ->kappa in (0,infinity),
x_n=n/u.                                              (2)
```

Then there is an explicit positive saddle normalization `B_(n,s)` such that,
uniformly for `kappa_n` in compact positive intervals,

```text
(-1)^(n+1)F_n(-s)/B_(n,s)
 =Psi_(kappa_n)(x_n)+o(1).                            (3)
```

Thus `j asymp sqrt(n)` is governed by a partial theta function, not by the
single cosine from Claim 46.  The profile has the exact symmetries

```text
Psi_kappa(-x)=Psi_kappa(x),
Psi_kappa(x+1)=-Psi_kappa(x),
Psi_kappa(m+1/2)=0             for every m in Z.      (4)
```

At the two ends of its parameter axis,

```text
Psi_kappa(x)=cos(pi x)+O(e^(-4pi^2 kappa))
                                      as kappa->infinity,       (5)

Psi_kappa(x)->-cos(pi x)/[4sin^2(pi x)]
                                      as kappa down to 0        (6)
```

for fixed nonintegral `x`, with (6) interpreted as Gaussian summation.
Meanwhile

```text
Psi_kappa(0)~1/(4pi^2 kappa)>0.                       (7)
```

Consequently, for all sufficiently small `kappa`, the universal zero at
`x=1/2` is accompanied by at least one additional zero in `(0,1/2)`; for
all sufficiently large `kappa`, there is no zero in `(0,1/2)`.  Hence the
square-root crossover contains a secondary mode-interference transition in
its zero pattern.  In fact

```text
Psi'_kappa(1/2)->pi/4       as kappa down to 0,
Psi'_kappa(1/2)->-pi        as kappa->infinity,       (8)
```

so at least one exact positive `kappa_*` makes the universal half-integer
zero multiple.  Uniqueness of `kappa_*` is not asserted.

Equations (1)--(8) are `proved/agent`.  Determining the exact critical
`kappa` and proving the complete zero count remain open.  The
pretorsion-event interpretation remains conditional on Claim 1.

## 1. All Fourier saddles on the square-root scale

For a real Fourier frequency `q>=1`, Claim 46's saddle in the principal strip
has the form

```text
w_q=u_q-i(pi-y_q),
```

where

```text
tan y_q=[(2q-1)pi+y_q]tanh(u_q)/u_q,
alpha=2sinh(u_q)cos(y_q)/u_q.                        (8)
```

Fix the same `alpha` for every mode and let `u=u_1`.  For each fixed integer
`k>=1`, expansion of (8) gives

```text
y_k=2pi(k-1/2)/u+2pi(k-1/2)/u^2+O_k(u^(-3)),
u_k=u+O_k(u^(-2)).                                   (9)
```

Let

```text
M_k=Re Phi_(alpha,k)(w_k),
omega_k=-Im Phi_(alpha,k)(w_k).
```

Claim 46's envelope derivative

```text
partial_q M_q
 =pi alpha Im tanh(w_q/2)
```

and (9) yield

```text
u^2(M_k-M_1)->-2pi^2 k(k-1).                         (10)
```

For the phase, the saddle identities give

```text
omega_k
 =pi alpha k-pi+y_k-y_k/u+O_k(u^(-3)).               (11)
```

The `u^(-2)` terms in `y_k-y_k/u` cancel.  Under (2), equations (10)--(11)
therefore become

```text
n(M_k-M_1)
 ->-2pi^2 kappa k(k-1),                              (12)

n[omega_k-pi alpha k+pi]
 =2pi(k-1/2)x_n+o(1).                                (13)
```

This is why the mode weights are quadratic in `k` while their surviving
phases lie on the half-integer lattice.

## 2. Saddle amplitudes and parity cancellation

Let `H_k(w)` be the exact transformed integrand for the `k`th full Fourier
integral, as in Claims 43 and 45.  Stirling expansion at `w_k` and the
nondegenerate Gaussian Hessian give, relative to the first mode,

```text
k |H_k(w_k)|/sqrt(|L''_k(w_k)|)
 ----------------------------------  ->k.            (14)
  |H_1(w_1)|/sqrt(|L''_1(w_1)|)
```

The right-saddle phase correction satisfies

```text
arg H_k(w_k)-n Im Phi_(alpha,k)(w_k)
 -1/2 arg[-L''_k(w_k)]

 ->-pi/2+(k-1)pi.                                    (15)
```

The partner saddle is `-conjugate(w_k)` and its transformed integrand is the
negative conjugate.  Thus the two contributions to `J_(n,s)(k)` combine to

```text
(-1)^(k-1) cos[n omega_k]
```

times a positive amplitude.  Claim 41's Poisson coefficient contributes
`k(-1)^(k(s-1))`.  On the other hand (13) gives

```text
cos[n omega_k]
 =(-1)^(ks-n)cos[2pi(k-1/2)x_n]+o(1).
```

The complete sign in the `k`th summand is therefore

```text
(-1)^[k(s-1)+k-1+ks-n]=(-1)^(n+1),                 (16)
```

independent of `k` and `s`.  Factoring out this common sign produces the left
side of (3) and leaves the cosine in (1).

For `kappa` in a compact positive interval, the saddle equations and Claim
46's envelope derivative give, uniformly for `k<=epsilon u`,

```text
n(M_k-M_1)<=-c k(k-1).
```

For `k>=epsilon u`, monotonicity in the continuous frequency first gives an
`e^(-cn)` action gap; repeated integration by parts, using the endpoint zero
of order `n+2`, makes the remaining infinite frequency tail summable.  Thus
the complete mode family has a Gaussian majorant `Ck e^(-c k^2)` after its
common normalization.  The fixed-mode expansions may be summed by dominated
convergence.  Their common first-mode exponential and Gaussian factors form
the positive normalization `B_(n,s)`.  This proves (1)--(3).

## 3. Elementary symmetries and the large-kappa limit

Absolute convergence permits termwise manipulation.  Every frequency is an
odd half-integer, so

```text
cos[2pi(k-1/2)(x+1)]=-cos[2pi(k-1/2)x],
```

which proves (4); at `x=m+1/2`, every cosine vanishes separately.

For `k>=2`, `k(k-1)>=2`, and therefore

```text
sum_(k>=2) k e^(-2pi^2 kappa k(k-1))
 =O(e^(-4pi^2 kappa)).                               (17)
```

The `k=1` term is `cos(pi x)`, proving (5).  In particular, on every compact
subset of `(-1/2,1/2)`, the profile is positive for sufficiently large
`kappa`.  Moreover

```text
Psi'_kappa(1/2)=-pi+O(e^(-4pi^2 kappa)),
```

so it is positive immediately to the left of `1/2`; compactness of the
remaining interval shows that `1/2` is the only zero in `[0,1/2]` for all
sufficiently large `kappa`.

## 4. Gaussian-summation limit as kappa goes to zero

Set `z=e^(2pi i x)`.  Formally suppressing the Gaussian cutoff in (1) gives

```text
Re[e^(-pi i x)sum_(k>=1)kz^k]

 =Re[e^(-pi i x)z/(1-z)^2]
 =-cos(pi x)/[4sin^2(pi x)].                         (18)
```

This formal calculation is the actual Gaussian-summation limit.  For fixed
`x notin Z`, apply summation by parts twice to

```text
a_k(kappa)=e^(-2pi^2 kappa k(k-1)).
```

The second partial sums of `kz^k` are uniformly bounded after division by
`(1-z)^2`; the first two differences of `a_k` form an approximate identity,
and their boundary terms converge to the analytic value
`z/(1-z)^2`.  This proves (6), locally uniformly away from the integers.

At `x=0`, elementary integral comparison gives

```text
sum_(k>=1)k e^(-2pi^2 kappa k(k-1))
 ~integral_0^infinity t e^(-2pi^2 kappa t^2)dt
 =1/(4pi^2 kappa),                                   (19)
```

which proves (7).

Fix any `x_0 in (0,1/2)`.  Equation (6) is negative at `x_0`, while (7) is
positive at zero.  Continuity supplies a zero in `(0,x_0)` for all small
`kappa`.  The half-integer zero from (4) is still present, so the zero pattern
has acquired an additional pair under evenness.  Equation (5) supplies the
contrasting large-`kappa` regime and proves the stated secondary transition.
Local uniformity of (6) near `x=1/2` permits differentiation there and gives
`Psi'_kappa(1/2)->pi/4`; Section 3 gives the other limit in (8).  The
intermediate value theorem therefore supplies at least one `kappa_*` with
`Psi'_(kappa_*)(1/2)=0`.

## Canonical implications

- Add the square-root partial-theta crossover (1)--(3).
- Add its half-integer zeros, endpoint profiles, and secondary-zero transition
  (4)--(8).
- Replace O8's undifferentiated `j=O(n^(2/3))` gap by the zero analysis of
  `Psi_kappa` and the smaller-index modular regime.
