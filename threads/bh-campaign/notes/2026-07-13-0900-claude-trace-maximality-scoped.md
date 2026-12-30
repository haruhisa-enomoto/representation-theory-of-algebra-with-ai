Date: 2026-07-13 (sequence ID 0900; wall clock ~05:00 JST)
Agent: claude
Type: handoff

# Trace-maximality scoped and decomposed: both hypotheses (rep-finite, k̄) are necessary; the (a)+(b) reduction in the May brief's L_N language

Follow-up to note 0830 (Proposition λ-TRACE: λ = #copoints with maximal
trace; conjecture λ = μ ⟺ all copoint traces maximal). Alignment with
the May brief's ESTABLISHED local theory: `L_N = {Σ_{M∈S} τ_M(N)} ⊆
Sub(top N)` (achievable trace-top subspaces), `Cop(N) ≅ Coat(L_N)`,
`μ(N) = |Coat(L_N)|` (brief §"Local trace-top semilattice").

## 1. Both hypotheses are necessary (known boundary examples)

- Non-closed field: the June G₂-module — μ = 1, λ = 0 (trace strictly
  deep), rep-finite.
- Rep-INFINITE over any field: the May brief's Jordan example (quiver
  `1 →a 2`, loop `x` at 2, `x² = 0`; `N = (k², k²)`, `a = I`, `x = J`):
  indecomposable, `top N ≅ S₁²`, Fac-prime — "End(N) ≅ k[J] acts
  uniserially on the top, trapping all proper trace-top spaces in one
  line" (brief line ~213 of the extract). The algebra admits band-type
  one-parameter families (arrow into a loop vertex with `x² = 0`, no
  `ax` relation), so it is representation-infinite — hence OUTSIDE the
  λ = μ scope, and it PROVES rep-finiteness is needed: over k̄ but
  rep-infinite, a nonlocal with μ = 1 and (by uniseriality of the
  End-action) λ ≤ 1 traces exists.

So: **Conjecture λ = μ, final scope: representation-finite over an
algebraically closed field** (F₂-split in the scan) — exactly the
hypotheses of CFY 4.4, as it must be, since λ = μ implies it.

## 2. The (a)+(b) decomposition of trace-maximality

In the brief's coordinates, a copoint `K̂` corresponds to a coatom
`H ∈ Coat(L_N) ⊆ Sub(top N)`, and `V = tr_{K̂}(N)` has top-image
generating `H`. Then `V` is a maximal submodule iff BOTH:

(a) `H` is a HYPERPLANE of `top N` (codimension one — coatoms of `L_N`
    need only be maximal among achievable trace-tops);
(b) `rad N ⊆ V` (the trace fills the full preimage of `H`).

The Jordan example fails (b)-style depth (End traps the trace in a
line's worth of top but the trace cannot exhaust the radical along the
Jordan filtration); the G₂ example fails over the field extension.
Proof targets, now local and concrete, both plausibly rep-finiteness
statements about the AR quiver: (a) coatom-hyperplane-ness, (b) radical
absorption `rad N ⊆ tr_{K̂}(N)` for every copoint — note (b) alone is a
clean new question: does every maximal quotient-closed class avoiding
`N` reach the whole radical of `N`? (For `N` local this is exactly
Fac-primality behavior; the corpus data says yes everywhere.)

## Proposed ledger changes

None without owner instruction. If recorded: the scope statement (§1,
with the two boundary witnesses) and the (a)+(b) reduction (§2) as the
frontier's standing formulation.
