Date: 2026-07-12 18:44 JST
Agent: claude
Type: computation

# The unconditional hook law at corank 4: K₄ = W₄ᵗᵒᵗ − D₄ᵗᵒᵗ with every piece reversal-balanced; the acyclic-only split is the wrong cut

Claude corank-4 campaign, round 4. This note reorganizes the endgame around
three decisive machine findings (`hook_law_total.py`, `w4_mesh_triples.py`,
`cyclic_classification.py`), one of which corrects the natural reading of
both campaigns' previous plans.

Marked hook in `D` (following `2026-07-12-1817-codex-acyclic-marked-hook-reduction.md`):
a triple `(x, u, w)` in `D` with `τw = x`, `N⁻(w) ∩ D = {u}`,
`u ∉ P ∪ {x}`, `N⁻(u) ∩ D = {x}`. `m(D)` = number of hooks;
`W₄ᵗᵒᵗ = Σ_{rooted 4-sets} m(D)`; `D₄ᵗᵒᵗ = Σ max(m−1, 0)`.

## 1. Findings (each exact on all 16 battery algebras, both sides)

1. **Unconditional hook law.** Over ALL rooted 4-sets — cyclic included —
   `D` is killed ⟺ `m(D) ≥ 1`. Zero violations (both sides; every rooted
   4-subset of the 16 algebras). Codex's Theorem H1 proved this for acyclic
   `D` and correctly warned that abstract cyclic mesh-patterns can kill
   hook-free; the data says AR-REALIZABLE cyclic kills always carry a hook
   (all 9 realized cyclic kill patterns contain one —
   `cyclic_classification.py`). Proving the cyclic case of the law is now a
   bounded target: by Lemma D (row 33) every 2-cycle has a τ-fixed member,
   which pins the possible cyclic patterns severely.
2. **The acyclic cut is wrong; the total cut is right.** The acyclic-only
   incidence `W₄ᵃᶜ` is NOT reversal-invariant (lollipop_dual: `0` vs `1`) —
   so the reduction "`K₄ᵃᶜ = W₄ᵃᶜ − B₄` + separate cyclic residue" trades
   across the cut (this refutes the two-identity plan as stated in the codex
   note §4 and equally my own cyclic-residue plan). But WITHOUT the
   acyclicity restriction: `W₄ᵗᵒᵗ(Γ) = W₄ᵗᵒᵗ(Γ*)` on all 16, and
   `D₄ᵗᵒᵗ(Γ) = D₄ᵗᵒᵗ(Γ*)` on all 16 — indeed the full m-DISTRIBUTIONS
   `{#D : m(D) = j}` agree side-to-side on every algebra.
3. **Double hooks are exactly the both-returns chains.** `D₄ᵗᵒᵗ` equals the
   FBOTH count on every algebra/side — no cyclic double-hook sets occur.
   Hence `D₄ᵗᵒᵗ = D₄ᵗᵒᵗ*` is PROVED by Lemma T4
   (`2026-07-12-1850-claude-sigma-orbit-b4-identity.md`), modulo the
   (bounded) claim that cyclic doubles cannot occur on AR quivers.
4. **Satellite formulas.** `W₄` decomposes exactly over MESH TRIPLES
   `h = (a, u, b)`, `a = τb`, `u ∈ N⁻(b) ∖ P`, `b ∉ N⁻(u)`, with
   satellite counts (verified exact in the acyclic-restricted form,
   `w4_mesh_triples.py`; the total form drops the acyclicity clauses):

   ```text
   a ∈ P:  s_Q(h) = |P ∖ (A∪B)| + |(N⁺u ∪ N⁺b) ∖ (P∪A∪B∪{b})|
   a ∉ P:  s_Q(h) = |P ∩ N⁻(a) ∖ (A∪B)|,
   ```

   where `A = N⁻(u)`, `B = N⁻(b) = N⁺(a)`; mirrored for `s_S` with
   `C = N⁺(u)`, `B = N⁺(a)` and the S-triple admissibility `a ∉ N⁺(u)`.

## 2. The reorganized endgame

```text
K₄ = W₄ᵗᵒᵗ − D₄ᵗᵒᵗ           (hook law + multiplicity, both sides)
D₄ᵗᵒᵗ = D₄ᵗᵒᵗ*               (Lemma T4 + no-cyclic-doubles)
W₄ᵗᵒᵗ = W₄ᵗᵒᵗ*               (THE remaining identity)
```

plus the cyclic case of the hook law. For `W₄ᵗᵒᵗ = W₄ᵗᵒᵗ*`: both sides sum
over the SAME index set (mesh triples; the Q-hook at the mesh through `u`
kills the right end `b`, the S-hook co-kills the left end `a = τb`), with
locally-defined satellite weights and NO global constraints — the identity
is now a finite-local-pattern statement. Proof plan (started): the triple
slide `φ(a,u,b) = (τa, τu, a)` (defined off the walls; lands on meshes one
step up) matches `s_S(h)`-monomials with `s_Q(φh)`-monomials via the mesh
identities `N⁻(τu) = N⁺(u)`, `N⁻(τb) = N⁺(b)`; the failure of naive
per-orbit localization (verified: orbit sums do NOT match — D4_star center
18 vs 9 with arms 1 vs 4 each) says the boundary terms at orbit ends must
be matched against the wall-hook monomials `|P∖(A∪B)|`, `|I∖(C∪B)|`, etc.,
via σ-orbit end-pairing exactly as in Lemma T4. Every step is elementary;
the risk is bookkeeping, so the derivation will proceed as machine-checked
intermediate identities.

## Proposed ledger changes

None applied without owner instruction. If recorded: replace the corank-4
frontier line with "`K₄ = W₄ᵗᵒᵗ − D₄ᵗᵒᵗ`; hook law unconditional at k = 4
(verified; cyclic case of the proof open); `D₄ᵗᵒᵗ`-identity = Lemma T4;
remaining: `W₄ᵗᵒᵗ = W₄ᵗᵒᵗ*` via triple-slide telescoping with orbit-end
boundary matching; acyclic-only cuts refuted (lollipop_dual witness)."
