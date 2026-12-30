Date: 2026-07-12 13:52 JST
Agent: claude
Type: handoff

# The τ-mesh calculus program: Iyama's ladder dynamics as the home of the level identities (and possibly of OP)

Owner-directed reading note + research program. Source: Osamu Iyama, "The
relationship between homological properties and representation theoretic
realization of artin algebras", arXiv:math/0307392v1, local TeX at
`references/items/arxiv/math0307392v1/source/TAU4new.tex` (structure and
statements read carefully; proofs deliberately not audited — nothing here
is `proved/literature`; section numbers below refer to that file's
numbering). Context: the corank-3 theorem just recorded (ledger rows
29/33) and the owner's observation that the corank tower is "AR/projective
side" and the rank tower "simple side".

## 1. The dictionary (what the paper provides)

Work in the free abelian group `ZQ` on the vertices of a translation
quiver `Q` (for us: `Q = Γ_A`, or `ind C` of a τ-category §1.3). The paper
organizes AR combinatorics into an operator calculus in `End(ZQ)`:

- **Mesh operators.** `θ⁺X = Σ d(Y,X)·Y` (middle of the sink sequence),
  `θ⁻`, `τ⁺`, `τ⁻`; the **mesh Laplacian** `φ± := 1 − θ± + τ±` (§1.3.1).
- **Ladders** (§1.3.3): `θ⁺₀ = 1`, `θ⁺₁ = θ⁺`,
  `θ⁺ₙX = (θ⁺θ⁺ₙ₋₁X − τ⁺θ⁺ₙ₋₂X)₊` — a nonnegative-integer vector evolving
  by "mesh-convolve, subtract the τ-shift, truncate at 0". It computes the
  radical filtration: `C(−, τ⁺θ⁺ₙ₋₁X) → C(−, θ⁺ₙX) → radⁿ(−,X) → 0`.
  THIS is "compute dim Hom(Y,X) from the AR quiver": Hom-dimensions are
  the **Green's function of φ⁺** — §4.3 proves `φ⁺(Σₙθ⁺ₙX) = X`, i.e.
  `Σₙθ⁺ₙ = (φ⁺)⁻¹` on artinian strict τ-categories.
- **Additive functions** (§1.3.1): `l: ind C → N` with `l(φ⁺X) = 0` off
  `Q^p` — the **φ-harmonic functions**, defects only at walls. §4.3:
  every right additive function is a unique `N`-combination of the
  **hammock functions** `l_X(Y) = length C(X,Y)` — the fundamental
  solutions.
- **Nakayama pairs / η-ladders** (§1.4): `η⁺₀ = θ⁻`, `η⁺₁ = θ⁺θ⁻ − 1`,
  `η⁺ᵢ = θ⁺η⁺ᵢ₋₁ − τ⁺η⁺ᵢ₋₂`; `(A,B)` is a Nakayama pair iff the
  η-dynamics started at `A` stays off `Q^p` and terminates at `B` with
  `η_{n+1} = 0`. These are the **discrete characteristics** of the
  calculus: they flow from the injective wall to the projective wall and
  pair them (`B = ν⁻(A)`).
- **Artinian-ness** = nilpotency of the ladder (`θ⁺ₙ = 0` eventually,
  §4.2); **strictness** = no truncation ever needed (§4.2(2)).
- **AR-quiver characterizations** (§4.4): a finite admissible translation
  quiver is `AR(mod Λ)` iff the η-ladders from every injective terminate
  ON the projective wall (condition (3-3) — Igusa–Todorov's theorem) iff
  an additive function with prescribed wall-defect set exists ((4-3) —
  Brenner's hammocks). §2.1 is the master realization theorem
  (gldim ≤ 2 + (2,2)-conditions ⟺ faithful torsionfree class ⟺ strict
  τ-category ⟺ right additive function).
- §5 (rejection theory) is the origin of the rejective-chain machinery
  already used elsewhere in this thread (Iyama–Tsukamoto inputs to the
  socle-criterion normal form,
  `2026-07-11-2328-auslander-socle-criterion-literature-audit.md`).

## 2. Re-reading the proved level identities in this calculus

- **Corank 2** (row 10): the σ-orbit argument on arrows ("each non-cyclic
  orbit has one end per wall") is the coarsest shadow of the Nakayama-pair
  phenomenon: characteristics pair the walls.
- **Corank 3, undecorated half** (rows 29/33): the sliding-triangle spiral
  `s_{i+3} = τ(s_i)` flows a **3-point configuration** along a
  characteristic; the wall identity is the same one-end-per-wall
  accounting. Iyama's theory is the 1-point (additive functions) and
  2-point (Hom = Green's function) layer of the mesh dynamics; the corank
  tower needs its **k-point correlation theory**.
- **Corank 3, decorated half**: the "unit trick" (row 33(iv)) is ladder
  mechanics — "every radical map out of `P` factors through the left
  τ-sequence" is the ladder step, and `q e_P = q e_P ρ`, `1−ρ` a unit, is
  ladder termination. The badness law `bad ⟺ τz = P` says: a chain
  carries defect content exactly when the deleted projective's OWN ladder
  starts inside the deleted set. The defect conditions themselves are
  trace-covering statements, i.e. partial sums of hammock functions — the
  decorations live inside the calculus too.

## 3. The uniform wall-pairing conjecture — with the k-clique case

**Theorem candidate (K), all levels at once.** Call a tuple
`(s_{k−1}, …, s_1, s_0)` a transitive k-clique if there is an arrow
`s_j → s_i` for all `j > i` (`k = 1`: a vertex; `k = 2`: an arrow;
`k = 3`: a transitive triangle). For every finite loop-free
multiplicity-free translation quiver and every `k ≥ 1`:

```text
#{transitive k-cliques: sink ∈ Q^p, no other vertex ∈ Q^i}
  = #{transitive k-cliques: sink ∈ Q^i, no other vertex ∈ Q^i},   (K)
```

with the mirror statement (source-marked, `Q^p`-side conditions) by
reversal. Proof shape: the rotation `ρ(s_{k−1},…,s_0) = (τs_0, s_{k−1},…,s_1)`
is defined whenever the sink is nonprojective (mesh each chord at `s_0`),
so orbits slide along `s_{i+k} = τ(s_i)`; walls and side-conditions
localize on the first/last `k−1` spiral indices exactly as in the `k = 3`
proof. `k = 1` is `|Q^p| = |Q^i|` (τ-bijectivity); `k = 2` is the refined
level-2 identity; `k = 3` is row 33(i). To be proved and machine-checked
in this session's companion work.

**The unification program.** Conjecture: the undecorated part of every
corank-k identity is an evaluation of finitely many (K)-type wall-pairing
identities for j-point configurations, `j ≤ k`; the per-level work that
genuinely grows with `k` is only the CHARACTERIZATION of deletable
k-subsets (the analogue of types a/b/V/X/M), while the wall engine and the
defect resolution (ladder termination at τ-boundary strata) are uniform.
If correct, "corank k for every fixed k" becomes a machine: characterize,
split, pair walls, localize defects, terminate ladders.

## 4. The rank tower and the owner's duality

The bottom tower (ranks) is Gabriel-quiver-local because size-k closed
sets are Loewy-bounded — tops and radical layers, not meshes. In the
calculus this should be the `θ⁻`/co-ladder theory anchored at SIMPLES
rather than at walls: the hammocks `l_S` of simple modules start at
injective-wall neighbourhoods of `S` and end at projective covers
(Brenner's hammocks are exactly these, §4.4 remark (2)). The owner's
"corank = projective/AR side, rank = simple side" duality then reads: the
two towers are the wall-anchored and the simple-anchored evaluations of
one calculus. Rank 4's known wall (staggered hooks vs straight chains,
`2026-07-09-2300-rank4-attempt.md`) should be where simple-anchored
hammocks first overlap nontrivially — worth re-deriving the rank-2/3
formulas as hammock evaluations before attacking rank 4.

## 5. Speculative but load-bearing: OP as a reversal symmetry of the calculus

Reversing the translation quiver swaps `(d, d′)`, `Q^p ↔ Q^i`,
`θ⁺ ↔ θ⁻`, `φ⁺ ↔ φ⁻` — and turns `Γ_A` into `Γ_{A^op}`. Quotient-closure
conditions are hammock-SOURCE data (traces onto tops); submodule-closure
conditions are hammock-TARGET data (rejects off socles). So OP asserts
that a certain aggregate built from the φ⁺-theory equals the same
aggregate built from the φ⁻-theory. The campaign's standing verdict — no
pointwise bijection, only global compensation — has a natural home here:
the canonical intertwiner between the two theories is not a vertex
permutation but the LADDER PAIRING (Nakayama pairs / ν-flow), which
transports along characteristics. Best current guess for the shape of the
"aggregate conservation law" the 0104 handoff called for: an identity of
wall-defect data of the φ-calculus, invariant under reversal because
characteristics pair the walls — i.e., OP as the top layer of a tower of
(K)-type statements plus defect bookkeeping. This is a program, not a
theorem; its cheapest falsifiable step is (K) and the operator rewrite of
levels 2–3.

## 6. Concrete next steps

1. Prove (K) (uniform k) and machine-check `k ≤ 5` on the 16-algebra mesh
   dataset; record as the general wall-pairing engine (extends row 33(i)).
2. Rewrite the level-2 and corank-3 undecorated identities as identities
   in the subring of `End(ZQ)` generated by `θ±, τ±` and wall projectors —
   the cheapest test of whether the k-point unification is real.
3. Rank 4 via the simple-anchored side: re-derive ranks 2–3 as hammock
   evaluations; complete the rank-4 typology (the missing piece per the
   archived memo); attempt the rank-4 identity with the corank template.
4. Longer range: formulate the reversal-symmetric aggregate of §5
   precisely enough to test on the killer battery.

## Proposed ledger changes

None (reading/program note). If later recorded: a pointer row for the
τ-mesh calculus program citing this note, and (K) as a new claim once
proved.
