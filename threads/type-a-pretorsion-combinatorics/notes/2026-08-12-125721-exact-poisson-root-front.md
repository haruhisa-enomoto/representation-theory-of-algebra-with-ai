# Exact Poisson representation and the Fourier-saddle staircase

Date: 2026-08-12T12:57:21+09:00
Agent: codex
Type: proof and asymptotic reduction
Strand: EAP-ROOT

## Summary

Claim 40 writes every negative-integral event value as a finite
spacing-two lattice sum

```text
F_n(-s)=sum_(delta in Lambda_s)g'_(n,s)(delta),
g_(n,s)(delta)=delta W_(n,s)(delta).
```

The Fourier route suggested there is exact.  Put `a=s+1`, let
`p in {0,1}` be congruent to `s-1` modulo two, and define

```text
J_(n,s)(k)=integral_0^a x W_(n,s)(x)sin(pi kx)dx.
```

Then

```text
F_n(-s)
 =2pi sum_(k>=1) k(-1)^(kp)J_(n,s)(k).                (1)
```

The series is absolutely convergent.  There are no asymptotic boundary
terms: `W_(n,s)` has sufficiently high-order zeros at `+/-a`, so the compact
extension needed for Poisson summation is continuous at its natural
endpoints and integration by parts has zero boundary contribution.

Every Fourier mode has its own exact double-saddle value.  For `k>=1`, let
`theta_k` be the unique solution in `(0,pi/2)` of

```text
cot(theta_k)+theta_k=(4k-1)pi/2,
alpha_k=2sin(theta_k).                                 (2)
```

Then `alpha_k` is precisely the coalescence value of the two imaginary
saddles of the `k`th phase.  The first values are

```text
k       alpha_k
1       0.434467256422443315...
2       0.182650405646115344...
3       0.115943604692307771...
4       0.084959233955225294...
```

and

```text
alpha_k~4/[(4k-1)pi].                                  (3)
```

Thus Claim 40's proposed root front is the first member of an intrinsic
Fourier-saddle staircase, not an isolated fitted constant.  Equations
(1)--(3) are `proved/agent`.

The remaining open step is now sharply reduced: prove that the `k=1` term
dominates the absolutely convergent series (1) below `alpha_1`, with the
predicted sign, and control the off-axis terms after its coalescence.  The
boundary-negligibility item in Claim 40 is completely resolved here.  The
pretorsion-event interpretation remains conditional on Claim 1.

## 1. Natural compact extension

Recall Claim 40's functions

```text
C_s(x)=Gamma(s)/[
 Gamma((s+1-x)/2)Gamma((s+1+x)/2)],

X_s(x)=((s+1)^2-x^2)/4,
W_(n,s)(x)=C_s(x)X_s(x)^(n+1),
g_(n,s)(x)=xW_(n,s)(x).                                (4)
```

They are entire in `x`: reciprocal gamma is entire and `X_s^(n+1)` is a
polynomial.  Near the right endpoint `a=s+1`, put `z=(a-x)/2`.  Since

```text
1/Gamma(z)=z+O(z^2),
X_s(x)=z(a-z),
```

one has

```text
W_(n,s)(x)=O(z^(n+2)),
g'_(n,s)(x)=O(z^(n+1)).                                (5)
```

The same holds at `-a`.  Define the compactly supported function

```text
h_(n,s)(x)=g'_(n,s)(x)  if |x|<=a,
             0          if |x|>a.                     (6)
```

Equation (5) makes `h_(n,s)` continuous and piecewise continuously
differentiable; its derivative has bounded variation.  Consequently its
Fourier transform is `O(k^(-2))` at integral frequencies, which is enough
for absolute Poisson summation.

The parity lattice `2Z+p` meets `[-a,a]` in `Lambda_s` together with the
two endpoints `+/-a`.  Equation (5) says that `h_(n,s)(+/-a)=0`.  Therefore
Claim 40's finite identity becomes

```text
F_n(-s)=sum_(m in Z)h_(n,s)(2m+p).                     (7)
```

## 2. Exact spacing-two Poisson summation

Use the Fourier convention

```text
hat h(xi)=integral_R h(x)exp(-i xi x)dx.
```

Poisson summation on `2Z+p` gives

```text
F_n(-s)
 =1/2 sum_(k in Z)exp(i pi kp)hat h(pi k).             (8)
```

Since `g_(n,s)(+/-a)=0`, integration by parts in (6) gives

```text
hat h(pi k)=i pi k hat g(pi k).                        (9)
```

The function `W` is even and `g=xW` is odd.  Hence, for `k>0`,

```text
hat g(pi k)
 =-2i integral_0^a xW_(n,s)(x)sin(pi kx)dx
 =-2i J_(n,s)(k).                                     (10)
```

The `k=0` term in (8) vanishes.  Pairing `k` with `-k` in (8), and using
`exp(i pi kp)=(-1)^(kp)`, proves (1).  Absolute convergence follows from
the `O(k^(-2))` bound on `hat h`.

There is an equivalent cosine-transform form.  If

```text
K_(n,s)(q)=integral_0^a W_(n,s)(x)cos(pi qx)dx,
```

then `J_(n,s)(k)=-K'_(n,s)(k)/pi`, so

```text
F_n(-s)=-2sum_(k>=1)k(-1)^(kp)K'_(n,s)(k).            (11)
```

## 3. The complete saddle hierarchy

Set `s=alpha n`, `x=nu`.  Claim 40 derives the fundamental phase by adding
`-i pi u` to the macroscopic logarithm of `W`.  For the `k`th Fourier mode,
the corresponding phase is

```text
Phi_(alpha,k)(u)
 =alpha H((alpha-u)/(2alpha))
  +log((alpha^2-u^2)/4)-i pi k u.                     (12)
```

Its saddle equation is

```text
-1/2 log((alpha+u)/(alpha-u))
-2u/(alpha^2-u^2)-i pi k=0.                           (13)
```

On the negative imaginary axis, put `u=-i alpha r`.  Then (13) becomes

```text
arctan(r)+2r/[alpha(1+r^2)]=kpi.                      (14)
```

At coalescence, differentiating the left side with respect to `r` again
gives

```text
r^2=(alpha+2)/(2-alpha).                              (15)
```

Write `alpha=2sin(theta)`.  As in Claim 40,

```text
r=tan(pi/4+theta/2),
arctan(r)+2r/[alpha(1+r^2)]
 =pi/4+theta/2+cot(theta)/2.                          (16)
```

Equating (16) with `kpi` proves (2).  Uniqueness follows because
`cot(theta)+theta` strictly decreases from infinity to `pi/2`.
As `k->infinity`, its solution tends to zero and

```text
theta_k~2/[(4k-1)pi],
alpha_k=2sin(theta_k)~4/[(4k-1)pi],                   (17)
```

which proves (3).

## 4. Sharpened open problem

Equation (1) removes two ambiguities from the proposed front theorem:

- there is no missing continuum term, since the zero-frequency term is
  exactly zero after integration by parts;
- there is no endpoint residue to estimate, because the natural endpoints
  are exact high-order zeros.

What remains is a uniform steepest-descent comparison of the explicit
integrals `J_(n,s)(k)`.  A proof should establish, for every compact
`I subset (0,alpha_1)`,

```text
sum_(k>=2) k|J_(n,s)(k)|=o(|J_(n,s)(1)|),             (18)
```

uniformly when `s/n in I`, together with `J_(n,s)(1)>0`.  Equation (1) would
then give

```text
sign F_n(-s)=(-1)^(s+1).                              (19)
```

Claim 39 and the unit mesh would convert (19) into one root in every unit
interval throughout that linear window.  At `alpha_1`, a uniform Airy-type
coalescing-saddle analysis should replace (18); above it, the off-axis pair
should produce the observed oscillatory sign regime.

## Canonical implications

- Add the exact absolutely convergent Poisson/Fourier formulas (1) and (11).
- Add the full critical hierarchy (2)--(3).
- Mark Claim 40's boundary-contour issue resolved; retain Fourier-mode
  dominance and the coalescing-saddle transition as the only analytic gap.

