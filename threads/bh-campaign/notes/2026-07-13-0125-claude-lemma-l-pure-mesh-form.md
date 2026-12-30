Date: 2026-07-13 (sequence ID 0125; wall clock 2026-07-12 ~22:10 JST)
Agent: claude
Type: computation

# Lemma L sharpened to a pure mesh statement: both-epi at a local module forces injectivity; dual form lives inside one injective envelope

Continues `2026-07-13-0110`. New data: extracting diamond3 with top/rad-top
vertex data shows its both-epi middle modules (indices 6, 7, 8; all local,
length 2) are INJECTIVE — hence can never be chain summands (`u`
noninjective is built into the transport). Combined with the earlier scan
(the only noninjective both-epi middles in the corpus are NON-local):

> **Lemma L, pure mesh form (conjecture).** If `g : τm ↠ u` and
> `f : u ↠ m` are both epi for irreducible mesh partners at `u` LOCAL,
> then `u` is injective.

This implies the chain form (chains need `u` noninjective) and needs no
`rad P` hypothesis; all 15 both-epi positions in the stored meshes comply
(local ⟹ injective: diamond3 6/7/8; noninjective ⟹ nonlocal: v2_bislack
6, comm_square_tail 16, v2_bislack3 9/2, etc.).

**Dual formulation** (established reductions): dualizing, all three of
`v′ ↪ v ↪ v″` (v = D(u), τ⁻¹-mesh partners, both components mono) are
COLOCAL with the SAME simple socle `S` — a submodule of `soc` argument —
so the whole configuration embeds in the single injective envelope
`I(S)`, with the AR sequence `0 → v′ → v ⊕ E₂ → v″ → 0`, `E₂ ≠ 0` (length
count). The conjecture says this forces `v = D(u)` projective. Attack
next session: the submodule-of-`I(S)` lattice (colocal towers) plus the
waist machinery of ARS XIII §5.

## Proposed ledger changes

None without owner instruction. If recorded: restate Lemma L in the pure
mesh form above (strictly stronger, corpus-verified), keeping the chain
form as the assembly input.
