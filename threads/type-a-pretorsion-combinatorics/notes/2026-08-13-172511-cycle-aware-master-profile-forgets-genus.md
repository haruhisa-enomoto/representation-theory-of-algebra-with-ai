# The cycle-aware master profile forgets terrain genus

Date: 2026-08-13T17:25:11+09:00
Agent: codex
Type: durable obstruction and exact witness
Strand: QNEG
Campaign: rational genus-one terrain series

## Summary

The cycle-aware Deb--Sokal master continued fraction cannot be specialized
to recover the terrain edge rank, even after restricting to D-cycles.  Two
explicit D-cycles on `[10]` have identical complete local profiles in that
master polynomial but have different terrain ranks and different genera.

This is `proved/agent` by the explicit calculation below.  It closes the
direct-specialization version of Claim 36's D-permutation route; it does not
rule out a genuinely finer cycle-aware continued fraction.

## 1. The retained master profile

Deb and Sokal's second master polynomial assigns the following local data to
a D-permutation:

```text
A_k       at each cycle valley,       k=ucross+unest;
B_(a,b)   at each cycle peak,          (a,b)=(lcross,lnest);
C_(a,b)   at each cycle double fall,   (a,b)=(lcross,lnest);
D_(a,b)   at each cycle double rise,   (a,b)=(ucross',unest').
```

It also records cycles and fixed-point pseudo-nestings.  See Bishal Deb and
Alan D. Sokal, *Classical continued fractions for some multivariate
polynomials generalizing the Genocchi and median Genocchi numbers*,
arXiv:2212.07232v1, source lines `5272--5347` in
`references/items/arxiv/2212.07232v1/source/genocchi_v2c.tex`.  In particular,
the source explicitly notes at lines `5309--5314` that upper crossings and
nestings at cycle valleys survive only through their sum.

## 2. Explicit collision

Consider the two one-line permutations

```text
sigma=(4,1,7,3,8,5,9,2,10,6),
tau  =(5,1,9,3,6,4,8,2,10,7).
```

Both are strict D-permutations on `[10]`, and each is one cycle.  Their
complete second-master local profile is the same:

```text
A_0:1, A_1:2,
B_(0,0):1, B_(0,1):1, B_(1,0):1,
C_(0,0):1, C_(0,1):1,
D_(0,0):1, D_(1,0):1.                              (1)
```

Nevertheless Claim 35's exact rank formula gives

```text
ell(sigma)=6,       g(sigma)=(6-5+1)/2=1,
ell(tau)=4,         g(tau)  =(4-5+1)/2=0.           (2)
```

Since both permutations have cycle weight one and no fixed points, (1)
means that they receive exactly the same monomial in the complete second
master polynomial, before any specialization.  Equation (2) therefore
proves that neither terrain rank nor terrain genus is a function of that
profile.

## 3. Scope of the obstruction

The obstruction is stronger than failure of the most obvious substitution:
no assignment of monomial weights to the existing `A,B,C,D` local states can
recover `ell` on D-cycles.  The continued fraction merges information that
the genus filtration genuinely needs.

The result does not contradict the Deb--Sokal theorem and does not obstruct
these possible routes:

- refine the cycle-aware Laguerre-digraph state so that the two witnesses
  separate;
- combine the non-cycle-aware full crossing fraction with an additional
  global cycle construction;
- work directly with terrain theta channels.

For the current campaign, the third route is now preferable: the positive
`W,Z` channel coordinates retain exactly the local crossing completion that
the cycle-aware master profile loses.

## 4. Verification

The existing deterministic crossing verifier checks strictness, one-cycle
status, the complete profile (1), the ranks, and the genera of both witnesses.
It also continues to exhaust all strict D-permutations through `n=6` for
Claim 35's original rank identities.

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/dumont_crossing_rank.py \
  --through 6 \
  --output-json \
  data/type-a-pretorsion-combinatorics/dumont_crossing_rank_v1.json
```

The witness appears under `cycle_master_rank_collision` in the JSON artifact
and is summarized in
`results/type-a-pretorsion-combinatorics/dumont_crossing_rank_v1.md`.

## Canonical implications

- Do not describe the existing cycle-aware master continued fraction as a
  prospective direct specialization for terrain genus.
- Keep a refined D-permutation state as a possible route, but prioritize the
  terrain edge-word/triangle-channel normal form for Claim 36.
