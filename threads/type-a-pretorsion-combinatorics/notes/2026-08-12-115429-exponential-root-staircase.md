# Exponential staircase of the extreme pretorsion roots

Date: 2026-08-12T11:54:29+09:00
Agent: codex
Type: proof and numerical-structure theorem
Strand: EAP-ROOT

## Summary

Put

```text
Q_n(x)=D_(n+1)(1,x-1,1).
```

Claim 36 proves that `Q_n` is monic with `n` distinct negative roots.  Write
them as

```text
-lambda_(n,1)<-lambda_(n,2)<...<-lambda_(n,n)<0,
lambda_(n,1)>lambda_(n,2)>...>lambda_(n,n)>0.          (1)
```

For every fixed `r>=1`, the `r`th root from the far left has the asymptotic

```text
lambda_(n,r)
 ~((r+1)^2/r) ((r+1)/r)^n.                            (2)
```

Equivalently, the successive extreme-root scales have exponential bases

```text
2, 3/2, 4/3, 5/4, ... .                               (3)
```

More strongly, if `e_(n,r)=[x^(n-r)]Q_n(x)`, then

```text
product_(j=1)^r lambda_(n,j) ~ e_(n,r)                 (4)
```

for every fixed `r`.  Thus

```text
lambda_(n+1,r)/lambda_(n,r) -> (r+1)/r,
lambda_(n,r+1)/lambda_(n,r) -> 0                       (5)
```

and the second convergence is exponential.  In particular, for every fixed
`R`, there is `N_R` such that

```text
lambda_(n,r)>lambda_(n-1,r)>lambda_(n,r+1)
       for 1<=r<=R and n>=N_R.                         (5a)
```

Thus ordinary consecutive-rank interlacing holds in every fixed window from
the far-left edge.  The most negative root already satisfies the more
explicit estimate

```text
lambda_(n,1)
 =4*2^n-3n-4+O(n(3/2)^n).                             (6)
```

For the pretorsion event polynomial `F_n(y)=Q_n(y+1)`, the corresponding
roots are `-1-lambda_(n,r)`, so the same staircase governs its extreme roots.
That interpretation remains conditional on Claim 1; the theorem for `Q_n`
is unconditional relative to Claims 31 and 36.  The proof below is
`proved/agent`.

## 1. Fixed-defect coefficients are elementary symmetric functions

Factor Claim 36's real-rooted polynomial using (1):

```text
Q_n(x)=product_(j=1)^n (x+lambda_(n,j)).               (7)
```

Therefore

```text
e_(n,r):=[x^(n-r)]Q_n(x)
 =sum_(1<=i_1<...<i_r<=n)
   lambda_(n,i_1)...lambda_(n,i_r).                   (8)
```

Claim 31 gives, for each fixed `r>=0`,

```text
e_(n,r)~c_r(r+1)^n,
c_r=(r+1)(r+1)!,
e_(n,0)=1.                                             (9)
```

The point is that the exponential bases in (9) are consecutive integers.
Their strict log-concavity,

```text
(r+1)(r+3)/(r+2)^2<1,                                 (10)
```

forces each next elementary symmetric function to be carried by one new,
exponentially smaller root.

## 2. Deflation lemma

After deleting the `m` largest magnitudes in (1), let

```text
E_(n,k)^(m)
```

be the `k`th elementary symmetric function of the remaining
`n-m` magnitudes; in particular `E_(n,0)^(m)=1`.  We prove inductively on
every fixed `m` that, for each fixed `k>=0`,

```text
E_(n,k)^(m)~e_(n,m+k)/e_(n,m).                        (11)
```

The assertion for `m=0` is the definition (8).  Suppose it holds at `m`, and
abbreviate

```text
H_k=E_(n,k)^(m),
M=lambda_(n,m+1),
N=n-m.
```

Thus `H_1` is the sum of the remaining magnitudes and `M` is their maximum.
Since `M>=H_1/N` and

```text
H_2>=M(H_1-M),
```

we have

```text
0<=1-M/H_1<=N H_2/H_1^2.                              (12)
```

By (9) and the inductive hypothesis, the last ratio in (12), before the
factor `N`, is asymptotic up to a positive constant to

```text
((m+1)(m+3)/(m+2)^2)^n.                               (13)
```

The base is strictly below one.  Hence the right side of (12) tends to zero,
and

```text
M~H_1~e_(n,m+1)/e_(n,m).                              (14)
```

It remains to propagate (11).  Let `H'_k=E_(n,k)^(m+1)`.  Splitting according
to whether a product uses `M` gives

```text
H_(k+1)=M H'_k+H'_(k+1),
H_(k+2)>=M H'_(k+1).                                  (15)
```

Consequently

```text
0<=H'_(k+1)/H_(k+1)
 <=H_(k+2)/(M H_(k+1)).                               (16)
```

Equations (9), (11), and (14) show that the right side of (16) is
asymptotic up to a positive constant to

```text
((m+1)(m+k+3)/((m+2)(m+k+2)))^n.                     (17)
```

The denominator minus the numerator of the base in (17) is `k+1`, so this
base too is strictly below one.  The second term in the first equation of
(15) is therefore negligible.  Using (14),

```text
H'_k~H_(k+1)/M
    ~e_(n,m+k+1)/e_(n,m+1),                           (18)
```

which is (11) at `m+1`.

## 3. The staircase

Take `m=r-1` and `k=1` in (11)--(14).  Then

```text
lambda_(n,r)~e_(n,r)/e_(n,r-1).                       (19)
```

Substitution of (9) gives

```text
c_r/c_(r-1)=(r+1)^2/r,
(r+1)^n/r^n=((r+1)/r)^n,
```

which proves (2).  Multiplying (19) for `1<=j<=r` telescopes and proves (4).
The two limits in (5) follow immediately; for the second, the exponential
base is

```text
r(r+2)/(r+1)^2=1-1/(r+1)^2<1.                         (20)
```

The first inequality in (5a) follows because
`lambda_(n,r)/lambda_(n-1,r)` tends to `(r+1)/r>1`.  For the second,

```text
lambda_(n-1,r)/lambda_(n,r+1) -> infinity,
```

since its exponential base is the reciprocal of (20), which is greater than
one.  Taking the maximum of the finitely many thresholds proves (5a).

For (6), put `S=e_(n,1)` and `T=e_(n,2)`.  The case `m=0` of (12) gives the
effective bound

```text
0<=S-lambda_(n,1)<=nT/S.                              (21)
```

Claim 31's exact first two fixed-defect formulas say

```text
S=4*2^n-3n-4,
T=18*3^n-16(n+1)2^n+(9n^2+15n-4)/2.                  (22)
```

Thus `T=O(3^n)` and `S` is asymptotic to `4*2^n`; equations (21)--(22) give
(6).

## 4. Interpretation

The fixed-event-defect spectrum of Claim 31 was originally a theorem about
the top coefficient layers of `Q_n`.  Claim 36 turns those same coefficients
into elementary symmetric functions of an actual positive root spectrum.
The result is much more rigid than a largest-root estimate: every fixed root
from the far left selects the ratio of two consecutive integer spectral
bases.  The finite-state bases

```text
1,2,...,r,r+1
```

therefore reappear geometrically as the extreme-root growth ratios

```text
2/1,3/2,...,(r+1)/r.
```

This also shows that no single macroscopic rescaling can retain more than one
fixed extreme root: consecutive extreme magnitudes separate exponentially.

## Canonical implications

- Add the exponential root staircase (2)--(5), combining Claims 31 and 36.
- Record fixed-window consecutive-rank interlacing (5a).
- Record the explicit most-negative-root estimate (6).
- Add the staircase as new leverage for root geometry and consecutive-rank
  questions, without claiming that it proves ordinary interlacing.
