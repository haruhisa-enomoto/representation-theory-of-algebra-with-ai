# Nontrivial cycles are the hidden pretorsion events

Date: 2026-08-12T10:46:33+09:00
Agent: codex
Type: proof and literature synthesis
Strand: EAP-ROOT

## Summary

Let

```text
Q_n(x)=D_(n+1)(1,x-1,1).
```

Claim 30 identifies this as the exclusive-antirecord-cycle-peak polynomial
of D-permutations of `[2n]`.  A different specialization of Deb--Sokal's
cycle-refined second T-fraction proves the stronger equidistribution

```text
Q_n(x)=sum_(sigma in DPerm_[2n]) x^ntcyc(sigma),              (1)
```

where `ntcyc(sigma)=cyc(sigma)-fix(sigma)` is the number of nontrivial
cycles.  This is an equality of univariate distributions, not a pointwise
identity of statistics: the two statistics already differ on individual
D-permutations of `[6]`.

Consequently the pretorsion event coefficients satisfy

```text
[y^e]D_(n+1)(1,y,1)
 =sum_(sigma in DPerm_[2n]) binom(ntcyc(sigma),e).             (2)
```

Thus event-refined pretorsion theories are equinumerous with D-permutations
carrying a chosen set of `e` nontrivial cycles.  In particular,

```text
#L_I(kA_n)              =sum_sigma 1,
#PT(kA_n)               =sum_sigma 2^ntcyc(sigma),
#L_I(kA_(n+1))/2        =sum_sigma 3^ntcyc(sigma).             (3)
```

This gives the numerical interpolation in Claim 30 a classical cycle
meaning.  It also transports Claims 31--32 verbatim to nontrivial cycles:
the top cycle-defect layers have the fixed finite spectrum of Claim 31, and
the number of nontrivial cycles of a uniform D-permutation has the uniform
mod-Poisson law with parameter `log(2(n+1)/pi)` and residue
`1/Gamma(exp(z))`.

## 1. The two T-fractions

Deb--Sokal define a cycle-refined D-permutation polynomial.  After the
specialization `v_1=y_1` required by their theorem, it is

```text
P_hat_n
 =sum_sigma
    x_1^eareccpeak(sigma) x_2^eareccdfall(sigma)
    y_1^ereccval(sigma) yhat_2^ereccdrise'(sigma)
    u_1^nrcpeak(sigma) u_2^nrcdfall(sigma)
    y_1^nrcval(sigma) vhat_2^nrcdrise'(sigma)
    we^evennrfix(sigma) wo^oddnrfix(sigma)
    ze^evenrar(sigma) zo^oddrar(sigma)
    lambda^cyc(sigma).
```

Their second T-fraction theorem gives coefficients

```text
alpha_(2k-1)
 = (lambda+k-1)[x_1+(k-1)u_1]y_1,

alpha_(2k)
 = [x_2+(k-1)u_2+lambda we]
   [yhat_2+(k-1)vhat_2+lambda wo],

delta_1=lambda^2 ze zo,       delta_j=0  (j>=2).               (4)
```

The theorem and the underlying polynomial are at

```text
references/items/arxiv/2212.07232v1/source/genocchi_v2c.tex:
4358--4410.
```

Every fixed point belongs to exactly one of the four classes
`evennrfix`, `oddnrfix`, `evenrar`, `oddrar`; this is the
parity-refined record-and-cycle classification at TeX lines 1988--2012.
Therefore set

```text
x_1=x_2=y_1=yhat_2=u_1=u_2=vhat_2=1,
we=wo=ze=zo=lambda^(-1).                                  (5)
```

The weight of a D-permutation in (5) is

```text
lambda^(cyc-fix)=lambda^ntcyc.                            (6)
```

After (5), the coefficients (4) become

```text
alpha_(2k-1)=k(lambda+k-1),
alpha_(2k)=(k+1)^2,
delta_1=1,             delta_j=0  (j>=2).                  (7)
```

Although (5) uses Laurent substitutions, every object weight in (6) has a
nonnegative exponent.  Equivalently one may first regard `lambda` as
invertible and then observe that the resulting coefficients and moments in
(7) lie in `Z[lambda]`.

Claim 30 proves that the ordinary generating function of `Q_n(x)` has
exactly the T-fraction (7), with `lambda=x`.  Formal continued fractions
determine their moment coefficients uniquely, so comparison proves (1).

This proof uses Deb--Sokal's cycle-refined theorem, not their conjectural
version immediately preceding it: the theorem uses record-value cycle
double rises, but those variables are all specialized to one here.

## 2. Decorated cycles and the three numerical specializations

By (1),

```text
D_(n+1)(1,y,1)=Q_n(1+y)
 =sum_sigma (1+y)^ntcyc(sigma).                            (8)
```

Extracting `[y^e]` proves (2).  Setting `y=0,1,2` and using Claim 30's
module-category specializations proves (3).

The extremal coefficients become transparent in the cycle model.  There is
one D-permutation with no nontrivial cycles, namely the identity.  At the
other edge, a permutation of `[2n]` has at most `n` nontrivial cycles.  If
equality holds, all are transpositions and there are no fixed points.  In a
D-permutation each transposition joins a smaller odd element to a larger
even element.  Starting with the largest odd element forces `(2n-1,2n)`,
and downward induction forces

```text
(1,2)(3,4)...(2n-1,2n).
```

Hence the leading coefficient one in Claim 31 also has an immediate cycle
explanation.

## 3. Probabilistic consequence

Let `C_n=ntcyc(sigma)` for a uniform D-permutation of `[2n]`.  Equation (1)
identifies the probability generating polynomial of `C_n` with that of
Claim 32's exclusive-antirecord cycle-peak statistic `X_n`.  Therefore,
locally uniformly for complex `z` near zero, with

```text
lambda_n=log(2(n+1)/pi),
```

one has

```text
E[exp(z C_n)] exp(-lambda_n(exp(z)-1))
 =1/Gamma(exp(z))+O(1/n).                                (9)
```

In particular,

```text
E[C_n]=lambda_n+gamma+O(1/n),
Var(C_n)=lambda_n+gamma-pi^2/6+O(1/n),
(C_n-lambda_n)/sqrt(lambda_n) => Normal(0,1).             (10)
```

The form `1/Gamma(exp(z))` is the classical mod-Poisson residue for the
cycle count of an ordinary random permutation, while the effective size is
`2(n+1)/pi`.  Statement (9) is an exact consequence of the enumerator
identity and Claim 32; it does not assert a coupling between D-permutation
cycles and ordinary permutation cycles.

## 4. Small-rank audit and non-pointwise warning

Direct enumeration of all D-permutations gives the common marginal rows
for `eareccpeak` and `ntcyc`:

```text
n=1:  1, 1
n=2:  1, 6, 1
n=3:  1, 35, 19, 1
n=4:  1, 280, 278, 48, 1.                                (11)
```

The statistics are not equal objectwise.  For example, in one-line
notation,

```text
sigma=(5,1,4,2,6,3)
```

is a D-permutation of `[6]` with two exclusive-antirecord cycle peaks but
only one nontrivial cycle.  Conversely `(5,1,4,3,6,2)` has one such peak
and two nontrivial cycles.  Thus (1) should be recorded as an
equidistribution furnished by the two T-fractions, not as an unproved
statistic-preserving bijection.

## Literature boundary

Deb--Sokal's multivariate T-fraction and its cycle refinement are
proved/literature.  The Laurent specialization (5), comparison with Claim
30, the decorated-cycle interpretation (2)--(3), and the transfer of Claims
31--32 are proved/agent.  Pan--Zeng and Lazar--Wachs had already studied
cycle enumeration of D-permutations; no novelty claim is made for the
ambient cycle polynomial without a more exhaustive comparison.  The exact
identification with the pretorsion event polynomial is the new project-side
content.

## Canonical implications

- Add (1)--(3) as the nontrivial-cycle model for pretorsion events.
- Reinterpret Claims 31--32 as fixed-defect and mod-Poisson theorems for
  nontrivial cycles of D-permutations.
- Refine O8: real-rootedness of `Q_n` is equivalently real-rootedness of this
  D-permutation nontrivial-cycle polynomial; a cycle insertion or
  cycle-deletion recurrence is now a natural proof route.
