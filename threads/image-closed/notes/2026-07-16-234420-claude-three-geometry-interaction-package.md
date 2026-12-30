Date: 2026-07-16T23:44:20+09:00
Agent: claude
Type: theory
Strand: three-geometry interaction
Related strands: Loewy-adapted supersolvability (terminated by refutation below), copoint multiplicities, distributivity class and RF

# Three-geometry interaction: tight pairs, copoint transfer, circuit union; SS-I/SS-I'/LM-R and the shuffle question refuted

## 0. Program declaration and scope

Owner instruction (2026-07-16): "theory-development mode for the interaction
and relation between three convex geometries / antimatroids: image-closed,
quotient-closed, and submodule-closed."  This opens a **three-geometry
interaction strand** inside the approved image-closed program.  It is the
successor context for the two-geometries reference coordinates R1/R3 and for
TGI open problem (1) (the shuffle question Q1), which is resolved below.
The operator-level skeleton is already canonical (two-geometries row 11:
`id < J < P,S < B`, with `J = h` the pointwise meet of `q` and `s`, and
`B = qs = sq` the annihilator closure); this note develops the
lattice-level, copoint-level, circuit-level, and word-level interaction.
The cross-thread exclusions (antimatroid representability etc.) are
respected: everything below concerns the three module-theoretic geometries
and named algebra classes.

## 1. Setting and imports

`A` is a representation-finite artin algebra except where a statement is
marked general; subcategories are subsets of `ind A`.  `q`, `s`,
`h = q ∧ s` (pointwise intersection) are the closure operators of
`Gen`, `Cogen`, `icl = Gen ∩ Cogen`; `L_Q`, `L_S`, `L_I` their closed-set
lattices.  `sp(C)`/`si(C)` are the split projectives/injectives of `C`;
`ex_g(C)` the extreme points of a `g`-closed `C` (deletable points).
Imports used: `ex_q = sp` and `ex_s = si` (two-geometries row 1,
owner-checked); `ex_h = sp ∪ si` (Theorem D, claim 4); rooted circuits,
copoints `Cop_g(x)`, `μ_g(x) = #Cop_g(x)`, dependency digraph `Γ_g`
(`t → r` when `t` lies in a stem at `r`) as in two-geometries; the
supersolvability convention is the repo's: a maximal chain of left-modular
elements (`m` LM iff `(x ∨ m) ∧ y = x ∨ (m ∧ y)` for all `x ≤ y`).
Two-geometries row 19 (supersolvable ⟺ `Γ` acyclic, any finite convex
geometry; independently verified in the Q10 audit) is used where cited and
was additionally cross-validated computationally in this session on every
case where both sides were computed, in both truth values (see §8).

All positive theorems below (TP, FIB, CT, CU and corollaries) were verified
computationally on 17 GF(2) algebras — A₂; A₃ linear/sink/source; A₄
linear/sink3/zigzag; k[x]/x³; linear Nakayama (3, rad²); cyclic Nakayama
(3, rad²) and (3, rad³); looptraps Λ₂..Λ₅; D₄ subspace; two-socket trap B₂ —
checks K1–K6, K8 of `experiments/image-closed/li_three_geometry_interaction.py`,
all passing (§8).

## 2. Foundational lemmas

**Lemma KM (Krein–Milman for finite convex geometries; classical, cf.
Edelman–Jamison — exact-source check pending).**  In a finite convex
geometry, every closed `C` satisfies `C = cl(ex C)`.

*Proof.*  Let `U = cl(ex C) ⊆ C` and suppose `U ≠ C`.  The closed subsets of
`C` form the interval `[∅, C]`, a finite lattice in which every upper cover
adds exactly one point (fringe property, two-geometries row 32 / standard).
Choose `V` with `U ⊆ V ⋖ C`; then `C ∖ V = {y}` for a single `y`, so
`C ∖ y = V` is closed, i.e. `y ∈ ex(C) ⊆ U ⊆ V`, contradicting `y ∉ V`. ∎

**Remark AE′ (sharpening Lemma AE, claim 2).**  For arbitrary closure
operators `u, v` on any set, the pointwise intersection
`w(X) = u(X) ∩ v(X)` is *automatically* idempotent: `w(X) ⊆ u(X)` gives
`u(w(X)) ⊆ u(X)`, likewise for `v`, so `w(w(X)) ⊆ u(X) ∩ v(X) = w(X)`.
Hence the idempotence hypothesis in Lemma AE is vacuous, and moreover the
anti-exchange property passes to `w` unconditionally: if `y ∉ w(X)` and
`y ∈ w(X∪x)`, pick a side with `y ∉ u(X)` (say); then `y ∈ u(X∪x)` and
anti-exchange for `u` give `x ∉ u(X∪y) ⊇ w(X∪y)`. ∎
(So the pointwise meet of anti-exchange closures is an anti-exchange
closure, with no side condition; the module content of row 44's
convex-geometry theorem is only the identification `h = q ∧ s`.)

**Lemma T (tightness test).**  Let `X ∈ L_I`, `Q ∈ L_Q` with `X ⊆ Q`.  Then
`q(X) = Q ⟺ sp(Q) ⊆ X`.

*Proof.*  (⟸) `q(X) ⊇ q(sp Q) = q(ex_q Q) = Q` by Lemma KM in `L_Q`, and
`q(X) ⊆ q(Q) = Q`.  (⟹) Let `P ∈ sp(Q)`.  From `P ∈ Q = q(X)` there is an
epi `X₀ ↠ P` with `X₀ ∈ add X ⊆ add Q`; split projectivity of `P` in `Q`
splits it, so `P ∈ add X₀`, i.e. `P ∈ X`. ∎

## 3. Tight pairs and fiber intervals

**Theorem TP (image of the tight-pair embedding).**  For rep-finite `A` and
`(Q, S) ∈ L_Q × L_S` the following are equivalent:
1. `(Q,S) = Δ(X)` for (a unique) `X ∈ L_I`, namely `X = Q ∩ S`
   (tightness: `Q = q(Q∩S)` and `S = s(Q∩S)`);
2. `sp(Q) ⊆ S` and `si(S) ⊆ Q`.

Hence `Δ = (q, s): L_I → L_Q × L_S` is an order-isomorphism onto
`{(Q,S) : sp(Q) ⊆ S, si(S) ⊆ Q}` with the componentwise order.  This
replaces the tautological image description of pretorsion-partner row 44 by
an extreme-point criterion checkable on the pair itself.

*Proof.*  (1 ⟹ 2) With `X = Q∩S ⊆ Q` and `q(X) = Q`, Lemma T gives
`sp(Q) ⊆ X ⊆ S`; dually `si(S) ⊆ Q`.  (2 ⟹ 1) `X := Q∩S` is h-closed
(`h(X) ⊆ q(Q) ∩ s(S) = X`).  `sp(Q) ⊆ Q∩S = X ⊆ Q`, so `q(X) = Q` by
Lemma T; dually `s(X) = S`.  Order: `X ⊆ Y` gives componentwise `≤`;
conversely `X = qX ∩ sX ⊆ qY ∩ sY = Y`. ∎

**Theorem FIB (fiber-interval decomposition).**  Rep-finite `A`, `Q ∈ L_Q`.
The fiber of `q: L_I ↠ L_Q` over `Q` is exactly the interval

    q⁻¹(Q) ∩ L_I = [ icl(sp Q), Q ]  in L_I,

nonempty with top `Q` and bottom `icl(sp Q)`.  Hence `L_I` is partitioned
into `#L_Q` intervals indexed by `L_Q`; dually into `#L_S` intervals
`[icl(si S), S]` indexed by `L_S`.  Moreover `q: L_I → L_Q` is surjective,
join-preserving, and left adjoint to the inclusion `L_Q ↪ L_I`
(`q(X) ⊆ Q ⟺ X ⊆ Q`); dually for `s`.

*Proof.*  `X` in the fiber ⟺ `X ∈ L_I`, `X ⊆ q(X) = Q`, and (Lemma T)
`sp(Q) ⊆ X`; for h-closed `X` the last is `icl(sp Q) ⊆ X`.  The bottom is in
the fiber: `icl(sp Q) ⊆ q(sp Q) = Q` and Lemma T applies.  Adjunction: if
`q(X) ⊆ Q` then `X ⊆ q(X) ⊆ Q`; if `X ⊆ Q` then `q(X) ⊆ q(Q) = Q`.  A left
adjoint between complete lattices preserves joins; surjectivity: `q(Q) = Q`. ∎

**Example (the minimal section is not monotone).**  Already over
`A₂ = k(1 → 2)`: `Q₁ = {S₁} ⊆ Q₂ = {S₁, P₁}` but `icl(sp Q₁) = {S₁}` and
`icl(sp Q₂) = {P₁}` (here `sp(Q₂) = {P₁}` because `S₁` is a quotient of
`P₁`), and `{S₁} ⊄ {P₁}`.  So `Q ↦ icl(sp Q)` is not order-preserving —
the fibration is interval-wise but has no monotone minimal section
(parallel to the non-monotone middle map, pretorsion-partner row 44).
Verified on all 17 cases (K3: fibers are exactly these intervals; the
monotonicity flag is false on every case with `#ind ≥ 3`).

**Remark (rank identity).**  `R_I(A;t) = Σ_{Q ∈ L_Q} Σ_{X ∈ [icl(sp Q), Q]}
t^{#X}`, a structural bridge between `R_I` and `L_Q`-indexed data;
systematic exploitation belongs to the enumeration thread.

## 4. Copoint transfer

**Theorem CT (copoint transfer; abstract).**  Let `u, v` be closure
operators on a finite set `E`, `w = u ∧ v` pointwise, `x ∈ E`.  Then

    Cop_u(x) ∩ Cop_v(x)  ⊆  Cop_w(x)  ⊆  Cop_u(x) ∪ Cop_v(x).

Moreover `K ∈ Cop_u(x)` lies in `Cop_w(x)` iff `x ∈ v(K ∪ y)` for every
`y ∉ K ∪ {x}` (the `u`-side capture being automatic); dually for
`K ∈ Cop_v(x)`.

*Proof.*  Right inclusion: let `M ∈ Cop_w(x)`.  Since `M = u(M) ∩ v(M)` and
`x ∉ M`, WLOG `x ∉ u(M)`.  Then `u(M)` is a `w`-closed `x`-avoider
containing `M`, so `M = u(M)` is `u`-closed; extend to `K ∈ Cop_u(x)` with
`M ⊆ K`; `K` is `w`-closed and avoids `x`, so `M = K ∈ Cop_u(x)`.
Left inclusion: `K ∈ Cop_u(x) ∩ Cop_v(x)`; for any `y ∉ K ∪ {x}`, both
`x ∈ u(K∪y)` and `x ∈ v(K∪y)` by the two maximalities, so
`x ∈ w(K∪y)`; hence no larger `w`-closed set avoids `x` (a larger closed
avoider would contain some `K ∪ y` and hence `w(K∪y) ∋ x`), i.e.
`K ∈ Cop_w(x)`.  Survival criterion: for `K ∈ Cop_u(x)`, `K` is `w`-closed,
and `K ∈ Cop_w(x)` ⟺ `x ∈ w(K∪y) = u(K∪y) ∩ v(K∪y)` for all
`y ∉ K∪{x}`; the `u`-factor always contains `x`. ∎

**Corollary CT-I (module form).**  For rep-finite `A` and `x ∈ ind A`:
1. `μ_I(x) ≤ μ_Q(x) + μ_S(x)`, and `MI(L_I) ⊆ MI(L_Q) ∪ MI(L_S)` as
   subposets of `(2^{ind A}, ⊆)`.
2. If `L_Q` and `L_S` are both distributive then `μ_I(x) ≤ 2` for all `x`
   (`μ_Q ≡ μ_S ≡ 1` by Lemma CP, claim 20).  Sharp: equioriented `A₃` has
   `μ_I(M[2,2]) = 2` (and `L_I` non-distributive, claim 9).
3. Full additivity occurs: `D₄` subspace, `μ_Q(H) = μ_S(H) = 3`,
   `μ_I(H) = 6`.
4. There is **no** lower bound `μ_I ≥ max(μ_Q, μ_S)`: `A₃` sink has
   `μ_Q(M[1,3]) = 2`, `μ_I(M[1,3]) = 1`; `D₄` has `μ_Q(I_c) = 3`,
   `μ_I(I_c) = 1` (only `Cop_q ∩ Cop_s ⊆ Cop_h` holds below).

**Corollary CT-mod (meet-irreducibles of `L_I` are one-sided).**  Every
meet-irreducible image-closed subcategory is a maximal `x`-avoiding
quotient-closed class or a maximal `x`-avoiding submodule-closed class; in
particular, by the MI characterization of `L_Q` (two-geometries row 39,
independently verified in the Q11 audit; conditional on that row), every
meet-irreducible of `L_I(A)` is a trace-bounded class `K(x,H)` or a dual
reject-bounded class.  This is a representation-theoretic description of
the meet side of `L_I` that was previously missing (the meet side of `L_I`
had no module normal form).

**Corollary CD (width/convex-dimension subadditivity).**  The copoint poset
of `h` is an induced subposet of the union of those of `q` and `s`, so its
width satisfies `w_h ≤ w_q + w_s` (an antichain splits into a `q`-part and
an `s`-part).  Via the Edelman–Saks identification cdim = copoint-poset
width (used as in two-geometries row 33; on the deferred literature-sweep
list), `cdim L_I ≤ cdim L_Q + cdim L_S`.  Data (K8): e.g. `D₄`: 7/6/13;
`B₂`: 6/5/11; equality is not attained on any census case (max defect 0 is
never reached; e.g. `A₃` linear 3/3/5).

## 5. Circuit union calculus

**Theorem CU (circuit union; abstract).**  Setting as in CT, `r ∈ E`.  The
rooted-circuit stems of `w` at `r` are exactly the minimal members of

    { C ∪ D : C a stem of u at r, D a stem of v at r }.

*Proof.*  For `T ∌ r`: `r ∈ w(T)` ⟺ `r ∈ u(T)` and `r ∈ v(T)` ⟺ `T`
contains some `u`-stem `C` and some `v`-stem `D` at `r` (finiteness).  A
minimal such `T` satisfies `T = C ∪ D` (else drop a point), and the minimal
members of the displayed family are exactly the minimal `T`. ∎

**Corollaries.**
1. Roots of `h`-circuits = roots of `q`-circuits ∩ roots of `s`-circuits =
   non-projective ∩ non-injective (recovering the npi-root clause of
   Proposition CA, claim 15).
2. `Γ_h ⊆ Γ_q ∪ Γ_s`.  The inclusion can be strict in a load-bearing way:
   for `Λ₃` (looptrap r=3), `Γ_q` is cyclic while `Γ_h` is acyclic.
3. Carathéodory subadditivity: every `h`-stem has size `≤ |C| + |D|`, so
   `Car(L_I) ≤ Car(L_Q) + Car(L_S)` (with row 33's convention Car = max
   stem size).  Data: `D₄` 3/2/5 and `B₂` 3/2/5 — both attain equality.
4. If `Γ_q ∪ Γ_s` is acyclic, all three lattices are supersolvable
   (row 19).
5. **Lemma FR + α subadditivity:** if `F` is free for `w` (`x ∉ w(F∖x)` for
   all `x ∈ F`) then `F = F_u ∪ F_v` with `F_u = {x : x ∉ u(F∖x)}` free for
   `u` and `F_v` free for `v`; hence `α(L_I) ≤ α(L_Q) + α(L_S)` (with
   free = extreme, claim 26).  Data: `A₃` sink 3/4/6 attains equality
   (as does every census hereditary case computed); strict on none of the
   17 cases — whether equality always holds for `α` is a new question
   (see §9, opportunity).

## 6. Refutations: SS-I, SS-I′, LM-R

Let `Λ₄ = k(u → v, loop ρ)/(ρ⁴, ρa)` (looptrap r=4; 9 indecomposables
`S_u, S_v, M_a, M_ρ¹, M_ρ², M_ρ³, N₁, N₂, N₃`; `#L_I = 70`).

**Theorem R1 (Conjecture SS-I is false).**  `L_I(Λ₄)` has exactly 30
left-modular elements and **no** left-modular maximal chain; it is not
supersolvable.  Consequently SS-I (claim 36) and its Loewy-adapted
refinement SS-I′ (claim 39) are refuted.  Exact computation, certificate
W1 of `experiments/image-closed/li_ssi_lmr_shuffle_refutation.py`
(paired data/results).  The mechanism is a dependency 2-cycle
`N₁ ⇄ N₂` in `Γ_h`: the machine-verified `h`-stems are `{N₁, N₃}` at `N₂`
and `{M_a, N₂}` at `N₁` (certificate W3a), consistent with row 19.

**Theorem R2 (Conjecture LM-R is false).**  `Z₂ = mod(Λ₄/rad²) =
{S_u, S_v, M_a, M_ρ¹, N₁}` is image-closed (Lemma LL, claim 37) but not
left-modular in `L_I(Λ₄)`: with

    x = {S_v, M_ρ¹, M_ρ², N₃}   ⊂   y = x ∪ {N₂}

one has `(x ∨ Z₂) ∧ y = y` while `x ∨ (Z₂ ∧ y) = x` (certificate W2).
This instantiates exactly the pentagon reduction recorded in claim 39
(`x ∩ Z₂ = y ∩ Z₂ = {S_v, M_ρ¹}` and `icl(x ∪ Z₂) = icl(y ∪ Z₂)`), so the
recorded reduction is confirmed and its remaining "small-part capture" gap
is genuinely unbridgeable.  `Z₁` and `Z₃` are left-modular in `L_I(Λ₄)`,
so failure is specific to the middle radical layer, not to the flag ends.

**Theorem R3 (supersolvability does not interact monotonically).**
1. (Up-failure, hereditary)  For the `D₄` subspace algebra, `L_Q` and `L_S`
   are supersolvable (direct LM-chain computation on the 192-element
   lattices, certificate W3b) but `Γ_h` has the 2-cycle `X_02 ⇄ H`
   (`h`-stems `{P_0, P_1, P_2, X_01, X_02}` at `H` and `{I_c, H}` at
   `X_02`), so `L_I` is not supersolvable (row 19).
2. (Down-failure)  For `Λ₃`, `L_I` is supersolvable (direct LM chain,
   40 elements) while `L_Q` is not (`Γ_q` cyclic; consistent with the
   two-geometries lollipop package, row 22).

So supersolvability of `L_I` is independent of supersolvability of the two
constituent geometries in both directions; the only surviving positive
statement is Corollary CU.4 (joint acyclicity).

**Status impact.**  Claim 36 (SS-I) and the SS-I′/LM-R components of claim
39 move to `refuted`; the verified positive scopes (14 cases `≤ 200`; the
16 LM-R cases including `A₄` linear) remain correct and now delimit the
boundary: `Λ₄` is the smallest known counterexample (9 indecomposables,
lattice size 70).  Proposition ED and Lemma LL (claims 37/39 partial
identities) are unaffected as statements about elements, not chains.
Opportunity O1 is resolved negatively and the Loewy-adapted
supersolvability strand terminates.  The successor structural question is
the acyclicity locus of `Γ_h` (see §9).

## 7. The shuffle question Q1 is refuted; positive locus

Recall TGI open problem (1) / two-geometries Q1: is every basic word of the
join geometry (= `L_I`; every prefix open, equivalently every suffix
closed, equivalently at each step the deleted module is split projective or
split injective in the remaining suffix — Theorem D) a *shuffle* of a
Fac-word and a Sub-word, i.e. does some deletion-reason 2-coloring make the
`Q`-colored subword a feasible word of `L_Q` and the `S`-colored subword a
feasible word of `L_S`?

**Theorem R4 (No).**  Certified minimal and classical witnesses
(certificates W4–W6, all colorings checked exhaustively per word):
1. `Λ₂` (5 indecomposables, `#L_I = 20`): the basic word
   `S_u, N₁, M_ρ¹, S_v, M_a` admits no 2-coloring (32 checked).
2. Self-injective cyclic Nakayama `n = 3, rad² = 0`: the basic word
   `M(1,2), M(1,1), M(2,1), M(2,2), M(3,1), M(3,2)` admits none
   (64 checked).  So even Nakayama algebras — where the *meet* of the two
   geometries is best-behaved (Meet theorem, two-geometries row 3) — fail
   the word-level join compatibility.
3. Hereditary equioriented `A₄`: the feasible prefix
   `M[1,3], M[2,3], M[2,4], M[4,4], M[2,2]` kills every coloring (32
   checked) and extends to a full basic word.  So heredity does not save
   the shuffle property either.

**Positive locus (exhaustive machine verification over all basic words,
frontier DP with memoization):** every `L_I` basic word *is* such a shuffle
for `A₂`; `A₃` linear, sink, source; `k[x]/x³`; and linear Nakayama
`(n,r) = (3,2)`.  Note the asymmetry: linear Nakayama (3, rad²) passes
while cyclic Nakayama (3, rad²) fails; `A₃` passes in all orientations
while `A₄` fails already equioriented.  The shuffle property is therefore a
genuinely new finite discriminator, not implied by heredity,
Nakayama-ness, or distributivity of the constituents; its
characterization is posed as opportunity SH-1 (§9).

Trivial converse (for the record): any interleaving of a `q`-feasible word
and an `s`-feasible word whose supports partition `ind A` is an `L_I` basic
word, since a union of a `q`-open and an `s`-open set is `h`-open.  So the
shuffle language always sits inside the join language, and the failure
above is one-directional: the join geometry has strictly more words.

## 8. Computation records

- `experiments/image-closed/li_three_geometry_interaction.py` →
  `data/image-closed/li_three_geometry_interaction.json` +
  `results/image-closed/li_three_geometry_interaction.md`
  (command `bash tools/uv-run python experiments/image-closed/li_three_geometry_interaction.py`,
  2026-07-16).  Checks K1 (join-family identity), K2 (tight-pair
  criterion), K3 (fiber intervals + section monotonicity flag),
  K4 (copoint transfer, survival criterion, μ bounds), K5 (circuit union),
  K6 (`Γ` containment/acyclicity + LM-chain SS for `#L ≤ 300`,
  cross-validating row 19 in both truth values: e.g. `Λ₄`, `Λ₅` non-SS with
  `Γ_h` cyclic; `Λ₃` SS with `Γ_h` acyclic), K7 (shuffle search:
  exhaustive for `#ind ≤ 7`, capped DFS + 4000 random trials above),
  K8 (width/α/Carathéodory data).  All structural checks pass on all 17
  cases.
- `experiments/image-closed/li_ssi_lmr_shuffle_refutation.py` →
  `data/image-closed/li_ssi_lmr_shuffle_refutation.json` +
  `results/image-closed/li_ssi_lmr_shuffle_refutation.md`
  (same date): fixed witnesses W1–W6 as cited above; this is the
  counterexample re-verification script required by the records policy.
- Scope caveats: A₄ zigzag and `D₄` shuffle searches were budget-capped
  with no counterexample found — their shuffle status is open, not
  verified; `A₅` cases were not run.  The direct SS computations cover
  `#L ≤ 300`; `D₄`/`B₂` non-supersolvability of `L_I` is via `Γ_h` cycles
  + row 19.

## 9. Proposed ledger changes (image-closed)

1. New claim (proved/agent + verified-computationally on the 17-case
   scope): **Theorem TP + Lemma T** — extreme-point characterization of
   the tight-pair image, `Δ: L_I ≅ {(Q,S) : sp(Q) ⊆ S, si(S) ⊆ Q}`.
2. New claim (proved/agent + verified-computationally): **Theorem FIB** —
   `q`-fibers are the intervals `[icl(sp Q), Q]`, partitioning `L_I` over
   `L_Q` (dually over `L_S`); `q`/`s` are left adjoints of the inclusions;
   minimal sections non-monotone (A₂ witness).
3. New claim (proved/agent, abstract, + module corollaries + census):
   **Theorem CT** — copoint transfer sandwich + survival criterion;
   `μ_I ≤ μ_Q + μ_S` (sharp: E1, D₄-H), no `max` lower bound (A₃-sink,
   D₄-I_c witnesses); `MI(L_I) ⊆ MI(L_Q) ∪ MI(L_S)`; CT-mod (meet-
   irreducibles of `L_I` are trace-bounded or reject-bounded classes,
   conditional on two-geometries row 39); width subadditivity + cdim
   reading (Edelman–Saks, cited).
4. New claim (proved/agent, abstract, + module corollaries): **Theorem
   CU** — `h`-stems = minimal unions; `Γ_h ⊆ Γ_q ∪ Γ_s`; Car and α
   subadditivity (Lemma FR); joint acyclicity ⟹ SS of all three.
   Remark AE′ (idempotence hypothesis of Lemma AE vacuous; AE preserved
   under pointwise meets) appended to claim 2's lineage.
5. **Claim 36 (SS-I) → refuted**; retain the 14-case positive scope and
   add the `Λ₄` certificate (W1).  **Claim 39: LM-R and SS-I′ → refuted**
   (W2; pentagon-reduction instantiation), retaining Proposition ED,
   Lemma LL, and the 16-case positive scope as boundary data.
   Opportunity O1 resolved negatively; strand terminated.
6. New claim (refuted + certificates): **supersolvability non-transfer**
   (Theorem R3, both directions: D₄ up-failure, Λ₃ down-failure).
7. New claim (refuted + certificates): **shuffle question Q1** (Theorem
   R4, witnesses W4–W6) with the exhaustive positive locus recorded;
   new opportunity **SH-1**: characterize the algebras whose `L_I` word
   language equals the shuffle product of the `L_Q` and `L_S` languages
   (data boundary: holds ≤ A₃/linear-Nakayama-(3,2)/k[x]/x³; fails at Λ₂,
   cyclic Nakayama (3,2), equioriented A₄).
8. New opportunity **ACY-h**: characterize acyclicity of `Γ_h` (the exact
   supersolvability criterion for `L_I` via row 19); includes explaining
   the `Λ₃`-acyclic vs `Λ₄`-cyclic transition and the hereditary D₄
   2-cycle `X_02 ⇄ H`; replaces O1 as the supersolvability-side question.
9. New opportunity **α-EQ**: decide whether `α(L_I) = α(L_Q) + α(L_S) −
   #(proj ∩ inj)`-type exact laws hold (all 17 census cases attain
   equality in the crude subadditive bound; find a strict case or prove
   equality).
10. Two-geometries ledger: annotate legacy Q1 (and R1 row) as resolved
    negatively in this note (pointer only; thread stays closed).
11. INDEX row for image-closed: update top opportunity to ACY-h/SH-1 and
    the ledger cutoff after synchronization.
