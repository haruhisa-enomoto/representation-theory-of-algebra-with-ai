# Stratum P-14: the three-step preenvelope — case (1,1) is empty

Date: 2026-07-24T19:47:46+09:00
Agent: claude

Setting: `id(_A A) = 2`, right modules, `DA := D(A)_A`,
`γ^i = Ext^i(DA, A)`, `T_0 := P(DA)` the projective cover,
`W := Ω DA = ker(T_0 ↠ DA)`, `ω ∈ Ext^1(DA, W)` the class of
`0 → W → T_0 → DA → 0`. `DA^⊥ = {M : Ext^{1,2}(DA, M) = 0}`.
Recall `Ext^{>0}(DA, DA) = 0` and `Ext^{>2}(DA, -) = 0`
(`pd DA = 2`). Target: realize criterion (‡) of claim 21.

## 1. Brick calculus

**Lemma Y0.** For every module `M`:

1. `(-) ∘ ω : Ext^1(W, M) → Ext^2(DA, M)` is an isomorphism
   (first-variable LES of `0 → W → T_0 → DA → 0`; the middle
   terms `Ext^{1,2}(T_0, M)` vanish, `T_0` projective).
2. `Ext^2(DA, W) ≅ Ext^2(DA, T_0)` (second-variable LES of the
   same sequence; the flanking terms `Ext^1(DA, DA)` and
   `Ext^2(DA, DA)` vanish by self-orthogonality).

## 2. The three-step iteration

**Theorem Y.** Let `id(_A A) = 2` and suppose

  (Y)  `Ext^2(DA, T_0) = 0`.

Then criterion (‡) holds: there is an exact sequence
`0 → A → E → G → 0` with `Ext^{1,2}(DA, E) = 0` and `G` finitely
filtered by `{DA, W}`. Consequently (claim 21, Theorem X3)
`id(A_A) < ∞`, hence `id(A_A) = 2` (Zaks: two finite injective
dimensions are equal).

Proof. Three universal extensions.

Step 1 (kill `Ext^1`). Let `ξ_1, ..., ξ_{r_1}` be a k-basis of
`γ^1 = Ext^1(DA, A)` and `e_1 ∈ Ext^1(DA^{r_1}, A)` the class
with these components: `0 → A → E_1 → DA^{r_1} → 0`. In the
`Hom(DA, -)` LES the connecting map is Yoneda composition with
`e_1`; on scalar-diagonal maps it hits every `ξ_i`, so it is
onto `γ^1`, and `Ext^1(DA, DA^{r_1}) = 0` gives
`Ext^1(DA, E_1) = 0`. At level 2, `Ext^2(DA, DA^{r_1}) = 0`
gives: `Ext^2(DA, E_1)` is a quotient of `γ^2`.

Step 2 (kill `Ext^2`, no feedback). Let `ζ_1, ..., ζ_m` be a
k-basis of `Ext^2(DA, E_1)` and, via Lemma Y0(1),
`η_j := (ζ_j-preimage) ∈ Ext^1(W, E_1)`, i.e. `η_j ∘ ω = ζ_j`.
Let `e_2 ∈ Ext^1(W^m, E_1)` have components `η_j`:
`0 → E_1 → E_2 → W^m → 0`. The connecting map
`Ext^1(DA, W^m) → Ext^2(DA, E_1)` is `(α_j) ↦ Σ η_j ∘ α_j`; on
the tuples `(c_j ω)` it gives `Σ c_j ζ_j`, so it is surjective.
Since `Ext^3(DA, -) = 0`, the LES continues
`0 → Ext^2(DA, E_2) → Ext^2(DA, W^m) → 0`, and by Lemma Y0(2)
and (Y): `Ext^2(DA, E_2) ≅ Ext^2(DA, T_0)^m = 0`. At level 1:
`0 = Ext^1(DA, E_1) → Ext^1(DA, E_2) → Ext^1(DA, W^m)`, so
`Ext^1(DA, E_2)` may be nonzero (revived junk), call it `K`.

Step 3 (kill the revived `Ext^1`). Universal extension on a
k-basis of `K` with `DA`-bricks: `0 → E_2 → E_3 → DA^{r_3} → 0`.
As in Step 1, `Ext^1(DA, E_3) = 0`; and
`Ext^2(DA, E_2) = 0 → Ext^2(DA, E_3) → Ext^2(DA, DA^{r_3}) = 0`
gives `Ext^2(DA, E_3) = 0`.

Set `E := E_3`, `G := E/A`. Then `E ∈ DA^⊥` and `G` is filtered
with subquotients `DA^{r_1}, W^m, DA^{r_3}`. QED

## 3. Dominant dimension one is enough

**Corollary Y1.** If `id(_A A) = 2` and `domdim(A) ≥ 1`, then
`A` is Gorenstein with `id = 2` on both sides.

Proof. `domdim` is left-right symmetric (Mueller), so the
injective envelope `J^0 = E(_A A)` is projective. The minimal
injective coresolution of `_A A` is the `D`-dual of the minimal
projective resolution of `DA_A` (P-6 dictionary mirrored), so
`T_0 = D(J^0)` is projective-INJECTIVE. Injectivity of `T_0`
gives `Ext^2(DA, T_0) = 0` — condition (Y). Apply Theorem Y. QED

**Corollary Y2 (case (1,1) is empty).** Every GSC counterexample
with `id(_A A) = 2` has `domdim(A) = 0` and
`Ext^2(DA, T_0) ≠ 0`. In the claim-17 case list at `n = 2` only
case (0,0) survives; claim 18(c) (the `m = 3` flavor needs
`domdim = 0`) is subsumed.

Proof. Case (1,1) has `domdim = 1`, contradicting Y1; the
`Ext^2`-condition is the contrapositive of Theorem Y. QED

## 4. Consistency checks

- The P-10 structure theory of case (1,1) (full staircase,
  cogenerator splitting) is not contradicted — the case is
  empty; those results were conditional anatomy.
- At `n = 1` the analogous statement is claim 21(d): one step,
  no `W`-bricks needed, no hypothesis — GSC at `id ≤ 1`.
- The hypothesis (Y) is strictly weaker than `domdim ≥ 1`:
  it asks only that the projectives supporting `γ^2` avoid
  `add T_0`. Case (0,0) algebras with (Y) are also excluded;
  a counterexample must have a `γ^2`-supporting indecomposable
  projective INSIDE the cover of the cogenerator.

## 5. Frontier

1. Case (0,0) with `Ext^2(DA, T_0) ≠ 0` is now the entire
   remaining kernel at `n = 2`. The iteration diverges there
   because Step 2 reproduces `Ext^2(DA, T_0)^m`; a refinement
   must either (a) choose `ζ_j` as `End(DA)`-module generators
   and control the divergence, or (b) use a different brick:
   any exact `0 → W' → U → DA → 0` with `U ∈ DA^⊥`,
   `Ext^{1,2}(U, -)`-vanishing on the iterates, and
   `Ext^2(DA, U) = 0` would rerun the proof — candidate `U`:
   proj-inj modules plus `DA`-copies (a `DA^⊥`-cover of `DA`).
2. General `n`: bricks `B_j = Ω^j DA`; under
   `domdim(A) ≥ n - 1` all `T_0, ..., T_{n-2}` are injective,
   `Ext^i(DA, B_j) = 0` for `i > j`, and a top-down sweep
   (`B_{n-1}` kills level `n`, ..., `B_0` kills level 1, junk
   always falls strictly below, killed levels never revive)
   produces (‡)-general. The missing piece is the
   `A[k]`-triangle family (`1 ≤ k ≤ n-1`, the P-12 scope
   warning); the same sweep shape applies to the shifted
   `γ`-window `X1`-conditions — candidate next stratum.
   Conjectured statement: `id(_A A) = n` and `domdim ≥ n - 1`
   imply Gorenstein.
3. Sibling sieve upgrade: discard any candidate at `n = 2` with
   `domdim ≥ 1` OR `Ext^2(DA, T_0) = 0` — two cheap finite
   checks.

Dependencies: claims 17, 19, 20, 21; Mueller domdim symmetry and
Zaks equality (classical); Lemma Y0, Theorem Y, Corollaries Y1,
Y2 proved inline.
