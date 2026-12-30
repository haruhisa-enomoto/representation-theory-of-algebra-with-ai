Date: 2026-08-12T04:09:55+09:00
Agent: codex
Type: theory

# Trivariate parity cancellation and a nilpotent transfer

## Statement

For the linearly oriented algebra `A_n`, retain Claim 1's statistics

```text
b(T)=#{a:M[a,n] in T},
e(T,F)=#{distinguished event columns},
Z=T intersect F.
```

Define the boundary- and event-refined signed enumerator

```text
S_n(x,y)
 =sum_((T,F) in PT(A_n))x^b(T)y^e(T,F)(-1)^|Z|
 =D_(n+1)(x,y,-1).                                (1)
```

Then

```text
y^floor(n/2) divides S_n(x,y) in Z[x,y],           (2)
S_n(1,y)=y^n,
S_n(x,1)=1.                                        (3)
```

The lowest nonzero y-coefficient is explicit.  For `m>=0`,

```text
[y^m]S_(2m+1)(x,y)=x^m(1-x)^(m+1),                (4)
```

and for `m>=1`,

```text
[y^m]S_(2m)(x,y)=x^(m-1)(1-x)^m(x+m).             (5)
```

Consequently:

- for every fixed boundary value `b` and every `e<floor(n/2)`, pretorsion
  theories with statistics `(b,e)` have equally many even and odd middles;
- after forgetting `b`, every event fiber `e<n` is parity-balanced, while
  the top fiber `e=n` has signed excess one;
- the first event level not forced to cancel has the binomial signed profile
  given by (4)--(5).

The representation-theoretic interpretation has Claim 1's conditionality.
The polynomial identities are `proved/agent`.

## 1. The nilpotent operator at parity

Let `P` be Claim 11's q-Gandhi transfer at `q=-1`:

```text
Pf(x)=((1-x)^2f(1-x)-x^2f(x))/(1-2x).
```

Let `X` denote multiplication by `x`, and put

```text
R=P-X.
```

The trivariate recurrence at `q=-1` becomes

```text
D_(k+1)(x,y,-1)=(R+yX)D_k(x,y,-1),
D_1=1.                                             (6)
```

The key relation is

```text
R^2=0.                                             (7)
```

Indeed, direct simplification gives

```text
Rf(x)
 =(1-x)((1-x)f(1-x)-xf(x))/(1-2x).                (8)
```

The quotient

```text
((1-x)f(1-x)-xf(x))/(1-2x)
```

is invariant under `x |->1-x`.  Thus `R` maps every polynomial to
`(1-x)C[x(1-x)]`.  Formula (8) vanishes when applied again to any polynomial
of this form, proving (7).

Equation (6) now gives

```text
S_n(x,y)=(R+yX)^n1.                                (9)
```

## 2. Divisibility and the extremal words

Expand (9) into words in the two noncommuting letters `R` and `yX`.  Every
word containing adjacent `R` letters vanishes by (7).  A binary word of
length `n` with no adjacent `R` contains at least `floor(n/2)` copies of
`X`.  This proves (2).

For odd length `n=2m+1`, there is a unique word containing only `m` copies
of `X`, namely the alternating word beginning and ending in `R`.  Put

```text
O_m=(RX)^mR1.
```

Since `R1=1-x` and `XO_m` is symmetric under `x |->1-x`, induction using
`Rg=(1-x)g` for symmetric `g` gives

```text
O_m=x^m(1-x)^(m+1).                                (10)
```

This proves (4).

For even length `n=2m`, a minimal word has `m` copies each of `R` and `X`.
Place the `m` letters `R` in the `m+1` gaps around the ordered `X` letters;
the no-adjacency condition says that exactly one gap is empty.  Hence there
are `m+1` minimal words.  Repeated use of (8) gives

```text
the word with the first gap empty:  x^m(1-x)^m,
each of the other m words:          x^(m-1)(1-x)^m.
```

Their sum is

```text
x^(m-1)(1-x)^m(x+m),                              (11)
```

proving (5).  In particular the lowest coefficient is nonzero, so the
y-adic valuation in (2) is exactly `floor(n/2)`.

## 3. The two complete specializations

Let `ell(f)=f(1)`.  Claim 11 gives `ell P=ell`, while clearly
`ell X=ell`.  Therefore

```text
ell R=0,
ell(R+yX)=y ell.
```

Applying this identity `n` times to (9) proves

```text
S_n(1,y)=y^n.                                      (12)
```

At `y=1`, the operator in (9) is `R+X=P`, and `P1=1`; hence

```text
S_n(x,1)=P^n1=1,                                  (13)
```

recovering and conceptually placing Claim 11's boundary-refined parity law.

The coefficient interpretations following (5) are immediate from (1),
(2), and (12).

## Canonical implications

- The full trivariate signed enumerator has exact event valuation
  `floor(n/2)`.
- Event counts below half rank cancel separately in every boundary fiber.
- After forgetting the boundary statistic, every nonmaximal event fiber
  cancels.
- The phenomenon is controlled by the nilpotent relation `(P-X)^2=0`, a
  0-Hecke-like strengthening of Claim 11's idempotence `P^2=P`.
