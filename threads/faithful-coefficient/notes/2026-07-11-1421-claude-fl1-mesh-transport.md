# FL1 mesh-transport law: unrolling identities, the edge taxonomy, and the wall

Date: 2026-07-11
Time: 14:21 JST
Agent: claude
Type: proof

Continues `2026-07-11-1412-claude-fl1-defect-hypergraph.md` (same session). The
data references are to the regenerated
`data/faithful-coefficient/faithful_defect_hypergraph.json`, which now also
carries tau, tau^-, SigmaTau, and the AR quiver per case (`maps.ar_arrows`).

## Proved lemmas (short proofs, mesh toolkit of the corank-2 theorem)

Throughout `A` rep-finite; for the mesh statements assume the corank-2
theorem's standing hypotheses (algebraically closed base; no loops in the AR
quiver; every non-iso map between indecomposables into `y` factors through the
minimal right almost split `g: E(y) -> y`).

**L7 (projective/injective kill characterization).** For a projective
outsider `P_v = e_vA ∈ X_Q` and `y ∈ X_Q ∖ {P_v}`:
`P_v kills y ⟺ V(y) := top(y)/t_I(y) is nonzero and S_v-isotypic.`
Proof: `Hom(P_v, y) = y·e_v`, whose image in `top(y)` is the full `v`-block
(every top element at `v` lifts), and only the `v`-block. So the trace of
`P_v` covers `V(y)` iff `V(y)` lives entirely at `v`. Dually the injective
`I_v ∈ X_S` S-kills `y ⟺` the socle part `V_S(y) = r_P(y) ∩ soc(y)` is
nonzero and `S_v`-isotypic. In particular the projective-source kill relation
is completely determined by defect-top isotypes.

**L8 (kill unrolling).** For `y ∈ X_Q` nonprojective with AR sequence
`0 -> τy -> E(y) -g-> y -> 0` and any outsider `x ≠ y`:
`x kills y ⟺ Tr_{I⊕x}(E(y)) + τy = E(y)`.
Proof: every map `z -> y` with `z ≇ y` indecomposable factors through `g`, so
`Tr_{I⊕x}(y) = g(Tr_{I⊕x}(E(y)))`, and `g(W) = y ⟺ W + ker g = E(y)`.
(For `y` projective there is no kill: L4 of the previous note.)

**L9 (defect mesh recursion).** `D(y) = y/Tr_I(y) ≅ D(E(y)) / [image of τy]`,
where `[image of τy]` is the image of `τy ⊆ E(y)` in `D(E(y)) =
E(y)/Tr_I(E(y))`. Dually `r_P(y) = f^{-1}(r_P(E'(y)))` along the minimal left
almost split `f: y -> E'(y)` for `y` noninjective. So both defect systems are
determined by mesh-local recursions with opposite boundary conditions
(projectives resp. injectives).

**L10 (adjacency transport).** For `x` noninjective, `y` nonprojective:
`x | E(y) ⟺ y | E(τ^- x)` (mesh symmetry `irr(x,y) ≅ irr(τy,x)` applied
twice). So AR-adjacency of a kill pair transports with SOURCE shifted by
`τ^-` and VICTIM FIXED — the shape observed in the data.

## The measured transport law and its complete failure taxonomy

Define the predicted S-edge of a Q-kill edge `(x,y)` as `(τ^- x, y)`. On the
nine-algebra battery (JSON `maps` + kill edges; all statements certified):

- **Perfect cases** (D4, loop_two_exits, star_tail, string_cycle partial,
  Auslander partial): every non-anomalous predicted edge IS an S-edge and
  vice versa for the transported part.
- **Failure modes — the complete list observed:**
  1. *Diagonal collision*: `τ^- x = y` (D4 `(1,9)`, loop `(1,8)`, star
     `(1,11)`, bowtie `(3,7)`, Auslander `(19,12)`, `(20,15)`): the predicted
     edge is a self-kill and is dropped; the source usually survives as a
     killer via its other victims.
  2. *Core landing*: `τ^- x ∈ K_S` (lollipop `(1,7)` with `τ^-P_1 = S_2`;
     Auslander `(17,12)`, `(18,15)` with `τ^-17 = 8`, `τ^-18 = 21` in the
     S-core): the predicted source is not an outsider; the kill is repaired
     by a DIFFERENT source (lollipop: the injective `I_2`).
  3. *Cover failure*: adjacency transports but the covering condition fails
     at the shifted pair (bowtie `(7,10)`, `(7,11)`; Auslander `(12,16)`,
     `(15,13)`); repaired by vertex-paired plain kills (bowtie: `I_3`'s
     socle-kills replace `P_3`'s top-kills, per L7).
- **Depth stratification**: kills with `x | E(y)` ("depth 1") vs deeper
  certificates: Auslander_kx3 has 26 of 40 Q-kills at depth ≥ 2 and is the
  only case where the pointwise law degrades badly (12/40 edges transported)
  — while ALL aggregate killer counts still match (12/12).
- **The τ-orbit anatomy of the deep case**: the four modules where the
  refined pointwise law fails on Auslander_kx3 form a single τ-orbit
  `8 -> 17 -> 21 -> 18 -> 8`; 17, 18 are outsiders on BOTH sides, 8, 21 are
  in BOTH cores. The τ-walk threads the orbit through the cores, so no
  pointwise correspondence can survive; the orbit-aggregate compensates.

## The wall, named

The FL1 mechanism is now precisely: killer counts are the aggregate of a
mesh-walk transport (source `τ^-`-shifted, victim fixed) that is exact away
from three boundary configurations, each of which preserves counts but not
edges. Proving FL1 along this route requires an INDEX that is stable along
τ-orbits threading through the faithful cores — the same kind of
"wall-accounting" that stalled the corank-3 coefficient (op-invariance ledger
row 29: "characterization proved, wall-accounting incomplete"). The two
problems plausibly share a solution: a mesh-local weight whose orbit-sums are
side-independent. This is the declared obstruction of this session.

Independent smaller observations, proved: FL1 holds unconditionally on every
quotient-closed class with proved OP (Nakayama, radical-square-zero,
in-degree-one no-cycle strings) via the localization theorem — the open
content of FL1 is general rep-finite `A`. And the level-0 mechanism does NOT
see the level-1 boundary: vertex sets of projective Q-killers and injective
S-killers can differ (lollipop: {1} vs {2}), so no vertex-local pairing works
either.

## Proposed ledger changes

- Frontier 2 (defect hypergraph): mark the OBJECT as built (previous note);
  replace the target by: "prove the mesh-transport index — a τ-orbit-stable
  weight making the killer count side-independent; boundary taxonomy
  (collision / core landing / cover failure) is complete on the battery and
  each mode is count-preserving there". Cross-link op-invariance row 29
  (corank-3 wall-accounting) as the sibling problem.
- Add L7-L10 (proved/agent) to the ledger row recording this session's
  lemmas (same row as L1-L6 of the previous note).
- Dead ends: add "pointwise mesh-walk transport of kill edges (τ^- on
  sources)" — refuted by the complete taxonomy above (witnesses lollipop,
  bowtie, Auslander_kx3); only the aggregate survives.
- Evidence hygiene: the regenerated JSON supersedes the earlier version in
  the same path (adds tau/tau^-/SigmaTau/AR-quiver maps; all previous fields
  unchanged).
