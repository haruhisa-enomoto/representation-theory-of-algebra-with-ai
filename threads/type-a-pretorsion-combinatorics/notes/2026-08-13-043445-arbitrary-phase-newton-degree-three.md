# Arbitrary-phase Newton degree-three cap positivity

Date: 2026-08-13T04:34:45+09:00
Agent: codex
Type: theorem with closed finite homogeneous-cone certificate
Strand: BIP-I
Campaign: rank-four bipartite maximality

## Summary

Use Claims 74, 76, and 77's notation.  In every parity chamber

```text
L_j=2a_j+epsilon_j,
a_j>=0, epsilon_j in {1,2},                         (1)
```

every multivariate Newton coefficient of total degree three in the
equal-length symmetric-cap difference

```text
C_(alpha,gamma)(L_1,...,L_h)
 -C_(alpha,gamma)(2,L-4,2)                          (2)
```

is nonnegative.  This holds for every number of phases and every endpoint
length pair `alpha,gamma in {1,2}`.  The equal-length bipartite term cancels,
so the same statement holds for the gap-cross difference.

The alternating-pair reduction is `proved/agent` and field-independent.  The
finite compatible-core inequalities are `verified-computationally` by exact
integer and rational arithmetic.  Together with Claim 77, this settles the
two top Newton layers.  Newton degrees zero through two remain open.

## 1. Compatible marked blocks

A total Newton-degree-three coefficient is the contraction of three marked
alternating pair transfers `P_s-I`.  Within one phase, all marked pairs occur
consecutively immediately before the phase's fixed residue letter `s`, and
each pair is `(s,-s)`.  Thus the three marked blocks form one, two, or three
consecutive packets.  Each packet is followed by a protected base letter
equal to its first sign.

This compatibility is essential.  If arbitrary block positions and signs are
allowed, the reduced cubic can be negative.  The phase transfer supplies the
protected letters automatically.

## 2. Reduction by Claim 77

Let `G_3(B)` be the degree-three cap gap for a base word `B` with its three
marked blocks.  Suppose two adjacent unprotected base letters in one packet
compartment are opposite, and let `B'` delete them.  Splitting the subsequence
selection by whether the deleted pair contributes a nonempty subsequence
gives the exact identity

```text
G_3(B)-G_3(B')=G_4(B';G),                           (3)
```

where `G` is the deleted alternating pair treated as a fourth marked block.
The cap side obeys the same Newton identity.  Claim 77 proves the right side
of (3) nonnegative.  Hence opposite-pair deletion cannot increase the
difficulty:

```text
G_3(B)>=G_3(B').                                    (4)
```

Cancel separately within the unprotected tail following each packet's
protected letter, and within the initial unprotected segment.  Every tail
reduces to a constant signed word.  The remaining compatible core has at most
four variable tails.  Each tail length has the form

```text
r_i+2m_i,  r_i in {0,1,2},  m_i>=0,                 (5)
```

where `r_i` records zero versus positive endpoint modes and parity.  Global
sign complement and left-right reversal reduce the endpoint lengths to
`(1,1)`, `(1,2)`, and `(2,2)`.

## 3. Exact compatible-core cubics

There are four consecutive packetings of three blocks:

```text
[123], [12][3], [1][23], [1][2][3].                (6)
```

Enumerating (6), endpoint types, packet signs, constant-tail signs, endpoint
zero/positive modes, and tail parities gives `12150` profiles.  In each
profile, at most three unmarked base letters can be selected in addition to
the three mandatory marked blocks.  Its cap gap is therefore an exact
polynomial `Q(m)` of total degree at most three in at most four variables.

The verifier obtains every coefficient by exact finite differences, using
`320262` evaluations, and confirms that all profile constants are positive;
the minimum is `166`.  The lower coefficients need not be nonnegative.

## 4. Homogeneous cone certificate

Homogenize each cubic by

```text
F(t,x)=t^3 Q(x/t).                                  (7)
```

After deduplication there are `5160` distinct homogeneous cubics.  For every
one, the verifier finds an exponent `0<=N<=19` for which

```text
(t+x_1+...+x_d)^N F(t,x_1,...,x_d)                  (8)
```

has only nonnegative monomial coefficients.  This is an exact algebraic
certificate: at `t=1` the multiplying factor is positive, so (8) implies

```text
Q(x)=F(1,x)>=0 for all real x_i>=0.                 (9)
```

Thus every reduced compatible core is nonnegative.  Equations (4) and (9)
prove the arbitrary-phase theorem.

## Evidence

- [`Exact compatible-core certificate`](../../../results/type-a-pretorsion-combinatorics/rank_four_degree_three_newton_v1.md)
- Machine-readable exact output:
  `rank_four_degree_three_newton_v1.json`
- Verification program:
  [`rank_four_degree_three_newton.py`](../../../experiments/type-a-pretorsion-combinatorics/rank_four_degree_three_newton.py)

## Canonical implications

- Promote arbitrary-phase cap positivity in total Newton degree three from
  bounded evidence to an all-phase theorem.
- Reduce the live variable-layer boundary to Newton degrees zero through two.
- Record compatible protected letters, opposite-pair descent, and
  homogenized nonnegative-coefficient certificates as the mechanism for the
  next lower layers.
