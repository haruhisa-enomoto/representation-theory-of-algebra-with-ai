# A growing real-root window for the D-permutation peak polynomial

Date: 2026-08-12T10:23:39+09:00
Agent: codex
Type: proof and partial conjecture resolution
Strand: EVENT

## Summary

Let

```text
Q_n(x)=F_n(x-1)
      =sum_(sigma in DPerm_[2n])x^a(sigma),
```

where `a(sigma)` is Claim 30's exclusive-antirecord cycle-peak statistic.
Put

```text
H_n=floor(sqrt(n/(100 log(n+1)))).
```

For all sufficiently large `n`, one has the uniform sign law

```text
sign F_n(-s)=(-1)^(s+1)       (1<=s<=2H_n).      (1)
```

Equivalently,

```text
sign Q_n(-k)=(-1)^k           (0<=k<=2H_n-1).    (2)
```

It follows that `Q_n` has a distinct real zero in every interval

```text
(-k,-k+1),       1<=k<=2H_n-1.                  (3)
```

In particular, the number of distinct negative real zeros of `Q_n` is at
least

```text
2 floor(sqrt(n/(100 log(n+1))))-1
 =Omega(sqrt(n/log n)).                           (4)
```

Thus the real-rootedness conjecture in O8 has a proved growing window: the
number of certified real roots tends to infinity.  This does not prove that
all `n` roots are real, nor rank-to-rank interlacing.

The result is `proved/agent`.  The proof is an all-rank uniform consequence
of Claim 28's exact confluent dual-Hahn formula, not a numerical root check.

## 1. Exact input

For an integer `s>=1`, Claim 28 gives

```text
F_n(-s)
 =-sum_(j=1)^floor(s/2)
    C_j delta_j [n delta_j+x_j L_j]x_j^n
  +1_(s odd) C_* h^(2n+2),                       (5)
```

where

```text
C_j=binom(s-1,j-1),
delta_j=s+1-2j,
x_j=j(s+1-j),

L_j=H_(s-j)-H_(j-1)+1/j-1/(s-j+1)-2/delta_j,
```

and, when `s=2h-1`,

```text
C_*=binom(2h-2,h-1).
```

The positive nodes `x_j` strictly increase for
`1<=j<=(s+1)/2`.  The sign law in Claim 28 was previously stated for fixed
`s` as `n` tends to infinity.  The point here is to make its dominance
uniform in a growing range of `s`.

## 2. Uniform elementary bounds

For every index occurring in (5),

```text
|L_j|
 <=H_s+1+1+2
 <=5+log s.                                      (6)
```

Also `delta_j<=s`, `x_j<=(s+1)^2/4`, and the binomial coefficient at the
central index is maximal.  Hence

```text
C_j<=binom(2h-1,h-1)       if s=2h,
C_j<=C_*                   if s=2h-1.            (7)
```

Suppose `h<=H_n`.  For all sufficiently large `n`, equations (6) and the
definition of `H_n` give, uniformly for `s=2h` or `2h-1`,

```text
x_j|L_j|<=n/4.                                  (8)
```

Indeed, `x_j<=4H_n^2` and `5+log(2H_n)<=2log(n+1)` eventually, so the
left side is at most `8n/100`.

## 3. Even negative fugacity

Let `s=2h`.  The largest node in (5) is

```text
X=x_h=h(h+1),
```

and the next one is

```text
x_(h-1)=X-2.                                    (9)
```

The `j=h` summand has `delta_h=1`.  By (8), its bracket is positive and

```text
n+x_hL_h>=3n/4.                                 (10)
```

It therefore contributes negatively with magnitude at least

```text
(3/4) C_h n X^n.                                (11)
```

All remaining summands together have magnitude at most

```text
2 C_h n s^3 (X-2)^n.                            (12)
```

Here (6)--(8) bound each `delta_j[n delta_j+x_jL_j]` by `2ns^2`,
there are at most `s` terms, and (7) bounds their binomial factors.
Furthermore,

```text
((X-2)/X)^n
 <=exp(-2n/X)
 <=exp(-n/h^2)
 <=(n+1)^(-100).                                (13)
```

The ratio of (12) to (11) is therefore eventually smaller than one,
uniformly for `h<=H_n`.  The largest-node term determines the sign:

```text
F_n(-2h)<0.                                     (14)
```

## 4. Odd negative fugacity

Let `s=2h-1`.  The positive central term in (5) is

```text
C_* h^2(h^2)^n.                                 (15)
```

For `h>=2`, the largest node in the negative sum is

```text
x_(h-1)=h^2-1.                                  (16)
```

Exactly as above, the complete negative sum has magnitude at most

```text
2 C_* n s^3(h^2-1)^n.                           (17)
```

After division by (15), this is at most a polynomial factor times

```text
(1-1/h^2)^n<=exp(-n/h^2)<=(n+1)^(-100),         (18)
```

and hence is eventually smaller than the central term, uniformly for
`h<=H_n`.  When `h=1`, the sum in (5) is empty and `F_n(-1)=1` exactly.
Therefore

```text
F_n(-(2h-1))>0.                                 (19)
```

Equations (14) and (19) prove (1).

## 5. Real roots

Since `Q_n(x)=F_n(x-1)`, equation (1) gives (2).  For each
`1<=k<=2H_n-1`, the endpoint values `Q_n(-k)` and `Q_n(-k+1)` are nonzero
and have opposite signs.  The intermediate value theorem supplies a real
zero in `(-k,-k+1)`.  These intervals are disjoint, so the zeros are
distinct, proving (3)--(4).

The coefficient polynomial `Q_n` has nonnegative coefficients and constant
term one, so it has no nonnegative real zero.  The certified zeros are
therefore genuinely part of the conjectured all-negative root set.

## 6. Interpretation and remaining gap

The continuous-dual-Hahn spectrum at a fixed negative fugacity has a unique
largest node, except that at odd fugacity the central node appears as the
separate positive term in (5).  The spectral gaps are exactly `2` in the even
case and `1` in the odd case.  Those fixed gaps, divided by a largest node of
order `s^2`, explain the natural uniform scale `s^2 log n<<n`, and hence the
`sqrt(n/log n)` root window.

The numerical conjecture is much stronger: scratch calculations suggest that
all `n` roots are simple and negative and that consecutive ranks interlace.
The present proof controls only the roots whose unit intervals stay inside
the dominant-negative-spectrum window.  Reaching a linear number of roots,
or all roots, still requires the insertion/parameter-interlacing mechanism
listed in O8 rather than a sharper constant in this argument.

## Canonical implications

1. Add (1)--(4) as a partial real-root theorem for Claim 30's polynomial.
2. Update O8 to distinguish the proved growing root window from the open
   all-rootedness and interlacing assertions.

