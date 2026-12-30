# The interval-clique decomposition of the rank-four quadratic energy

Date: 2026-08-12T21:36:58+09:00
Agent: codex
Type: theorem
Strand: BIP-I

## Summary

Claim 64 writes the rank-four defect as

```text
F_4(x)=c_n+Q_2(x)-Q_4(x)+Q_6(x),
Q_2(x)=sum_(i<j)A_(i,j)x_i x_j,
```

with every `A_(i,j)>0`.  There is a stronger positivity hidden in this
quadratic kernel.  Put `N=n-1`.  There are strictly positive numbers
`lambda_(a,b)`, one for every arrow interval `[a,b]` with `a<b`, such that

```text
A_(i,j)=sum_(a<=i<j<=b)lambda_(a,b).              (1)
```

Consequently

```text
Q_2(x)=1/2 sum_(a<b)lambda_(a,b)
       ((sum_(k=a)^b x_k)^2-(b-a+1)).             (2)
```

Every sign sum on an interval of length `L` has absolute value at least
`L mod 2`, and an alternating word attains that minimum simultaneously on
every interval.  Hence the two alternating arrow words uniquely minimize
`Q_2` for every `n>=3`.

Thus the bipartite extremum is already rigid in the quadratic part of the
rank-four orientation energy.  The remaining `BIP-I` problem is precisely to
show that the quartic--sextic remainder cannot overcome this interval-balancing
gap.  The theorem and its proof are `proved/agent` and field-independent.

## 1. Moebius inversion on arrow intervals

For `1<=i<j<=N`, use Claim 64's gap coordinates

```text
p=i-1,       e=j-i-1,       q=N-j.
```

Then

```text
A_(i,j)=(p+1)(q+1)P_2(p,e,q)/7680,               (3)
```

where `P_2` is the explicit polynomial in Claim 64.  Extend `A_(i,j)` by
zero when `i=0` or `j=N+1`, and define the interval-incidence Moebius
inverse

```text
lambda_(a,b)=A_(a,b)-A_(a-1,b)-A_(a,b+1)+A_(a-1,b+1).  (4)
```

Telescoping (4) gives (1).  Direct substitution of (3) in (4) gives

```text
lambda_(a,b)=H(p,e,q)/768,                        (5)
```

where now `(p,e,q)=(a-1,b-a-1,N-b)`.  To display the positivity economically,
put

```text
s=p+q,       t=pq.
```

Then `H=H_4+H_3+H_2+H_1+1152`, with homogeneous parts

```text
H_4=39e^4-72e^3s+120e^2s^2+192e^2t
     -64es^3-96est+68s^4+112s^2t-80t^2,

H_3=174e^3+384e^2s-24es^2+744s^3+288st,

H_2=741e^2+1192es+2380s^2+400t,

H_1=1158e+3336s.                                 (6)
```

Equations (4)--(6) are polynomial identities obtained by expansion; no
interpolation or bounded-rank inference is involved.

## 2. Positivity of the interval coefficients

Since `p,q>=0`, one has

```text
0<=t<=s^2/4.                                      (7)
```

For fixed `e,s`, the expression `H_4` is a concave quadratic in `t`.
Its minimum on (7) is therefore attained at an endpoint.  If `s>0` and
`u=e/s`, the two endpoint values divided by `s^4` are

```text
f_0(u)=39u^4-72u^3+120u^2-64u+68,
f_1(u)=39u^4-72u^3+168u^2-88u+91.                (8)
```

They admit the decompositions

```text
f_0(u)=u^2(39u^2-72u+34)+(86u^2-64u+68),
f_1(u)=u^2(39u^2-72u+34)+(134u^2-88u+91).        (9)
```

All three quadratics in (9) are strictly positive on the real line: their
discriminants are negative and their leading coefficients are positive.
The case `s=0` is immediate.  Thus `H_4>=0`.

Likewise, for `s>0`, writing `z=t/s^2>=0` gives

```text
H_3/s^3
 =174u^3+(384u^2-24u+1)+743+288z>0,              (10)
```

because `384u^2-24u+1` has negative discriminant.  Again `s=0` is
immediate.  The formulas for `H_2` and `H_1` in (6) have nonnegative
coefficients in `e,s,t`.  Finally the constant term is `1152`.  Therefore

```text
H(p,e,q)>0
```

for all nonnegative integers `p,e,q`, proving `lambda_(a,b)>0`.

## 3. Strict bipartite minimization of the quadratic part

Substitute (1) into `Q_2` and exchange the two finite sums:

```text
Q_2(x)
 =sum_(a<b)lambda_(a,b)sum_(a<=i<j<=b)x_i x_j
 =1/2 sum_(a<b)lambda_(a,b)
    ((sum_(k=a)^b x_k)^2-(b-a+1)).
```

For `L=b-a+1` signs, the square of their sum is at least zero when `L` is
even and at least one when `L` is odd.  An alternating word realizes these
lower bounds on every interval simultaneously, so it minimizes every
summand in (2).

If equality holds globally, then it holds for each length-two interval
because every `lambda_(a,a+1)` is positive.  Hence

```text
x_(a+1)=-x_a
```

for every `a`.  Thus equality holds only for the two globally opposite
alternating words.  This proves the asserted strict minimum.

## Canonical implications

- Add the positive interval-clique decomposition (1)--(2) and strict
  bipartite minimum of the quadratic rank-four energy as Claim 67.
- Refine the remaining degree-four `BIP-I` target to domination of the
  quartic--sextic remainder by the explicit interval-balancing capacity in
  (2).

