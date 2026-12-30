# The terrain edge rank is crossings plus lower joins

Date: 2026-08-13T16:21:41+09:00
Agent: codex
Type: proof, computation, and literature synthesis
Strand: QNEG

## Summary

Let `sigma` be a strict D-permutation on `[2n]`, equivalently a Dumont
derangement of the second kind, and let `ell(sigma)` be the Froese--Renken
edge rank of Claim 4.  Then

```text
ell(sigma)=cdfall(sigma)+ucross(sigma)+lcross(sigma).   (1)
```

Thus the rank transported from image-closed subcategories has a short
intrinsic arc-diagram interpretation: it counts the lower joins (cycle double
falls) and the ordinary upper and lower crossings.

For a D-cycle, Claim 31 defines the Hurwitz genus by

```text
g(sigma)={ell(sigma)-n+1}/2.
```

Since `cpeak+cdfall=n` for a strict D-permutation, (1) gives

```text
g(sigma)
 ={1-cpeak(sigma)+ucross(sigma)+lcross(sigma)}/2.      (2)
```

Equations (1)--(2) are `proved/agent`.  The standard inversion decomposition
used below is `proved/literature`.  Exact enumeration independently verifies
the identities on every strict D-permutation through `n=6`.

## 1. Two-row rank and arc statistics

Recall Claim 4's definitions.  If `p=sigma^(-1)`, put

```text
K=#{(a,b):a<b, p(a) is even, p(b) is odd},
I=inv(sigma(1),sigma(3),...)+inv(sigma(2),sigma(4),...),
ell=K-I-binom(n+1,2).                                 (3)
```

Write

```text
cross=ucross+lcross,       nest=unest+lnest.
```

Because `sigma` is strict, every odd position is an excedance and every even
position is an anti-excedance.  Therefore its odd-position arcs are upper
arcs and its even-position arcs are lower arcs.

### Lemma 1

```text
I=nest.                                                (4)
```

Indeed, take two odd positions `i<j`.  They form an inversion precisely when

```text
i<j<sigma(j)<sigma(i),
```

which is an upper nesting.  For two even positions `i<j`, they form an
inversion precisely when

```text
sigma(j)<sigma(i)<i<j,
```

which is a lower nesting.  These correspondences are reversible and exhaust
the two summands of `I`.

### Lemma 2

If `inv_cross` counts inversions whose two positions have opposite parity,
then

```text
K=inv_cross+binom(n,2).                                (5)
```

To see this, pair one even position `e` with one odd position `o`.  If
`e<o`, strictness gives

```text
sigma(e)<e<o<sigma(o).
```

The position pair is never an inversion, while the value pair
`sigma(e)<sigma(o)` always contributes to `K`.  There are `binom(n,2)` such
pairs.  If `o<e`, the position pair is an inversion exactly when
`sigma(o)>sigma(e)`, and this is exactly the condition that the associated
value pair contributes to `K`.  This proves (5).

Since every inversion is either internal to one row or crosses the rows,
(4)--(5) give

```text
ell
 =inv_cross+binom(n,2)-nest-binom(n+1,2)
 =inv-n-2nest.                                         (6)
```

## 2. Proof of the crossing formula

For a permutation without fixed points, the standard arc-diagram inversion
identity is

```text
inv=cval+cdrise+cdfall+cross+2nest.                    (7)
```

Deb and Sokal state (7), with the additional pseudo-nesting term needed in
the presence of fixed points, in *Classical continued fractions for some
multivariate polynomials generalizing the Genocchi and median Genocchi
numbers*, arXiv:2212.07232v1, TeX lines 3728--3741.  Their definitions of
the cycle classes and crossings are at lines 1824--1841 and 2081--2115.

The odd positions of a strict D-permutation are exactly its `n` excedances,
so

```text
cval+cdrise=n.                                         (8)
```

Substituting (7)--(8) in (6) proves (1).

There are likewise exactly `n` anti-excedances, hence
`cpeak+cdfall=n`.  Substitution in Claim 31's genus formula proves (2).

One immediate corollary is the exact crossing criterion

```text
g=0  iff cross=cpeak-1,
g=1  iff cross=cpeak+1.                                (9)
```

Thus the theta-core classification of Claim 32 is equivalently a
classification of one-cycle D-permutations having precisely two more
crossings than the genus-zero minimum relative to their cycle peaks.

## 3. Relation to known permutation refinements

The parity shadow of (2) is known in much greater generality.  Deb and Sokal,
*A remark on continued fractions for permutations and D-permutations with a
weight `-1` per cycle*, arXiv:2306.11500, Lemma 1.1, prove

```text
cyc=fix+cpeak+ucross+lcross mod 2.
```

For a fixed-point-free one-cycle permutation this says exactly that the
numerator in (2) is even.  Formula (2) upgrades that parity fact to the exact
Hurwitz genus on the D-cycle class.

The crossing and nesting statistics themselves are extensively refined in
Deb--Sokal and in Bishal Deb, *Continued fractions using a Laguerre digraph
interpretation of the Foata--Zeilberger bijection and its variants*,
Combinatorial Theory 5 (2025), no. 1, paper 9,
arXiv:2304.14487.  But the obstruction described in the introduction of
arXiv:2306.11500 remains directly relevant here: when the number of cycles is
tracked, their available fractions merge crossings and nestings at cycle
valleys, except at cycle weight `-1`.  Consequently (2) does not appear to be
a direct specialization of the recorded cycle-counting fractions.

A targeted catalog and web search found no statement of (1), (2), or the
corresponding genus polynomials.  This is a novelty screen, not a definitive
priority claim.  The genus here is the Hurwitz genus of the particular
Froese--Renken transposition factorization from Claim 31; it should not be
confused without proof with the standard genus assigned to an arbitrary
permutation relative to the long cycle.

## 4. Exact certificate

The deterministic verifier enumerates all strict D-permutations on `[2n]`
for `1<=n<=6`.  For every object it independently computes (3), inversions,
all four crossing/nesting counts, the cycle classification, and the number of
cycles.  It checks (4)--(8) objectwise and checks (2) on every D-cycle.  The
closed scope contains `10115` strict D-permutations and `2250` D-cycles.

The command is

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/dumont_crossing_rank.py \
  --through 6 \
  --output-json \
  data/type-a-pretorsion-combinatorics/dumont_crossing_rank_v1.json
```

The full certificate is summarized in
`results/type-a-pretorsion-combinatorics/dumont_crossing_rank_v1.md`.

## Canonical implications

- Add the intrinsic crossing formula for the Froese--Renken terrain rank.
- Add the cycle-peak/crossing formula for the D-cycle Hurwitz genus.
- Reframe the genus-one series as an exact crossing-excess enumeration.
