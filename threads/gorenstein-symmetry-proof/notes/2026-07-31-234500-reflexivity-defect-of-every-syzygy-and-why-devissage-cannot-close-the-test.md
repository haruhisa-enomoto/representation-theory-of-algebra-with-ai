# Stratum P-55: the reflexivity defect of every syzygy, and why dévissage cannot close the test

Date: 2026-07-31T23:45:00+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

Work on the remaining gap of claim 61(c) — is
`Z_e = ker(P_e^* → P_{e+1}^*)` semi-Gorenstein-projective over `A^op`?
The natural attack is dévissage along the dualized resolution. It
produces a clean general lemma, an exact criterion for the first open
layer, and a proof that the attack in its term-wise form can never
work.

Notation: `M` a finitely generated left module with minimal projective
resolution `P_•`, `X_j = Ext^j_A(M,A)` (right modules),
`Z_j = ker(P_j^* → P_{j+1}^*)`, `B_j = im(P_{j-1}^* → P_j^*)`, so
`Z_j/B_j = X_j`.

## 1. Two identifications

`Z_j = (Ω^j M)^*` for every `j ≥ 0`: dualizing
`0 → Ω^{j+1}M → P_j → Ω^j M → 0` gives
`0 → (Ω^j M)^* → P_j^* → (Ω^{j+1}M)^*` and `(Ω^{j+1}M)^* ↪ P_{j+1}^*`.

**Lemma P55-1 (reflexivity defect of a syzygy).** For every finitely
generated left module `M` and every `j ≥ 2`,

```text
coker( φ_{Ω^j M} )  ≅  Hom_{A^op}( Ext^j_A(M, A), A ) .
```

Proof. Put `G = Ω^j M`, `U = Ω^{j-1}M`, `P = P_{j-1}`, so
`0 → G → P → U → 0` and `X := Ext^1(U,A) ≅ Ext^j(M,A) = X_j`.
Dualizing, `0 → U^* → P^* → G^* → X → 0`; with `C := im(P^* → G^*)`
this splits into `0 → U^* → P^* → C → 0` and `0 → C → G^* → X → 0`.
Dualizing the first, `C^*` is the preimage in `P` of `ker φ_U`, and
`U = Ω^{j-1}M` is a syzygy (`j - 1 ≥ 1`), hence torsionless, so
`ker φ_U = 0` and `C^* = ker(P ↠ U) = G`. Dualizing the second,
`0 → X^* → G^{**} →^{π} C^* = G`, and naturality of `φ` on `G ↪ P`
gives `π φ_G = id_G`. So `π` splits, `G^{**} ≅ G ⊕ X^*`, and
`coker φ_G ≅ X^*`. ∎

This generalizes claim 60(d) in two directions at once: `M` need not
be simple, and `j` need not be the top index `e(M)`. Every syzygy's
failure of reflexivity is the dual of the corresponding `Ext`.

**Lemma P55-2.** For `j ≥ 3`,
`Ext^1_{A^op}(B_j, A) ≅ coker φ_{Ω^{j-1}M} ≅ X_{j-1}^*`.

Proof. Dualizing `0 → Z_{j-1} → P_{j-1}^* → B_j → 0` gives
`0 → B_j^* → P_{j-1} → Z_{j-1}^* → Ext^1(B_j,A) → 0`. Under
`Z_{j-1} = (Ω^{j-1}M)^*` the inclusion `Z_{j-1} ↪ P_{j-1}^*` is the
dual of `P_{j-1} ↠ Ω^{j-1}M`, so the map `P_{j-1} → Z_{j-1}^*` is
`φ_{Ω^{j-1}M}` composed with that surjection; its cokernel is
`coker φ_{Ω^{j-1}M}`. Apply Lemma P55-1. ∎

## 2. The dévissage and the first open layer

From `0 → B_q → Z_q → X_q → 0` and `0 → Z_{q-1} → P_{q-1}^* → B_q → 0`
(so `Ext^j(B_q,A) ≅ Ext^{j-1}(Z_{q-1},A)` for `j ≥ 2`):

```text
Ext^j(X_q,A) → Ext^j(Z_q,A) → Ext^{j-1}(Z_{q-1},A) → Ext^{j+1}(X_q,A)
                                                        (j ≥ 2)
```

and, at the bottom degree, with `e = e(M) ≥ 3`,

```text
Hom(B_e,A) →^δ Ext^1(X_e,A) →^α Ext^1(Z_e,A) →^β X_{e-1}^*
                                              →^γ Ext^2(X_e,A) .
```

**Proposition P55-3 (layer 3, exactly).** With `G = Ω^e M`,
`Ext^1_{A^op}(Z_e,A) = 0` — equivalently `℧²G` is torsionless,
equivalently `G` is 4-torsionfree given reflexivity — iff

```text
δ : Hom(B_e, A) → Ext^1(X_e, A)   is surjective,  and
γ : X_{e-1}^*  → Ext^2(X_e, A)    is injective.
```

Proof. Exactness: `Ext^1(Z_e,A) = 0` iff `im α = 0` and `im β = 0`;
`im α = 0` iff `δ` is onto, and `im β = ker γ`. ∎

Both conditions are about the connecting maps, not about vanishing of
the terms.

## 3. Why term-wise dévissage cannot close the test

Iterating the display of §2 downward expresses `Ext^j(Z_e,A)` through
the groups `Ext^{j-i}(X_{e-i},A)`, `i = 0, 1, …`, ending in a
`X_{e-j}^*` term. Demanding that every term vanish, for every `j ≥ 1`,
forces

```text
Ext^m_{A^op}( X_q, A ) = 0   for all m ≥ 0 and all q ≤ e ,
```

in particular for `q = e`, where `X_e ≠ 0` by definition of `e`.

**Lemma P55-4 (free, no GSC assumed).** If `id(_AA) < ∞` then no
nonzero finitely generated right module `W` has `Ext^m(W,A) = 0` for
all `m ≥ 0`. Equivalently, the Strong Nakayama Conjecture holds for
right modules over any algebra with finite left self-injective
dimension, and the Generalized Nakayama Conjecture holds for simple
right modules.

Proof. Such a `W` is semi-Gorenstein-projective. By claim 48(a),
`id(_AA) < ∞` makes `A` right weakly Gorenstein, so `W` is
Gorenstein-projective, hence torsionless, hence `Hom(W,A) ≠ 0` for
`W ≠ 0`. Contradiction. ∎

(This is the general-`n`, right-hand mirror of the clause recorded at
`n = 2` in claim 30(d); the left-hand statement is *not* free — by
claim 60(a) it is implied by GSC.)

**Corollary P55-5 (route pruned).** The term-wise dévissage of
`Ext^{≥1}(Z_e, A)` along the dualized resolution can never prove
claim 61(c): its sufficient conditions are unsatisfiable at
`id(_AA) < ∞`, since they require the nonzero right module
`X_e = Ext^{e}(M,A)` to be totally `A`-orthogonal, which Lemma P55-4
forbids. Any proof of the finite test must use the connecting maps —
concretely, the two conditions of Proposition P55-3 and their
higher-degree analogues.

This is a negative result about method, and it is worth having: it
removes the most obvious remaining attack on claim 61(c) and says the
content sits in the spectral sequence
`E_2^{p,q} = Ext^p(Ext^q(M,A), A) ⟹ M` degenerating, not in term-wise
vanishing.

## 4. A circularity trap (recorded so it is not re-derived)

Lemma P55-1 invites the following argument. Let `G` be torsionless and
semi-Gorenstein-projective. Each approximation sequence
`0 → ℧^m G → R_m^* → ℧^{m+1}G → 0` has projective middle term, so
splicing `i` of them exhibits `℧^j G` as an `i`-th syzygy of
`℧^{j+i}G`, up to projective summands (generalized Schanuel). The
`℧`-orbit of a semi-Gorenstein-projective module stays
semi-Gorenstein-projective — dualizing the approximation sequence gives
`Ext^1(℧^{m+1}G, A) = coker(R_m ↠ (℧^m G)^*) = 0` and
`Ext^i(℧^{m+1}G,A) ≅ Ext^{i-1}(℧^m G,A)` — so
`Ext^i(℧^{j+i}G, A) = 0`, and Lemma P55-1 gives

```text
coker φ_{℧^j G} ≅ Hom( Ext^i(℧^{j+i}G, A), A ) = 0 ,
```

i.e. every `℧^j G` is reflexive, i.e. `G` is `∞`-torsionfree, i.e.
every semi-Gorenstein-projective torsionless module is
Gorenstein-projective — over **every** algebra. That conclusion is
false: Ringel--Zhang's `Λ(q)` refutes it (claim 49(c)).

The error is the splice. `0 → ℧^m G → R_m^* → ℧^{m+1}G → 0` is exact
only when `K(℧^m G) = 0`, so the `i`-fold splice needs
`℧^{j+1}G, …, ℧^{j+i-1}G` to be torsionless. By claim 61(a),
`℧^{j+1}G` torsionless is *equivalent* to `℧^j G` reflexive, which is
the conclusion. The argument is a tautology, not a proof. It is
recorded because it is a natural and convincing-looking trap; `Λ(q)`
is the standing reality check for any argument of this shape.

## Canonical implications

- Claim 64 (new): Lemmas P55-1, P55-2, P55-4, Proposition P55-3,
  Corollary P55-5.
- Claim 60(d): generalized — `M` arbitrary, `j` arbitrary `≥ 2`.
- Claim 30(d): the right-hand SNC clause holds at every `n`, free.
- Claim 61(c): the dévissage route is closed; the live content is the
  connecting maps.

## Frontier

1. Prove `δ` onto in Proposition P55-3. `Hom(B_e,A) = B_e^*` and
   `B_e ≅ P_{e-1}^*/Z_{e-1}`; surjectivity onto `Ext^1(X_e,A)` is a
   lifting statement for the extension `0 → B_e → Z_e → X_e → 0`.
2. The `Ext`-concentrated case (`X_q = 0` for `q < e`) is a clean test
   case: there `Z_q = Ω Z_{q+1}` for `q < e`, `Z_1` is projective,
   `pd B_e ≤ e - 1`, and `Ext^j(Z_e,A)` is a quotient of
   `Ext^j(X_e,A)` for `j ≥ e`. Settling this case would either close a
   real sub-stratum or produce a counterexample shape.
3. Claim 61(c) restated with Lemma P55-1: for each simple `S`, `Ω^j S`
   is reflexive for every `j ≥ 2` iff `grade Ext^j(S,A) ≥ 1` for every
   `j ≥ 2` — so the reflexivity layer of the whole tower is one grade
   condition per degree, not per simple.
