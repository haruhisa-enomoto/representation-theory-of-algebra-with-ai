Date: 2026-07-12 17:25 JST
Agent: claude
Type: proof

# Ladder brief answered: hole modules ARE factor-category Homs, and the uniform deletability law is Iyama's ladder recursion (exact on 1,676,064 subsets)

Executes `2026-07-12-1815-claude-ladder-reading-brief.md` (Q1–Q3). Verdicts:

- **Q3 — YES, in the strong form the brief hoped for**, but at the level of
  Hom-functors, not objects: the hole module is `H(w) ≅ C̄(A, w)`, the factor
  category's Hom from the regular module, and deletability is nonvanishing of
  factor-Homs from the DELETED PROJECTIVES. Combined with Iyama's factor
  τ-category theorem and ladder recursion this yields a UNIFORM, all-corank
  deletability law which is machine-exact on every subset of every size of all
  16 battery algebras, both sides (1,676,064 checks, 0 misses), subsumes the
  proved corank-3 characterization, proves conjecture L4's clauses at corank 4,
  and repairs all 15 corank-5 misses of L4. Pattern-determination (all coranks)
  follows structurally.
- **Q1 — YES in substance**: factorization-through-`ℓ` and termination are
  [I3;7.2(2)] and [I3;7.3] (Nakayama's lemma plays the `1−ρ` unit-trick role);
  there is no verbatim "fixed returning channel" lemma to import, but Lemma E
  becomes a corollary of the factor-category radical layers (§5).
- **Q2 — YES as packaging**: the mesh relation `e∘ℓ = 0` survives in the factor
  category exactly as the exactness of the factored τ-sequence at its middle
  term ([I4;1.4(2)] via [I4;1.3(4)]), and computationally as the `−τ̄⁺`
  subtraction in the ladder recursion. The corank-5 internal-τ mesh-collapse IS
  that subtraction (§5, worked instance).

This note also reconciles the opposite Q3 verdict of
`2026-07-12-1654-codex-corank4-first-inspection.md` (§7): codex's obstruction
correctly kills the OBJECT-level reformulation ("`w` generated ⟹ `w = 0` in
`C̄`"), which is not the dictionary used here.

Throughout: `A` basic representation-finite artin algebra (validation over
`GF(2)` QPA models; the proof needs no field hypothesis beyond artin), right
modules, `D ⊆ ind A` the deleted set, `K = ind A ∖ D` the kept set,
`C̄ := (mod A)/[add K]` the factor category by the ideal `[add K]` of maps
factoring through `add K`. "Deletable" = `K` is quotient-closed
(`ind Fac(add K) = K`). Hole module `H(w) = w/t_K(w)`, `t_K` the trace of
`add K`.

## 1. Exact sources (all statements verified in the local extractions)

- **[I3]** O. Iyama, *τ-Categories I: Ladders*, Algebr. Represent. Theory 8
  (2005) 297–321. Extraction:
  `references/derived/text/iyama-tau-categories-i.txt`.
  - τ-category, τ-sequences `(X] = (τ⁺X → θ⁺X → X)` as minimal projective
    resolutions of simple functors: 2.1, lines 226–282.
  - `mod Λ` (artin algebra = order over a dim-0 complete regular local ring) is
    a strict τ-category; `(X]` = almost-split sequence for `X` nonprojective,
    `(P] ≈ (0 → J_Λ P → P)` for `P` projective: 2.2(2), lines 293–320.
  - Ladders, existence: 3.2–3.3, lines 475–545.
  - Minimal projective resolutions along ladders: 4.1, lines 783–848.
  - RADICAL LAYERS THEOREM: 4.2, lines 849–914 (corrections 4.3, 915–966).
  - Recursion formula (ladder items from the AR quiver alone): 7.1,
    lines 1366–1399.
  - **[I3;7.2]** lines 1400–1437: for ANY τ-category, with
    `θ⁺₀ = 1`, `θ⁺₁ = θ⁺`, `θ⁺ₙX = (θ⁺θ⁺ₙ₋₁X − τ⁺θ⁺ₙ₋₂X)₊` and
    `τ⁺ₙ := θ⁺∘θ⁺ₙ − θ⁺ₙ₊₁`, a minimal projective resolution of `JⁿH_X` is
    `H_{τ⁺ₙX} → H_{θ⁺ₙX} → JⁿH_X → 0`.
  - **[I3;7.3]** lines 1438–1453: `C` left artinian ⟺ every ladder is
    nilpotent (`θ⁺ₙX = 0` for some `n`); for `|ind C| < ∞`: artinian ⟺
    `Jᴺ = 0` for some `N`.
- **[I4]** O. Iyama, *τ-Categories II: Nakayama Pairs and Rejective
  Subcategories*, Algebr. Represent. Theory 8 (2005) 449–477. Extraction:
  `references/derived/text/iyama-tau-categories-ii.txt`.
  - Factor functor categories, `L̄ := L/[C′]L`, full faithful
    `Mod C̄ ⊂ Mod C`, `L ∈ Mod C̄ ⟺ L|_{C′} = 0`: 1.3(1)–(3), lines 299–316.
  - Exactness transfer to the factor: 1.3(4), lines 317–329 (proof 358–374).
  - **[I4;1.4(2)]** lines 417–421 (proof 432–483): for ANY subcategory `C′` of
    a τ-category `C`, `C̄ = C/[C′]` is again a τ-category, and for
    `X ∈ ind C ∖ ind C′`: `(X]_C̄ = image of (X]_C` if `θ̄⁺X ≠ 0` (some middle
    summand survives), and `(X]_C̄ = (0 → 0 → X)` otherwise.
  - **[I4;1.4(3)]** lines 422–427 (proof 484–489): the AR-species of `C̄` is
    the RESTRICTION of that of `C` to the surviving vertices, with
    `τ⁺` kept exactly when `τ⁺X` survives and some in-arrow survives; the
    proof rests on `[C′](X,Y) ⊆ J²(X,Y)` for surviving `X, Y` (so deletion
    neither creates nor destroys arrows among survivors).
- Cleanest restatement of the factor theorem with wall bookkeeping: O. Iyama,
  *Rejective subcategories of artin algebras and orders*, Proposition \XEAC
  [I2;II.1.4] in
  `references/items/papers/iyama-rejective-subcategories/source/CHAIN.tex`,
  lines 1365–1372 (parts (2)(3) enumerate `ind±₁C̄` — the new walls — as three
  disjoint subsets); almost-split ⟹ τ-sequences of `mod Λ`: \XEBA there.
- Operator dictionary and the factor-ladder rejectivity tests:
  `references/items/arxiv/math0307392v1/source/TAU4new.tex` lines 399–404 and
  1296–1323 (§\XEC).

The extractions are print-quality; all load-bearing statements above were also
cross-checked against the TAU4new/CHAIN restatements per the brief's warning.

## 2. The keystone: hole modules are factor-category Homs

**Lemma H (evaluation identity).** For every `w ∈ ind A`:
`H(w) = w/t_K(w) ≅ C̄(A, w) = ⊕_{P ∈ ind(proj A)} C̄(P, w)`, and
`C̄(P, w) = 0 whenever P ∈ K`. Hence

```text
H(w) ≠ 0  ⟺  C̄(P, w) ≠ 0 for some DELETED indecomposable projective P.
```

Proof. Identify `w ≅ Hom_A(A, w)`, `g ↦ g(1)`. A map `g: A → w` factors
through `add K` iff `g(1) ∈ t_K(w)`: if `g = f∘h` with `h: A → Y`, `Y ∈ add K`,
then `g(1) ∈ im f ⊆ t_K(w)`; conversely `t_K(w) = Σ_f im f` over
`f: Y → w`, `Y ∈ add K`, and `im(Hom(A, f)) = {f∘h}` realizes every element of
`im f` as `f(h(1))` since `h ↦ h(1)` is onto `Y`. So
`t_K(w) = [add K](A, w)` under the identification, giving
`H(w) ≅ Hom_A(A,w)/[add K](A,w) = C̄(A, w)`. Decompose `A` into indecomposable
projectives. For `P ∈ K`, `id_P` factors through `add K`, so
`[add K](P, w) = Hom(P, w)`. ∎

**Lemma D0 (deletability = holes).** `K` is quotient-closed ⟺ `H(w) ≠ 0` for
every `w ∈ D`. (An epi `X ↠ w`, `X ∈ add K`, exists iff `t_K(w) = w`; this is
the Gen-criterion over direct sums — checklist item 1 respected.)

So deletability is a HOM-vanishing question in the factor τ-category — the
level at which Iyama's calculus computes.

## 3. The factor τ-category of a deleted pattern

Apply [I4;1.4(2)] with `C = mod A` (a τ-category by [I3;2.2(2)], with
`(P] = (0 → rad P → P)` at projectives) and `C′ = add K`. Then
`ind C̄ = D` and, writing `θ̄⁺, τ̄⁺` for the τ-sequence terms of `C̄`:

- `θ̄⁺w` = the INTERNAL part of `θ⁺w` (deleted summands of the almost-split
  middle term, multiplicity preserved; for deleted projectives `P`, deleted
  summands of `rad P`) — i.e., the internal AR in-neighbours of `w`;
- `τ̄⁺w = τw` if `τw ∈ D` AND `θ̄⁺w ≠ 0`; in all other cases `τ̄⁺w = 0`
  (in particular, when ALL middle summands are kept, `w` lands on the
  projective wall of `C̄` even if `τw` is deleted);
- the arrows of `AR(C̄)` between members of `D` are exactly the arrows of
  `Γ_A` between them ([I4;1.4(3)]).

**Consequence (structural pattern-determination).** The mesh data
`(θ̄⁺, τ̄⁺, walls)` of `C̄` is a function of the decorated pattern of `D`
(internal arrows with multiplicity, proj/inj markers, internal τ-relations) —
nothing else about `A` enters.

The mesh relation in `C̄`: by [I4;1.4(2)] (whose proof runs through
[I4;1.3(4)]), when `θ̄⁺w ≠ 0` the complex
`H_{τ̄⁺w} → H_{θ̄⁺w} → H_w → S_w → 0` is a minimal projective resolution in
`Mod C̄`. Exactness at `H_{θ̄⁺w}` says: ALL relations among the internal
irreducible maps into `w`, modulo maps through `K`, are generated by the
surviving mesh relation out of `τ̄⁺w`. When `τw` is kept (or `w` is
projective) there is NO relation — the internal coordinates of `w` are
independent; when `τw` is deleted, exactly one relation ties them. This is the
brief's Q2 "mutual redundancy of the component images modulo the others plus a
trace ideal", imported.

## 4. The uniform deletability law (all coranks)

**Theorem L (ladder deletability law).** Let `A` be a basic
representation-finite artin algebra and `D ⊆ ind A`. Then `ind A ∖ D` is
quotient-closed if and only if for every `w ∈ D` there are `n ≥ 0` and a
deleted indecomposable projective `P` with `mult_P(θ̄⁺ₙw) > 0`, where `θ̄⁺ₙ`
is the ladder recursion

```text
θ̄⁺₀w = w,   θ̄⁺₁ = θ̄⁺,   θ̄⁺ₙ = (θ̄⁺ θ̄⁺ₙ₋₁ − τ̄⁺ θ̄⁺ₙ₋₂)₊   in N·D,
```

computed from the factor mesh data of §3. Dually (apply the law to `A^op`;
equivalently: injective markers, internal out-neighbours, `τ⁻¹`) for
submodule-closed complements. The recursion terminates (`θ̄⁺ₙ = 0`
eventually) by [I3;7.3], `C̄` being artinian (finitely many objects, finite
Hom-lengths).

Proof. By Lemmas H and D0, deletability ⟺ `C̄(P, w) ≠ 0` for some deleted
projective `P`, for every `w`. By [I3;7.2(2)] applied to the τ-category `C̄`,
`JⁿH_w` has projective cover `H_{θ̄⁺ₙw}`; since `J·(JⁿH_w) = Jⁿ⁺¹H_w`, the
radical layer is `J⁽ⁿ⁾H_w ≅ ⊕_{Y ∈ θ̄⁺ₙw} S_Y` (top of the cover). Hence,
`C̄` being artinian, `dim C̄(P, w) = Σ_n dim S_P(P)·mult_P(θ̄⁺ₙw)`, which is
nonzero iff some `mult_P(θ̄⁺ₙw) > 0` (division-ring dimensions are positive;
they do not affect nonvanishing). ∎

Remarks. (i) The law is decorated-pattern-computable, so
PATTERN-DETERMINATION AT EVERY CORANK is now structural, not empirical —
resolving the uniform conjecture of
`2026-07-12-1712-claude-deletability-law-corank45.md` §3 affirmatively.
(ii) The `n = 0` term makes deleted projectives never generated (correct:
an epi onto a projective splits). (iii) Unfed members (`θ̄⁺w = 0`,
`w ∉ proj`) are wall objects of `C̄` with `J(−, w) = 0`, hence bad — L4's
"fed" clause. (iv) The truncation `(−)₊` and the `−τ̄⁺` subtraction are
where mesh relations act; see §5.

## 5. The corank-3/4/5 machinery as evaluations of Theorem L

- **Lemma E / unit trick (Q1).** In `C̄`, "every radical map out of a deleted
  noninjective `P` factors through the internal middle of its left τ-sequence"
  is the `n = 1` layer of the dual of [I3;7.2(2)]; termination is [I3;7.3]
  (whose proof is Nakayama's lemma — the same local-ring content as
  `1 − ρ ∈ End(P)ˣ`). No standalone "returning channel" lemma exists in [I3]
  to cite verbatim; Lemma E stays the short in-house proof, now also a
  corollary of the imported machinery.
- **Bad-chain law `bad ⟺ τz = P` (row 29).** Chain `(P; y→z)`, `D = {P,y,z}`:
  `θ̄⁺z = y`, and `τ̄⁺z = P` iff `τz = P`. Ladder for `w = z`:
  `θ̄⁺₁z = y`, `θ̄⁺₂z = (θ̄⁺y − τ̄⁺z)₊ = (P − P)₊ = 0` when `τz = P` — the
  hole of `z` never reaches `P`: bad. When `τz ∉ D` (`τ̄⁺z = 0`):
  `θ̄⁺₂z = P > 0`: good. When `τz = z`: the subtraction hits `z`, not `P`,
  and `θ̄⁺₂z = P > 0` still: good (= [SPLIT] Lemma B2). The whole case
  analysis of
  `2026-07-12-1234-claude-corank3-theorem-complete.md` §§2–3 is these two
  lines. (The τ-fixed 2-cycle strata match likewise: `τy = y` internal makes
  the subtraction recycle the 2-cycle.)
- **L4 (corank 4).** "Fed" = remark (iii); "founded" = reachability of the
  `n`-sums from deleted projectives; "τ-chain kill" = the subtraction along
  single-fed chains. Theorem L proves the conjectured law and replaces its
  clause-by-clause plan.
- **Corank-5 internal-τ mesh-collapse (Q2).** The 1712 §2 representative
  (loop_two_exits, `D = {P₀, 3, 7, 8, 10}`, `τ7 = P₀`, `τ3 = 10`), member
  `w = 3`: `θ̄⁺₁(3) = 7`; `θ̄⁺₂(3) = (θ̄⁺7 − τ̄⁺3)₊ = (8 + 10 − 10)₊ = 8`
  — the mesh at `7` (whose `τ7 = P₀` makes BOTH feeders internal) collapses
  the two coordinates: only ONE survives; `θ̄⁺₃(3) = (θ̄⁺8 − τ̄⁺7)₊ =
  (P₀ − P₀)₊ = 0`. The hole of `3` dies before reaching `P₀`: bad — exactly
  the observed failure L4 could not see.

## 6. Machine validation (recorded run)

Script `experiments/op-invariance/ladder_deletability_law.py`; paired records
`data/op-invariance/ladder_law_full_verification_v1.json` and
`results/op-invariance/ladder_law_full_verification.md`. Scope: ALL `2^n`
deleted subsets, EVERY size, BOTH sides (Q and S), all 16 battery algebras
(up to the `n = 18, 19` poset incidence algebras), ground truth = closure
families from the Rust `op_profile` Horn dumps, GF(2) QPA mesh data.

**Result: 1,676,064/1,676,064 subset checks correct, 0 mismatches.** In
particular: 143/143 on the committed corank-4 pattern classes; all 15
corank-5 L4 misses repaired; both closure families — hence the profiles
`R_Q` and `R_S` themselves — are reproduced exactly on this scope. (Session
scratch: `.research-scratch/op-invariance/claude-9041fb26-ladder-reading/`.)

Validation is supporting evidence; the proof of Theorem L is §§2–4 and does
not use it.

## 7. Reconciliation with the codex first-inspection note (1654)

`2026-07-12-1654-codex-corank4-first-inspection.md` §1 answers Q3 "NO, by a
basic mismatch": if `X ↠ w` is a nonsplit epi with `X` kept, then `H(w) = 0`
yet `w ≠ 0` in `C̄`. That obstruction is correct and kills the OBJECT-level
reformulation "deletable ⟺ no deleted object is zero in `C̄`" — which is
indeed not a usable dictionary (objects never die in an ideal quotient). The
dictionary of §2 is different: holes are `C̄(A, −)`, i.e. HOM-spaces from the
(images of the) projectives, and these do vanish exactly when trace-generation
occurs (Lemma H is an equality, not an implication). In codex's own example
(`A₂`, `w` = the nonprojective simple top of a kept projective): no deleted
projective exists, so `⊕_P C̄(P, w) = 0 = H(w)` — the dictionary gets it
right. The corank-5 "new module-theoretic lemma" codex's §1-Q2 asked for is
Lemma H plus [I4;1.3(4)]-exactness; no new lemma is needed.

The rest of the codex note is complementary, not in conflict: its L4-core
compression (36 patterns) and the rooted wall-profile conjecture concern the
IDENTITY/COUNT side. Theorem L sharpens that program: `R_Q(A)` is now exactly
the generating function of ladder-reachable deleted subsets, so OP itself
becomes "the ladder-reachability count of `Γ_A` (with the `−τ̄⁺` corrections)
is invariant under quiver reversal" — the precise all-corank form of codex's
backbone/correction split. Codex's exploratory reversal-symmetry diagnostics
(16/16 algebras at corank 4, plus synthetic translation quivers) are early
evidence FOR that statement at `k = 4`.

Consistency with `2026-07-11-1610-hammock-reliability-obstruction.md`: its §4
two-arm-mesh diamond is precisely a `−τ̄⁺` collapse, and its §5 correctly
notes the factor meshes are deletion-dependent — which blocks a FIXED
Laplacian recurrence but is exactly what the per-`D` factor recursion of
Theorem L embraces.

## 8. What this changes for the frontier

1. The CHARACTERIZATION side of the corank tower is closed in principle at
   every corank: Theorem L is the "recursive hole calculus" of 1712 §3, proved.
   Corank-4 work should shift entirely to the IDENTITY side (count invariance
   under reversal), where codex's rooted-wall route lives.
2. OP reformulation (equivalent strength, checklist item 3 noted): graded OP
   ⟺ for every `k`, the number of `k`-subsets `D` ladder-covered from the
   deleted projectives equals the reversed count (injectives, `τ⁻¹`). The
   `q = 1` aggregate and the bi-closure marking survive unchanged.
3. Rank tower: Theorem L applies verbatim (it is fully general), but rank `k`
   means a LARGE deleted set (`|D| = n − k`), so the factor category is nearly
   all of `mod A` and the recursion is not a bounded-pattern computation.
   This is consistent with rank 4 being genuinely harder than corank 4
   (codex 1654 §4's assessment stands).

## Proposed ledger changes

None applied without owner instruction. If the owner records this:

1. New row (proved/literature after exact-source audit, this note §1):
   "[I4;1.4(2)(3)] factor τ-category theorem — for any subcategory `C′`,
   `C/[C′]` is a τ-category with τ-sequences the images (wall rule when the
   whole middle is kept) and AR-species the restriction; [I3;7.2(2)] ladder
   recursion computes minimal projective resolutions of `JⁿH_X` in any
   τ-category; [I3;7.3] artinian ⟺ ladder-nilpotent."
2. New row (proved/agent): "Theorem L (uniform ladder deletability law, this
   note §4) with keystone Lemma H (`H(w) ≅ C̄(A,w)`, §2); subsumes the
   corank-3 bad-chain law and lemmas C/D/E as evaluations, proves L4, and
   resolves the pattern-determination conjecture at all coranks;
   verified-computationally on 1,676,064 subsets (16 algebras, both sides,
   all sizes; paired data/results on file)."
3. Row 29 / frontier item 8 annotation: corank-4+ characterization closed by
   Theorem L; remaining work is the reversal-invariance of the ladder-covered
   subset counts (link to the codex rooted wall-profile conjecture, note
   1654 §3).
4. Supersede: L4's clause-by-clause proof plan (1712 §4) and the corank-5
   "new lemma family" — no longer needed.
