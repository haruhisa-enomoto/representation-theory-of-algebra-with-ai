Date: 2026-07-13 04:55 JST
Agent: claude
Type: proof

# The Blocking Principle; S_C = ∅ proved; Theorem T-I2 closed

Closes the single gap of note `2026-07-13-0430` — and replaces the
fixpoint analysis by something better. A = rep-finite artin algebra
(rep-finiteness only for finiteness of ind; the lemma itself is
general), D ⊆ ind A nonempty, C = add(ind ∖ D), t_C = trace.

> **LEMMA (cover lifting).** Let X ∈ D be non-projective and suppose
> X ∉ Gen(C). Then some simple quotient S of the residue X/t_C(X) has
> projective cover P(S) ∈ D.
>
> PROOF. X̄ := X/t_C(X) ≠ 0; choose a simple quotient X̄ ↠ S and let
> π: X ↠ S be the composite. By projectivity the cover map
> P(S) ↠ S lifts along π to g: P(S) → X. If P(S) ∈ C then
> im g ⊆ t_C(X) = ker(X → X̄) ⊆ ker π, so π∘g = 0 — contradicting
> that π∘g is the cover map. Hence P(S) ∈ D. ∎
>
> Dually (injective-envelope co-lifting): X ∈ D non-injective with
> X ∉ Cogen(C) forces E(S) ∈ D for some simple submodule S of the
> co-residue.

> **THEOREM (Blocking Principle).** If ind ∖ D is image-closed, then
> every X ∈ D satisfies one of:
>   (i) X projective or injective;
>   (ii) X ∉ Gen(C) and some projective of D covers a top-constituent
>        of X's residue;
>   (iii) X ∉ Cogen(C) and some injective of D envelopes a
>        socle-constituent of X's co-residue.
> In particular D ∩ (P ∪ I) ≠ ∅: THE COMPLEMENT OF EVERY PROPER
> IMAGE-CLOSED SUBCATEGORY CONTAINS A PROJECTIVE OR AN INJECTIVE.
> (Immediate from the lemma and its dual; T-I1 is the case |D| = 1,
> where P(S) ∈ D = {X} is impossible for non-projective X.)

> **THEOREM T-I2 (final, unconditional).** For every rep-finite artin
> algebra,
>
>   [q^{N−2}] R_I = C(|P∪I|, 2) + #( S_gen ∪ S_cog ),
>
> S_gen = { {P, X} : P projective, X ∉ P∪I, X ∉ Gen(ind∖{X,P}) },
> S_cog = { {J, X} : J injective, X ∉ P∪I, X ∉ Cogen(ind∖{X,J}) }.
>
> PROOF. A corank-2 image-closed support ind∖{X,Y} requires each
> member to fail Gen or Cogen. If both X, Y ∈ P∪I, both fail
> automatically (T-I1's split argument per member) — the C(|P∪I|,2)
> term. If X ∉ P∪I: X's Gen-failure forces, by the lemma, a projective
> of {X, Y} covering a residue top — X is not projective, so Y is
> projective and the pair lies in S_gen; dually a Cogen-failure puts
> it in S_cog. Both members outside P∪I is impossible (no projective
> and no injective available in D): S_C = ∅ IS PROVED. Conversely
> pairs in S_gen ∪ S_cog count: the P∪I member fails its half
> automatically, the outside member by definition of the class. ∎

Remarks.
1. The AR-middle description (notes 0340/0405) remains the LOCAL
   computation of the classes: X ∉ Gen(ind∖{X,P}) forces P | E_X with
   the one-step trace condition X ∉ Gen(E′_X ⊕ rad P) — the two views
   together make the corank-2 coefficient an AR-quiver-local quantity.
2. The earlier τ-period-1/Bautista–Smalø constraint is now superseded:
   the k[x]/x³ 2-cycle non-example is explained structurally (no
   projective among {M₁, M₂} to block with).
3. Machine checks: the corank-2 verification 22/22 (recorded,
   ri_corank2_check_v1); NEW adversarial check of the principle at
   corank 3: all 625 image-closed corank-3 supports across A4/A5
   orientations, lin(5,3), Λ(2,4), Λ(3,3), D4 have D ∩ (P∪I) ≠ ∅ —
   zero violations (session transcript; assertable in a future
   corank-3 experiment).
4. The Blocking Principle gives the corank-k program its skeleton: at
   every corank the counted supports organize around the deleted
   projectives/injectives, with residues/co-residues governed by
   cover/envelope membership — the right frame for the corank-3
   (200-universality) target.

## Proposed ledger changes

1. Row 22 → T-I2 proved/agent UNCONDITIONALLY (formula without S_C);
   evidence this note + ri_corank2_check_v1.
2. New row (Blocking Principle): lemma + theorem + the global
   corollary (complements of proper image-closed subcategories meet
   P∪I) — proved/agent; corank-3 adversarial check 625/625.
3. Frontier: corank-3 of R_I via the principle (target: explain the
   universal 200); export the principle to L_Q (Gen-only version:
   complements of proper quotient-closed subcategories contain a
   projective — the corank-k skeleton for R_Q).
