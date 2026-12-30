Date: 2026-08-12T04:03:30+09:00
Agent: codex
Type: theory

# All-order parity jets and monic signed-moment polynomials

## Statement

For the linearly oriented algebra `A_n`, put

```text
H_n(q)=sum_((T,F) in PT(A_n))q^|T intersect F|=B_(n+1)(1,q).
```

The parity cancellation is already valid before specializing Han--Zeng's
boundary variable:

```text
B_(n+1)(x,-1)=1.                                   (0)
```

Thus, if `b(T)=#{a:M[a,n] in T}` as in Claim 1, then every fiber with
`b(T)>0` contains equally many even- and odd-middle theories, while the
fiber `b(T)=0` has signed excess one.

Write `u=q+1` and expand the bivariate ordinary generating function as

```text
sum_(n>=0)H_n(-1+u)t^n=sum_(r>=0)f_r(t)u^r.        (1)
```

Then

```text
f_0(t)=1/(1-t),
f_r(t)=N_r(t)/(1-t)^(r+1)                         (r>=1),        (2)
```

where `N_r(t) in Z[t]` satisfies

```text
deg N_r <= floor((3r-1)/2),
N_r(1)=1.                                                          (3)
```

Consequently, for every `r>=1` there is a monic polynomial
`P_r(n) in Z[n]` of degree `r` such that

```text
H_n^(r)(-1)=P_r(n)     for n>=floor((r-1)/2).       (4)
```

Equivalently, every fixed signed factorial moment of the middle size is
eventually polynomial in the quiver rank, with the uniform stability
bound in (4), since

```text
H_n^(r)(-1)
 =sum_((T,F))(-1)^(|T intersect F|-r)(|T intersect F|)_r.
```

The first cases are

```text
P_1(n)=n,
P_2(n)=n(n-1),
P_3(n)=(n-1)(n^2-2n+6),
P_4(n)=(n-2)(n-1)(n^2-3n+36),
P_5(n)=(n-3)(n-2)(n^3-5n^2+124n-300).
```

In particular, for every `n>=1`,

```text
H_n(-1+u)
 = (1+u)^n+(n-1)u^3+3 binom(n-1,2)u^4 mod u^5.    (5)
```

Thus `H_n(q)-(q+2)^n` is always divisible by `(q+1)^3`.  Claim 8's value
`H_n(-1)=1` is only the zeroth member of an all-order polynomial hierarchy.

The representation-theoretic formulation has Claim 1's conditionality.
The operator and signed-moment statements are `proved/agent`.

## 1. The transfer at q=-1 is a projection

Let

```text
L_u f(x)=Delta_(-1+u)(x^2f(x)),
P=L_0.
```

If `y=1+(-1+u)x`, then

```text
L_u f(x)=(y^2f(y)-x^2f(x))/(y-x).                 (6)
```

At `u=0`,

```text
Pf(x)=((1-x)^2f(1-x)-x^2f(x))/(1-2x).             (7)
```

The right side is invariant under `x |-> 1-x`.  Conversely, if `f` is
invariant, then (7) equals `f`.  Hence

```text
P^2=P,
im P=C[x(1-x)].                                    (8)
```

Put `z=x(1-x)` and `Q=I-P`.  Solving `Pg=0` in (7) gives the complementary
summand

```text
im Q=(1-x)^2 C[z].                                 (9)
```

Let `ell(f)=f(1)`.  Equations (7) and `P1=1` give

```text
ell P=ell,
P1=1.                                              (10)
```

Moreover, evaluating (6) at `x=1` gives the exact identity

```text
(L_u f)(1)=(f(1)-u^2f(u))/(1-u).                  (11)
```

If `L_u=sum_(a>=0)u^aL_a`, then (11) implies

```text
ell L_1=ell.                                       (12)
```

The fixed-point identity `P1=1` explains directly why
`B_(n+1)(x,-1)=1` for every `n`, proving (0) and strengthening the scalar
parity evaluation.

## 2. A complementary-filtration lemma

For `g=(1-x)^2h(z) in im Q`, let `nu(g)` be the least exponent of `z` in
`h`; equivalently it is the vanishing order of `g` at `x=0`.

Direct coefficient expansion of (6), followed by (8)--(9), gives

```text
Q L_a((1-x)^2z^j)
 in (1-x)^2 z^max(0,j+2-a) C[z].
```

Consequently:

1. If `g in im Q`, `nu(g)=j`, and `Q L_a g` is nonzero, then

   ```text
   nu(Q L_a g)+a >= j+2.                           (13)
   ```

2. If `g in im Q`, `nu(g)=j`, and `ell L_a g` is nonzero, then

   ```text
   a>=j+2.                                         (14)
   ```

For transparency, the sharp first-order identities behind (13) are

```text
Q L_1(z^j)=-(j+1)(1-x)^2z^j,
Q L_1((1-x)^2z^j)=(j+2)(1-x)^2z^(j+1).            (15)
```

Identity (14) also follows immediately from (11), since
`(1-x)^2z^j` has no term of x-degree below `j`.

Consider now an evaluated operator word which starts in `im P`, ends under
`ell`, and has a consecutive block of `l>=1` intermediate `Q` states.  Let
the positive u-degrees of its entry, internal, and exit operators be
`a_0,...,a_l`.  If the successive Q-valuations are `j_0,...,j_(l-1)`, then
(13)--(14) give

```text
a_i+j_i >= j_(i-1)+2       (1<=i<=l-1),
a_l>=j_(l-1)+2,
a_0+j_0>=1.
```

Adding these inequalities yields

```text
a_0+...+a_l>=2l+1.                                 (16)
```

Thus an evaluated word of total u-degree `r` containing `m` intermediate
`Q` states must satisfy

```text
m<=floor((r-1)/2).                                 (17)
```

Multiple Q-blocks only strengthen the estimate, contributing one extra unit
for each block.

## 3. Resolvent proof of the rational Taylor theorem

Claim 1 gives `H_n(-1+u)=ell L_u^n1`, hence

```text
sum_(n>=0)H_n(-1+u)t^n=ell(I-tL_u)^(-1)1.          (18)
```

Write `E_u=L_u-P`, so `ord_u E_u>=1`, and put

```text
R_0=(I-tP)^(-1)=Q+P/(1-t).                         (19)
```

The resolvent expansion is

```text
(I-tL_u)^(-1)=sum_(k>=0)R_0(tE_uR_0)^k.            (20)
```

By (10), the two endpoint copies of `R_0` contribute `1/(1-t)`.  In a term
with `k>=1` perturbation operators, choose `Q` in exactly `m` of the `k-1`
internal copies of (19).  That term has denominator

```text
(1-t)^(k+1-m)
```

and a factor `t^k`.  In total u-degree `r`, one has `k<=r` and, by (17),
`m<=floor((r-1)/2)`.  After taking the common denominator
`(1-t)^(r+1)`, its numerator degree is at most

```text
k+(r-k+m)=r+m<=floor((3r-1)/2).                   (21)
```

This proves the denominator and degree assertions in (2)--(3).  Since the
Taylor coefficients of every `H_n(-1+u)` are integers, `N_r` has integer
coefficients.

At `t=1`, every term in the common numerator vanishes except the term with
`k=r`, no internal `Q`, and all perturbation degrees equal to one.  Its
operator scalar is

```text
ell L_1 P L_1 P ... P L_1 1=1                    (22)
```

by (10) and (12).  Hence `N_r(1)=1`.

## 4. Polynomial extraction and the stability threshold

Write `N_r(t)=sum_(j=0)^M c_jt^j`, with
`M<=floor((3r-1)/2)`.  From (2),

```text
H_n^(r)(-1)
 =r! sum_(j=0)^M c_j binom(n-j+r,r),               (23)
```

provided terms with `j>n` are initially interpreted through coefficient
extraction.  Since `M-r<=floor((r-1)/2)`, the hypothesis

```text
n>=floor((r-1)/2)
```

implies `n>=M-r`.  For every `j>n`, the upper argument `n-j+r` then lies
between `0` and `r-1`,
so its binomial coefficient is zero in the ordinary polynomial sense.
Therefore the full right side of (23) is a polynomial in `n` throughout the
range in (4).

Each summand

```text
r! binom(n-j+r,r)=product_(s=1)^r(n-j+s)
```

lies in `Z[n]` and is monic.  Its leading coefficient in (23) is
`sum_jc_j=N_r(1)=1`.  This proves that `P_r in Z[n]` is monic of degree
exactly `r`.

For reference, the first numerators are

```text
N_1=t,
N_2=t^2,
N_3=t^2-t^3+t^4,
N_4=3t^3-5t^4+3t^5.
```

Substitution in (23) gives the displayed polynomials and the congruence
(5).

## Canonical implications

- Every fixed signed factorial moment at parity is a monic polynomial in
  rank after the explicit half-order threshold.
- Parity cancellation is exact in every positive boundary-statistic fiber,
  not merely after summing all pretorsion theories.
- The full Taylor coefficient generating function has only the pole
  `t=1`, of exact order `r+1`.
- The first two jets agree with `(q+2)^n`, giving the uniform divisibility
  `(q+1)^3 | H_n(q)-(q+2)^n`.
- The mechanism is the idempotent divided-difference transfer at `q=-1`,
  not a bounded-rank interpolation.
