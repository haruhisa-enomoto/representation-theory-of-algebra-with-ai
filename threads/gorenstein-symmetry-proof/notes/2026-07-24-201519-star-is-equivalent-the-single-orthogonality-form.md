# Stratum P-17: (★) is equivalent — GSC at n = 2 as a single Ext-orthogonality

Date: 2026-07-24T20:15:19+09:00
Agent: claude

Setting: `id(_A A) = 2`. Right side: `DA = D(A)_A`,
`DA^⊥ = {M : Ext^{1,2}(DA, M) = 0}`, `I^0 = E(A_A)`,
`Z_1 := E(A_A)/A` the first cosyzygy of `A_A`. Left side:
`Q = _A D(A)`, `⊥A := ⊥(_A A) = {X : Ext^{≥1}(X, A) = 0}`,
`P_0(Q) ↠ Q` the projective cover, `ΩQ` its kernel. Dictionary:
`D(Z_1) = ker(D(E(A)) ↠ D(A)) = ker(P_0(Q) ↠ Q) = ΩQ`.

## 1. Two new mechanisms

**Lemma BB1 (carrier pushout).** Suppose there is an exact
sequence `0 → ΩQ → W → X' → 0` in `A-mod` with `X' ∈ ⊥A` and
`Ext^1(X, W) = 0` for all `X ∈ ⊥A` (a "carrier" for `ΩQ`). Then
`Q` has a right `⊥A`-approximation.

Proof. Push out `0 → ΩQ → P_0(Q) → Q → 0` along `ΩQ ↪ W`:
`Y := P_0(Q) ⊔_{ΩQ} W` sits in
`0 → W → Y → Q → 0` and `0 → P_0(Q) → Y → X' → 0`. The second
sequence gives `Y ∈ ⊥A` (extension closure; projectives lie in
`⊥A`). For `ψ: X → Q` with `X ∈ ⊥A`, the lifting obstruction
along `Y ↠ Q` is the pullback of `[0 → W → Y → Q → 0]` in
`Ext^1(X, W) = 0`; so every such `ψ` lifts. QED

(The argument does not use `n = 2`; it works whenever
`id(_A A) = n < ∞`, with `⊥A` the all-degrees perp.)

**Lemma BB2 (pd shift).** If `id(A_A) = 2` (i.e. `A` Gorenstein,
by Zaks), then `Ext^1(X, ΩQ) = 0` for every `X ∈ ⊥A` — that is,
`ΩQ` is its own carrier (`W = ΩQ`, `X' = 0`).

Proof. `id(A_A) = 2 ⟹ pd(_A Q) = 2 ⟹ pd(ΩQ) ≤ 1`. Take
`0 → P_1' → P_0' → ΩQ → 0` projective. For `X ∈ ⊥A`:
`Ext^1(X, P_0') = 0` and `Ext^2(X, P_1') = 0` (both from
`Ext^{1,2}(X, A) = 0` and additivity), and the LES squeezes
`Ext^1(X, ΩQ) = 0`. QED

## 2. The collapse

**Theorem BB.** Let `id(_A A) = 2`. The following are
equivalent:

1. `id(A_A) = 2` (`A` Gorenstein);
2. (★) of claim 20: every `A → M` with `M ∈ DA^⊥` extends along
   `A ↪ E(A)` (equivalently factors through an injective);
3. `Ext^1(Z_1, M) = 0` for every `M ∈ DA^⊥`;
4. `Ext^1(X, ΩQ) = 0` for every `X ∈ ⊥A`;
5. `ΩQ` admits a carrier (Lemma BB1's hypothesis);
6. `Q` admits a right `⊥A`-approximation — equivalently `A_A`
   admits a left `DA^⊥`-approximation.

In particular (★) is NOT merely sufficient: the candidate pair
`(Z_1[-1], I^0)` works if and only if `A` is Gorenstein, and the
approximation freedom of claim 24 buys nothing at `n = 2` —
`E(A)` works whenever anything works.

Proof.
(2)⟺(3): the LES of `0 → A → I^0 → Z_1 → 0` at `M` reads
`Hom(I^0, M) → Hom(A, M) →δ Ext^1(Z_1, M) → Ext^1(I^0, M) = 0`;
`δ` is always surjective, so `δ_M = 0 ⟺ Ext^1(Z_1, M) = 0`.
(3)⟺(4): `Ext^1(Z_1, M) ≅ Ext^1_left(DM, D Z_1) =
Ext^1(DM, ΩQ)`, and `D` is a bijection `DA^⊥ → ⊥A` (Ext
duality).
(1)⟹(4): Lemma BB2.
(4)⟹(5): take `W = ΩQ`, `X' = 0`.
(5)⟹(6): Lemma BB1.
(6)⟹(1): claim 24 (Theorem AA2), using Zaks for equality.
(2)⟹(6): claim 24(c) (`E(A)` is then itself an approximation).
QED

**Corollary BB3 (witness receiver).** A GSC counterexample with
`id(_A A) = 2` is exactly an algebra with `id(_A A) = 2`
admitting an indecomposable non-injective `M ∈ DA^⊥` with
`Ext^1(Z_1, M) ≠ 0` — equivalently a map `A → M` factoring
through no injective. (Indecomposability: extension failure
survives in some summand. Non-injectivity: injective `M` always
extends.) Call such `M` a witness receiver.

**Corollary BB4 (retirements).** At `n = 2`: the filtered
criterion (‡) (claim 21), the three-step iteration (claim 22),
the reachability criterion (claim 23), and the approximation
form (claim 24) are all equivalent to (★) or strictly inside
it; each earlier sufficient condition is a certificate for (3).
The live question is only: does `id(_A A) = 2` force
`Z_1 ⊥_1 DA^⊥`?

## 3. Scope at general n

- Lemma BB1 and (5)⟹(6) hold at every `n = id(_A A) < ∞`.
- Lemma BB2 generalizes: `id(A_A) = n ⟹ pd(Ω^{n-1} Q) ≤ 1 ⟹
  Ext^1(X, Ω^{n-1}Q) = 0` for `X ∈ ⊥A`; and by the same LES
  climb, `Ext^i(X, Ω^{n-i}Q) = 0` (`1 ≤ i ≤ n-1`). The
  first-cosyzygy statement (3) becomes: Gorenstein ⟹
  `Ext^i(Z_i-chain, -)`-vanishing on `DA^⊥` in the mirrored
  window.
- (6)⟹(1) is only proved for `n ≤ 2`: the missing piece is
  still the `A[k]`-triangle family (`2 ≤ k ≤ n-1`), P-12 scope
  warning. So at general `n` the chain gives: carrier ⟹
  approximation ⟹ FIRST truncation triangle; not yet silting.

## 4. Consistency

- `n = 1` shadow: GSC holds there (claim 21(d)), so by the
  analogue of Theorem BB condition (4) should hold for every
  `id(_A A) = 1` algebra. Check: `pd Q = 1`, so `ΩQ` is
  projective and `Ext^1(X, ΩQ) = 0` for ALL `X`. Coherent.
- P-14/P-15 hypotheses (`Ext^2(DA, T_0) = 0`; `R = DA`) imply
  Gorenstein, hence by Theorem BB they imply (★) a posteriori —
  no contradiction with their proofs never establishing (★)
  directly.
- Claim 19's completion-rigidity (`σ` has no completion
  freedom) matches the collapse: a rigid completion problem has
  a canonical first try (`E(A)`), and Theorem BB says the
  canonical try is the whole problem.

## 5. What a witness receiver must satisfy

`M` indecomposable, non-injective, `Ext^{1,2}(DA, M) = 0`,
`Ext^1(Z_1, M) ≠ 0`. Immediate constraints:

1. `M ∉ add(DA)`, `M` not projective-with-`Ext^2(DA, P) = 0`...
   more precisely `M ∈ 𝒫_0`-projective is allowed a priori —
   but `M` projective has `Ext^1(Z_1, M)`-classes only if `M` is
   non-injective projective; no vanishing for free.
2. The counterexample also carries the claim-23 locked simple
   `S` with dual socle line `U_S` (claim 24(d)): both structures
   coexist; relating `M` to `S` (e.g. `S ≤ top(M)`?) is open.
3. `D`-dually: `X := DM ∈ ⊥A` indecomposable non-projective
   with `Ext^1(X, ΩQ) ≠ 0` — a `⊥A`-member seeing the syzygy
   `ΩQ` nontrivially. Since `Ω^2(mod) ⊆ ⊥A`, natural test
   family: `X = Ω^2 N`; `Ext^1(Ω^2 N, ΩQ)`-classes are
   `3`-fold-shifted extension data of `N` against `Q`.

## 6. Frontier

1. Decide: does `id(_A A) = 2` force `Ext^1(Z_1, DA^⊥) = 0`?
   Attack from both ends: (a) prove it — e.g. show every
   `A → M`, `M ∈ DA^⊥`, factors through `tr`-injective
   structure using `M`'s `DA^⊥`-coresolution `0 → M → J^0(M) →
   J^1(M) → Z^2(M) → 0` (all terms in `DA^⊥`, coresdim `≤ 2`
   fact) and the claim-23 socle constraints; (b) hunt a witness
   receiver in the sibling thread (the check is finite per
   algebra: enumerate indec `M ∈ DA^⊥`, compute
   `Ext^1(Z_1, M)`).
2. General `n`: `A[k]`-family (unchanged blocker).
3. Locked-simple crossing: derive top/socle constraints on a
   witness receiver from `U_S · 𝔞 = 0`, `U_S · D(𝒫_0) = 0`.

Dependencies: claims 19, 20, 21, 22, 23, 24; Lemmas BB1, BB2,
Theorem BB, Corollaries BB3, BB4 proved inline; Zaks (classical).
