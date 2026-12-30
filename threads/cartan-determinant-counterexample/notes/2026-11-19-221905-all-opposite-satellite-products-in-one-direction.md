# All 600 opposite-satellite regular products in one direction

Date: 2026-11-19T22:19:05+09:00
Agent: /root/endomorphism (period and ranks), /root (reorientation)
Status: proved/agent for the period and rank transfer; the stated finite-matrix ranks are verified-computationally. Unaudited.

Take the [93-cell redistribution](2026-11-19-221143-ninety-three-regular-upper-transfers-and-the-old-product-rows.md) and reverse each of the previously surviving 529 opposite-satellite regular uppers. Its 71 newly filled opposite pairs already point from the increasing to the decreasing satellite. Thus each of the 600 opposite pairs has exactly one regular upper, always in that direction. Keep the 38 charged old brick exits, the 50 added late sink exits, old J and all other positions as before. Reversing a regular arrow between two satellites has zero Euler transfer in both directions, because every ordinary/private exiting module pairs to zero with the regular right-side brick. The determinant remains −1. The returning old middle has self first dimension two in either direction, and the endpoint regular cut dimensions are symmetric under rotation of the pair. Hence neither the weight-eight nor the weight-nine dimensions change.

## Earlier comparisons and next matrix

The lower source of a scalar one-upper triangle on an opposite pair is its unique four-lower necklace, via the unique midpoint on the other detour. The upper has no parallel lower and no reciprocal upper. Upon reversing it its new scalar triangle still has precisely this single input column. The old scalar row can therefore be exchanged for the new one up to a nonzero factor and cyclic sign, independently for all 529 pairs; the new ordinary product can use the identity exterior maps and scalar evaluation. This proves preservation of the earlier rank on the same open, even with coupling among other rows. There are no new scalar reciprocal upper mates. The two even earlier comparisons lack a coordinate on these nonincident upper slots.

The [rank and period verifier](../../../experiments/cartan-determinant-counterexample/verify_relocated_165.py) accepts `--all-increasing --full`.

## A decreasing detour before the scalar old head

Fix old i>j and use periods i→m→j→n→i, with m any of the six decreasing satellites, n any of the ten increasing satellites on the return, and a first cut at i. Use the two old first cofunctionals F₄₅,F₄₆ on the arrows at i. Use the scalar on the leaf-7 fiber at j, and scalar evaluations at the ordinary source or double source of each satellite. These are the normalized representatives of the single-mark calculation in the canonical 259-cell note. An old first and the physical m give 12 dimensions. The three parallel P rows at i→j impose at most six conditions, and its four uncrossed left leaves impose at most four: a particular quotient acts on the two old firsts by a single functional with a fixed residual cofunctional. Crossed and right leaves receive no ordinary product, and an old source quotient vanishes on these first cycles. Thus this half has a common kernel T of dimension at least two. The count of uncrossed leaves is exactly four on each decreasing arc, including both arcs with leaf counts (2,2,0).

In the other half the scalar at j kills all left leaf and source quotient maps strictly. The four old parallel P at j→i impose four scalar equations on n, preserving the final first cut at i. Their common kernel H has dimension at least 10−4=6. The tensor T⊗H accounts for all mergers through either m or n. A merger through the marked i is zero. A merger through scalar j would require an upper m→n, but all opposite arrows point n→m. An individual two-extension cannot act, since each adjacent pair of cuts has total degree at most one. This gives at least 12 eligible period tensors for every decreasing arc.

One can also allow three third old sites as n. Use their outside source-fiber scalar. The increasing-return P kernel then has dimension ≥13−4=9. In the m→n direction, no decreasing ordinary satellite has a regular exit to an unrelated old site, since such arrows were deleted in the original reverse-deletion profile. The 93-cell moves filled old→ordinary entrances only. A private-to-old late sink exit has zero value on the source fiber. For each remaining active private regular exit require both i-first coefficients of that physical (m,n) to vanish. If their number on the arc is e, this gives at least 18−2e period tensors. Taking the better of this result and the ten-satellite restriction gives the following bounds.

| i | j in increasing order | e in that order | period bounds |
|---|---|---|---|
| 1 | 0 | 2 | 14 |
| 2 | 0,1 | 2,0 | 14,18 |
| 3 | 0,1,2 | 1,5,0 | 16,12,18 |
| 4 | 0,1,2,3 | 4,2,1,1 | 12,14,16,16 |

At each fixed i the period spaces for the different j are disjoint in the square-zero lower quotient because the physical first satellite m determines j. Concatenate arbitrary tensors from their direct sum, ending with one fixed nonzero first cut at i. The joins across successive periods, including periods with different j, still meet the same positive i; the unchanged exterior terminal mark carried by a P product does not affect its kernel equations in the preceding period. All ordinary cut differentials and remaining positive faces vanish on the selected representatives, exactly as in the single-mark normalized-cancellation argument. Projection onto the square-zero lower quotient detects their independent tensor products. There are four suspended degree-two lower letters per period and r+1 old first marks, hence

    dim Tor_(9r+1)(DX₄,X₄) ≥ 58^r     (r≥1).

This establishes unbounded Tor for the two-stage source independently of the degree-seven cyclic estimates. It does not assume new higher operations across its lower intervals. If the previously proposed increasing-satellite to decreasing-satellite old-middle derivations remain, a return n→i→m' across a period boundary may now be read in their direction. The previous argument that opposite occupied products paired all their scalar cyclic words also no longer applies after reversal. Neither extension inherits this Tor or cyclic assertion without a further calculation.

Run `uv run python experiments/cartan-determinant-counterexample/verify_relocated_165.py --all-increasing --full`.
