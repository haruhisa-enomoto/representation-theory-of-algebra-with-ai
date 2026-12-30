# Arbitrary-phase Newton degree-one cap positivity

Date: 2026-08-13T05:03:04+09:00
Agent: codex
Type: theorem with closed finite exceptional-core certificate
Strand: BIP-I
Campaign: rank-four bipartite maximality

## Summary

In the notation of Claims 74 and 76, every multivariate Newton coefficient of
total degree one in the equal-length symmetric-cap difference

```text
C_(alpha,gamma)(L_1,...,L_h)
 -C_(alpha,gamma)(2,L-4,2)                          (1)
```

is nonnegative on every parity chamber with at least three phases, for
arbitrary phase count and all endpoint lengths `alpha,gamma in {1,2}`.  The
same holds for the gap-cross difference.

The deletion and phase-stopping argument is `proved/agent` and
field-independent.  The finite compatible-core quintics are
`verified-computationally` by exact integer and rational arithmetic.  Together
with Claims 77--79, this settles every positive Newton degree.  Only the
degree-zero minimal `{1,2}` phase constants remain open.

## 1. One marked block and monotone deletion

A total Newton-degree-one coefficient contains one marked alternating pair
immediately before a protected residue letter of the same first sign.  Let
`G_1(B)` denote its cap gap.  If two adjacent unprotected base letters are
opposite and `B'` deletes them, the exact selection split gives

```text
G_1(B)-G_1(B')=G_2(B';G).                           (2)
```

Claim 79 makes the right side nonnegative.  Repeated deletion therefore
reduces the unprotected initial segment and protected tail to constant signed
words without increasing the difficulty.

Deleting two adjacent opposite orientation letters removes two equal letters
from the deviation word.  Hence its deviation-phase count never increases:
it is unchanged, decreases by one at an endpoint, or decreases by two when a
whole interior phase disappears and its neighbors merge.

## 2. The reduced quintics

Fixing endpoint lengths, marked-block sign, constant-tail signs,
zero/positive endpoint modes, and parities gives `150` profiles.  Since the
marked block contributes at least one selected letter to an order-six kernel,
each cap gap is an exact polynomial of total degree at most five in at most
two tail half-lengths.  There are `64` distinct homogenized quintics.

Exactly `60` quintics have only nonnegative monomial coefficients.  Thus every
corresponding terminal core is nonnegative on the entire real orthant.

The remaining four quintics are univariate.  Their coordinate shift

```text
m -> m+1                                             (3)
```

has only nonnegative monomial coefficients, so they are nonnegative for every
integer `m>=1`.  Exact sign and phase checks show that `m=0` is a one-phase
deviation word, whereas `m=1` has three phases.  The minimum coefficient in
all successful unshifted and shifted certificates is `581/60`.

## 3. Bypassing the exceptional origin

Start with the admissible phase word, whose phase count `h` is at least three,
and carry out the monotone deletions in (2).

- If the terminal core belongs to one of the `60` global families, it is
  nonnegative.
- If it belongs to an exceptional family with `m>=1`, the shifted certificate
  is nonnegative.
- The only remaining terminal point is the exceptional one-phase origin.

In the last case, inspect the same deletion sequence before it reaches the
origin.  If the initial phase count is at most seven, stop immediately.
Otherwise stop at the first word whose phase count is at most seven.  Since a
deletion lowers the count by at most two, the stopping word has six or seven
phases.  In either case its phase count lies between three and seven.

Claim 75 proves that the cap-difference polynomial for every such phase word
has nonnegative ordinary coefficients.  Its forward difference in the phase
containing the marked pair is therefore nonnegative.  This is exactly
`G_1` at the stopping word: the marked alternating pair remains inside one
deviation phase, and its position within that phase does not affect the word
obtained by increasing the phase length by two.

Every earlier deletion has nonnegative cost by (2), so the original
degree-one gap is nonnegative.  This proves (1).

## Evidence

- [`Exact compatible-core quintic certificate`](../../../results/type-a-pretorsion-combinatorics/rank_four_degree_one_newton_v1.md)
- Machine-readable exact output:
  `rank_four_degree_one_newton_v1.json`
- Verification program:
  [`rank_four_degree_one_newton.py`](../../../experiments/type-a-pretorsion-combinatorics/rank_four_degree_one_newton.py)

## Canonical implications

- Promote arbitrary-phase cap positivity in total Newton degree one to an
  all-phase theorem.
- Complete positivity of every positive Newton layer of Claim 76's
  degree-four cap difference.
- Leave only the degree-zero minimal `{1,2}` phase constants before the full
  arbitrary-phase cap theorem.
