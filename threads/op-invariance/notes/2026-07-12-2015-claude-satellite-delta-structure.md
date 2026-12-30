Date: 2026-07-12 20:15 JST
Agent: claude
Type: computation

# The per-satellite delta structure of (PKT): almost-everywhere ±1, boundary-supported

Addendum to `2026-07-12-2005-claude-round5-closing-pinned-identity.md`.
Exact per-satellite contributions to the pinned per-orbit identity
(`satellite_exact.py`, derived directly from the verified per-mesh
formulas, both sides, all 16 algebras; per-orbit totals re-asserted equal):

- The difference `δ(s) = Q_s(O) − S_s(O)` is `±1` in 226 of 230 nonzero
  instances (four `±2`s).
- `s ∈ P∖I`: always `δ ≥ 0` (90 × `+1`, 3 × `+2`): projective satellites
  over-count on the Q-side, typically with incidence set `E(s) = {L−1}` —
  they feed ONLY the strict projective `y_{L−1}` (i.e. they are radical
  summand partners at the end mesh).
- `s ∈ I∖P`: always `δ ≤ 0` (82 × `−1`, 1 × `−2`), typically with
  `E(s) = ∅` — injective SPECTATORS (counted by the S-wall term
  `|I ∖ (C∪B′)|` without touching the strand).
- Interior satellites: both signs (33 × `−1`, 21 × `+1`), supported on
  mid-strand incidences (e.g. `E = {2}`).

Worked orbit (D4_star, `L = 5`, heads `[4,5,8,9,0,1]`): deltas
`+1, +1, +1` (the three projectives feeding `y₄ = 0` — its radical
summands other than the strand), `−1` (the injective `y₀ = 4` as an
S-spectator), `−1, −1` (two interior satellites hitting `y₂`): sum `0`.

Reading: the (PKT) proof's final lemma is a per-orbit conservation law

```text
#{P-feeders of the end projective, off-strand, uncancelled}
  = #{I-spectators} + #{interior mid-hitters with δ = −1}
    − #{interior mid-hitters with δ = +1} (± the rare ±2 events),
```

whose two sides should both compute the same wall statistic of the orbit
(e.g. via `|rad y_{L−1}|`-type mesh additivity at the end meshes against
the `|I| = |P|`-normalized spectator counts). All quantities are now
two-mesh-local at the orbit ends; the interior contributions telescoped
away in the data exactly as the strand analysis predicts. Round 6:
write the wall-form expansions of the four end meshes (`M₀, M₁` and
`M_{L−3}, M_{L−2}`), derive δ(s) case-by-case (finitely many boundary
incidence patterns), and sum — plus the separate small-`L ∈ {2,3,4}`
verifications and the cyclic-orbit sector.

## Proposed ledger changes

None (working data note).
