# Stratum P-15: exact test class, generalized bricks, the reachability criterion

Date: 2026-07-24T19:52:11+09:00
Agent: claude

Setting as in P-13/P-14: `id(_A A) = 2`, `DA = D(A)_A`,
`γ^2 = Ext^2(DA, A) ≠ 0` on the remaining kernel,
`V = V_A ∩ V_σ`, `E_1` = the Step-1 universal extension
`0 → A → E_1 → DA^{r_1} → 0` (kills `Ext^1`). Identify
`End_A(DA) ≅ A` (`a` acts by `(a ⋆ φ)(x) = φ(xa)`).

## 1. The test class is exactly DA^⊥

**Lemma Z0.** `𝒞 := {H^0(T) : T ∈ V} = DA^⊥`. Hence claim 20's
(★) reads: `δ_M = 0` for every `M ∈ DA^⊥`.

Proof. `⊇` is P-12 (W2.1(1)). `⊆`: let `T ∈ V`, `M = H^0(T)`,
and apply `Hom(DA, -)` to the truncation triangle
`τ^{≤-1}T → T → M → (τ^{≤-1}T)[1]`. For `i ≥ 1`:
`Hom(DA, T[i]) = 0` (`V_σ`) and
`Hom(DA, (τ^{≤-1}T)[i+1]) = 0` because `(τ^{≤-1}T)[i+1] ∈
D^{≤ -i-2} ⊆ D^{≤-1}` and `Hom(D^{≥0}, D^{≤-1}) = 0`; the LES
squeezes `Ext^i(DA, M) = 0`. QED

(This sharpens P-12's Proposition W2.1(2), which only bounded
`𝒞`; nothing recorded there is false, but the hedge is now
removable. Claim 20 annotated.)

## 2. Generalized bricks

**Lemma Z1.** Let `0 → W' → U →π DA → 0` be exact with
`U ∈ add(DA ⊕ A)`. Then:

1. `W'[-1] ∈ ⊥V` (and `U`, `DA` stalks are handled as before, so
   `{DA, W'}`-filtered modules `G` have `G[-1] ∈ ⊥V`);
2. `Ext^2(DA, W') ≅ Ext^2(DA, U)`, which vanishes iff the
   projective part of `U` avoids `γ^2` (i.e. lies in
   `𝒫_0 := add{P projective : Ext^2(DA, P) = 0}`).

Proof. (1) For `T ∈ V`: `Hom(DA-stalk, T[1]) = 0` by `V_σ`;
`Hom(P-stalk, T[1]) = Hom_A(P, H^1 T) = 0` for projective `P` by
`V_A`; so `Hom(U, T[1]) = 0`, and the contravariant LES of the
brick triangle squeezes `Hom(W', T[1])` between it and
`Hom(DA, T[2]) = 0`. (2) Second-variable LES of the brick
sequence; the flanking terms `Ext^1(DA, DA)`, `Ext^2(DA, DA)`
vanish; `Ext^2(DA, U) = Ext^2(DA, P-part)` by self-orthogonality.
QED

## 3. The reachability criterion

For `f ∈ End(DA)` write `γ^2 ∘ f` for Yoneda precomposition. Set

```text
𝔞 := {f ∈ End(DA) : γ^2 ∘ f = 0}   (a right ideal of End(DA)),
R  := Σ_{f ∈ 𝔞} im(f) + Σ_{P' ∈ 𝒫_0} tr_{P'}(DA)  ⊆ DA,
```

where `tr_{P'}(DA) = Σ{im(g) : g ∈ Hom(P', DA)}`. `R` is the
"reachable part" of `DA`. Note `𝔞` contains every endomorphism
factoring through a projective in `𝒫_0`, and more generally
`γ^2 ∘ f = 0` whenever `f` factors through ANY projective `P`
with the `γ^2`-classes dying on `im`-side — but the two
summands of `R` are the certified sources.

**Theorem Z.** Let `id(_A A) = 2`. If `R = DA`, then criterion
(‡) of claim 21 holds (with generalized bricks) and
`id(A_A) = 2`.

Proof. Choose finitely many `f_1, ..., f_a ∈ 𝔞` and
`g_1, ..., g_b` (`g_j: P'_j → DA`, `P'_j ∈ 𝒫_0`) whose images
sum to `DA` (possible: `R = DA` and `DA` finite length). Let
`U := DA^a ⊕ (⊕_j P'_j)` and `π := (f_i; g_j): U ↠ DA`,
`W' := ker π`. Run the three-step iteration of Theorem Y with
`W'` in place of `W`:

- Step 1 unchanged: `Ext^1(DA, E_1) = 0`,
  `Ext^2(DA, E_1) ≅ γ^2` (the Step-1 LES flanks by
  `Ext^{1,2}(DA, DA^{r_1}) = 0`, so nothing is killed at level
  2 — the iso is natural in the first argument).
- Step 2 surjectivity: the connecting map
  `∂: Ext^1(W', E_1) → Ext^2(DA, E_1)` has image
  `ker(π^*: Ext^2(DA, E_1) → Ext^2(U, E_1))` (first-variable
  LES of the brick sequence, `Ext^1(U, E_1)`-term feeds the
  kernel side only). Components of `π^*`: precomposition with
  `f_i` — zero on `Ext^2(DA, E_1) ≅ γ^2` since `f_i ∈ 𝔞` — and
  restriction to `Ext^2(P'_j, E_1) = 0` (projective first
  argument). So `π^* = 0` and `∂` is surjective: choose
  `e_2 ∈ Ext^1(W'^m, E_1)` lifting a basis of `Ext^2(DA, E_1)`.
- Step 2 no-feedback: `Ext^2(DA, E_2) ≅ Ext^2(DA, W')^m = 0` by
  Lemma Z1(2) (`P'_j ∈ 𝒫_0`), using `Ext^3(DA, -) = 0`.
- Step 3 unchanged.

`E_3 ∈ DA^⊥` with cokernel filtered by `{DA, W'}`; Lemma Z1(1)
supplies `G[-1] ∈ ⊥V`; claims 21/19 conclude, and Zaks gives
equality. QED

**Corollary Z2 (obstructed simple).** Every GSC counterexample
with `id(_A A) = 2` has a simple right module `S` occurring in
`top(DA)` such that:

1. `Ext^2(DA, P(S)) ≠ 0` (its projective cover supports `γ^2`);
2. `S` does not occur in `top(R)`: no endomorphism of `DA`
   annihilating `γ^2` by precomposition reaches `S` in its
   image top, and no map from a `γ^2`-avoiding projective does.

Proof. `R ⊊ DA` (else Theorem Z) iff (Nakayama) some simple in
`top(DA)` is missed by `R`. A missed `S`: every `g: P(S) → DA`
hitting `S`-top would put `im g ⊆ R` if `P(S) ∈ 𝒫_0`, so
`Ext^2(DA, P(S)) ≠ 0`. QED

**Consistency.** If `Ext^2(DA, T_0) = 0` then every
`P(S)`, `S ≤ top(DA)`, lies in `𝒫_0` and the cover
`T_0 ↠ DA` already realizes `R = DA` — Theorem Z strictly
subsumes Theorem Y and claim 22. The `domdim ≥ 1` route is the
special case where `T_0` is injective.

## 4. What the obstruction now says

On the remaining kernel, `DA` has a top-simple `S` that is
"γ^2-locked": reachable only through maps that carry `γ^2`.
Two structural handles for the next stratum:

- Endomorphisms factoring through projectives: for
  `f = g ∘ h`, `h: DA → P`, `g: P → DA`, one has
  `im f = g(h(DA))` and `γ^2 ∘ f = (γ^2 ∘ g) ∘ h`. The locked
  simple forces: for every such factorization hitting `S`,
  `γ^2 ∘ g ∘ h ≠ 0` — a faithfulness statement pairing the
  `γ^2`-action with the trace `tr_{DA}(P)`.
- The socle route: elements `a ∈ A` with `a ⋆ ∈ 𝔞` have
  `im(a⋆) = D(A/ ...)`-computable form; `𝔞 ⊇` the left
  annihilator data of `γ^2` as a left `A`-module via
  `End(DA) ≅ A`. Cross with claim 16's witness simples and the
  claim-22 fact `domdim = 0`.

## 5. Frontier

1. Decide whether the `γ^2`-locked simple can coexist with
   `γ^2 = Ext^2(DA, A)` being a FINITE-dimensional bimodule with
   faithful-side constraints: compute `γ^2 ∘ f` for `f = a⋆`,
   `a ∈ soc`-layers, and for Nakayama-functor-induced
   endomorphisms; a forced element of `𝔞` hitting `S` would end
   GSC at `n = 2`.
2. The dual criterion: rerun everything on the left (the
   campaign hypothesis `id(_A A) = 2` is right-left loaded; a
   counterexample also satisfies the LEFT analog of Corollary Z2
   for the left `γ^2` — two locked simples, one per side; their
   interaction via `D` is unexplored).
3. General `n`: reachability with bricks
   `{Ω^j-generalized}`, `j ≤ n-1`, plus the `A[k]`-triangle
   sweep (P-14 frontier 2).

Dependencies: claims 11, 17, 19, 20 (annotated), 21, 22; Lemmas
Z0, Z1, Theorem Z, Corollary Z2 proved inline.
