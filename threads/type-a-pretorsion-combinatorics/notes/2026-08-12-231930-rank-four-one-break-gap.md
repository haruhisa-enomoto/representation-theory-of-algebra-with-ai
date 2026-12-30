# The exact rank-four one-break gap and the second-extremal law

Date: 2026-08-12T23:19:30+09:00
Agent: codex
Type: theorem with closed finite certificate and conjectural strengthening
Strand: BIP-I

## Summary

Let `x_1,...,x_(n-1)` be the arrow signs and write

```text
x_i=(-1)^i y_i.
```

Thus the two bipartite orientations are the constant `y`-words.  A
*one-break orientation* has two nonempty constant `y`-blocks of lengths
`L,R`, with `L+R=n-1`, and opposite signs on the two blocks.  Put

```text
D_n(L,R)
 =[q^4]R_I(Q_bip;q)-[q^4]R_I(Q_(L|R);q)
 =F_4(Q_(L|R))-F_4(Q_bip).
```

There is an exact positive formula for every such gap.  Write

```text
L=2a+epsilon,  R=2b+delta,    epsilon,delta in {1,2},
```

where `1` denotes odd length and `2` denotes even length.  Then

```text
D_n(L,R)=(a+1)(b+1)P_(epsilon,delta)(a,b)/240,    (1)
```

and every coefficient of each `P_(epsilon,delta)` is strictly positive.
Consequently every one-break orientation has strictly fewer image-closed
four-subsets than the bipartite orientation.

The formula also has an exact fixed-`n` minimizer.  For `m>=1`, the smallest
one-break gap is

```text
n=2m+2:  m(m+1)(93m^3+537m^2+718m-148)/120,      (2)
n=2m+3:  m(93m^4+855m^3+2765m^2+3285m+1042)/120. (3)
```

In the even case it occurs exactly when the shorter phase has length one;
in the odd case it occurs exactly when the shorter phase has length two,
up to reflection.  Opposition supplies the globally opposite orientations.

More surprisingly, exhaustive substitution in the complete Fourier kernel
shows that these are not merely the nearest one-break orientations: for
every `4<=n<=20` they are exactly the non-bipartite orientations with the
largest rank-four coefficient.  This unrestricted second-extremal statement
is `verified-computationally` in that exact range and is `open` for general
`n`.

The all-rank one-break theorem and minimizer are `proved/agent`; their exact
finite parity-polynomial determination is `verified-computationally` by the
closed certificate below.  The argument is field-independent.

## 1. The four positive polynomials

There are only three displayed polynomials because reflection gives
`P_(2,1)(a,b)=P_(1,2)(b,a)`.  For two odd phases,

```text
P_(1,1)=
 186a^4+575a^3b+1734a^3+820a^2b^2+4275a^2b+4616a^2
 +575ab^3+4275ab^2+9340ab+3664a
 +186b^4+1734b^3+4616b^2+3664b+720.              (4)
```

For an odd phase followed by an even phase,

```text
P_(1,2)=
 186a^4+575a^3b+2184a^3+820a^2b^2+5095a^2b+7906a^2
 +575ab^3+5215ab^2+14420ab+11204a
 +186b^4+2004b^3+7406b^2+10684b+4800.            (5)
```

For two even phases,

```text
P_(2,2)=
 186a^4+575a^3b+2454a^3+820a^2b^2+6035a^2b+11776a^2
 +575ab^3+6035ab^2+20700ab+23504a
 +186b^4+2454b^3+11776b^2+23504b+16080.          (6)
```

All coefficients in (4)--(6) are positive, so (1) proves strict positivity
without an inequality estimate or an asymptotic argument.

## 2. Why the formulas are exact in every rank

Claim 65 writes the rank-four defect as a weighted subsequence statistic of
order at most eight.  On a fixed parity chamber `(epsilon,delta)`, the number
of occurrences of a fixed word `u` in the concatenation of alternating words
of lengths `2a+epsilon` and `2b+delta` is an exact polynomial in `(a,b)` of
total degree at most `|u|`: split an occurrence according to how many of its
letters lie in the first block and use the elementary binomial formulas for
subsequences of a fixed alternating word.  Hence `D_n(L,R)` is an exact
bivariate polynomial of total degree at most eight on each parity chamber.

The certificate evaluates Claim 64's exact integral Fourier kernel on all
points

```text
a,b>=0,  a+b<=8
```

in each of the four chambers.  These 45 points are unisolvent for bivariate
polynomials of total degree at most eight.  Exact interpolation gives (1)
and (4)--(6); the apparent degree drops from eight to six.  The certificate
performs all `180` determining evaluations with integer arithmetic after
scaling the Fourier kernel by `7680`, and checks another `63` values outside
the determining grids.

## 3. Exact minimization at fixed path length

It is enough to omit the common positive factor `1/240` and write

```text
G_(epsilon,delta)(a,b)
 =(a+1)(b+1)P_(epsilon,delta)(a,b).
```

If `n` is even, `n-1` is odd and the two phase lengths have opposite parity.
By reflection, use `G_(1,2)`.  At fixed total length the endpoint with odd
phase length one is `(0,a+b)`.  For `a=c+1`, exact subtraction gives

```text
G_(1,2)(c+1,b)-G_(1,2)(0,b+c+1)=(c+1)Q_oe(b,c),  (7)
```

where `Q_oe` has 25 strictly positive coefficients.  Thus the endpoint is
the unique minimizer up to reflection.

If `n` is odd, both phase lengths have the same parity.  Within the
even--even chamber,

```text
G_(2,2)(c+1,b)-G_(2,2)(0,b+c+1)
 =b(c+1)Q_ee(b,c),                                (8)
```

where `Q_ee` has 20 strictly positive coefficients.  Equality in (8) gives
the two reflected endpoints.  For odd--odd phases, reflection allows
`a=c+1` except in the irrelevant two-arrow case, and comparison with the
even--even endpoint gives a polynomial with 25 strictly positive
coefficients.  Hence the odd--odd chamber is strictly higher.  Substituting
the winning endpoints into (1) yields (2)--(3).

The certificate expands (7)--(8) and the odd--odd comparison symbolically
and checks the stated coefficient positivity exactly.

## 4. The unrestricted second-extremal conjecture

For `4<=n<=20`, the certificate evaluates Claim 64's Fourier polynomial on
all `2^(n-1)` orientation words by an integral Walsh transform.  In every
rank the bipartite pair is the unique minimum of `F_4`.  The next distinct
value is exactly (2) or (3), with phase-break positions

```text
n even:  1 or n-2,
n odd:   2 or n-3.
```

For `n=5` the two odd-rank positions coincide; otherwise reflection and
opposition give four second-extremal orientations.  The exact gaps begin

```text
20,67,209,450,935,1660,2878,4565,7123,10483,
15253,21275,29442,39438,52548,68198,88206.         (9)
```

This suggests the following sharp finite conjecture.

> Among all non-bipartite orientations of `A_n`, the largest coefficient
> `[q^4]R_I` is attained exactly by the endpoint one-break orientations
> described above, and its deficit from the bipartite value is (2) or (3).

This conjecture is strictly stronger than rank-four `BIP-I`: it specifies the
entire first gap and equality class.  It is also numerical in a finite sense;
no limiting regime or approximation is involved.

## 5. Route consequence

The earlier canonical path allocation of every unfavorable quartic or sextic
interaction to adjacent quadratic capacities fails already in `A_10`: at the
central tested edge its exact remaining capacity is `-3207/16`.  The one-break
formulas show what that allocation discards: favorable higher interactions
cancel the unfavorable ones and leave the positive polynomials (4)--(6).
Thus the next proof should retain the complete finite kernel and organize it by
alternating phase boundaries.  The natural next stratum is two and then
arbitrarily many phase breaks, with the second-extremal formula as the sharp
target.

## Evidence

- [`Rank-four one-break gap and second spectrum`](../../../results/type-a-pretorsion-combinatorics/rank_four_one_break_gap_v1.md)
- Machine-readable certificate:
  `rank_four_one_break_gap_v1.json`
- Verification program:
  [`rank_four_one_break_gap.py`](../../../experiments/type-a-pretorsion-combinatorics/rank_four_one_break_gap.py)

## Canonical implications

- Add the exact positive one-break gap formula and its fixed-length minimizer
  as Claim 72.
- Record the unrestricted second-extremal law as open and exactly verified
  through `A_20`.
- Refocus `BIP-I` from allocations that discard favorable higher terms to an
  intact alternating-phase-boundary decomposition of the finite rank-four
  kernel.
