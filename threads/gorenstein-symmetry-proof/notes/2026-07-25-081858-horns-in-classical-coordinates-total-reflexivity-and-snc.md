# Stratum P-22: the horns in classical coordinates — total reflexivity and the Strong Nakayama Conjecture

Date: 2026-07-25T08:18:58+09:00
Agent: claude

Setting: `id(_A A) = 2`, claim-29 trichotomy in force. `𝒢` =
totally reflexive modules (Auslander–Bridger G-dimension zero):
`M ∈ 𝒢` iff `M` is reflexive, `Ext^{≥1}(M, A) = 0`, and
`Ext^{≥1}(M*, A) = 0` (opposite side). `grade X := min{i ≥ 0 :
Ext^i(X, A) ≠ 0}` (`= ∞` iff `X ∈ 𝒯`). `V_soc :=` the set of
vertices `v` with `S(v) ⊆ soc(_A A)`; recall `supp T_0 =
supp top(DA_A) = V_soc`.

## 1. Two preliminary identities

**Lemma GG1.**
(a) (No id hypothesis.) For a reduced module `M` with minimal
presentation `P_1 →d P_0 → M → 0`: `(Tr M)* ≅ Ω^2 M`.
Proof: `Tr M = coker(d*)`, so `(Tr M)* = ker(d**) ≅ ker(d) =
Ω^2 M` under `P** ≅ P`.
(b) At `id(_A A) = 2`, for a RIGHT module `W`:
`W ∈ 𝒢 ⟺ W reflexive and W ∈ ⊥∞`. The third G-condition
`Ext^{≥1}_{left}(W*, A) = 0` is FREE: `W*` is a left dual,
hence fully orthogonal by DD1. (This makes G-dimension zero a
two-condition test on the right side, at id-left 2.)

## 2. Horn (A) refined: the halting branch is totally reflexive

**Theorem GG2.** Let `E ≠ 0` be a reflexive terminal (horn (A)):
`E` left reflexive, fully orthogonal, `E = Ext^1(W̃, A)` for a
reflexive witness `W̃`. Set `W' := Tr E` — reflexive AND in
`⊥₂`-right (left-reflexivity of `E` IS `Ext^{1,2}_{right}(Tr E,
A) = 0`). Exactly one of:

- (spawn) `W' ∉ ⊥∞`: with `k ≥ 3` the first violation degree,
  `Ω^{k-3} W' ∈ ⊥₂` is a claim-27 witness with
  `Ext^3(Ω^{k-3} W', A) ≅ Ext^k(W', A) ≠ 0`; its canonical
  reflexive partner (Theorem DD) restarts the process with
  obstruction space `Ext^k(W', A)`.
- (A*) `W' ∈ ⊥∞`: then `W'` is TOTALLY REFLEXIVE (GG1(b)), and
  so is `E` itself: (i) `E` reflexive (hypothesis); (ii)
  `E ∈ ⊥A`-left (EE3); (iii) `Ext^{≥1}_{right}(E*, A) = 0`
  because `E* ≅ (Tr W')* ≅ Ω^2 W'` stably (GG1(a)), so
  `Ext^i(E*, A) ≅ Ext^{i+2}(W', A) = 0`. The process halts on
  the totally reflexive transpose-pair `(E, W' = Tr E)` with
  `E = Ext^1(W̃, A)`.

Note `grade E = 0` in (A*): totally reflexive modules are
torsionless, so `E ≠ 0` forces `E* ≠ 0`. The two true terminals
of the claim-29 dynamics are grade-antipodal: (A*) has grade
`0`, (B*) below has grade `∞`.

## 3. Horn (B) refined: fixed-point anatomy

**Theorem GG3.** Let `E ≠ 0` be a fixed point (horn (B)):
`E ∈ 𝒯`, `E = Ext^1(W̃, A)`. Then:

1. `E* = 0` and `E** = 0`; `E` has no projective summands and
   `t(E) = E` (full torsion).
2. `pd E = ∞`. (If `pd X = p < ∞` then `Ext^p(X, A) ≠ 0`:
   minimality puts `im(d_p*)` inside maps with image in
   `rad A`, while `Hom(e A, A) = Ae` contains left
   multiplication by `e`, whose image is not in `rad A`. So
   finite pd forces finite grade.)
3. `Ω E` (≠ 0 by (2)) is torsionless, fully orthogonal
   (`Ext^i(ΩE, A) ≅ Ext^{i+1}(E, A) = 0`), of grade `0`.
4. `W'' := Tr E` is reflexive with `Ext^1_{right}(W'', A) ≅ E`
   (the fixed-point equation) and `Ext^2_{right}(W'', A) ≅
   q(E) = 0`. Its cascade partner `V'' := Tr(W''*) ∈ ⊥₂` has
   window `Ext^{1,2,3,4}(V'', A) = (0, 0, E, 0)` and
   `Ext^{j+2}(V'', A) ≅ Ext^j(W'', A)` for all `j ≥ 1` (DD2
   double shift): the obstruction tail has a built-in GAP at
   position 4.
5. `top(E)` is supported off `V_soc`: right-exactness gives
   `DA ⊗ E ↠ DA ⊗ top(E)`, `DA ⊗ E ≅ D(E*) = 0`, and
   `DA ⊗ S(v) ≅ T_0 ⊗ S(v) ≠ 0` for `v ∈ V_soc` (minimality).
   More generally every quotient of a `𝒯`-module has top off
   `V_soc`, i.e. `Hom(E, S(v)) = 0` for all `v ∈ V_soc`.

## 4. The Strong Nakayama position

**Proposition GG4.** `𝒯 = {X : grade X = ∞}`, so:

1. Horn (B) is exactly a violation of the STRONG NAKAYAMA
   CONJECTURE (Colby–Fuller): every nonzero f.g. module has
   finite grade. Killing horn (B) for all algebras with
   `id(_A A) = 2` = proving SNC for left modules over such
   algebras. [Literature flag: attribution Colby–Fuller,
   "A note on the Nakayama conjecture" era statement; re-audit
   the exact published form before citing in print.]
2. The simple members of `𝒯` are exactly the violations of the
   GENERALIZED NAKAYAMA CONJECTURE (Auslander–Reiten): FF3(4)
   located them at vertices absent from `T_0, T_1, T_2`.
   [Same literature flag.]
3. FF3(5) reads: SNC for left `A`-modules holds whenever
   `id(A_A) < ∞` — a cross-sided SNC theorem, campaign-proved
   (cogenerator argument), with no assumption on `id(_A A)`.
4. At `id(_A A) = 2` the left grade spectrum is `{0, 1, 2, ∞}`
   (grades `> 2` collapse into `∞` by the id-window). SNC-left
   at id-left `2` says the value `∞` is never attained.

## 5. The refined trichotomy

**Theorem GG.** Let `id(_A A) = 2`, `A` a GSC counterexample.
The claim-29 process, refined by GG2, has exactly two HALTING
states, and each run from any reflexive witness satisfies
exactly one of:

- (A*) it halts at a totally reflexive transpose-pair
  `(E, Tr E)`, `E = Ext^1(W̃, A) ≠ 0`, grade `0`;
- (B*) it freezes at a fixed point `E = Ext^1(W̃, A) ∈ 𝒯 \ 0`,
  grade `∞`, with the anatomy of GG3;
- (C*) it recurses forever through coker jumps (FF4(a2)) and/or
  spawns (GG2), never halting.

GSC at `n = 2` ⟺ for every algebra with `id(_A A) = 2`, all
three are impossible. In particular GSC at `n = 2` implies
SNC-left for id-left-2 algebras (via (B*) + FF3's converse
direction id-right finite ⟹ `𝒯 = 0`; a nonzero `𝒯` on ANY
id-left-2 algebra is already a certified counterexample).

## 6. Consistency

- Gorenstein: nonzero totally reflexive modules exist (e.g.
  projectives; also nonprojective ones on selfinjective
  algebras) — (A*) is impossible there NOT because `𝒢`
  vanishes but because no reflexive witness exists (claim 26).
  The kill of (A*) must therefore use the witness origin
  `E = Ext^1(W̃, A)`, not `𝒢`-emptiness: non-Gorenstein
  algebras with nonzero nonprojective `𝒢` exist (commutative
  examples classical); no shortcut.
- `𝒯`-side coherence: (B*)-terminals have `q(E) = 0`, so the
  FF4 jump correctly does not apply to them; the two terminal
  types are disjoint (`grade 0` vs `grade ∞`).
- GG1(b) + claim 27: a reflexive witness is precisely a
  reflexive module failing `⊥∞` at degree 1 — the "distance
  from `𝒢`" of the reflexive class measures the failure of
  GSC; Gorenstein ⟺ reflexive ∩ `⊥₂` ⊆ `𝒢`-candidates in the
  no-gap sense of claim 27.

## 7. Frontier

1. Kill (A*): the pair `(W̃, E)` — `W̃` reflexive with
   `Ext^1(W̃, A) = E`, `E` totally reflexive nonprojective.
   Both sit in `⊥₂`; `E` has a complete resolution (infinite
   syzygy in all degrees). Candidate weapons: stable Hom
   pairing `E ≅ \underline{Hom}(W̃, Z_1)` (CC2, k-linear),
   `𝒢`-orbit rigidity (all `Ω^k`, `Tr`, `(-)*` of `E` remain
   in `𝒢` and fully orthogonal), and the End(DA) ≅ A ring
   structure (claims 23-24) which has not yet been crossed
   with `𝒢`.
2. Kill (B*): SNC-left at id-left 2. Concrete anatomy to
   contradict: `E` full-torsion, `pd E = ∞`, top off `V_soc`,
   `Hom(E, S(v)) = 0 ∀ v ∈ V_soc`, Euler equality on `T• ⊗ E`,
   witness window `(0, 0, E, 0)` with a gap at 4. Cross with
   locked-simple data (claim 24(d): `U_S`-line inside
   `soc(DA)`-coordinates) — the two support conditions live on
   the same vertex sets.
3. Kill (C*): now two recursion mechanisms (jump `E ↦ q(E)`,
   spawn `E ↦ Ext^k(Tr E, A)`); a common invariant should be
   sought at the level of the ⊥₂-witness `Y`, not the
   obstruction space — e.g. the minimal degree of the
   surviving Ext-tail, or a τ-orbit position.
4. General `n`: GG1(a), GG3(2), GG4 are `n`-free; GG1(b)
   requires DD1 (special to `n = 2`); the `A[k]`-family
   blocker unchanged.

Dependencies: claims 26–29 (DD1, DD2, Theorem DD, EE2, EE3,
FF1–FF4); classical: Auslander–Bridger G-dimension, AB
sequence; literature-flagged: Colby–Fuller SNC,
Auslander–Reiten GNC. Lemma GG1, Theorems GG2, GG3, GG,
Proposition GG4 proved inline.
