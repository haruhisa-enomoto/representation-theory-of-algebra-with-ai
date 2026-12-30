Date: 2026-07-12 14:28 JST
Agent: claude
Type: proof

# Theorem (K): the uniform k-clique wall-pairing — the level-independent engine

First deliverable of the τ-mesh calculus program
(`2026-07-12-1352-claude-tau-mesh-calculus-program.md`). This single
statement contains, as its `k = 1, 2, 3` instances, the wall identities
that powered corank 1, corank 2 and the corank-3 undecorated theorem — the
sliding argument is level-independent.

## Statement

Let `Q` be a finite translation quiver with no loops and no multiple
arrows (mesh property `N⁻(y) = N⁺(τy)` for nonprojective `y`; `Q^p`,
`Q^i` the projective/injective vertices). A **transitive k-clique** is a
tuple `(s_{k−1}, …, s_1, s_0)` of vertices with an arrow `s_j → s_i` for
all `j > i` (`k = 1`: a vertex; `k = 2`: an arrow; `k = 3`: a transitive
triangle). Call `s_0` its sink, `s_{k−1}` its source.

> **THEOREM (K).** For every `k ≥ 1`:
>
> ```text
> #{transitive k-cliques: sink ∈ Q^p, no other vertex ∈ Q^i}
>   = #{transitive k-cliques: sink ∈ Q^i, no other vertex ∈ Q^i},
> ```
>
> and by applying this to the reversed translation quiver, the mirror
> identity with sources and `Q^p`-side conditions.

Instances: `k = 1` is `|Q^p| = |Q^i|`; `k = 2` is
`#(noninjective→projective) = #(noninjective→injective)` (the refined
level-2 wall identity behind corank 2 and the bad-chain count); `k = 3`
is the sliding-triangle identity of ledger row 33(i).

## Proof

Rotation: for a transitive k-clique `T = (s_{k−1}, …, s_0)` with
nonprojective sink, set `ρ(T) := (τs_0, s_{k−1}, …, s_1)`. Meshing each
arrow `s_i → s_0` at `s_0` gives the arrows `τs_0 → s_i`, and the
remaining arrows are kept, so `ρ(T)` is again a transitive k-clique; `ρ`
is inverted by the dual rotation at the source (meshing at the
noninjective source). Iterating `ρ` slides the clique along a spiral: an
orbit `T_0, …, T_M` is encoded by a vertex sequence `(s_i)_{0 ≤ i ≤ M+k−1}`
with `s_{i+k} = τ(s_i)` and `T_i = (s_{i+k−1}, …, s_i)`.

For a maximal non-cyclic orbit:

- forward wall: `s_M ∈ Q^p` (else `T_{M+1}` exists), and `s_i ∉ Q^p` for
  `i < M` (else the orbit stopped earlier); indices `M+1, …, M+k−1` are
  unconstrained;
- backward wall: `s_{k−1} ∈ Q^i` (source of `T_0`), and `s_j ∉ Q^i` for
  `k ≤ j ≤ M+k−1` (the source of `T_{j−k+1}`, which has a predecessor);
  indices `0, …, k−2` are unconstrained.

Count the left side inside the orbit: the only sink-position in `Q^p` is
`i = M`, and its side condition (`s_{M+1}, …, s_{M+k−1} ∉ Q^i`) holds
automatically iff `M ≥ k−1`, while for `M < k−1` the guaranteed
`s_{k−1} ∈ Q^i` lies among those positions and spoils it. Count the right
side: a sink-position `j` with `s_j ∈ Q^i` must have `j ≤ k−1`; for
`j < k−1` the side condition is spoiled by `s_{k−1} ∈ Q^i`; for
`j = k−1` (which is a sink-position iff `M ≥ k−1`) the side condition
(`s_k, …, s_{2k−2} ∉ Q^i`) is automatic. So each non-cyclic orbit
contributes `[M ≥ k−1]` to BOTH sides. Cyclic orbits meet neither wall
class (every vertex is eventually a sink- and a source-position, so no
vertex lies in `Q^p` or `Q^i`) and contribute `0 = 0`. Summing over
orbits proves (K). ∎

(Distinctness of clique vertices is automatic from loop-freeness;
multiplicity-freeness makes cliques plain vertex tuples. The proof is the
corank-3 §3-Step-6 argument with `3` replaced by `k`.)

## Verification (paired artifacts)

`experiments/op-invariance/kclique_wall_pairing_check.py` +
`data/op-invariance/kclique_wall_pairing_check_v1.json` +
`results/op-invariance/kclique_wall_pairing_check_v1.md`:

- the 16 real AR quivers of the corank-3 dataset, `k ≤ 5`: all pass —
  but `k ≥ 3` is VACUOUS there (chords jump two levels of the local
  ZΔ-grading, so transitive triangles do not occur in these quivers);
- therefore also 400 random knitted translation quivers (mesh property
  machine-verified per quiver; nested projective flags seeded so that
  deep chords occur): all pass with non-vacuous instances at
  `k = 2` (360 quivers), `k = 3` (40), `k = 4` (3);
- bonus: the corank-3 undecorated identity (row 33 context) re-verified
  with `Δ = 0` on all 400 random translation quivers, supporting its
  stated translation-quiver generality.

## Remarks

1. The vacuity observation is itself structurally interesting: transitive
   triangles in `Γ_A` require a projective (or injective) whose radical
   (socle-quotient) contains an arrow-connected pair — "chord creators".
   In their absence the corank-3 T-terms vanish identically, which is why
   the 16-algebra dataset never exercised them.
2. For the unification program, (K) is the wall engine. What remains
   level-specific in the corank tower is (i) the characterization of
   deletable k-sets and (ii) which (j ≤ k)-point configurations appear in
   the undecorated split with which signs. Next test: corank 4's
   undecorated part should be expressible in vertex-, arrow-, triangle-
   and 4-clique-counts plus mixed cherry terms, all paired by (K)-type
   identities.

## Proposed ledger changes

None without owner instruction. If recorded: extend row 33(i) to (K) as
stated (all `k`, any finite loop-free multiplicity-free translation
quiver), citing this note and the paired verification artifacts.
