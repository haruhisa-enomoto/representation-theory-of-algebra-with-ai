# Stratum P-18: the reflexive form — GSC at n = 2 in torsion-theory coordinates

Scope correction (2026-09-09T01:43:08+09:00): CC3's auxiliary identity is not valid
for every N; it requires Ext¹(I⁰,N)=0. Its actual argument uses
N=τW∈(DA)^perp, so the witness-pairing statement remains valid.
See [the exact sequence and counterexample](2026-09-09-014308-canonical-injective-trace-and-corrected-ext-scope.md).

Date: 2026-07-24T20:23:57+09:00
Agent: claude

Setting: `id(_A A) = 2`, `Z_1 = E(A_A)/A`, `Q = _A D(A)`,
`⊥A = {X ∈ A-mod : Ext^{≥1}(X, A) = 0}` (degrees 1, 2 suffice),
`(-)* = Hom(-, A)`, `Tr` = Auslander–Bridger transpose,
`τ = D Tr`. All modules f.g.; "stably" = up to
projective/injective summands. Target: the claim-25 criterion
`Ext^1(Z_1, M) = 0 ∀ M ∈ DA^⊥`, equivalently
`Ext^1(X, ΩQ) = 0 ∀ X ∈ ⊥A`.

## 1. The Tor–transpose formula

**Lemma CC0.** For a f.g. right module `W` (no projective
summands) and any right module `N`:
`Tor_1^A(N, Tr W) ≅ \underline{Hom}_A(W, N)`.

Proof (standard, rederived). Present `P_1 →f P_0 → W → 0`; then
`P_0* →f* P_1* → Tr W → 0` is a presentation of the left module
`Tr W`. Continue a projective resolution `K → P_0* → P_1*`.
Apply `N ⊗_A (-)` and use `N ⊗ P* ≅ Hom(P, N)`:
`Tor_1(N, Tr W) = ker(Hom(P_0, N) → Hom(P_1, N)) / im(N ⊗ K)`.
The kernel is `{g: P_0 → N : g f = 0} ≅ Hom(W, N)`. Since
`K ↠ ker(f*) ≅ W*` (same factoring argument) and `⊗` is right
exact, the image equals the image of the evaluation
`N ⊗ W* → Hom(W, N)`, `n ⊗ α ↦ (w ↦ n·α(w))` — exactly the
maps factoring through free modules. QED

**Lemma CC1 (dictionary).** `X ∈ ⊥A` (left, no projective
summands) iff `X ≅ Tr W` for a 2-torsionfree right module `W`
(then `W ≅ Tr X` stably). By the Auslander–Bridger sequence
`0 → Ext^1(Tr W, A) → W → W** → Ext^2(Tr W, A) → 0`
(classical), 2-torsionfree = REFLEXIVE. So
`Tor_1(Z_1, X) ≅ \underline{Hom}(W, Z_1)` with `W = Tr X`
reflexive, and `D Tor_1(Z_1, X) ≅ Ext^1(X, D Z_1) =
Ext^1(X, ΩQ)`.

## 2. The connecting isomorphism

**Lemma CC2.** Let `κ = [0 → A → I^0 → Z_1 → 0] ∈
Ext^1(Z_1, A)` and let `W` be torsionless. Yoneda precomposition
`g ↦ κ ∘ g` induces an isomorphism
`∂̄: \underline{Hom}(W, Z_1) ≅ Ext^1(W, A)`.

Proof. Well defined: if `g` factors through a projective `P`,
then `κ ∘ g` factors through `Ext^1(P, A) = 0`. Surjective: the
LES of `Hom(W, -)` at `0 → A → I^0 → Z_1 → 0` ends
`Hom(W, Z_1) →∂ Ext^1(W, A) → Ext^1(W, I^0) = 0`. Injective:
if `κ ∘ g = 0` then `g` lifts to `h: W → I^0`; embed
`ι: W ↪ F` free (torsionless); injectivity of `I^0` extends `h`
to `h̃: F → I^0`, and `g = (p ∘ h̃) ∘ ι` factors through `F`.
QED

## 3. The reflexive form

**Theorem CC.** Let `id(_A A) = 2`. The following are equivalent
to `A` being Gorenstein (extending claim 25's list):

7. `Tor_1^A(Z_1, X) = 0` for every `X ∈ ⊥A`;
8. `X → I^0 ⊗_A X` is injective for every `X ∈ ⊥A`;
9. `\underline{Hom}(W, Z_1) = 0` for every reflexive right
   module `W` — every map from a reflexive module to `Z_1`
   factors through a projective;
10. `Ext^1(W, A) = 0` for every reflexive right module `W`;
11. for every right module `C` with a reflexive (first) syzygy:
    `Ext^2(C, A) = 0`.

Proof. (7)⟺(claim 25(4)): `D Tor_1(Z_1, X) ≅ Ext^1(X, ΩQ)`
(Lemma CC1). (7)⟺(8): the `- ⊗ X` LES of
`0 → A → I^0 → Z_1 → 0` reads
`Tor_1(I^0, X) → Tor_1(Z_1, X) →∂ X → I^0 ⊗ X` (using
`Tor_1(A, X) = 0`), so `ker(X → I^0 ⊗ X) = im ∂ ≅
Tor_1(Z_1, X)/im Tor_1(I^0, X)`; and the `D`-dual of
`Tor_1(I^0, X) → Tor_1(Z_1, X)` is
`Ext^1(X, ΩQ) → Ext^1(X, P_0(Q)) = 0` (`X ∈ ⊥A`), so the
`Tor_1(I^0, X)`-image is zero and (8) ⟺ `Tor_1(Z_1, X) = 0` ⟺
(7). (7)⟺(9): Lemmas CC0/CC1, ranging `X` over `⊥A` ⟺ `W` over
reflexives. (9)⟺(10): Lemma CC2 (reflexive ⟹ torsionless).
(10)⟺(11): any torsionless `W` is a syzygy
`0 → W → F → C → 0`, and the `Hom(-, A)` LES plus
`Ext^{1,2}(F, A) = 0` give `Ext^1(W, A) ≅ Ext^2(C, A)`;
conversely each `C` with reflexive syzygy arises this way.
QED

**Corollary CC3 (witness pairing).** `D` and `Tr` implement a
stable bijection {reflexive right `W`, no projective summands}
↔ {non-injective `M ∈ DA^⊥`}: `M = D(Tr W) = τW` and
`W = Tr(D M)`. Under it the two witness conditions agree:
`Ext^1(W, A) ≅ D Ext^1(Z_1, τW)`. A counterexample's witness
receiver (claim 25) and reflexive witness are τ-partners.

Proof. `W` reflexive ⟺ `Tr W ∈ ⊥A` (CC1); `D(⊥A) = DA^⊥`
(claim 24 dictionary); `τ = D Tr`. Non-projectivity of `W`
corresponds to non-injectivity of `τW` under these conventions.
The formula: Auslander–Reiten duality
`Ext^1(W, A) ≅ D \overline{Hom}(A, τW)` plus the identity
`\overline{Hom}(A, N) ≅ Ext^1(Z_1, N)` for every `N` (in the
LES of `0 → A → I^0 → Z_1 → 0`, the connecting
`δ: Hom(A, N) → Ext^1(Z_1, N)` is surjective because
`Ext^1(I^0, N) = 0`, and its kernel is exactly the
`I^0`-factoring = injectively trivial maps). This re-derives
(10)⟺(claim 25(3)) by a SECOND route (AR duality), independent
of Lemma CC0 — the two derivations agreeing is a strong
coherence check on P-17/P-18. QED

## 4. Consistency

- Gorenstein direction of (10): if `id(A_A) = 2`, reflexive =
  2-torsionfree modules are second syzygies stably
  (Auslander–Bridger over Gorenstein), so `Ext^1(W, A) =
  Ext^1(Ω^2 V, A) = Ext^3(V, A) = 0` since `id(A_A) = 2` kills
  right `Ext^{≥3}(-, A)`. Matches Theorem BB (1)⟹(4).
- `n = 1` shadow: the analogue of (10) at `id(_A A) = 1` is
  `Ext^1(W, A) = 0` for every TORSIONLESS right `W`
  (1-torsionfree is the dictionary partner of the
  `Ext^1(X, A) = 0` window). GSC holds at `n = 1` by claim
  21(d), so the analogue is true a posteriori; no independent
  proof claimed.
- Both sides of the τ-pairing reproduce claim 25's
  indecomposable/non-injective normalizations.

## 5. What is gained

The criterion now lives in classical torsion theory: a GSC
counterexample at `n = 2` is exactly an algebra with
`id(_A A) = 2` carrying a REFLEXIVE right module `W` with
`Ext^1(W, A) ≠ 0` (equivalently a module `C` with reflexive
syzygy and `Ext^2(C, A) ≠ 0`). The tension: reflexivity is a
finiteness/duality condition (`W ≅ W**`), while
`Ext^1(W, A) ≠ 0` is an infinite-id-side condition; the
`id(_A A) = 2` hypothesis constrains the LEFT modules `W*`,
`Tr W` but not directly the right `Ext` into `A`. The sides
alternate under `(-)*` — this alternation is the precise
two-sidedness of the conjecture.

## 6. Frontier

1. Reflexive hunt (proof side): for reflexive `W`, `W*` is a
   left module with `W ≅ W**`; study the pair
   `(Ext^1(W, A), Ext^{1,2}_left(W*, A))` — if `W* ∈ ⊥A`-left,
   then `W ≅ W**` is a 2-syzygy of `coker(P_0'* → P_1'*)` and
   `Ext^1(W, A) ≅ Ext^3(V, A)`-right for the co-defect `V`;
   iterate the `(-)*`-alternation into a ladder and look for
   descent/periodicity forced by `id(_A A) = 2`.
2. τ-loop: `Ext^1(W, A) ≅ D Ext^1(Z_1, τW)` with `τW ∈ DA^⊥`;
   feed `τW`'s own `DA^⊥`-coresolution back through claim 25 —
   an AR-quiver-local argument at the `A`/`Z_1` position.
3. Sibling: enumerate reflexive indecomposables `W` (compute
   `W**` via two dualizations) and test `Ext^1(W, A) ≠ 0` — an
   exact counterexample check, usually cheaper than the
   `DA^⊥`-scan; equivalent by Corollary CC3.
4. General `n`: `X ∈ ⊥A` (window `1..n`) ⟺ `Tr X`
   n-torsionfree; Lemmas CC0/CC2 are n-independent; the
   approximation consequence again stops at the first triangle
   (`A[k]`-family blocker).

Dependencies: claims 24, 25; Lemmas CC0, CC1, CC2, Theorem CC,
Corollary CC3 proved inline; classical inputs: Auslander–Bridger
sequence and k-torsionfreeness (Memoir 1969, standard),
Auslander–Reiten duality (standard).
