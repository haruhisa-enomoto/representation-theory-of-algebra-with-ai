Date: 2026-07-12 20:05 JST
Agent: claude
Type: handoff

# Round-5 closing: (E0) proved, the per-orbit identity pinned exactly, three vacuation lemmas; what remains for corank 4

Claude corank-4 campaign. Round-5 outcomes, in proof-status order.

## Proved this round

1. **Lemma X** (`...1940`): 2-cycles at projectives force projective-
   injective (length-defect contradiction along the τ-orbit of the
   projective); dually at injectives. No strict-wall 2-cycles in Γ_A.
2. **Theorem E0** (`...1940`): identity (E0) holds — both hook-triple
   counts equal `#{chain σ-orbits of length ≥ 3}`. First of the two
   monomial-reduction identities DONE.
3. **Lemma NF (no τ-fixed heads; this note).** No head `y_e` of a chain
   σ-orbit is τ-fixed. Proof: the strands satisfy `y_{e+2} = τy_e` with
   ascending tails ending at `y_{L−1} ∈ P∖I` resp. `y_L`; a τ-fixed entry
   makes its strand constant from `e` on, so the strand tail would be a
   τ-fixed projective (impossible) or force `y_L = y_{L−2}`, i.e. a
   2-cycle at the strictly-projective `y_{L−1}`, contradicting Lemma X. ∎
   Consequently ALL `τu ≠ u` exclusions in the W₄ᵗᵒᵗ satellite sums are
   vacuous on chain orbits; τ-fixed vertices live only on cyclic σ-orbits.
4. **Wall-indicator vacuation (this note).** The τ-fix indicators at the
   two wall meshes (`τy_{L−2} ≠ y_{L−2}`, `τy₂ ≠ y₂`) are automatic:
   violation would produce a strict-wall 2-cycle, against Lemma X.

## Pinned exactly (machine, both sides, all 16 algebras)

**The per-orbit identity** (`orbit_term_decomposition.py`, after the
`y_L`-fix: ZERO per-orbit mismatches, totals = W₄ᵗᵒᵗ chain parts): for a
chain σ-orbit with vertex sequence `y_0 … y_L` (`y_{d+2} = τy_d`, arrows
`y_{d+1} → y_d`; `y₁ ∈ I∖P`, `y_{L−1} ∈ P∖I`, all other heads strictly
interior; meshes `M_d = (y_{d+2}, y_{d+1}, y_d)`, `d ∈ [0, L−2]`):

```text
Σ_{d=0}^{L−3} F_Q(M_d)  =  Σ_{d=1}^{L−2} F_S(M_d)                 (PKT)
```

with the verified satellite forms (wall form exactly at `d = L−3` on the
left, `d = 1` on the right; interior forms elsewhere; all exclusions
vacuous by Lemmas X/NF/W). The ranges are mirror-symmetric under
`d ↔ L−2−d`. In incidence-set language everything reduces to the sets
`E(s) = {e : s → y_e}` on the τ⁻-extended strands (`e ≤ L+2`; extensions
exist: `y_{L−1} ∈ P∖I`, `y_L ∉ I`), where the interior terms are gap-2
cluster bottoms (Q, projective satellites, window `[2, L−2]`) versus tops
(S, injective satellites, window `[4, L]`), the two wall terms contribute
`|P| = |I|` (cancels) minus near-wall incidence counts, and the fed parts
are near-wall incidence counts of nonwall satellites.

## Remaining for corank 4 (round 6)

1. **(PKT) boundary bookkeeping.** Per-satellite accounting of the window
   boundary events against the wall/fed terms. My first hand-translation
   is off at small `L` (`satellite_accounting.py` fails at `L = 3`, where
   both meshes are wall-form and the windows are empty) — derive the
   `L ∈ {2, 3, 4}` cases separately, then the generic `L ≥ 5` telescoping.
   The machine-guided loop (adjust formula → verify per-orbit → repeat
   until exact) is safe and converts directly into proof text.
2. **Cyclic σ-orbits.** W₄ᵗᵒᵗ terms on cyclic orbits (τ-fixed vertices
   allowed there) + the cyclic hook law + no-cyclic-doubles. Bounded:
   Lemma D + Lemma X pin the patterns severely.
3. **Descent-arrow corrections** for `D₄ᵗᵒᵗ = B₄` (note `...1940` §3).
4. Assembly + adversarial checklist audit (mandates' completion contract).

## Proposed ledger changes

None applied without owner instruction. If recorded: Lemma X + Theorem E0
as proved/agent rows (statements in `...1940`); Lemma NF and the pinned
(PKT) statement as the corank-4 frontier.
