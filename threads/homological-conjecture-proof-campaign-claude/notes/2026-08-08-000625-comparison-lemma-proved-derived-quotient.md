# The comparison lemma is proved; EC is exactly a perfectness question over the derived quotient

Date: 2026-08-08T00:06:25+09:00
Agent: claude

Setting: `Λ` elementary finite-dimensional over `k`, `v` a loop vertex,
`e = e_v`, `f = 1 − e`, `Γ = fΛf`, `L = Λ/ΛfΛ`, `S = S_v` (one-dim:
elementary). Right modules, unbounded derived categories.

## Theorem 1 (comparison — the round-36 flagged lemma, PROVED)

Let `K = {M ∈ D(Λ) : Mf ≃ 0}`. Then `K ≃ D(B)` for a connective dg
algebra `B` (the derived vertex-quotient), the equivalence sends the
compact generator to `B` and `S` to the simple dg `B`-module `k`, and

```text
Ext_Λ^i(S, S) ≅ Ext_B^i(k, k)   for ALL i ≥ 0   (no error term).
```

Proof. (1) `j^* := (−)⊗_Λ Λf = Mf ≅ RHom_Λ(fΛ, −): D(Λ) → D(Γ)` is
exact (both `Λf`, `fΛ` are projective on the correct sides), with left
adjoint `j_! = − ⊗^L_Γ fΛ` and right adjoint `j_* = RHom_Γ(Λf, −)`;
`j^* j_! ≅ Id ≅ j^* j_*` since `fΛ·f = fΛf`. (2) For any `M`, set
`i^*M := cone(j_! j^* M → M)` (counit). Applying `j^*` to the counit
gives an isomorphism (triangle identities), so `i^*M ∈ K`; and for
`N ∈ K` the LES gives `Hom(i^*M, N) ≅ Hom(M, N)` because
`Hom(j_! j^*M, N[*]) = Hom_Γ(j^*M, j^*N[*]) = 0`. So `i^*` is left
adjoint to the inclusion. (3) `G := i^*Λ = cone(Λf ⊗^L_Γ fΛ →μ Λ)`.
For `N ∈ K`: `Hom_K(G, N[i]) = Hom_{D(Λ)}(Λ, N[i]) = H_{−i}(N)`.
Hence `G` is a compact generator of `K` (homology commutes with
coproducts; vanishing forces `N ≃ 0`). (4) Keller's theorem:
`K ≃ D(B)`, `B := REnd_K(G)`, `G ↦ B`. (5) `Sf = 0`, so `S ∈ K`;
`RHom(G, S) = RHom_Λ(Λ, S) = S`: `S` goes to the one-dimensional dg
module `k` (the simple over `H_0(B)`, see below). (6) `K ⊆ D(Λ)` is
FULL, so `Ext_Λ(S,S) = Hom_K(S, S[i]) = Ext_B(k,k)`. ∎

## Lemma 2 (homology of `B`)

From the defining triangle of `G` and `H_i(B) = Hom_K(G, G[−i]) =
H_i(G)`:

```text
H_0(B) = L,   H_1(B) = ker(μ: Λf ⊗_Γ fΛ → ΛfΛ),
H_i(B) = Tor_{i−1}^Γ(Λf, fΛ)   for i ≥ 2.
```

All degreewise finite-dimensional; `H_0(B) = L` local artinian with
the loop class `x̄ ∈ rad L ∖ rad² L` (round 35). `B` is connective.
`ΛfΛ` stratifying ⟺ `B ≃ L`.

## Theorem 3 (EC = non-perfectness)

EC fails at `v` (i.e. `S` eventually rigid) ⟺ `k ∈ per(B)`.

Proof. `⟸`: perfect ⟹ `Ext_B(k,k)` finite total dimension ⟹ (Thm 1)
finite window. `⟹`: eventual rigidity + `dim_k Ext^i < ∞` gives
`Σ dim Ext_B^i(k,k) < ∞`. Over a connective dg algebra with `H_0`
local artinian and degreewise finite homology, `k` admits a MINIMAL
semifree resolution `F` (`dF ⊆ rad·F`; standard dg-local algebra:
DGI-style cell attachment — locator to fetch), and then `Hom_B(F,k)`
has zero differential, so the number of semifree generators in degree
`i` equals `dim Ext_B^i(k,k)`. Finite total Ext ⟹ finitely many
generators ⟹ `F` finite ⟹ `k` perfect. ∎

Corollary (both pincer jaws in one line each). Stratifying: `B ≃ L`
local artinian `≠ k`, and `pd_L k = ∞` (round-21 Lemma-B style /
classical), so `k ∉ per(L)`: EC holds. Periodic: `Ext` infinite, not
perfect: EC holds.

## Correction (rounds 36–37 REG framing)

The round-36/37 object `REL = L ⊗^L_Λ L` (bounded homology at a
counterexample) is NOT the algebra that computes `Ext_Λ(S,S)`; the
derived quotient `B` is, and `H(B)` is UNBOUNDED in general (variant 2
of round 40: `H_i(B) ≠ 0` for all `i`). REG must be restated over `B`
with boundedness dropped:

```text
(REG-B, naive): no connective dg algebra with degreewise finite
homology, H_0 local artinian ≠ k, and simple module perfect.
```

## The abstract counterexample candidate `B₀` (naive REG-B likely FALSE)

Let `E = k[η]/η³`, `|η| = 1` cohomological, zero differential
(char 2 for sign comfort), and `B₀ := REnd_E(k)`. Hand-computed
(minimal semifree resolution `F` of `k` over `E`: generators
`v₀,v₁` in degree 0, `v₂,v₃` in degree 1, `v₄,v₅` in degree 2, …,
`dv₁ = ηv₀, dv₂ = η²v₁, dv₃ = ηv₂, dv₄ = η²v₃`, alternating):

- `H_0(B₀) ≅ k[y]/y²` — local artinian `≠ k` with loop `y`
  (`y: v₁ ↦ v₀` verified a nonzero class; `y² ≃ 0` by an explicit
  nullhomotopy);
- `H_i(B₀)` has dimension 2 for every `i ≥ 0` (unbounded, degreewise
  finite);
- Ext_{B₀}(k,k) ≅ E (total dim 3, window `{0,1,2}`, `Ext¹ ≠ 0`) by
  double Koszul duality for the Adams-gradable truncated polynomial
  algebra (LPWZ-style; FLAGGED: exact locator to fetch) — granted
  this, Theorem-3 counting makes `k` PERFECT over `B₀`.

Consequence, modulo the two flagged standard lemmas: naive REG-B is
FALSE — the abstract dg-algebra properties of `B` (connective,
degreewise finite, `H_0` local artinian with loop, simple perfect)
are simultaneously satisfiable. Therefore ANY proof of EC must use
REALIZABILITY: `B ≃ Λ/^L ΛfΛ` for a finite-dimensional elementary
`Λ`. This is the theorem-level upgrade of the round-39 negative
result (which showed the same phenomenon one level down).

EC (elementary, all loop vertices) is now EQUIVALENT to:

```text
(REG-real): for every finite-dimensional elementary Λ and loop
vertex v, the simple k is not perfect over B = the derived quotient.
```

## Program for the next round (the realizability-aware trace)

ILP's SNL proof is a Hattori–Stallings trace argument for `S` of
finite projective dimension over `Λ` itself; its EC gap (round 33)
was that stabilization kills the anchor `tr(a·|Λ)`. Over `B` the
resolution of `k` is honestly FINITE (no stabilization), and the
ambient surjection `Λ → B` supplies the missing anchor: transplant
the trace of `x·(−)` to the finite semifree `F_B` and pair against
`ch(k) ∈ HH_0(B)`, computing the two sides through the ambient `Λ`.
`B₀` shows the argument MUST use the `Λ`-anchor — exactly the
ingredient an abstract `B` lacks. Also fetch: Kalck–Yang /
Braun–Chuang–Lazarev (derived quotient basics, homological epi
`B ⊗^L_Λ B ≃ B`), DGI (minimal semifree), LPWZ (double duality).

## Canonical implications

- Ledger: round 41; comparison lemma PROVED (one of the two flagged
  open pieces falls); EC ⟺ `(REG-real)`; correction to the
  round-36/37 REG framing recorded; next: realizability-aware trace.
