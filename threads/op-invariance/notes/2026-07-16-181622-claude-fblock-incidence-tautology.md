Date: 2026-07-16T18:16:22+09:00
Agent: claude
Type: experiment+correction
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# F-block naive incidence is tautological; the boundary numerics are
# the content

Mechanical test of the convergence route (note 181352): for every
subset E of hereditary A3 and cyclic Nakayama rad^2 (n = 2, 3), check
"E closed <=> K_FF is a valid partial translation quiver" with
validity = unit diagonal + injective partial tau (+1 entries) + arrow
entries in {0,-1} + translation incidence within F.

Result and self-catch: EVERY subset passes this validity check
(counts 24+40 = 64, 9+7 = 16, 27+37 = 64 — full power sets).  The
check is TAUTOLOGICAL: incidence is inherited by restriction — when
tau z falls into E, z's column merely loses its +1 and looks
"projective-like", which naive IT-validity permits.  So there is no
purely combinatorial characterization of closure at the F-block level:
the E-boundary truncations are invisible to incidence, and the
QUANTITATIVE gates (unimodularity of K_FF, positivity of K_FF^{-1},
inward boundary -K_{E,F}K_FF^{-1} >= 0) are the actual content.

Positive residue: "closed => valid" holds trivially, so the
convergence program is refined, not refuted: the knitting-uniqueness
route must characterize WHICH tau-truncated partial quivers admit a
positive unimodular inverse pair — i.e. exactly Iyama's
invertible-pair/ladder theory ([I3] section 6, absorbed 2026-07-12)
applied to truncations, not bare incidence.  The sliver and the
(STAR) matching both live in that quantitative layer.

## Proposed ledger changes

- Record the tautology finding; convergence route's "validity" must
  mean invertible-pair data (quantitative), not incidence.
