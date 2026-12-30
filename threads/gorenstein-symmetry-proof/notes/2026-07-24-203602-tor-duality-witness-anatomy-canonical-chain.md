# Stratum P-20: Tor duality, witness anatomy, and the canonical chain

Date: 2026-07-24T20:36:02+09:00
Agent: claude

Setting: `id(_A A) = 2`. `J• : 0 → _A A → J^0 → J^1 → J^2 → 0`
the minimal injective coresolution (exists, length 2);
`T• : T_2 → T_1 → T_0 (→ DA)` the minimal projective resolution
of `DA_A`; dictionary `J^i = D(T_i)`. For a right `Y` with
minimal resolution `... → P_3 →d3 P_2 →d2 P_1 →d1 P_0 → Y`,
write `Ω^k Y` for the syzygies, `can_N : N → N**` the canonical
map, `t(N) := ker(can_N)`, and recall the AB sequence
`0 → t(N) → N → N** → coker(can_N) → 0` with
`t(N) ≅ Ext^1(Tr N, A)`, `coker(can_N) ≅ Ext^2(Tr N, A)`
(opposite-side Ext).

## 1. Tor duality at id 2

**Theorem EE1.** For every left module `X` and all `i ≥ 0`:
`Ext^i_{left}(X, _A A) ≅ D Tor_i^A(DA, X)`.

Proof. `Ext^i(X, A) = H^i Hom(X, J•)` (finite injective
coresolution — this is where `id(_A A) = 2` enters). Then
`Hom(X, J^i) = Hom(X, D(T_i)) ≅ D(T_i ⊗_A X)` naturally, so the
complex is `D(T• ⊗_A X)` and its cohomology is
`D H_i(T• ⊗ X) = D Tor_i(DA, X)` since `T•` resolves `DA`. QED

Corollaries. (a) `⊥A`-left `= {X : Tor_{1,2}(DA, X) = 0}`.
(b) Left `⊥₂ = ⊥∞` re-derived: `Tor_{≥3}(DA, -) = 0` since
`pd DA = 2` — the same mechanism as DD1, now visible globally.
(c) left-`γ^2 = Ext^2(Q, A) ≅ D Tor_2^A(D(A), D(A))`: the
degree-2 self-Tor of the cogenerator.

## 2. Witness anatomy

Let `Y ∈ ⊥₂` (right, reduced), `E := Ext^3(Y, A)` (a LEFT
module via the bimodule `A`). In the dual complex
`P_0* → P_1* → ... `, exactness holds at positions 1, 2
(`Y ∈ ⊥₂`) and the position-3 cohomology is `E`. Set
`L_3 := ker(P_3* → P_4*)`, `K_3 := im(P_2* → P_3*)`.

**Proposition EE2.** With `j: Ω^3 Y ↪ P_2` the inclusion:

1. `L_3 = (Ω^3 Y)*` — a dual, hence `L_3 ∈ ⊥A`-left in ALL
   degrees (Lemma DD1). And `0 → K_3 → L_3 → E → 0` with
   `K_3 = im(j*) = {β|_{Ω^3 Y} : β ∈ P_2*}`, i.e.
   `E = coker(j*: P_2* → (Ω^3 Y)*)`.
2. `Ω^3 K_3 ≅ Y*` stably: `0 → Y* → P_0* → P_1* → P_2* → K_3
   → 0` is exact (exactness at 1, 2 uses `Y ∈ ⊥₂`).
3. `Ext^2_{left}(K_3, A) = 0` and
   `Ext^1_{left}(K_3, A) ≅ Ext^2_{left}(E, A)` (LES of (1),
   `L_3` fully orthogonal, `Ext^3_{left} ≡ 0`).
4. `Ext^1_{left}(K_3, A) ≅ coker(can_{Ω^2 Y})`: dualizing
   `0 → (Ω^2 Y)* → P_2* → K_3 → 0` (kernel computed from
   `ker j*-`type identification) gives
   `Ext^1(K_3, A) ≅ coker(P_2 → (Ω^2 Y)**)`, and the map is
   `can ∘ (P_2 ↠ Ω^2 Y)`, whose cokernel is `coker(can)`.
5. `K_3* = π^{-1}(t(Ω^2 Y)) ⊆ P_2` (`π: P_2 ↠ Ω^2 Y`), so
   `0 → Ω^3 Y → K_3* → t(Ω^2 Y) → 0`; the map `L_3* → K_3*`
   restricts on `Ω^3 Y ⊆ L_3*`-image to the inclusion
   `Ω^3 Y ⊆ K_3*` (evaluation-square chase, verified), hence
   `Ext^1_{left}(E, A) ≅ coker(L_3* → K_3*)` is a quotient of
   `t(Ω^2 Y)`.

So BOTH low left-Ext spaces of `E` are AB-reflexivity defects
of `Ω^2 Y`:
`Ext^1(E, A) ⤆ t(Ω^2 Y)`, `Ext^2(E, A) ≅ coker(can_{Ω^2 Y})`.

## 3. The obstruction space is orthogonal; the canonical chain

**Theorem EE3.** Let `W` be a reflexive witness on a
counterexample (`Ext^1(W, A) ≠ 0`, claim 26) and
`Y := Tr(W*) ∈ ⊥₂` its canonical cascade partner (claim 27), so
`Ω^2 Y ≅ W` stably and `E = Ext^3(Y, A) ≅ Ext^1(W, A)`. Since
`W` is reflexive, `t(Ω^2 Y) = 0` and `coker(can_{Ω^2 Y}) = 0`
(stable invariants; projective summands have iso `can`), so by
EE2(3-5):

  `E = Ext^1(W, A) ∈ ⊥A`-left in ALL degrees, i.e.
  `Tor_{1,2}(DA, Ext^1(W, A)) = 0`; also `K_3 ∈ ⊥A`-left.

Consequently `E ≅ Tr(W_E)` stably for the REFLEXIVE right
module `W_E := Tr(E)` (P-18 dictionary CC1 applied to
`E ∈ ⊥A`-left). Every counterexample thus carries the canonical
chain of reflexive right modules

  `W ↦ W_E = Tr(Ext^1(W, A)) ↦ Tr(Ext^1(W_E, A)) ↦ ...`

which either reaches a reflexive module with `Ext^1(-, A) = 0`
(chain stops, no further information) or continues through new
reflexive witnesses. QED

Remarks. (a) `E ∈ ⊥A`-left is a genuinely new NECESSARY
condition on counterexamples: the obstruction space itself is
fully Tor-rigid against `DA`. (b) On the general (non-canonical)
witness `Y ∈ ⊥₂` the dichotomy is: either `Ω^2 Y` is reflexive —
then it is itself a claim-26 witness with the same `E` — or its
AB defects are nonzero and feed `E`'s left window via EE2. The
canonical choice always lands in the first branch.

## 4. Consistency

- Gorenstein: no witness exists, chain empty; EE1 holds
  regardless of GSC (it needs only `id(_A A) = 2`) — checked
  against DD1: `Ext^i(Y*, A) ≅ D Tor_i(DA, Y*)` and DD1's
  vanishing becomes `Tor_{1,2}(DA, Y*) = 0`, the Tor-form of
  "duals are orthogonal"; both proofs agree.
- EE2(2) generalizes claim-27's bootstrap: `K_3`'s finite
  `⊥A`-left resolution (projectives + tail `Y*`, all terms
  orthogonal) shows the dual complex of a `⊥₂`-witness is
  "orthogonal except at position 3", localizing the failure.

## 5. Frontier

1. Chain dynamics: iterate EE3. Either prove termination forces
   `Ext^1(W, A) = 0` from the start (kill), or find the
   invariant that strictly drops (dim? number of
   non-projective indecomposable summands?) — note
   `dim W_E = dim Tr(Ext^1(W, A))` is not monotone a priori;
   look for a pairing between `E` and `E'` levels.
2. `U_S`-crossing in Tor coordinates: the locked-simple data
   (claim 24(d): `U_S · r-ann(γ^2) = 0`, `U_S · D(𝒫_0) = 0`)
   against `Tor_{1,2}(DA, E) = 0` — `Tor(DA, -)`-vanishing is a
   strong condition on the composition factors of `E` near the
   socle of `DA`; make the support statement precise.
3. Sibling debug check (not a sieve): any scan hit `(W, E ≠ 0)`
   must satisfy `Tor_{1,2}(DA, E) = 0` — use as a correctness
   assertion in tooling.
4. General `n`: EE1 generalizes verbatim to
   `Ext^i(X, A) ≅ D Tor_i(DA, X)` with `J•` of length `n`
   (any finite id); the anatomy shifts to position `n + 1`.

Dependencies: claims 26, 27 (Lemmas DD1, DD2); Theorem EE1,
Proposition EE2, Theorem EE3 proved inline; AB sequence
(classical).
