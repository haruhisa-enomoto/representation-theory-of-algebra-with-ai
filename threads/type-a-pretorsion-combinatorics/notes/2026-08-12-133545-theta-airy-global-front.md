# The theta--Airy bridge and the globally first root defect

Date: 2026-08-12T13:35:45+09:00
Agent: codex
Type: proof and global root-front theorem
Strand: EAP-ROOT

## Summary

Claim 43 locates the first Airy sign failure inside the critical window but
leaves open whether an earlier failure could occur between the sublinear and
linear regimes.  There is no such failure.  The missing bridge is a pair of
Jacobi-theta derivatives with a fixed sign.

Put

```text
tau=s^2/n,
p congruent s-1 mod 2,

T_p(tau)=sum_(delta in 2Z+p)
 (1-2delta^2/tau)e^(-delta^2/tau).                   (1)
```

If `s->infinity` and `tau` stays in a compact subset of `(0,infinity)`, then,
uniformly,

```text
F_n(-s)/W_(n,s)(0)=T_p(tau)+o(1).                    (2)
```

Spacing-two Poisson summation gives

```text
T_p(tau)
 =pi^2 tau sqrt(pi tau)/2
  *sum_(k>=1)k^2(-1)^(kp)e^(-pi^2 tau k^2/4).        (3)
```

Consequently

```text
T_0(tau)>0,             T_1(tau)<0                  (4)
```

for every `tau>0`.  The second inequality is the strict decrease of
Jacobi's product for `theta_4`.

Together with central-lattice dominance when `tau->0`, first-Fourier-mode
dominance when `tau->infinity`, Claim 43's Airy law, and the separated-saddle
overlap, this proves the uniform global prefix theorem.  Let

```text
A=alpha_1=0.4344672564224433148...,
lambda_1=0.695927904273261071...,
S_(n,s)=(-1)^(s+1)F_n(-s).
```

For every `epsilon>0`, all sufficiently large `n` satisfy

```text
S_(n,s)>0
 for every 1<=s<=An+(lambda_1-epsilon)n^(1/3),       (5)
```

while some integer `s<=An+(lambda_1+epsilon)n^(1/3)` has `S_(n,s)<=0`.
Hence, if

```text
m_n=min{s>=1:S_(n,s)<=0},                            (6)
```

then

```text
m_n
 =An+lambda_1 n^(1/3)+o(n^(1/3)).                   (7)
```

Thus Claim 43's first local Airy failure is the globally first parity-sign
failure.  Equivalently, the first unit-lattice root dislocation occurs at the
same location up to `O(1)`.  Before it, every open interval `(-s-1,-s)`
contains exactly one root of `F_n`; at the defect, either a root lands on an
integer or the corresponding open unit cell is empty.

Equations (1)--(7) are `proved/agent`.  The pretorsion-event interpretation
remains conditional on Claim 1.  The remaining root-front problem is no
longer its location: it is the `O(1)` lattice rounding of (7) and the
subsequent Airy/off-axis defect process.

## 1. Exact lattice summand

Recall Claims 40--41:

```text
F_n(-s)=sum_(delta in Lambda_s)g'_(n,s)(delta),
g_(n,s)(x)=xW_(n,s)(x),

W_(n,s)(x)=Gamma(s)[((a^2-x^2)/4)^(n+1)]/
 [Gamma((a-x)/2)Gamma((a+x)/2)],
a=s+1.                                               (8)
```

Normalize by `W_(n,s)(0)` and write

```text
R_(n,s)(x)=W_(n,s)(x)/W_(n,s)(0),
D_(n,s)(x)=g'_(n,s)(x)/W_(n,s)(x).
```

Then

```text
R_(n,s)(x)
 =Gamma(a/2)^2/
  [Gamma((a-x)/2)Gamma((a+x)/2)]
  *(1-x^2/a^2)^(n+1),                                (9)

D_(n,s)(x)
 =1+x/2[psi((a-x)/2)-psi((a+x)/2)]
   -2(n+1)x^2/(a^2-x^2).                             (10)
```

Thus

```text
F_n(-s)/W_(n,s)(0)
 =sum_(delta in Lambda_s)D_(n,s)(delta)R_(n,s)(delta).
                                                               (11)
```

## 2. The theta crossover

Suppose `s->infinity` and `s^2/n->tau in (0,infinity)`.  For every fixed
integer `delta`, Stirling expansion in (9) and the standard digamma expansion
in (10) give

```text
R_(n,s)(delta)->e^(-delta^2/tau),
D_(n,s)(delta)->1-2delta^2/tau.                      (12)
```

These limits may be summed.  Convexity of `log Gamma` makes the gamma ratio
in (9) at most one.  For `|delta|<=a/2`, equations (9)--(10) give, uniformly
when `tau` lies in a fixed compact subset of `(0,infinity)`,

```text
|D_(n,s)(delta)R_(n,s)(delta)|
 <=C(1+delta^2)e^(-c delta^2).                       (13)
```

For `a/2<|delta|<=a-2`, the polynomial-size digamma and rational factors in
(10) are absorbed by

```text
(1-delta^2/a^2)^(n+1)<=e^(-cn).
```

The endpoints therefore contribute `o(1)`, uniformly.  Dominated convergence
in (11), separately on the two parity lattices, proves (2).

To determine the sign, put

```text
f_tau(x)=(1-2x^2/tau)e^(-x^2/tau)
        =[x e^(-x^2/tau)]'.                          (14)
```

With Fourier convention `hat f(xi)=integral f(x)e^(-i xi x)dx`, one has

```text
hat f_tau(xi)
 =tau xi^2/2 sqrt(pi tau)e^(-tau xi^2/4).             (15)
```

Poisson summation on `2Z+p` proves (3).  For `p=0`, every summand in (3) is
positive.  For `p=1`, set `q=e^(-pi^2 tau/4)`.  Jacobi's triple product gives

```text
theta_4(q)
 =1+2sum_(k>=1)(-1)^kq^(k^2)
 =product_(r>=1)(1-q^(2r))(1-q^(2r-1))^2.            (16)
```

Every factor in the product is positive and strictly decreasing on
`0<q<1`; hence `theta'_4(q)<0`.  Since

```text
sum_(k>=1)(-1)^k k^2q^(k^2)=q theta'_4(q)/2,
```

the `p=1` sum in (3) is strictly negative.  This proves (4), and therefore

```text
sign F_n(-s)=(-1)^(s+1)                              (17)
```

throughout every fixed positive `tau`-window for all sufficiently large
`n`.

## 3. The two ends of the theta window

The theta theorem is an absolute limit.  Since `T_p(tau)` becomes
exponentially small at an end of the `tau`-axis, the two endpoint regimes
need relative estimates.

### 3.1 Central lattice when `tau->0`

If `p=0`, the central term in (11) is exactly

```text
D_(n,s)(0)R_(n,s)(0)=1.                              (18)
```

If `p=1`, the two central terms are at `delta=+/-1`, and the recurrence
`psi(z+1)-psi(z)=1/z` makes (10) exact there:

```text
D_(n,s)(1)
 =1-1/s-2(n+1)/[s(s+2)].                             (19)
```

Thus (19) is negative and asymptotic to `-2/tau` when `tau->0`.

For `|delta|<=a/2`, convexity and (9)--(10) give the asymptotically sharp
upper bound

```text
(1+delta^2/tau)
 exp[-(1-o(1))delta^2/tau].                          (20)
```

For the even lattice the first omitted points are `+/-2`, so (20) is
`O(tau^(-1)e^(-(4-o(1))/tau))`.  For the odd lattice,
`R_(n,s)(1)=e^{-(1+o(1))/tau}` while the first omitted points are `+/-3`;
the relative tail is therefore
`O(tau^(-1)e^{-(8-o(1))/tau})`.  The range `|delta|>a/2` is exponentially
small in `n`; when `s->infinity`, this dominates the central scale because
`1/tau=n/s^2=o(n)`.  If `s` remains bounded, Claim 28's exact fixed-`s`
formula gives the same eventual sign.  Hence (17) holds for every sequence
with `tau->0`.

### 3.2 First Fourier mode when `tau->infinity`

Suppose `tau->infinity` and `limsup s/n<A`.  Use Claim 42's saddle
`w=-i phi(alpha)`, where `alpha=s/n` and

```text
sin phi=alpha(pi-phi/2).
```

If `alpha` stays away from zero, Claim 42 applies directly.  If `alpha->0`,
then

```text
phi=pi alpha+O(alpha^2),
kappa_alpha=1/2+O(alpha),                             (21)
```

so the first saddle remains uniformly Gaussian and its exact phase is
`-i` times a positive amplitude.  The real-phase gap between the first and
second Fourier modes satisfies

```text
n Delta(alpha)
 =pi^2 tau/2(1+o(1)).                                (22)
```

Indeed, the extra second-mode term at the maximizer is
`pi alpha tan(phi/2)`, and the nondegenerate zero-alpha phase keeps the
maximizer at `t=o(1)`.  The global contour inequality and endpoint estimates
of Claim 42 are uniform in this limit.  Since `s=sqrt(n tau)->infinity`, the
required gamma Stirling estimates are also uniform.  Consequently

```text
J_(n,s)(1)>0,
sum_(k>=2)k|J_(n,s)(k)|
 =O(e^(-c tau)J_(n,s)(1)),                            (23)
```

which proves (17) when `tau->infinity` and the macroscopic ratio remains
strictly below `A`.

## 4. Overlap with the critical Airy window

It remains to exclude a sign loss while `alpha=s/n` approaches `A` from
below but lies farther than `O(n^(-2/3))` from it.  Put

```text
beta=A-alpha>0.
```

The two imaginary first-mode saddles are separated by `Theta(sqrt(beta))`,
and the curvature at Claim 42's smaller saddle is `Theta(sqrt(beta))`.
The Gaussian neighborhood is therefore separated from the other saddle
precisely when

```text
n beta^(3/2)->infinity.                              (24)
```

In that range the uniform steepest-descent expansion from Claim 42 has its
same positive amplitude, and the higher modes retain an `e^(-cn)` gap.  If

```text
beta n^(2/3)=O(1),
```

Claim 43 instead gives the Airy approximation.  Since

```text
Ai(-C lambda)>0            for lambda<lambda_1,       (25)
```

the two estimates overlap and prove positivity through every location

```text
s<=An+(lambda_1-epsilon)n^(1/3).                     (26)
```

provided the earlier `tau` regimes have the correct sign.

## 5. Uniform global prefix and first defect

We now prove (5) by contradiction.  If it failed along ranks `n_r` and
indices `s_r` satisfying (26), pass to a subsequence according to

```text
tau_r=s_r^2/n_r.
```

- If `tau_r->0`, Section 3.1 gives `S_(n_r,s_r)>0`.
- If `tau_r` tends to a finite positive value, Sections 2 and (4) give the
  same conclusion.
- If `tau_r->infinity` while `s_r/n_r` stays below `A` by a fixed amount,
  Section 3.2 applies.
- If `s_r/n_r->A`, either (24) holds and the separated saddle applies, or
  the Airy coordinate is bounded and (25) applies.

Every subsequential regime contradicts the assumed failure.  This proves
the uniform assertion (5).

Choose a fixed lambda strictly between `lambda_1` and `lambda_2`, where
`Ai(-C lambda)<0`.  Claim 43 supplies an integer

```text
s=An+lambda n^(1/3)+O(1)
```

with `S_(n,s)<0` for all sufficiently large `n`.  Applying the same argument
with lambda arbitrarily close to `lambda_1` from the right, and combining it
with (5), proves (7).

Finally, before `m_n` all consecutive parity-normalized values are positive.
The corresponding raw values at `-s` and `-s-1` have opposite signs, so each
open unit interval contains a root; Claim 36's unit separation makes it
exactly one.  At `m_n`, either the value is zero, or the parity-normalized
sign changes between `m_n-1` and `m_n`, leaving equal raw endpoint signs and
an empty open cell.  Hence the globally first unit-lattice dislocation has
the asymptotic location (7), up to the immaterial index shift by one.

## Canonical implications

- Add the theta crossover (1)--(4) and its exact parity sign.
- Promote Claim 43's first local failure to the global first parity-sign and
  root-cell defect theorem (5)--(7).
- Mark the macroscopic and `n^(1/3)` root-front location resolved; retain the
  next Airy correction and subsequent defect process as O8's live boundary.
