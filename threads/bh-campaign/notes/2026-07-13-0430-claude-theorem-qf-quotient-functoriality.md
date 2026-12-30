Date: 2026-07-13 (sequence ID 0430; wall clock 2026-07-13 ~00:20 JST)
Agent: claude
Type: proof

# Theorem QF: L_Q of a quotient algebra is a principal ideal, and restriction is a lattice quotient; supersolvability descends to algebra quotients

Owner-directed exploration ("how the lattice behaves along algebra
quotients"). Machine check first (three pairs kx5→kx4, A3_line→A3_rad2,
nak3c5→nak3c4; up to |L| = 216): the restriction map preserves ALL joins
(0 violations / 23,511 pairs) — then the proof turned out to be short.

## 1. Theorem QF

Let `I ⊴ A` be an ideal, `S := ind(A/I) = {W ∈ ind A : WI = 0}`.

> **Theorem.** (i) `S` is quotient-closed and a subset `D ⊆ S` is
> quotient-closed over `A/I` iff over `A`; hence
> `L_Q(A/I) = [∅, S] ⊆ L_Q(A)` (a principal ideal, in particular a
> convex geometry interval).
> (ii) `ρ : L_Q(A) → L_Q(A/I)`, `ρ(C) = C ∩ S`, is a surjective lattice
> homomorphism, split by the inclusion of the ideal.

Proof. (i) is immediate (quotients of `A/I`-modules agree in both module
categories; `S` is closed under quotients). (ii) Meets are
intersections: `ρ(C ∧ D) = C ∩ D ∩ S = ρ(C) ∧ ρ(D)`. Joins: clearly
`ρ(C) ∨ ρ(D) ⊆ ρ(C ∨ D)`. Conversely let `W ∈ (C∨D) ∩ S`, i.e.
`q : X ↠ W` with `X = ⊕ M_i`, `M_i ∈ C ∪ D`. Since `WI = 0`, `q`
factors through `X/XI = ⊕ M_i/M_iI`. Each `M_i/M_iI` is a quotient of
`M_i`, so its indecomposable summands lie in `C ∩ S` or `D ∩ S` (as
`C, D` are closed and the summands are killed by `I`). Hence
`W ∈ Fac(add((C∩S) ∪ (D∩S))) ∩ ind = ρ(C) ∨ ρ(D)`. Surjectivity:
`ρ|_{[∅,S]} = id`. ∎

## 2. Corollaries

1. **UC descends**: if `m` is union-compatible in `L_Q(A)` then
   `ρ(m) = m ∩ S` is union-compatible in `[∅, S]`: for closed `d ⊆ S`,
   `(m∩S) ∪ d = (m∪d) ∩ S` is closed. With Theorem UC (note 0400) and
   McNamara–Thomas, a left-modular maximal chain maps to one:
   > **L_Q(A) supersolvable ⟹ L_Q(A/I) supersolvable, for every
   > quotient A/I.**
2. **An infinite structural family of non-supersolvable algebras**:
   contrapositively, EVERY algebra admitting a lollipop `A_r = kQ/(ax,
   x^r)`, `r ≥ 3`, as a quotient algebra has non-supersolvable `L_Q` —
   the first structural (not case-by-case) source of failures; combined
   with the scan (21/21 others supersolvable) this suggests the
   characterization question: is every non-supersolvable `L_Q` explained
   by a bounded union-compatible skeleton, and is a lollipop-like
   quotient always the witness?
3. **Distributivity descends** (lattice quotients of distributive are
   distributive) — consistent with CFY's quiver classification being
   closed under the relevant quotients.
4. Profile: `R_{A/I}(q) = Σ_{C ∈ [∅,S]} q^{|C|}` — the lower cone of
   `L_Q(A)` at `S`; the socle-fibration lemma (row 15) refines this
   ideal structure fiberwise for 1-dimensional socle ideals.

## Proposed ledger changes

None without owner instruction. If recorded: Theorem QF and Corollary 1
as `proved/agent`; Corollary 2's characterization question as a new
frontier item of the supersolvability program.
