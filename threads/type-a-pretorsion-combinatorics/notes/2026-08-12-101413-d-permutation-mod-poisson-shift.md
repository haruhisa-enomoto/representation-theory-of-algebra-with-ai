# Mod-Poisson shift between D-permutation peaks and pretorsion events

Date: 2026-08-12T10:14:13+09:00
Agent: codex
Type: proof and probabilistic synthesis
Strand: EVENT

## Summary

Let `X_n` be the number of exclusive-antirecord cycle peaks in a uniformly
random D-permutation of `[2n]`, and let `E_n` be the event count in a uniformly
random pretorsion theory of equioriented type `A_n`.  Put

```text
lambda_n=log(2(n+1)/pi).
```

Then, locally uniformly for complex `z` near zero,

```text
E[exp(zX_n)] exp(-lambda_n(exp(z)-1))
 =1/Gamma(exp(z))+O(1/n).                         (1)
```

Thus `X_n` has analytic mod-Poisson convergence with the same parameter as
Claim 26's pretorsion event count, but its residue is
`1/Gamma(exp(z))`.  Since

```text
1/Gamma(1+exp(z))=exp(-z)/Gamma(exp(z)),          (2)
```

the two complete transforms satisfy the sharper comparison

```text
E[exp(zX_n)]
 =exp(z) E[exp(zE_n)](1+O(1/n)).                 (3)
```

Consequently,

```text
E[X_n]-E[E_n]=1+O(1/n),
kappa_m(X_n)-kappa_m(E_n)=O_m(1/n)   (m>=2).     (4)
```

In particular,

```text
E[X_n]   =lambda_n+gamma+O(1/n),
Var(X_n) =lambda_n+gamma-pi^2/6+O(1/n),          (5)

(X_n-lambda_n)/sqrt(lambda_n) => Normal(0,1).    (6)
```

So the uniform D-permutation peak statistic and the uniform pretorsion event
statistic have asymptotically identical centered fluctuations at every fixed
cumulant order; only their means differ, by one.  This is a transform-level
asymptotic statement, not an object-level coupling or a total-variation
estimate.

The result is `proved/agent`.  It is a direct but nonformal probabilistic
consequence of Claim 26's uniform analytic asymptotic and Claim 30's positive
D-permutation model.  The pretorsion interpretation retains Claim 1's stated
conditionality.

## 1. The two probability-generating functions

Recall

```text
F_n(y)=D_(n+1)(1,y,1),
Q_n(x)=F_n(x-1).
```

By Claim 30,

```text
Q_n(x)=sum_(sigma in DPerm_[2n])x^a(sigma),
```

where `a(sigma)` is the exclusive-antirecord cycle-peak statistic.  Hence

```text
E[x^X_n]=Q_n(x)/Q_n(1)=F_n(x-1)/F_n(0).         (7)
```

On the other hand, Claim 26 gives

```text
E[x^E_n]=F_n(x)/F_n(1).                          (8)
```

Thus the two random variables are different normalizations of adjacent
fugacity windows of the same polynomial.

## 2. Uniform asymptotics

Set `N=n+1`.  Claim 26 proves, locally uniformly for complex `y` in a
neighborhood of `[0,1]`,

```text
F_n(y)
 =4 Gamma(2N+y+2)/[Gamma(y+1)pi^(2N+y+1)]
  *(1+O(1/N)).                                   (9)
```

For `x` near one, both `y=x-1` and `y=0` lie in that neighborhood.  Dividing
(9) at those parameters gives

```text
E[x^X_n]
 =Gamma(2N+x+1)/Gamma(2N+2)
  *pi^(1-x)/Gamma(x)*(1+O(1/N))

 =(2N/pi)^(x-1)/Gamma(x)*(1+O(1/N)),             (10)
```

where the gamma-ratio estimate is locally uniform in `x`.  Substituting
`x=exp(z)` proves (1).

For comparison, Claim 26 gives from (8)

```text
E[exp(zE_n)]
 =exp(lambda_n(exp(z)-1))/Gamma(1+exp(z))
  *(1+O(1/n)).                                   (11)
```

Equations (1)--(2) now prove (3), locally uniformly near zero.

## 3. Cumulants and the shift

Taking logarithms in (1) gives

```text
log E[exp(zX_n)]
 =lambda_n(exp(z)-1)-log Gamma(exp(z))+O(1/n).   (12)
```

Local uniformity and Cauchy's formula allow differentiation to every fixed
order.  Since `psi(1)=-gamma` and `psi'(1)=pi^2/6`, the first two derivatives
give (5).  The residue in (1) is analytic and nonzero at zero, so the usual
characteristic-function scaling at `z=it/sqrt(lambda_n)` gives (6).

More generally, subtracting the logarithm of (11) from (12) and using
`Gamma(1+w)=wGamma(w)` gives

```text
log E[exp(zX_n)]-log E[exp(zE_n)]
 =z+O(1/n).                                      (13)
```

Differentiating (13) proves (4).  For example, the third cumulants have the
same complete constant correction:

```text
kappa_3(X_n)=kappa_3(E_n)+O(1/n)
 =lambda_n+gamma+2zeta(3)-pi^2/2+O(1/n).
```

## 4. Interpretation and boundary

Claim 30 shows that the event distribution of a uniformly random pretorsion
theory is the same as that of a uniformly random decorated pair `(sigma,S)`.
Equivalently, one first tilts the D-permutation law by `2^a` and then
binomially thins its distinguished peaks.  The present theorem concerns a
different comparison: it returns to the *uniform* D-permutation law.  Despite
that change of measure and thinning, the resulting event count retains, to
`O(1/n)`, every centered fixed-order cumulant of the original uniform peak
count.  The sole surviving residue discrepancy is the exact factor
`exp(-z)`, or one deterministic unit.

No new continuous-dual-Hahn asymptotic is required: (9) is exactly Claim 26's
uniform result at the adjacent arguments `x-1` and `x`.  The new content is the
D-permutation interpretation and the cross-ensemble shift comparison (3)--(4).

## Canonical implications

1. Add the uniform D-permutation mod-Poisson law (1) and the one-unit shift
   comparison (3)--(4) as a companion event claim.
2. Do not interpret (3) as an object-level bijection, coupling, or
   total-variation statement without a separate argument.
