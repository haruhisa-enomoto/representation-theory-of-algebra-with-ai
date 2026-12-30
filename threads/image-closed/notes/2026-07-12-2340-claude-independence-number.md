Date: 2026-07-12 23:40 JST
Agent: claude
Type: proof

# The independence number of L_I

Conventions as in the ledger; A representation-finite. A set F ⊆ ind A is
*free* if x ∉ h(F ∖ x) for every x ∈ F; free sets are the faces of the
independence complex = the canonical join complex of L_I (Theorem CJR-I +
the CJC import), and the independence number α is the maximum size of a
free set = the maximum number of canonical joinands of an image-closed
subcategory.

**Lemma FE (free = extreme, any finite convex geometry).** F is free ⟺
F ⊆ ex(h(F)). In particular α = max_C #ex(C) = the maximal down-degree
of the closed-set lattice.

Proof. (⇐) is immediate: if every x ∈ F is extreme in h(F) then
x ∉ h(h(F) ∖ x) ⊇ h(F ∖ x). (⇒) Fix x ∈ F; we show h(F) ∖ x is closed.
Suppose x ∈ h(S) for some minimal S ⊆ h(F) ∖ x. Set D₀ = h(F ∖ x); then
x ∉ D₀ (freeness) and h(D₀ ∪ x) = h(F). List S ∖ D₀ = {y₁, …, y_k}
(each yᵢ ∈ h(F) ∖ (D₀ ∪ x)) and define D_{i+1} = h(D_i ∪ y_{i+1}),
absorbing into D_i any yⱼ that already lies in it. Invariants: D_i ⊆ h(F)
is closed and h(D_i ∪ x) = h(F). At each step, yᵢ₊₁ ∈ h(D_i ∪ x) with
x, yᵢ₊₁ ∉ D_i, so anti-exchange at D_i forbids x ∈ h(D_i ∪ yᵢ₊₁): hence
x ∉ D_{i+1}. After all steps S ⊆ D_k, so x ∈ h(S) ⊆ D_k — contradiction.
Thus h(F) ∖ x is closed, i.e. x ∈ ex(h(F)). ∎
(This re-proves, by pure anti-exchange, the "faces = partial minimal
covers" clause of the two-geometries CJC theorem, whose original clause
was outside the Q10 audit; the statement is fully general.)

**Theorem α-I.** For representation-finite A,
α(L_I(A)) = max over image-closed C of
(#sp(C) + #si(C) − #(sp(C) ∩ si(C))),
the maximal down-degree in L_I (Theorem D). Equivalently: the canonical
join complex of L_I(A) has dimension α − 1 with α the maximal total
number of split projectives and split injectives of a single image-closed
subcategory. ∎

Remark: for L_Q the same chain of ideas gives α(L_Q) = max #sp(C)
(two-geometries row 33, Q11-audited); the L_I version symmetrizes it, as
with every deletability statement.

## Proposed ledger changes

- Add Lemma FE (general; independent anti-exchange proof, re-proving the
  outside-audit CJC clause) + Theorem α-I — proved/agent.
