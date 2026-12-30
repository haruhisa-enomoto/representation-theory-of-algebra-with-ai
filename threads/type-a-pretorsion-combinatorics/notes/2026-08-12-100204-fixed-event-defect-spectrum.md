# Fixed event-defect spectrum at the maximal edge

Date: 2026-08-12T10:02:04+09:00
Agent: codex
Type: proof and numerical-structure theorem
Strand: EVENT

## Summary

Let

```text
F_n(y)=D_(n+1)(1,y,1),
Q_n(x)=F_n(x-1)=sum_(j=0)^n q_(n,j)x^j.
```

By Claim 30, `q_(n,j)` counts D-permutations of `[2n]` with exactly `j`
exclusive-antirecord cycle peaks.  Put

```text
p_(n,e)=[y^e]F_n(y),
```

so that, subject to Claim 1's module-category identification, `p_(n,e)`
counts pretorsion theories of equioriented type `A_n` with `e` events.

For each fixed defect `r`, both maximal-edge sequences (for `n>=r`)

```text
q_(n,n-r),       p_(n,n-r)
```

are exponential polynomials with integer spectral bases
`1,2,...,r+1`.  More precisely, each has the form

```text
sum_(j=1)^(r+1) c_(r,j)(n) j^n,
deg_n c_(r,j)<=r+1-j,                            (1)
```

with rational polynomial coefficients.  Equivalently, extend either sequence
by zero for `n<r`.  Both have the same dominant
term

```text
(r+1)(r+1)! (r+1)^n.                            (2)
```

Equivalently, the ordinary generating function in `n` has denominator
dividing

```text
product_(j=1)^(r+1)(1-jt)^(r+2-j),              (3)
```

and has an actual simple pole at `t=1/(r+1)` with the coefficient specified
by (2).  Thus a fixed number of missing events changes the relevant scale
from the factorial total count to a finite integer spectrum.

The first three D-permutation layers are

```text
q_(n,n)   =1,

q_(n,n-1)=4*2^n-3n-4,

q_(n,n-2)=18*3^n-16(n+1)2^n+(9n^2+15n-4)/2,

q_(n,n-3)=96*4^n-(90n+54)3^n
           +(32n^2+32n-44)2^n
           -(9n^3+9n^2-30n-4)/2.               (4)
```

The corresponding pretorsion event layers begin

```text
p_(n,n)   =1,

p_(n,n-1)=4*2^n-2n-4,

p_(n,n-2)=18*3^n-(12n+20)2^n+2n^2+6n+2,

p_(n,n-3)=96*4^n-(72n+90)3^n
           +(18n^2+42n-8)2^n
           -4n^3/3-4n^2+4n/3+2.                (5)
```

The structural theorem and formulas are `proved/agent`.  Their interpretation
for pretorsion theories inherits Claim 1's dependence on the proved/agent
alpha/beta-pair criterion.  The generalized Dumont--Foata recurrence used in
the proof is `proved/literature`.

## 1. A coupled Dumont--Foata family

Introduce the auxiliary one-parameter family

```text
P_n^a(x)=Gamma_(n+1)(a,1,1,x+a-2,1,1).          (6)
```

Here the six arguments are in the order
`(alpha,beta,gamma,bar-alpha,bar-beta,bar-gamma)`.  In particular,

```text
P_n^1(x)=Gamma_(n+1)(1,1,1,x-1,1,1)=Q_n(x).    (7)
```

The generalized Dumont--Foata recurrence specializes to

```text
P_0^a(x)=1,

P_n^a(x)
 =(a+1)(x+a-1)P_(n-1)^(a+1)(x)
  -a(x+a-2)P_(n-1)^a(x).                        (8)
```

Indeed, in the standard recurrence the shifted term has coefficient
`(alpha+bar-gamma)(beta+bar-alpha)`, which becomes
`(a+1)(x+a-1)`, and the unshifted coefficient becomes `-a(x+a-2)`.
The recurrence and conventions are in Josuat-Verges, *Generalized
Dumont--Foata polynomials and alternative tableaux*, arXiv:1005.4007v2,
TeX lines 148--160; the equivalent six-parameter form is in Gessel--Zeng,
*Moments of orthogonal polynomials and exponential generating functions*,
arXiv:2107.00255v3, TeX lines 876--891.

It follows inductively from (8) that `P_n^a` is monic of degree `n` in `x`.
For `0<=r<=n`, set

```text
C_(n,r)(a)=[x^(n-r)]P_n^a(x),                   (9)
```

and put `C_(n,r)=0` for `r>n`.  Then `q_(n,n-r)=C_(n,r)(1)`.

## 2. The finite transfer and its integer spectrum

Define two operators on polynomials in `a` by

```text
(Lf)(a)=(a+1)f(a+1)-af(a),

(Kf)(a)=(a^2-1)f(a+1)-a(a-2)f(a).              (10)
```

Taking the coefficient in (9) on both sides of (8) gives the triangular
defect recurrence

```text
C_(n,r)=L C_(n-1,r)+K C_(n-1,r-1).             (11)
```

Let `V_r` be the polynomials in `a` of degree at most `r`.  Directly from
(10),

```text
L(V_r) subseteq V_r,       K(V_(r-1)) subseteq V_r.   (12)
```

Since `C_(0,0)=1`, (11)--(12) show by induction that
`C_(n,r) in V_r`.

Fix `r` and evolve the finite state

```text
(C_(n,0),C_(n,1),...,C_(n,r))
   in W_r=V_0 direct-sum V_1 direct-sum ... direct-sum V_r.  (13)
```

The transfer on `W_r` is block lower bidiagonal: its diagonal block on
`V_h` is `L`, and its only other nonzero block is `K:V_(h-1)->V_h`.
In the monomial basis,

```text
L(a^d)=(a+1)^(d+1)-a^(d+1)
      =(d+1)a^d+(lower degree).                 (14)
```

Thus `L` on `V_h` is triangular with diagonal `1,2,...,h+1`.  The
characteristic polynomial of the complete transfer (13) is therefore

```text
chi_r(z)
 =product_(h=0)^r product_(j=1)^(h+1)(z-j)
 =product_(j=1)^(r+1)(z-j)^(r+2-j).             (15)
```

Cayley--Hamilton now proves that every coordinate of (13), and hence
`C_(n,r)(a)` and `q_(n,n-r)`, is annihilated by `chi_r(E)`, where `E` is
the forward shift in `n`.  This proves (1) and (3) for `q`.

## 3. The dominant eigenterm and a Stirling refinement

There is a useful exact refinement.  Let

```text
z_(n,r)=[a^r]C_(n,r)(a).
```

The leading terms in (10) are

```text
[a^r]Lf=(r+1)[a^r]f             for f in V_r,
[a^r]Kf=(r+1)[a^(r-1)]f         for f in V_(r-1).
```

Hence

```text
z_(n,r)=(r+1)(z_(n-1,r)+z_(n-1,r-1)),
z_(n,0)=1,
```

so the Stirling recurrence gives the exact formula

```text
z_(n,r)=(r+1)! S(n+1,r+1),                      (16)
```

where `S(n,k)` is a Stirling number of the second kind.

The eigenpolynomial of `L` with eigenvalue `r+1` is

```text
(a+1)^bar_r=(a+1)(a+2)...(a+r),
```

because

```text
L((a+1)^bar_r)
 =(a+1)^bar_(r+1)-a^bar_(r+1)
 =(r+1)(a+1)^bar_r.                             (17)
```

The eigenvalue `r+1` occurs only once in (15).  Formula (16), together
with the standard inclusion--exclusion formula for `S(n+1,r+1)`, says that
the coefficient of `(r+1)^n` in the leading `a^r` coefficient is `r+1`.
Equations (16)--(17) therefore determine the complete top eigenterm:

```text
C_(n,r)(a)
 =(r+1)(a+1)^bar_r (r+1)^n
  +sum_(j=1)^r c_(r,j)(a,n)j^n,                 (18)
```

with the degree bounds from (1).  Setting `a=1` gives (2) for `q`, since
`(2)^bar_r=(r+1)!`.

## 4. Passing from distinguished peaks to pretorsion events

Since `F_n(y)=Q_n(y+1)`, the binomial transform is

```text
p_(n,n-r)
 =sum_(s=0)^r binom(n-s,r-s) q_(n,n-s).         (19)
```

For fixed `r`, multiplication of the defect-`s` formula by the polynomial
`binom(n-s,r-s)` raises the degree at the spectral base `j` by at most
`r-s`.  The bound in (1) consequently remains

```text
(s+1-j)+(r-s)=r+1-j.
```

Only the term `s=r` contains the largest base `r+1`, so (18) also proves
the same dominant term (2) for `p`.  This proves (1)--(3) in both models.

## 5. The first exact layers

Write

```text
P_n^a(x)=x^n+A_n(a)x^(n-1)+B_n(a)x^(n-2)+...
```

Coefficient extraction in (8) gives

```text
A_n(a)=L A_(n-1)(a)+2a-1,
A_0=0,
```

and hence

```text
A_n(a)=2(2^n-1)a+2^(n+1)-3n-2.                 (20)
```

For the next coefficient, put

```text
B_n(a)=c_n a^2+d_n a+e_n.
```

Using (20) in (11) yields

```text
c_n=3c_(n-1)+3(2^n-2),

d_n=2d_(n-1)+3^(n+1)-8*2^n-6n+13,

e_n=e_(n-1)+4*3^n-(8n+10)2^(n-1)+9n-3,
```

with zero initial values.  Summation gives

```text
c_n=3^(n+1)-6*2^n+3,

d_n=9*3^n-(8n+8)2^n+6n-1,

e_n=6*3^n-(8n+2)2^n+(9n^2+3n-8)/2.            (21)
```

Setting `a=1` in (20)--(21) proves the first two nontrivial formulas in
(4).  One further use of the same finite transfer gives the defect-three
formula displayed there.  Finally, applying (19) gives (5).

The statistic in Claim 30 has at most `n` distinguished peaks because a
cycle peak of a D-permutation must have even index.  The adjacent
transposition permutation

```text
(1 2)(3 4)...(2n-1 2n)
```

has all `n` even indices as exclusive-antirecord cycle peaks.  The monicity
of `Q_n`, or equivalently the first formula in (4), therefore shows that it
is the unique maximizer.  Conditional on Claim 1, (5) likewise shows that
there is a unique pretorsion theory with the maximal number `n` of events.

## 6. Literature boundary and interpretation

The six-variable recurrence (8) is classical, and Carlitz's earlier paper
*Explicit formulas for the Dumont--Foata polynomial*, Discrete Math. 30
(1980), 211--225, doi:10.1016/0012-365X(80)90228-9, develops explicit
formulas for the original three-variable Dumont--Foata family.  The local
catalog and source search, supplemented by a targeted web search for
Dumont--Foata leading coefficients and exclusive-antirecord cycle peaks,
found no fixed-maximal-defect theorem with spectrum (15), no Stirling
identity (16) for this coupled six-parameter slice, and no formulas (4)--(5).
This is a scoped novelty check, not a proof of absence from the literature.

The theorem is numerically different from the negative-integral event
spectrum in Claims 27--28.  There the event variable is specialized and the
rank sequence collapses to quadratic spectral nodes.  Here the event degree
approaches its maximum with fixed defect, and the coefficient sequence
collapses to the consecutive integer spectrum `1,...,r+1`.

## Canonical implications

1. Add the fixed-defect spectral theorem (1)--(3), the Stirling refinement
   (16), and the first exact layers (4)--(5) as a new durable claim.
2. Record that the maximal D-permutation statistic and maximal pretorsion
   event level are unique.
