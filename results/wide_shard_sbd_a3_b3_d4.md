# Explicit symmetric Boolean decompositions of Ψ(A₃), Ψ(B₃), Ψ(D₄)

Date: 2026-07-02
Time: 16:02 JST

Constructed and exactly verified (partition; induced Boolean blocks;
rank-symmetric placement) by `scratchpad sbd_construct2.py`; explicit
decompositions saved to `data/wide_shard_sbd_a3_b3_d4.json`. Convention: SBD
in the SUBPOSET sense (blocks are induced Boolean subposets, not intervals);
this implies a symmetric chain decomposition, hence Peck.

## Results

- Ψ(A₃) = wide(Π(A₃)): skeleton B₃ (the zero-core / Serre fiber) + 8 B₁
  blocks. γ = (1, 8) ✓.
- **Ψ(B₃): skeleton B₃ + 20 B₁ blocks — the first SBD for a shard
  intersection order beyond type A and the ad-hoc D₄ example** (status doc
  §2: "other types open"). γ = (1, 20) ✓ (Whitney (1,23,23,1)).
- Ψ(D₄): skeleton B₄ + 40 B₂ blocks + 16 B₀ singletons, independently
  re-deriving the known shape 1·B₄ + 40·B₂ + 16·B₀. γ = (1, 40, 16) ✓.

## Exchange empirics (D₄ block classification vs core strata)

Classifying each block member by (rank of core, |supp core|, #free simples):
in the found solution 38 of 40 B₂-blocks span 4 distinct P1-fibers; even the
6 centered B₂-fibers do not survive as blocks. Occurring block types include
the sincere quad ((1,4,0);(2,4,0),(2,4,0);(3,4,0)) ×10 and heavily mixed
types using off-center fiber-tops as block-tops. Together with the earlier
6/12 maximum for direct fiber-pair merges, the lesson for the general
Exchange Lemma: it is a global flow that breaks fibers freely; the P1/P2
stratification governs the NUMERICS (block profile = γ-vector, localized by
P2 to support classes), not the block boundaries.

## Notes

- The γ-identity: any SBD has block profile = γ-vector; so these
  constructions realize γ(Ψ(B₃)) = (1,20) and γ(Ψ(D₄)) = (1,40,16)
  structurally.
- Next structural question: the minimal-fiber-breaking SBD, and whether the
  Foata–Strehl valley-hopping SBD of Ψ(S_n) (Petersen) respects cores —
  candidates for the canonical general exchange.
