# Stratum P-19: the cascade form — GSC at n = 2 as a no-gap statement

Date: 2026-07-24T20:30:08+09:00
Agent: claude

Setting: `id(_A A) = 2`. `(-)* = Hom(-, A)` on either side,
`Tr` = transpose. Right window class:
`⊥₂ := {Y ∈ mod-A : Ext^{1,2}(Y, A) = 0}`,
`⊥∞ := {Y : Ext^{≥1}(Y, A) = 0}`. "Stably" = up to projective
summands; all modules f.g. and reduced (no projective summands)
unless said. Recall the side conventions: for `Y` right, `Y*`
and `Tr Y` are left; 2-torsionfree (= reflexive, AB sequence) for
a right `Y` means `Ext^{1,2}_{left}(Tr Y, A) = 0`, and
symmetrically for left modules with right Ext.

## 1. Duals are fully orthogonal at n = 2

**Lemma DD1.** Let `id(_A A) = 2` and `Y` any f.g. right
module. Then the left module `Y*` satisfies
`Ext^i_{left}(Y*, A) ≅ Ext^{i+2}_{left}(Tr Y, A) = 0` for ALL
`i ≥ 1`; that is, every dual left module lies in `⊥A`-left.

Proof. From a f.g. free presentation `F_1 → F_0 → Y → 0`,
left-exactness of `(-)*` gives the genuine exact sequence
`0 → Y* → F_0* → F_1* → Tr Y → 0` — `Y*` is a true second
syzygy of `Tr Y`. Splitting into two short sequences and using
`Ext^{≥1}(P, A) = 0` for projectives yields the shift
`Ext^i(Y*, A) ≅ Ext^{i+2}(Tr Y, A)` for `i ≥ 1`. Since
`id(_A A) = 2`, all left `Ext^{≥3}(-, A)` vanish. QED

Scope remark: at `id(_A A) = n` the same shift gives only
`Ext^i(Y*, A) = 0` for `i ≥ n - 1`. Full orthogonality of duals
is SPECIAL to `n = 2`: the 2-syzygy shift exactly clears the
id-window. (This is the structural reason `n = 2` collapses so
far below general `n`.)

**Lemma DD2.** Let `id(_A A) = 2` and `W` a reflexive right
module. Then `W` is a genuine second syzygy: there is an exact
sequence `0 → W → P^0 → P^1 → Tr(W*) → 0` with `P^i` right
projective, obtained by dualizing a projective presentation of
`W*`. Hence `Ext^1(W, A) ≅ Ext^3(Tr(W*), A)`.

Proof. `W*` is a dual, so `W* ∈ ⊥A`-left by Lemma DD1 — in
particular `Ext^{1,2}_{left}(W*, A) = 0`. Take a projective
resolution `P_1' → P_0' → W* → 0` (left) and dualize: the
cohomology of `0 → (W*)* → P_0'* → P_1'*` in the two low
positions is exactly `Ext^{1,2}_{left}(W*, A) = 0`, so
`0 → W** → P_0'* → P_1'* → coker → 0` is exact with
`coker = Tr(W*)` by definition. Reflexivity replaces `W**` by
`W`. The Ext-shift is as in DD1. QED

## 2. The cascade form

**Theorem DD.** Let `id(_A A) = 2`. The following are
equivalent:

1. `A` is Gorenstein (`id(A_A) = 2`) — i.e. GSC holds for `A`;
2. (cascade, one step) every `Y ∈ ⊥₂` has `Ext^3(Y, A) = 0`;
3. (no gaps) `⊥₂ = ⊥∞`: a right module with
   `Ext^{1,2}(-, A) = 0` has NO higher Ext against `A` at all.

Proof.
(2)⟹(3): bootstrap. Let `Y ∈ ⊥₂`. By (2), `Ext^3(Y, A) = 0`.
Then `ΩY` has `Ext^{1,2}(ΩY, A) = Ext^{2,3}(Y, A) = 0`, so
`ΩY ∈ ⊥₂` and (2) gives `Ext^4(Y, A) = Ext^3(ΩY, A) = 0`;
induct.

(3)⟹(1): via claim 26(10). Let `W` be reflexive. Then `W*` is
left reflexive, so `V := Tr(W*)` is a right module with
`V ∈ ⊥₂` (the side-symmetric 2-torsionfree dictionary:
left-reflexivity of `W*` means `Ext^{1,2}_{right}(Tr(W*), A) =
0`). By (3), `Ext^3(V, A) = 0`, and Lemma DD2 gives
`Ext^1(W, A) ≅ Ext^3(V, A) = 0`. So claim 26(10) holds and `A`
is Gorenstein.

(1)⟹(2): let `Y ∈ ⊥₂`, reduced. Set `X := Tr Y` (left). Then
`X` is left 2-torsionfree — its defining condition
`Ext^{1,2}_{right}(Tr X, A) = 0` IS `Y ∈ ⊥₂` since
`Tr X = Tr Tr Y ≅ Y` stably — hence left reflexive. Set
`W := X*` (right): reflexive (dual of a reflexive), and
`W* = X** ≅ X`, so `Tr(W*) ≅ Tr X ≅ Y` stably. Lemma DD2:
`Ext^1(W, A) ≅ Ext^3(Y, A)`. Gorenstein kills the left side
(claim 26, Theorem CC consistency: reflexives are second
syzygies and `id(A_A) = 2` kills right `Ext^{≥3}`; or directly
Theorem BB(1)⟹claim 26(10)). So `Ext^3(Y, A) = 0`. QED

**Corollary DD3.** (a) The LEFT statement is free: left `⊥₂` =
left `⊥∞` holds for every algebra with `id(_A A) = 2`, since
left `Ext^{≥3}(-, A) ≡ 0`. GSC at `n = 2` says exactly that the
right side inherits this. (b) A GSC counterexample with
`id(_A A) = 2` is precisely an algebra carrying a right module
`Y` with `Ext^{1,2}(Y, A) = 0` and `Ext^3(Y, A) ≠ 0`. (c) For
representation-finite algebras with `id(_A A) = 2`, `⊥₂ = ⊥∞`
(new-looking classical corollary via claim 24(a)-rep-finite ⟹
Gorenstein ⟹ (3)).

## 3. Position in the conjecture landscape

The form (3) is a "no-hole" theorem for `Ext(-, A)`-windows,
the f.d. analogue of Ext-gap results in commutative Gorenstein
local algebra, and closely adjacent to the
Auslander–Reiten `⊥A`-symmetry circle (their generalized
Nakayama paper considers exactly when finite `Ext(-, A)`-windows
force full vanishing). The campaign's contribution: at
`id(_A A) = 2` this no-hole statement is EQUIVALENT to GSC —
both directions, via silting collapse (claims 19-25) one way and
Lemmas DD1/DD2 the other.

## 4. The self-referential handle (frontier germ)

For `Y ∈ ⊥₂`, the dual complex `P_0* → P_1* → P_2* → P_3* → ...`
of a resolution of `Y` is exact at positions 1, 2 and has
cohomology `Ext^3(Y, A)` (a LEFT module via the bimodule `A`) at
position 3. The reflexivity defect of `Ω^2 Y` — the obstruction
to attacking `Ext^3(Y, A) ≅ Ext^1(Ω^2 Y, A)` through claim
26(10) — sits in `Ext^{1,2}_{left}(Tr(Ω^2 Y), A)`, and
`Tr(Ω^2 Y) = coker(P_2* → P_3*)` contains `Ext^3(Y, A)` itself
as the bottom of a two-step filtration
`0 → Ext^3(Y, A) → Tr(Ω^2 Y) → G → 0` with `G` torsionless
(`G ↪ P_4*`). So a hypothetical nonzero `Ext^3(Y, A)` feeds its
own left-module structure back into the obstruction theory — a
candidate for an infinite-descent argument: extract from
`Ext^3(Y, A) ≠ 0` a NEW `⊥₂`-violation of smaller invariant.

## 5. Frontier

1. Descent attack: minimal counterexample `Y ∈ ⊥₂` with
   `Ext^3(Y, A) ≠ 0` (minimize e.g. `dim Y`); run the section-4
   filtration and the `Ext^i_{left}(Ext^3(Y, A), A)`-spaces
   (left Ext of the Ext-module, all degrees `≤ 2` live) toward
   a smaller violation or a contradiction with DD1.
2. Bimodule leverage: `Ext^3(Y, A)` is an `(A, End(Y))`-
   bimodule; DD1 applies to ITS dual. Chase
   `(Ext^3(Y, A))* ∈ ⊥A`-left against the section-4 filtration.
3. Sibling scan #3 (cheapest yet): enumerate indecomposable
   right `Y` with `Ext^{1,2}(Y, A) = 0`, test
   `Ext^3(Y, A) ≠ 0`. No dualization or `τ` needed — a straight
   Ext-window scan. Equivalent to the claim 25/26 scans.
4. General `n`: DD1's shift only clears the window from degree
   `n - 1` up; the analogous cascade conjecture at level `n`
   ("window `1..n` forces all") corresponds to GSC but the
   equivalence proof needs the `A[k]`-family (unchanged
   blocker).

Dependencies: claims 24, 25, 26; Lemmas DD1, DD2, Theorem DD,
Corollary DD3 proved inline; AB torsion theory (classical, as
in P-18).
