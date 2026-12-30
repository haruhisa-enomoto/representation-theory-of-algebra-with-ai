# Stratum P-16: the approximation form and the dual locked-simple data

Date: 2026-07-24T19:57:42+09:00
Agent: claude

Correction (2026-09-05): Lemma AA1's proof uses false t-structure
orthogonality. The [cotilting repair](2026-09-05-135033-cotilting-repair-and-finite-window-symmetry.md)
proves the approximation and special-preenvelope implications independently,
for every finite injective dimension. The stronger isolated AA1 conclusion
is not certified by the proof retained here.

Setting: `id(_A A) = 2`, `DA = D(A)_A`, `γ^2 = Ext^2(DA, A)`,
`V = V_A ∩ V_σ`, test class `𝒞 = DA^⊥` (Lemma Z0),
`End(DA) ≅ A` via `a ↦ a⋆`, `(a⋆φ)(x) = φ(xa)`. `D` = k-duality,
`Q = _A D(A)`, `⊥(_A A) := {X ∈ A-mod : Ext^{≥1}(X, A) = 0}`.
Note `Ext^{>2}_left(-, A) = 0` automatically (`id(_A A) = 2`), so
degrees `{1, 2}` already define `⊥(_A A)`. WLOG `A` connected,
not semisimple.

## 1. Ext^1-orthogonality replaces filtration

**Lemma AA1.** If `N ∈ mod-A` has `Ext^1(N, M) = 0` for all
`M ∈ DA^⊥`, then `N[-1] ∈ ⊥V`.

Proof. `T ∈ V ⊆ D^{≤0}`. In the truncation triangle for `T`,
`Hom(N, (τ^{≤-1}T)[1]) = 0` (t-structure vanishing), so
`Hom(N, T[1]) ↪ Hom(N, H^0T[1]) = Ext^1(N, H^0T)`, and
`H^0T ∈ DA^⊥` by Lemma Z0. QED

So in claim 21's criterion, "`G` finitely `{DA, Ω DA}`-filtered"
weakens to `G ∈ ⊥1(DA^⊥) := {N : Ext^1(N, DA^⊥) = 0}`. (The
filtered modules lie there: `Ext^1(DA, M) = 0` by definition,
`Ext^1(Ω DA, M) ≅ Ext^2(DA, M) = 0`, and `⊥1`-classes are
extension-closed.)

## 2. The approximation form

**Theorem AA2.** Let `id(_A A) = 2`. If `A_A` admits a left
`DA^⊥`-approximation (`φ: A → E_0` with `E_0 ∈ DA^⊥` such that
every map from `A` to a `DA^⊥`-module factors through `φ`), then
`id(A_A) = 2`.

Proof. (i) Replace `φ` by a left minimal version `φ_0: A → E_0`
(exists in Krull–Schmidt mod-A; Auslander–Smalø). (ii) `φ_0` is
mono: `A ↪ E(A)` is a map to a `DA^⊥`-module (injectives lie in
`DA^⊥`), so it factors through `φ_0`. (iii) Wakamatsu step:
`G := coker φ_0` satisfies `Ext^1(G, DA^⊥) = 0`. Given
`e ∈ Ext^1(G, M)`, `M ∈ DA^⊥`, represented by
`0 → M → X → G → 0`: pull back along `p_G: E_0 ↠ G` to get
`0 → M → Y → E_0 → 0` with `Y = X ×_G E_0 ∈ DA^⊥` (extension
closure). The map `λ = (0, φ_0): A → Y` is well defined
(`p_G ∘ φ_0 = 0`) and lifts `φ_0`. Since `Y ∈ DA^⊥`,
`λ = μ ∘ φ_0` for some `μ: E_0 → Y`; then `(p ∘ μ) ∘ φ_0 = φ_0`
and left minimality make `p ∘ μ` an automorphism, so `p` splits
and the pullback class dies. Hence `e ∈ im(δ: Hom(A, M) →
Ext^1(G, M))`; but `δ = 0` because every `A → M` extends along
`φ_0` (approximation property). (iv) Now
`0 → A → E_0 → G → 0` has `E_0`-stalk `∈ V` (`E_0 ∈ DA^⊥` gives
`V_σ`; a degree-0 stalk gives `V_A`) and `G[-1] ∈ ⊥V` (Lemma
AA1), i.e. it is a truncation triangle for `A` (claim 21).
Theorem W1 supplies the `A[1]`-triangle; Lemma U3 and claim 19
give `id(A_A) < ∞`; Zaks gives `= 2`. QED

**Corollary AA3.**
1. `DA^⊥` covariantly finite in `mod-A` implies `id(A_A) = 2`.
2. Representation-finite `A` satisfies (1) (a subcategory with
   finitely many indecomposables, closed under summands, is
   functorially finite) — an independent proof of GSC at `n = 2`
   for rep-finite algebras (consistency: known via
   `findim < ∞`).
3. Theorems Y and Z are instances: their `E_3` is a
   (non-minimal) special `DA^⊥`-preenvelope of `A`.

**Proposition AA4.** (★) of claim 20 holds iff `E(A_A)` is a
left `DA^⊥`-approximation of `A`. [By Z0, (★) says every
`A → M`, `M ∈ DA^⊥`, extends along `A ↪ E(A) = I^0`.] The
candidate-pair test is exactly the injective-envelope try of
Theorem AA2.

## 3. The dual form on the id-finite side

`M ∈ DA^⊥ ⟺ DM ∈ ⊥(_A A)` (Ext duality
`Ext^i(X, Y) ≅ Ext^i_left(DY, DX)`). Approximations dualize;
`D(A_A) = Q` and `D(E(A_A)) = P_0(Q)` (dictionary
`I^0 = D(P_0(Q))`).

**Theorem AA5 (restatement).** At `id(_A A) = 2`: if the left
module `Q = _A D(A)` admits a right `⊥(_A A)`-approximation in
`A-mod`, then `A` is Gorenstein (`id = 2` both sides). In
particular if `⊥(_A A)` is contravariantly finite. And (★) holds
iff the projective cover `P_0(Q) ↠ Q` is a right
`⊥(_A A)`-approximation.

Remarks.
1. Because `id(_A A) = 2`, `⊥(_A A)` is the all-degrees
   orthogonal class of Auslander–Reiten's contravariant
   finiteness papers — the campaign lands exactly in the AR
   circle (their theorems tie `⊥A`-contravariant-finiteness to
   finitistic-dimension conclusions; re-audit exact statements
   before citing in print).
2. resdim facts: every left module `M` has
   `⊥A`-resolution-dimension `≤ 2` (`Ω^2 M ∈ ⊥A` since
   `Ext^i(Ω^2 M, A) = Ext^{i+2}(M, A) = 0` for `i ≥ 1`,
   `i + 2 > 2 = id`); dually every right module has
   `DA^⊥`-coresolution-dimension `≤ 2` (`Z^2 M ∈ DA^⊥`,
   `pd DA = 2`). Both classes sit in Auslander–Buchweitz
   contexts EXCEPT the (co)generation axiom. `_A A` is
   Ext-injective in `⊥A` by definition, so `ω ⊇ add(_A A)`; the
   missing axiom is that `ω`-hat cogenerates `⊥A` (every
   `X ∈ ⊥A` embeds in an `ω̂`-module with `⊥A`-cokernel). That
   is not automatic precisely because torsionless-ness of
   `⊥A`-members is a RIGHT-side condition (`Ext^1_right(Tr X, A)`,
   the infinite-id side). The AB route is the structured attack
   on approximation-existence.
3. `n = 1` shadow: at `id(_A A) = 1` the Bongartz universal
   extension `0 → A → E_1 → DA^{r_1} → 0` IS a left
   `DA^⊥1`-approximation (the extension obstruction lies in
   `Ext^1(DA^{r_1}, M) = 0`), so the approximation exists
   unconditionally — matching claim 21(d). At `n = 2` the same
   universal extension fails to approximate exactly when
   `Ext^2`-junk obstructs — the `γ^2` story. Approximation
   existence at pd 2 is RS-hard in general; the campaign's edge
   is the extra structure (`Q` injective cogenerator, socle
   constraints below).

## 4. The locked simple, dualized

Precision of Corollary Z2 (this is what its proof shows):
`R ⊊ DA` gives `R + rad(DA) ⊊ DA`, hence a simple quotient
`q: DA ↠ S` with `q(R) = 0`. Set
`U_S := im(D(q): D(S) ↪ _A A)`, a simple left submodule of
`soc(_A A)`; `S = D(U_S)`.

**Proposition AA6.** On a counterexample at `n = 2`, with
`𝔞 = {a ∈ A : γ^2 · a = 0} = r-ann_A(γ^2)` (right ideal;
`γ^2 · a := γ^2 ∘ (a⋆)`) and `𝒫_0` as in claim 23:

1. `U_S · 𝔞 = 0`. [`q ∘ (a⋆) = D(ρ_a ∘ incl)` with
   `ρ_a: x ↦ xa`; it vanishes iff `U_S · a = 0`; `q(R) = 0`
   forces this for all `a ∈ 𝔞`.]
2. `U_S · D(P') = 0` for every `P' ∈ 𝒫_0`. [`q ∘ g = 0` for all
   `g: P' → DA` dualizes to: all left maps `A → D(P')` kill
   `U_S`; via `Hom(_A A, E) ≅ E` this is `U_S · D(P') = 0`.]
3. Component symmetry: `γ^2 = ⊕_{S'} Ext^2(DA, P(S'))` (second
   argument), and the claim-11 duality matches this with the
   first-argument decomposition of the left space:
   `Ext^2(DA, P(S')) ≅ Ext^2_left(D(P(S')), _A A)` with
   `D(P(S'))` left injective. So `𝒫_0` indexes the vanishing
   left components, and claim 22's obstruction
   `Ext^2(DA, T_0) ≠ 0` dualizes to `Ext^2_left(J^0, A) ≠ 0`,
   `J^0 = E(_A A)`.

Warnings and corrections.
- Rank-1 trap: for `a ∈ soc(_A A)`, `im(a⋆) ≅ D(Aa)` lies in
  `soc(DA) ⊆ rad(DA)` (connected non-semisimple), contributing
  NOTHING to top-coverage of `DA`. The top-hitting criterion for
  `a⋆` against `q` is `U_S · a ≠ 0`. In particular rank-1
  endomorphisms do not force `Ext^2(S, A) ≠ 0`; a tempting
  derivation of that kind is invalid.
- P-15 frontier (ii) withdrawn as stated: the machinery needs
  `pd(DA_A) = 2`, i.e. runs only on the side where
  `id(_A A) = 2`; on a counterexample `id(A_A) = ∞`, so there is
  no "left mirror" of Z2 obtained by rerunning on `A^op`. What
  does transport is the D-dual bookkeeping above (AA5, AA6.3).

## 5. Frontier

1. Prove existence of the right `⊥A`-approximation of `Q` at
   `n = 2` using: `Q` injective cogenerator, `⊥A`-resdim `≤ 2`,
   `A ∈ ω`; the AB-cogeneration gap (torsionless-ness of
   `⊥A`-members, a right-side condition) is the precise missing
   axiom.
2. Locked-simple hunt in dual coordinates: `U_S · 𝔞 = 0` with
   `𝔞 = r-ann_A(γ^2)`, plus `U_S · D(𝒫_0) = 0`; cross with the
   socle structure of `A` and claim 16 anatomy.
3. General `n`: the approximation form of the FIRST triangle
   generalizes (coresdim `≤ n` holds verbatim); the
   `A[k]`-family for `k ≥ 2` remains the blocker (P-12 scope
   warning).

Dependencies: claims 11, 19, 20, 21, 22, 23; Lemma AA1, Theorem
AA2, Corollary AA3, Propositions AA4, AA6, Theorem AA5 proved
inline; standard facts: minimal approximations in Krull–Schmidt
categories (Auslander–Smalø), Zaks; the Wakamatsu argument is
given inline and self-contained.
