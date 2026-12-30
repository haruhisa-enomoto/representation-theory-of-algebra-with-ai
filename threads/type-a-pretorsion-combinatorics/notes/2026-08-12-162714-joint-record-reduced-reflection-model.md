# Joint record and reduced-reflection model for minimum middles

Date: 2026-08-12T16:27:14+09:00
Agent: codex
Type: proof and literature synthesis
Strand: MIN-Q

## Summary

Let `M_n` be the distinct minimum middles for the equioriented path algebra
`kA_n`.  Retain Claim 53's statistic `kappa(Z)`, the number of top coordinates
in the canonical maximum of the fiber representing `Z`, and let `|Z|` be the
number of indecomposable objects in `Z`.  Then the complete bivariate
polynomial has the permutation interpretation

```text
K_n(u,q)
 =sum_(Z in M_n) u^kappa(Z) q^|Z|
 =sum_(w in S_n) u^rec(w) q^ell_R(w),               (1)
```

where `rec(w)` is the number of left-to-right maxima and `ell_R(w)` is reduced
reflection length.  This proves the joint refinement that was left open in
Claim 55.  The result is `proved/agent`; the categorical interpretation of
the crossing codes as minimum middles retains its dependence on
`pretorsion-partner:1,30`.

The proof is exact and all-rank.  Claim 54's divided-difference operator has a
Jacobi tridiagonalization in a new `u`-dependent Newton basis.  Its Jacobi
coefficients are

```text
b_h(u,q)=q^h u+(1+q)[h]_q,
lambda_h(u,q)=q[h]_q(q^(h-1)u+[h-1]_q),             (2)
```

where `[h]_q=1+q+...+q^(h-1)`.  A specialization of Sokal--Zeng's
multivariate permutation J-fraction gives exactly the same coefficients.  A
short crossing/nesting calculation identifies the specialized permutation
weight with `u^rec q^ell_R`.

Two exact finite consequences are:

```text
sum_(w in S_n, rec(w)=k) (-1)^ell_R(w)
 =0,                                      k<ceil(n/2),
 =(-1)^(n-k) binom(floor(n/2),k-ceil(n/2)), otherwise;       (3)
```

and, with `K_0=1`,

```text
det(K_(i+j)(u,q))_(0<=i,j<=N)
 =product_(h=1)^N
   {q[h]_q(q^(h-1)u+[h-1]_q)}^(N+1-h).             (4)
```

At `u=1`, (4) becomes

```text
q^(N(N+1)/2) product_(h=1)^N [h]_q^(2(N+1-h)).      (5)
```

The theorem is an equidistribution result, not yet a direct bijection.

## 1. The minimum-middle moment system

Extend Claim 54 by setting `K_0(x,q)=1`.  Its operator identity reads

```text
K_n(x,q)=T_q^n(1),

(T_q f)(x)
 =x f(x)+qx [f(1+qx)-f(x)]/[1-x+qx].                (6)
```

Fix a second indeterminate `u`, and put

```text
a_j=[j]_q+q^j u,                         j>=0,
E_0^(u)(x)=1,
E_k^(u)(x)=product_(j=0)^(k-1)(x-a_j),   k>=1.      (7)
```

Thus `a_0=u`, `a_(j+1)=1+qa_j`, and evaluation at `x=u` kills every
`E_k^(u)` with `k>=1`.

The key divided-difference identity is

```text
[E_k^(u)(1+qx)-E_k^(u)(x)]/[1-x+qx]
 =[k]_q E_(k-1)^(u)(x).                            (8)
```

For `k=1` this is immediate.  For the induction step, use

```text
1+qx-a_(k-1)=q(x-a_(k-2))
```

together with (8) for `k-1`; after factoring
`(x-a_(k-2))E_(k-2)^(u)(x)`, the remaining scalar is
`1+q[k-1]_q=[k]_q`.  This proves (8) in all ranks.

Substituting (8) in (6), and using
`xE_k=E_(k+1)+a_kE_k` and
`xE_(k-1)=E_k+a_(k-1)E_(k-1)`, gives

```text
T_q E_k^(u)
 =E_(k+1)^(u)+b_k(u,q)E_k^(u)
   +lambda_k(u,q)E_(k-1)^(u),                       (9)
```

with the last term omitted at `k=0`, and with (2).  Since evaluation at
`x=u` extracts the coefficient of `E_0^(u)`, equation (6) shows that
`K_n(u,q)` is the moment sequence of this Jacobi recurrence.  Equivalently,

```text
sum_(n>=0) K_n(u,q)t^n
 =1/(1-b_0t-lambda_1t^2/
       (1-b_1t-lambda_2t^2/
         (1-b_2t-...))).                            (10)
```

This derives the bivariate J-fraction from the minimum-middle generating
tree rather than guessing it from initial coefficients.

## 2. Reduced reflection length as a crossing statistic

For a permutation `w`, write

```text
cr(w)=ucross(w)+lcross(w)+ljoin(w),
ne(w)=unest(w)+lnest(w)+psnest(w),                   (11)
```

in the arc-diagram conventions of Sokal--Zeng.  Then

```text
depth(w)=exc(w)+cr(w)+ne(w),
inv(w)=exc(w)+cr(w)+2ne(w).                          (12)
```

The second identity is Sokal--Zeng's inversion formula.  For the first, use

```text
depth(w)=#{(i,j):i<=j<w(i)}.
```

Split this set according as `w(j)>j` or `w(j)<=j`.  Sokal--Zeng's rewriting
of Clarke's first identity gives `exc+ucross+unest` for the first part.
Their second Clarke identity moves the second part to

```text
#{(i,j):w(i)<w(j)<=i and w(j)<=j},
```

which their case division evaluates as
`ljoin+lcross+lnest+lpsnest`.  Since `lpsnest=psnest`, the first equation of
(12) follows.

Bagno--Biagioli--Novick--Woo prove in classical finite Coxeter groups that

```text
ell_R(w)=2depth(w)-inv(w).                           (13)
```

Combining (12)--(13) gives the useful pointwise formula

```text
ell_R(w)=exc(w)+ucross(w)+lcross(w)+ljoin(w).        (14)
```

Thus reduced reflection length is exactly the number of excedances plus the
crossings, including lower joinings, in this arc convention.

## 3. Specializing the Sokal--Zeng master fraction

Sokal--Zeng's first multivariate permutation J-fraction simultaneously marks
the record-and-cycle classes, upper and lower crossings and nestings, and
fixed points by level.  In their notation make the following specialization,
where the `q_{+/-i}` in the left column are names of their parameters and not
the polynomial variable `q`:

```text
x_1=1,       x_2=q,
y_1=uq,      y_2=uq,
u_1=1,       u_2=q,
v_1=q,       v_2=q,
w_0=u,       w_h=1 for h>=1,
p_(+1)=p_(+2)=p_(-1)=p_(-2)=q,
q_(+1)=q_(+2)=q_(-1)=q_(-2)=1,
s=1.                                                   (15)
```

Here `y_1,y_2` mark the exclusive records and `w_0` marks the
record-antirecords, so the exponent of `u` is the full record number.  The
factors `y_1,y_2,v_1,v_2` mark all cycle valleys and cycle double rises, hence
all excedances.  The factors `x_2,u_2` mark the lower joinings, and the four
`p` variables mark the upper and lower crossings.  By (14), the exponent of
the polynomial variable `q` is therefore `ell_R`.

Sokal--Zeng's coefficients under (15) become

```text
gamma_0=u,

gamma_h
 =q^h+q[h-1]_q+uq^h+q[h-1]_q+1
 =q^h u+(1+q)[h]_q,

beta_h
 =(q^(h-1)+[h-1]_q)(uq^h+q[h-1]_q)
 =q[h]_q(q^(h-1)u+[h-1]_q).                         (16)
```

These are exactly `b_h` and `lambda_h` from (2).  Equality of the two formal
J-fractions proves (1).

## 4. Exact finite consequences

Claim 54 proves

```text
K_n(u,-1)=u^ceil(n/2)(u-1)^floor(n/2).              (17)
```

Applying (1) and extracting the coefficient of `u^k` gives (3).  Since
`ell_R=2depth-inv`, one also has
`(-1)^ell_R=(-1)^inv`; thus (3) is a particularly sparse sign-imbalance law
for permutations with a prescribed number of records, now transferred
coefficientwise to minimum middles.

For (4), let `m_n=K_n(u,q)`.  The monic orthogonal-polynomial recurrence
associated with (10) has successive squared norms
`1,lambda_1,lambda_1lambda_2,...`.  The Gram determinant of
`1,x,...,x^N` is therefore

```text
det(m_(i+j))_(0<=i,j<=N)
 =product_(h=1)^N lambda_h^(N+1-h),                 (18)
```

which gives (4).  At `u=1`,
`q^(h-1)+[h-1]_q=[h]_q`, so (5) follows.

These identities are finite in every rank and require no limiting argument.

## 5. Bijection and novelty boundary

Claim 53's explicit factorial bijection is not the bijection promised by (1):
the rank-three middle

```text
Z={(2,2),(3,3)}
```

has size two but is sent there to `321`, whose reduced reflection length is
one.  The present proof instead identifies two weighted Motzkin moment
systems.  A direct map preserving both `kappa/rec` and `size/ell_R` remains
open.  The common Jacobi histories give a more constrained route to such a
map than the earlier univariate equality.

Literature inputs and exact locators are:

- E. Bagno, R. Biagioli, M. Novick, A. Woo, *Depth in classical Coxeter
  groups*, Journal of Algebraic Combinatorics 44 (2016), 645--676,
  arXiv:1507.01180v1.  Reduced reflection length and (13) are in
  `references/items/arxiv/1507.01180v1/source/arxiv-source.tex:1408-1442`.
- A. D. Sokal, J. Zeng, *Some multivariate master polynomials for
  permutations, set partitions, and perfect matchings, and their continued
  fractions*, Advances in Applied Mathematics 138 (2022), 102341,
  arXiv:2003.08192v2.  Records are defined at
  `references/items/arxiv/2003.08192v2/source/masterpoly_v3a.tex:792-816`,
  crossings and nestings at lines `1982-2013`, the master polynomial and
  J-fraction at lines `2617-2696`, and the inversion/Clarke identities used in
  (12) at lines `4827-4928`.

The permutation J-fraction in (16) is a formal specialization of
Sokal--Zeng's theorem, not a new continued fraction claimed independently of
that source.  Neither the source nor a targeted repository/web search states
the specialization in reduced-reflection terminology or connects it with
minimum middles.  The new `proved/agent` content is the minimum-middle bridge
(1), including its joint refinement, and the transferred exact consequences
(3)--(5).  This is a scoped novelty finding, not an exhaustive certification.

## Canonical implications

- Upgrade Claim 55 from the univariate size/`ell_R` equidistribution to the
  joint `(kappa,size)/(records,ell_R)` identity.
- Add its exact bivariate Jacobi fraction, recordwise sign imbalance, and
  Hankel determinant to the present theory map.
- Refine `MIN-CUBE`: a direct two-statistic bijection remains open, but both
  sides now meet in the same record-refined Jacobi history rather than only
  in an unrefined rank polynomial.
