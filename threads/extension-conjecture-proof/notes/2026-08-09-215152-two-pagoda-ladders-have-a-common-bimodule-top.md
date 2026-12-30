# The two Pagoda ladders have a common bimodule-top edge

Date: 2026-08-09T21:51:52+09:00
Agent: codex
Type: proof and two-sided differential reduction

## Statement

Retain the bounded one-loop characteristic-zero setup of claims 24 and 26:

```text
Gamma=fAf,              U=pAf,              V=fAp,
B=A/AfA ~= k[z]/(z^d),
T_q=Tor_q^Gamma(U,V).
```

Write `z_l,z_r` for the commuting left and right actions of `z` on the
finite `B`-bimodule `T_q`. The two finite bridge coresolutions of the final
tails can be combined into one bounded hyper-Tor construction. In every
positive vertical degree `q`, its terminal two-dimensional edge is

```text
T_q/(z_l T_q+T_q z_r).                                    (1)
```

This quotient is nonzero whenever `T_q` is nonzero. Nevertheless the total
construction abuts, up to fixed prefix shifts, to

```text
Tor_*^Gamma(Y,X),
```

which vanishes in every positive degree. Since `T_q` is nonzero infinitely
often, the common two-sided edge classes (1) must therefore be killed by
higher prefix operations in infinitely many vertical degrees.

Thus claim 26's left and right Pagoda ladders are not merely two separate
necessary cancellations. They act on the same nonzero `B^e`-top, where

```text
B^e ~= k[z_l,z_r]/(z_l^d,z_r^d).
```

## The bounded double-prefix construction

Claim 24 gives exact sequences

```text
0 -> Y -> D_N -> ... -> D_0 -> 0,
D_i ~= U^(b_i) direct-sum R_i,

0 -> X -> C_N -> ... -> C_0 -> 0,
C_j ~= V^(b_j) direct-sum Q_j,                              (2)
```

where `R_i` is right `Gamma`-projective, `Q_j` is left
`Gamma`-projective, and

```text
b_i=dim_k Ext_A^i(S,S),             b_0=b_1=1.
```

Regard the two unaugmented bounded complexes in (2) as fixed shifted
models of `Y` and `X`, choose projective replacements in the middle, and
form their derived tensor totalization. Filtering by the two bounded
prefix degrees and the middle projective-resolution degree gives the
standard bounded hyper-Tor spectral system.

In positive middle degree `q`, every summand containing `R_i` or `Q_j`
has zero Tor. Hence the positive first page is exactly

```text
E^1_(i,j,q) ~= T_q^(b_i b_j).                              (3)
```

The two prefix differentials commute with the `B`-bimodule structure. By
the initial one-loop and first-relation calculation in claims 25--26, the
two maps entering the terminal corner are respectively multiplication by

```text
z_l                         and                         z_r.
```

Taking homology in the total prefix direction therefore leaves at that
corner the cokernel of

```text
T_q direct-sum T_q -> T_q,
(u,v) |-> z_l u+v z_r,
```

which is precisely (1).

## Nonvanishing and forced higher cancellation

The enveloping algebra

```text
B^e=k[z_l,z_r]/(z_l^d,z_r^d)
```

is finite-dimensional local, with maximal ideal `(z_l,z_r)`. Each `T_q`
is a finite unital `B^e`-module. Nakayama's lemma gives

```text
T_q!=0  =>  T_q/(z_lT_q+T_qz_r)!=0.                        (4)
```

On the other hand, the total derived tensor is a fixed shift of
`Y tensor_Gamma^L X`. Claim 24 proves

```text
Tor_i^Gamma(Y,X)=0                         for every i>0.   (5)
```

The prefix rectangle is finite. Consequently, in sufficiently high
vertical degree, no class (4) can reach the abutment. It must be hit by a
higher differential involving a later column in at least one of the two
prefix directions. Claim 26 proves that `T_q` is nonzero for infinitely
many `q`, so these common-edge cancellations occur infinitely often.

## Why the numerical Euler pairing does not already contradict (5)

It is tempting to pair the two zero singular Grothendieck classes from
claim 17. This is not legitimate as an ordinary numerical contradiction.
The terms in (2) contain the projective corrections `R_i` and `Q_j`.
They vanish in the singular Grothendieck group but their ordinary tensor
products contribute to the degree-zero Euler characteristic. Thus the
finite-dimensional number `dim_k(Y tensor_Gamma X)` is not the pairing of
the two singular zero classes.

The positive Tor rows avoid this defect: all projective corrections vanish
there, which is why (3)--(5) are valid. The unresolved datum is consequently
the higher differential on the common `B^e`-top, not an additive Euler
pairing.

## Exact remaining obstruction

A closing theorem would follow if the higher prefix operations induced on
the bridge-Tor tail acted through the maximal ideal `(z_l,z_r)` after
passing to the common edge (1): such operations could not kill its
`B^e`-top. Claims 18--19 warn that a generic `B^e`-perfect Pagoda complex
does not provide this theorem; the needed restriction must come from the
ordinary finite-dimensional Morita-context realization of both prefixes.

## Canonical implications

- The two forced Pagoda ladders share a nonzero two-sided edge class in
  every nonzero bridge-Tor degree.
- A hypothetical counterexample requires infinitely many higher operations
  which kill the `B^e`-top, not merely separate left- and right-top classes.
- Projective corrections explain exactly why the corresponding ordinary
  Euler pairing does not already yield a contradiction.
