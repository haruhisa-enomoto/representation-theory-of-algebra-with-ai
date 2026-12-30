Date: 2026-07-16T11:59:05+09:00
Agent: claude
Type: computation
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot
Related strands: mesh-pivots, translation-quivers

# Mesh reciprocity is reversal-invariance and appears exact at validity

## Structural identity

For a finite valued translation quiver with mesh matrix
`K = I + T_tau - A` (tau-part plus arrow matrix, projective columns
lacking the tau term), translation incidence makes the tau-part transpose
correctly, giving

    K^T  =  the mesh matrix of the REVERSED translation quiver

(arrows reversed, tau inverted, projectives and injectives exchanged).
Hence claim 93's reciprocity `Q_num(H,q) = Q_num(H^T,q)` is exactly the
statement that the graded numerical family is invariant under quiver
reversal — the numerical analogue of the ladder-profile reversal
statement of this campaign's earlier phase, now in Hom/Schur coordinates.

## Two sweeps

`experiments/op-invariance/mesh_pivot_reciprocity_sweep.py` (440 knitted
translation quivers, caps 8 and 11, plus three real AR anchors): the
reciprocity FAILED on 25 specimens — and every single failure violates
translation incidence (`d'_(y,x) != d_(tau x, y)`), i.e. is not a valid
valued translation quiver in the sense of [IT2] Definition 1.7; all
anchors pass.  The generator's rare incidence-broken outputs (about 2%)
account for all failures.

`experiments/op-invariance/valid_tq_reciprocity_sweep.py` (660 VALID
Definition-1.7 translation quivers, all with unimodular mesh matrix,
stratified by the full Igusa--Todorov numerical realizability test A--D):

| IT A--D | Hom-like `H` | reciprocity | count |
|---|---|---|---:|
| false | false | true | 128 |
| false | true | true | 473 |
| true | true | true | 59 |

**Zero failures.**  In particular 601 specimens fail IT A--D (are not
mesh-realizable as AR quivers) and still satisfy the reciprocity, and 128
do not even have entrywise-nonnegative `H`.

## Consequence: a purely combinatorial conjecture

> **Valid-mesh reciprocity conjecture.**  For every finite valued
> translation quiver satisfying [IT2] Definition 1.7 whose mesh matrix is
> unimodular, the graded numerical family of claim 93 is
> reversal-invariant: `Q_num(K^{-1}, q) = Q_num(K^{-T}, q)`.

Evidence: the 660-specimen sweep, the 18-control battery of claim 93, and
the sharp failure boundary exactly at broken incidence.  If this
conjecture holds, then — combined with the knitting lemma — OP follows
for every representation-finite algebra, and the proof obligation is a
statement about integer matrices with mesh structure: no realizability,
no module category, no numerical IT conditions.  Translation incidence is
the sole load-bearing hypothesis, which strongly suggests a proof by a
local pivot/involution exploiting the incidence symmetry (the mesh
columns are what make `K` and `K^T` conjugate-shaped); note the pointwise
families still differ, so the mechanism must be graded, not a vertex
permutation — consistent with claim 77.

Caution: random knitting samples a particular region of valid translation
quivers (loop-free, valuation `(1,1)`, small caps); loops, higher
valuations, and stable tubes are untested.  Next discriminators: sweep
valued/multiplicity-2 and loop-carrying valid quivers (e.g. from real
Nakayama/lollipop AR quivers and hand-built tubes), and attempt the
smallest exhaustive verification (all valid translation quivers with
`n <= 5`, enumerated rather than sampled).

## Relation to the earlier ladder-profile refutation

The earlier campaign phase refuted ladder-profile reversal-invariance for
"general translation quivers under axiom tiers A0--A7"; the present data
shows those axiom tiers do not imply Definition-1.7 incidence, and every
new reciprocity failure is incidence-broken.  Whether the old
ladder-profile counterexamples were also incidence-broken should be
rechecked; if so, both statements may in fact hold at exact validity, and
the incidence axiom is the true boundary in both languages.

## Reproduction

- `uv run python experiments/op-invariance/mesh_pivot_reciprocity_sweep.py`
  -> `data/op-invariance/mesh_pivot_reciprocity_sweep.json`,
  `results/op-invariance/mesh_pivot_reciprocity_sweep.md`
- `uv run python experiments/op-invariance/valid_tq_reciprocity_sweep.py`
  -> `data/op-invariance/valid_tq_reciprocity_sweep.json`,
  `results/op-invariance/valid_tq_reciprocity_sweep.md`
- Seeds fixed in the scripts; exact rational linear algebra throughout.

## Proposed ledger changes

1. Extend claim 93's evidence with both sweeps and add the structural
   identity `K^T = mesh matrix of the reversed quiver` (audited above) at
   `proved/agent`.
2. Register the valid-mesh reciprocity conjecture as the exact target of
   the reciprocity gate (O14), with the failure boundary (broken
   incidence) and the untested sectors (valuations, loops, tubes,
   exhaustive small `n`) as its adversarial scope notes.
3. Record that the reciprocity gate needs no IT numerical conditions on
   all current evidence; the knitting gate is where realizability enters.
