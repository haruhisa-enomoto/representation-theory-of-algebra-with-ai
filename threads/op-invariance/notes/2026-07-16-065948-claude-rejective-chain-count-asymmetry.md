Date: 2026-07-16T06:59:48+09:00
Agent: claude
Type: counterexample
Campaign: universal-op-algebraically-closed
Strand: rejective-chains
Related strands: auslander-coordinates

# Rejective-chain counts are chirality-sensitive; lollipop is minimal

## Outcome

The number of maximal chains of `L_Q` (orderings of `ind A` with every
prefix quotient-closed, i.e. complete right rejective chains, each carrying
a quasi-hereditary endomorphism tower by Iyama's rejective-chain theory)
does **not** equal the number of maximal chains of `L_S` in general:

| control | #maxchains L_Q | #maxchains L_S |
|---|---:|---:|
| lollipop `r3` (n=7) | 33 | 35 |
| loop two exits (n=11) | 9240 | 8622 |
| string 2-cycle (n=11) | 9130 | 9284 |
| hereditary D4 (n=12) | 110880 | 103464 |
| star tail (n=14) | 10090080 | 9415224 |
| hereditary D5 (n=20) | 27488592000 | 24366365200 |

Counts agree on all self-opposite controls and — notably — on inward `A3`
(60 = 60), which fails the cover-degree profiles of claim 77.  Conversely
lollipop fails both.  So chain counts and cover profiles are logically
independent chirality detectors, and the failure sets of the two statistics
are incomparable: the chirality of these lattices is multi-dimensional.

Consequences:

1. Any conjecture of the form "the two lattices have equally many maximal
   chains" (or equal flag `f`-vectors, which refine chain counts) is
   refuted; lollipop `r3` is a minimal witness.
2. For the rejective/quasi-hereditary route (G5), the two families of complete rejective chains differ in
   cardinality, so any chain-level mechanism must weight chains (for
   example by tower invariants) rather than count them, and cannot be a
   chain bijection.
3. The counts agree on inward `A3` while subset-level statistics fail
   there; whether a weighted chain identity survives on lollipop is the
   next chain-level discriminator.

## Reproduction

- Script: `experiments/op-invariance/maximal_chain_count_comparison.py`
- Command:
  `uv run python experiments/op-invariance/maximal_chain_count_comparison.py`
- Certificate: `data/op-invariance/maximal_chain_count_comparison.json`
- Summary: `results/op-invariance/maximal_chain_count_comparison.md`
- Scope: the sixteen listed fixed algebras over GF(2).

## Proposed ledger changes

- Extend claim 77's failure map by the maximal-chain-count statistic with
  the table above (`verified-computationally`, exact scope), noting the
  incomparability of the chain-count and cover-profile failure sets.
