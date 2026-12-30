# Confluent dual-Hahn formula at negative event weight

Date: 2026-08-12T08:13:29+09:00
Agent: codex
Type: proof, numerical theorem, literature boundary, and computation
Strand: EVENT

## Summary

Put

```text
F_n(y)=D_(n+1)(1,y,1).
```

Claim 27 proved that at `y=-s`, `s>=1`, this moment sequence has the
quadratic characteristic multiset

```text
{j(s+1-j):1<=j<=s}.
```

The repeated spectrum alone does not determine the coefficients of its
exponential-polynomial solution.  A confluent dual-Hahn calculation does so
uniformly.  For `1<=j<=floor(s/2)`, define

```text
delta_(s,j)=s+1-2j,
x_(s,j)=j(s+1-j),
C_(s,j)=binom(s-1,j-1),

L_(s,j)=H_(s-j)-H_(j-1)+1/j-1/(s-j+1)-2/delta_(s,j),
```

where `H_r=sum_(q=1)^r 1/q` and `H_0=0`.  Then, for every `n>=0`,

```text
F_n(-s)
 =-sum_(j=1)^floor(s/2)
    C_(s,j)delta_(s,j)
    [n delta_(s,j)+x_(s,j)L_(s,j)]x_(s,j)^n
  +1_(s odd) binom(s-1,(s-1)/2)((s+1)/2)^(2n+2).       (1)
```

Equivalently, the ordinary generating function is the explicit rational
function

```text
sum_(n>=0)F_n(-s)t^n
 =-sum_j C_j delta_j[
      delta_j x_j t/(1-x_j t)^2+x_jL_j/(1-x_jt)]
  +1_(s odd) binom(s-1,h-1)h^2/(1-h^2t),              (2)
```

where `h=(s+1)/2` in the odd case.  Thus every paired quadratic node gives a
double pole with coefficient `-C_j delta_j^2`; for odd `s`, the unpaired
central node gives one simple pole.

This resolves the signed value at every negative integral event weight, not
only its recurrence.  In particular, for fixed `h`,

```text
F_n(-2h)
 =-binom(2h-1,h-1)n[h(h+1)]^n(1+O_h(1/n)),            (3)

F_n(-(2h-1))
 = binom(2h-2,h-1)h^(2n+2)
   +O_h(n(h^2-1)^n)                                  (4)
```

for `h>=2` in (4), while `F_n(-1)=1` exactly.  Hence the eventual sign is
negative for every even negative weight and positive for every odd negative
weight.  Via Claim 1, (1) is an exact alternating weighted sum of pretorsion
theories.  Its merely exponential size, compared with the factorial-scale
unsigned count `F_n(1)`, exhibits cancellation at every fixed negative
integral fugacity.

Equations (1)--(4) are `proved/agent`; the module interpretation inherits
Claim 1's conditionality.  The exact finite verification is recorded in
Section 5.

## 1. A nonsingular deformation of the truncated block

Fix `s>=1`.  Claim 27 gives the Jacobi coefficients

```text
beta_r=(r+1)(2r-s+2),
lambda_r=r(r+1)^2(r-s)                              (5)
```

at `y=-s`; in particular `lambda_s=0`.  Introduce the shifted
continuous-dual-Hahn parameters

```text
a=(s+3)/2,
b=(1-s)/2+epsilon,
c=(1-s)/2-epsilon,
d=-(s+1)^2/4.                                       (6)
```

Their pair sums are

```text
a+b=2+epsilon,   a+c=2-epsilon,   b+c=1-s.
```

The standard monic continuous-dual-Hahn recurrence therefore has

```text
beta_r(epsilon)=beta_r-epsilon^2,
lambda_r(epsilon)
 =r(r+1+epsilon)(r+1-epsilon)(r-s).                 (7)
```

The last factor still gives `lambda_s(epsilon)=0`, so (7) defines a finite
`s`-point moment functional for generic `epsilon`.  Every fixed moment is a
polynomial in finitely many Jacobi entries, and hence its coefficientwise
limit at `epsilon=0` is `F_n(-s)`.

The degree-`s` polynomial is a dual-Hahn specialization.  Its `s` spectral
points are

```text
X_(s,k)(epsilon)
 =(s+1)^2/4-((1-s)/2+epsilon+k)^2,
0<=k<=s-1.                                          (8)
```

Indeed, under the standard dual-Hahn parameters

```text
N=s-1,   gamma=1+epsilon,   delta=epsilon-s-1,
```

the dual-Hahn variable is
`k(k+gamma+delta+1)=k(k+1+2epsilon-s)`, and (8) is its
affine reversal.  This also supplies another proof of Claim 27's quadratic
spectrum after setting `epsilon=0`.

## 2. Finite dual-Hahn weights

Write `(z)_r` for a rising factorial.  Specializing and normalizing the
standard finite dual-Hahn weights gives

```text
w_(s,k)(epsilon)
 =[(epsilon-s)_(s-1)/(2+2epsilon-s)_(s-1)] binom(s-1,k)
   *[(2+epsilon)_k(1+2epsilon-s)_k
     /((epsilon-s)_k(1+2epsilon)_k)]
   *[2k+1+2epsilon-s]/[1+2epsilon-s].               (9)
```

For generic `epsilon`, these weights sum to one and the deformed moment is

```text
mu_n(epsilon)=sum_(k=0)^(s-1)
                 w_(s,k)(epsilon)X_(s,k)(epsilon)^n. (10)
```

Although the individual weights in (9) become singular when paired nodes
coalesce, the sum (10) is regular because it is the Jacobi moment from (7).
The reflection symmetry is

```text
w_(s,s-1-k)(epsilon)=w_(s,k)(-epsilon).             (11)
```

Equations (8)--(10) follow either from finite Gaussian quadrature for the
continuous-dual-Hahn block or directly from the dual-Hahn orthogonality
formula.  The latter normalization is recorded in NIST DLMF
§18.25(iii), equations 18.25.13--18.25.15.

## 3. Confluence of a paired node

Take `0<=k<(s-1)/2` and put

```text
j=k+1,
delta=s-1-2k=s+1-2j,
x=(k+1)(s-k)=j(s+1-j),
C=binom(s-1,k).
```

Expanding the rising factorials in (9) at zero gives

```text
w_(s,k)(epsilon)=A/epsilon+AL+O(epsilon),           (12)

A=-(1/2)C delta x,
L=H_(s-k-1)-H_k+1/(k+1)-1/(s-k)-2/delta.           (13)
```

One direct way to check (13) is to separate the sole vanishing factor in
`(2+2epsilon-s)_(s-1)` and take the logarithmic derivative of every
remaining rising factorial; the resulting reciprocal sums telescope to the
two harmonic numbers and three displayed rational terms.  By (8) and (11),

```text
X_(s,k)(epsilon)=x+delta epsilon-epsilon^2,
X_(s,s-1-k)(epsilon)=x-delta epsilon-epsilon^2,

w_(s,s-1-k)(epsilon)=-A/epsilon+AL+O(epsilon).
```

The pole cancels in the paired contribution to (10), and its finite part is

```text
lim_(epsilon->0)[
 w_(s,k)(epsilon)X_(s,k)(epsilon)^n
 +w_(s,s-1-k)(epsilon)X_(s,s-1-k)(epsilon)^n]

 =2A[n delta x^(n-1)+Lx^n]
 =-C delta[n delta+xL]x^n.                          (14)
```

This is precisely one summand in (1).  If `s=2h-1`, there is additionally
the self-paired index `k=h-1`.  Direct substitution in (8)--(9) gives

```text
X_(s,h-1)(0)=h^2,
w_(s,h-1)(0)=binom(2h-2,h-1)h^2.                   (15)
```

Summing (14) and (15) proves (1).  Summing the elementary series for `x^n`
and `nx^n` proves (2).

## 4. Dominant nodes and the parity sign law

For `s=2h`, the unique largest distinct node among the paired nodes is

```text
x_(2h,h)=h(h+1),   delta_(2h,h)=1,
C_(2h,h)=binom(2h-1,h-1).
```

Its `-C n x^n` term dominates both its constant multiple of `x^n` and all
smaller nodes, proving (3) and eventual negativity.

For `s=2h-1`, the unpaired central node `h^2` is strictly larger than the
largest paired node `(h-1)(h+1)=h^2-1`.  Equation (15) therefore gives (4)
and eventual positivity.  The odd/even dichotomy is exactly the distinction
between a simple central node and a coalesced central pair.

## 5. Exact computation

The durable program
`experiments/type-a-pretorsion-combinatorics/event_mod_poisson.py` now
evaluates both sides of (1) using exact integer and rational arithmetic.  A
complete deterministic run verifies, simultaneously,

```text
1<=s<=40,       0<=n<=320,
```

that the harmonic-number expression is integral and equals the independently
propagated event polynomial `F_n(-s)`.  The same run verifies the quadratic
characteristic factorization and induced recurrence in that scope.  The
machine-readable artifact and human-readable summary are respectively

```text
data/type-a-pretorsion-combinatorics/event_mod_poisson_v1.json,
results/type-a-pretorsion-combinatorics/event_mod_poisson_v1.md.
```

This finite check supports the algebra and guards the confluent signs; it is
not the proof of the all-rank statement.

## 6. Literature boundary

Han--Zeng define `D_n(x,y,q)` by adjoining the interpolation variable `y` to
the Gandhi recurrence; their extracted paper, pages 2--3, makes explicit
that `y=1` recovers the first-kind Gandhi polynomial and `y=0` the
second-kind polynomial.  Gessel--Zeng give the standard continuous-dual-Hahn
hypergeometric polynomial, moment formula, and Jacobi recurrence in
arXiv:2107.00255v3, source lines 601--723 and 811--872.  The finite
dual-Hahn weights used in (9) are the specialization of
[NIST DLMF §18.25(iii)](https://dlmf.nist.gov/18.25#iii).

There is adjacent literature on evaluating the ordinary Gandhi polynomial
at negative values of its active argument, including Tuenter's binomial-sum
work and later hypergeometric treatments.  That is a different specialization:
it varies the argument `x` of the ordinary `y=1` Gandhi polynomial.  Here
`x=1` is fixed and the Han--Zeng interpolation/event parameter `y` is set to
`-s`.  A targeted search of the local catalog and public literature on
2026-08-12 found no matching formula for this specialization, its confluent
harmonic weights, or the odd/even sign law.  This is a scoped literature
boundary, not a claim of exhaustive novelty.

## Canonical implications

- Add the all-rank negative-event formula, rational generating function, and
  parity-dependent asymptotics as Claim 28.
- Replace Claim 27's open-ended negative-spectrum description in the thread
  summary by the resolved signed-value theorem.
- Keep the module-theoretic interpretation conditional on Claim 1 and the
  exact computation at its certified finite scope.
