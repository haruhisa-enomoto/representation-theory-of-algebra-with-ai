# The D-transition determinant and signed derangement collapse

Date: 2026-08-12T11:04:03+09:00
Agent: codex
Type: proof and literature synthesis
Strand: EAP-ROOT

## Summary

Let `M_n=(m_(ij))_(1<=i,j<=2n)` be the zero-diagonal matrix of allowed
nonfixed arrows in a D-permutation:

```text
m_(ij)=1  if i is odd and i<j,
m_(ij)=1  if i is even and i>j,
m_(ij)=0  otherwise.                                      (1)
```

For `Z=diag(z_1,...,z_(2n))`, Claim 34's nontrivial-cycle polynomial has
the exact formal coefficient representation

```text
Q_n(x)=[z_1...z_(2n)]
 exp(z_1+...+z_(2n)) det(I-ZM_n)^(-x).                    (2)
```

This is the cycle-exponential/MacMahon form of the hidden event polynomial:
the exponential chooses fixed points, while the determinant supplies a set
of nontrivial cycles marked by `x`.

In fact the full multivariate determinant collapses to a squarefree `0/-1`
polynomial.  Put `a_i=z_(2i-1)` and `b_i=z_(2i)`, and write
`a_I=product_(i in I)a_i`, and similarly for `b_J`.  Then

```text
det(I-ZM_n)
 =1-sum_(nonempty I,J subseteq [n], max I<=min J)a_I b_J. (3)
```

Thus every surviving nonempty support contains both parities, and the odd
pair-indices all lie weakly to the left of the even pair-indices.  After
retaining only vertex parity, put

```text
Z_(u,v)=diag(u,v,u,v,...,u,v).
```

Then

```text
det(I-Z_(u,v)M_n)
 =[u(1+v)^(n+1)-v(1+u)^(n+1)]/(u-v)                     (4)

 =1-sum_(a,b>=1, a+b<=n+1) binom(n+1,a+b)u^a v^b.
```

The value at `u=v=q` is the polynomial limit

```text
det(I-qM_n)=(1+q)^n(1-nq).                              (5)
```

Hence `M_n` has characteristic polynomial

```text
t^(n-1)(t+1)^n(t-n).                                    (6)
```

Equation (3) is a complete support-by-support signed cancellation theorem.
If

```text
S={2i-1:i in I} union {2j:j in J},
```

then the total `(-1)^number-of-cycles` weight of D-derangements on `S` is
`-1` when `I,J` are nonempty and `max I<=min J`, and is zero otherwise.
Consequently, if a subset has `a` odd and `b` even vertices, then the total
weight summed over all such subsets is

```text
-binom(n+1,a+b)   if a,b>=1 and a+b<=n+1,
0                 otherwise.                            (7)
```

In particular the answer depends only on `a+b`, not on the parity split.
The one-variable total on all `r`-subsets is

```text
-(r-1)binom(n+1,r)  for 2<=r<=n+1,
0                   for r>n+1.                          (8)
```

Finally, (2) and (5) give the one-line evaluation

```text
Q_n(-1)=(1-n)2^n,                                       (9)
```

recovering the first confluent negative-fugacity formula of Claim 28 by a
finite determinant rather than continuous-dual-Hahn spectral analysis.

There is also a positive consequence of the `0/-1` collapse.  Let `H_n` be
the hypergraph on the formal vertices `a_1,...,a_n,b_1,...,b_n` whose edges
are the monomials `a_Ib_J` in (3), and let `A_(n,k)` be its number of
`k`-edge matchings.  Then

```text
Q_n(x)=sum_(k=0)^n A_(n,k) (x)^overline(k),              (10)
```

where `(x)^overline(k)=x(x+1)...(x+k-1)`.  This exposes a new positive
integer array beneath the ordinary nontrivial-cycle distribution.

## 1. The ID-forest form

Lazar--Wachs define an increasing--decreasing (ID) tree by rooting at its
largest vertex and requiring every internal odd vertex to be smaller than
all its descendants, with even children, and every internal even vertex to
be larger than all its descendants, with odd children.  An ID forest is a
forest of such trees.

Their support-preserving bijection sends every ID tree on a finite subset
`B` to a D-cycle on `B`, and therefore sends ID forests to D-permutations
while preserving the partition into component/cycle supports.  Consequently
Claim 34 also gives

```text
Q_n(x)=sum_(F in IDForest_[2n]) x^ntcomp(F),             (11)
```

where `ntcomp(F)` is the number of components having at least two vertices.
Equivalently, if `c(B)` is the number of ID trees, or D-cycles, on `B`, then

```text
Q_A(x)
 =sum_(pi) x^#{nonsingleton blocks of pi}
          product_(B nonsingleton block of pi)c(B),      (12)
```

where the sum is over set partitions whose nonsingleton blocks have odd
minimum and even maximum.  In particular, for any chosen `m in A`,

```text
Q_A(x)=Q_(A\{m})(x)
 +x sum_(B subseteq A, m in B, |B|>1)c(B)Q_(A\B)(x).    (13)
```

This is an exact cycle/component insertion recurrence, although its kernel
`c(B)` is not a product in the support data.

The source boundary is Lazar--Wachs, *The Homogenized Linial Arrangement and
Genocchi Numbers*, arXiv:1910.07651, Definition 3.3, Theorems 3.5 and 4.6,
and Corollary 4.8.  Their Theorem 3.5 also identifies ID forests with NBC
forests of the associated Ferrers graph.  Thus (11) is equally an NBC-forest
polynomial that ignores isolated components.

## 2. The cycle-exponential determinant

For a square matrix `H`, the formal identity

```text
-log det(I-H)=sum_(r>=1) tr(H^r)/r                      (14)
```

enumerates directed cycles: `tr(H^r)` marks a starting point on a directed
closed walk, and division by `r` forgets it.  In squarefree coefficients,
all vertices of such a cycle are distinct.

Apply (14) to `H=ZM_n`, multiply by `x`, and exponentiate.  The factor

```text
det(I-ZM_n)^(-x)
```

therefore enumerates disjoint nontrivial directed cycles allowed by (1),
with weight `x` for every cycle.  Since `M_n` has zero diagonal, no fixed
cycle occurs.  The factor `exp(sum_i z_i)` independently fills any unused
vertex as a fixed point.  Extracting the squarefree coefficient
`z_1...z_(2n)` produces precisely all D-permutations, with fixed cycles of
weight one and nontrivial cycles of weight `x`.  Claim 34 now proves (2).

This is also the squarefree case of the alpha-MacMahon master theorem, but
the elementary formal argument above proves exactly the case used here.

## 3. Rank compression of the D-transition matrix

For `0<=k<=n`, define a column vector `c_k` of length `2n` by

```text
(c_k)_(2i-1)=1_(i<=k),
(c_k)_(2i)  =1_(i>k).                                  (15)
```

Column `j` of `M_n` is `c_(floor(j/2))`.  Indeed, a possible predecessor of
`j` is an odd vertex below `j` or an even vertex above `j`.  Hence

```text
M_n=C R,                                                (16)
```

where `C` has columns `c_0,...,c_n`, and column `j` of `R` is the coordinate
vector indexed by `floor(j/2)`.  This already shows `rank M_n<=n+1`.

Sylvester's determinant identity gives

```text
det(I_(2n)-ZCR)=det(I_(n+1)-RZC).                       (17)
```

Index the latter matrix by `0,...,n`.  Directly from (15), the matrix
`I-RZC` has diagonal entries one; row `i` has entry `-b_i` left of the
diagonal when `i>=1`, and entry `-a_(i+1)` right of the diagonal when
`i<=n-1`.

For `j=n,n-1,...,1`, replace column `j` by column `j` minus column `j-1`.
Column zero is

```text
(1,-b_1,...,-b_n)^T,
```

whereas column `j>=1` now has only two nonzero entries: `-(1+a_j)` in row
`j-1` and `1+b_j` in row `j`.  Expanding along column zero leaves a unique
term for each possible chosen row and gives

```text
det(I-ZM_n)
 =product_(j=1)^n(1+b_j)
  -sum_(k=1)^n b_k product_(j=1)^k(1+a_j)
                      product_(j=k+1)^n(1+b_j).         (18)
```

To extract a monomial `a_Ib_J`, first suppose `I` is nonempty.  It occurs in
exactly one summand of (18), namely `k=min J`, precisely when `J` is nonempty
and `max I<=min J`; its coefficient is then `-1`.  If `I` is empty and `J`
is nonempty, the same unique negative term cancels its occurrence in the
first product.  The constant term remains one.  This proves (3).

Now set all `a_i=u` and all `b_i=v`.  For `a,b>=1`, the coefficient of
`-u^av^b` in (3) is

```text
sum_(k=1)^n binom(k,a)binom(n-k,b-1)=binom(n+1,a+b),    (19)
```

by Vandermonde's convolution.  This proves the second line of (4).  Summing
it as a divided difference proves the first line of (4).

Alternatively, after parity specialization `I-RZ_(u,v)C` has entry `-v`
below the diagonal and `-u` above it.  Subtract row `i-1` from row `i`,
working from bottom to top.  Every new row after the first has only two
nonzero entries,

```text
-(1+v),  1+u.
```

Expansion of this lower-bidiagonal border determinant gives

```text
det(I-K)
 =(1+u)^n-u sum_(j=0)^(n-1)(1+u)^j(1+v)^(n-j).         (20)
```

which is the same formula (4).  Taking the limit `v->u=q` proves (5).
Replacing `q` by `1/t` in (5), and multiplying by `t^(2n)`, proves (6).
In particular the rank bound in (16) is sharp for `n>=1`.

## 4. Signed D-derangements

For `S subseteq [2n]`, let `DDer(S)` denote the fixed-point-free
D-permutations of `S`, with the inherited parity and order.  In the ordinary
determinant expansion, choosing a nonidentity entry in precisely the rows
`S` gives

```text
[z_S]det(I-ZM_n)
 =sum_(sigma in DDer(S))(-1)^cyc(sigma).                (21)
```

Indeed, the `|S|` minus signs from `-ZM_n` multiply the permutation sign
`(-1)^(|S|-cyc(sigma))`, leaving `(-1)^cyc(sigma)`.

Coefficient comparison between (3) and (21) proves the support-by-support
cancellation theorem.  Summing over supports of parity sizes `a,b`, using
(19), proves (7).  Summing (7) over `a+b=r` gives (8), or equivalently one
may compare with (5).

For `x=-1`, equation (2) contains `det(I-ZM_n)` to the first power.  This
determinant is multiaffine in the `z_i`.  For every multiaffine polynomial
`P`,

```text
[z_1...z_(2n)] exp(sum_i z_i)P(z)=P(1,...,1).           (22)
```

Equations (2), (5), and (22) prove (9).

## 5. The separated-block matching expansion

Write

```text
S_n=sum_(nonempty I,J subseteq [n], max I<=min J)a_Ib_J,
```

so that (3) says `det(I-ZM_n)=1-S_n`.  The binomial series gives

```text
(1-S_n)^(-x)=sum_(k>=0)(x)^overline(k) S_n^k/k!.        (23)
```

In a squarefree coefficient of `S_n^k`, the `k` selected supports must be
pairwise disjoint.  Conversely, every unordered collection of `k` disjoint
supports occurs in all `k!` orders, cancelling the denominator in (23).
The exponential in (2) supplies each unused vertex as a singleton with
coefficient one.  Hence squarefree coefficient extraction proves (10).

For orientation, the first rows of the matching array are

```text
n=0: 1
n=1: 1, 1
n=2: 1, 5, 1
n=3: 1, 17, 16, 1
n=4: 1, 49, 141, 42, 1.
```

In particular

```text
A_(n,1)=sum_(r=2)^(n+1)(r-1)binom(n+1,r)
       =(n-1)2^n+1.                                    (24)
```

This array is not merely the ordinary coefficient array of `Q_n`: it is the
positive change of basis naturally forced by the determinant cancellation.

## 6. Root-theoretic boundary of the determinant argument

Equations (2)--(6) expose far more linear algebra than the T-fraction alone:
the transition matrix has only three eigenvalues, and the event polynomial
is a squarefree coefficient of a determinant power.  They do not by
themselves prove real-rootedness in `x`.  The extraction in (2) is a full
polarization, not the diagonal specialization `z_i=q`, and `x` occurs as a
determinant exponent rather than a stable matrix variable.  The monotone
column permanent theorem proves stability in board variables for each fixed
positive alpha; it does not automatically give real-rootedness in the alpha
parameter.

At this stage the sharpened routes are therefore:

1. prove that the squarefree coefficient sequence in the determinant power
   forms an interlacing family in `x`;
2. exploit the ID-component recurrence (13) and total positivity of the
   D-cycle kernel;
3. study the separated-block hypergraph matching array in (10), whose
   rising-factorial transform is exactly `Q_n`.

Claim 36 subsequently completes route 3: a stable two-state transfer proves
that the separated-block matching polynomial is real-rooted, and Fisk's
rising-factorial theorem then proves that `Q_n` is real-rooted with root mesh
at least one.  Thus the caveat above remains the exact boundary of the
determinant argument, not an open status for `Q_n`.

## Canonical implications

- Add the ID/NBC nontrivial-component model (11), the determinant master
  formula (2), and the full multivariate and parity determinant collapses
  (3)--(6).
- Add the supportwise and aggregated signed cancellations (7)--(8), the
  separated-block matching expansion (10), and determinant proof (9) of
  Claim 28's first negative evaluation.
- Supply the separated-block matching kernel used by Claim 36 to resolve the
  real-rootedness part of O8.
