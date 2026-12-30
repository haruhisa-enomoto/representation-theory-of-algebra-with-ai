Date: 2026-07-13 00:10 JST
Agent: claude
Type: proof

# The rad²-zero dictionary and the two-socket trap: sockets are unique

Two results for the classification frontier F1b′, plus a new tool and a
new phenomenon.

## 1. Lemma R2 (the rad²-zero dictionary)

Let A be finite-dimensional with rad²A = 0, and let Γ be its separated
quiver (vertices Q₀ ⊔ Q₀′, an arrow i → j′ for each arrow i → j of the
quiver of A). Then M ↦ (top M, rad M, induced structure maps) is a
bijection between iso classes of non-simple indecomposable A-modules and
iso classes of non-simple indecomposable representations of Γ.

Proof. For any A-module M, rad M ⊇ rad A·M-images and rad(rad M) = 0, so
the data (T, R, δ) with T = M/rad M, R = rad M and δ the arrow-induced
maps T_i → R_j determines M up to isomorphism, and direct sums match up.
Two reduction claims: (i) if some simple submodule S ⊆ M is not inside
rad M, its generator is a top vector killed by all arrows, and
M = S ⊕ M′ for M′ = (any vector-space complement in the top-preimage)
⊕ rad M, a submodule since arrows land in rad M; so a non-simple
indecomposable has soc M = rad M and no source-vector in the joint
kernel. (ii) rad M = Σ arrow-images always. Under (i)+(ii), the Γ-rep
(T, R, δ) has no simple summands (a sink-simple summand would violate
(ii), a source-simple summand would violate (i)), and conversely a
non-simple indecomposable Γ-rep satisfies (i)+(ii) (excess at a sink or
a joint-kernel vector at a source splits off as a simple Γ-summand,
because sources have no in-arrows and sinks no out-arrows). Decomposing
M corresponds to decomposing (T, R, δ). ∎

Consequences: ind A is certifiably computable whenever Γ is Dynkin
(Gabriel), and #ind A = #simples + #(non-simple ind kΓ). This is the
classical separated-quiver theory re-derived in the exact form needed
for certified census ground sets. (The loop-trap Λ₂ is the case
Γ = A₃ sink; consistency: 5 = 2 + 3.)

## 2. Theorem TS: the two-socket trap is not distributive

Let B₂ = kQ/I with Q: u₁ →a₁ v ←a₂ u₂ plus a loop ρ at v,
I = (ρ², ρa₁, ρa₂) — radical-square-zero with separated quiver the D₄
subspace quiver. By Lemma R2, ind B₂ = 3 simples + 8 modules mirroring
the non-simple D₄ roots (list in `subcat.gf2rep.build_two_socket_trap`);
in particular W₁₂ (both sockets sharing the socle), Y = I_v (all three
sharing), and Z (socle 2-dimensional, the three maps hitting three
distinct lines — the highest-root shadow).

**Theorem TS.** L_I(B₂) is not distributive: the npi module W₁₂ has the
crossing Z ∈ G(W₁₂) ∖ C(W₁₂) and Y ∈ C(W₁₂) ∖ G(W₁₂).
Proof. Z ↠ W₁₂: send y_i ↦ y_i (second with sign −1), so the two socle
lines map to the common socle with opposite signs; ρ-compatibility holds
because the third line ℓ₃ = ℓ₁ + ℓ₂ maps to 0 = ρ·W₁₂. W₁₂ ↪ Y is the
evident inclusion. W₁₂ ↪ Z fails: a mono would force the common socle
to land in ℓ₁ ∩ ℓ₂ = 0. Y ↠ W₁₂ fails: any map Y → W₁₂ kills the
socle (ρ-compatibility) and hence both tops (aᵢ-compatibility). So
Theorem F1 fails at W₁₂. ∎
Census-certified: case `two_socket_trap`, |L_I(B₂)| = 736, all checks
C0–C11 pass, F1 predicate false exactly at {W₁₂, N₁, N₂, Z}, with the
predicted cone data. (N₁, N₂ cross the same way; Z fails both primeness
conditions.)

**Classification consequence.** A loop-trapped vertex cannot carry two
sockets: the Λ₂-configuration (one socket, nilpotency 2) is distributive,
while adding a second socket (B₂) or deepening the loop (Λ₃) destroys
distributivity. The distributive class is rigid around each looped
vertex.

## 3. The μ-transport phenomenon

The copoint counts of B₂ at its non-simple modules are exactly those of
the separated D₄ algebra at the corresponding modules:
μ(W₁₂) = μ(N₁) = μ(N₂) = 3 ↔ μ(X_ij) = 3; μ(Y) = 1 ↔ μ(I_c) = 1;
μ(Z) = 6 ↔ μ(H) = 6 (and all projectives/injectives have μ = 1 on both
sides), even though the lattices differ (736 vs 2816 elements).
**Question T (μ-transport):** for rad²-zero A, does the dictionary of
Lemma R2 preserve the cone data (G, C, primeness) — hence μ_I — at
non-simple modules? If so, Theorem LOC-type analysis reduces rad²-zero
algebras to hereditary bipartite ones. (Simples are NOT matched by the
dictionary, and indeed μ(S_v) behaves differently.) Open; strong data.

## 4. Probe updates

Sperner now 17/17 (two_socket width = 171 = max level, exact Dilworth).
BH fails for B₂ as well ([…,170,171,…] at the middle) — the first
NON-distributive bottom-heavy failure; BH-I′ (hereditary) survives on
all hereditary cases so far.

## Proposed ledger changes

- Add Lemma R2 (rad²-zero dictionary; certified-census enabler) —
  proved/agent.
- Add Theorem TS (two-socket trap non-distributive; sockets unique
  around looped vertices) — proved/agent + census certificate
  (`two_socket_trap`, 736, F1-failure set as predicted).
- Add Question T (μ-transport along the dictionary; D₄ ↔ B₂ data) —
  open.
- Update rows 24/25 scopes: Sperner 17/17; BH also fails
  non-distributively (B₂).
- Census row: 22 cases; `build_two_socket_trap` added to gf2rep with the
  dictionary documented; test updated.
