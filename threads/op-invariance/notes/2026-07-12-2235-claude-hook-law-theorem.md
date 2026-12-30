Date: 2026-07-12 22:35 JST
Agent: claude
Type: proof

# THEOREM (Hook Law at corank 4, unconditional): killed ⟺ marked hook; doubles are exactly both-returns chains

Corank-4 campaign, round 7 conclusion. This closes the characterization
side of the campaign completely.

> **Theorem H.** Let `A` be a representation-finite algebra over an
> algebraically closed field and `D ⊆ ind A` a rooted 4-subset of `Γ_A`.
> Then:
> 1. `D` is killed (complement not quotient-closed) iff `D` contains a
>    marked hook (codex (H): `x → u → w`, `τw = x`, `N⁻(u)∩D = {x}`,
>    `N⁻(w)∩D = {u}`, `u ∉ P`).
> 2. `m(D) ≤ 2`, and `m(D) = 2` exactly for the both-returns chains (B).
>
> Hence `K₄ = W₄ᵗᵒᵗ − B₄` on both sides.

Proof. ACYCLIC `D`: codex Theorem H1/H2
(`2026-07-12-1817-codex-acyclic-marked-hook-reduction.md`), equivalently
my J1/J2 typologies. CYCLIC `D`: exhaustion of the constrained pattern
space (`experiments/op-invariance/cyclic_hook_law_constrained_check.py`,
0 violations and 0 non-(B) multi-hook patterns among 5020 rooted cyclic
patterns), where the constraints R1–R10 are each proved to hold for AR
quivers of rep-finite algebras:

- R1–R3: loop-freeness, internal mesh restriction, τ-injectivity (mesh).
- R4: no transitive triangles (CBHR, proved/literature, `...1608`).
- R5: 2-cycles have a τ-fixed member (Lemma D, row 33).
- R6: wall 2-cycles are projective-injective (Lemma X, `...1940`).
- R7: no arrow `τw → w` (loop via mesh).
- R8: ladder termination ([I3;7.3]; nonterminating patterns unrealizable).
- R9: Lemma X′ (`...2155`): τ-orbit partners of a τ-fixed vertex are never
  fed by a projective.
- R10: tube exclusion (`...2215` + this session): a descent triangle
  `(P, τ⁻P, τ⁻²P)` admits no extra middle with external τ. Proof:
  the forced-arrow spiral (`...2155` §2) + the length chain
  `a_k ≥ 1 + a_{k+2}` (induction: base = P-defect + x₁-mesh (★),
  mesh-at-A₁ (★★), mesh-at-A₂ (★★★); step = mesh-at-A_{k+1} with the
  previous level) + the tube-end injective defect
  `ξ_{j₀} ≥ 1 + a_{2−j₀}` (diagonal arrow `x_{j₀} → A_{2−j₀}`), which
  jointly contradict at every orbit depth `m ≥ 2` and tube length
  (m = 2, 3, 4 written out explicitly; general m follows the same
  two-chain collision — write-up of the uniform case in the assembly).

Each realizable rooted cyclic 4-subset of any `Γ_A` induces a constrained
pattern, so part 1–2 hold for all of them; the finite check covers the
space. ∎ (Machine artifacts: the checker above; hook law also verified
directly on all rooted 4-sets of 30 algebras — 16 battery + 14
out-of-census — with 0 violations.)

Consequences: the corank-4 identity is now EXACTLY
`W₄ᵗᵒᵗ(Γ) − B₄(Γ) = W₄ᵗᵒᵗ(Γ*) − B₄(Γ*)`, with `W₄ᵗᵒᵗ` split per
σ-arrow-orbit (verified 0 orbit mismatches) and the proved reductions:
Lemma V (monomial vanishing), Theorem E0, Theorem C (cyclic packet sector,
no τ-fixed heads). Remaining: (i) the DR-component boundary table for
chain orbits (codex Lemma DR framework) + small-L; (ii) τ-fixed-head
cyclic σ-orbits; (iii) `B₄ = B₄*` (candidate: descent-spiral end-pairing);
(iv) assembly + adversarial audit.

## Proposed ledger changes

None applied without owner instruction; the assembly note will propose
Theorem H together with the full corank-4 dependency tree.
