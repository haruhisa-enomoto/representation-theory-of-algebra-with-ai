# Two-sided defect supermodularity and the order-six cross kernel

Date: 2026-08-12T23:59:33+09:00
Agent: codex
Type: theorem with closed finite discriminator
Strand: BIP-I

## Summary

For every fixed subcategory size `r`, the non-image-closure defect is
supermodular under concatenation of orientation words.  If

```text
F_r(w)=binom(n(n+1)/2,r)-[q^r]R_I(Q_w;q),   |w|=n-1,
```

then for arbitrary binary words `A,B,C`,

```text
F_r(ABC)-F_r(AB)-F_r(BC)+F_r(B) >= 0.        (1)
```

More precisely, Claim 65's order-`2r` subsequence kernel gives an exact
positive formula for (1), and every term uses at least one letter of `A` and
one letter of `C`.  The dependence on the interior word `B` therefore has
subsequence order at most `2r-2`.  At rank four, the two-sided cross kernel
has order at most six.

Applied to the alternating-phase decomposition of an orientation, this gives
an exact interval-Moebius decomposition of the bipartite gap.  Thus rank-four
`BIP-I` reduces to a two-sided order-six inequality, rather than an arbitrary
number of unrelated phase interactions.

The supermodularity theorem and order reduction are `proved/agent` and
field-independent.  For the sharp rank-four cross inequality suggested by
Claim 72, exact exhaustion verifies strict positivity for all four endpoint
phase lengths in `{1,2}^2` and every binary interior word of length at most
fourteen, `131064` cases in total.  This latter scope is
`verified-computationally`, not an all-length proof.

## 1. Positive cross formula

Claim 65 gives universal nonnegative integers `K_(r,m)(u)` such that

```text
F_r(w)=sum_(m<=2r) sum_(u in {L,R}^m) K_(r,m)(u)N_u(w), (2)
```

where `N_u(w)` is the number of scattered occurrences of `u` in `w`.  For a
fixed word `u`, inclusion-exclusion across the three consecutive regions
`A,B,C` gives

```text
N_u(ABC)-N_u(AB)-N_u(BC)+N_u(B)
 =sum_(u=pvq; p,q nonempty) N_p(A)N_v(B)N_q(C).    (3)
```

The middle factor `v` may be empty.  Formula (3) simply partitions an
occurrence by its nonempty selected portions in the left and right regions.
Substituting (3) in (2) proves (1), since every summand is nonnegative.

Because `|p|,|q|>=1` and `|u|<=2r`, every `v` in (3) has

```text
|v|<=2r-2.                                         (4)
```

This proves the cross-kernel order reduction.

## 2. Phase-interval Moebius decomposition

Write `x_i=(-1)^i y_i` and let `A_1,...,A_h` be the maximal constant phases
of `y`, viewed as alternating blocks of the original orientation word `x`.
For a phase interval `[i,j]`, let

```text
D(i,j)=F_4(A_i...A_j)-F_4(Q_bip of the same length).
```

A single phase is alternating, so `D(i,i)=0`.  Define the two-sided phase
increment

```text
J(i,j)=D(i,j)-D(i,j-1)-D(i+1,j)+D(i+1,j-1),  i<j, (5)
```

with the empty term zero.  Ordinary interval Moebius inversion gives

```text
D(1,h)=sum_(1<=i<j<=h)J(i,j).                       (6)
```

Consequently, `J(i,j)>=0` for every phase interval would prove rank-four
bipartite maximality in full generality.  The same construction after
subtracting Claim 72's proposed first gap would prove the sharp
second-extremal law, with the adjacent two-phase intervals supplied by Claim
72.

The positive formula (3) applies to the `F_4` part of (5).  It shows that the
only remaining comparison is between a positive order-six cross statistic
of the actual interior orientation and the corresponding bipartite/candidate
cross value.  This is the exact kernel that must be polarized; the arbitrary
number of exterior phases has disappeared.

## 3. Closed endpoint-cross discriminator

The smallest parity representatives of an endpoint phase have lengths one
or two.  Fix such lengths `alpha,gamma` and an arbitrary nonempty binary
interior orientation word `B`.  Let `A` be the alternating word of length
`alpha` ending in the first direction of `B`, and let `C` be the alternating
word of length `gamma` beginning in the last direction of `B`.  Then both
joins are phase boundaries.  The certificate evaluates

```text
H_D(A,B,C)=D(ABC)-D(AB)-D(BC)+D(B)                  (7)
```

and the sharper value obtained by subtracting the analogous four-term cross
difference of Claim 72's proposed gap.

For every

```text
(alpha,gamma) in {1,2}^2,   1<=|B|<=14,
```

and every one of the `2^|B|` words `B`, both quantities are strictly
positive.  The verifier uses Claim 64's exact integral Fourier kernel and a
Walsh transform, not sampling.  The complete scope contains

```text
4 sum_(ell=1)^14 2^ell = 131064
```

endpoint/interior cases.  The minimum sharpened values remain positive in
every closed stratum.

This bounded result does not prove (7) for all interiors, but it sharply
discriminates the next proof mechanism: prove positivity of the universal
order-six cross kernel itself.  A naive ordinary-subsequence Moebius inversion
of that kernel is signed, so the successful certificate must exploit its
two-sided origin rather than demand termwise positivity in the ordinary word
basis.

## Evidence

- [`Rank-four endpoint-cross certificate`](../../../results/type-a-pretorsion-combinatorics/rank_four_endpoint_cross_v1.md)
- Machine-readable closed data:
  `rank_four_endpoint_cross_v1.json`
- Verification program:
  [`rank_four_endpoint_cross.py`](../../../experiments/type-a-pretorsion-combinatorics/rank_four_endpoint_cross.py)

## Canonical implications

- Add two-sided defect supermodularity and the `2r-2` cross-kernel reduction as
  Claim 74.
- Recast arbitrary-break rank-four `BIP-I` as positivity of one universal
  two-sided order-six cross kernel.
- Record strict endpoint-cross positivity through interior length fourteen as
  exact bounded evidence for the sharpened inequality.
