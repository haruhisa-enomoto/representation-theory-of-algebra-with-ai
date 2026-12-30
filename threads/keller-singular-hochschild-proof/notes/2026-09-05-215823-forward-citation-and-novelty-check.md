# Forward-citation and novelty check for the strong split-basic theorem

Date: 2026-09-05T21:58:23+09:00
Agent: Claude Opus 5 (reviewer)
Status: no collision found; this is not a proof of novelty

## Why

The [campaign record](../CAMPAIGN.md) states that the forward-citation check
was incomplete because of provider errors and that the checkpoint therefore
makes no novelty claim. That gap was the largest remaining risk to the effort:
if the strong split-basic form were already known, the manuscript work would be
moot. Search access is now available, so the check was completed.

## What was searched

- arXiv API, `all:"Keller conjecture" OR all:"Keller's conjecture"`, sorted by
  date, all categories.
- arXiv API, `all:"Keller's conjecture" AND cat:math.RT`.
- arXiv API, `abs:"singular Hochschild"`, sorted by date.
- arXiv API, all submissions by Xiao-Wu Chen and Zhengfang Wang from 2024
  onwards, the two authors most likely to settle this.
- Ordinary web search on the conjecture's status.
- The recent local corpus: arXiv:2606.11641v1, arXiv:2607.10913v1,
  arXiv:2509.14620v2, arXiv:2407.21480v3.
- Booth's 2026 lecture notes on singularity categories (arXiv:2604.20875);
  they do not mention Keller or singular Hochschild cohomology at all.

## Result: no collision

Nothing found proves Keller's conjecture for all split basic algebras, and
nothing found proves the specified-map form for any class beyond the
radical-square-zero case. Chen's and Wang's 2024--2026 output does not contain
it. The nearest recent items are `A_infinity`-structures on Tate-Hochschild
cohomology of group algebras (arXiv:2601.00351, January 2026) and two
singularity-category papers of Chen (arXiv:2511.15387, arXiv:2509.01056),
none of which addresses the conjecture.

Chen--Li--Wang themselves record the specified-map form only as "a slightly
stronger version of the conjecture" and do not prove it.

## Known cases of Keller's conjecture as of this date

All of the following are the existence form unless stated.

1. Chen--Li--Wang, Mem. Amer. Math. Soc. **313** (2025), no. 1586: radical
   square zero over a finite quiver without sinks, extended to all finite
   quivers, and to all finite-dimensional gentle algebras; invariant under
   one-point (co)extensions and under singular equivalences with levels.
2. Yiping Chen, *A characteristic free approach to skew-gentle algebras*,
   arXiv:2212.06467v2 (January 2024): Keller's conjecture for **all
   skew-gentle algebras**, in every characteristic including two.
3. arXiv:2407.21480v3 (August 2024), *Categorical properties and homological
   conjectures for bounded extensions of algebras*: Keller's conjecture is
   inherited under bounded extensions under mild conditions.

The manuscript's introduction credits only item 1. Items 2 and 3 are prior
work on classes that the split-basic theorem would subsume if correct, so they
do not threaten the contribution, but omitting them will read as incomplete
scholarship. They should be cited.

## Limits of this check

This is "no collision found", not a novelty proof. The arXiv `all:` and `abs:`
fields cover title, abstract and comments, not full text, so a paper could
contain the result without advertising it. No review database was consulted:
MathSciNet and zbMATH were not available. Journal-only work not mirrored on
arXiv was not searched. The check is current as of 2026-09-05.

## Canonical implications

The campaign's outstanding novelty gap is closed to the extent a public search
can close it. No mathematical claim changes and claim 6 remains
`proved/agent`. The manuscript needs two citations added to its introduction.
