# Stratum P-23: trace annihilation and the tail transform law

Correction (2026-09-09T01:43:08+09:00): The unrestricted identification Ext¹(Z₁,A)≅A/𝔷 in HH2 is false.
The trace-annihilation argument is retained.
See [the exact correction and counterexample](2026-09-09-014308-canonical-injective-trace-and-corrected-ext-scope.md).

Date: 2026-07-25T08:26:12+09:00
Agent: claude

Setting: `A` any f.d. algebra unless a claim states an id
hypothesis. `ι: A_A ↪ I^0 = E(A_A)` the injective envelope,
`κ = [0 → A → I^0 → Z_1 → 0]`. Trace ideals:
`𝔷 := tr_{I^0}(A) = {h(1) : h ∈ Hom_A(I^0, A)}` (right-module
maps), and on the mirror side `𝔷' := tr_{E(_A A)}(A)` (left
envelope). Both are TWO-SIDED ideals (compose with `λ_a`, `ρ_r`).

## 1. Trace annihilation

**Theorem HH1.** For EVERY right module `W` and every `i ≥ 1`:

  `𝔷 · Ext^i_A(W, A) = 0`

(left action via the bimodule `A`). Mirror: for every left `X`
and `i ≥ 1`: `Ext^i_{left}(X, A) · 𝔷' = 0` (right action).

Proof. Let `a = h(1)`, `h: I^0 → A`. Then `λ_a = h ∘ ι: A → A`
(both right-linear, agree at `1`). So the induced action on
`Ext^i(W, -)` factors as
`Ext^i(W, A) → Ext^i(W, I^0) → Ext^i(W, A)`, and the middle
group is `0` for `i ≥ 1` since `I^0` is injective. QED

**Proposition HH2 (identifications).**

1. `a ∈ 𝔷` ⟺ `λ_a` factors through an injective module ⟺
   `λ_a` is an injectively trivial endomorphism of `A_A`
   (envelope property extends any factorization to `I^0`).
   Hence `A/𝔷 ≅ \overline{End}_A(A_A)` (End modulo
   injectives), and by the P-18 identity
   `\overline{Hom}(A, N) ≅ Ext^1(Z_1, N)` at `N = A`:
   `Ext^1(Z_1, A) ≅ A/𝔷` — the fundamental class `κ` generates
   it, `a ↦ a·κ`.
2. Mirror through `D`: `a ∈ 𝔷'` ⟺ the endomorphism `D(ρ_a)` of
   `DA_A` lifts along the projective cover `T_0 ↠ DA` ⟺
   `D(ρ_a)` is projectively trivial. Hence under
   `End(DA) ≅ A` (claim 23): `A/𝔷' ≅ \underline{End}_A(DA_A)`
   (End modulo projectives).
3. `𝔷 = A` ⟺ `A` selfinjective (`h(1) = 1` splits `ι`);
   likewise `𝔷' = A`. On a non-selfinjective algebra both
   quotients are nonzero.

So: the whole right obstruction theory `Ext^{≥1}(-, A)` is a
module theory over `Ā := A/𝔷 = \overline{End}(A_A)`, and the
left one over `A/𝔷' = \underline{End}(DA)`. Scope note: this is
contentful exactly when the trace ideal is nonzero; `𝔷 ⊇ tr_P(A)
= (AeA`-parts`)` for every projective-injective summand `eA ⊆
I^0`, but a claim-22 counterexample has `domdim = 0`, so
nonvanishing of `𝔷` must come from non-split maps `I^0 → A`.

**Corollary HH3 (annihilator squeeze).** Let `r(𝔷) := {b ∈ A :
𝔷 b = 0}` (a two-sided ideal). Every torsionless module `T`
with `𝔷·T = 0` embeds in `r(𝔷)^m`. Consequently, on any algebra
with `r(𝔷) = 0`: no chain run has a torsionless terminal — in
particular horn (A*) is impossible, and every run ends at (B*)
or recurses (C*). (All obstruction spaces `E = Ext^1(W̃, A)`
satisfy `𝔷E = 0` by HH1; a torsionless terminal embeds into
free modules.) Also `𝔷·γ^2 = 0` for `γ^2 = Ext^2(DA, A)` —
the trace ideal joins the claim-23/24 locked-simple ring data.

## 2. The tail transform law

**Theorem HH4.** (Any algebra.) Let `E` be a left module,
reduced, with minimal presentation `P_1 → P_0 → E → 0`, and
`W^+ := Tr E` (right). Then, with all Ext on the right side:

- `Ext^1(W^+, A) ≅ t(E)`, `Ext^2(W^+, A) ≅ q(E)` (AB defects —
  this is FF1's identification);
- `Ext^j(W^+, A) ≅ Ext^{j-2}(E*, A)` for all `j ≥ 3`
  (split `0 → E* → P_0* → P_1* → W^+ → 0` into two short exact
  sequences; `P_i*` are right projectives).

So one chain step `W ↦ W^+ = Tr(Ext^1(W, A))` transforms the
FULL witness tail: degree 1 and 2 become the AB defects of
`E = Ext^1(W, A)`, and the tail from degree 3 up is the
right-Ext tail of the DUAL `E*`, shifted by 2. (Coherence: the
`j = 2` case recomputed through the splitting gives
`coker(P_0 → E**) = q(E)` — agrees with the AB route.)

**Corollary HH5 (terminal windows).** At `id(_A A) = 2`, on a
counterexample:

1. (B*) fixed point `E ∈ 𝒯`: `E* = 0` and `E** = 0`, so the
   fixed-point witness `W'' = Tr E` has PURE tail
   `(E, 0, 0, 0, ...)`: `Ext^1(W'', A) ≅ E` and
   `Ext^j(W'', A) = 0` for ALL `j ≥ 2` — strengthening GG3(4)
   from a gap at one position to full vanishing. The cascade
   partner `V'' = Tr(W''*) ∈ ⊥₂` is a SPIKE WITNESS: exactly
   one nonvanishing Ext against `A`, namely
   `Ext^3(V'', A) ≅ E`.
2. (A*) halt `E ∈ 𝒢`: `t(E) = q(E) = 0` and `E* ∈ 𝒢`-right
   (duals of totally reflexives are totally reflexive), so
   `W^+ = Tr E` has zero tail — `W^+ ∈ ⊥∞` — reproving GG2's
   halting branch from the transform law; the two derivations
   agree.
3. Every witness tail (all `Ext^i(W̃, A)`, `i ≥ 1`) is a
   `Ā`-module (HH1). A (B*) spike is a single `Ā`-module `E`
   with `E ∈ 𝒯`; an (A*) halt is a totally reflexive
   `Ā`-module that is torsionless over `A`, forcing
   `r(𝔷) ≠ 0` when `𝔷 ≠ 0` (HH3).

## 3. Consistency

- Selfinjective: `𝔷 = A`, so HH1 says `Ext^{≥1}(-, A) = 0` —
  true (`A` injective) — and `Ext^1(Z_1, A) ≅ A/𝔷 = 0` with
  `Z_1 = 0`: coherent.
- HH1 at `W = Z_1`: `𝔷·Ext^1(Z_1, A) = 0` matches
  `Ext^1(Z_1, A) ≅ A/𝔷` being a genuine `A/𝔷`-module.
- The two computations of `Ext^2(W^+, A)` in HH4 agree; the
  (A*) branch of HH5 reproduces GG2 independently.
- HH1 is id-free and side-symmetric; nothing in this stratum
  uses `id(_A A) = 2` except HH5's appeal to the claim-29/30
  terminal classification.

## 4. What changed strategically

The counterexample kernel now reads: an id-left-2 algebra whose
stable ring `Ā = \overline{End}(A_A)` carries either a totally
reflexive torsionless nonzero module (A*), or a spike witness
with RHom-dead spike `E ∈ 𝒯` (B*), or an infinite recursion
(C*). The ring-theoretic data (`𝔷`, `r(𝔷)`, `Ā`) is finite and
computable per algebra — new sieve coordinates — and the
`𝔷`-annihilation is the first constraint binding ALL obstruction
spaces simultaneously, independent of the run.

## 5. Frontier

1. Compute `Ā = \overline{End}(A_A)` against the claim-22
   profile (`domdim 0`, `Ext^2(DA, T_0) ≠ 0`): non-split maps
   `I^0 → A` land in `rad`; is `𝔷 ⊆ soc`-adjacent? A structure
   theory for `𝔷` on counterexample profiles would sharpen HH3
   into a case split on `r(𝔷)`.
2. Cross `𝔷` with the locked simple: `𝔷·γ^2 = 0` vs
   `U_S · r-ann(γ^2) = 0` (claim 24(d)) — both live in the
   `End(DA) ≅ A` coordinates; compose the two annihilations.
3. (B*) spike witnesses: a spike `V''` has
   `RHom(V'', A) ≅ E[-3]`-plus-`Hom`-part; feed spikes back
   through EE1/Tor duality for a numerical contradiction
   (Euler characteristics of `T• ⊗` on a spike).
4. `Ā`-module theory: `Ext^1(Z_1, -)`-obstruction machinery of
   claim 25 restricted to `Ā`-modules; if `Ā` is semisimple or
   selfinjective-small on the enemy profile, the terminal
   objects may be classifiable outright.
5. General `n`: HH1/HH4 are id-free — they transport verbatim;
   the terminal classification they refine is still `n = 2`.

Dependencies: claims 23–30 (End(DA) ≅ A, CC3's
`\overline{Hom}(A, N) ≅ Ext^1(Z_1, N)`, FF1, GG1–GG3);
classical: injective envelope, trace ideals, AB sequence.
Theorems HH1, HH4, Propositions HH2, Corollaries HH3, HH5
proved inline.
