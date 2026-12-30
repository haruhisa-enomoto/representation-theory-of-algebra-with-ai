# Stratum P-21: chain dynamics — torsion descent and the terminal trichotomy

Date: 2026-07-25T08:03:17+09:00
Agent: claude

Setting: `id(_A A) = 2`. `T• : 0 → T_2 → T_1 → T_0 (→ DA)` the
minimal projective resolution of `DA_A` (`pd DA_A = 2`). For a
module `X` on either side: `can_X : X → X**`,
`t(X) := ker(can_X)`, `q(X) := coker(can_X)`; the AB sequence for
a LEFT module `X` reads
`0 → Ext^1(Tr X, A) → X →can X** → Ext^2(Tr X, A) → 0` with the
Ext computed in mod-`A` (right side), so `t(X) ≅ Ext^1(Tr X, A)`
and `q(X) ≅ Ext^2(Tr X, A)`.

Chain (claim 28): on a counterexample, `W` a reflexive witness
(`E := Ext^1(W, A) ≠ 0`), `E^{(0)} := E`,
`W^{(k+1)} := Tr(E^{(k)})` (right), `E^{(k+1)} :=
Ext^1(W^{(k+1)}, A)` (left). By EE3 and induction (below), every
`E^{(k)} ≠ 0` lies in `⊥A`-left in ALL degrees.

## 1. The chain is torsion descent

**Theorem FF1.** For every `k` with `E^{(k)} ≠ 0`:

  `E^{(k+1)} ≅ t(E^{(k)})`  and  `q(E^{(k)}) ≅
  Ext^2_{right}(W^{(k+1)}, A)`,

canonically. In words: the next obstruction space is exactly the
AB-torsion submodule of the current one, and the co-defect is the
next witness's `Ext^2`.

Proof. `W^{(k+1)} = Tr(E^{(k)})`, so the AB sequence of the left
module `E^{(k)}` reads
`0 → Ext^1(W^{(k+1)}, A) → E^{(k)} → (E^{(k)})** →
Ext^2(W^{(k+1)}, A) → 0`; the first term is `E^{(k+1)}` by
definition of the chain, the identifications are those of the AB
sequence. Projective-summand hygiene: `t` and `Ext^1(-, A)` both
ignore projective direct summands, so reducing `E^{(k)}` before
transposing changes nothing. Well-foundedness of "fully
orthogonal at every level": induction — `E^{(0)} ∈ ⊥A`-left by
EE3 at `W`; if `E^{(k-1)} ∈ ⊥A`-left and `E^{(k)} ≠ 0`, then
`W^{(k)} = Tr(E^{(k-1)})` is reflexive (dictionary CC1) with
`Ext^1(W^{(k)}, A) = E^{(k)} ≠ 0`, i.e. a reflexive witness, so
EE3 gives `E^{(k)} ∈ ⊥A`-left. QED

**Theorem FF2 (descent and terminal dichotomy).** Along the
chain, `dim E^{(k+1)} ≤ dim E^{(k)}`, and:

- `E^{(k+1)} = 0` ⟺ `E^{(k)}` is torsionless;
- `dim E^{(k+1)} = dim E^{(k)} ≠ 0` ⟺ `t(E^{(k)}) = E^{(k)}` ⟺
  `(E^{(k)})* = 0` — and then the chain is CONSTANT from level
  `k` on (`W^{(k+2)} = Tr(E^{(k+1)}) = Tr(E^{(k)}) = W^{(k+1)}`
  stably): a fixed point;
- otherwise the dimension drops strictly.

Hence within fewer than `dim E^{(0)}` steps the chain reaches a
terminal level `E^{(k)} ≠ 0` of one of two types:

  (a) `E^{(k)}` torsionless (the next term is `0`: stop), or
  (b) `(E^{(k)})* = 0` (fixed point).

Proof. `E^{(k+1)} ≅ t(E^{(k)}) ⊆ E^{(k)}` gives the weak
descent; `t(E) = 0` ⟺ torsionless; `t(E) = E` ⟺ `can_E = 0` ⟺
every evaluation map vanishes ⟺ `E* = 0`. At a non-terminal
level both `t(E^{(k)}) ≠ 0` and `t(E^{(k)}) ≠ E^{(k)}`, so the
dimension strictly drops through positive values. QED

## 2. Horn (b): RHom-dead modules

Define `𝒯 := {X ∈ A`-mod `: Ext^i(X, _A A) = 0` for ALL
`i ≥ 0}` — "RHom-dead" left modules. By EE1 (all degrees,
including `i = 0`: `Hom(X, A) ≅ D(DA ⊗_A X)`, which is also the
plain adjunction `D(DA ⊗ X) ≅ Hom(X, D(DA)) = Hom(X, A)`):

  `𝒯 = {X : Tor_i^A(DA, X) = 0 for all i ≥ 0}`.

**Proposition FF3.**

1. In a type-(b) terminal, `E^{(k)} ∈ 𝒯 \ {0}`: degree `0` is
   the fixed-point condition `(E^{(k)})* = 0`, degrees `1, 2`
   are full orthogonality (EE3), degrees `≥ 3` vanish by
   `id(_A A) = 2`.
2. `𝒯` is closed under extensions, kernels of epimorphisms and
   cokernels of monomorphisms — in every short exact sequence,
   two terms in `𝒯` force the third (`Tor_{≥3}(DA, -) = 0`
   since `pd DA = 2` closes all the LES arguments). And
   `𝒯 ∩ {torsionless} = 0`: `X ∈ 𝒯` gives `X* = 0`, so
   `can_X = 0`; torsionless makes `can_X` injective.
3. `X ∈ 𝒯` ⟺ `0 → T_2 ⊗ X → T_1 ⊗ X → T_0 ⊗ X → 0` is exact
   (`T• ⊗ X` computes `Tor_•(DA, X)` in all degrees). In
   particular `dim(T_1 ⊗ X) = dim(T_0 ⊗ X) + dim(T_2 ⊗ X)`;
   with `T_i = ⊕_v (e_v A)^{m_{i,v}}` and `e_v A ⊗ X = e_v X`
   this is the vertex-weighted Euler equality
   `Σ_v (m_{1,v} - m_{0,v} - m_{2,v}) · dim(e_v X) = 0`.
4. Simple support: for a simple left `S(v)`, minimality of `T•`
   kills the differentials of `T• ⊗ S(v)` (images lie in
   `T_i · rad`, and `rad · S(v) = 0`), so
   `Tor_i(DA, S(v)) ≅ T_i ⊗ S(v)` and
   `S(v) ∈ 𝒯` ⟺ `v` occurs in NONE of `T_0, T_1, T_2`. Since
   `supp T_0 = supp top(DA_A) = supp D(soc(_A A))`, any simple
   in `𝒯` has vertex outside the socle support of `_A A`.
   WARNING: `𝒯` is not closed under subquotients — composition
   factors of a `𝒯`-member need not be in `𝒯`; (4) does not
   bound `E`'s composition factors directly.
5. If `id(A_A) < ∞` then `𝒯 = 0`. Proof: `Q := D(A_A)` is an
   injective cogenerator of `A`-mod with
   `pd(_A Q) = id(A_A) < ∞` (dualize the finite injective
   coresolution of `A_A`; injective right modules dualize to
   projective left modules). For `X ∈ 𝒯`, `Ext^•(X, -)`
   vanishes on `add(_A A)`, hence — breaking the finite
   projective resolution of `Q` into short exact sequences —
   on `Q`; in particular `Hom(X, Q) = 0`, so `X = 0`.
   Contrapositive: `𝒯 ≠ 0 ⟹ id(A_A) = ∞`. Horn (b) is thus a
   categorical certificate of one-sided infiniteness — tight,
   never available on a Gorenstein algebra.

## 3. Horn (a): the coker jump

**Proposition FF4.** Let `E := E^{(k)}` be a type-(a) terminal:
torsionless, nonzero, fully orthogonal. Set `W' := Tr(E)`
(reflexive by CC1) — so `Ext^1(W', A) = t(E) = 0` and
`Ext^2(W', A) ≅ q(E)` (FF1). Exactly one of:

- (a1) `q(E) = 0`: then `can_E` is an isomorphism — `E` is
  REFLEXIVE (left) — and the process halts.
- (a2) `q(E) ≠ 0`: then the process continues with a NEW witness
  whose obstruction space is `q(E)`. Precisely: `V := Tr(W'*) ∈
  ⊥₂` (dual-of-reflexive is reflexive + dictionary, as in
  Theorem DD) and the DD2 four-term sequence
  `0 → W' → P^0 → P^1 → V → 0` shifts twice:
  `Ext^3(V, A) ≅ Ext^1(W', A) = 0` and
  `Ext^4(V, A) ≅ Ext^2(W', A) ≅ q(E) ≠ 0`. So `Y' := ΩV ∈ ⊥₂`
  (its window is `Ext^{2,3}(V, A) = 0`) with
  `Ext^3(Y', A) ≅ q(E) ≠ 0`: a claim-27 witness. Its canonical
  reflexive partner `W_new := (Tr Y')*` (Theorem DD, (1)⟹(2)
  construction) has `Ext^1(W_new, A) ≅ Ext^3(Y', A) ≅ q(E)`,
  and a fresh torsion-descent chain starts there.

Proof. (a1): torsionless means `t(E) = 0`; `q(E) = 0` closes the
AB sequence. (a2): `W'` reflexive gives the genuine four-term
sequence of DD2 with cokernel `V = Tr(W'*)`; splitting it into
two short exact sequences and using `Ext^{≥1}(P, A) = 0` gives
`Ext^i(W', A) ≅ Ext^{i+2}(V, A)` for `i = 1, 2`. `V ∈ ⊥₂` is the
dictionary step of Theorem DD (3)⟹(1). The `Ω`-shift and the
partner construction are Theorem DD (1)⟹(2) applied to `Y'`.
QED

## 4. The terminal trichotomy

**Theorem FF.** Let `id(_A A) = 2` and suppose `A` is a GSC
counterexample. Fix any reflexive witness and run the process:
torsion descent (FF1/FF2) until terminal, coker jump (FF4) at
type-(a2) terminals. Then exactly one of the following occurs
for that run, and `A` therefore carries at least one of the
three structures:

- (A) some witness has obstruction space `E ≠ 0` REFLEXIVE as a
  left module (and fully orthogonal, as always);
- (B) some witness has obstruction space `E ≠ 0` with `E* = 0`,
  i.e. `E ∈ 𝒯 \ {0}` — RHom-dead;
- (C) the run never halts: infinitely many (a2) jumps, each new
  obstruction space `≅ q(previous E)`.

GSC at `n = 2` is equivalent to: no algebra with `id(_A A) = 2`
admits any of (A), (B), (C).

Remark on (C). Descent phases terminate (`dim` strictly drops),
so (C) means infinitely many jumps. A jump is NOT dimension-
monotone: `dim q(E) = dim E** - dim E` can exceed `dim E`.
Killing (C) needs an invariant that decreases across
`E ↦ q(E) ≅ Ext^2_{right}(Tr E, A)`. This is the one place the
dynamics is not yet controlled.

## 5. Consistency

- Gorenstein: no witnesses exist (claim 26), and independently
  `𝒯 = 0` by FF3(5) — the two routes agree that (A)/(B)/(C) are
  vacuous.
- A type-(b) terminal `E` is a full-torsion QUOTIENT of the
  torsionless dual `(Ω^3 Y)*` (EE2(1) at its witness). No
  clash: torsion quotients of torsionless modules are
  unconstrained.
- `n = 1` shadow: GSC holds at `id(_A A) = 1` (claim 21(d)), so
  chains must be empty there a posteriori; no independent check
  claimed.

## 6. Frontier

1. Kill (A): both `W̃` and its obstruction `E = Ext^1(W̃, A)`
   are reflexive, `E` fully orthogonal. Note `Tr E` is then
   reflexive AND in `⊥₂`-right (left-reflexivity of `E` IS
   `Ext^{1,2}_{right}(Tr E, A) = 0`); if `Tr E ∉ ⊥∞` it spawns
   yet another witness (claim 27), if `Tr E ∈ ⊥∞` we have a
   reflexive fully-orthogonal right module with `E ≅ Tr(Tr E)`
   — chase both sub-branches; a pairing between `W̃` and `E`
   (both reflexive) is the natural weapon.
2. Kill (B): cross `E ∈ 𝒯` with `E`'s construction (torsion
   quotient of a dual, `Ω^3 K_3 ≅ Y*` anatomy); the Euler
   equality against the Betti data of `DA`; and the converse
   question — does `id(A_A) = ∞` with `id(_A A) = 2` force
   `𝒯 ≠ 0`? (If yes, (B) upgrades to an equivalence and the
   whole conjecture becomes "`𝒯 = 0` at `id(_A A) = 2`".)
3. Kill (C): find the cross-jump invariant for
   `E ↦ q(E) ≅ Ext^2_{right}(Tr E, A)` — a RIGHT-Ext space;
   candidate controls: AR theory at `Tr E`, `τ`-orbit position,
   or a bound tying `dim E**` to `dim E` for torsionless fully
   orthogonal `E`.
4. `U_S`-crossing (P-20 frontier 2) now sharpens to horn (B)
   only: locked-simple socle data vs `supp T•` (FF3(4)) — but
   mind the subquotient warning.
5. General `n`: unchanged (`A[k]`-family blocker). FF3(5) is
   already `n`-free; FF1/FF2 rely on EE3, which is `n = 2`.

Dependencies: claims 24–28 (Lemmas CC1, DD2, Theorems DD, EE1,
EE3, Proposition EE2); classical AB sequence; Theorems FF1, FF2,
FF, Propositions FF3, FF4 proved inline.
