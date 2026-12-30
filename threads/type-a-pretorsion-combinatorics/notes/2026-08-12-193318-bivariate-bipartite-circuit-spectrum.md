# The bivariate bipartite image-circuit spectrum

Date: 2026-08-12T19:33:18+09:00
Agent: codex
Type: theorem
Strand: ORI-CIRCUIT / BIP-I

## Summary

Let `C_n(z)` be the rooted image-circuit polynomial of either alternating
orientation of `A_n`, as classified in Claim 60:

```text
C_n(z)=sum_(rooted image circuits (S,J))z^|S|.
```

This note determines the complete bivariate series

```text
C(t,z)=sum_(n>=0)C_n(z)t^n                         (1)
```

as a rational function.  Put

```text
P(t,z)=1+z^2+(z^2+z-2)t-(z^2+3z+1)t^2
       +(-z^2+z+4)t^3+(z^2+3z-1)t^4
       -2(z+1)t^5+t^6.                            (2)
```

Then

```text
C(t,z)=t^4z^2 P(t,z)
 /{(1-t)^5(1+t)
   (1-(z+2)t+t^2)(1-(z+2)t^2+t^4)}.               (3)
```

Thus the entire two-parameter circuit census satisfies an order-twelve
recurrence in the path rank.  More surprisingly, for every fixed circuit
size `k>=2`, the column

```text
c_(n,k)=[z^k]C_n(z)
```

is an exact parity quasipolynomial:

```text
c_(n,k)=P_k(n)+(-1)^n Q_k(n),                      (4)
deg P_k=2k,       deg Q_k=2k-4.                    (5)
```

Equivalently, its ordinary generating function has exact reduced
denominator

```text
(1-t)^(2k+1)(1+t)^(2k-3).                         (6)
```

This is a finite exact law, not an asymptotic statement.  The first three
columns have particularly short rational functions, and the entire
four-premise column has explicit parity-polynomial formulas in Section 5.

All statements are `proved/agent` and field-independent through Claim 60.

## 1. Alternating-subsequence polynomials

For `m>=0`, define

```text
A_m(z)=sum_(r>=0)binom(m+r,2r)z^r.                 (7)
```

Claim 60, equation (18), says that for an alternating internal word of
length `e` beginning with `L`, the two stem-subsequence polynomials are

```text
e=2m:     X_e=A_m,       Y_e=A_(m-1),
e=2m+1:   X_e=Y_e=A_m,                          (8)
```

where `X` counts `(LR)^r`, `Y` counts `(RL)^r`, and `A_(-1)=1` for the
empty even word.  When the word begins with `R`, interchange `X` and `Y`.

Summing the binomial coefficients in (7) gives

```text
A(s):=sum_(m>=0)A_m(z)s^m
     =(1-s)/{1-(z+2)s+s^2}.                        (9)
```

Indeed, writing `m=q+r`,

```text
sum_(m,r)binom(m+r,2r)z^r s^m
 =sum_(q,r)binom(q+2r,2r)(zs)^r s^q
 ={1/(1-s)}/{1-zs/(1-s)^2}.
```

In particular, the `A_m` satisfy

```text
A_m=(z+2)A_(m-1)-A_(m-2).                         (10)
```

## 2. Square and adjacent-product series

Let

```text
Delta(s,z)=(1-s){1-(z^2+4z+2)s+s^2}.              (11)
```

The symmetric square of recurrence (10) gives

```text
sum_(m>=0)A_m(z)^2s^m
 ={1-2(z+1)s+s^2}/Delta(s,z),                      (12)

sum_(m>=0)A_m(z)A_(m-1)(z)s^m
 ={1-(z^2+3z+2)s+(z+1)s^2}/Delta(s,z).            (13)
```

Here the second series uses `A_(-1)=1`.  To verify the numerators, the
common denominator is the characteristic polynomial with roots
`1,lambda^2,lambda^(-2)`, where
`lambda+lambda^(-1)=z+2`; matching the coefficients at `m=0,1,2` gives
(12)--(13).

Set `s=t^2`.  The internal series needed for Claim 60's product are now

```text
E_A=A(t^2),                  E_B=1+t^2A(t^2),
O=tA(t^2),

E_product=sum_(m>=0)A_m A_(m-1)t^(2m),
O_product=t sum_(m>=0)A_m^2t^(2m).                 (14)
```

The first line gives the two factors for an even internal interval and the
common factor for an odd one; the second line gives their products.

## 3. Boundary-parity summation

Write a root as

```text
[a,b],       p=a-1,       e=b-a,       q=n-b,
n=p+e+q+1.                                        (15)
```

Choose the alternating word beginning with `L`.  Its internal word starts
with `L` exactly when `p` is even.  Claim 60's four boundary lift factors
become

```text
left q-factor  =p+1 if p is odd,       else 1,
left s-factor  =p+1 if p is even,      else 1,

right q-factor =q+1 if p+e is odd,     else 1,
right s-factor =q+1 if p+e is even,    else 1.      (16)
```

Let

```text
P_0=1/(1-t^2),       P_1=t/(1-t^2),
U_epsilon=P_epsilon+tP_epsilon'.                  (17)
```

Thus `P_epsilon` sums a gap of parity `epsilon`, while `U_epsilon`
weights it by its length plus one.  For each of the four parity pairs
`(p mod 2,e mod 2)`, substitute (14) into

```text
z^2{alpha_q alpha_s XY-alpha_q Y-alpha_s X+1},    (18)
```

use `1/(1-t)` or `1/(1-t)^2` for the unweighted or weighted right gap,
and multiply by the rank shift `t`.  This is a sum of four rational
expressions.  Substitution of (9), (12), and (13), followed by collection,
gives exactly (3).

This also proves that the denominator in (3) has its stated meaning:

```text
(1-t)^5(1+t)
```

comes from the two exterior gaps and their linear weights;
`1-(z+2)t+t^2` is the alternating-subsequence recurrence (10); and
`1-(z+2)t^2+t^4` is its parity-doubled copy.  Direct factorization shows
that numerator and denominator are relatively prime over `Q(z)`.

## 4. Polynomial recurrence in rank

Equation (3) is equivalent to

```text
D(t,z)C(t,z)=t^4z^2P(t,z),                         (19)

D(t,z)=(1-t)^5(1+t)
       {1-(z+2)t+t^2}{1-(z+2)t^2+t^4}.
```

Consequently `C_n(z)` satisfies, from rank twelve onward, the homogeneous
order-twelve recurrence with characteristic polynomial

```text
(x-1)^5(x+1)
{x^2-(z+2)x+1}{x^4-(z+2)x^2+1}.                  (20)
```

At special values of `z` factors can cancel.  At `z=1`, (3) reduces to
Claim 60's order-ten total-circuit generating function; this is the precise
source of its two Fibonacci/Lucas quadratic factors.

## 5. Fixed circuit size: exact parity quasipolynomials

Put

```text
P(t,z)=P_0(t)+zP_1(t)+z^2P_2(t).
```

The three numerator pieces factor as

```text
P_0=(1-t)^4(1+t)^2,
P_1=-t(1-t)^2(1+t)(2t-1),
P_2=t^4-t^3-t^2+t+1.                              (21)
```

Also

```text
1/{1-(z+2)t+t^2}
 =sum_(r>=0) z^r t^r/(1-t)^(2r+2),

1/{1-(z+2)t^2+t^4}
 =sum_(s>=0) z^s t^(2s)/(1-t^2)^(2s+2).           (22)
```

Extracting `z^k` from (3), equations (21)--(22) show that every summand has
the same pole order `2k+1` at `t=1`, while the unique largest pole at
`t=-1` has order `2k-3`.  Neither leading residue vanishes: at `t=1` the
scaled residue is

```text
(1/2)sum_(s=0)^(k-2)4^(-s)
 -(1/4)sum_(s=0)^(k-3)4^(-s)
 +(1/8)sum_(s=0)^(k-4)4^(-s)>0,                  (23)
```

with an empty sum zero; at `t=-1` the leading term is the unique
`P_0,r=0,s=k-2` contribution.  Therefore the reduced denominator is exactly
(6).  Partial fractions prove (4)--(5).

The first three column generating functions are

```text
sum_n c_(n,2)t^n
 =t^4/{(1-t)^5(1+t)},

sum_n c_(n,3)t^n
 =t^5(2+2t-t^2)/{(1-t)^7(1+t)^3},

sum_n c_(n,4)t^n
 =t^4(1+3t+4t^2+5t^3+3t^4-t^5)
  /{(1-t)^9(1+t)^5}.                              (24)
```

The binary column is Claim 58's bipartite defect.  For the first genuinely
new all-rank column, coefficient extraction gives

```text
c_(2m,4)=
 m(m-1)(m+1)(m+2)
 (5m^4+6m^3-21m^2+30m-34)/1680,

c_(2m+1,4)=
 m(m-1)(m+1)(m+2)
 (5m^4+26m^3+30m^2+25m+32)/1680.                 (25)
```

These give `1,7,31,106,303,762,1733,...` for `n=4,5,...`.

## 6. Evidence boundary

The proof of (3) is the exact algebraic summation in Sections 1--3.  As an
independent implementation check, its polynomial recurrence agrees with a
direct evaluation of Claim 60's rootwise stem factorization through `A_20`.
Equation (25) agrees with direct factorization through `A_49`.  These checks
are supporting evidence, not substitutes for the derivation.

No assertion is made here that the bipartite orientation maximizes every
circuit-size column.  Exact enumeration through `A_15` suggests that it
uniquely maximizes `c_(n,k)` for every `k>=4`, but the corresponding global
inequality is open; it does not hold root by root.  The ternary column has
different maximizing orientations, so a coefficientwise statement must
retain the condition `k>=4`.

## Canonical implications

- Add (3)--(6), the order-twelve recurrence (20), and the fixed-column laws
  (24)--(25) as Claim 61.
- Upgrade Claim 60's scalar Fibonacci--Lucas census to the complete
  bivariate circuit spectrum.
- Add the exact fixed-size parity-quasipolynomial law as a finite numerical
  phenomenon.  Retain coefficientwise circuit extremality for `k>=4` as an
  open route, not a proved consequence.
