Date: 2026-08-12T04:22:35+09:00
Agent: codex
Type: theory

# Catalan rationality and the universal low-middle edge

## Statement

Let

```text
mathcal B(q,t)=sum_(m>=0)B_m(1,q)t^m
```

be the Han--Zeng Stieltjes fraction from Claim 8, and let

```text
C(t)=(1-sqrt(1-4t))/(2t)
```

be the Catalan series.  For every fixed `r>=0`, put

```text
G_r(t)=[q^r]mathcal B(q,t).
```

Then

```text
G_0(t)=C(t),
G_r(t) in Q(C(t))                                  (r>=1).       (1)
```

More precisely, `G_r` has a pole of exact order `2r-1` at `C=2`; if

```text
A_r(C)=(2-C)^(2r-1)G_r(t),
```

then `A_r` is regular at `C=2` and

```text
A_r(2)=2^(r+1)/r binom(2r-2,r-1).                 (2)
```

Consequently, for every fixed `r>=0`,

```text
[q^r]B_m(1,q)
 ~ (2^r/r!)m^r Cat_m                              (m->infinity). (3)
```

Equivalently, for the pretorsion middle polynomial
`H_n(q)=B_(n+1)(1,q)`,

```text
[q^r]H_n(q)
 ~ (2^r/r!)(n+1)^r Cat_(n+1).                    (4)
```

The first nontrivial coefficient is completely explicit:

```text
[q]H_n(q)=binom(2n+3,n-1)                         (n>=1).        (5)
```

The first Catalan-rational jets are

```text
G_1=C^2(C-1)^2/(2-C),
G_2=C^3(C-1)^3(7-3C)/(2-C)^3.                    (6)
```

Thus fixed small middle size is not merely Catalan-like at `r=0`: every
fixed low-middle coefficient is a Catalan sequence with a universal
degree-`r` polynomial inflation.  Strikingly, the constant `2^r/r!` is the
same leading constant as Claim 7's stable fixed-top-defect Newton edge,
although no edge-reversing bijection is currently known.

The representation-theoretic formulation has Claim 1's conditionality.
The continued-fraction and asymptotic statements are `proved/agent`.

## 1. Stabilization of the continued-fraction tail

Write

```text
[s]_q=1+q+...+q^(s-1),
alpha_(2s-1)=[s]_q^2,
alpha_(2s)=[s]_q[s+1]_q.
```

Let `F_h(q,t)` be the Stieltjes tail beginning with `alpha_h`:

```text
F_h=1/(1-alpha_h t F_(h+1)),
mathcal B=F_1.                                     (7)
```

Fix `r` and work modulo `q^(r+1)`.  For every `s>=r+1`,

```text
[s]_q=U_r(q):=1+q+...+q^r mod q^(r+1).
```

Hence

```text
alpha_h=U_r(q)^2 mod q^(r+1)       for h>=2r+1.   (8)
```

The stabilized infinite tail is therefore the unique solution with
constant term one of

```text
T=1/(1-U_r(q)^2tT),
```

namely

```text
T=C(U_r(q)^2t) mod q^(r+1).                       (9)
```

Starting with (9), the finitely many recursions (7) for
`h=2r,2r-1,...,1` recover `mathcal B mod q^(r+1)`.

At `q=0`, every `alpha_h` equals one and every tail equals `C(t)`.  The
implicit derivative of `C=1+tC^2` introduces only

```text
1-2tC=(2-C)/C.                                    (10)
```

Induction on the q-order in (9), followed by the finite backward recursions,
therefore proves `G_r in Q(C)` and shows that its pole order at `C=2` is at
most `2r-1`.

## 2. The exact dominant pole

Put `epsilon=1-4t`.  Since

```text
C(t)=2-2sqrt(epsilon)+O(epsilon),
```

the leading singular contribution to the q-order `r` of the stabilized
tail (9) comes from differentiating the moving square root.  Indeed

```text
1-4U_r(q)^2t=epsilon-2q+O(q^2,epsilon q),
```

so

```text
[q^r]C(U_r(q)^2t)
 =L_r epsilon^(1/2-r)+lower singular order,        (11)
```

where

```text
L_r=-2 binom(1/2,r)(-2)^r
   =2^r Gamma(r-1/2)/(r!sqrt(pi))>0.              (12)
```

In a backward step `F_h=1/(1-alpha_h tF_(h+1))`, the linear multiplier of
the order-`r` tail jet at `q=0` is

```text
tC^2=C-1,
```

which tends to one at `C=2`.  Products of lower-order jets have pole order
at most `2r-2`.  Thus the leading term (11) propagates unchanged through
every finite prefix.  This proves that the pole order is exactly `2r-1`.

Since `2-C=2sqrt(epsilon)+O(epsilon)`, equations (11)--(12) give

```text
A_r(2)=2^(2r-1)L_r
      =2^(r+1)/r binom(2r-2,r-1),
```

proving (2).

The standard coefficient estimate

```text
[t^m](1-4t)^(1/2-r)
 ~4^m m^(r-3/2)/Gamma(r-1/2)
```

together with `Cat_m~4^m/(sqrt(pi)m^(3/2))` and (12) proves (3)--(4).

## 3. The one-dimensional middle

For `r=1`, the q-derivatives of the Stieltjes weights at zero are

```text
alpha_1'=0,
alpha_2'=1,
alpha_h'=2             (h>=3).
```

Let `R=tC^2=C-1`, and write `J_h` for the q-derivative of the tail `F_h`
at zero.  Differentiating the tail equations gives

```text
J_h=R(alpha_h'C+J_(h+1)).                         (13)
```

The stable solution for `h>=3` is `2CR/(1-R)`.  Substitution first at
`h=2` and then at `h=1` yields

```text
G_1(t)=C R^2(1+R)/(1-R)
      =C^2(C-1)^2/(2-C)
      =t^2C^3C'.                                  (14)
```

Since `t^2C^3C'=t^2(C^4)'/4`, Lagrange inversion for powers of `C` gives

```text
[t^m]G_1(t)=binom(2m+1,m-2),                      (15)
```

with the binomial coefficient interpreted as zero when its lower argument
is negative.  Finally `H_n=B_(n+1)` turns (15) into (5).

The second formula in (6) follows from the same tail recursion to q-order
two; it is included to exhibit that the rational-Catalan structure persists
beyond the first derivative.

## Canonical implications

- Every fixed low-middle coefficient is governed by a rational function of
  the Catalan series.
- The coefficient of one-dimensional middles is the single binomial number
  `binom(2n+3,n-1)`.
- After Catalan normalization, the fixed low edge has universal leading law
  `(2^r/r!)n^r`, matching the leading constant on Claim 7's fixed top edge.
- This supplies a second, sparse-edge asymptotic regime distinct from the
  cyclotomic bulk equidistribution of Claims 9--10.
