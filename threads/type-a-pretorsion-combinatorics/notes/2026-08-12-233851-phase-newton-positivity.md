# Alternating-phase Newton positivity through five breaks

Date: 2026-08-12T23:38:51+09:00
Agent: codex
Type: theorem with closed finite certificate
Strand: BIP-I

## Summary

Write the arrow signs as

```text
x_i=(-1)^i y_i
```

and decompose a nonconstant `y`-word into its maximal constant phases.  If it
has `h` phases, write their positive lengths as

```text
L_j=2a_j+epsilon_j,   a_j>=0,   epsilon_j in {1,2}. (1)
```

Here `epsilon_j=1` and `2` encode odd and even phase length.  Let

```text
D_epsilon(a)
 =[q^4]R_I(Q_bip;q)-[q^4]R_I(Q_(epsilon,a);q).
```

For every number of phases, `D_epsilon(a)` is an exact polynomial of total
degree at most six on each parity chamber.  For every `2<=h<=6`, its
multivariate Newton expansion

```text
D_epsilon(a)
 =sum_(|r|<=6)c_(epsilon,r) product_j binom(a_j,r_j) (2)
```

has

```text
c_(epsilon,r)>=0.                                    (3)
```

There is a sharper statement.  Let `g_n` be Claim 72's proposed first
nonzero gap below the bipartite rank-four coefficient.  For the same complete
range `2<=h<=6`,

```text
D_epsilon(a)-g_n
 =sum_(|r|<=6)d_(epsilon,r) product_j binom(a_j,r_j),
d_(epsilon,r)>=0.                                    (4)
```

When `3<=h<=6`, the constant coefficient `d_(epsilon,0)` is strictly positive
in every parity chamber.  Thus every orientation with two through five phase
breaks is strictly farther below the bipartite coefficient than Claim 72's
endpoint one-break orientations.  Together with Claim 72, this proves both
rank-four bipartite maximality and the sharp second-extremal law for every
orientation whose deviation word has at most five phase breaks, in arbitrary
path rank.

The degree-six theorem and the consequence of Newton positivity are
`proved/agent`.  The complete coefficient tables in (2)--(4) for `2<=h<=6`
are `verified-computationally` by exact integer arithmetic.  The result is
field-independent.

## 1. The universal degree-six phase bound

Claim 64 writes the nonconstant rank-four Fourier kernel as a sum over even
supports of sizes `d=2,4,6`.  After multiplication by the alternating base
character, a support `S` contributes to the gap only when

```text
product_(i in S)y_i=-1.                              (5)
```

The coefficient polynomial on a support of size `d` has total degree

```text
8-d:   6,4,2 for d=2,4,6.                            (6)
```

We use the elementary alternating-sum lemma: on a fixed endpoint-parity
chamber, summing a polynomial of degree `e` over an ordered `k`-subset of an
interval with weight `(-1)^(sum positions)` produces a polynomial in the
half-length of degree at most `e+floor(k/2)`.  One proof pairs consecutive
positions.  For a constant weight the generating factor is
`(1-z^2)^a` times an endpoint factor; applying position-moment operators for
a polynomial weight raises the degree only by its polynomial degree.

Partition a support among the `y`-phases and apply this lemma in every phase.
Condition (5) says that the total number of selected arrows in negative
phases is odd.  Since `d` is even, the total in positive phases is also odd.
Hence at least two phase multiplicities are odd, and

```text
sum_j floor(k_j/2) <= (d-2)/2.                       (7)
```

Combining (6)--(7), the contribution of a size-`d` support assignment has
degree at most

```text
(8-d)+(d-2)/2 = 7-d/2 <= 6.                         (8)
```

There are finitely many assignments for fixed `h`, proving the universal
degree-six phase bound.  Claim 72's `g_n` has degree five on each parity
chamber, so the excess in (4) also has degree at most six.

## 2. Closed Newton certificate

For `h` variables, the points

```text
a_j>=0,   sum_j a_j<=6
```

are unisolvent for total degree at most six and are naturally adapted to the
Newton basis.  The certificate evaluates Claim 64's Fourier kernel after the
integral scaling `7680` at every such point, then takes exact multivariate
forward differences at the origin.  It separately certifies the gap and the
second-gap excess.

The complete closed scope is:

| phases | breaks | parity chambers | coefficients per chamber |
|---:|---:|---:|---:|
| 2 | 1 | 4 | 28 |
| 3 | 2 | 8 | 84 |
| 4 | 3 | 16 | 210 |
| 5 | 4 | 32 | 462 |
| 6 | 5 | 64 | 924 |

All `78,064` determining values are included in the machine-readable
certificate through their Newton transforms.  Every gap and excess
coefficient is nonnegative.  The minimum scaled excess constants for
`h=3,4,5,6` are respectively

```text
284160, 2557440, 11965440, 42816000,                 (9)
```

so strictness in (4) does not depend on any higher coefficient.  As targeted
sanity checks, the verifier evaluates every parity chamber on every
degree-seven coordinate axis, `640` further exact values in total, and
recovers them from the degree-six Newton expansions.

## 3. Why this bypasses failed phase-merger induction

Claim 65 exhibits two-break deviation words for which neither adjacent phase
merger improves the coefficient.  That does not obstruct (2): Newton
positivity is global in the phase lengths and does not require a monotone path
through phase-merger moves.  In particular, the recorded word

```text
y=+++--+++++++
```

lies in the proved `h=3` stratum even though its two endpoint mergers both
move in the wrong direction.

The new reduction also isolates the remaining all-rank problem precisely.
For arbitrary `h`, degree six means a Newton multi-index marks at most six
phases, but arbitrarily many zero-order parity phases may lie between them.
The next target is therefore a finite-state transfer through the unmarked
parity phases proving that all coefficients `c_(epsilon,r)` and
`d_(epsilon,r)` remain nonnegative.  This is an exact regular-language
problem, not a limiting or approximation problem.

## Evidence

- [`Rank-four alternating-phase Newton certificate`](../../../results/type-a-pretorsion-combinatorics/rank_four_phase_newton_v1.md)
- Machine-readable coefficient tables:
  `rank_four_phase_newton_v1.json`
- Verification program:
  [`rank_four_phase_newton.py`](../../../experiments/type-a-pretorsion-combinatorics/rank_four_phase_newton.py)
- Reusable exact kernel:
  [`type_a_rank_four.py`](../../../lib/python/subcat/type_a_rank_four.py)

## Canonical implications

- Add the universal degree-six phase-polynomial bound and Newton positivity
  through five breaks as Claim 73.
- Upgrade the sharp second-extremal theorem from one break to every orientation
  with at most five phase breaks.
- Refocus rank-four `BIP-I` on a finite-state transfer for zero-order parity
  phases in the universal Newton kernel.
