Date: 2026-07-12 19:25 JST
Agent: claude
Type: computation

# The per-arrow-orbit packet identity verified independently for W₄ᵗᵒᵗ (0 mismatches, 16/16); the two hooks of one mesh are σ-consecutive

Addendum to `2026-07-12-1918-claude-round5-sharpening.md`.

Independent implementation (`orbit_packet_check.py`, scratch; allocation:
each W₄ᵗᵒᵗ hook incidence to the σ-orbit of its hook arrow — Q-hook of the
mesh `(a,u,b)` to `(a→u)`, S-hook to `(u→b)`): per-σ-arrow-orbit Q/S weight
sums agree with ZERO mismatches on all 16 battery algebras (totals equal to
the verified `W₄ᵗᵒᵗ`). This independently confirms — and extends from the
(S4)-scalar to the full incidence count — the allocation diagnostic in the
codex note `2026-07-12-1839-...` §5.

Structural identities behind it (all by the mesh):

1. `σ(u→b) = (τb→u) = (a→u)`: the Q-hook arrow and S-hook arrow of ONE mesh
   are CONSECUTIVE arrows of the same σ-orbit. Meshes along an orbit chain
   `β₀, …, β_{L−1}` are the consecutive pairs `M_d = (β_d, β_{d+1})`.
2. Consecutive meshes are the AR meshes at `b` and at `u`:
   `M_{d+1} = (τu, a, u)` when `M_d = (a, u, b)`; the interior satellite
   count at `M_{d+1}` rewrites by the mesh as
   `|P ∩ N⁺(u) ∖ (N⁻a ∪ N⁻u)|` against the S-count
   `|I ∩ N⁺(b) ∖ (N⁺u ∪ N⁺a)|` at `M_d` — the telescoping difference is a
   first/second-neighbourhood wall statistic to be controlled by the
   additive function (defect-positivity), NOT by combinatorial end-matching
   (the step refuted in T4).
3. Hook-existence at a mesh: Q needs `u ∉ P` and `τu ≠ u` (Lemma W);
   S needs `u ∉ I` and `τu ≠ u` — identical except at wall-touching meshes,
   which is where the per-orbit boundary terms live.

Round-5 target, final form:

> **Orbit-packet theorem (to prove).** For every σ-arrow-orbit `O` of a
> defect-positive translation quiver:
> `Σ_{M ∈ O} [u_M ∉ P, τu_M ≠ u_M] · s_Q(M) = Σ_{M ∈ O} [u_M ∉ I, τu_M ≠ u_M] · s_S(M)`,
> with the wall/interior satellite forms of `...1856` §1.

Corank 4 then assembles as: hook law (acyclic proved; cyclic bounded-open) +
`D₄ᵗᵒᵗ` (both-chains; AR-scoped open, orbit-position part proved) +
orbit-packet theorem + Lemma V/W. All pieces are now statements about ONE
orbit at a time with explicit local weights.

## Proposed ledger changes

None (verification addendum).
