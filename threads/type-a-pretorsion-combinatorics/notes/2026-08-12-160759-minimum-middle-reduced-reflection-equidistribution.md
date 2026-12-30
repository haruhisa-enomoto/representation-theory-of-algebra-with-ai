# Minimum-middle size and reduced reflection length

Date: 2026-08-12T16:07:59+09:00
Agent: codex
Type: proof and literature synthesis
Strand: MIN-Q

## Summary

Let `M_n` be the distinct minimum middles for the equioriented path algebra
`kA_n`, and let

```text
P_n(q)=sum_(Z in M_n) q^|Z|.
```

For generating functions below, set `P_0(q)=1`.

Then

```text
P_n(q)=sum_(w in S_n) q^ell_R(w),                 (1)
```

where `ell_R` is reduced reflection length: the least number of reflections
in a factorization of `w` whose ordinary Coxeter lengths add to `ell(w)`.
Thus the actual number of indecomposables in a minimum middle is
equidistributed with a natural Coxeter-theoretic rank statistic on
permutations.

The proof is exact and all-rank, but it proves equidistribution rather than a
direct statistic-preserving bijection.  It has two ingredients:

1. Claim 54's minimum-middle operator becomes a Jacobi tridiagonal operator
   in the `q`-Newton basis

   ```text
   e_k(u)=product_(j=1)^k (u-[j]_q).
   ```

2. Its Jacobi coefficients agree exactly with a specialization of the joint
   inversion/depth continued fraction of Eu--Fu--Lo.

Consequently Claim 54 gives the following new Coxeter-statistic identity.  If
`r=floor(n/2)`, then

```text
(1+q)^r exactly divides sum_(w in S_n)q^ell_R(w),  (2)

[ (sum_w q^ell_R(w))/(1+q)^r ]_(q=-1)
  =(-1)^floor((n-1)/2) r!.                         (3)
```

Equivalently, the first `r` signed factorial moments vanish and the first
nonzero one is

```text
[d^r/dq^r sum_w q^ell_R(w)]_(q=-1)
  =(-1)^floor((n-1)/2)(r!)^2.                      (4)
```

The finite minimum-middle theorem and the equidistribution (1)--(4) are
`proved/agent`.  The definition and depth formula for `ell_R`, and the
multivariate permutation continued fraction used below, are
`proved/literature`.  As in Claims 53--54, the interpretation of the crossing
codes as minimum middles depends on `pretorsion-partner:1,30`.

## 1. Tridiagonalizing the minimum-middle operator

Adjoin the harmless initial polynomial `K_0(u,q)=1` to Claim 54's family.
Then

```text
K_n=T_q^n(1),

(T_q f)(u)
 =u f(u)+qu [f(1+qu)-f(u)]/[1-u+qu].               (5)
```

Evaluation at `u=1` gives

```text
(T_q f)(1)=f(1+q).
```

Together with Claim 54's identity
`P_n(q)=K_(n-1)(1+q,q)`, this yields the useful moment form

```text
P_n(q)=K_n(1,q)=(T_q^n1)(1).                       (6)
```

Write `[k]_q=1+q+...+q^(k-1)` and define

```text
e_0(u)=1,
e_k(u)=product_(j=1)^k (u-[j]_q),       k>=1.      (7)
```

Since `[j]_q=1+q[j-1]_q`, one has

```text
e_k(1+qu)=q^k u e_(k-1)(u).                        (8)
```

Also `q^k-1=(q-1)[k]_q`, so (8) gives

```text
e_k(1+qu)-e_k(u)
 =[k]_q(1-u+qu)e_(k-1)(u).                         (9)
```

Substitution in (5), followed only by
`e_k=(u-[k]_q)e_(k-1)`, proves

```text
T_q e_k
 =e_(k+1)+b_k e_k+lambda_k e_(k-1),               (10)

b_k=[k+1]_q+q[k]_q=1+2q[k]_q,
lambda_k=q[k]_q^2,
```

with the last term omitted for `k=0`.

Evaluation at `u=1` kills every `e_k` with `k>=1`.  Therefore (6) is the
coefficient of `e_0` in `T_q^n e_0`.  The standard weighted-Motzkin-path
expansion of a tridiagonal operator now gives the Jacobi fraction

```text
sum_(n>=0)P_n(q)z^n
 =1/(1-b_0z-lambda_1 z^2/
       (1-b_1z-lambda_2 z^2/
         (1-b_2z-...))).                           (11)
```

Thus (11) is derived from the minimum-middle recursion, not guessed from its
initial coefficients.

## 2. The same Jacobi fraction for reduced reflection length

Bagno--Biagioli--Novick--Woo define reduced reflection length by

```text
ell_R(w)=min {a : w=t_1...t_a, each t_i a reflection,
                  ell(w)=sum_i ell(t_i)}.          (12)
```

They prove for every element of a classical finite Coxeter group that

```text
depth(w)=(ell_R(w)+ell(w))/2.                       (13)
```

For `S_n`, ordinary Coxeter length is the inversion number.  Hence

```text
ell_R(w)=2 depth(w)-inv(w).                         (14)
```

Eu--Fu--Lo prove the multivariate Jacobi fraction

```text
sum_(n>=0) sum_(w in S_n)
 a^inv(w) p^fix(w) s^exc(w) t^depth(w) z^n
 =J(gamma_h,mu_h),                                 (15)

gamma_h=((1+s)[h]_a+p a^h)(at)^h,
mu_h=s[h]_a^2(at)^(2h-1).                          (16)
```

In (15)--(16), make the Laurent-monomial specialization

```text
a=q^(-1),       p=s=1,       t=q^2.                (17)
```

The weight of `w` becomes `q^(2depth(w)-inv(w))=q^ell_R(w)`.  Moreover,

```text
[h]_(q^(-1))=q^(1-h)[h]_q,
```

and (16) reduces to

```text
gamma_h=1+2q[h]_q=b_h,
mu_h=q[h]_q^2=lambda_h.                            (18)
```

The Jacobi fractions in (11) and (15) are therefore identical coefficient by
coefficient.  This proves (1).  Equations (2)--(4) are immediate from Claim
54 and are not merely finite-rank observations.

## 3. Nature of the identification

Claim 53's explicit factorial bijection is not size-preserving.  Already for
`n=3`, the middle

```text
Z={(2,2),(3,3)}
```

has size two but is sent by that bijection to `321`, whose reduced reflection
length is one.  Thus (1) is not a formal strengthening of the old bijection.
The tridiagonal basis is the presently established explanation of the
equidistribution.  Constructing a direct size/`ell_R`-preserving bijection is
open.

The stronger computational observation

```text
sum_(Z in M_n)u^kappa(Z)q^|Z|
 =sum_(w in S_n)u^ltrmax(w)q^ell_R(w)
```

has been checked through `n=8`, but no proof is currently established, so it
is not part of the theorem.

## 4. Literature locators and novelty boundary

- E. Bagno, R. Biagioli, M. Novick, A. Woo, *Depth in classical Coxeter
  groups*, Journal of Algebraic Combinatorics 44 (2016), 645--676,
  arXiv:1507.01180v1.  Definition (12), the inequalities between the three
  lengths, and Proposition (13) are in
  `references/items/arxiv/1507.01180v1/source/arxiv-source.tex:1408-1442`.
- S.-P. Eu, T.-S. Fu, Y.-H. Lo, *Bijective Enumeration and Sign-Imbalance for
  Permutation Depth and Excedances*, EPTCS 403 (2024), 87--91,
  arXiv:2406.16401v1.  The type-A depth formula and Jacobi-fraction convention
  are in
  `references/items/arxiv/2406.16401v1/source/Bijective-Enumeration-formatted-abstract.tex:108-123`;
  the multivariate theorem (15)--(16) is at lines `170-182`.

The Eu--Fu--Lo theorem makes the Jacobi fraction for reduced reflection length
a formal specialization, although that specialization and terminology are
not stated in the source.  FindStat `St000809` records the first reduced-
reflection-length polynomials through `S_6`, which supplied the discovery
signal but is not used as proof.  No source located in the repository catalog
or the targeted search identifies this statistic with minimum middles or
states the exact half-order zero and factorial residue (2)--(4).  This is a
scoped literature finding, not an exhaustive novelty certification.

## Canonical implications

- Add the minimum-middle/reduced-reflection equidistribution and its exact
  Jacobi fraction as Claim 55.
- Transfer Claim 54's exact half-parity divisor and factorial residue to the
  reduced-reflection-length enumerator of `S_n`.
- Refine `MIN-CUBE`: a direct statistic-preserving bijection and an
  object-level explanation of the half-order cancellation are now natural
  targets on both the minimum-middle and Coxeter sides.
