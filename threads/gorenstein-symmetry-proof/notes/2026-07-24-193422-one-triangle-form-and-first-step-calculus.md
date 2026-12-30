# Stratum P-12: the one-triangle form at n = 2, and the first-step calculus

Date: 2026-07-24T19:34:22+09:00
Agent: claude

Correction (2026-09-05): Lemma W0 below is false. The
[cotilting repair](2026-09-05-135033-cotilting-repair-and-finite-window-symmetry.md)
gives explicit counterexamples and replacement proofs for the candidate
triangle and approximation conclusions. The historical argument is retained
below; do not reuse its t-structure vanishing assertion.

Standing notation. `id(_A A) = n = 2` throughout unless a step is
marked general-`n`. `σ` = Normal form C (degrees `[-2, 0]`,
`σ ≅ D(A)` in `D^b`), `V := V_A ∩ V_σ`, `U := ⊥V` (claim 19).
`γ^i := Ext^i_A(D(A), A)` on the right; `γ^2 ≠ 0` always
(claim 11), `γ^{>2} = 0` (`pd D(A)_A = 2`),
`Ext^{>0}(D(A), D(A)) = 0`. `Z_j` = cosyzygies of `A_A`
(`Z_0 = A`, `0 → Z_j → I^j → Z_{j+1} → 0`), `h ∈ Ext^1(Z_1, A)`
the first cosyzygy class. `DA^⊥ := {M ∈ mod-A :
Ext^{>0}(D(A), M) = 0}`.

By Lemma U3, condition (4) of claim 19 needs truncation triangles
for `A` and `A[1]` only.

## 1. Theorem W1: the A[1]-triangle always exists at n = 2

**Theorem W1.** Let `id(_A A) = 2` (no counterexample hypothesis).
Choose a k-basis `g_1, ..., g_r` of
`γ^2 = Hom_{D^b}(D(A), A[2]) = Hom(σ[-1], A[1])` and let
`g: σ^r[-1] → A[1]` have components `g_j`. Complete to a triangle

```text
σ^r[-1] --g--> A[1] --> C --> σ^r .
```

Then `σ^r[-1] ∈ U` and `C ∈ V`, so this is a truncation triangle
for `A[1]`.

Proof.

`σ^r[-1] ∈ U`: for `T ∈ V ⊆ V_σ`,
`Hom(σ[-1], T) = Hom(σ, T[1]) = 0` by definition of `V_σ`.

`C ∈ V_A`: the homology long exact sequence of the triangle at
degree `j ≥ 1` reads
`H^j(σ^r[-1]) → H^j(A[1]) → H^j(C) → H^{j+1}(σ^r[-1])`.
`A[1]` has homology only in degree `-1`; `σ[-1]` has homology
`D(A)` only in degree `+1`. At `j = 1`:
`D(A)^r → 0 → H^1(C) → H^2(σ^r[-1]) = 0`, so `H^1(C) = 0`; at
`j ≥ 2` everything vanishes. So `H^{>0}(C) = 0`.

`C ∈ V_σ`: apply `Hom(D(A), -)` to the triangle; for `i > 0`:

```text
Hom(DA, A[1][i]) --α_i--> Hom(DA, C[i]) --> Hom(DA, σ^r[-1][i+1])
```

The last term is `Hom(DA, σ^r[i]) = Ext^i(DA, DA)^r = 0`, so
`Hom(DA, C[i]) = im(α_i)`. For `i ≥ 2` the source is
`γ^{1+i} = 0` (`pd DA = 2`). For `i = 1` the source is `γ^2`, and
for `ξ ∈ γ^2` we have `ξ[-1] = g ∘ (c_j)` for a scalar column
`(c_j)` (basis choice), so
`α_1(ξ) = [(A[1] → C) ∘ g ∘ (c_j)][1] = 0` because consecutive
maps in a triangle compose to zero. So `Hom(DA, C[i]) = 0` for
all `i > 0`. QED

**Corollary W1.1 (one-triangle form).** GSC-direction at `n = 2`
holds for `A` iff the stalk `A` admits a truncation triangle
`u → A → v → u[1]` with `u ∈ ⊥V`, `v ∈ V`. A counterexample at
`n = 2` is exactly an algebra with `id(_A A) = 2` for which no
such triangle exists. (Claim 19 (4 ⟺ 1) + Lemma U3 + Theorem W1.)

**Scope warning (general n).** The analogous multi-layer
attachment for `A[k]`, `1 ≤ k ≤ n-1`, `n ≥ 3`, is NOT free: after
attaching `σ[-1]`-cells for `γ^{k+1}`, the `σ[-2]`-layer for
`γ^{k+2}` produces a connecting map
`β: End(DA)^{r_2} → Hom(DA, C_1[2])` whose kernel re-enters
`Hom(DA, C_2[1])`; killing it needs the attached classes to
generate a FREE `End(DA) ≅ A`-submodule, not merely be k-linearly
independent. At `n = 2` only one layer is needed, which is why W1
closes. The general-`n` one-triangle reduction is open (frontier).

## 2. The first-step calculus for the A-triangle

**Lemma W0 (stalk detection; general n).** Let `N` be a module
and `T ∈ per(A)` with `H^{>0}(T) = 0`. Then the natural map
`Hom_{D^b}(N, T[1]) → Ext^1_A(N, H^0(T))` (postcompose with
`T → H^0(T)`, the top truncation) is injective, and
`Hom_{D^b}(N, T) = Hom_A(N, H^0(T))`.

Proof. Truncation triangle `τ^{≤-1}T → T → H^0(T) →`. Apply
`Hom(N, -)`: the terms `Hom(N, (τ^{≤-1}T)[1])` and
`Hom(N, τ^{≤-1}T)` vanish because `(τ^{≤-1}T)[1] ∈ D^{≤-2}`,
`τ^{≤-1}T ∈ D^{≤-1}` and `Hom(D^{≥0}, D^{≤-1}) = 0` (standard
t-structure vanishing; for the second statement the cokernel term
`Hom(N, H^0T) → Hom(N, τ^{≤-1}T[1]) = 0` gives surjectivity too).
QED

**Definitions.** `𝒞 := {H^0(T) : T ∈ V} ⊆ mod-A` (the test
class). Fix `a_0 := α(1) ∈ I^0` for the essential embedding
`α: A → I^0 = E(A_A)`; for `M ∈ mod-A` set
`tr_M := {ψ(a_0) : ψ ∈ Hom_A(I^0, M)} ⊆ M` (restriction trace)
and `δ_M: Hom_A(A, M) = M → Ext^1(Z_1, M)` the connecting map of
`0 → A → I^0 → Z_1 → 0`. Then `δ_M = 0 ⟺ tr_M = M ⟺` every
homomorphism `A → M` extends along `α` ⟺ every `A → M` factors
through an injective module (all reformulations elementary; the
last one because any factorization through an injective extends
over `E(A)`).

**Theorem W2 (candidate pair).** Let `id(_A A) = n ≥ 1`. The pair
`u = Z_1[-1]`, `v = I^0` (stalk) is a truncation triangle for `A`
with respect to `(⊥V, V)` iff

  (★)  `δ_M = 0` for every `M ∈ 𝒞`.

Proof. `v`-side: `I^0 ∈ add D(A)` and `Ext^{>0}(DA, DA) = 0`
give `I^0 ∈ V_σ`; a stalk in degree 0 is in `V_A`. The triangle
is (the rotation of) `A → I^0 → Z_1 → A[1]`.

`u`-side: `Z_1[-1] ∈ ⊥V ⟺ Hom(Z_1, T[1]) = 0` for all `T ∈ V`.
Apply `Hom(-, T[1])` to the triangle above: since
`Hom(I^0, T[1]) = 0` (`I^0 ∈ add DA`, `T ∈ V_σ`), the map
`h^*: Hom(A, T) → Hom(Z_1, T[1])`, `φ ↦ φ[1] ∘ h`, is SURJECTIVE.
By Lemma W0, `Hom(A, T) = Hom(A, H^0T)` and
`Hom(Z_1, T[1]) ↪ Ext^1(Z_1, H^0T)`; the composite
`Hom(A, H^0T) → Ext^1(Z_1, H^0T)` is exactly `δ_{H^0T}`
(naturality of truncation). So
`Hom(Z_1, T[1]) ≅ im(δ_{H^0T})`, and it vanishes for all `T ∈ V`
iff (★). QED

**Proposition W2.1 (the test class).**

1. `DA^⊥ ⊆ 𝒞`. Proof: for `M ∈ DA^⊥` take the brutal truncation
   `T = (P_r → ... → P_0)`, `r ≥ n`, of a minimal projective
   resolution of `M`; the truncation triangle
   `Ω^{r+1}M[r] → T → M →` gives, for `i > 0`, exact
   `Ext^{r+i}(DA, Ω^{r+1}M) → Hom(DA, T[i]) → Ext^i(DA, M)
   → Ext^{r+i+1}(DA, Ω^{r+1}M)` with both outer terms zero
   (`r + i > n = pd DA`), so `Hom(DA, T[i]) ≅ Ext^i(DA, M) = 0`
   and `T ∈ V`, `H^0(T) = M`.
2. The same computation shows the brutal truncation detects
   nothing more: for general `M` it gives `T ∈ V ⟺ M ∈ DA^⊥`.
   Membership of `M ∈ 𝒞 \ DA^⊥` requires an attachment `W` (the
   triangle `W → T → M →` with `W ∈ D^{≤-1}`) whose positive
   `DA`-cohomology matches: `Hom(DA, W[i]) ≅` (image data of)
   `Ext^{i-1}(DA, M)` for all `i ≥ 1`, with the connecting maps
   injective on `Ext^i(DA, M)`. `𝒞` has no closed form; `DA^⊥`
   is the certified necessary test class.
3. Injective `M` satisfy `δ_M = 0` trivially. `A ∉ DA^⊥`
   (`γ^n ≠ 0`, claim 11) — the tautological failure `φ = id_A`
   is excluded from the test. At `n = 2`: `Z_1 ∉ DA^⊥`
   (`Ext^1(DA, Z_1) ≅ γ^2 ≠ 0` by dimension shift along the
   injective `I^0`), while `Z_2 ∈ DA^⊥`
   (`Ext^i(DA, Z_2) ≅ γ^{i+2} = 0` for `i ≥ 1`), and `Z_2` is
   noninjective on a counterexample (`id(A_A) = ∞`). So
   **`M = Z_2` is a live noninjective test module**.

## 3. Case instantiation at n = 2

**Proposition W3 (case (1,1)).** Suppose `I^0` is projective
(case (1,1), claim 17: `I^0` is then projective-injective). Write
`I^0 = ⊕_{i=1}^{r} e_i A` (`e_i` primitive), `a_0 = (v_1, ..., v_r)`,
and let `L := Σ_i A v_i = tr_A`-ideal (a left ideal, canonically
`ev_{a_0} Hom(I^0, A)`). Then for every `M`:

- `tr_M = M·L`, so `δ_M = 0 ⟺ M L = M ⟺` (Nakayama)
  `top(M)` is supported in
  `𝒯' := {[e_i] : v_i ∉ e_i rad A} ⊆ 𝒯 := {top(e_i A)}`.
- `𝒯` is contained in the set of tops of projective-injective
  indecomposable right modules, of cardinality `< s` on a
  non-selfinjective algebra. So `L ≠ A`, and (★) is a genuine
  support condition: **every `M ∈ 𝒞` must have its top inside
  the proper simple-set `𝒯'`.**
- The live instance: (★) at `M = Z_2` reads
  `top(Z_2) ⊆ 𝒯'`. Via the dictionary `Z_2 = D(Y_2)`:
  `top(Z_2) = D(soc Y_2)`, so the condition is: every simple in
  `soc(Ω^2 D(A))` (left) is `D`-dual to a `𝒯'`-simple.

In case (0,0) (`I^0` nonprojective) the trace `tr_M` has no
ideal-theoretic form; (★) stays as the extension property along
`A ↪ E(A_A)`.

Interpretation. Failure of (★) does NOT produce a counterexample
— it only defeats the FIRST candidate pair; the averaging
algorithm then requires attaching `σ[≤-1]`-cells to `Z_1[-1]`
(second step, frontier). Success of (★) on a case-(1,1) algebra
would close that case: the A-triangle would exist, forcing
`id(A_A) < ∞`, a contradiction. The one-triangle form (W1.1)
makes this the entire remaining content of case (1,1).

## 4. Bookkeeping

- Theorem W1 consumed: `γ^{>2} = 0`, self-orthogonality of `DA`,
  basis-universality. No counterexample hypothesis; it holds for
  every algebra with `id(_A A) = 2`.
- The one-triangle form subsumes the two-triangle form of
  claim 19 at `n = 2`; at `n = 1` the single `A`-triangle is
  produced by Bongartz completion (Corollary U2), consistent.
- (★) is a statement about the pair (essential embedding
  `A ↪ E(A)`, orthogonal class `𝒞 ⊇ DA^⊥`) — pure module
  theory. The derived layer has been fully unwound for the first
  step.

## 5. Frontier

1. Second step of the algorithm: attach `σ[-1]`-cells to
   `Z_1[-1]` along `Hom(σ[-1], Z_1[-1]) = Hom(DA, Z_1)` to kill
   the `δ`-obstructions; the W1-style computation meets the
   `End(DA) ≅ A`-freeness bookkeeping (same phenomenon as the
   general-`n` scope warning). Decide whether one extra layer
   always suffices at `n = 2`.
2. Case (1,1): decide `top(Z_2) ⊆ 𝒯'` from the S2 splitting
   (`P_0 ≅ E(Y_1) ⊕ E'`, `Q ≅ E^1 ⊕ E'`, `E(Y_1) = P(E^1)`) and
   the Nakayama permutation on the proj-inj part; `soc(Y_2)`
   sits in `0 → Y_2 → P_1 → Y_1 → 0` with `P_1` noninjective.
3. Case (0,0): compute `tr_M` for nonprojective `I^0`; the
   extension property along an essential monomorphism into a
   NONprojective injective is a different (torsionless-type)
   condition — connect to the claim-16 anatomy (`X` reflexive,
   witness simples).
4. General `n`: settle the `A[k]`-attachment (`k ≥ 1`) freeness
   obstruction; a positive answer gives the one-triangle form at
   every `n`.

Dependencies: claims 11, 17, 19 (Lemma U3, Theorem U); Theorem
W1, Lemma W0, Theorem W2, Propositions W2.1, W3 proved inline.
