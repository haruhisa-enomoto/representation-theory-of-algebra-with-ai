# Arbitrary-phase Newton degree-two cap positivity

Date: 2026-08-13T04:45:00+09:00
Agent: codex
Type: theorem with closed finite homogeneous-cone certificate
Strand: BIP-I
Campaign: rank-four bipartite maximality

## Summary

In the notation of Claims 74 and 76, every multivariate Newton coefficient of
total degree two in the equal-length symmetric-cap difference

```text
C_(alpha,gamma)(L_1,...,L_h)
 -C_(alpha,gamma)(2,L-4,2)                          (1)
```

is nonnegative on every parity chamber, for arbitrary phase count and all
endpoint lengths `alpha,gamma in {1,2}`.  The same holds for the gap-cross
difference because the equal-length bipartite term cancels.

The protected-letter reduction is `proved/agent` and field-independent.  The
finite compatible-core quartics are `verified-computationally` by exact
integer and rational arithmetic.  Together with Claims 77--78, this settles
Newton degrees two through four.  Newton degrees zero and one remain open.

## 1. Two compatible marked blocks

A total Newton-degree-two coefficient contains two marked alternating pair
transfers.  They either form one packet `[12]` in a single phase or two
packets `[1][2]` in distinct phases.  Every packet lies immediately before a
protected residue letter equal to the packet's first sign.

Let `G_2(B)` be the degree-two cap gap.  Deleting an adjacent opposite pair
from an unprotected portion of the base word gives

```text
G_2(B)-G_2(B')=G_3(B';G).                           (2)
```

Claim 78 makes the right side nonnegative.  Repeated deletion therefore
reduces the initial segment and every protected tail to a constant signed
word without increasing the difficulty.

The reduced compatible core has at most three variable tails.  Fixing their
signs, zero/positive endpoint modes, and parities writes their lengths as
affine functions `r_i+2m_i` with `m_i>=0`.

## 2. Exact quartic cores

The two packetings, three endpoint-length representatives, packet signs,
tail signs, and length modes give `1350` finite profiles.  Since two marked
blocks already contribute at least two selected letters to an order-six
kernel, each exact gap is a polynomial `Q(m)` of total degree at most four in
at most three variables.

The verifier obtains all coefficients by `34566` exact finite differences.
All profile constants are positive, with minimum `116`.  After deduplication
and homogenization

```text
F(t,x)=t^4 Q(x/t),                                  (3)
```

there are `600` distinct homogeneous quartics.

## 3. Nonnegative-coefficient certificates

For every quartic `F`, the verifier finds `0<=N<=13` such that

```text
(t+x_1+...+x_d)^N F(t,x)                            (4)
```

has only nonnegative monomial coefficients.  The smallest coefficient among
the successful certificates is `28/3`.  Thus (4) is nonnegative on the whole
nonnegative cone, and setting `t=1` proves `Q(x)>=0` for every real `x_i>=0`.
Equation (2) then proves (1) for every phase word.

## Evidence

- [`Exact compatible-core quartic certificate`](../../../results/type-a-pretorsion-combinatorics/rank_four_degree_two_newton_v1.md)
- Machine-readable exact output:
  `rank_four_degree_two_newton_v1.json`
- Verification program:
  [`rank_four_degree_two_newton.py`](../../../experiments/type-a-pretorsion-combinatorics/rank_four_degree_two_newton.py)

## Canonical implications

- Promote arbitrary-phase cap positivity in total Newton degree two to an
  all-phase theorem.
- Reduce the live variable-layer boundary to Newton degree one.
- Continue the protected-letter deletion induction one final marked layer
  before addressing the degree-zero minimal-parity constants.
