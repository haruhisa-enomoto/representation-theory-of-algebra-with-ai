# Arbitrary-phase cap degree-drop theorem

Date: 2026-08-13T03:34:09+09:00
Agent: codex
Type: theorem with closed finite kernel certificate
Strand: BIP-I
Campaign: rank-four bipartite maximality

## Summary

Fix endpoint phase lengths `alpha,gamma in {1,2}`.  Let an interior deviation
word have an arbitrary number `h>=3` of phases, with lengths

```text
L_j=2a_j+epsilon_j,
a_j>=0,  epsilon_j in {1,2}.                         (1)
```

Write `C_(alpha,gamma)(L_1,...,L_h)` for Claim 74's raw contracted rank-four
cross.  Let `L=sum_j L_j`, and compare it with the symmetric cap of equal
length

```text
(2,L-4,2).                                           (2)
```

On every fixed parity chamber `epsilon`, the difference

```text
C_(alpha,gamma)(L_1,...,L_h)
 -C_(alpha,gamma)(2,L-4,2)                           (3)
```

is an ordinary polynomial in `a_1,...,a_h` of total degree at most four.
This holds for every number of phases, not merely the seven-phase scope of
Claim 75.

Because the bipartite four-term cross depends only on `L`, it cancels in (3).
Thus the same degree-four theorem holds for the endpoint gap-cross difference.

The operator argument is `proved/agent` and field-independent.  Its finite
contracted-kernel identities are `verified-computationally` by exact integer
arithmetic.  The theorem does not assert that the degree-zero through
degree-four coefficients are nonnegative; that is the remaining cap-positivity
problem.

## 1. Truncated subsequence operators

Let `V` have basis the binary words of length at most six.  Claim 74's
contracted kernel is a linear functional

```text
Lambda: V -> Z,
Lambda(v)=W_(alpha,gamma;first,last)(v).             (4)
```

Appending a letter `s in {+,-}` to scattered-subsequence counts gives an
operator `A_s`.  Put

```text
D_s=A_s-I,
U=D_+ + D_-,
V_s=D_s D_(-s).                                     (5)
```

Each `D_s` raises subsequence order by one, so every product of seven such
operators vanishes on the order-six truncation.

An alternating pair beginning with `s` has append operator

```text
P_s=A_s A_(-s)=I+U+V_s.                             (6)
```

For an ordinary phase half-length variable `a`, use the finite logarithm

```text
P_s^a=exp(a log P_s),
log P_s=U+(V_s-U^2/2)+(terms of order at least 3).   (7)
```

The fixed residue of a phase contributes one or two letter operators `A_s`.
Equations (6)--(7) recover the exact ordinary phase polynomial without
interpolation.

## 2. The degree-six part

A homogeneous term of phase degree six must take the order-one part `U` from
each of six logarithms.  It cannot select a fixed residue letter, because that
would have subsequence order seven.  Hence its contracted value is

```text
Lambda(U^6),                                         (8)
```

independent of all phase signs, their positions, and their distribution among
the variables.  Consequently the degree-six part depends only on
`sum_j a_j`.

For endpoint types `(1,1)`, `(1,2)`, `(2,1)`, and `(2,2)`, the exact values in
(8) are respectively

```text
4374, 8748, 8748, 17496.                            (9)
```

## 3. The degree-five part

A phase-degree-five term has only two possible sources at subsequence order at
most six.

First, take five order-one pieces `U`.  One may additionally select at most
one fixed residue letter.  The certificate proves, for every insertion
position `0<=t<=5`,

```text
Lambda(U^t D_+ U^(5-t))
 =Lambda(U^t D_- U^(5-t)),                           (10)
```

and the common value is independent of `t`.  It equals

```text
2187, 4374, 4374, 8748                               (11)
```

in the four endpoint types.  Thus this contribution depends only on the total
number of fixed residue letters.

Second, one of the five logarithms in (7) may contribute its order-two piece
`V_s-U^2/2`, while the other four contribute `U`.  The certificate proves

```text
Lambda(U^t V_+ U^(4-t))
 =Lambda(U^t V_- U^(4-t))                            (12)
```

for every `0<=t<=4`.  The five common values may depend on `t`, but not on the
phase sign or the first/last interior signs.  When a degree-five monomial is
expanded from the ordered product of exponentials in (7), its five possible
logarithm positions occur once each, with the same multinomial normalization.
Therefore the sum of (12) is independent of how the five factors are grouped
among the phase variables.

The remaining no-residue value `Lambda(U^5)` is likewise independent of the
interior endpoint signs.  Equations (10)--(12) show that the complete
degree-five part depends only on

```text
sum_j a_j  and  sum_j epsilon_j.                     (13)
```

## 4. Equal-length cancellation

Put

```text
eta = 1 if L is odd, and eta = 2 if L is even,
M = sum_j a_j +(sum_j epsilon_j-4-eta)/2.            (14)
```

The cap (2) has phase lengths `(2,2M+eta,2)`.  Its fixed residue length is

```text
4+eta+2(M-sum_j a_j)=sum_j epsilon_j.                (15)
```

Thus the arbitrary word and cap have the same two quantities in (13), after
the affine substitution (14).  Their degree-six and degree-five homogeneous
parts agree exactly.  The a priori degree-six difference (3) consequently has
degree at most four.

## Evidence

- [`Arbitrary-phase cap degree-drop certificate`](../../../results/type-a-pretorsion-combinatorics/rank_four_cap_degree_drop_v1.md)
- Machine-readable exact values:
  `rank_four_cap_degree_drop_v1.json`
- Verification program:
  [`rank_four_cap_degree_drop.py`](../../../experiments/type-a-pretorsion-combinatorics/rank_four_cap_degree_drop.py)

## Canonical implications

- Promote the degree-four cap-difference phenomenon from a seven-phase
  observation in Claim 75 to an arbitrary-phase theorem.
- Reduce the live cap comparison to degrees zero through four uniformly in the
  number of phases.
- Keep coefficient positivity and the minimal `{1,2}` phase constants as the
  unresolved boundary; the degree theorem alone does not prove them.
