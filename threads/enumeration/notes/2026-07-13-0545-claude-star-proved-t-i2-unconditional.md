Date: 2026-07-13 05:45 JST
Agent: claude
Type: proof

# (⋆) proved: irr P → X blocks generation; T-I2″ unconditional; bh's corank-2 core independently reproved

Closes the conditionality of note `2026-07-13-0520`. A = artin algebra
(no rep-finiteness needed for the lemma), X ∈ ind non-projective, P
projective with an irreducible map P → X, C = add(ind ∖ {X, P}).

> **THEOREM (⋆).** X ∉ Gen(C). Combined with the necessity direction
> (trace formula: X ∉ Gen(C) ⟹ P | E_X, note 0340), for X
> non-projective:
>
>     X ∉ Gen(ind ∖ {X, P})  ⟺  there is an irreducible map P → X.

PROOF. Let 0 → τX → E --φ--> X → 0 be the AR sequence, E = P^m ⊕ E′
with m ≥ 1 (irreducibility of P → X), φ = (φ_P, φ′). Since
t_C(P) ⊆ rad P (every non-isomorphism into P lands in rad P), the
trace formula gives t_C(X) ⊆ V := im φ′ + φ_P((rad P)^m). It suffices
to prove V ≠ X. Suppose V = X and let ψ: W := (rad P)^m ⊕ E′ → X be
the restriction of φ, an epimorphism by assumption.

(1) ψ is not a split epimorphism: a section σ with ψσ = 1_X would
    write 1_X as a sum of composites X → (rad P)^m → X and
    X → E′ → X, each factoring through indecomposables non-isomorphic
    to X (the summands of P^m... precisely: through P ≇ X, resp.
    E′_i ≇ X), hence lying in rad End(X) — but 1_X ∉ rad End(X).

(2) So ψ, being a non-split non-isomorphism into X, factors through
    the right almost split map: ψ = φ h for some h: W → E. Then
    φ(h − ι) = 0 (ι: W ↪ E the inclusion), so im(h − ι) ⊆ ker φ = τX.
    Since ψ is onto, E = im h + ker φ. Let π: E ↠ E/W ≅ (top P)^m be
    the projection; π ι = 0, so π(im h) = π(im(h − ι)) ⊆ π(τX), and
    applying π to E = im h + τX gives (top P)^m = π(τX).

(3) Hence the composite τX ↪ E ↠ P^m covers the top of the projective
    P^m; by Nakayama's lemma τX → P^m is onto, and by projectivity it
    splits: P^m is a direct summand of τX. But τX is indecomposable
    (X is), so m = 1 and τX ≅ P.

(4) Then the left-hand map of the AR sequence τX → E = P ⊕ E′ has
    P-component an irreducible map P → P — a loop, impossible (an
    irreducible endomorphism of an indecomposable of finite length is
    neither mono nor epi, but irreducible maps are one or the other).

Contradiction; so V ≠ X and X ∉ Gen(C). ∎

COROLLARIES.
1. **T-I2″ is now proved/agent UNCONDITIONALLY** (with T-I2 and the
   blocking principle): for every rep-finite artin algebra,
   [q^{N−2}]R_I = C(|P∪I|, 2) + #{AR arrows P → X, X ∉ P∪I}
                + #{AR arrows X → J, J injective, X ∉ P∪I}
   (union of pair-sets; dual half by the dual argument with injective
   envelopes and left almost split maps).
2. **Independent reproof, cross-thread**: the equivalence (⋆) is the
   core of the bh-campaign corank-2 theorem's count a(A) (bh row 27,
   L_Q side: ind∖{X,P} quotient-closed ⟺ irr P → X for X nonproj).
   This note constitutes an independent in-thread reproof of that
   equivalence; the bh thread may add "independently reproved: claude
   2026-07-13" to its row 27 evidence at its own consolidation.
3. The corank-2 coefficient of R_Q gets the same closed form:
   [q^{N−2}]R_Q = C(s, 2) + #{AR arrows P → X, X non-projective}
   = C(s,2) + a(A), re-deriving bh's formula wholly within this
   thread's methods.

## Proposed ledger changes

1. Row 22 → T-I2″ proved/agent UNCONDITIONAL (drop the bh-row-27
   conditionality); evidence this note.
2. Row 23 (blocking principle): add corollary cross-reference.
3. Frontier: corank-3 of R_I is now the sole open extreme-coefficient
   target (the universal 200); the (⋆)-machinery (steps 1–4) is the
   expected engine.
