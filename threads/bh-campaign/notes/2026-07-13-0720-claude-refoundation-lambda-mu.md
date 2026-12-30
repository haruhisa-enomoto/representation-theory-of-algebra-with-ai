Date: 2026-07-13 (sequence ID 0720; wall clock ~03:20 JST)
Agent: claude
Type: proof

# Re-foundation on the May brief / June summary; Proposition λ ≤ μ on the true lazy-maximal frontier

Follow-up to the correction note 0650; May brief and June summary now
read (extracts in scratchpad; brief §6 = the supersolvability criterion
verbatim, "supersolving order = topological ordering of Γ_Q(A)"; June §7
= the lazy-maximal layer).

## 1. The true frontier (June §7, verbatim content)

- **Known theorem (June, two lines):** `K ⊂ N` maximal is LAZY if
  `N ∉ Fac(K)`; Fac-prime ⟹ at most one lazy maximal (distinct maximals
  sum to `N`). The G₂-module has ZERO lazy maximals; "every known
  junction root has ≥ 2 lazy maximals" (D4 root, Kronecker N₁, loop N₂,
  B's heterogeneous X).
- **Lazy-maximal conjecture (open, field-uniform):** `L_Q(A)`
  distributive ⟺ every indecomposable has ≤ 1 lazy maximal. Gap:
  "laziness is internal, stems are external" — a junction root might
  have ≤ 1 lazy maximal. Machine search over small F_p-species
  suggested.
- **Rep-finiteness conjecture (open):** distributive ⟹ rep-finite over
  every field (genus-zero / degree-≤2-point strategy; quaternionic and
  quartic candidates refuted/blocked as recorded).
- Corrections log (§8) records the known traps (pair formalism, mod C
  ≥ 14 indecs, joint-absorption).

Dictionary alignment with tonight's lattice results (valid over any
field, being convex-geometry statements): distributive ⟺ all closed
sets left-modular ⟺ (UC-CIRC + SJ) no junctions ⟺ every indecomposable
Fac-prime (= μ = 1, Proposition J2-μ) — the last equivalence is also
elementary by meet-irreducible counting (#MI = Σ_N μ(N) = n ⟺ all
μ = 1), so the project-known content is recovered; the conjecture's gap
is exactly "≤ 1 lazy ⟹ Fac-prime" pointwise-or-globally.

## 2. Proposition λ ≤ μ (new tonight, on this frontier)

> **Proposition.** For any indecomposable `N` over an artin algebra,
> the number `λ(N)` of lazy maximal submodules is at most the number
> `μ(N)` of copoints at `N`.

Proof. For a lazy maximal `K`: `N ∉ Fac(add K)`, so the closure of the
summands of `K` avoids `N` and extends to a copoint `K̂ ⊇ add-summands
of K`. If two lazy maximals `K₁ ≠ K₂` mapped to the same copoint `K̂`,
then both `K_i ⊆ tr_{K̂}(N) ⊊ N` (the trace is proper since `K̂` avoids
`N`), and maximality forces `K₁ = tr_{K̂}(N) = K₂` — contradiction. ∎

June's theorem is the `μ = 1` case. The conjecture's missing half is a
LOWER bound of the same shape — "junction root (μ ≥ 2) ⟹ λ ≥ 2" — which
would prove the lazy-maximal conjecture outright: all-≤1-lazy ⟹ all
Fac-prime ⟹ distributive. The G₂-module shows λ < μ does occur with
`μ = 1, λ = 0`; whether `μ ≥ 2` forces `λ ≥ 2` (true in all four known
junction examples) is the sharpest open question on this frontier, and
the June "internal vs external" warning localizes exactly here.

## Proposed ledger changes

None without owner instruction. If recorded: Proposition λ ≤ μ
`proved/agent`; the §1 dictionary as the corrected foundation statement;
the open lower-bound question as the frontier item.
