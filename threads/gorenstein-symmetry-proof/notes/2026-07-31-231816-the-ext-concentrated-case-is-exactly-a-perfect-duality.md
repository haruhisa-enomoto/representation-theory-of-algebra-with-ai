# Stratum P-56: the `Ext`-concentrated case is exactly a perfect duality

Date: 2026-07-31T23:18:16+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

(Timestamp from the operating system clock; earlier notes in this
thread carry hand-set stamps slightly ahead of it. Reading order is
P-51 → P-52 → P-53 → P-54 → P-55 → P-56.)

Frontier item 2 of P-55, settled: in the `Ext`-concentrated case the
whole finite test collapses to one duality statement about a single
right module, and the connecting map of P55-3 is computed exactly.

Setting throughout. `A` an artin algebra, `S` a simple left module,
`P_•` its minimal projective resolution, `X_j = Ext^j_A(S,A)`,
`Z_j = ker(P_j^* → P_{j+1}^*) = (Ω^j S)^*`,
`B_j = im(P_{j-1}^* → P_j^*)`, `e = e(S) = sup{j : X_j ≠ 0}`,
`G = Ω^e S`, `X = X_e ≠ 0`.

**Concentration hypothesis (C).** `X_j = 0` for all `j ≠ e`; i.e. the
`Ext`-tower of `S` against `A` sits in the single degree `e`.

Under (C) the dualized complex `0 → P_0^* → P_1^* → ⋯` is exact
except at position `e`, where its cohomology is `X`.

## 1. `B_e` has finite projective dimension, and its `Ext`s are known

Assume (C) and `e ≥ 2`. Exactness below `e` gives the finite exact
sequence of right modules

```text
0 → P_0^* → P_1^* → ⋯ → P_{e-1}^* → B_e → 0 ,
```

a projective resolution of `B_e` of length `e - 1`. Applying
`Hom_{A^op}(-,A)` returns the terms `P_{e-1}, P_{e-2}, …, P_0` in
cohomological degrees `0, …, e-1`, with the *original* differentials of
`P_•`. Its cohomology is read off from exactness of `P_• → S`:

```text
Ext^0(B_e,A) = ker(P_{e-1} → P_{e-2}) = Ω^e S = G ,
Ext^i(B_e,A) = 0                            (1 ≤ i ≤ e-2) ,
Ext^{e-1}(B_e,A) = P_0/im(P_1→P_0) = S .
```

**Lemma P56-1.** Under (C) with `e ≥ 2`,
`Ext^*_{A^op}(B_e, A) = (G, 0, …, 0, S)`, with `S` in degree `e - 1`
and zero in all degrees `≥ e`. For `e = 1`, `B_1 ≅ P_0^*` is
projective and `Ext^*(B_1,A) = (P_0, 0, 0, …)`.

(The `e = 1` case uses `Z_0 = Hom_A(S,A) = X_0 = 0`, part of (C).)

## 2. The connecting map `δ` of P55-3 is zero

Assume also the layer-1 condition of the test, i.e. `G` reflexive,
which by Theorem P51-4 is exactly `X^* = Hom_{A^op}(X,A) = 0`.
Dualize `0 → B_e → Z_e → X → 0`:

```text
0 → X^* → Z_e^* → B_e^* →^{δ} Ext^1(X,A) → Ext^1(Z_e,A)
                                → Ext^1(B_e,A) → ⋯
```

For `e ≥ 2` both ends of `Z_e^* → B_e^*` are `G` (Lemma P56-1 and
`Z_e^* = G^{**} = G`), and an injective endomorphism of a
finite-length module is bijective, so `δ = 0`.

**Corollary P56-2.** Under (C), the map `δ` of Proposition P55-3 is
zero. Hence frontier item 1 of P-55 — "prove `δ` onto" — is *false* in
this case unless `Ext^1_{A^op}(X,A) = 0`: the layer-3 condition
`Ext^1(Z_e,A) = 0` forces `Ext^1(X,A) = 0`, and for `e ≥ 3` the two
groups are isomorphic.

`e = 1` needs a separate argument, because Theorem P51-4 assumes
`e ≥ 2` (its proof needs `Ω^{e-1}S` torsionless, and `Ω^0 S = S` is
not: (C) says `Hom(S,A) = 0`). Do it by hand. Here `Z_0 = 0`, so
`B_1 ≅ P_0^*` is projective, and dualizing
`0 → B_1 → Z_1 → X → 0` gives

```text
0 → X^* → G^{**} →^{ψ} P_0 → Ext^1(X,A) → Ext^1(Z_1,A) → 0 ,
```

with `ψ φ_G` the inclusion `G ↪ P_0`. Hence `φ_G` is injective,
`ker ψ = X^*`, and `coker φ_G = 0` forces both `X^* = 0` and
`im ψ = G`, i.e. `∂ : S = P_0/G → Ext^1(X,A)` injective. Conversely
those two give `G` reflexive. So at `e = 1` the layer-1 condition is
"`X^* = 0` and `∂` injective", and `Ext^1(Z_1,A) = coker ∂`,
`Ext^j(Z_1,A) ≅ Ext^j(X,A)` for `j ≥ 2` — the same conclusion as
Theorem P56-3 below.

## 3. The test, in the concentrated case

**Theorem P56-3.** Assume (C) and `e ≥ 1`. Then `Ω^e S` is
Gorenstein-projective — i.e. `S` passes the finite test of Theorem
P52-3 — if and only if

```text
(i)   Ext^j_{A^op}( X, A ) = 0    for every j ≠ e ,
(ii)  the connecting map  ∂ : S → Ext^e_{A^op}( X, A )  is an
      isomorphism ,
```

where `∂` is the degree-`(e-1)` connecting map of
`0 → B_e → Z_e → X → 0` for `e ≥ 2`, and for `e = 1` the map induced
by `coker(G ↪ P_0) = S` in the four-term sequence of §2.

Proof. `Ω^e S` is semi-Gorenstein-projective by definition of `e`, and
by Theorems P51-4 and P52-2 it is Gorenstein-projective iff
`X^* = 0` and `Ext^{≥1}_{A^op}(Z_e, A) = 0`. Feed Lemma P56-1 into the
long exact sequence of `0 → B_e → Z_e → X → 0`.

`j = 0`: `X^* = 0` is `Ext^0` of (i).

`1 ≤ j ≤ e-2`: `Ext^{j-1}(B_e,A) = Ext^j(B_e,A) = 0` (for `j = 1` use
`δ = 0` from §2), so `Ext^j(X,A) ≅ Ext^j(Z_e,A)`.

`j = e-1, e`: the sequence is

```text
0 → Ext^{e-1}(X,A) → Ext^{e-1}(Z_e,A) → S →^{∂} Ext^e(X,A)
  → Ext^e(Z_e,A) → 0 ,
```

so `Ext^{e-1}(Z_e,A) = ker ∂` and `Ext^e(Z_e,A) = coker ∂` once
`Ext^{e-1}(X,A) = 0`; both vanish iff `∂` is bijective.

`j ≥ e+1`: `Ext^{j-1}(B_e,A) = Ext^j(B_e,A) = 0`, so
`Ext^j(X,A) ≅ Ext^j(Z_e,A)`.

Collecting, `Ext^{≥1}(Z_e,A) = 0` iff (i) and (ii). The `e = 1` case is
the same computation with `Ext^{≥1}(B_1,A) = 0` and the cokernel `S`
of `G ↪ P_0` in place of `Ext^{e-1}(B_e,A)`. ∎

So under (C) the test is a **perfect duality**: `X = Ext^e(S,A)` must
have grade exactly `e`, no higher `Ext` against `A`, and
`Ext^e_{A^op}(Ext^e_A(S,A), A) ≅ S`.

**Commutative model (consistency).** Over a Gorenstein local
commutative ring `R` of Krull dimension `d`, the residue field `k`
satisfies `Ext^j(k,R) = 0` for `j ≠ d` and `Ext^d(k,R) ≅ k` — exactly
(C) with `e = d` and exactly conditions (i), (ii). The case `pd_R k =
∞` (i.e. `R` singular) occurs, so Theorem P56-3's hypothesis is not
vacuous and its conclusion is not automatic from finite projective
dimension. Under (C) with `pd S < ∞` one has `pd S = e`, `Ω^e S`
projective, and the test is trivial; the substance is `pd S = ∞`.

**Corollary P56-6 (unconditional, `n = 1`).** Let `A` be a
finite-dimensional algebra with `id(_AA) = 1` and let `S` be a simple
left module with `Hom_A(S,A) = 0`. Then `Ext^1_A(S,A) ≠ 0` and, with
`X = Ext^1_A(S,A)`,

```text
Hom_{A^op}(X, A) = 0 ,   Ext^1_{A^op}(X, A) ≅ S ,
Ext^j_{A^op}(X, A) = 0   (j ≥ 2) .
```

Proof. Claim 1 of this thread (Bongartz universal extension plus
Miyashita) proves GSC at `id ≤ 1`, so `id(A_A) = 1` and `A` is
Iwanaga-Gorenstein, hence left weakly Gorenstein. `ΩS` is
semi-Gorenstein-projective (`Ext^{≥1}(ΩS,A) = Ext^{≥2}(S,A) = 0`),
hence Gorenstein-projective. If `Ext^1(S,A)` were also `0` then `S`
itself would be semi-Gorenstein-projective, hence
Gorenstein-projective, hence torsionless, contradicting
`Hom(S,A) = 0`; so `e(S) = 1` and (C) holds. Now apply Theorem P56-3
with `e = 1`. (The vanishing for `j ≥ 2` also follows directly from
`id(A_A) = 1`.) ∎

This is a genuine unconditional duality statement — no hypothesis
beyond `id(_AA) = 1` — and it is what the GF(2) run of §4's frontier
item verifies in its one infinite-`pd` instance.

## 4. Refutation certificate (finite, computable)

**Corollary P56-4.** Let `id(_AA) = n < ∞` and let `S` be a simple
left module satisfying (C) with `e = e(S) ≥ 1`. If either

```text
Ext^j_{A^op}( Ext^e_A(S,A), A ) ≠ 0   for some j ≤ n with j ≠ e ,
or   Ext^e_{A^op}( Ext^e_A(S,A), A ) ≇ S ,
```

then `A` is not Gorenstein, hence `id(A_A) = ∞` and `A` is a
counterexample to the Gorenstein Symmetry Conjecture.

Proof. If `A` were Gorenstein then `id(A_A) = n` (Zaks), so every
right module has `Ext^{>n}(-,A) = 0`, and `Ω^e S` would be
Gorenstein-projective (Gorenstein algebras are left weakly
Gorenstein), so Theorem P56-3(i)-(ii) would hold. ∎

Only degrees `j ≤ n` need checking, so this is a finite computation:
`e(S)` and `X = Ext^e(S,A)` from the first `n+2` terms of the minimal
resolution of `S`, then `n+1` `Ext`-groups of `X` over `A^op`. It is
much cheaper than the general test of Theorem P52-3 and is the
cheapest GSC refutation certificate recorded in this thread. Like
every refutation criterion it can only fire on a genuine
counterexample; its value is cost, and it is the natural certificate
to hand the sibling thread together with Corollary P52-4.

## 5. Why this is not a proof: the biduality spectral sequence does
not converge

Conditions (i)-(ii) are precisely what the spectral sequence

```text
E_2^{p,q} = Ext^p_{A^op}( Ext^q_A(M,A), A )  ⟹  M
```

would give under (C): only the row `q = e` is nonzero, so all
differentials vanish and `E_2 = E_∞`; convergence would then force
`E_∞^{p,e} = 0` for `p ≠ e` and `E_∞^{e,e} = S`.

**That spectral sequence does not converge for finitely generated
modules over an artin algebra.** If it did, take `M`
semi-Gorenstein-projective: only the row `q = 0` survives, the same
degeneration applies, and the edge map is `φ_M`, so every
semi-Gorenstein-projective module would be reflexive. Ringel--Zhang's
`Λ(q)` has semi-Gorenstein-projective modules that are not even
torsionless (claim 49(c)). So convergence fails, and Theorem P56-3
records what convergence *would* give, not a proof of it.

This is the second trap of this shape in two strata (see §4 of P-55).
Both say the same thing: every route that would close the test also
proves "semi-Gorenstein-projective ⟹ Gorenstein-projective" over an
arbitrary algebra, which is false. A proof of GSC must use
`id(_AA) < ∞` in an essential way, not just formal homological
algebra around the dualized resolution.

## 6. What survives without (C)

Two of the ingredients of §1-§3 are general.

**Lemma P56-5 (general, no concentration).** Let `D'` be the truncated
dualized complex `0 → P_0^* → ⋯ → P_{e-1}^*` in degrees `0, …, e-1`.
Then `Hom_{A^op}(D', A)` is `0 → P_{e-1} → ⋯ → P_0 → 0` with the
original differentials of `P_•`, so its cohomology is

```text
H^0 = Ω^e S ,   H^i = 0  (1 ≤ i ≤ e-2) ,   H^{e-1} = S .
```

Only exactness of `P_• → S` is used. Hypothesis (C) enters in §1 solely
to make `D'` a projective resolution of `B_e`, which turns this
cohomology into `Ext^*_{A^op}(B_e, A)`.

**The bottom of the recursion.** The recursion of P-55 §2 has depth `e`
and inputs `X_0, …, X_e`. At each level the 4-term sequence contributes
`Ext^1(B_q, A) = coker φ_{Ω^{q-1}S}`, which Lemma P55-1 identifies with
`X_{q-1}^*` for `q ≥ 3`. The two bottom levels are exceptional:
`Ext^1(B_1,A) = coker φ_S` and `Ext^1(B_2,A) = coker φ_{ΩS}`. When
`X_0 = Hom(S,A) = 0` and `X_1 = 0` — both forced by (C) when `e ≥ 2` —
one gets `Z_1 = B_1 = P_0^*`, hence `φ_{ΩS}` is the inclusion
`ΩS ↪ P_0` and

```text
coker φ_{ΩS} ≅ S .
```

That is where the `S` of Lemma P56-1 comes from, and it is the only
place the simple itself enters the tower. (Note `ΩS` is then *not*
reflexive; only `Ω^e S` is asked to be.)

**Shape of the general test (not a theorem — a structural reading).**
Ext-vanishing for `Z_e` is the vanishing of a finite tower assembled by
the recursion from the groups `Ext^p_{A^op}(X_q, A)`, `0 ≤ q ≤ e`,
together with the exceptional bottom terms, one of which carries a
copy of `S`. The test therefore *cannot* hold by term-wise vanishing —
that would leave the copy of `S` alive — and holds exactly when a
connecting map kills it. This is Corollary P55-5 seen from the other
side, and under (C) it is Theorem P56-3(ii) verbatim: `∂` maps that
copy of `S` isomorphically onto `Ext^e_{A^op}(X_e,A)`.

## 7. `δ = 0` without (C)

The argument of §2 used concentration only to know `B_e^* = G`. That
identity is general.

**Lemma P56-7.** For every finitely generated left module `M` and every
`e ≥ 2`, with `Z_j = (Ω^j M)^*` and `B_e = im(P_{e-1}^* → P_e^*)`,

```text
B_e^* = Ω^e M ,        Ext^1_{A^op}(B_e, A) = coker φ_{Ω^{e-1}M} .
```

Proof. Dualize `0 → Z_{e-1} → P_{e-1}^* → B_e → 0`:
`0 → B_e^* → P_{e-1} → Z_{e-1}^* → Ext^1(B_e,A) → 0`. The inclusion
`Z_{e-1} ↪ P_{e-1}^*` is the dual of `π : P_{e-1} ↠ Ω^{e-1}M`, so the
middle map is `φ_{Ω^{e-1}M} ∘ π`. Its kernel is `π^{-1}(ker φ)`, and
`ker φ_{Ω^{e-1}M} = 0` because `Ω^{e-1}M` is a syzygy (`e-1 ≥ 1`);
hence `B_e^* = ker π = Ω^e M`, and the cokernel is
`coker φ_{Ω^{e-1}M}`. ∎

**Proposition P56-8 (`δ = 0` in general).** Let `S` be simple with
`e = e(S) ≥ 2` and suppose `G = Ω^e S` is reflexive (layer 1,
equivalently `X_e^* = 0` by Theorem P51-4). Then the map
`δ : Hom(B_e,A) → Ext^1_{A^op}(X_e,A)` of Proposition P55-3 is zero.

Proof. In `0 → X_e^* → Z_e^* → B_e^* →^{δ} Ext^1(X_e,A) → ⋯` we have
`X_e^* = 0`, `Z_e^* = G^{**} ≅ G` and `B_e^* = G` (Lemma P56-7), so
`Z_e^* → B_e^*` is an injective map between modules of equal finite
length, hence onto; `δ = 0`. ∎

**Corollary P56-9.** For `e = e(S) ≥ 2`, Proposition P55-3 simplifies:
given layer 1,

```text
Ext^1_{A^op}(Z_e, A) = 0  ⟺  Ext^1_{A^op}(X_e, A) = 0  and
                              γ : X_{e-1}^* → Ext^2(X_e,A) injective .
```

In particular, if `A` is Gorenstein then every simple with
`e = e(S) ≥ 2` has

```text
grade_{A^op} Ext^{e}_A(S, A) ≥ 2 ,
```

and `Ext^2_{A^op}(X_e,A)` is a quotient of `X_{e-1}^*`.

This answers frontier item 1 of P-55 negatively and in general: `δ` is
never onto unless its target vanishes, so the layer-3 condition is a
vanishing statement about `X_e` plus injectivity of `γ`, exactly as
under (C) — concentration was never needed for that step.

## 8. One-condition form of the test

`Ω^2 Tr M ≅ M^*` up to projective summands, for every `M` without
projective summands: `Tr M` has presentation `P_0^* → P_1^* → Tr M → 0`,
so `Ω Tr M = im(P_0^* → P_1^*)` and `Ω^2 Tr M = ker(P_0^* → P_1^*) = M^*`.
With `Z_e = (Ω^e S)^*` this gives
`Ext^{j+2}_{A^op}(Tr Ω^e S, A) ≅ Ext^j_{A^op}(Z_e, A)`, and
`Ext^2(Tr Ω^e S, A) = coker φ_{Ω^e S}` is layer 1, while
`Ext^1(Tr Ω^e S, A) = ker φ_{Ω^e S} = 0` is free. So the whole finite
test of Theorem P52-3 at `S` — layer 1 and every higher layer — is the
single condition

```text
Tr( Ω^{e(S)} S )  is semi-Gorenstein-projective over A^op .
```

This is the transpose packaging of claim 61(c); the obstruction towers
`Tr(Ω^j X)` of claims 48(d), 52 and 54 are the same objects.

## Canonical implications

- Claim 65 (new): Lemma P56-1, Corollary P56-2, Theorem P56-3,
  Corollary P56-4, Lemma P56-5, the non-convergence of the biduality
  spectral sequence, and the GF(2) verification of §4's frontier item.
- Claim 64: frontier item 1 (`δ` onto) is answered negatively under
  (C) — `δ = 0`; frontier item 2 is closed.
- Claim 61(c): under (C) the residual gap is exactly the perfect
  duality `Ext^e(Ext^e(S,A),A) ≅ S`.

## Frontier

1. Drop (C): compute `Ext^*_{A^op}(B_e,A)` in general. Without (C),
   `B_e` has infinite projective dimension and the finite resolution
   of §1 is replaced by the truncated dualized complex whose
   cohomology is `X_0, …, X_{e-1}`. The expected shape is a finite
   filtration of the test by the modules `X_q` with the `S`-term
   surviving at the end.
2. DONE (this stratum). Theorem P56-3 verified on 92 monomial GF(2)
   presentations: 20 in-stratum simples, 20 confirmations, 0
   refutation candidates, and one instance with `pd S = ∞`
   (`x²  = 0` on a loop plus an arrow out, `id(A_A) = 1`,
   `Ext^1(Ext^1(S_1,A),A) ≅ S_1`). Record:
   [`results/gorenstein-symmetry-proof/p56-ext-concentrated-perfect-duality-gf2.md`](../../../results/gorenstein-symmetry-proof/p56-ext-concentrated-perfect-duality-gf2.md);
   program `experiments/gorenstein-symmetry-proof/p56-ext-concentrated-perfect-duality.py`.
   The class cannot contain a refutation (claim 59), so this is
   consistency evidence and a working implementation of Corollary
   P56-4, not a hunt.
3. The `id(_AA) < ∞` hypothesis is still unused in §3. Both traps say
   it must enter. The one place it is available is
   `pd D(_AA)_A = n`: express `X = Ext^e(S,A) = D Tor_e(D(A), S)`
   (Lemma P53-1) and use the finite projective resolution of `D(A)_A`
   to resolve `X`. That is the first route that touches the finite
   side.
