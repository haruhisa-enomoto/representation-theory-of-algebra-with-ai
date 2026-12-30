# Claim catalog curation before the 2026-10-07 compaction

Date: 2026-10-07T07:57:01+09:00
Agent: claude (refactor helper)
Type: canonical record curation and citation crosswalk; no new mathematical evidence

The owner asked to refactor threads whose ledgers or claim catalogs had grown
too long. This note records the curation of the thread's
[claim catalog](../CLAIMS.md) from 114 chronological entries to 78 entries.
No mathematical statement, evidence status or owner direction changes.
Removed text is preserved verbatim below; Git keeps the same history.

## Curation decisions

- Removed entries strictly subsumed by a stronger current claim: former 4
  (by the weak-Gorenstein equivalence), 10 (by the Auslander-type
  criterion), 20 (by the approximation and ordered-filtration criteria),
  25 and 26 (the `n=2` cases of the general torsionfree and gap forms),
  41 and 43 (by the weighted Euler-matrix claim), 49 (by the infinite-syzygy
  and total-acyclicity claims) and 79 (by the strongly-connected-block
  reduction).
- Removed former 9, whose hypothesis is empty by the top-Ext nonvanishing
  claim; the correction now lives in that claim's statement.
- Removed route checkpoints of the July chain and lock routes: former 27
  (part (a) survives in the tensor dictionary), 28, 29, 33, 37 and 39 (its
  non-necessity fact moves into the reachability criterion).
- Removed census milestones and computations inside regions already closed
  by theorems: former 42, 44, 45, 46, 74, 75, 76 and 77. Their results files
  and notes are unchanged.
- Merged small companion entries: 3 into 2, 6 into 5, 15 into 16, 19 into 18,
  14 into 101, and the trace-ideal facts of 30(a), 31(a), 32(a), 34, 35,
  36(a,b) and 38 into one entry. Former 48 was split between the
  syzygy-finite and local-algebra entries.
- Compacted the surviving entries: removed `Date:`, `Agent:` and `Type:`
  fields, proof sketches, census counts, audit verdicts on other papers,
  route-status remarks, implementation notes and computation subparts.
  Literature inputs moved from `Dependencies:` to `Status:` or `Evidence:`.
  Dependencies now name only current catalog claims or other threads'
  claims.
- The audit verdicts on Becerril arXiv:2602.00932 and
  Bazzoni--Cortés-Izurdiaga--Estrada arXiv:1704.06672, and the warnings that
  formal biduality and `℧`-splicing arguments prove too much, now appear as
  short corrections in the [ledger](../LEDGER.md).

Historical notes and results keep their original claim numbers. Use the
table below to resolve them.

## Old-to-current claim coordinates

| Former claim | Current claim | Where the content lives |
|---|---|---|
| 1 | 1 | CLAIMS.md claim 1 |
| 2 | 2 | CLAIMS.md claim 2 |
| 3 | 2 | CLAIMS.md claim 2 (merged into claim 2) |
| 4 | REMOVED | subsumed by claim 18 (b)(2)=>(1); note 2026-07-24-113211 Theorem F; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 5 | 3 | CLAIMS.md claim 3 |
| 6 | 3 | CLAIMS.md claim 3 (merged into claim 3) |
| 7 | 4 | CLAIMS.md claim 4 |
| 8 | 5 | CLAIMS.md claim 5 |
| 9 | REMOVED | vacuous hypothesis (see claim 6); note 2026-07-24-115811 Theorem N; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 10 | REMOVED | subsumed by claim 19 (a); Auslander-Reiten source check in note 2026-07-24-115811 sec. 4; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 11 | 6 | CLAIMS.md claim 6 |
| 12 | 7 | CLAIMS.md claim 7 |
| 13 | 8 | CLAIMS.md claim 8 |
| 14 | 65 | CLAIMS.md claim 65 (merged into claim 65 (with old 101)) |
| 15 | 9 | CLAIMS.md claim 9 (merged into claim 9) |
| 16 | 9 | CLAIMS.md claim 9 |
| 17 | 10 | CLAIMS.md claim 10 |
| 18 | 11 | CLAIMS.md claim 11 |
| 19 | 11 | CLAIMS.md claim 11 (merged into claim 11) |
| 20 | REMOVED | subsumed by claims 14 and 15; notes 2026-07-24-194101 and 2026-09-05-135033; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 21 | 12 | CLAIMS.md claim 12 |
| 22 | 13 | CLAIMS.md claim 13 |
| 23 | 14 | CLAIMS.md claim 14 |
| 24 | 15 | CLAIMS.md claim 15 |
| 25 | REMOVED | n=2 case of claim 34 (d) with claim 15; note 2026-07-24-202357; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 26 | REMOVED | n=2 case of claim 30 (e) / claim 18 (d); note 2026-07-24-203008; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 27 | REMOVED | (a) in claim 30 (a); chain route in note 2026-07-24-203602; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 28 | REMOVED | route checkpoint (chain trichotomy); note 2026-07-25-080317; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 29 | REMOVED | route checkpoint; (d) generalized by claim 28 (a); note 2026-07-25-081858; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 30 | 16 | CLAIMS.md claim 16 (part (a) in claim 16; parts (b),(c) in note 2026-07-25-082612 and curation note) |
| 31 | 16 | (a) in claim 16 (b); (b),(c) route material in note 2026-07-29-093745; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 32 | 16 | (a) in claim 16 (c); (b),(c) route/calibration in note 2026-07-29-095843 and results/gorenstein-symmetry-proof/trace-ideal-calibration-gf2-loewy4.md; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 33 | REMOVED | route checkpoint; note 2026-07-29-100907; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 34 | 16 | CLAIMS.md claim 16 (merged into claim 16) |
| 35 | 16 | CLAIMS.md claim 16 (merged into claim 16 (e)) |
| 36 | 16 | (a),(b) in claim 16; (c) route material in note 2026-07-29-102352; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 37 | REMOVED | route computation; note 2026-07-29-103623; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 38 | 16 | CLAIMS.md claim 16 (merged into claim 16 (d)) |
| 39 | REMOVED | route computation; non-necessity fact in claim 13; note 2026-07-29-110449; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 40 | 17 | CLAIMS.md claim 17 |
| 41 | REMOVED | subsumed by claim 36; note 2026-07-29-113351; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 42 | REMOVED | census computation; note 2026-07-29-113946; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 43 | REMOVED | subsumed by claim 36; note 2026-07-29-114234; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 44 | REMOVED | census milestone; note 2026-07-29-115856; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 45 | REMOVED | census milestone; note 2026-07-29-120311; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 46 | REMOVED | census milestone; note 2026-07-29-125744; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 47 | 18 | CLAIMS.md claim 18 |
| 48 | 27,40 | (a) in claim 27 (b); (b) subsumed by claims 27 (c), 39 (d); (c) in claim 40 (c); note 2026-07-31-202648; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 49 | REMOVED | subsumed by claims 20 and 21; note 2026-07-31-204808; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 50 | 19 | CLAIMS.md claim 19 |
| 51 | 20 | CLAIMS.md claim 20 |
| 52 | 21 | CLAIMS.md claim 21 |
| 53 | 22 | CLAIMS.md claim 22 |
| 54 | 23 | CLAIMS.md claim 23 |
| 55 | 24 | CLAIMS.md claim 24 |
| 56 | 25 | CLAIMS.md claim 25 (parts (a)-(d) in claim 25 and claim 18 (b)(11)-(13); (e),(f) superseded by claim 26; full text in curation note) |
| 57 | 26 | CLAIMS.md claim 26 |
| 58 | 27 | CLAIMS.md claim 27 |
| 59 | 28 | CLAIMS.md claim 28 |
| 60 | 29 | CLAIMS.md claim 29 |
| 61 | 30 | CLAIMS.md claim 30 |
| 62 | 31 | CLAIMS.md claim 31 |
| 63 | 32 | CLAIMS.md claim 32 |
| 64 | 33 | CLAIMS.md claim 33 |
| 65 | 34 | CLAIMS.md claim 34 |
| 66 | 35 | CLAIMS.md claim 35 |
| 67 | 36 | CLAIMS.md claim 36 |
| 68 | 37 | CLAIMS.md claim 37 |
| 69 | 38 | CLAIMS.md claim 38 |
| 70 | 39 | CLAIMS.md claim 39 |
| 71 | 40 | CLAIMS.md claim 40 |
| 72 | 41 | CLAIMS.md claim 41 |
| 73 | 42 | CLAIMS.md claim 42 |
| 74 | REMOVED | computation inside a closed region (claims 27, 31); results p68-*; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 75 | REMOVED | computation inside a closed region; results p69-c8-on-rad3-gf2.md; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 76 | REMOVED | immediate corollary of claims 18 and 26 plus computation in a closed region; results p70-c9-finite-test-gf2.md; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 77 | REMOVED | scope audit and route checkpoint; note 2026-08-01-034246, results p71-loewy4-nonmonomial-gf2.md; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 78 | 43 | CLAIMS.md claim 43 |
| 79 | REMOVED | special case of claim 44 (a); note 2026-08-01-080924; verbatim in notes/2026-10-07-075701-claim-catalog-curation.md |
| 80 | 44 | CLAIMS.md claim 44 |
| 81 | 45 | CLAIMS.md claim 45 |
| 82 | 46 | CLAIMS.md claim 46 |
| 83 | 47 | CLAIMS.md claim 47 |
| 84 | 48 | CLAIMS.md claim 48 |
| 85 | 49 | CLAIMS.md claim 49 |
| 86 | 50 | CLAIMS.md claim 50 |
| 87 | 51 | CLAIMS.md claim 51 |
| 88 | 52 | CLAIMS.md claim 52 |
| 89 | 53 | CLAIMS.md claim 53 |
| 90 | 54 | CLAIMS.md claim 54 |
| 91 | 55 | CLAIMS.md claim 55 |
| 92 | 56 | CLAIMS.md claim 56 |
| 93 | 57 | CLAIMS.md claim 57 |
| 94 | 58 | CLAIMS.md claim 58 |
| 95 | 59 | CLAIMS.md claim 59 |
| 96 | 60 | CLAIMS.md claim 60 |
| 97 | 61 | CLAIMS.md claim 61 |
| 98 | 62 | CLAIMS.md claim 62 |
| 99 | 63 | CLAIMS.md claim 63 |
| 100 | 64 | CLAIMS.md claim 64 |
| 101 | 65 | CLAIMS.md claim 65 |
| 102 | 66 | CLAIMS.md claim 66 |
| 103 | 67 | CLAIMS.md claim 67 |
| 104 | 68 | CLAIMS.md claim 68 |
| 105 | 69 | CLAIMS.md claim 69 |
| 106 | 70 | CLAIMS.md claim 70 |
| 107 | 71 | CLAIMS.md claim 71 |
| 108 | 72 | CLAIMS.md claim 72 |
| 109 | 73 | CLAIMS.md claim 73 |
| 110 | 74 | CLAIMS.md claim 74 |
| 111 | 75 | CLAIMS.md claim 75 |
| 112 | 76 | CLAIMS.md claim 76 |
| 113 | 77 | CLAIMS.md claim 77 |
| 114 | 78 | CLAIMS.md claim 78 |

## Removed and partly merged entries, verbatim

Each entry below is copied verbatim from the former catalog. Its links are
relative to the thread directory, as in the former `CLAIMS.md`. The table
above says where its content now lives.

<!-- former claim 4 -->

### 4. GSC holds for weakly Gorenstein algebras, per algebra and per side

Status: proved/agent

Statement: If `A` is left weakly Gorenstein (every
semi-Gorenstein-projective left module is Gorenstein-projective) and
`id(_A A) < ∞`, then `id(A_A) = id(_A A)`. Dually with sides swapped.
So one-sided weak Gorensteinness gives the matching direction of GSC
(left weak Gorensteinness handles the hypothesis `id(_A A) < ∞`), and
both sides give both directions. This is the per-algebra sharpening of census claim
[`homological-implications:29`](../homological-implications/CLAIMS.md)
(`WGSC => GSC`), with no left/right transfer conjecture involved.

Evidence:
- [`2026-07-24-113211-master-reduction-to-cogenerator-syzygy-depth.md`](notes/2026-07-24-113211-master-reduction-to-cogenerator-syzygy-depth.md)
  (Theorem F; Ringel--Zhang free move audited at
  arXiv:1808.01809v2 lines 2027-2033)

Dependencies: claim 2 (Lemmas A, B)
Date: 2026-07-24T11:32:11+09:00
Agent: claude
Type: proof

<!-- former claim 9 -->

### 9. Defect collapse: windowed Tachikawa vanishing forces the infinite side

Status: proved/agent (hypothesis unsatisfiable — see correction)

Correction (2026-07-24, stratum P-6): the implication is true but its
hypothesis is empty. Claim 11 (Theorem O) shows `id(_A A) = n >= 1`
already forces `Ext^n(D(A), A) ≠ 0`, so the window never vanishes.
Consequence (b) below — the counterexample signature — is dead: that
class is empty over every field, and the sibling-thread hunt line
based on it was retracted. Consequence (a) is strengthened by claim
11 (no Gorenstein hypothesis needed; vanishing pinned at degree `n`).

Statement: If `id(_A A) = n >= 1` and `Ext^i_A(D(A), A) = 0` for
`1 <= i <= n`, then `id(A_A) = ∞`. Consequences: (a) every Gorenstein
algebra of dimension `n >= 1` has `Ext^i(D(A), A) ≠ 0` for some
`i <= n`; (b) certified counterexample signature: any algebra with
`id(_A A) = n >= 1` and the window vanishing IS a GSC counterexample,
with no separate certification of the infinite side needed — a
finite-linear-algebra search target; (c) within the finite-`id`
regime, GSC implies the windowed form of Tachikawa's first
conjecture, and a finite-`id` TC1 counterexample would refute GSC.
Any proof of GSC must use the nonvanishing of the defect window as a
resource.

Evidence:
- [`2026-07-24-115811-ext1-form-defect-collapse-and-counterexample-signature.md`](notes/2026-07-24-115811-ext1-form-defect-collapse-and-counterexample-signature.md)
  (Theorem N; `A_2` consistency check)

Dependencies: claims 2, 5, 7, 8; Zaks equality
Date: 2026-07-24T11:58:11+09:00
Agent: claude
Type: proof

<!-- former claim 10 -->

### 10. GSC holds for algebras k-Gorenstein for all k

Status: proved/literature

Statement: If `A` is `k`-Gorenstein for all `k` (Auslander condition:
`pd I_j <= j` along the minimal injective resolution of `_A A`) and
`id(_A A) < ∞`, then `id(A_A) < ∞`. With the mirrored statement, GSC
holds for this class. Under `id(_A A) = n` the condition is the
finite list `pd I_j <= j`, `0 <= j <= n`.

Evidence:
- Auslander--Reiten, *k-Gorenstein algebras and syzygy modules*
  (derivative
  `references/derived/text/auslander-reiten-k-gorenstein-syzygy-1994.txt`,
  definition lines 84-108, application statement lines 55-83)
- Recorded in
  [`2026-07-24-115811-ext1-form-defect-collapse-and-counterexample-signature.md`](notes/2026-07-24-115811-ext1-form-defect-collapse-and-counterexample-signature.md)
  section 4

Dependencies: none (literature)
Date: 2026-07-24T11:58:11+09:00
Agent: claude
Type: literature

<!-- former claim 20 -->

### 20. Module form: GSC at n = 2 as a finite special preenvelope problem

Status: proved/agent

Statement: Let `id(_A A) = 2` and
`DA^⊥ := {M ∈ mod-A : Ext^{1,2}(DA, M) = 0}`. (a) GSC-direction
holds for `A` iff there is an exact sequence `0 → A → E → G → 0`
with `E ∈ DA^⊥` and `G[-1] ∈ ⊥V` (every truncation triangle for
the stalk `A` has this rotated-extension shape). (b) Given the
class `e ∈ Ext^1(G, A)`: `E ∈ DA^⊥` iff `e∘(-): Hom(DA, G) → γ^1`
is surjective, `e∘(-): Ext^1(DA, G) → γ^2` is bijective, and
`Ext^2(DA, G) = 0`. (c) Any finitely `{DA, ΩDA}`-filtered `G`
has `G[-1] ∈ ⊥V`; hence an exact sequence as in (a) with
filtered cokernel forces `id(A_A) < ∞`. (d) At `n = 1` the
analogous criterion holds for every algebra with `id(_A A) = 1`.

Evidence:
- [2026-09-05-135033](notes/2026-09-05-135033-cotilting-repair-and-finite-window-symmetry.md),
  Theorem 1 and the special-preenvelope and filtration consequences.
- [`2026-07-24-194101-module-form-of-the-one-triangle-and-filtered-criterion.md`](notes/2026-07-24-194101-module-form-of-the-one-triangle-and-filtered-criterion.md)
  (Lemma X0, Proposition X1, Lemma X2, Theorem X3, Corollary X4)

Dependencies: claims 11, 16, 18, 19
Date: 2026-07-24T19:41:01+09:00
Agent: claude
Type: proof

<!-- former claim 25 -->

### 25. Reflexive form: GSC at n = 2 in torsion-theory coordinates

Status: proved/agent

Statement: Let `id(_A A) = 2`, `Z_1 = E(A_A)/A`. The claim-25
list extends: `A` is Gorenstein iff any of: (7)
`Tor_1^A(Z_1, X) = 0` for all `X ∈ ⊥A`; (8) `X → I^0 ⊗_A X`
injective for all `X ∈ ⊥A`; (9) `\underline{Hom}(W, Z_1) = 0`
for every reflexive right module `W`; (10) `Ext^1(W, A) = 0` for
every reflexive right module `W`; (11) `Ext^2(C, A) = 0` for
every right `C` with reflexive syzygy. Key mechanisms:
`Tor_1(N, Tr W) ≅ \underline{Hom}(W, N)`; the Yoneda map
`κ ∘ (-): \underline{Hom}(W, Z_1) ≅ Ext^1(W, A)` for `W`
torsionless; reflexive = 2-torsionfree (Auslander–Bridger). The
witness classes pair off: `τ = D Tr` gives a stable bijection
{reflexive `W`} ↔ {non-injective `M ∈ DA^⊥`} with
`Ext^1(W, A) ≅ D Ext^1(Z_1, τW)` (AR duality re-derivation,
independent coherence check). A counterexample at `n = 2` is
exactly an `id(_A A) = 2` algebra with a reflexive `W`,
`Ext^1(W, A) ≠ 0`.

Evidence:
- [`2026-07-24-202357-reflexive-form-torsion-theory-coordinates.md`](notes/2026-07-24-202357-reflexive-form-torsion-theory-coordinates.md)
  (Lemmas CC0, CC1, CC2, Theorem CC, Corollary CC3)

Dependencies: claims 23, 24; Auslander–Bridger torsionfreeness,
AR duality (classical)
Date: 2026-07-24T20:23:57+09:00
Agent: claude
Type: proof

<!-- former claim 26 -->

### 26. Cascade form: GSC at n = 2 is a right-side no-gap statement

Status: proved/agent

Statement: Let `id(_A A) = 2` and
`⊥₂ = {Y ∈ mod-A : Ext^{1,2}(Y, A) = 0}`,
`⊥∞ = {Y : Ext^{≥1}(Y, A) = 0}`. TFAE: (1) `A` is Gorenstein;
(2) every `Y ∈ ⊥₂` has `Ext^3(Y, A) = 0`; (3) `⊥₂ = ⊥∞`.
Mechanisms: at `n = 2` every dual left module `Y*` lies in
`⊥A`-left (`Ext^i(Y*, A) ≅ Ext^{i+2}(Tr Y, A) = 0`, the
2-syzygy shift exactly clears the id-window — special to
`n = 2`); hence every reflexive right `W` is a genuine second
syzygy with `Ext^1(W, A) ≅ Ext^3(Tr(W*), A)`, and claim 25(10)
translates to the cascade; `Ω`-bootstrap upgrades one step to
all degrees. The left statement is automatic; a counterexample
at `n = 2` is exactly an algebra with `Y ∈ ⊥₂`,
`Ext^3(Y, A) ≠ 0`.

Evidence:
- [`2026-07-24-203008-cascade-form-window-two-forces-full-orthogonality.md`](notes/2026-07-24-203008-cascade-form-window-two-forces-full-orthogonality.md)
  (Lemmas DD1, DD2, Theorem DD, Corollary DD3)

Dependencies: claims 23, 24, 25
Date: 2026-07-24T20:30:08+09:00
Agent: claude
Type: proof

<!-- former claim 27 -->

### 27. Tor duality at id 2; the obstruction space is orthogonal

Status: proved/agent

Statement: Let `id(_A A) = 2`. (a) For every left module `X`
and `i ≥ 0`: `Ext^i_{left}(X, A) ≅ D Tor_i^A(D(A), X)`; hence
`⊥A`-left `= {X : Tor_{1,2}(D(A), X) = 0}` and left-`γ^2 ≅
D Tor_2(D(A), D(A))`. (b) For `Y ∈ ⊥₂` (right, reduced) with
`E := Ext^3(Y, A)`: `(Ω^3 Y)*` is fully orthogonal,
`E = coker(P_2* → (Ω^3 Y)*)`, `Ext^2_{left}(E, A) ≅
coker(can_{Ω^2 Y})`, and `Ext^1_{left}(E, A)` is a quotient of
`ker(can_{Ω^2 Y})`. (c) On the canonical witness of a
counterexample (`W` reflexive, `Y = Tr(W*)`, `Ω^2 Y ≅ W`):
`E = Ext^1(W, A)` lies in `⊥A`-left in all degrees —
`Tor_{1,2}(D(A), Ext^1(W, A)) = 0` — and `W_E := Tr(E)` is
again reflexive, giving the canonical chain
`W ↦ Tr(Ext^1(W, A)) ↦ ...` of reflexive modules on any
counterexample.

Evidence:
- [`2026-07-24-203602-tor-duality-witness-anatomy-canonical-chain.md`](notes/2026-07-24-203602-tor-duality-witness-anatomy-canonical-chain.md)
  (Theorem EE1, Proposition EE2, Theorem EE3)

Dependencies: claims 25, 26
Date: 2026-07-24T20:36:02+09:00
Agent: claude
Type: proof

<!-- former claim 28 -->

### 28. Chain dynamics: torsion descent and the terminal trichotomy

Status: proved/agent

Statement: Let `id(_A A) = 2`. (a) The canonical chain of claim
27 satisfies `E^{(k+1)} ≅ t(E^{(k)}) = ker(can)` and
`coker(can_{E^{(k)}}) ≅ Ext^2_{right}(W^{(k+1)}, A)`; dimensions
weakly descend, strictly until a terminal level, reached in
`< dim E^{(0)}` steps; terminals: `E` torsionless (stop) or
`E* = 0` (fixed point). (b) `𝒯 := {X left : Ext^{≥0}(X, A) = 0}
= {X : Tor_•(D(A), X) = 0}` satisfies two-out-of-three in short
exact sequences, meets torsionless in `0`, forces
`dim(T_1 ⊗ X) = dim(T_0 ⊗ X) + dim(T_2 ⊗ X)`, contains a simple
`S(v)` iff `v` is absent from `T_0, T_1, T_2`, and vanishes
whenever `id(A_A) < ∞`. (c) At a torsionless terminal: either
`E` is reflexive, or the coker jump spawns a new witness with
obstruction space `coker(can_E)`. (d) Trichotomy: every
counterexample carries (A) a reflexive obstruction space, or
(B) a nonzero RHom-dead obstruction space `E ∈ 𝒯`, or (C) an
infinite coker-jump recursion. GSC at `n = 2` ⟺ (A), (B), (C)
are all impossible.

Evidence:
- [`2026-07-25-080317-chain-dynamics-torsion-descent-and-the-terminal-trichotomy.md`](notes/2026-07-25-080317-chain-dynamics-torsion-descent-and-the-terminal-trichotomy.md)
  (Theorems FF1, FF2, FF, Propositions FF3, FF4)

Dependencies: claims 23, 24, 25, 26, 27
Date: 2026-07-25T08:03:17+09:00
Agent: claude
Type: proof

<!-- former claim 29 -->

### 29. Horns in classical coordinates: total reflexivity and SNC

Status: proved/agent

Statement: Let `id(_A A) = 2`. (a) `(Tr M)* ≅ Ω^2 M` (reduced
`M`, minimal presentation; no id needed); a right module is
totally reflexive iff reflexive and in `⊥∞` (the third
G-condition is free by claim 26's DD1). (b) A reflexive terminal
of the claim-29 process either spawns a new witness (its
transpose leaves `⊥∞`) or halts at a TOTALLY REFLEXIVE
transpose-pair `(E, Tr E)` with `E = Ext^1(W̃, A) ≠ 0`, grade
`0`. (c) A fixed-point terminal `E ∈ 𝒯` has `E** = 0`,
`pd E = ∞`, `ΩE` torsionless fully orthogonal, `Ext^2(Tr E, A)
= 0`, witness window `(0, 0, E, 0)` with gap at position 4, and
`Hom(E, S(v)) = 0` for every socle-support vertex `v`. (d)
`𝒯 = {grade = ∞}`: horn (B) is exactly a Strong Nakayama
(Colby–Fuller) violation; simple members are Generalized
Nakayama (Auslander–Reiten) violations; claim 28's FF3(5) is
SNC-left whenever `id(A_A) < ∞`. Refined trichotomy: each run
halts at (A*) grade-0 totally reflexive, freezes at (B*)
grade-∞ RHom-dead, or (C*) recurses forever; GSC at `n = 2` ⟺
all three impossible for every id-left-2 algebra.

Evidence:
- [`2026-07-25-081858-horns-in-classical-coordinates-total-reflexivity-and-snc.md`](notes/2026-07-25-081858-horns-in-classical-coordinates-total-reflexivity-and-snc.md)
  (Lemma GG1, Theorems GG2, GG3, GG, Proposition GG4)

Dependencies: claims 25, 26, 27, 28; literature-flagged:
Colby–Fuller SNC, Auslander–Reiten GNC (statements re-derived
or used as labels only; kills proved inline)
Date: 2026-07-25T08:18:58+09:00
Agent: claude
Type: proof

<!-- former claim 31 -->

### 31. Trace-idempotent dichotomy; RHom-dead layer transfer; deterministic run

Status: proved/agent

Statement: (a) (Basic `A`, id-free.) For a primitive idempotent
`e_v`: `e_v ∈ 𝔷 = tr_{E(A_A)}(A)` iff `e_v A` is injective; hence
`𝔷 ⊆ rad A` iff `A` has no projective-injective right module, and
`𝔷 + rad = rad + Σ_{P(v) inj} A e_v A`. On an algebra with no
right proj-injective, `r(𝔷) ⊇ soc(_A A) ≠ 0` — the HH3 route to
killing horn (A*) requires a projective-injective right module.
(b) (Any `id(_A A) = n < ∞`.) For `E ∈ 𝒯` (grade-`∞`):
`supp(top E) ∩ supp T_0 = ∅`, `Tor_j(DA, rad E) ≅
Tor_{j+1}(DA, top E) ≅ ⊕_v k^{a_v m_{j+1,v}}` for `0 ≤ j ≤ n-1`,
and `Tor_n(DA, rad E) = 0`; if `supp(top E) ⊆ V_dead :=
{v : m_{i,v} = 0 ∀i}` then `rad E ∈ 𝒯`. Dichotomy: `𝒯 ≠ 0` forces
`V_dead ≠ ∅` (simple GNC-left violations in `𝒯`) or a member with
top meeting `W_+ := (∪_{i≥1} supp T_i) \ supp T_0`. Constrains the
horn-(B)-type certificate at every `n`. (c) (`n = 2`.) The
claim-29/30 run is deterministic on isomorphism classes; over a
finite field every non-halting run is eventually periodic or has
unbounded obstruction dimensions — horn (C*) splits into (C*-per),
finitely certifiable per algebra, and (C*-∞).

Evidence:
- [`2026-07-29-093745-trace-idempotent-dichotomy-and-rhom-dead-layers.md`](notes/2026-07-29-093745-trace-idempotent-dichotomy-and-rhom-dead-layers.md)
  (Theorems II1, II2, II3, Propositions II2.1, II4)

Dependencies: claims 28, 29, 30
Date: 2026-07-29T09:37:45+09:00
Agent: claude
Type: proof

<!-- former claim 32 -->

### 32. Dominant dimension kills the trace annihilator; horn (A*) needs domdim 0

Status: proved/agent (part (c) verified-computationally, exact scope in
evidence)

Statement: (a) (Any f.d. algebra.) If `domdim(A_A) ≥ 1` then
`r(𝔷) = 0` for the trace ideal `𝔷 = tr_{E(A_A)}(A)` of claim 30.
Hence the proved chain `domdim(A_A) ≥ 1 ⟹ r(𝔷) = 0 ⟹ A has a
projective-injective right module` (second arrow by claim 31
II1(4)); converses open. (b) With claim 30 (HH3): no torsionless
chain terminal exists on an algebra with `domdim(A_A) ≥ 1`; at
`id(_A A) = 2`, a horn-(A*) counterexample must have
`domdim(A_A) = 0`. (c) Calibration: on all 142 certified
Gorenstein GF(2) Loewy-4 two-vertex algebras with `id ≥ 2`
(classes T 2, LL 6, LT 3, DD 106, 3T 25), all claim-32 checks
pass; `r(𝔷) = 0 ⟺ domdim(A_A) ≥ 1 ⟺ ∃ proj-injective` (exactly
4 algebras); every `id = 3` anchor has `Hom(E(A_A), A) = 0`, so
`𝔷 = 0`; `V_dead = ∅` throughout and `(supp T_0, W_+)` always
partitions the two vertices.

Evidence:
- [`2026-07-29-095843-dominant-dimension-annihilator-and-trace-calibration.md`](notes/2026-07-29-095843-dominant-dimension-annihilator-and-trace-calibration.md)
  (Theorem II5, Corollary II5.1; calibration section)
- [`results/gorenstein-symmetry-proof/trace-ideal-calibration-gf2-loewy4.md`](../../results/gorenstein-symmetry-proof/trace-ideal-calibration-gf2-loewy4.md)

Dependencies: claims 28, 29, 30, 31
Date: 2026-07-29T09:58:43+09:00
Agent: claude
Type: proof + computation

<!-- former claim 33 -->

### 33. Pure 1-cycle anatomy of the coker-jump recursion

Status: proved/agent

Statement: Let `id(_A A) = 2` and let `E` be a pure 1-cycle of the
claim-29 run (type-(a) terminal, `q(E) ≅ E` torsionless). Then:
`0 → E →^{can} E** → E → 0` is exact with `E**` torsionless fully
orthogonal; the snake of the canonical morphism of sequences gives
`0 → q(E) → q(E**) → q(E) → 0`; `can_E ∘ π` is a square-zero
endomorphism of `E**` with kernel = image `≅ E`; `𝔷E = 0`,
`𝔷²E** = 0`. The dual `F = E*` is a right-side 1-cycle with SPLIT
canonical sequence: `F** ≅ F ⊕ F`, `q(F) ≅ F` (so `[F]` is an
eigenvalue-2 eigenvector of `[X] ↦ [X**]`), and iterated duals
double in dimension. Every type-(a) terminal (periodic or not) has
`E* = Hom_Ā(E, r(𝔷))` and `supp(soc _A E) ⊆ supp(soc _A r(𝔷))`.
Pin: a right-side 1-cycle needs `dimvec(Tr F)` to meet `supp T₂`,
with `dim F ≤ Σ_{v ∈ supp T₂} m_{2,v} dim e_v(Tr F)`. Euler: any
fully orthogonal left `X` has `dim X* = ⟨m₀ − m₁ + m₂, dimvec X⟩`;
the cycle is arithmetically self-consistent — no dimension
contradiction; the kill remains open at the recorded pressure
points.

Evidence:
- [`2026-07-29-100907-pure-one-cycle-anatomy-of-the-coker-jump-recursion.md`](notes/2026-07-29-100907-pure-one-cycle-anatomy-of-the-coker-jump-recursion.md)
  (Lemmas II6, II7, II8, II10, Proposition II9)

Dependencies: claims 27, 28, 30, 31, 32
Date: 2026-07-29T10:09:07+09:00
Agent: claude
Type: proof

<!-- former claim 36 -->

### 36. The left trace kills the defect from the right; locked lines live in l(𝔷')

Status: proved/agent

Statement: Let `id(_A A) = 2`, `γ² ∈ Ext²(DA, A)`, `End(DA_A) ≅ A`
via `a ↦ a⋆ = D(ρ_a)`. (a) Every `z' ∈ 𝔷' = tr_{E(_A A)}(A)` has
`z'⋆` factoring through the projective `D(E(_A A))`, so
precomposition with `z'⋆` kills `Ext^{≥1}(DA, −)`; hence
`𝔷' ⊆ 𝔞 = r-ann_A(γ²)` and `γ²` is an `(A/𝔷, A/𝔷')`-bimodule
(left kill: claim 30(a); right kill: new). (b) Left mirror of
claims 34/31(a), proved directly: `l(𝔷') = 0 ⟺ E(_A A)
torsionless ⟺ E(_A A) projective ⟺ domdim(_A A) ≥ 1`, and
`e_v ∈ 𝔷'` iff `Ae_v` is injective. (c) On a counterexample the
locked socle line satisfies `U_S ⊆ l(𝔷') ∩ soc(_A A)`,
`U_S·e_v = 0` for every left proj-injective column, and the
reachable submodule has `R ⊇ (l(𝔷'))^⊥ ≅ D(A/l(𝔷'))`.

Evidence:
- [`2026-07-29-102352-left-trace-kills-defect-from-the-right.md`](notes/2026-07-29-102352-left-trace-kills-defect-from-the-right.md)
  (Theorems II12, II13, Corollary II13.1)

Dependencies: claims 1, 11, 22, 23, 30, 31, 34
Date: 2026-07-29T10:23:52+09:00
Agent: claude
Type: proof

<!-- former claim 37 -->

### 37. Fake weak locks exist: the 𝔷'-pins alone cannot kill the horns

Status: verified-computationally (exact scope below)

Statement: On all 9 certified Gorenstein `id = 2` anchors of the
GF(2) Loewy-4 two-vertex strata (LL 6, LT 3): the weak-lock space
`L = soc(_A A) ∩ l(𝔷') ∩ ⋂_{v ∈ 𝒫₀} ann_A(D(e_vA))` equals 0 on
the 4 domdim-2 anchors (`l(𝔷') = 0`, claim 36(b)) and equals the
FULL socle (dimension 4) on the 5 domdim-0 anchors, where moreover
`𝒫₀ = ∅` and `soc(_A A)·𝔷' = 0` identically (mechanism:
`u·h(1) = h(u)` and every `h : E(_A A) → A` kills
`soc E(_A A) = soc(_A A)` there). Hence claim 36's computable pins
have no separating power on the domdim-0 battlefield in this
stratum; route (i) requires the full `𝔞 = r-ann(γ²)` or the
witness origin. Also: `𝒫₀` can be empty on Gorenstein `id = 2`
algebras, and `dim 𝔷' = dim 𝔷` on all 9 anchors.

Evidence:
- [`2026-07-29-103623-fake-weak-locks-exist-on-gorenstein-anchors.md`](notes/2026-07-29-103623-fake-weak-locks-exist-on-gorenstein-anchors.md)
- probe: `experiments/gorenstein-symmetry-proof/probe-fake-locks-on-id2-gorenstein-anchors.py`

Dependencies: claims 22, 23, 31, 32, 36
Date: 2026-07-29T10:36:23+09:00
Agent: claude
Type: computation

<!-- former claim 39 -->

### 39. The reachability criterion is not necessary; full-strength fake locks exist

Status: verified-computationally (exact scope below)

Statement: On the 9 certified Gorenstein `id = 2` anchors of the
GF(2) Loewy-4 two-vertex strata: (a) two anchors (LL, domdim 0)
have `R ⊊ DA` (dim 2 of 10) with a full simple missing from
`top(DA/R)` — claim 22(b)'s converse is refuted; `R = DA` cannot
characterize Gorenstein at `id = 2`. (b) On those two anchors
`𝔞 = 𝔷'` exactly (dim 5), so `R = (l(𝔷'))^⊥` (claim 36) and the
TRUE lock space `soc(_A A) ∩ l(𝔞)` is the FULL socle (claim 38):
every recorded locked-line condition of claims 22(c)/24(d)/37 is
satisfied on a Gorenstein algebra — route (i) has no separating
power at any strength. (c) On the 3 LT domdim-0 anchors `𝔞` is a
maximal right ideal (dim 9 > dim 𝔷' = 4), the true lock is 0, and
`R = DA`: both `𝔞 = 𝔷'` and `𝔞 ⊋ 𝔷'` occur at domdim 0. (d) On
the 4 domdim-2 anchors `𝔞 = 𝔷'` (dim 8), lock 0, `R = DA`.
Correction flag recorded on claims 22(c)/24(d): at top-multiplicity
the locked simple must be read as `S ≤ top(DA/R)` (equivalently a
socle line of `D(DA/R) = R^⊥ = l(𝔞) ∩ ⋂ ann_A(D(P'))`), not as an
isotype absent from `top(R)`; proofs unchanged.

Evidence:
- [`2026-07-29-110449-reachability-criterion-not-necessary-full-strength-fake-locks.md`](notes/2026-07-29-110449-reachability-criterion-not-necessary-full-strength-fake-locks.md)
- program: `experiments/gorenstein-symmetry-proof/compute-defect-annihilator-and-reachability-id2-anchors.py`
- results summary: `results/gorenstein-symmetry-proof/defect-annihilator-reachability-id2.md`

Dependencies: claims 22, 23, 36, 37, 38
Date: 2026-07-29T11:04:49+09:00
Agent: claude
Type: computation

<!-- former claim 41 -->

### 41. The Euler chi-functional: Cartan-determined kill and pin for the RHom-dead horn

Status: proved (anchor values verified-computationally, exact scope below)

Statement: (Lemma II17) Let `id(_A A) = n < ∞` and
`χ(X) = Σ_{i=0}^{n} (−1)^i dim Ext^i(X, _A A)` for left modules `X`.
Then: (1) `χ` is additive on short exact sequences, so
`χ(X) = Σ_v m_v(X) χ(S_v)` with `m_v` the composition
multiplicities; (2) `Σ_v (dim e_v A e_w) χ(S_v) = dim e_w A` for
every `w` — `χ(S)` solves the left-Cartan integer system and is
Cartan-determined when `det C ≠ 0`; integer solvability of the
system is necessary for `id(_A A) < ∞`; (3) every RHom-dead
`X ∈ 𝒯` (claim 28) satisfies `Σ_v m_v(X) χ(S_v) = 0`; (4) if
`χ(S_v) > 0` for all `v` then `𝒯 = 0`: SNC-left holds and horn
(B*) is empty, with no Gorenstein hypothesis; (5) `χ(_A A) =
dim A > 0`, so the all-nonpositive case never occurs. Anchor
values (all 9 certified Gorenstein id-2 GF(2) Loewy-4 anchors,
three independent routes asserted equal): all 6 LL anchors have
`χ = (1, 1)` — (B*) numerically dead, first (B*)-exclusion not
through Gorensteinness; all 3 LT anchors have `χ = (3, −7)` —
mixed signs, so χ-positivity is NOT a consequence of
`id(_A A) = 2` (nor of domdim 0); there any `𝒯`-module is pinned
to composition vector `∝ (7, 3)`, dimension in `10ℤ`.

Evidence:
- [`2026-07-29-113351-euler-chi-vectors-and-the-numerical-kill-of-the-rhom-dead-horn.md`](notes/2026-07-29-113351-euler-chi-vectors-and-the-numerical-kill-of-the-rhom-dead-horn.md)
- program: `experiments/gorenstein-symmetry-proof/compute-euler-chi-vectors-id2-anchors.py`

Dependencies: claims 27, 28
Date: 2026-07-29T11:33:51+09:00
Agent: claude
Type: proof

<!-- former claim 42 -->

### 42. Chi-vectors are profile-constant across fields on the id-2 locus

Status: verified-computationally (exact scope below)

Statement: On ALL 26 Gorenstein id-2 GF(3) Loewy-4 anchors of
census stratum GS-6 (18 LL, 8 LT, each of dimension 10, both-side
id 2 re-certified per anchor): every LL anchor has
`χ = χ' = (1, 1)` (mirror `χ'` computed against `A_A`), and every
LT anchor has `χ = (3, −7)`, `χ' = (−3, 7)`. Combined with claim
41's GF(2) values, `χ` is constant on the id-2 locus of each
quiver class across both fields while the Betti vectors vary: the
(B*)-horn is numerically dead on the entire known LL id-2 locus in
both orientations, the LT locus is mixed-sign in both orientations
with `χ' = −χ` on every anchor, and left/right socle multiplicity
vectors agree and are concentrated at one vertex on every anchor
(so the claim-30(c) socle route alone never kills (B*) on these
profiles; on LT the combined pin is top at the non-socle vertex
and composition `∝ (7, 3)`).

Evidence:
- [`2026-07-29-113946-chi-vectors-are-profile-constant-across-fields.md`](notes/2026-07-29-113946-chi-vectors-are-profile-constant-across-fields.md)
- program: `experiments/gorenstein-symmetry-proof/compute-euler-chi-vectors-id2-gf3-anchors.py`

Dependencies: claims 28, 41
Date: 2026-07-29T11:39:46+09:00
Agent: claude
Type: computation

<!-- former claim 43 -->

### 43. Chi is Cartan-solved; vertex balance kills the RHom-dead horn

Status: proved (Cartan-class census verified-computationally, exact scope below)

Statement: (Lemma II18) Let `id(_A A) = n < ∞`, `C` the Cartan
matrix `C_{vw} = dim e_v A e_w`, `det C ≠ 0`. Then (1) the claim-42
system reads `C^T χ = C 𝟙`, so `χ = (C^T)^{-1} C 𝟙 = M 𝟙` with
`M = (C^T)^{-1} C`, `det M = 1` — chi needs no resolutions, only
Cartan data; (2) `χ = 𝟙` ⟺ `C 𝟙 = C^T 𝟙` ⟺ `dim e_w A =
dim A e_w` for all `w` (vertex-balanced), and then `χ = length`,
`𝒯 = 0`, SNC-left holds and horn (B*) is empty — a (B*)-flavor GSC
counterexample must be vertex-unbalanced; (3) with `id(A_A) < ∞`
too, `χ' = M^{-1} 𝟙`. Census of all 35 id-2 anchors: the LL locus
carries exactly two Cartan matrices (`[[2,2],[2,4]]`,
`[[4,2],[2,2]]`), identical over GF(2)/GF(3), both balanced —
P-35's LL constancy is the balance criterion; the LT locus carries
ONE matrix `[[5,3],[1,1]]` (det 2) over both fields — LT constancy
is Cartan rigidity — and `M²𝟙 = −𝟙` there, proving the observed
`χ' = −χ`. Three field-independent Cartan classes total.

Evidence:
- [`2026-07-29-114234-chi-is-cartan-solved-and-vertex-balance-kills-the-dead-horn.md`](notes/2026-07-29-114234-chi-is-cartan-solved-and-vertex-balance-kills-the-dead-horn.md)
- program: `experiments/gorenstein-symmetry-proof/verify-cartan-chi-identity-id2-anchors.py`

Dependencies: claims 41, 42
Date: 2026-07-29T11:42:34+09:00
Agent: claude
Type: proof

<!-- former claim 44 -->

### 44. Chi-integrality certifies 9,007 census rows both-side infinite

Status: verified-computationally (exact scope below)

Statement: Applying the claim-42(2)/44 certificate (no integer
solution of `C^T x = C 𝟙` ⟹ `id(_A A) = ∞`; mirror system for the
right side) to EVERY row of the 37 homogeneous census stratum
files (23,519 rows: GS-1/2/4/5/6/7/8/11, GF(2) and GF(3), Loewy 4
and 5, two/three/four simples), with the Cartan matrix computed by
pure key arithmetic: 9,007 previously-undecided rows are certified
BOTH-side infinite (GSC holds vacuously — 43% of the undecided
census mass is decided), 2,810 rows are one-side-certified
(1,537 left + 1,273 right; each is a counterexample iff its open
side is finite — the new priority hunt list, stored with keys),
8,899 rows carry no information. Validation asserted: all 2,803
Gorenstein rows pass both systems; all 35 id-2 anchors reproduce
their stored `χ` exactly; on every row `Σ C_{vw}` equals the
stored algebra dimension.

Evidence:
- [`2026-07-29-115856-chi-integrality-certifies-nine-thousand-census-rows-infinite.md`](notes/2026-07-29-115856-chi-integrality-certifies-nine-thousand-census-rows-infinite.md)
- program: `experiments/gorenstein-symmetry-proof/chi-integrality-certificates-census.py`

Dependencies: claims 41, 43
Date: 2026-07-29T11:58:56+09:00
Agent: claude
Type: computation

<!-- former claim 45 -->

### 45. Chi-integrality closes 89% of the extension censuses

Status: verified-computationally (exact scope below)

Statement: The claim-45 certificate over every row of the
single-line degree-3 extension census files (7,071 rows,
extension1–9, GF(2)/GF(3), two/three simples; extension Cartan =
anchor Cartan with the extended component's rank + 1): 6,312 of
the 7,066 undecided rows are certified BOTH-side infinite — the
census's empirical law "one extra line kills finiteness on both
sides together" is now certified on those rows (Gorenstein anchors
are integrality-tight). 549 rows are one-side-certified, of which
456 sit in extension3 (GF(3) two-vertex) — the densest one-sided
target region known. 205 rows no information. Validation asserted:
per-row dimension sums; all 5 Gorenstein extension rows pass both
systems. Campaign totals with claim 44: 15,319 rows certified
both-infinite, 3,359 one-sided targets.

Evidence:
- [`2026-07-29-120311-chi-integrality-closes-the-extension-censuses.md`](notes/2026-07-29-120311-chi-integrality-closes-the-extension-censuses.md)
- program: `experiments/gorenstein-symmetry-proof/chi-integrality-certificates-extensions.py`

Dependencies: claims 43, 44
Date: 2026-07-29T12:03:11+09:00
Agent: claude
Type: computation

<!-- former claim 46 -->

### 46. No counterexample among the escalatable one-sided targets

Status: verified-computationally (exact scope below)

Statement: Of the 3,359 one-side-certified target rows of claims
44/45, exactly 1,004 have an open side whose census run stopped at
the syzygy bound (escalatable); the other 2,355 stopped at the
dimension cap (geometric syzygy growth, not escalatable). Of the
1,004, 62 GF(2) keys were already closed at bound 18 in the
counterexample thread's E-1/E-2. The remaining 942 open sides,
rebuilt from their stored keys (dimension re-validated on every
one) and run one-sidedly at syzygy bound 18 with dimension cap
400, gave 795 non-terminations at the bound, 147 dimension-cap
stops and ZERO terminations. Since a one-sided target is a GSC
counterexample iff its open side is finite, the escalatable part
of the campaign's best counterexample region contains NO
counterexample. Builder note recorded: census keys index ideal
components against the SORTED path list of each component; decoding
against a DFS-ordered list yields a different algebra of different
dimension (caught by the per-row dimension assertion).

Evidence:
- [`2026-07-29-125744-escalation-of-one-sided-targets-finds-no-counterexample.md`](notes/2026-07-29-125744-escalation-of-one-sided-targets-finds-no-counterexample.md)
- program: `experiments/gorenstein-symmetry-proof/escalate-one-sided-target-open-sides.py`

Dependencies: claims 44, 45
Date: 2026-07-29T12:57:44+09:00
Agent: claude
Type: computation

<!-- former claim 48 -->

### 48. New known classes and counterexample anatomy from weak Gorensteinness

Status: proved (torsionless-finiteness of the four families
proved/literature via Ringel--Zhang 3.6 citing Ringel, Bull. Inst.
Math. Acad. Sinica 7 (2012) 33-70)

Statement: Let `id(_AA) < ∞`. (a) `A` is Gorenstein whenever `A` is
torsionless-finite — in particular when `A/soc(_AA)` is
representation-finite, when `A` is stably equivalent to a hereditary
algebra (e.g. `rad² = 0`), when `A` is minimal representation-infinite,
or when `A` is special biserial without indecomposable
projective-injective modules — or whenever only finitely many
indecomposables are both semi-Gorenstein-projective and torsionless, or
whenever `⊥A` is Frobenius. (b) A GSC counterexample has infinitely
many indecomposable modules that are both semi-Gorenstein-projective
and torsionless, is not torsionless-finite, and its
semi-Gorenstein-projective non-Gorenstein-projective modules are not
`Ω`-periodic. (c) Every algebra known to fail left weak Gorensteinness
has `id(A_A) = ∞` by claim 47(a): Ringel--Zhang's local 6-dimensional
`Λ(q)` with `o(q) = ∞`, Jorgensen--Şega's commutative 8-dimensional
example, Marczinzik's arXiv:1709.01132 examples. `Λ(q)` also refutes
the id-free form of claim 47(b)(3): `⊥A ⊆ Sub(_AA)` fails in general,
so every proof of GSC must consume `id(_AA) < ∞`.

Evidence:
- [`2026-07-31-202648-weak-gorensteinness-is-the-general-n-kernel.md`](notes/2026-07-31-202648-weak-gorensteinness-is-the-general-n-kernel.md)
  (Corollaries RZ5, RZ6, RZ7; audit of arXiv:1808.01809v2 Theorem 1.3
  at lines 146-150 with 3.4/3.5 at 589-609, section 3.6 at 611-630,
  Theorem 1.5 with 6.1 at 1162-1240)

Dependencies: claims 4, 47
Date: 2026-07-31T20:26:48+09:00
Agent: claude
Type: proof + literature

<!-- former claim 49 -->

### 49. At finite left id, GSC is collapse of the right syzygy tower

Status: proved/agent (engine Lemma 4.1 of Huang arXiv:2408.05468
audited with full proof at lines 671-712; (F3) carries an unaudited
leaf [HI, Theorem 3.4])

Statement: Let `id(_AA) = n < ∞`. Free structure: (F1) `A` is right
weakly Gorenstein (claim 47(a)); (F2) every indecomposable injective
RIGHT module has `pd ≤ n`, hence every right module is `G_∞(n)^op`
(`fd_{A^op}E^i(M) ≤ n` for all `i`); (F3) `Ω^∞(mod A) = T(mod A)` on
the left; (F4) `Ω^n(mod A) ⊆ ⊥(_AA)`. Main equivalence: TFAE
(1) `id(A_A) < ∞` (then `= n`); (2) there is `m ≥ 0` with
`Ext^{≥m+1}_{A^op}(M, A) = 0` for every infinite-syzygy right module
`M` (then `id(A_A) ≤ n + m`); (3) `Ω^∞(mod A^op) = gp(A^op)`;
(4) `Ω^∞(mod A^op) ⊆ ⊥(A_A)`. Consequently claim 47(b) gains two
equivalent conditions: (11) every `X ∈ ⊥(_AA)` is an infinite syzygy;
(12) every `X ∈ ⊥(_AA)` is `∞`-torsionfree — so at finite left `id`
torsionlessness of semi-Gorenstein-projectives cannot be gained one
syzygy at a time.

Evidence:
- [`2026-07-31-204808-free-auslander-type-half-and-syzygy-tower-collapse.md`](notes/2026-07-31-204808-free-auslander-type-half-and-syzygy-tower-collapse.md)
  (§3 (F1)-(F4), Theorem P42-1, Corollary P42-2; source locators for
  Huang Lemma 4.1 at 671-712, Lemma 4.4 at 753-767, Prop 4.7 at
  813-838)

Dependencies: claim 47 (free half, and the (b) list for P42-2); Zaks
equality; [EJ, Theorem 12.3.1]; [AB, Theorem 2.17]
Date: 2026-07-31T20:48:08+09:00
Agent: claude
Type: proof + literature

<!-- former claim 74 -->

### 74. The complete rad-cube-zero stratum on three non-local GF(2) quivers has no counterexample shape

Status: verified-computationally, closed scope. SCOPE CORRECTION (claim
77): `rad³ = 0` algebras have `findim < ∞` (Igusa--Todorov), so GSC
already holds throughout this stratum by claim 62(d). Read the result
as a check of that theorem, not as an exclusion.

Statement: (a) With `rad³ = 0` the admissible ideals on a quiver are
exactly `V + rad³` for `V` a subspace of the degree-two span, and that
span splits into `(source, target)` blocks, so the stratum is the
product of the subspace lattices — an exactly countable list. Modulo
`rad³` a change of generators acts through its LINEAR part only (a
substitution `arrow ↦ arrow + degree ≥ 2` fixes the degree-two span),
so the symmetry group is the product of the `GL` of each parallel arrow
class and the search runs on orbit representatives.
(b) (Computation.) `C2L`, `K2R`, `L2A` over `GF(2)`: 400 presentations
in 135 orbits, 78 with monomial ideal (claim 58 covers those) and 57
without. Four have both `id` finite and EQUAL (`0/0`, `2/2` on `C2L`;
`2/2` twice on `K2R`; two of the four non-monomial). 131 have neither
side resolved within bound 10 / cap 400. ZERO have one side finite and
the other not, so the escalation path (bound 24, cap 6000) was never
entered. Runtime 858 s.
(c) (Certificate (C8) measured, claim 73(c).) On the closed
140-presentation stratum of P-56/P-66: 31 terminations — reproducing
P-59's 13 and P-66's 18 exactly — and 26 repeats among the remaining
109, each firing at step 2, 3 or 4. Raising the step budget from 8 to
12 finds no further repeats; the survivors have cosyzygy dimensions
reaching 1344 and 1680 within 12 steps, the shape claim 73(d) demands
of a counterexample.
(d) Honest limits: `neither resolved` is not a proof of infinite `id`
on both sides; the fields are `GF(2)` only, so by claim 72(k) the same
quivers over `GF(4)` and other characteristics are untouched; and the
orbit reduction merges only linear changes of generators.

Evidence:
- [`results/gorenstein-symmetry-proof/p68-rad3-subspaces-gf2.md`](../../results/gorenstein-symmetry-proof/p68-rad3-subspaces-gf2.md)
- [`results/gorenstein-symmetry-proof/p68-c8-cosyzygy-repeat-gf2.md`](../../results/gorenstein-symmetry-proof/p68-c8-cosyzygy-repeat-gf2.md)
- `experiments/gorenstein-symmetry-proof/p68-radical-cube-zero-subspace-stratum.py`
- `experiments/gorenstein-symmetry-proof/p68-cosyzygy-repeat-certificate.py`

Dependencies: claims 58, 71(b), 73(k), 74
Date: 2026-08-01T03:14:57+09:00
Agent: claude
Type: computation

<!-- former claim 75 -->

### 75. Certificate (C8) decides 12 more of the rad-cube-zero stratum

Status: verified-computationally, closed scope. SCOPE CORRECTION, see
claim 77: the stratum is inside a region already closed by a theorem,
so this is a check, not an exclusion.

Statement: (a) Running the cosyzygy-repeat certificate (C8, claim
73(c)) on the same 135 orbit representatives as claim 74(b) — same
enumeration code, same walk code — proves `id(_AA) = ∞` for 12 of the
131 presentations that the bounded two-sided search left undecided,
dropping the undecided residue to 119 (87 dimension cap, 32 step
budget). 8 of the 12 have a monomial ideal, 4 do not.
(b) (Cross-check, exact.) The 4 `terminated` verdicts are exactly the 4
presentations claim 74(b) decided, with walk lengths `0, 2, 2, 2`
matching the bounded test values `id(_AA) = 0, 2, 2, 2`. No
presentation had a repeat together with a finite bounded-test value, so
certificate and search never disagree.
(c) Every repeat fires at step 2, 3 or 4 — the same signature as claim
74(c) on a different stratum. The cap rows reach cosyzygy dimension
1728 within 10 steps. Runtime 769 s.

Evidence:
- [`results/gorenstein-symmetry-proof/p69-c8-on-rad3-gf2.md`](../../results/gorenstein-symmetry-proof/p69-c8-on-rad3-gf2.md)
- `experiments/gorenstein-symmetry-proof/p69-c8-on-the-rad3-stratum.py`

Dependencies: claims 73(c), 75
Date: 2026-08-01T03:33:02+09:00
Agent: claude
Type: computation

<!-- former claim 76 -->

### 76. Certificate (C9): the finite test of claim 57 is exact finite linear algebra

Status: proved/agent (the certificate); verified-computationally (the
scan). The stratum scanned is inside a closed region, see claim 77.

Statement: `A` artin, `id(_AA) = n < ∞`, `S` simple left.
(a) `Ω^j S` is semi-Gorenstein-projective for every `j ≥ n`, since
`Ext^i(Ω^j S, A) = Ext^{i+j}(S,A) = 0` for `i ≥ 1`. No hypothesis
beyond `id(_AA) = n`.
(b) NEW CERTIFICATE (C9). If the biduality map `φ_G : G → G**` is not
bijective for `G = Ω^j S`, some simple left `S` and some `j ≥ n`, then
`A` refutes GSC. Proof: `A` Gorenstein would make every
semi-Gorenstein-projective module Gorenstein-projective (claim 47),
hence reflexive. Non-injectivity of `φ_G` is the (C7)-style
non-torsionless witness; non-surjectivity is the weaker layer of claim
68(b).
(c) Unlike (C1)-(C8) this is the thread's own finite test (claim 57(4))
made computable: `n` syzygy steps and one double dual per simple, all
exact linear algebra over the base field, no module search and no
hypothetical witness. It is the FIRST layer only — passing it is
reflexivity of the test modules, not `m`-torsionfreeness for all `m`.
(d) (Computation.) The closed 140-presentation stratum of P-56/P-66,
Loewy 3 and 4, testing `Ω^n S`, `Ω^{n+1} S`, `Ω^{n+2} S` for every
simple: 31 presentations have finite `id(_AA)` (13 and 18, agreeing
with P-59, P-66 and P-68 — a fourth independent count), and all 31 pass
with 0 refutations. Runtime 155 s and 209 s.
(e) (Engine.) `MatrixModule.star()` is `Hom(−,A)` and
`MatrixModule.identity_to_double_star()` is `φ_M`, with `is_injective`
and `is_isomorphism` on the resulting homomorphism. Validated against
claim 59(f): over `kQ/rad²`, `Q : 1 → 2 → 3`, the engine returns
`Hom(S_1,A) = 0` with `φ_{S_1}` non-injective and `S_3` reflexive.

Evidence:
- [`results/gorenstein-symmetry-proof/p70-c9-finite-test-gf2.md`](../../results/gorenstein-symmetry-proof/p70-c9-finite-test-gf2.md)
- `experiments/gorenstein-symmetry-proof/p70-reflexivity-of-the-finite-test-modules.py`

Dependencies: claims 47, 57(4), 60(d), 66, 69(b)
Date: 2026-08-01T03:36:00+09:00
Agent: claude
Type: proof + computation

<!-- former claim 77 -->

### 77. Every stratum so far was inside a closed region; the open edge is Loewy 4 and non-monomial

Status: (a)-(b) a scope audit against records the repository already
holds — no new mathematics, a correction to how the strata were chosen;
(c) verified-computationally, closed scope.

Statement: (a) (Two theorems already exclude everything searched.) GSC
holds for `A` whenever `findim(A^op) < ∞` (claim 62(d)). Monomial
algebras have `findim < ∞` (Green--Kirkman--Kuzmanovich, primary-audited
in the sibling ledger) and so do algebras with `rad³ = 0`
(Igusa--Todorov, recorded in the sibling ledger as literature, not
locally audited; corroborated 2026-08-01 by a secondary web source
listing radical-cube-zero algebras among the Igusa--Todorov class). The
P-56/P-66 stratum generates its ideals by PATHS, so all 140
presentations are monomial; the P-68/P-69 stratum imposes `rad³ = 0` on
all 400. Hence claims 74 and 75, and the scan of claim 76(d), ran
entirely inside regions where GSC is a theorem. They are checks and
calibration, not exclusions, and none of them narrows the conjecture.
(b) (Process.) The excluded-class list that would have prevented this
is in the SIBLING thread's ledger, not in this thread's CLAIMS.md. The
pruning row `Loewy length ≥ 4` has been added to the certificate sheet
§0, and the rule of claim 68(d) — check the catalogue before opening a
stratum — must be read as covering the sibling ledger too.
(c) (The open edge, searched.) The smallest region not closed by (a) is:
at least two vertices, Loewy length exactly 4, ideal not monomial. Over
`GF(2)` on `C2L`, `K2R`, `L2A` with `I = V + rad⁴`, `V` a subspace of
the degree-two span, the 135 orbit representatives of claim 74(a) split
as 78 monomial, 15 with `rad³ = 0` in the Loewy-4 quotient, and 42 in
the open region (4 on `C2L`, 38 on `L2A`, none on `K2R`). Certificate
chain — Kasch, (C8), bounded `id`, (C9) — decides 12 with proofs: 2
left Kasch (claim 71(f)), 7 with `id(_AA) = ∞` by (C8), 3 Gorenstein
with `id` finite and equal on both sides and (C9) passed. 30 undecided
at bound 8 / cap 300. ZERO of the counterexample shape; the escalation
path was never entered. Runtime 211 s.
(d) (Honest limits.) At Loewy 4 the linear change-of-generators
reduction is still sound but no longer complete, so 42 is an upper bound
on the number of distinct algebras. Ideals with genuine degree-three
generators are not in the stratum. `GF(2)` and three quivers only.

Evidence:
- [`2026-08-01-034246-every-stratum-so-far-was-inside-a-closed-region.md`](notes/2026-08-01-034246-every-stratum-so-far-was-inside-a-closed-region.md)
  (§1 the closed regions, §2 the accounting, §3 the edge and the
  construction, §4 the result)
- [`results/gorenstein-symmetry-proof/p71-loewy4-nonmonomial-gf2.md`](../../results/gorenstein-symmetry-proof/p71-loewy4-nonmonomial-gf2.md)
- `experiments/gorenstein-symmetry-proof/p71-loewy4-nonmonomial-stratum.py`

Dependencies: claims 58, 62(d), 69(d), 72(b),(f), 74(c), 75, 76, 77;
Green--Kirkman--Kuzmanovich and Igusa--Todorov through the sibling
ledger's excluded-class list
Date: 2026-08-01T03:46:21+09:00
Agent: claude
Type: computation + scope audit

<!-- former claim 79 -->

### 79. Directed algebras satisfy GSC; a counterexample's quiver has a cycle through two vertices

Status: proved/agent on ONE literature input (Fossum--Griffith--Reiten
Theorem 5.2, secondary-audited only — flagged, since (b) rests on it).

Statement: (a) (Theorem P81-1.) Let `A` be a basic artin algebra with
`r` simple modules whose quiver has NO oriented cycle through two
distinct vertices — loops allowed, cycles of length `≥ 2` not. Then
`findim A ≤ r - 1` and `findim A^op ≤ r - 1`, so `A` satisfies GSC.
The route is block triangularity along the path order with LOCAL
diagonal blocks, closed by claim 71(a) and by
`findim Λ ≤ 1 + findim R + findim S` for a triangular matrix ring
(Fossum--Griffith--Reiten, *Trivial extensions of abelian categories*,
LNM 456 (1975), Thm 5.2; quoted in that form by two independent
secondary sources, primary text NOT held in `references/`), then claim
62(d). Written out in the linked note.
(b) NEW PRUNING ROW. The quiver of a GSC counterexample has an oriented
cycle through at least two distinct vertices. With claim 71(b) it needs
`≥ 2` vertices AND a genuine cycle; loops alone never suffice.
(c) (Scope consequence, third of its kind.) `L2A` (`x,y:1→1`, `a:1→2`),
`LA` and `AL` are directed, so they are closed by (a). Of the 42
presentations claim 77(c) called the open region, 38 are `L2A` and thus
closed a priori; the other 4 are `C2L` and were all decided there. THE
LOEWY-4 NON-MONOMIAL STRATUM ON THOSE THREE QUIVERS IS FULLY RESOLVED —
including the 30 rows the bounded search left undecided. Likewise 85 of
the 135 orbits of claim 74 are `L2A`. What stays open among the
thread's quivers: `C2`, `C2L`, `K2R`, `C3`.
(d) (Checks.) No directed presentation ever showed the counterexample
shape in any run — 0 of 400 in P-68, 0 of 42 in P-71, 0 of 140 in
P-56/P-66 — as (a) requires. Falsification test on `L2A`: `findim ≤ 1`
forbids a module of finite `pd ≥ 2`; 340 bounded `pd` runs on all
simples of ALL 85 Loewy-4 representatives, both sides, found none (the
finite values are 85 of `pd 0` and 6 of `pd 1`). `Λ(q)`
is local, where (a) says `findim = 0` — true and consistent with
`id(_AA) = ∞` there.

Evidence:
- [`2026-08-01-080924-directed-algebras-satisfy-gsc.md`](notes/2026-08-01-080924-directed-algebras-satisfy-gsc.md)
  (§1 Theorem P81-1 and Corollary P81-2 with the audit level of the
  input, §2 what it closes, §3 the frontier, §4 checks)

Dependencies: claims 62(d), 72(a),(b), 75, 78, 79; Fossum--Griffith--
Reiten LNM 456 Thm 5.2 (secondary-audited)
Date: 2026-08-01T08:09:24+09:00
Agent: claude
Type: proof + literature


## Pre-compaction text of the surviving entries, verbatim

The following entries survive, compacted or merged, in the current catalog.
Their full former text, including proof sketches, census counts and route
remarks removed during compaction, is copied verbatim here. Links are
relative to the thread directory.

<!-- former claim 1 -->

### 1. Ordered Ext elimination implies Gorenstein symmetry

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over any field with
`n=id(_A A)>=1` finite. In right modules put `T=D(A)` and let `S_1,...,S_r`
represent the indecomposable summands of `T,Omega T,...,Omega^(n-1)T`.
Draw an edge `j->i` when `Ext^1(S_i,S_j)!=0`. If the vertices reachable
from a nonzero `Ext^1(S_i,A)` induce an acyclic graph, then `id(A_A)=n`.
The construction gives a finite left `T^{perp>0}`-approximation of `A`
with cokernel filtered by these summands and an explicit finite size bound.

In particular symmetry holds if the minimal left injective coresolution
satisfies `Ext_A^q(I^j,A)=0` for `0<=j<=n-2` and `j+2<=q<=n`.
This includes `pd(_A I^j)<=j+1`, hence `domdim(A)>=n-1`, and the empty
condition at `n=1`. If either self-injective dimension is zero, both are
zero. A counterexample therefore has finite side `n>=2`, dominant
dimension at most `n-2`, and a reachable cycle in the displayed graph.

Evidence:
- [2026-09-05-145507](notes/2026-09-05-145507-ordered-ext-elimination-and-summand-extraction.md),
  Lemma 1, Theorem 2 and Corollary 3, including the size bound.
- [2026-09-05-135033](notes/2026-09-05-135033-cotilting-repair-and-finite-window-symmetry.md),
  the approximation criterion and original projective-dimension window.
- [2026-07-24-110711](notes/2026-07-24-110711-gsc-holds-at-injective-dimension-one.md),
  the original low-dimensional proof.

Dependencies: claim 23; duality, dimension shifting and equality of finite
self-injective dimensions.

<!-- former claim 2 -->

### 2. GSC is equivalent to a syzygy-depth jump of the cogenerator syzygy

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over an arbitrary
field with `id(_A A) = n >= 1`, let `Q = _A D(A)`, `X = Ω^n Q`, and
`m = id(X)`. Then `m <= 2n - 1` always, and the following are
equivalent: (i) `id(A_A) < ∞` (and then `= n`); (ii) `X` is projective;
(iii) `X` is a stable retract of `Ω^{j+1} G` for some module `G` and
some `j >= m`; (iv) the unit `X -> Ω^{m+1} ℧^{m+1} X` splits in
`stmod A`. Sufficient form: `X` a stable retract of some `2n`-th
syzygy. Core mechanism (Lemma A, unconditional): a module of finite
injective dimension that is a stable retract of a syzygy strictly
deeper than its injective dimension is projective.

Evidence:
- [`2026-07-24-113211-master-reduction-to-cogenerator-syzygy-depth.md`](notes/2026-07-24-113211-master-reduction-to-cogenerator-syzygy-depth.md)
  (Lemmas A, B; Theorem C; prior-art audit: Gelinas arXiv:2004.04828v1
  Prop `inequalities`, Ringel--Zhang arXiv:1808.01809v2 lines
  2044-2060)

Dependencies: Zaks equality (audited `zaks-1969`, sibling thread)
Date: 2026-07-24T11:32:11+09:00
Agent: claude
Type: proof

<!-- former claim 3 -->

### 3. Low injective dimension of the cogenerator syzygy forces GSC

Status: proved/agent

Statement: If `id(_A A) = n >= 1` and `id(Ω^n D(A)) <= n - 1`, then
`id(A_A) = n`. Hence any GSC counterexample with finite side
`id(_A A) = n` has `id(Ω^n D(A)) ∈ [n, 2n - 1]`.

Evidence:
- [`2026-07-24-113211-master-reduction-to-cogenerator-syzygy-depth.md`](notes/2026-07-24-113211-master-reduction-to-cogenerator-syzygy-depth.md)
  (Theorem D: witness `G = Q` at depth `n` in Lemma A)

Dependencies: claim 2
Date: 2026-07-24T11:32:11+09:00
Agent: claude
Type: proof

<!-- former claim 5 -->

### 5. Torsionfreeness form: GSC is finitely many Ext-vanishing conditions

Status: proved/agent

Statement: Let `id(_A A) = n >= 1`, `Q = _A D(A)`, `X = Ω^n Q`,
`m = id(X) <= 2n - 1`. TFAE: (i) `id(A_A) < ∞` (then `= n`);
(ii) `X` projective; (iii) `X` is `(m+1)`-torsionfree, i.e.
`Ext^i_{A^op}(Tr X, A) = 0` for `1 <= i <= m + 1`; (iv) `X` reflexive
and `Ext^i_{A^op}(X^*, A) = 0` for `1 <= i <= m - 1`; (v) `Tr X = 0`;
(vi) `id((Tr X)_A) < ∞`. Moreover `Tr X ≅ (Ω^{n+2} Q)^*`, and all
duals `(Ω^k Q)^*` (`k >= n`) are infinitely deloopable right modules.
Full vanishing in (iii) would say `X` Gorenstein-projective; GSC needs
only the truncation at `m + 1 <= 2n`.

Evidence:
- [`2026-07-24-114049-torsionfreeness-form-and-finite-decision-procedure.md`](notes/2026-07-24-114049-torsionfreeness-form-and-finite-decision-procedure.md)
  (Lemma H, Theorem G; Gelinas `depth.tex` tower proposition audited
  at lines 497-560; [AB69] inputs as quoted there)

Dependencies: claim 2 (Lemmas A, B), Zaks equality
Date: 2026-07-24T11:40:49+09:00
Agent: claude
Type: proof

<!-- former claim 6 -->

### 6. Finite decision procedure for the infinite side

Status: proved/agent

Statement: Given a verified finite side `id(_A A) = n`, the value of
`id(A_A)` (which is `n` or `∞`) is decided by bounded linear algebra:
compute `m = id(Ω^n Q)` (terminates within `2n - 1` coresolution
steps), then the `m + 1` groups `Ext^i_{A^op}(Tr Ω^n Q, A)`,
`1 <= i <= m + 1`; all zero iff `id(A_A) = n`. In particular the
infinite side of any GSC counterexample candidate is finitely
certifiable.

Evidence:
- [`2026-07-24-114049-torsionfreeness-form-and-finite-decision-procedure.md`](notes/2026-07-24-114049-torsionfreeness-form-and-finite-decision-procedure.md)
  (Corollary I)

Dependencies: claims 2, 5
Date: 2026-07-24T11:40:49+09:00
Agent: claude
Type: proof

<!-- former claim 7 -->

### 7. Equivalence web and the two-part split of the GSC conditions

Status: proved/agent

Statement: Under `id(_A A) = n >= 1` (notation of claims 2, 5), the
following are also equivalent to `id(A_A) < ∞`:
(vii) `id((Ω^{n+1}Q)^*_A) < ∞`; (viii) `pd(_A ν Ω^{n+1} Q) < ∞`
(with `ν Ω^{n+1}Q ≃ D(A) ⊗^L_A Ω^{n+1}Q` by `ν`-acyclicity);
(ix) `st-Hom(Ω^n Q, Ω^k Q) = 0` for `0 <= k <= m`. Tautology guard:
the `k = n` member of (ix) is verbatim the goal, so the condition
family cannot be attacked memberwise; the content concentrates in the
band `k ∈ [n, m]`. Two-part split: `id(A_A) < ∞` iff (A) `Ω^n Q` is
`n`-torsionfree and (B) `Σ^n Ω^n Q` is `(m+1-n)`-torsionfree (for
`m = n`: torsionless). (A) is below-diagonal and non-tautological;
(B) is a separation statement for `A`-valued functionals on the
canonical module `Σ^n Ω^n D(A)`.

Evidence:
- [`2026-07-24-115029-equivalence-web-tautology-guard-and-two-part-split.md`](notes/2026-07-24-115029-equivalence-web-tautology-guard-and-two-part-split.md)
  (Theorems J, K; AR-formula translation; defect ladder)

Dependencies: claims 2, 5 (Lemma A, Lemma H, Theorem G, tower audits)
Date: 2026-07-24T11:50:29+09:00
Agent: claude
Type: proof

<!-- former claim 8 -->

### 8. Grand Ext^1 form of the GSC conditions

Status: proved/agent

Statement: Under `id(_A A) = n >= 1` (notation of claims 2, 5, 7):
`id(A_A) < ∞` iff `Ext^1_A(Ω^n Q, Ω^j Q) = 0` for `1 <= j <= m + 1`.
The member `j = 1` vanishes unconditionally; members `2 <= j <= n`
are sub-target (A) of claim 7; `j = n + 1` is verbatim
`st-End(Ω^n Q) = 0`. Mechanism: `st-Hom(U, V) ≅ Ext^1(U, ΩV)`
whenever `Ext^1(U, A) = 0` (lifting isomorphism).

Evidence:
- [`2026-07-24-115811-ext1-form-defect-collapse-and-counterexample-signature.md`](notes/2026-07-24-115811-ext1-form-defect-collapse-and-counterexample-signature.md)
  (Lemma L, Theorem M)

Dependencies: claims 2, 5, 7
Date: 2026-07-24T11:58:11+09:00
Agent: claude
Type: proof

<!-- former claim 11 -->

### 11. The top defect never vanishes

Status: proved/agent

Statement: If `id(_A A) = n >= 1`, then `Ext^n_A(D(A), A) ≠ 0`. Two
ingredients, both elementary: (top-Ext) `pd M = d < ∞` implies
`Ext^d(M, Λ) ≠ 0`; (defect symmetry, classical)
`Ext^i_A(D(A), A) ≅ Ext^i_{A^op}(D(A), A)`, applied to
`pd(D(A)_A) = id(_A A) = n`. Dually the injective cogenerator
detects top injective dimension: `id(N) = e < ∞` implies
`Ext^e(D(A), N) ≠ 0`. Consequences: claim 9's signature class is
empty over every field (correction recorded there); the windowed
Tachikawa statement in the finite-`id` regime is a theorem; the
`γ ≠ 0` resource demanded by claim 9 is unconditionally available in
degree `n`; and any `M ∈ ⊥A` has `pd M ∈ {0, ∞}`.

Evidence:
- [`2026-07-24-124030-defect-top-nonvanishing-and-syzygy-staircase-dichotomy.md`](notes/2026-07-24-124030-defect-top-nonvanishing-and-syzygy-staircase-dichotomy.md)
  (Lemmas T1, T2; Theorem O; likely folklore, recorded as
  proved/agent with classical ingredients)

Dependencies: none
Date: 2026-07-24T12:40:30+09:00
Agent: claude
Type: proof

<!-- former claim 12 -->

### 12. Sub-target (A) resolved: it holds exactly when id(Ω^n Q) <= n

Status: proved/agent

Statement: Under `id(_A A) = n >= 1` (notation of claims 2, 5, 7),
with `m = id(Ω^n Q)`: (1) if `m >= n + 1` then `id(A_A) = ∞`;
(2) if `m <= n` then sub-target (A) of claim 7 (`Ω^n Q` is
`n`-torsionfree) holds automatically; (3) hence (A) holds iff
`m <= n`. Live certified counterexample signature: any algebra with
`id(_A A) = n >= 2` and `id(Ω^n D(A)) >= n + 1` IS a GSC
counterexample; both quantities are finite computations (the second
terminates within `2n - 1` coresolution steps). At `n = 2`:
`id(_A A) = 2`, `id(Ω^2 D(A)) = 3`.

Evidence:
- [`2026-07-24-124030-defect-top-nonvanishing-and-syzygy-staircase-dichotomy.md`](notes/2026-07-24-124030-defect-top-nonvanishing-and-syzygy-staircase-dichotomy.md)
  (Corollary P2; mechanism: Lemma T2 detection plus the
  unobstructed second-argument ladder for `Ω^n Q ∈ ⊥A`)

Dependencies: claims 2, 5, 7, 8, 11
Date: 2026-07-24T12:40:30+09:00
Agent: claude
Type: proof

<!-- former claim 13 -->

### 13. Canonical cosyzygy growth and localization degree

Status: proved/agent

Statement: Let A be finite-dimensional over any field, use right modules,
and put n=pd D(A)_A=id(_A A)<infinity. Let Z_j be the j-th minimal
right cosyzygy of A, with Z_0=A, I^0=E(A_A), and pd(0)=-infinity.
For j>=n, pd Z_j<=j forces Z_j to be injective. Thus id(A_A)<infinity
iff pd Z_j<=j for some j>=n, equivalently for every j>=n.
Put T=DA, F=- tensor_A^L T, G=RHom_A(T,-), using the canonical
left A-action on T, and L=cone(FG(A)->A) for the counit. For every q>0
there are natural k-vector-space isomorphisms

    H^q(L) = Ext_A^(n+q)(Z_n,A) = Ext_A^q(Z_n,Z_n).

Consequently id(A_A)<infinity iff L=0 iff Z_n is self-orthogonal.
If id(A_A)=infinity, there is a constant c in {1,...,n-1} such that
pd Z_j=j+c for all j>=n and sup H*(L)=c. Equivalently the greatest
nonzero positive self-Ext degree of Z_n is pd Z_n-n=c.
In particular at n=2 every counterexample has pd Z_j=j+1 for j>=2
and pd Z_1=pd I^0=2. No such counterexample is asserted.

Evidence:
- [Canonical tilting completion](notes/2026-09-09-020650-canonical-tilting-completion-excludes-the-equality-staircase.md), sections 1–2.
- [Localization and cosyzygy self-extensions](notes/2026-09-09-192536-canonical-localization-and-cosyzygy-self-extensions.md), sections 1–4.

Dependencies: none.

<!-- former claim 14 -->

### 14. Full-rank presilting complexes need not be silting

Status: proved/literature

Statement: There is a finite-dimensional algebra `A` (over `ℂ`, with
`gldim A < ∞`) whose `D^b(A)` contains a nonzero admissible
subcategory `𝒫` with `K_0(𝒫) = 0` (a phantom). Hence an object can
have full `K_0`-rank `n(A)` and be presilting without being silting:
rank counting cannot detect `thick(σ) = per(A)`. Consequence for
this campaign: Normal form C (the full-rank `(n+1)`-term presilting
complex `P_•(D(A))`) cannot be proved silting by rank plus
presilting alone; any Route S argument must consume the injectivity
of the homology and the claim-11 defect nonvanishing. The phantom
algebra itself has finite global dimension, hence satisfies GSC.

Evidence:
- arXiv:2304.08417 (phantom via J. Krah's example; ingested search
  record in
  [`2026-07-24-185218-literature-reconnaissance-phantoms-and-co-gorenstein.md`](notes/2026-07-24-185218-literature-reconnaissance-phantoms-and-co-gorenstein.md))
- arXiv:2402.13356 "Fishing for complements" fetched to
  `references/items/arxiv/2402.13356v2/` (unaudited)

Dependencies: none (literature)
Date: 2026-07-24T18:52:18+09:00
Agent: claude
Type: literature

<!-- former claim 15 -->

### 15. Any GSC counterexample has dominant dimension at most its finite side

Status: proved/agent (sharpened to `<= n - 1` by claim 16)

Statement: If `id(_A A) = n < ∞` and `id(A_A) = ∞`, then
`domdim(A) <= n`; moreover the Auslander window fails at a position
`j_0` with `domdim(A) <= j_0 <= n` on both sides. Contrapositive
known-class addition: GSC-direction holds for every algebra with
`domdim(A) > id(_A A)`. Mechanism: `domdim >= n + 1` makes the first
`n + 1` terms of the coresolution of `A_A` projective, so the right
Auslander window holds at length `n + 1`; FGR75 window symmetry
transfers it to the left, where `id(_A A) = n` truncates the list,
so `A` is `k`-Gorenstein for all `k` and claim 10 forces
`id(A_A) < ∞`. Qualitative companion (assembled from
Kvamme--Marczinzik Props 18(ii), 21(ii) on `A^op` plus Mueller's
domdim symmetry): `domdim = ∞` with one finite side forces
selfinjectivity — the Nakayama conjecture holds in the
finite-one-sided-`id` regime.

Evidence:
- [`2026-07-24-190044-staircase-anatomy-and-dominant-dimension-bound.md`](notes/2026-07-24-190044-staircase-anatomy-and-dominant-dimension-bound.md)
  (Theorem Q; audited inputs listed there)

Dependencies: claims 10, 13; P-7 imports (FGR75 Theorem 3.7,
Kvamme--Marczinzik arXiv:1805.00274); Mueller domdim symmetry
(classical)
Date: 2026-07-24T19:00:44+09:00
Agent: claude
Type: proof

<!-- former claim 16 -->

### 16. A counterexample has an early Auslander-window failure

Status: proved/agent

Statement: On a counterexample with `id(_A A)=n>=2`, let `j_0` be the
first failure of `pd I^j(A_A)<=j` in the right injective coresolution.
Then `j_0<=n-1`, `domdim(A)<=j_0`, and `domdim(A)<=n-2`.
In particular the only possible dominant dimension at `n=2` is zero.

Evidence:
- [2026-07-24-190417](notes/2026-07-24-190417-window-collapse-two-cases-at-n-two.md),
  the Auslander-window bound.
- [2026-09-05-135033](notes/2026-09-05-135033-cotilting-repair-and-finite-window-symmetry.md), Theorem 2, the stronger dominant-dimension bound.

Dependencies: claims 1, 10; Fossum--Griffith--Reiten window symmetry.

<!-- former claim 17 -->

### 17. A projective first cosyzygy forces self-injectivity

Status: proved/agent

Statement: For a finite-dimensional algebra A over any field, if the
first right cosyzygy E(A_A)/A is projective, then A is self-injective.
Equivalently, injectivity of the first left syzygy of D(A_A) forces
self-injectivity of A.

Evidence:
- [Splitting lemma](notes/2026-07-24-190417-window-collapse-two-cases-at-n-two.md), the unconditional splitting assertion.

Dependencies: none.

<!-- former claim 18 -->

### 18. Completability collapse: GSC-direction = one co-t-structure = n truncation triangles

Status: proved/agent (co-t-structure interface proved/literature:
arXiv:2402.13356; K_0 freeness: Aihara-Iyama JLMS 2012)

Statement: Let `id(_A A) = n >= 1` and let `σ` be Normal form C
(minimal projective resolution of `D(A)_A` in `per(A)`,
presilting, `s` indecomposable summands, intermediate:
`add A ≥ add σ ≥ add A[n]`). TFAE: (1) `id(A_A) < ∞`; (2) `σ` is
silting; (3) `σ` admits a silting complement; (4)
`V := V_A ∩ V_σ` is the coaisle of a co-t-structure `(⊥V, V)` in
`per(A)`. In particular `σ` is completion-rigid (any complement
lies in `add σ`, by counting silting summands against
`K_0(per A) ≅ ℤ^s`), a GSC counterexample at `n` is exactly an
algebra whose Normal form C is a non-completable presilting
object with injective-cogenerator homology, and the reference
silting can always be taken to be `A` (no reference search,
despite reference-dependence in general — their Example `A2`).
Reduction of (4): only the axiom `per(A) = ⊥V * V` has content,
and it holds iff the `n` objects `A, A[1], ..., A[n-1]` admit
truncation triangles — at `n = 2`, exactly two triangles. At
`n = 1` the Bongartz completion proposition produces the
triangle, reproving P-1 independently.

Evidence:
- [2026-09-05-135033](notes/2026-09-05-135033-cotilting-repair-and-finite-window-symmetry.md),
  the direct-summand repair to the generator reduction.
- [`2026-07-24-192141-completability-collapse-and-the-two-triangle-form.md`](notes/2026-07-24-192141-completability-collapse-and-the-two-triangle-form.md)
  (Lemma U1, Theorem U, Corollary U2, Lemma U3, Corollary U4;
  audited statements of arXiv:2402.13356 with line locators)

Dependencies: Normal form C (boot note section 3); claims 12, 13,
14, 16; arXiv:2402.13356; Aihara-Iyama JLMS 2012
Date: 2026-07-24T19:21:41+09:00
Agent: claude
Type: proof

<!-- former claim 19 -->

### 19. The one-triangle and injective-envelope criteria at n = 2

Status: proved/agent

Statement: Assume `id(_A A)=2`, put `T=D(A)_A`, and let
`V={Y in per(A): H^{>0}(Y)=0 and Hom(T,Y[i])=0 for i>0}`.
The object `A[1]` has a `(^perp V,V)` decomposition. Thus GSC for `A`
is equivalent to such a decomposition for `A`.
Put `I^0=E(A_A)` and `Z_1=I^0/A`. The specific triangle
`Z_1[-1]->A->I^0->Z_1` is such a decomposition if and only if every map
`A->M`, with `Ext^{>0}(T,M)=0`, extends along `A->I^0`.
Moreover `{H^0(Y):Y in V}={M:Ext^{>0}(T,M)=0}`.

Evidence:
- [2026-07-24-193422](notes/2026-07-24-193422-one-triangle-form-and-first-step-calculus.md),
  Theorem W1 for the `A[1]` decomposition.
- [2026-09-05-135033](notes/2026-09-05-135033-cotilting-repair-and-finite-window-symmetry.md), sections 1--2, replacing the false Lemma W0 and its use in
  the injective-envelope test.

Dependencies: claims 18, 23.

<!-- former claim 21 -->

### 21. Finite-extension obstruction and projective-complement classification

Status: proved/agent

Statement: Over every field, let
`A=k(1 --a--> 2, 2 --b,c--> 3)/(ac)`, with paths in travel order.
It has global dimension two. In right modules put `T=D(A)`,
`B=T^{perp>0}`, and let `S` be the indecomposable summands of `T+Omega T`.
There is no exact `0->A->E->G->0` with `E` in `B` and `G` finitely
filtered by `S`. In particular no ordering or choice of finite universal
extensions by the original summands can produce this approximation.

Each simple module is a direct summand of a finite extension of members
of `S`. Using the three simples as the correcting family does give such
a finite approximation. Thus closure under extensions together with
extraction of direct summands succeeds where finite `S`-filtrations fail.

More precisely, write `P_i,I_i,S_i` for the indecomposable projective,
injective and simple right modules at vertex `i`, and set `Z_1=E(A_A)/A`.
Then `Z_1=I_2^3 direct-sum S_2^3`. For a projective
`P=P_1^u direct-sum P_2^v direct-sum P_3^w`, the module
`Z_1 direct-sum P` is finitely `S`-filtered if and only if `u>=3`.
The least possible projective-complement dimension is nine; it is
attained by `P_1^3` with a two-layer filtration as in claim 24.

For the ordered two-layer condition of claim 24, the exact criterion
is `u-v>=3`. In particular, `Z_1 direct-sum A^r` has no such ordered
filtration for any `r>=0`, although it is `S`-filtered for `r>=3`.
The ordered condition can fail after adding a projective to a successful
complement.

Evidence:
- [2026-09-05-155643](notes/2026-09-05-155643-canonical-syzygy-test-and-free-complement-obstruction.md),
  Theorem 3, including all possible kernel and quotient multiplicities.
- [2026-09-05-153229](notes/2026-09-05-153229-projectively-stabilized-ordered-filtration.md),
  Proposition 3, including the field-independent lower bound.
- [2026-09-05-145507](notes/2026-09-05-145507-ordered-ext-elimination-and-summand-extraction.md),
  Proposition 4 and the explicit summand construction.
- [Exact example verification](../../results/gorenstein-symmetry-proof/ext-graph-approximation-examples.md),
  supporting computations over `GF(2)` and `Q`.

Dependencies: the ordered-extension lemma in the evidence note; ordinary
projective resolutions and long exact sequences.

<!-- former claim 22 -->

### 22. Reachability by generalized kernels gives a sufficient criterion at n = 2

Status: proved/agent

Statement: Assume `id(_A A)=2` and work with right modules `T=D(A)`.
Let `a` be the endomorphisms of `T` whose precomposition action on
`Ext^2(T,A)` is zero, and let `P_0` be the projectives `P` with
`Ext^2(T,P)=0`. Set
`R=sum_{f in a} im(f) + sum_{P in P_0} tr_P(T)`.
If `R=T`, then `id(A_A)=2`. Consequently a counterexample has `T/R!=0`,
and every simple constituent `S` of the top of `T/R` has
`Ext^2(T,P(S))!=0`. This necessary condition is not sufficient:
claim 39 supplies certified Gorenstein examples with `R` proper.

Evidence:
- [2026-07-24-195211](notes/2026-07-24-195211-generalized-bricks-and-the-reachability-criterion.md),
  Theorem Z and Corollary Z2, with the multiplicity correction in claim 39.
- [2026-09-05-135033](notes/2026-09-05-135033-cotilting-repair-and-finite-window-symmetry.md),
  the replacement approximation and special-preenvelope arguments.

Dependencies: claim 23; the generalized-kernel universal extensions in
the evidence note.

<!-- former claim 23 -->

### 23. A finite approximation of the dual regular module decides GSC

Status: proved/agent

Statement: Let `id(_A A)=n<infinity`,
`X={left M:Ext_A^{>0}(M,A)=0}`, and `Q=_A D(A)`.
Then `A` is Gorenstein if and only if `Q` has a right `X`-approximation
by a finite-dimensional module. Equivalently, its projective cover
`P(Q)->Q` is a right `X`-approximation.
Dually, with `B={right M:Ext^{>0}(D(A)_A,M)=0}`, these are equivalent
to existence of a left `B`-approximation of `A_A`, and to the assertion
that `A_A->E(A_A)` is such an approximation.
In particular any exact `0->A_A->E->G->0`, with `E` in `B` and
`Ext^1(G,B)=0`, suffices. All statements hold for every finite `n`.

Evidence:
- [2026-09-05-135033](notes/2026-09-05-135033-cotilting-repair-and-finite-window-symmetry.md), Theorem 1 and its consequences; this replaces the
  truncation argument in the earlier n=2 proof.
- Auslander--Reiten, *Applications of Contravariantly Finite
  Subcategories* (1991), Theorem 5.4(a), pp. 140--141; exact source
  check in the note.

Dependencies: Wakamatsu lemma; Auslander--Reiten Theorem 5.4(a);
the cotilting summand count.

<!-- former claim 24 -->

### 24. Canonical syzygy and ordered-filtration criteria for GSC

Status: proved/agent

Statement: Assume `id(_A A)=n<infinity`, put `Q=_A D(A)`,
`X={left M:Ext_A^{>0}(M,A)=0}`,
`B={right M:Ext^{>0}(D(A)_A,M)=0}`, and `Z_1=E(A_A)/A`.
Then `A` is Gorenstein if and only if `Ext^1(Z_1,B)=0`, if and only
if `Ext^1(X,Omega Q)=0`. These are also equivalent to existence of an
exact `0->Omega Q->W->X'->0` with `X'` in `X` and `Ext^1(X,W)=0`.
Thus failure is witnessed by an indecomposable noninjective `M` in `B`
with `Ext^1(Z_1,M)!=0`. The scope is every finite `n`.

For `n>=1`, put `T=D(A)_A` and let `S` be the indecomposable summands
of `T,Omega T,...,Omega^(n-1)T`. The preceding conditions are also
equivalent to `Z_1` being a direct summand of a finitely `S`-filtered
module, and to existence of a finite projective `P` and a filtration
`0=F_0 <= F_1 <= ... <= F_n=Z_1 direct-sum P` with
`F_(j+1)/F_j` in `add(Omega^(n-1-j)T)` for `0<=j<n`.
Here `add` means summands of finite direct sums, and layers may be zero.
At `n=2` the latter condition is an exact sequence
`0->W->Z_1 direct-sum P->I->0` with `W` in `add(Omega T)` and
`I` in `add(T)`. These are equivalent-strength criteria, not a proof
that the required projective and filtration always exist.

More specifically, define `Z_0=A_A` and `Z_(j+1)=E(Z_j)/Z_j` using
injective envelopes. For `n>=1`, all these conditions are equivalent
to `Omega^(n-1) Z_n` belonging to `add(Omega^(n-1)T)`.
At `n=2` the canonical pullback always gives
`0->Omega Z_2->Z_1 direct-sum P(Z_2)->E(Z_1)->0`, where `P(Z_2)`
is the projective cover; the unresolved requirement is membership
of its kernel in `add(Omega T)`.

Evidence:
- [2026-09-05-155643](notes/2026-09-05-155643-canonical-syzygy-test-and-free-complement-obstruction.md),
  Theorem 1 and the canonical pullback construction.
- [2026-09-05-153229](notes/2026-09-05-153229-projectively-stabilized-ordered-filtration.md),
  Theorem 2 and the projective-stabilization lemma.
- [2026-07-24-201519](notes/2026-07-24-201519-star-is-equivalent-the-single-orthogonality-form.md),
  the long exact sequence, duality and carrier pushout.
- [2026-09-05-135033](notes/2026-09-05-135033-cotilting-repair-and-finite-window-symmetry.md), section 2, the repaired implication and general-n scope.

Dependencies: claim 23; ordinary duality and dimension shifting.

<!-- former claim 30 -->

### 30. Trace annihilation and the tail transform law

Status: proved/agent

Statement: (a) (Any f.d. algebra.) The trace ideal
`𝔷 := tr_{E(A_A)}(A)` is two-sided and annihilates
`Ext^i(W, A)` for every right `W` and `i ≥ 1`; mirror for
`𝔷' := tr_{E(_A A)}(A)` on left Ext. `A/𝔷 ≅ \overline{End}(A_A)` and
`A/𝔷' ≅ \underline{End}(D(A)_A)`; the trace
is all of `A` iff `A` is selfinjective. All obstruction spaces
are `A/𝔷`-modules; `𝔷·γ^2 = 0`. If `r(𝔷) = {b : 𝔷b = 0} = 0`
then no torsionless chain terminal exists (horn (A*) dies on
such algebras). (b) (Any algebra.) Tail transform: for reduced
left `E`, `W^+ := Tr E` has `Ext^1(W^+, A) ≅ ker(can_E)`,
`Ext^2(W^+, A) ≅ coker(can_E)`, and `Ext^j(W^+, A) ≅
Ext^{j-2}(E*, A)` for `j ≥ 3`. (c) At `id(_A A) = 2`: a (B*)
fixed point has PURE tail — `Ext^{≥2}(Tr E, A) = 0` — and its
cascade partner is a SPIKE witness (single nonvanishing
`Ext^3 ≅ E`); an (A*) halt has zero tail (re-derivation of
claim 29(b)).

Evidence:
- [Corrected first-cosyzygy Ext scope; trace annihilation is retained](notes/2026-09-09-014308-canonical-injective-trace-and-corrected-ext-scope.md)
- [`2026-07-25-082612-trace-annihilation-and-the-tail-transform-law.md`](notes/2026-07-25-082612-trace-annihilation-and-the-tail-transform-law.md)
  (Theorems HH1, HH4, Proposition HH2, Corollaries HH3, HH5)

Dependencies: claims 22, 23, 24, 27, 28, 29

<!-- former claim 34 -->

### 34. The trace annihilator vanishes exactly at positive dominant dimension

Status: proved/agent

Statement: For any f.d. algebra `A`, TFAE: (1) `r(𝔷) = 0` for
`𝔷 = tr_{E(A_A)}(A)`; (2) `E(A_A)` is torsionless; (3) `E(A_A)` is
projective; (4) `domdim(A_A) ≥ 1`. (Upgrades claim 32(a)'s first
arrow to an equivalence; key step: `ker(φ∘ι) = r(𝔷)` for the
assembled evaluation map `φ : E(A_A) → A^N`, plus essentiality of
`A` in its envelope.) Hence at `id(_A A) = 2` the horn-(A*)
battlefield is EXACTLY `domdim(A_A) = 0`, where `r(𝔷) ≠ 0` always —
the HH3 route and the dominant-dimension route coincide. The open
converse of claim 32(a) collapses to: does a projective-injective
right module force `domdim(A_A) ≥ 1`? (Refuted: claim 35.)
Literature flag: `domdim(A_A) ≥ 1` is the QF-3 property, and
torsionless-envelope characterizations of QF-3 are classical
(Colby–Rutter school, unaudited locally); the campaign content is
the `r(𝔷) = 0` coordinate and the exact-battlefield corollary.

Evidence:
- [`2026-07-29-101515-trace-annihilator-equals-dominant-dimension.md`](notes/2026-07-29-101515-trace-annihilator-equals-dominant-dimension.md)
  (Theorem II11, Corollary II11.1)

Dependencies: claims 30, 32
Date: 2026-07-29T10:15:15+09:00
Agent: claude
Type: proof

<!-- former claim 35 -->

### 35. A projective-injective does not force positive dominant dimension

Status: proved/agent (hand proof over any field; machine-verified over
GF(2))

Statement: The chain of claims 32(a)/35 is strict at its second
arrow: `A = kQ/(αδ, δγ, γ²)` for `Q : 1 →α 2 →δ 3` with loop
`γ` at `3` is a connected 6-dimensional algebra with `P(1) ≅ I(2)`
projective-injective, yet `E(A_A) = I(2) ⊕ I(3) ⊕ I(3)` is not
projective: `domdim(A_A) = 0` and `r(𝔷) ≠ 0` (over GF(2):
`dim 𝔷 = 4`, `dim r(𝔷) = 2`). Hence the proj-injective case split
(claim 31(a)) is strictly finer than the domdim dichotomy (claim
34), and the `∃ proj-inj ⟺ domdim ≥ 1` coincidence on the 142
calibration anchors (claim 32(c)) is stratum-specific.

Evidence:
- [`2026-07-29-101822-projinj-without-positive-domdim.md`](notes/2026-07-29-101822-projinj-without-positive-domdim.md)
- verification program:
  `experiments/gorenstein-symmetry-proof/verify-projinj-without-domdim-counterexample.py`

Dependencies: claims 31, 32, 34
Date: 2026-07-29T10:18:22+09:00
Agent: claude
Type: proof + computation

<!-- former claim 38 -->

### 38. The socle part of l(𝔷') is the non-projective socle of E(_A A)

Status: proved

Statement: For any f.d. algebra `A`, with `J⁰ = E(_A A) = ⊕ I_i`
(indecomposable summands): `soc(_A A) ∩ l(𝔷') = ⊕_{I_i not
projective} soc(I_i)`. Also `l(𝔷') = A ∩ Rej_{J⁰}(A)`.
Consequently: `soc(_A A)·𝔷' = 0` ⟺ no summand of `E(_A A)` is
projective ⟺ `A` has no left projective-injective ⟺ `𝔷' ⊆ rad A`;
and at `domdim(_A A) ≥ 1` the intersection is 0. The claim-37(c1)
pin `U_S ⊆ l(𝔷') ∩ soc(_A A)` is equivalent to proj-injective-socle
avoidance (claim 36(c2)) — it is vacuous on any counterexample
without left proj-injectives and is not an independent pin. The
P-30 empirical profiles (`soc ⊆ l(𝔷')` on the 5 domdim-0 anchors,
`l(𝔷') = 0` on the 4 domdim-2 anchors) are theorems; route (i)'s
only live edge is `𝔞 ∖ 𝔷'` or the witness origin.

Evidence:
- [`2026-07-29-104221-socle-trace-annihilator-is-the-nonprojective-socle.md`](notes/2026-07-29-104221-socle-trace-annihilator-is-the-nonprojective-socle.md)
- machine consistency: `data/gorenstein-symmetry-proof/fake-lock-probe-id2-gf2-loewy4.json` (P-30 probe)

Dependencies: claims 1, 31, 35, 36, 37
Date: 2026-07-29T10:42:21+09:00
Agent: claude
Type: proof

<!-- former claim 40 -->

### 40. Injective trace and the first-cosyzygy Ext sequence

Status: proved/agent

Statement: Let A be any finite-dimensional algebra, I⁰=E(A_A),
Z₁=I⁰/A, T=D(A), and M a finite right A-module. Evaluation at
1 has image Tr_(I⁰)(M)=Tr_T(M), and there is a natural exact
sequence of k-vector spaces
0→M/Tr_T(M)→Ext¹_A(Z₁,M)→Ext¹_A(I⁰,M)→0.
In particular M/Tr_T(M)≅Ext¹_A(Z₁,M) when Ext¹_A(I⁰,M)=0,
as holds for M∈T^{perp>0}. Without any Ext restriction, evaluation
is surjective exactly when M is a quotient of a finite sum of
copies of T. Injectivity of I⁰ alone does not remove the final
Ext term.

Evidence:
- [Exact sequence, equality of traces and hereditary counterexample](notes/2026-09-09-014308-canonical-injective-trace-and-corrected-ext-scope.md)
- [Original evaluation and Fac argument, with the correction above](notes/2026-07-29-111839-the-fac-form-receivers-are-nontorsionless-perp-modules.md)

Dependencies: the injective-envelope extension property and the
long exact Hom–Ext sequence.

<!-- former claim 47 -->

### 47. GSC is exactly left weak Gorensteinness at finite left id, at every n

Status: proved (part (a) and conditions (2)-(9) proved/literature:
part (a) is Huang arXiv:2408.05468 Proposition 4.7 first assertion
(re-proved independently here, attribution corrected 2026-07-31 in
P-42); conditions (2)-(9) are Ringel--Zhang arXiv:1808.01809v2
Theorem 1.2 and Corollary 2 of 1.4; the rest proved/agent)

Statement: (a) (Side-crossed free half.) For any finite-dimensional
algebra, `id(A_A) < ∞` implies `A` is left weakly Gorenstein; mirrored,
`id(_AA) < ∞` implies `A` is right weakly Gorenstein. (b) Let
`id(_AA) = n < ∞`. TFAE: (1) `id(A_A) < ∞` (then `= n`); (2) `A` left
weakly Gorenstein (`⊥A = gp(A)`); (3) every `X ∈ ⊥A` is torsionless;
(4) every `X ∈ ⊥A` is reflexive; (5) `φ_X` surjective for every
`X ∈ ⊥A`; (6) `X^*` semi-Gorenstein-projective for every `X ∈ ⊥A`;
(7) `Ext^1(X^*, A_A) = 0` for every `X ∈ ⊥A`; (8)
`Ext^1(Tr X, A_A) = 0` for every `X ∈ ⊥A`; (9) `⊥A` is a Frobenius
exact subcategory; (10) `DA^⊥ ⊆ Fac(add DA)` (right modules);
(11) every `∞`-torsionfree right module is Gorenstein-projective;
(12) `lGgldim(A) < ∞`; (13) `Ω^n M` is Gorenstein-projective for every
left module `M` (conditions (11)-(13) added 2026-07-31 in P-48, see
claim 56(b),(d)); (14) `Ω^n(A/rad A)` is Gorenstein-projective — a
FINITE test (added 2026-07-31 in P-49, see claim 57). At `n=2`,
the Fac criterion also follows from claims 24 and 40. (c) A GSC counterexample is
exactly an algebra with `id(_AA) < ∞` that is not left weakly
Gorenstein. (d) (Gap form, generalizing claim 26 to all `n`.) If for
some `N ≥ 1` every right module `W` with `Ext^{1..N}(W, A) = 0` has
`Ext^{N+1}(W, A) = 0`, then `id(_AA) < ∞` implies `id(A_A) < ∞`;
consequently a counterexample carries, for every `j`, a right module
`Tr(Ω^j X)` of grade exactly `j + 1` whose first nonvanishing Ext is
the fixed space `t(X)`.

Evidence:
- [`2026-07-31-202648-weak-gorensteinness-is-the-general-n-kernel.md`](notes/2026-07-31-202648-weak-gorensteinness-is-the-general-n-kernel.md)
  (Lemma RZ0, Theorems RZ1, RZ2, Corollaries RZ3, RZ4; audit of
  arXiv:1808.01809v2 with line locators: Theorem 1.2 at lines 129-142
  with proof 465-506, Corollary 2 at 195-199, Question 8.2 at
  2014-2060)

Dependencies: claim 4 (Theorem F) for (2) ⟹ (1); ordinary
`k`-duality for (3) ⟺ (10); Zaks equality
Date: 2026-07-31T20:26:48+09:00
Agent: claude
Type: proof + literature

<!-- former claim 50 -->

### 50. Visibility of the failure, three new known classes, two audit verdicts

Status: proved/literature (Huang arXiv:2408.05468 Theorems 4.6, 4.9,
4.10 and the ultimately-closed note at lines 938-971; leaves
[H1, Corollaries 3, 4], [HT, Lemma 3.4 / Theorem 2.4] not audited
locally). Audit verdicts: agent-checked.

Statement: (a) (Auslander-type criterion.) If `id(_AA) < ∞` then `A`
is Gorenstein ⟺ `_AA ∈ G_∞(m)` for some `m` ⟺ every indecomposable
injective left module occurring in the minimal injective coresolution
of `_AA` has finite projective dimension. (b) (Visibility.) Hence a
GSC counterexample with `id(_AA) = n` has an indecomposable summand
of some `E^i(_AA)`, `0 ≤ i ≤ n`, of infinite projective dimension;
dually the minimal projective resolution of the right module `D(_AA)`
(length exactly `n`) contains an indecomposable projective right
module of infinite injective dimension. (c) (New known classes.) GSC
holds for: left quasi Auslander algebras (`_AA ∈ G_∞(1)`); algebras
with `_AA ∈ G_∞(m)` and `A_A ∈ G_∞(m')^op` (WGSC too); and every
algebra such that `_AA` and `A_A` have ultimately closed injective
coresolutions — in particular every algebra of ultimately closed
type: finite global dimension, radical square zero,
representation-finite, torsionless-finite (so all of claim 48(a)),
and Loewy length `m` with `A/J^{m-1}` representation-finite. Hence a
counterexample of Loewy length `m` has `A/J^{m-1}`
representation-infinite. (d) (Audit verdicts.) Becerril
arXiv:2602.00932 Propositions `CorSpli`(ii) and `CorSilp`(ii)
"confirm GSC" for Artin algebras only vacuously: over a noetherian
ring strongly FP-injective = injective, so `Proj ⊆ SFI^∨` says
`id(_AA) < ∞`, and `Inj ⊆ Flat^∧` forces
`pd(_A D(A)) = id(A_A) < ∞` because `D(A)` is finitely generated; in
both propositions both self-injective dimensions are finite by
hypothesis. The general-ring statements are genuine; GSC is untouched.

Evidence:
- [`2026-07-31-204808-free-auslander-type-half-and-syzygy-tower-collapse.md`](notes/2026-07-31-204808-free-auslander-type-half-and-syzygy-tower-collapse.md)
  (§5 Theorem P42-3 and visibility corollary, §6 imports, §7 Becerril
  verdict; locators: Huang Theorem 4.6 at 773-811, 4.9 at 854-877,
  4.10 at 879-905, ultimately closed at 938-971; Becerril `CorSpli`
  at 406-425, `CorSilp` at 500-522, SFI definition at 307)

Dependencies: claims 4, 47, 48
Date: 2026-07-31T20:48:08+09:00
Agent: claude
Type: literature + proof

<!-- former claim 51 -->

### 51. The obstruction tower lies in the right infinite-syzygy category

Status: proved/agent (Proposition (d) carries the unaudited leaf
[HI, Theorem 3.4] through P-42 (F3); (a)-(c) are self-contained)

Statement: (a) (id-free) If `X ∈ ⊥(_AA)` then every term `K_i` of the
dual complex `0 → X^* → P_0^* → P_1^* → ⋯` is an infinite-syzygy right
module; in particular `X^*` and `Tr(Ω^j X) ≅ K_{j+2}` lie in
`Ω^∞(mod A^op)` for every `j ≥ 0`. Hence if `t(X) ≠ 0` the whole
obstruction tower `W_j = Tr(Ω^j X)` lies in `Ω^∞(mod A^op)` with
`Ext^{1..j}(W_j, A) = 0` and `Ext^{j+1}(W_j, A) ≅ t(X) ≠ 0`.
(b) (id-free) `Ω^∞(mod A^op) = gp(A^op)` implies `A` is left weakly
Gorenstein; at `id(_AA) < ∞` the two are equivalent (claim 49), so
both are then equivalent to GSC. (c) Claim 47(d) sharpens: it suffices
that for some `N ≥ 1` every `W ∈ Ω^∞(mod A^op)` with
`Ext^{1..N}(W, A) = 0` has `Ext^{N+1}(W, A) = 0`. (d) At
`id(_AA) = n < ∞` the LEFT tower collapses for free:
`Ω^∞(mod A) = gp(A)`; the unconditional half is
`Ω^∞(mod A) ⊆ ⊥(_AA)`. Sandwich picture: on each side
`gp ⊆ Ω^∞ ⊆ ⊥`, with the free equality on opposite sides
(`Ω^∞ = gp` on the left, `⊥ = gp` on the right); GSC is the missing
inclusion, and `Tr` exchanges the two forms.

Evidence:
- [`2026-07-31-205907-the-obstruction-tower-lives-in-the-infinite-syzygy-category.md`](notes/2026-07-31-205907-the-obstruction-tower-lives-in-the-infinite-syzygy-category.md)
  (Lemma P43-1, Corollaries P43-2, P43-3, Proposition P43-4)

Dependencies: claims 47 (Lemma RZ0), 50; Auslander--Bridger
`gp = ⊥A ∩ T`
Date: 2026-07-31T20:59:07+09:00
Agent: claude
Type: proof

<!-- former claim 52 -->

### 52. GSC is the left-right transfer of "acyclic implies totally acyclic"

Status: proved/literature (all ingredients audited or elementary; no
unaudited leaf). Source: Wang--Li--Hu--Zhu arXiv:2506.23277,
Proposition `lem:lem1501`(i) at lines 457-467 and Lemma
`lem: lemactac120701`(i) at 469-481 (= Gedrich--Gruenberg 4.1),
Theorem A at 237-249 with proof at 487-499.

Statement: Let `A` be an Artin algebra with `id(_AA) = n < ∞`. Free:
(a) every acyclic complex of projective LEFT `A`-modules is totally
acyclic (`silp(A) = n < ∞`); (b) `Ω^n(mod A^op) ⊆ Ω^∞(mod A^op)`,
i.e. every `Ω^n M` on the right is a cycle of an acyclic complex of
projectives (`spli(A^op) = n < ∞`). Equivalence: TFAE (1) `A` is
Gorenstein, with `id(A_A) ≤ n`; (2) every acyclic complex of finitely
generated projective RIGHT `A`-modules is totally acyclic; (3) every
cycle of such a complex is Gorenstein-projective; (4) every acyclic
complex of finitely generated injective LEFT `A`-modules is totally
acyclic. Consequences: `gl.Gpd(A^op) = id(A_A)` and
`Gpd_{A^op}(M) = sup{i : Ext^i_{A^op}(M, A) ≠ 0}`, so GSC at
`id(_AA) < ∞` says exactly that `A` is right Gorenstein regular; the
collapse `Ω^∞(mod A^op) = gp(A^op)` of claim 49(3) is equivalent to
`Ω^n(mod A^op) ⊆ gp(A^op)`. This supersedes the proof of claim 49
(the leaf-carrying Huang Lemma 4.1 route) with an elementary one and
sharpens its bound from `id(A_A) ≤ n + m` to `id(A_A) ≤ n`.

Evidence:
- [`2026-07-31-210806-gsc-is-left-right-transfer-of-total-acyclicity.md`](notes/2026-07-31-210806-gsc-is-left-right-transfer-of-total-acyclicity.md)
  (§1 source locators, §3 free facts (a) and (b) with proofs, §4
  Theorem P44 and consequences, §5 attribution)

Dependencies: claim 47 (free half `⊥(A_A) ∩ mod A^op = gp(A^op)`);
Zaks equality; Gedrich--Gruenberg 4.1
Date: 2026-07-31T21:11:03+09:00
Agent: claude
Type: proof + literature

<!-- former claim 53 -->

### 53. Periodic normal form: GSC is one short exact sequence

Status: proved/literature (reduction is Estrada--Fu--Iacob
arXiv:1603.03850 Proposition 1, lines 293-302, via the averaging
complex of Christensen--Holm / Fu--Herzog; the rest is elementary and
self-contained). Audit verdicts: agent-checked.

Statement: Call `M` `Proj`-periodic if `0 → M → P → M → 0` is exact
with `P` projective; then `Ext^i(M, N) ≅ Ext^{i+1}(M, N)` for all
`i ≥ 1` and every `N`, naturally. Let `id(_AA) = n < ∞`. (a) TFAE:
`A` is Gorenstein; every `Proj`-periodic RIGHT `A`-module is
Gorenstein-projective; every `Proj`-periodic right module `M` has
`Ext^1_{A^op}(M, Q) = 0` for all projective right `Q`. Modules here
are arbitrary (the reduction uses infinite direct sums). (b) FREE:
every `Proj`-periodic LEFT module is Gorenstein-projective (because
`id(_AQ) ≤ n` for projective left `Q`), and every `Inj`-periodic
RIGHT module is Gorenstein-injective (because `pd(E_A) ≤ n` for
injective right `E`, i.e. (F2)). So the whole conjecture is the
asymmetry of one constant Ext group: for periodic `M`,
`Ext^{≥1}(M, A)` vanishes iff the coefficient `A` has finite injective
dimension on that side. (c) (Refutation target, finitely generated.)
If `id(_AA) < ∞` and some finitely generated non-projective right
module has `Ω^p M ≅ M` and `Ext^i_{A^op}(M, A) ≠ 0` for some `i ≥ 1`,
then GSC fails; equivalently, over every algebra with `id(_AA) < ∞`
each `Ω`-periodic finitely generated right module is
Gorenstein-projective. The finitely generated statement does not
imply GSC. (d) The obstruction `Ê(N) := Ext^{≥1}_{A^op}(M, N)` is a
period-1 cohomological functor vanishing on all modules of finite
injective dimension, with `Ê(N) ≅ Ê(Ω^{-1}N)`; the free hypothesis
enters only as `Ê(D(A)) = 0` together with `pd(D(A)_A) = n`.
(e) Audit: EFI Theorem 4 (lines 507-536) is the arbitrary-module
version of claim 52's `(2) ⟺ (4)`; EFI Theorem 7 (727-745) needs
total acyclicity on BOTH sides and its class (Auslander condition) is
already known via claim 50(c) — no new class.

Evidence:
- [`2026-07-31-212544-gsc-collapses-to-one-periodic-short-exact-sequence.md`](notes/2026-07-31-212544-gsc-collapses-to-one-periodic-short-exact-sequence.md)
  (§2 reduction, §3 Theorem P45-1, §4 Corollary P45-2, §5 the `Ê`
  package, §6 cross-checks and the [EJ, Prop 9.1.6] flag)

Dependencies: claim 52 (P44 (2) ⟹ (1)); (F2) from claim 49
Date: 2026-07-31T21:25:44+09:00
Agent: claude
Type: proof + literature

<!-- former claim 54 -->

### 54. Periodic witnesses and the transpose-torsion form

Status: proved/agent (all parts self-contained; the audit verdict is
agent-checked)

Statement: (a) (id-free) A finitely generated `Proj`-periodic right
module `M` with `Ext^1_{A^op}(M, A) = 0` is Gorenstein-projective.
Hence no `Ω`-periodic module is a Ringel--Zhang witness (semi-
Gorenstein-projective but not Gorenstein-projective): the `Λ(q)`
failure shape and the periodic failure shape are disjoint. (b) On a
GSC counterexample the periodic witness of claim 53 is the P-43 tower
packaged as one module, `M = ⊕_{j≥0} Tr(Ω^j X)`, with
`Ext^1(M, A) ≠ 0` coming from `t(X)`. (c) For `Proj`-periodic `M` and
projective `Q`, `Ext^1(M, Q) = coker(Hom(P, Q) → Hom(M, Q))`, so the
kernel says every map `M → A` extends along `M ⊆ P`; for period 1 and
finitely generated `M`,
`ℓ Ext^1(M, A) = 2 ℓ Hom(M, A) − ℓ Hom(P, A)` with `ℓ P = 2 ℓ M`.
(d) `Ext^1_{A^op}(M, A) ≅ t(Tr M)` (Auslander--Bridger at `X = Tr M`),
via the exact sequence
`0 → Ext^1(M, A) → Tr M → P_2^* → Tr(ΩM) → 0`; so claim 53(c) reads
"at `id(_AA) < ∞`, `Tr M` is torsionless for every finitely generated
`Ω`-periodic right module `M`" — the kernel's shape over a family
disjoint from the known id-free obstruction. Every natural transport
of a periodic right module (`D(M)`, `M^+`) lands on the target side,
and `Tr M` is periodic only when the obstruction already vanishes.
(e) (Audit verdict.) Bazzoni--Cortés-Izurdiaga--Estrada
arXiv:1704.06672 and the whole Benson--Goodearl/Simson/Šťovíček
periodicity circle are VACUOUS over Artin algebras: flat = projective
(perfect ring), every module is cotorsion, the periodic sequence is
never pure, and their `c:GorInj`(3) hypothesis contains `I = A_A` and
so already asserts `id(A_A) < ∞`.

Evidence:
- [`2026-07-31-213254-periodic-witnesses-and-the-transpose-torsion-obstruction.md`](notes/2026-07-31-213254-periodic-witnesses-and-the-transpose-torsion-obstruction.md)
  (§1 verdict with locators, §2 Lemma P46-1 and witness identification,
  §3 extension and numerical form, §4 transpose-torsion form)

Dependencies: claims 51 (P-43 tower), 54; Auslander--Bridger
`t(X) ≅ Ext^1(Tr X, A)`
Date: 2026-07-31T21:32:54+09:00
Agent: claude
Type: proof + literature

<!-- former claim 55 -->

### 55. A 4-dimensional periodic non-Gorenstein-projective witness

Status: proved/agent (hand computation, fully written out in the note)

Statement: Let `A = kQ/(α², βα)` with `Q` = two vertices, a loop
`α : 1 → 1` and an arrow `β : 1 → 2`; `dim_k A = 4`, `J² = 0`. Then
`M = S_1 ⊕ P(2) = Ω(S_1)` satisfies `0 → M → A → M → 0` exactly, so
`M` is `Proj`-periodic, and `dim Ext^1_A(M, A) = 2 ≠ 0`, so `M` is
NOT Gorenstein-projective; `⋯ → A → A → ⋯` is then an explicit
acyclic, non-totally-acyclic complex of finitely generated
projectives. The same holds on the right with `S_1^r`
(`dim Ext^1_{A^op}(S_1^r, A) = 1`). Both self-injective dimensions are
infinite: `pd(S_2^r) = ∞` gives `id(_AA) = ∞`, and `pd(D(e_2A)) = ∞`
gives `id(A_A) = ∞`; `A` lies in the known GSC class `J² = 0`.
Consequences: (a) the filter of claim 53(c) is non-vacuous;
(b) the one-line proof of claim 53(b) is sharp — the free left
statement fails here, exactly because `id(_AA) = ∞`; (c) for `J² = 0`
algebras `Ω` acts on semisimple modules by the arrow-count matrix, so
periodicity is a linear-algebra condition and such algebras form a
cheap test family; (d) a GSC counterexample's periodic witness is
either infinitely generated (claim 54(b)) or a finitely generated
`Ω`-periodic module with non-torsionless transpose (claim 54(d)), and
this example shows the second shape is realisable in principle.

Evidence:
- [`2026-07-31-213934-a-four-dimensional-periodic-non-gorenstein-projective-witness.md`](notes/2026-07-31-213934-a-four-dimensional-periodic-non-gorenstein-projective-witness.md)
  (§1 algebra, §2 the periodic module and the Ext computation, §3 both
  self-injective dimensions, §4 consequences)

Dependencies: claims 53, 54
Date: 2026-07-31T21:39:34+09:00
Agent: claude
Type: example

<!-- former claim 56 -->

### 56. GSC is finiteness of the Gorenstein global dimension, with a simple-module test

Status: proved/agent (quiver part from Ringel--Zhang arXiv:1808.01809v2
section 4, audited with locators; Ggldim part proved here modulo the
cited Bennis--Mahdou arXiv:math/0611358v4 Theorem 1.1, itself audited
at proof level with two unaudited Holm leaves)

Statement: (a) (Quiver form.) `A` is left weakly Gorenstein iff its
`Ω℧`-quiver has no component of type `-ℕ`; `A` is right weakly
Gorenstein iff it has no component of type `ℕ`. Hence at
`id(_AA) = n < ∞` the quiver has no `ℕ`-component (free) and GSC says
it has no `-ℕ`-component, i.e. every component is `A_n`, `Ã_n` or `Z`.
The two shapes are exchanged by `A`-duality (RZ 4.5(4),(5)). The
counterexample tower `Tr(Ω^j X)` of claim 47(d) is precisely a
`ℕ`-component of the `Ω℧`-quiver of `A^op`, with `grade = j+1` as its
coordinate. (b) `A` is left weakly Gorenstein iff every
`∞`-torsionfree right `A`-module is Gorenstein-projective; so at
`id(_AA) < ∞`, GSC is the Auslander--Bridger implication
"`∞`-torsionfree implies totally reflexive" for right modules, an
implication false in general (Jorgensen--Şega). (c) For any ring,
`lGgldim(R) = n < ∞` implies `id(_RR) ≤ n` and `pd(E) ≤ n` for every
injective left module `E`; hence an artin algebra is Gorenstein iff
`lGgldim(A) < ∞`, and then `lGgldim(A) = id(_AA) = id(A_A)`.
(d) (Kernel, syzygy form.) At `id(_AA) = n < ∞`, TFAE: GSC for `A`;
`lGgldim(A) < ∞`; `lGgldim(A) ≤ n`; `Ω^n M` is Gorenstein-projective
for every (not necessarily finitely generated) left module `M`. Since
`id(Q) ≤ n` for every projective `Q`, those `n`-th syzygies already lie
in `⊥(Proj)`, so this is claim 47(b)(2) restricted to `n`-th syzygies
at the cost of big modules. (e) (Finitely generated shadow.) For an
artin algebra `sup{G-dim M : M ∈ mod A} = G-dim(A/J)`, so at
`id(_AA) = n < ∞` the conditions "every finitely generated left module
has finite `G`-dimension", "every simple left module has finite
`G`-dimension" and "`Ω^n S ∈ gp(A)` for every simple `S`" agree and are
implied by GSC. This is a finite computable necessary condition for
GSC on any given algebra; each `Ω^n S` is automatically
semi-Gorenstein-projective, so the test is whether `Ω^n S` is
`∞`-torsionfree. (f) (Dichotomy.) A GSC counterexample either has a
simple `S` with `Ω^n S ∉ gp(A)`, or is a non-Gorenstein artin algebra
all of whose finitely generated modules have finite `G`-dimension. The
second horn is EMPTY over an artin algebra (claim 57, recorded
2026-07-31 in P-49: `rad A` is nilpotent, so the finitely generated
and arbitrary-module forms agree); hence the test in (e) is an
equivalence, not merely a necessary condition, and a counterexample
must fail it. For artin algebras claim 57 also supersedes (c) as the
preferred citation, since it avoids the Bennis--Mahdou route and its
two unaudited Holm leaves.

Evidence:
- [`2026-07-31-215928-gorenstein-global-dimension-and-the-simple-module-test.md`](notes/2026-07-31-215928-gorenstein-global-dimension-and-the-simple-module-test.md)
  (§1 quiver dictionary with RZ locators 640-1042, Lemmas P48-1/2,
  Theorem P48-3; §2 Proposition P48-4; §3 Bennis--Mahdou audit with
  locators, Lemmas P48-5/6, Theorem P48-7, Corollary P48-8; §4 Lemma
  P48-9, Corollary P48-10, the dichotomy)

Dependencies: claims 4, 47 (both halves), 52 (the tower), 54, 55;
Ringel--Zhang section 4; Bennis--Mahdou Theorem 1.1
Date: 2026-07-31T21:59:28+09:00
Agent: claude
Type: proof + literature

<!-- former claim 57 -->

### 57. GSC is a finite test on the simple modules

Status: proved (literature: Xiao-Wu Chen, arXiv:1712.04587v1, the
Corollary at lines 2657-2670 — "artin algebra Gorenstein iff
`gl.GP.dim A < ∞`", attributed to Auslander--Reiten, Progress in Math.
95 (1991), Prop. 4.2 and Beligiannis, J. Algebra 288 (2005), Prop.
3.10 — together with the Proposition at 2702-2717 reducing
`gl.GP.dim A` to the simples; assembled here)

Statement: Let `A` be an artin algebra with `id(_AA) = n < ∞`. TFAE:
(1) `A` is Gorenstein (GSC holds for `A`, and `id(A_A) = n`);
(2) every simple left `A`-module has finite Gorenstein-projective
dimension; (3) `GP.dim(S) ≤ n` for every simple left `S`; (4) `Ω^n S`
is Gorenstein-projective for every simple left `S`; (5)
`Ω^n(A/rad A) ∈ gp(A)`. So GSC per algebra is a FINITE test, and the
conjecture reads: for every artin algebra with `id(_AA) = n < ∞`,
`Ω^n(A/rad A)` is Gorenstein-projective. The reduction to the simples
works because `rad A` is nilpotent, so EVERY module — big ones
included — has a finite filtration with semisimple factors; this is
exactly the step that fails over general rings and closes horn (ii) of
claim 56(f) (the second horn is empty). Shape of the test: `Ω^n S` is
semi-Gorenstein-projective for free, and torsionless for free when
`n ≥ 1`, so the content is that `Ω^n S` is `m`-torsionfree for every
`m`, the first open layer being reflexivity of `Ω^n S`. Counterexample
anatomy: a counterexample must have a SIMPLE `S` with `Ω^n S`
semi-Gorenstein-projective and not Gorenstein-projective; the witness
of claim 47(b)(3) and the tower of claim 47(d) may be taken to be
generated by that simple. Special case: for CM-free algebras GSC says
exactly that `id(_AA) < ∞` implies `gl.dim A < ∞`.

Evidence:
- [`2026-07-31-220634-gsc-is-a-finite-test-on-the-simple-modules.md`](notes/2026-07-31-220634-gsc-is-a-finite-test-on-the-simple-modules.md)
  (§1 audit with locators 1653-2717, §2 Theorem P49-1 with proof, §3
  the shape of the test, §4 counterexample anatomy, §5 effect on
  claim 56)

Dependencies: claims 47, 56; Chen's survey as audited
Date: 2026-07-31T22:06:34+09:00
Agent: claude
Type: proof + literature

<!-- former claim 58 -->

### 58. Syzygy-finite algebras are left weakly Gorenstein

Status: proved/agent (all inputs are Ringel--Zhang arXiv:1808.01809v2
2.3, 3.3, 4.1 Corollary, 4.5(3), audited verbatim; the argument is new)

Statement: (a) (Orbit-repetition criterion.) If for every
indecomposable non-projective semi-Gorenstein-projective module `M`
the set `{Ω^m M : m ≥ 0}` is finite up to isomorphism, then `A` is
left weakly Gorenstein. Proof: the `Ω℧`-arrows `[Ω^m M] → [Ω^{m+1}M]`
all exist by RZ 3.3, a repetition makes the component an oriented
cycle, and every vertex of an `Ã_n` component is Gorenstein-projective
by RZ 4.5(3). Ringel--Zhang's Theorem 1.3 is the instance where the
finite set is the indecomposable torsionless semi-Gorenstein-projective
modules. (b) `Ω^1(mod A)` is exactly the class of torsionless modules,
so torsionless-finite = 1-syzygy-finite, and every torsionless-finite
algebra is syzygy-finite. (c) Every syzygy-finite artin algebra
(`Ω^d(mod A)` representation-finite for some `d ≥ 0`) is left weakly
Gorenstein. (d) Hence a syzygy-finite algebra with `id(_AA) < ∞` is
Gorenstein (claim 4); this subsumes the torsionless-finite class of
claim 48(a) and covers every monomial algebra with `id(_AA) < ∞`, the
monomial case resting on the standard but here-unaudited fact that
monomial algebras are syzygy-finite. (e) Counterexample anatomy: a GSC
counterexample has `Ω^d(mod A)` representation-infinite for EVERY `d`,
and carries a simple `S` such that some indecomposable summand of
`Ω^n S` has an infinite non-repeating `Ω`-orbit of
semi-Gorenstein-projective indecomposables. (f) (Sharpness.)
Ringel--Zhang's `Λ(q)` has `J³ = 0` (computed: its only degree-2 basis
elements are `yx` and `xz`, and every product of a generator with them
vanishes), and for `o(q) = ∞` it is not left weakly Gorenstein. Hence
`Λ(q)` is NOT syzygy-finite — `Ω^d(mod Λ(q))` is representation-
infinite for every `d` — and the orbit-repetition mechanism cannot be
extended to Igusa--Todorov algebras, which contain the `rad³ = 0`
class. Since `rad² = 0` algebras are left weakly Gorenstein, Loewy
length 3 is exactly where left weak Gorensteinness starts to fail.

Evidence:
- [`2026-07-31-222012-syzygy-finite-algebras-are-left-weakly-gorenstein.md`](notes/2026-07-31-222012-syzygy-finite-algebras-are-left-weakly-gorenstein.md)
  (§1 mechanism and Lemma P50-1, §2 Theorem P50-2 and Corollary P50-3,
  §3 scope and unaudited leaf, §4 counterexample anatomy, §5 sharpness
  via `Λ(q)`; RZ 6.1 at the `\bf 6.1` block of arXiv:1808.01809v2)

Dependencies: claims 4, 47, 48(a), 58; Ringel--Zhang 2.3/3.3/4.1/4.5
Date: 2026-07-31T22:20:12+09:00
Agent: claude
Type: proof

<!-- former claim 59 -->

### 59. The finite test concentrates at the top Ext; its first layer is a grade condition

Status: proved/agent (self-contained; uses claim 47(b), claim 57, and
Ringel--Zhang 4.4)

Statement: Let `A` be artin with `id(_AA) = n < ∞` and put
`e(M) = sup{i ≥ 0 : Ext^i(M,A) ≠ 0} ∈ {-∞, 0, …, n}`.
(a) (SNC.) If some nonzero f.g. left `M` has `e(M) = -∞` then `M` is
semi-Gorenstein-projective and non-torsionless, so `A` is not left
weakly Gorenstein and `id(A_A) = ∞`. Hence GSC implies the Strong
Nakayama Conjecture (Colby--Fuller) on the whole range
`id(_AA) < ∞`, and the Generalized Nakayama Conjecture
(Auslander--Reiten) there, GNC being exactly `e(S) ≥ 0` for all
simples. This is the general-`n` form of claim 29(d).
(b) (Free layers.) If `e = e(S) ≥ 1` then `Ω^m S` is
`(m - e + 1)`-torsionfree for every `m ≥ e`, because the syzygy
sequences above position `e` are left `add(A)`-approximation
sequences.
(c) (Sharpened test.) `A` is Gorenstein iff for every simple `S` one
has `e(S) ≥ 0` and `Ω^{e(S)}S` is Gorenstein-projective; and then
`GP.dim S = e(S)` and `max_S e(S) = n`. So the test modules of claim
57 may be lowered from the uniform position `n` to the position of
the top nonvanishing Ext.
(d) (Layer 1, computed.) For a simple `S` with `e = e(S) ≥ 2` and
`G = Ω^e S`:
`coker(φ_G : G → G**) ≅ Hom_{A^op}(Ext^e_A(S,A), A)`,
i.e. `Ext^2_{A^op}(Tr G, A) ≅ Hom_{A^op}(Ext^e(S,A), A)`. Hence `G` is
reflexive iff `grade Ext^e(S,A) ≥ 1`. Proof: dualize
`0 → G → P_{e-1} → Ω^{e-1}S → 0` twice; `Ω^{e-1}S` is torsionless for
`e ≥ 2`, which identifies the middle term of the second dualization
with `G` itself, and naturality splits the sequence.
(e) (Computable refutation criterion.) If `id(_AA) < ∞` and some
simple `S` has `e(S) ≥ 2` and `Hom_{A^op}(Ext^{e(S)}(S,A), A) ≠ 0`,
then `A` refutes GSC. Contrapositive: GSC implies
`grade Ext^{e(S)}(S,A) ≥ 1` for every algebra with `id(_AA) < ∞` and
every simple `S` — the level-1 instance of the Auslander condition of
claim 10, restricted to simples and to the top index. The test is
finite linear algebra: resolve each simple, read `e(S)`, and check
whether `soc Ext^{e(S)}(S,A)` meets `soc(A_A)`.
(f) Verified on `kQ/rad²`, `Q : 1 → 2 → 3`: `e(S_1) = 2`,
`Ext²(S_1,A) ≅ T_3`, `soc(A_A) ≅ T_1 ⊕ T_1 ⊕ T_2`, so the criterion
passes and `Ω²S_1 = P_3` is reflexive, as it must be.

Evidence:
- [`2026-07-31-223200-the-test-concentrates-at-the-top-ext-and-its-first-layer-is-a-grade-condition.md`](notes/2026-07-31-223200-the-test-concentrates-at-the-top-ext-and-its-first-layer-is-a-grade-condition.md)
  (§1 Theorem P51-1, §2 Lemma P51-2 and Theorem P51-3, §3 Theorem
  P51-4 and Corollary P51-5, §4 verification)

Dependencies: claims 10, 29(d), 48(b), 58; Ringel--Zhang 4.4; Chen's
survey (locators in claim 57)
Date: 2026-07-31T22:32:00+09:00
Agent: claude
Type: proof

<!-- former claim 60 -->

### 60. All layers of the finite test are the Ext-vanishing of the dual module

Status: proved/agent (self-contained; uses Ringel--Zhang 4.4 and
claims 57, 59)

Statement: Write `(-)^* = Hom(-,A)`, `K(M) = ker φ_M`.
(a) (`℧`-recursion.) For a torsionless f.g. left module `N` with
projective cover `R ↠ N^*` over `A^op`, the approximation sequence is
`0 → N → R^* → ℧N → 0` and
`K(℧N) ≅ coker φ_N`, `(℧N)^* ≅ Ω(N^*)`,
`coker φ_{℧N} ≅ Ext^1_{A^op}(N^*, A)` — all three unconditional.
(b) (Depth in closed form.) For `G` torsionless and `t ≥ 2`: `G` is
`t`-torsionfree iff `G` is reflexive and `Ext^j_{A^op}(G^*,A) = 0` for
`1 ≤ j ≤ t - 2`. Hence `G` is `∞`-torsionfree iff `G` is reflexive and
`G^*` is semi-Gorenstein-projective over `A^op`; for semi-Gorenstein-
projective `G` this recovers the Auslander--Bridger criterion, a
consistency check on claim 59(d).
(c) (Fully expanded finite test.) At `id(_AA) = n < ∞`, `A` is
Gorenstein iff every simple `S` has `e(S) ≥ 0` and, with `e = e(S)`,
`Hom_{A^op}(Ext^e(S,A), A) = 0` and
`Ext^{≥1}_{A^op}((Ω^e S)^*, A) = 0`, where
`(Ω^e S)^* = ker(P_e^* → P_{e+1}^*)` in the dualized minimal
resolution of `S` (the sequence
`0 → (Ω^e S)^* → P_e^* → (Ω^{e+1}S)^* → 0` is exact because
`Ext^1(Ω^e S, A) = 0`). The second condition lives over `A^op`: that
is where the left-right transfer must happen.
(d) (Pathology detector, no `id` hypothesis.) For ANY artin algebra
and any f.g. `M` with `2 ≤ e(M) < ∞`, if
`Hom_{A^op}(Ext^{e(M)}(M,A), A) ≠ 0` then `Ω^{e(M)}M` is
semi-Gorenstein-projective and not reflexive, so `A` is not left
weakly Gorenstein. A finite linear-algebra certificate for
`semi-GP ≠ GP` with no orbit analysis.
(e) (Scope, honest.) Conversely the refutation criterion of claim
59(e) fires only inside the `semi-GP ≠ GP` class: every left weakly
Gorenstein algebra passes it structurally (monomial, syzygy-finite,
torsionless-finite, `rad² = 0`, …). So no broad sweep over ordinary
strata can find anything, and none is scheduled; `Λ(q)` is local with
`id = ∞`, so its unique simple has `e = ∞` and it is out of range too.
(f) `max_S e(S) = id(_AA)` unconditionally (injective dimension is
detected on simples), correcting the conditional phrasing of claim
59(c).
(g) (Link to claim 52.) Since `Ext^i(S,A) = 0` for `i > e`, the
dualized resolution is exact from position `e+1` on, so
`Z_e = Ω^{j-e+1}(coker(P_{j-1}^* -> P_j^*))` for EVERY `j > e`: the
left hypothesis makes `Z_e` a syzygy of arbitrarily high order over
`A^op`, i.e. a cycle module of an acyclic complex of projective right
modules. Condition (c) then asks exactly that this complex be totally
acyclic. So the finite test is claim 52's complex form localized to
the dualized minimal resolutions of the finitely many simple left
modules, truncated at position `e(S)`.

Evidence:
- [`2026-07-31-224500-the-layers-of-the-test-are-the-ext-vanishing-of-the-dual-module.md`](notes/2026-07-31-224500-the-layers-of-the-test-are-the-ext-vanishing-of-the-dual-module.md)
  (§1 Lemma P52-1 with proof, §2 Theorem P52-2, §3 Theorem P52-3,
  §4 Corollary P52-4 and the scope note, §5 correction)

Dependencies: claims 10, 47(b), 58, 60; Ringel--Zhang 4.4
Date: 2026-07-31T22:45:00+09:00
Agent: claude
Type: proof

<!-- former claim 61 -->

### 61. Tensor form of the test; GSC at n = 1 is one reflexivity question

Status: proved/agent (self-contained; Auslander's four-term sequence
re-derived here; uses claims 47(b)(13), 48(d), 61(a))

Statement: Write `DA = D(_AA)` (right module, `pd = id(_AA)`) and
`AD = D(A_A)` (left module, `pd = id(A_A)`).
(a) (Dictionary.) `Ext^j_A(M,A) ≅ D Tor_j^A(DA, M)` for left `M`, and
`Ext^j_{A^op}(Z,A) ≅ D Tor_j^A(Z, AD)` for right `Z`. So the unknown
side of GSC is exactly `Tor`-vanishing of right modules against `AD`.
(b) (One map decides both layers.) With
`ν : M^* ⊗_A AD → Hom_A(M, AD) = D(M)` the natural map,
`K(M) ≅ D coker ν` and `coker φ_M ≅ D ker ν`; hence `M` is torsionless
iff `ν` is onto and reflexive iff `ν` is bijective. Proof: Auslander's
four-term sequence
`0 → Tor_2(Tr M,Y) → M^* ⊗ Y → Hom(M,Y) → Tor_1(Tr M,Y) → 0`
(re-derived from `0 → B → P_1^* → Tr M → 0`,
`0 → M^* → P_0^* → B → 0` and `P_i^* ⊗ Y ≅ Hom(P_i,Y)`) at `Y = AD`,
plus (a).
(c) `coker φ_{M^*} ≅ (coker φ_M)^*` for every `M`; so `M^*` is
reflexive iff `grade(coker φ_M) ≥ 1`, and `M` reflexive implies `M^*`
reflexive. Proof: `(φ_M)^* φ_{M^*} = id` splits `φ_{M^*}`, and
`ker((φ_M)^*) = (coker φ_M)^*`.
(d) (`n = 1`; CORRECTED 2026-07-31 — this is not an open case.) At
`id(_AA) = 1` TFAE: `A` Gorenstein; every torsionless left module is
Gorenstein-projective; every torsionless left module is reflexive;
every torsionless left module is 2-torsionfree; every right module `W`
with `Ext^1(W,A) = 0` has `Ext^2(W,A) = 0`. (Torsionless modules are
semi-Gorenstein-projective for free at `n = 1`, and
`K(℧N) = coker φ_N` bootstraps reflexivity to `∞`-torsionfreeness.)
**Claim 1 proves the first condition**, so ALL FIVE HOLD
unconditionally at `id(_AA) = 1`; the list is a set of new free
corollaries of claim 1, not an open question. The note's frontier item
calling this "the smallest open case" was wrong: by claim 1 the
smallest open case is `n = 2`.
(e) (Claim 47(d) is an equivalence.) At `id(_AA) = n < ∞`, `A` is
Gorenstein iff every right module `W` with `Ext^{1..n}(W,A) = 0` has
`Ext^{n+1}(W,A) = 0`. The forward direction is trivial from
`id(A_A) = n`; the converse is claim 47(d) at `N = n`.

Evidence:
- [`2026-07-31-230500-tensor-form-of-the-test-and-the-case-n-equals-one.md`](notes/2026-07-31-230500-tensor-form-of-the-test-and-the-case-n-equals-one.md)
  (§1 Lemma P53-1, §2 Theorem P53-2 and Corollary P53-3, §3 Theorem
  P53-4 and Corollary P53-5)

Dependencies: claims 1, 47(b)(13), 48(d), 61(a)
Date: 2026-07-31T23:05:00+09:00 (part (d) corrected 2026-07-31T23:50)
Agent: claude
Type: proof

<!-- former claim 62 -->

### 62. One-sided finite injective dimension and finitistic dimensions

Status: proved/agent

Statement: Let A be finite-dimensional over any field with
id(_A A)=n<∞, and let Z_j be its minimal right cosyzygies.
The little finitistic dimension of finite left A-modules is at most n.
Every Z_j has finite right projective dimension, and id(A_A)<∞
iff the sequence of these dimensions is bounded. A bound pd Z_j≤d
for all j gives id(A_A)≤d. Consequently finite little finitistic
dimension on the right implies Gorenstein symmetry for A. If GSC
fails, the left little finitistic dimension is finite and the right
one is infinite, witnessed by the finitely generated Z_j.

Evidence:
- [Cosyzygy boundedness and finitistic dimension](notes/2026-07-31-232000-cosyzygy-boundedness-and-the-finitistic-dimension-of-the-opposite-algebra.md), sections 1–4.

Dependencies: claim 13; equality of the two finite self-injective
dimensions.

<!-- former claim 63 -->

### 63. Reflexivity defect of every syzygy; term-wise devissage cannot close the finite test

Status: proved/agent (self-contained; part (d) uses claim 47(a))

Statement: For a f.g. left module `M` with minimal resolution `P_•`,
put `X_j = Ext^j(M,A)`, `Z_j = ker(P_j^* → P_{j+1}^*) = (Ω^j M)^*`,
`B_j = im(P_{j-1}^* → P_j^*)`.
(a) For EVERY `M` and EVERY `j ≥ 2`,
`coker φ_{Ω^j M} ≅ Hom_{A^op}(Ext^j(M,A), A)`. Proof as in claim
59(d): the only input is `ker φ_{Ω^{j-1}M} = 0`, which holds because
`Ω^{j-1}M` is a syzygy. This generalizes claim 59(d) from simple `M`
at the top index `e(M)` to arbitrary `M` and arbitrary `j ≥ 2`.
Consequence: `Ω^j M` is reflexive iff `grade Ext^j(M,A) ≥ 1`.
(b) `Ext^1_{A^op}(B_j, A) ≅ coker φ_{Ω^{j-1}M} ≅ X_{j-1}^*` for
`j ≥ 3`.
(c) (First open layer, exactly.) With `e = e(M) ≥ 3`,
`Ext^1_{A^op}(Z_e, A) = 0` iff `δ : Hom(B_e,A) → Ext^1(X_e,A)` is
surjective and `γ : X_{e-1}^* → Ext^2(X_e,A)` is injective, from the
exact sequence
`Hom(B_e,A) →^δ Ext^1(X_e,A) →^α Ext^1(Z_e,A) →^β X_{e-1}^* →^γ
Ext^2(X_e,A)`.
(d) (Free right-hand SNC, no GSC assumed.) If `id(_AA) < ∞` then no
nonzero f.g. RIGHT module has `Ext^m(W,A) = 0` for all `m ≥ 0`: such a
`W` is semi-Gorenstein-projective, hence Gorenstein-projective by
claim 47(a), hence torsionless, so `Hom(W,A) ≠ 0`. So the Strong
Nakayama Conjecture holds for right modules over any algebra with
`id(_AA) < ∞`, and GNC for simple right modules. This is the
general-`n` mirror of claim 29(d)'s `n = 2` clause; the LEFT-hand
version is not free and is implied by GSC (claim 59(a)).
(e) (Route pruned.) Term-wise devissage of `Ext^{≥1}(Z_e,A)` along the
dualized resolution cannot prove claim 60(c): its sufficient
conditions force the nonzero right module `X_e` to be totally
`A`-orthogonal, which (d) forbids. Any proof of the finite test must
use the connecting maps, i.e. the degeneration of
`E_2^{p,q} = Ext^p(Ext^q(M,A),A) ⟹ M`, not term-wise vanishing.

(f) (Circularity trap, recorded as a warning.) Splicing the
approximation sequences exhibits `℧^j G` as an `i`-th syzygy of
`℧^{j+i}G`, and the `℧`-orbit of a semi-Gorenstein-projective module
stays semi-Gorenstein-projective, so (a) appears to give
`coker φ_{℧^j G} = Hom(Ext^i(℧^{j+i}G,A),A) = 0` and hence
"semi-Gorenstein-projective + torsionless ⟹ Gorenstein-projective"
over every algebra — refuted by `Λ(q)` (claim 48(c)). The splice needs
`℧^{j+1}G` torsionless, which by claim 60(a) is exactly the conclusion
`℧^j G` reflexive: the argument is a tautology. Any future argument of
this shape must be checked against `Λ(q)` first.

Evidence:
- [`2026-07-31-234500-reflexivity-defect-of-every-syzygy-and-why-devissage-cannot-close-the-test.md`](notes/2026-07-31-234500-reflexivity-defect-of-every-syzygy-and-why-devissage-cannot-close-the-test.md)
  (§1 Lemmas P55-1, P55-2, §2 Proposition P55-3, §3 Lemma P55-4 and
  Corollary P55-5, §4 the circularity trap)

Dependencies: claims 29(d), 48(a), 60(d), 61(c)
Date: 2026-07-31T23:45:00+09:00
Agent: claude
Type: proof

<!-- former claim 64 -->

### 64. In the Ext-concentrated case the finite test is a perfect duality

Status: proved/agent (self-contained; part (d) uses claims 47(a), 49(c))

Status of (f): verified-computationally (GF(2), closed scope).

Statement: Let `S` be a simple left module with `e = e(S) ≥ 1`,
`X = Ext^e_A(S,A)`, and assume the concentration hypothesis
**(C)**: `Ext^j_A(S,A) = 0` for every `j ≠ e`. Notation as in claim 63.
(a) Under (C) with `e ≥ 2`, `0 → P_0^* → ⋯ → P_{e-1}^* → B_e → 0` is
exact, so `pd_{A^op} B_e ≤ e - 1`, and
`Ext^*_{A^op}(B_e,A) = (Ω^e S, 0, …, 0, S)` with `S` in degree `e - 1`
and zero above. For `e = 1`, `B_1 ≅ P_0^*` is projective.
(b) Under (C) and the layer-1 condition (`Ω^e S` reflexive,
equivalently `Hom_{A^op}(X,A) = 0`), the map `δ` of claim 63(c) is
ZERO. So claim 63's frontier item "prove `δ` onto" is false under (C)
unless `Ext^1_{A^op}(X,A) = 0`; and for `e ≥ 3`,
`Ext^1_{A^op}(Z_e,A) ≅ Ext^1_{A^op}(X,A)`.
(c) (The test under (C).) `Ω^e S` is Gorenstein-projective — i.e. `S`
passes the finite test of claim 60 — iff
`Ext^j_{A^op}(X,A) = 0` for every `j ≠ e` and the connecting map
`∂ : S → Ext^e_{A^op}(X,A)` is an isomorphism. So under (C) the
residual gap is exactly the perfect duality
`Ext^e_{A^op}(Ext^e_A(S,A), A) ≅ S`, the artin-algebra analogue of
`Ext^d_R(k,R) ≅ k` over a Gorenstein local ring of dimension `d`
(which is the consistency model: there (C) holds with `e = d`, and
`pd_R k = ∞` whenever `R` is singular, so the hypothesis is not
vacuous and the conclusion is not automatic).
(d) (Finite refutation certificate.) If `id(_AA) = n < ∞` and some
simple `S` satisfies (C) with `e ≥ 1` and either
`Ext^j_{A^op}(X,A) ≠ 0` for some `j ≤ n`, `j ≠ e`, or
`Ext^e_{A^op}(X,A) ≇ S`, then `A` is not Gorenstein: a GSC
counterexample. Only degrees `j ≤ n` need checking (Zaks), so this is
a finite computation — `e(S)` and `X` from the first `n+2` terms of
the minimal resolution of `S`, then `n+1` `Ext`-groups of `X` over
`A^op`. Cheapest refutation certificate in this thread.
(e) (Trap, second of its kind.) Conditions (c) are exactly what the
biduality spectral sequence
`E_2^{p,q} = Ext^p_{A^op}(Ext^q_A(M,A),A) ⟹ M` would give under (C),
since only the row `q = e` is nonzero and it degenerates at `E_2`.
That spectral sequence does NOT converge for f.g. modules over an
artin algebra: for `M` semi-Gorenstein-projective only the row `q = 0`
survives, the edge map is `φ_M`, and convergence would make every
semi-Gorenstein-projective module reflexive — refuted by `Λ(q)`
(claim 48(c)). Together with claim 63(f): every purely formal route
around the dualized resolution proves too much. A proof of GSC must
use `id(_AA) < ∞` essentially.

(f) (Computationally verified, GF(2), exact scope.) Over 92
presentations — every monomial ideal generated by a subset of the
degree-two paths plus `rad^L = 0`, `L = 3` on seven small quivers and
`L = 4` on five of them — 29 algebras had `id(A_A)` finite at syzygy
bound 10, giving 67 simples, of which 20 are in the stratum
(concentrated, `e ≥ 1`). All 20 satisfy (c) exactly; 0 refutation
candidates; 0 simples with `Ext^{≤n}(S,A) = 0`. One instance has
`pd S = ∞`: `Q` = loop `x` at 1 plus `a : 1 → 2`, `I = (x²) + J³`,
`dim_k A = 5`, `id(A_A) = 1`, `Hom(S_1,A) = 0`,
`X = Ext^1(S_1,A)` of dimension vector `(1,1)`, `Hom_{A^op}(X,A) = 0`
and `Ext^1_{A^op}(X,A) ≅ S_1`. The other 18 have `pd S = e < ∞`, where
the duality is automatic. The class cannot contain a refutation
(monomial ⟹ syzygy-finite ⟹ left weakly Gorenstein, claim 58), so this
is a consistency test plus a working implementation of (d).

(g) (Unconditional duality at `n = 1`.) Let `id(_AA) = 1` and let `S`
be a simple left module with `Hom_A(S,A) = 0`. Then
`X := Ext^1_A(S,A) ≠ 0` and
`Hom_{A^op}(X,A) = 0`, `Ext^1_{A^op}(X,A) ≅ S`,
`Ext^{≥2}_{A^op}(X,A) = 0`. Proof: claim 1 gives `id(A_A) = 1`, so `A`
is Iwanaga-Gorenstein and left weakly Gorenstein, `ΩS` is
Gorenstein-projective, `e(S) = 1` (else `S` is totally `A`-orthogonal,
hence Gorenstein-projective, hence torsionless), and (c) applies with
`e = 1`. This is the one place in this stratum where the perfect
duality is a theorem rather than a conditional test; the GF(2) run's
infinite-`pd` instance is an instance of it. (The `e = 1` case of (c)
is proved directly in the note §2, since claim 59(d) needs `e ≥ 2`.)

(h) (No concentration needed for `δ = 0`.) For every f.g. left module
`M` and every `e ≥ 2`: `B_e^* = Ω^e M` and
`Ext^1_{A^op}(B_e,A) = coker φ_{Ω^{e-1}M}` (Lemma P56-7). Hence for a
simple `S` with `e = e(S) ≥ 2` and `Ω^e S` reflexive, the map `δ` of
claim 63(c) is ZERO, and claim 63(c) simplifies to:
`Ext^1_{A^op}(Z_e,A) = 0` iff `Ext^1_{A^op}(X_e,A) = 0` and
`γ : X_{e-1}^* → Ext^2(X_e,A)` is injective. Consequence: if `A` is
Gorenstein then `grade_{A^op} Ext^{e(S)}_A(S,A) ≥ 2` for every simple
with `e(S) ≥ 2`, and `Ext^2_{A^op}(X_e,A)` is a quotient of
`X_{e-1}^*`. This closes claim 63's frontier item 1 negatively and in
general.

(i) (One-condition form.) `Ω^2 Tr M ≅ M^*` up to projective summands,
so `Ext^{j+2}_{A^op}(Tr Ω^e S, A) ≅ Ext^j_{A^op}(Z_e, A)`,
`Ext^2(Tr Ω^e S,A) = coker φ_{Ω^e S}` is layer 1 and
`Ext^1(Tr Ω^e S,A) = 0` is free. Hence the entire finite test of claim
60 at `S` is the single condition: `Tr(Ω^{e(S)}S)` is
semi-Gorenstein-projective over `A^op`. Same objects as the
obstruction towers of claims 47(d), 52, 54.

Evidence:
- [`2026-07-31-231816-the-ext-concentrated-case-is-exactly-a-perfect-duality.md`](notes/2026-07-31-231816-the-ext-concentrated-case-is-exactly-a-perfect-duality.md)
  (§1 Lemma P56-1, §2 Corollary P56-2, §3 Theorem P56-3, §4 Corollary
  P56-4, §5 the spectral-sequence trap, §6 Lemma P56-5 and the general
  shape; Corollary P56-6 at the end of §3; §7 Lemma P56-7,
  Proposition P56-8, Corollary P56-9; §8 the one-condition form)
- [`results/gorenstein-symmetry-proof/p56-ext-concentrated-perfect-duality-gf2.md`](../../results/gorenstein-symmetry-proof/p56-ext-concentrated-perfect-duality-gf2.md)
  (part (f); scope, counts, provenance)

Dependencies: claims 1, 47(a), 49(c), 60(d), 61, 64
Date: 2026-07-31T23:18:16+09:00
Agent: claude
Type: proof

<!-- former claim 65 -->

### 65. Torsionfreeness collapses on the right; GSC is one Ext group on a finitely-checkable class

Status: proved/agent (self-contained; uses claims 47, 52, 60's `℧` fact)

OVERLAP, recorded 2026-08-01 in the same session: condition 3 of (d) is
the `Tr`-image of an already-recorded statement. `Ext^1_A(V,A) ≅
ker φ_{Tr V}`, so "every `n`-torsionfree right `V` has
`Ext^1_A(V,A) = 0`" is exactly claim 47(3) / claim 4, "`A` is left
weakly Gorenstein iff every `X ∈ ⊥A` is torsionless", read through the
transpose. What is genuinely additive: the collapse (a), the syzygy
closure (c), the certificate SHAPE (e) — one module, `n+1` `Ext`
groups, no tower — and the correction (f). Also additive is the
readable form below.

READABLE FORM. At `id(_AA) = n < ∞`:
`GSC(A)` ⟺ every left module `G` with `Ext^i(G,A) = 0` for
`1 ≤ i ≤ n` is TORSIONLESS. Finite hypothesis, single conclusion; the
`n` conditions suffice because `Ext^{>n}(-,{}_AA) = 0` is free on the
left. This is the sharpest quotable form the thread has.

Statement: Let `A` be an artin algebra with `id(_AA) = n < ∞`.
(a) (Collapse.) A f.g. RIGHT module `W` is `n`-torsionfree iff it is
`∞`-torsionfree. Reason: `Tr W` is a LEFT module and
`Ext^{>n}(-, {}_AA) = 0` on left modules, so all conditions above
degree `n` are automatic.
(b) (Side table.) Under `id(_AA) = n < ∞`, semi-Gorenstein-projectivity
is a finite condition (`i ≤ n`) on the LEFT and `∞`-torsionfreeness is
a finite condition (`i ≤ n`) on the RIGHT; the other half on each side
is infinitely many conditions. GSC says the cheap half implies the
expensive one.
(c) (Syzygy closure — CORRECTED 2026-08-01.) If `W` is
`∞`-torsionfree AND `Ext^1_A(W,A) = 0` then `ΩW` is `∞`-torsionfree.
The extra hypothesis is not removable by the argument given: it says
`Tr W` is TORSIONLESS, which is what claim 60(a)'s `℧`-recursion
requires. The first version of (c) claimed the closure with no
hypothesis, citing "the `℧`-orbit of a semi-GP module stays semi-GP";
that is false in general — for `G` semi-GP with `K = ker φ_G ≠ 0` one
has `Ext^2(℧G,A) ≅ K^*` (claim 67 (approximation formula)). Part (d) is UNAFFECTED: its
proof is now run on the left, where (d)3 itself supplies
torsionlessness at each step.
(d) (Criterion.) At `id(_AA) = n < ∞` these are equivalent:
`id(A_A) < ∞` (and then `≤ n`); every `∞`-torsionfree right module is
Gorenstein-projective; **every `n`-torsionfree right module `V` has
`Ext^1_A(V,A) = 0`**. The last implication runs through (a), (c) and
the kernel identity of claim 47.
(e) (Cheapest certificate in the thread.) A GSC counterexample at
`id(_AA) = n` is exactly one right module `V` with
`Ext^i_{A^op}(Tr V, A) = 0` for `1 ≤ i ≤ n` and `Ext^1_A(V,A) ≠ 0`:
`n + 1` `Ext` groups, no obstruction tower, no concentration
hypothesis, fires on any module. Compare claims 51 and 64(d). The
syzygy chain of such a `V` stays in the class, so a counterexample
carries an infinite family of witnesses.
(f) (Correction / do not conflate.) "Every `n`-th syzygy RIGHT module
is `n`-torsionfree" is Auslander's `n`-Gorenstein condition and is NOT
free. The ledger's free move `Ω^n(mod A) ⊆ ⊥A` is the LEFT-side
statement only.
(g) (Next tool to audit.) Auslander's `k`-Gorenstein condition is
LEFT-RIGHT SYMMETRIC, and under `id(_AA) = n < ∞` it is a FINITE
condition (`I^k = 0` for `k > n` makes the higher conditions vacuous).
It is the only side-crossing tool in the literature this thread has
not used, and claim 64(e) says a proof must use `id(_AA) < ∞`
essentially. Open: does `id(_AA) < ∞` plus Auslander-Gorenstein imply
`id(A_A) < ∞`? Pointer unaudited (Auslander; Fossum--Griffith--Reiten;
Auslander--Reiten, `k`-Gorenstein algebras and syzygy modules).
(h) (Consistency.) Checked against `Λ(q)` (claim 48(c)): it violates
(d)3 as it must, and Lemma P57-1 is unavailable there since
`id(_AA) = ∞` — so the stratum is not a third formal trap. Also checked
against self-injective `A` (`n = 0`) and `gldim A < ∞`.

Evidence:
- [`2026-08-01-001400-torsionfreeness-collapses-on-the-right-and-gsc-becomes-one-ext-group.md`](notes/2026-08-01-001400-torsionfreeness-collapses-on-the-right-and-gsc-becomes-one-ext-group.md)
  (§1 Lemma P57-1 and the warning, §2 Lemma P57-2, §3 Theorem P57-3 and
  Corollaries P57-4, P57-5, §4 the three consistency checks, §5 the
  Auslander bridge)

Dependencies: claims 47, 48(c), 53, 61
Date: 2026-08-01T00:14:00+09:00
Agent: claude
Type: proof

<!-- former claim 66 -->

### 66. The Auslander bridge lands on the Strong Nakayama Conjecture, not on GSC

Status: proved/agent (self-contained given the cited claims); the
Auslander symmetry theorem itself is an UNAUDITED pointer and is not
used in the proofs below — only its grade form is, as a hypothesis.

Statement: Call `A` Auslander-Gorenstein if `grade Ext^i(M,A) ≥ i` for
every f.g. `M` and every `i ≥ 1`.
(a) Under `id(_AA) = n < ∞` this is a FINITE condition: `I^k = 0` for
`k > n` in the minimal injective coresolution of `_AA`, so
Auslander-Gorenstein `=` `n`-Gorenstein.
(b) (Lemma P58-1.) If `id(_AA) = n < ∞` and `A` is
Auslander-Gorenstein, then for every f.g. RIGHT `M` and every `i > n`
the LEFT module `Ext^i_A(M,A)` is totally `A`-orthogonal:
`grade ≥ i > n` kills degrees `j < i`, `id(_AA) = n` kills degrees
`j > n`.
(c) (Theorem P58-2.) Hence on this stratum `id(A_A) ≤ n` iff no
nonzero left module has the form `Ext^{i>n}_A(M,A)`; in particular
SNC for LEFT modules implies `GSC(A)` there.
(d) (Why it stops.) The residual object is a nonzero LEFT module `X`
with `Ext^{≥0}_{A^op}(X,A) = 0` — semi-Gorenstein-projective and not
torsionless, the `Λ(q)` phenomenon (claim 48(c)) and precisely what
the open half of claim 47 forbids. So the bridge weakens "left weakly
Gorenstein" to "SNC left"; it does not cross the gap. The free
right-hand SNC of claim 63(d) is on the WRONG SIDE: `Ext^i_A(M,A)` for
`M` right is a LEFT module, and the excess degrees `i > n` only ever
occur there. Two further attempts fail and are recorded: transport by
`Tr` returns only `W ≅ W^{**}` (circular), and the Auslander condition
applied to `W = Tr X` returns only `Hom(X,A) = 0` (known).
(e) (Corollary P58-3.) Auslander's symmetry transports the GRADE
conditions, never `id`. This is why the standard definition of an
Auslander-Gorenstein RING bundles the grade condition with finite `id`
on both sides: by (c) the bundling is not redundant, the gap is
exactly SNC.
(f) (Corollary P58-4, partial converse.) Claim 64(h) derives
`grade_{A^op} Ext^{e(S)}_A(S,A) ≥ 2` for every simple with `e(S) ≥ 2`
FROM Gorensteinness. So Gorensteinness forces the Auslander condition
at exactly the places where the finite test of claim 60 is evaluated,
even though Iwanaga-Gorenstein does not imply Auslander-Gorenstein in
general.
(g) (Lead status.) Claim 65(g) is hereby downgraded from "top new
lead" to "evaluated, lands on SNC". Do not re-open it as a route to
the general conjecture.

Evidence:
- [`2026-08-01-002600-the-auslander-bridge-evaluated-it-lands-on-the-strong-nakayama-conjecture.md`](notes/2026-08-01-002600-the-auslander-bridge-evaluated-it-lands-on-the-strong-nakayama-conjecture.md)
  (§1 the condition, §2 Lemma P58-1 and Theorem P58-2, §3 the three
  failed closures, §4 Corollaries P58-3, P58-4, §5 lead status)

Dependencies: claims 47, 48(c), 64(d), 65(h), 66
Date: 2026-08-01T00:26:00+09:00
Agent: claude
Type: proof

<!-- former claim 67 -->

### 67. Euler matrices, Strong Nakayama detection and the evaluation-kernel gap

Status: proved/agent

Statement: Let A be basic finite-dimensional over a field k, n=id(_A A)<infinity,
S_j its left simples, P_i=Ae_i, C_ji=[P_i:S_j], Δ=diag(dim_k End(S_j)),
d(M)_j=[M:S_j], and E_ji=sum_q (-1)^q dim_k Ext_A^q(S_j,P_i).
Then C^T E=ΔC and (χ(M,P_i))_i=d(M)^T E for every finite left M;
if Ext_A^{>0}(M,A)=0, this equals (dim_k Hom_A(M,P_i))_i.
Left Strong Nakayama follows if E has no nonzero nonnegative integral
left-kernel vector. If det C!=0, this holds and det E=det Δ.
Also c=E1 satisfies C^T c=ΔC1, and positive c suffices. If det C!=0
and dim_k Ae_i=dim_k e_iA for all i, then c=Δ1. These do not assert torsionlessness.

For a nonnegative grading with semisimple A_0 and degree-zero e_i, set
C(z)_ij=sum_d dim_k(e_i A_d e_j)/Δ_ii * z^d. Then
F(z)=Δ^(-1) C(z)^T Δ C(z^(-1))^(-1) lies in GL_r(Z[z,z^(-1)]),
det F(z)=±z^(deg det C(z)), and F(1)=Δ^(-1)E^T. Thus E is nonsingular
even when C(1) is singular. Every finite left M, without gradability, satisfies
dim_k M<=K_A sum_(q=0)^n dim_k Ext_A^q(M,A), with
K_A=||Δ F(1)^(-1) Δ^(-1)||_1 (maximum absolute column sum).
This proves Strong Nakayama for this class, including nonbasic A by Morita reduction.
If gr_rad A has finite left injective dimension, then id(_A A)<=id(_gr A gr A),
and the ordinary regular Euler matrices agree, giving the same consequences.

More generally, let A be nonnegatively graded, R=A_0 split self-injective,
and A projective over R on both sides, still with finite id(_A A).
If R has an auxiliary nonnegative grading with semisimple degree zero and
each A_d separately admits an R-bimodule grading for it, then E is
nonsingular, and the graded regular Euler matrix is integral unimodular
in a basic model. The same all-module Strong Nakayama and dimension-bound
conclusions hold; in that model one may take K_A=||(E^T)^(-1)||_1.
The auxiliary gradings need not respect multiplication between A_d's.
The gradability hypothesis is automatic when (rad R)^2=0.

The integral matrix G=Δ^(-1)E represents the right derived Nakayama
endofunctor on K_0(K^b(proj-A)). For H=C^TΔ, HG=H^T and G^T H G=H.
Over Q, K=ker H=ker H^T=ker C is G-invariant; the induced operator on
Q^r/K has determinant one, and det G=det(G restricted to K).
No injectivity on K is asserted without the sufficient hypotheses above.

Independently, let A be any finite-dimensional algebra and M a finite left
module with Ext_A^{>0}(M,A)=0. Put K_M=ker(M->M**), where *=Hom_A(-,A).
For a left add(A)-approximation M->P with cokernel V,
K_M*=Ext_A^1(M/K_M,A), Ext_A^1(V,A)=0, Ext_A^2(V,A)=K_M*, and
Ext_A^i(V,A)=Ext_A^(i-2)(K_M,A) for i>=3. Thus V is semi-Gorenstein-projective
iff K_M is totally A-orthogonal including degree zero; under left Strong
Nakayama, this is equivalent to M being torsionless.

Evidence:
- [Weighted Euler matrix, Nakayama radical and approximation formulas](notes/2026-09-08-210542-euler-matrix-strong-nakayama-and-nonsplit-correction.md)
- [Positive grading and all-module detection](notes/2026-09-10-020840-positive-grading-and-finite-injective-dimension-detect-all-modules.md)
- [Relative Euler injectivity and radical-square-zero bimodule gradings](notes/2026-09-10-111054-relative-euler-injectivity-over-radical-square-zero-degree-zero.md)
- [Filtered Euler transfer](../homological-implications/notes/2026-09-10-023442-filtered-euler-transfer-and-unbounded-rees-torsion.md), section 1.
- [Earlier scalar and evaluation-kernel proof](notes/2026-08-01-004500-the-euler-vector-of-a-finite-id-algebra-and-a-free-case-of-snc.md), P59-8/P59-9; unweighted formulas require split coefficients.

Dependencies: `homological-implications:80,82`; the conditional Auslander-grade
application in the evidence uses `gorenstein-symmetry-proof:66`.

<!-- former claim 68 -->

### 68. The kernel in all its equivalent forms; one degree of torsionfreeness

Status: proved/agent. Parts (a)-(b) are new; part (c) is a catalogue
of existing claims, recorded to stop a third rediscovery.

Statement: `A` artin algebra, `id(_AA) = n < ∞`.
(a) (Lemma P60-1.) For every semi-Gorenstein-projective left `G` with
projective cover `P → G`: `ker φ_G ≅ coker φ_{ΩG}`, and
`coker φ_G ≅ Ext^1_{A^op}((ΩG)^*, A)`. Proof: dualize
`0 → ΩG → P → G → 0` twice; `Ext^1(G,A) = 0` makes the first
dualization right exact. This is the `j = 1` companion of claim 63(a),
which starts at `j ≥ 2` because it needs torsionlessness at the
bottom; semi-Gorenstein-projectivity replaces that here.
(b) (One degree of torsionfreeness.) `GSC(A)` is equivalent to each
of: every semi-GP left module is TORSIONLESS (claim 65); every
TORSIONLESS semi-GP left module is REFLEXIVE; for every semi-GP `G`,
`ΩG` is reflexive. So the kernel can be moved one step along the
syzygy: it suffices to gain ONE degree of torsionfreeness on modules
of `⊥A` that already have the previous one. Proof of the cycle in the
note §1, using claim 60(a) and claim 67 (approximation formula).
(c) (Catalogue.) Ten equivalent or sufficient forms with pointers:
E1 claim 65 = claim 47(3) = claim 4; E2, E3 new here; E4 claim 47;
E5 claim 65(d); E6 claim 64(i); E7 claim 62 = claim 13; E8 claim
52; E9 normal form C; E10 (sufficient only) SNC-left plus `⊥A` closed
under `G ↦ im φ_G`, which claim 67 (Strong Nakayama criterion) reduces to the closure property
alone when the Euler vector is nonvanishing.

Evidence:
- [`2026-08-01-003738-the-kernel-in-all-its-equivalent-forms.md`](notes/2026-08-01-003738-the-kernel-in-all-its-equivalent-forms.md)
  (the list, §1 Lemma P60-1 and Proposition P60-2, §2 the conditional
  form E10)

Dependencies: claims 4, 13, 47, 52, 60(a), 63, 65(i), 66, 68
Date: 2026-08-01T00:37:38+09:00
Agent: claude
Type: proof

<!-- former claim 69 -->

### 69. Biduality is the unit of the Nakayama adjunction

Status: proved/agent

Statement: Let `T=D(A)` as a bimodule, `nu=T tensor_A -` on left
modules, and `nu_inverse=Hom_A(_A T,-)` its right adjoint. For every
finite-dimensional left module `G` there are natural isomorphisms
`G^*=D(nu G)` and `G^**=nu_inverse(nu G)`, identifying evaluation
`G->G^**` with the adjunction unit. Under `id(_A A)<infinity`, GSC is
equivalent to injectivity of this unit on `^perp A`, and to its being
an isomorphism on the torsionless objects of `^perp A`.

Evidence:
- [2026-08-01-004317](notes/2026-08-01-004317-biduality-is-the-nakayama-unit-and-the-last-route-is-blocked-at-the-same-place.md),
  Lemma P62-1 and Corollary P62-2.
- [2026-09-05-135033](notes/2026-09-05-135033-cotilting-repair-and-finite-window-symmetry.md), canonical correction to the unsupported route-exhaustion
  and mandatory-invariant assertions in the earlier entry.

Dependencies: claim 68.

<!-- former claim 70 -->

### 70. The base field is a free parameter, and every known witness needs an infinite one

Status: proved/agent (a)-(e); (f) verified-computationally on a closed
stratum; (g) is a literature status note with one unverified item

Statement: `A` finite-dimensional over a field `k`.
(a) (Base change.) For any field extension `K/k` and `A_K = A ⊗_k K`,
`Ext^i_{A_K}(M_K, N_K) ≅ Ext^i_A(M,N) ⊗_k K`, hence `pd` is preserved,
hence `id(_{A_K}A_K) = id(_AA)` and `id((A_K)_{A_K}) = id(A_A)`. So
`GSC(A)` over `k` `⟺` `GSC(A_K)` over `K`.
(b) Therefore an algebraically closed base field is a LOSSLESS
normalisation: proving GSC for all f.d. algebras over all
algebraically closed fields proves it for all f.d. algebras over all
fields; combined with Morita invariance one may assume `A = kQ/I`,
`k = k̄`, `Q` finite connected, `I` admissible. (Base change does not
preserve basicness — `ℍ ⊗_ℝ ℂ = M_2(ℂ)` — so extend first, then pass
to the basic algebra.) A FINITE base field is by contrast a genuine
restriction of the target: base change only goes up. AMENDED by claim
72(a): the restriction is on the class of ALGEBRAS only — every
COUNTEREXAMPLE specialises to a finite field, so finite is lossless
for the conjecture as well.
(c) (Pigeonhole.) If `A` is finite as a set (equivalently f.d. over a
finite field) then for every f.g. `M` either `dim Ω^j M → ∞` or `M` is
eventually `Ω`-periodic (`Ω^a M ≅ Ω^b M`, `a < b`).
(d) A semi-Gorenstein-projective `N` with `Ω^p N ≅ N` for some `p ≥ 1`
is Gorenstein-projective (splice the periodic resolution; `p = 1` is
claim 54(a)).
(e) Hence over a finite field (over any locally finite field, by (i))
a semi-Gorenstein-projective `G` whose
syzygy dimensions do not tend to `∞` is Gorenstein-projective, so a
GSC counterexample over a finite field carries a
semi-Gorenstein-projective `G` with `dim Ω^j G → ∞`. This refines
claim 58 from the algebra to the module. Decidable pruning rule for
the counterexample hunt: over a finite field, detecting any
isomorphism `Ω^a G ≅ Ω^b G` discards `G`.
(f) (Computation.) Over `GF(p)` for `p ∈ {2,3,5,7,11}`, for EVERY pair
`(q,α) ∈ GF(p)^* × GF(p)^*` — 157 cases, the complete parameter space
of the Ringel--Zhang family over these fields — there is no witness:
58 cases with `α ∉ ⟨q⟩` are Gorenstein-projective (periodic of period
`o(q)`), and 99 cases with `α ∈ ⟨q⟩` are not semi-Gorenstein-projective
(the orbit reaches the exceptional parameter `α = 1`, where the shift
rule breaks, and `Ext^1` becomes nonzero). 0 undecided.
(g) (Literature status.) `k^*` has an element of infinite
multiplicative order iff `k` is not algebraic over a finite field.
Ringel--Zhang state their theorem only for `o(q) = ∞` (arXiv:1808.01809v2
source lines 211 and 1157; the Addendum at line 221 gives
Gorenstein-projectivity for `α ∉ q^ℤ`) — verified. Marczinzik's
arXiv:1709.01132 examples use Liu--Schulz, whose object is a BOUNDED
INFINITE `DTr`-orbit, impossible over a finite field by (c) — verified
by mechanism, source not held in `references/`. Jorgensen--Şega's
8-dimensional commutative example needs `α` of infinite multiplicative
order — verified from the author's own seminar abstract (D. Jorgensen,
*Some examples of bounded resolutions over rings with radical cube (or
to the fourth power) zero*, Bielefeld, July 2009,
`math.uni-bielefeld.de/~sek/sem/abs/jorgensen.pdf`, Example 3 on page
2: `A_α = k[X_1,…,X_4]/I_α`, seven quadrics, Hilbert polynomial
`1+4t+3t²` so `dim_k A = 8`), as does their asymmetric complete
resolution (Example 4). Gasharov--Peeva's original family (Examples 1
and 1′ of the same abstract) is stated there as "of period `o(α)` if
`o(α) < ∞`, and aperiodic otherwise" — Lemma P64-3 by hand for one
family. The audit is therefore COMPLETE: every known bounded aperiodic
resolution in this circle is built from a parameter of infinite
multiplicative order, and (c) says it must be.
(i) (Descent; the constraint is not confined to finite fields.) Call
`k` locally finite if it is algebraic over a finite field. Every f.d.
algebra over such a `k`, and every f.g. module over it, is defined over
a FINITE subfield `k_1`, and minimal syzygies commute with the base
change `k_1 → k` (finite fields are perfect, so `rad` and projective
covers descend). Hence (c) and (e) hold verbatim over every locally
finite field. Consequently the following are equivalent: GSC over
every finite field; GSC over `𝔽̄_p` for every `p`; GSC over every
locally finite field. The finite-field target is therefore the whole
algebraically closed characteristic-`p` case, and what it excludes is
exactly the fields with an element of infinite multiplicative order —
which by (g) is exactly where every known witness lives.
(j) (Limits of (e), so it is not over-read.) It bounds the SHAPE of a
witness's syzygy orbit, not its size: on a counterexample algebra
`G ⊕ Ω^n M` is again a witness for any `M` with growing syzygies, and
such `M` exists because a counterexample is not syzygy-finite (claim
58). The operative form is the exclusion of a REPEAT. Passing to a
summand keeps both properties, so a counterexample also has an
INDECOMPOSABLE witness with `dim Ω^j G → ∞`; every witness in the
literature is indecomposable with syzygies of CONSTANT dimension.
(h) (Target opened, not closed.) "Is every f.d. algebra over a finite
field left weakly Gorenstein?" A positive answer proves GSC over every
finite field by claim 47. This route is outside the recorded finite-field censuses
and note P-62, which eliminate FORMAL arguments only; a hypothesis on
`k` is not formal. Absence of the known mechanism is not absence of the
phenomenon.

Evidence:
- [`2026-08-01-010431-the-base-field-is-a-free-parameter-and-every-known-witness-needs-an-infinite-one.md`](notes/2026-08-01-010431-the-base-field-is-a-free-parameter-and-every-known-witness-needs-an-infinite-one.md)
  (§1 Lemma P64-1 and Corollary P64-2, §2 Lemmas P64-3/P64-4,
  Proposition P64-5, Corollaries P64-6/P64-7, §2b Lemma P64-8 and
  Corollaries P64-9/P64-10, §3 literature audit, §5 computation,
  §6 four checks)
- [`results/gorenstein-symmetry-proof/p64-locally-finite-collapse.md`](../../results/gorenstein-symmetry-proof/p64-locally-finite-collapse.md)
- `experiments/gorenstein-symmetry-proof/p64-locally-finite-field-collapse.py`

Dependencies: claims 47, 54(a), 59, 66, 68; Auslander--Bridger
(`Gpd M = sup{i : Ext^i(M,A) ≠ 0}` when finite)
Date: 2026-08-01T01:14:41+09:00 (parts (i),(j) and the
Jorgensen--Şega verification in (g) added at this reading; the rest at
01:07:17)
Agent: claude
Type: proof + computation

<!-- former claim 71 -->

### 71. No local algebra is a counterexample; every classical witness is local

Status: proved/agent, self-contained (part (a) is classical folklore,
proof included)

Statement: (a) A local artin algebra has finitistic dimension `0`:
every f.g. module of finite projective dimension is projective. Proof:
the tail of a minimal projective resolution is an injection
`f : A^r ↪ A^s` with image in `rad(A^s)`, i.e. right multiplication by
a matrix over `rad A`; any `0 ≠ t ∈ soc(A_A)` gives `f(t,0,…,0) = 0`,
contradicting injectivity.
(b) Hence a local artin algebra with `id(_AA) < ∞` is SELF-INJECTIVE:
`id(_AA) = pd(T_R)`, `A^op` is local, so `T_R` is projective and
`_AA = D(T_R)` is injective. (Second route: `findim(A^op) = 0` and
claim 62(d).) So every local artin algebra satisfies GSC, and a GSC
counterexample has at least two simple modules.
(c) Every classical witness for `semi-Gorenstein-projective ≠
Gorenstein-projective` is local: Gasharov--Peeva `B_α`/`A_α`,
Liu--Schulz, Jorgensen--Şega's 8-dimensional commutative example,
Ringel--Zhang's `Λ(q)`. By (b) none of them can be deformed to finite
`id(_AA)` while staying local — locality alone forces `id(_AA) = ∞`,
with no reference to the base field. Together with claim 70 the known
examples fail to be counterexamples for two independent reasons:
locality (this claim) and the need for a parameter of infinite
multiplicative order (claim 70).
(d) (Correction to the hunt shape of stratum P-63.) Any deformation of
`Λ(q)` that gains finite `id(_AA)` must leave the local world by
adding a second simple. The whole local `rad³ = 0` stratum, over any
field, is closed.

(e) (Same proof without locality.) Keep track of the vertex: if a f.g.
RIGHT module has `pd = m ≥ 1`, the last projective `Q_m` of its
minimal resolution has NO summand `e_iA` with `S_i ↪ {}_AA`. (A map
`e_iA → e_jA` is left multiplication by an element of `e_j(rad A)e_i`
by minimality, and an embedding `S_i ↪ {}_AA` supplies `0 ≠ t ∈ e_iA`
with `(rad A)t = 0`, which that multiplication kills.)
(f) Hence if EVERY simple left module embeds in `{}_AA` — i.e. `{}_AA`
is a cogenerator, `e_i soc({}_AA) ≠ 0` for all `i` — then
`findim(A^op) = 0`, and with `id(_AA) < ∞` the module `T_R` is
projective and `A` is self-injective. Part (b) is the case `r = 1`.
Mirrored statement with the sides exchanged. NEW PRUNING ROW: a GSC
counterexample has a simple left module that does NOT embed in
`{}_AA`, since otherwise `findim(A^op) = 0` contradicts claim 62(e).
One socle computation per algebra, cheaper than every certificate in
the P-63 sheet.
(i) (Sharp form of (e).) `findim(A^op) = 0` IFF no indecomposable
projective right module embeds into the radical of a projective right
module. (⟸ is (e); ⟹ takes `N = P/e_iA` for an embedding
`e_iA ↪ rad P`, which has `pd N = 1` because a splitting would put a
summand of `P` inside `rad P`.) So the Kasch condition of (f) is the
cheap sufficient criterion, and this is the exact one. Presumably
folklore; recorded because it makes the pruning row exact.
(h) (Name and grade form.) The hypothesis of (f) is the classical LEFT
KASCH condition. Since the image of `Hom(Q_{m-1},A) → Hom(Q_m,A)` lies
in `⊕(rad A)e_i`, one has `top Ext^m_{A^op}(N,A) = ⊕_{i ∈ supp Q_m} S_i`,
so (e) reads: for every right module with `1 ≤ pd N < ∞`, every simple
in the top of `Ext^{pd N}_{A^op}(N,A)` has grade `≥ 1`. Unconditional —
no Auslander condition, no hypothesis on `id`. It is the degree-`0`
shadow of the grade machinery of claim 64(h), and it links GSC to the
Nakayama circle from the end opposite to claim 66: GNC asks each
simple to have `Ext^i(S,A) ≠ 0` for SOME `i`, and Kasch is the extreme
case `i = 0` for all of them. Possibly folklore; the proof is
self-contained.
(g) (Computation.) Eight `GF(2)` algebras, 15 simple right modules:
0 violations of (e); every algebra with full left socle support has no
simple of finite projective dimension, as (f) requires. The run also
corroborates the side convention — a swapped convention would have
reported a clash on `A2` hereditary.
(k) (Second computation, closed stratum.) All seven P-56 quivers over
`GF(2)`, every subset of the degree-two paths plus all degree-`L`
paths, `L ∈ {3,4}`: 140 presentations. 101 (72%) are Kasch, so the
pruning row of (f) excludes them by ONE socle computation. Of the 31
with finite `id(A_A)`, the 12 that are Kasch are self-injective —
theorem confirmed 12/12, 0 failures. Residual set (finite `id`, not
Kasch): 19 presentations, all monomial and hence covered by claim 58.
Cross-check: the Loewy-3 finite-`id` count 13 agrees with P-59's
independent run.

Evidence:
- [`2026-08-01-011911-no-local-algebra-is-a-counterexample-and-every-known-witness-is-local.md`](notes/2026-08-01-011911-no-local-algebra-is-a-counterexample-and-every-known-witness-is-local.md)
  (§1 Lemma P65-1 with proof, §2 Theorem P65-2 with two proofs, §3 the
  table of classical witnesses, §4 Lemma P65-3, Theorem P65-4,
  Proposition P65-6 and Corollary P65-5, §5 four checks)
- [`results/gorenstein-symmetry-proof/p65-socle-support.md`](../../results/gorenstein-symmetry-proof/p65-socle-support.md)
- [`results/gorenstein-symmetry-proof/p66-kasch-gf2.md`](../../results/gorenstein-symmetry-proof/p66-kasch-gf2.md)
- `experiments/gorenstein-symmetry-proof/p65-socle-support-and-finite-pd.py`
- `experiments/gorenstein-symmetry-proof/p66-kasch-over-the-closed-gf2-stratum.py`

Dependencies: claims 48(c), 63(d),(e), 71; Ringel--Zhang 6.1;
Jorgensen's Bielefeld 2009 abstract for the Gasharov--Peeva and
Jorgensen--Şega presentations
Date: 2026-08-01T01:45:43+09:00 (parts (e)-(k) added
after the original 01:19:53 entry)
Agent: claude
Type: proof + computation

<!-- former claim 72 -->

### 72. GSC reduces to finite base fields

Status: proved/agent, self-contained modulo standard commutative algebra
(completion faithfully flat, idempotents lift over complete local rings,
Nakayama, Zariski's lemma). Novelty not established: both ingredients
are textbook, a literature check found no statement of the assembly, so
it may be folklore and should be re-labelled if a source turns up.

Statement: (a) MAIN. If GSC holds for every finite-dimensional algebra
over every FINITE field, it holds over every field. Equivalently, every
counterexample specialises to a counterexample over a finite field. With
Corollary P64-10 the same holds with `𝔽̄_p` in place of "finite".
(b) The descent. A counterexample `A` over `K` with `dim_K A = d` is
`A_R ⊗_R K` for `A_R` free of rank `d` over the subring `R ⊆ K`
generated over the prime ring by the structure constants; `R` is a f.g.
`ℤ`- or `𝔽_p`-algebra domain, hence Jacobson with FINITE residue fields
at closed points. By field-extension invariance of `pd` (Input 1 of the
note; no separability needed) `A_{Frac R}` is a counterexample too.
(c) GENERISATION. For `Λ` an `R`-algebra free of finite rank and `M` a
f.g. `Λ`-module flat over `R`: if `M ⊗ κ(p)` is projective for SOME
prime `p`, then `M ⊗ Frac R` is projective. Proof by completing at `p`,
lifting the idempotent that cuts out `M ⊗ κ(p)`, Nakayama to get
`M ⊗ R̂ ≅ P` projective, then a prime of `R̂` over `(0)` and descent of
`pd` along a field extension. Contrapositive: `pd` cannot DROP under
specialisation, so `id = ∞` at the generic point forces `id = ∞` at
EVERY point.
(d) SPREADING OUT. If `M ⊗ Frac R` is projective then `M ⊗ κ(x)` is
projective for every `x` in a nonempty basic open `D(f)`: clear
denominators in a generic splitting, using that `Hom_Λ(M,−)` commutes
with flat base change for `M` finitely presented.
(e) Assembly. Resolve `D(A_R)` on each side by f.g. projectives; all
syzygies are `R`-flat, so they compute `pd` in every fibre. (c) applied
to the infinite side and (d) to the finite side leave a nonempty open
set on which both hold; a closed point of it has a finite residue field.
(f) AMENDMENT TO 71(b). "Finite is a genuine restriction" is true for
the class of ALGEBRAS and false for the CONJECTURE: not every algebra
descends to a finite field, but every counterexample does.
(g) The sharpest target, now covering everything: by claim 47(b), if
every semi-Gorenstein-projective module over every finite-dimensional
algebra over a FINITE field is Gorenstein-projective, then GSC holds
over every field. By claim 70 no mechanism in the literature produces
such a module over a finite field, and by claim 70(c) any witness there
has `dim Ω^jG → ∞`.
(j) PRIME FIELD / FINITE RINGS. `GSC(A)` is a property of the RING `A`,
and a f.d. algebra over `𝔽_{p^e}` is a f.d. `𝔽_p`-algebra of dimension
`ed`, i.e. a finite ring of characteristic `p`. So with (a): GSC for all
finite rings of prime characteristic implies GSC for all f.d. algebras
over all fields. The reduction does NOT lower the characteristic — a
`GF(2)` search closes the `𝔽_2`-forms of a dimension, not the dimension
— and does not reach artin algebras over a general commutative artinian
base, where the descent has no domain to be free over.
(k) FINITE AND SPLIT. Over a non-closed field a basic algebra need not
be `kQ/I` (its semisimple quotient is a product of matrix rings over
finite fields), so (j) costs the quiver shape. The opposite trade keeps
it: enlarging a finite `k` to a finite splitting field is separable, so
`rad` base-changes and `A_{k'}/rad` splits; with claim 70(a) and Morita,
GSC for all `A = kQ/I` with `k` FINITE implies GSC in general. (j) and
(k) cannot be combined. For the hunt, (k) is the useful one: the
quiver-with-relations shape is fully general as long as the coefficient
field ranges over all finite fields, not just `GF(2)`.
(h) SCOPE, why this proves neither too much nor the wrong thing.
Semi-Gorenstein-projectivity is an infinite intersection of OPEN
conditions, so witnesses do NOT specialise — no tension with
Ringel--Zhang. The finitistic dimension conjecture does not reduce this
way either: `findim = ∞` needs a different module for each degree, so
there is no single flat family to specialise. GSC reduces precisely
because both sides are statements about ONE module, `D(A)`.
(i) (Computation.) The finite-field shadow of (d) is that in a
one-parameter family the parameters with finite `id` are the points of
a fixed Zariski open, so the EXCEPTIONAL class stays bounded while the
majority scales with `2^m`. Measured on four families over `GF(2)`,
`GF(4)`, `GF(8)`, `GF(16)`, every scalar including `0`: the quantum
exterior family has exceptional count exactly `1` (the degenerate
member `q = 0`) at all four field sizes while the finite-`id` class
grows `1, 3, 7, 15`; the other three families are constant in `q`.
No family shows an exceptional class growing with the field.

Evidence:
- [`2026-08-01-020016-gorenstein-symmetry-reduces-to-finite-base-fields.md`](notes/2026-08-01-020016-gorenstein-symmetry-reduces-to-finite-base-fields.md)
  (§1 the two inputs, §2 Lemma P67-2, §3 Lemma P67-3, §4 the proof of
  Theorem P67-1, §5 consequences, §6 scope, §7 checks)
- [`results/gorenstein-symmetry-proof/p67-parameter-families.md`](../../results/gorenstein-symmetry-proof/p67-parameter-families.md)
- `experiments/gorenstein-symmetry-proof/p67-specialisation-of-injective-dimension.py`

Dependencies: claims 47(b), 71 (Lemma P64-1, Corollary P64-10); standard
commutative algebra as listed
Date: 2026-08-01T02:12:02+09:00
Agent: claude
Type: proof + computation

<!-- former claim 73 -->

### 73. Canonical cosyzygy dimensions decide GSC over every field

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over any field and
assume `id(_A A)=n<infinity`. Write `Z_i` for the minimal right
cosyzygies of `A_A`, continuing by zeros after termination.
Then `id(A_A)<infinity` if and only if `dim_k Z_i` is bounded, if and
only if it has an infinite bounded subsequence. If `id(A_A)=infinity`,
then each `pd(Z_i)` is finite, `pd(Z_i)>=i`, and `dim_k Z_i` tends to
infinity. In particular a nonzero repeat in the minimal right
cosyzygy sequence certifies `id(_A A)=infinity` over every field.

Evidence:
- [2026-09-05-135327](notes/2026-09-05-135327-cosyzygy-growth-over-arbitrary-fields.md), Theorem 2 and the self-contained uniform-dimension lemma.
- [2026-08-01-023219](notes/2026-08-01-023219-cosyzygy-dimensions-decide-gsc-over-a-finite-field.md),
  original finite-field argument.

Dependencies: claim 62 for the original cosyzygy setup; the note gives
an independent proof of the needed bounds.

<!-- former claim 78 -->

### 78. The radical-layer prune: certificate (C10) and the sharp exclusion

Status: (a) literature, audited at ABSTRACT level from arXiv:0709.4253;
(b)-(c) proved/agent from (a) plus claim 62(d); (d)
verified-computationally, closed scope.

Statement: (a) (Huard--Lanzilotta--Mendoza, *Finitistic dimension
through infinite projective dimension*, Bull. LMS 41 (2009) 367--376,
arXiv:0709.4253.) An artin algebra having AT MOST THREE radical layers
of infinite projective dimension has finite finitistic dimension. The
abstract was read verbatim from arXiv on 2026-08-01; the proof is not
held in `references/` and has not been read.
(b) NEW CERTIFICATE (C10), a proof-producing prune. Compute the radical
layers `rad^i A / rad^{i+1} A` of the regular module — they are
semisimple — and run the bounded syzygy test on each. If at most three
are left with infinite projective dimension then `findim < ∞` on that
side, so by claim 62(d) GSC holds for `A`. One-directional: it proves
GSC for an algebra, never refutes it, and it needs a layer of FINITE
`pd`, which a bounded test can prove.
(c) (Sharp pruning row, replacing the `rad³ = 0` row.) A GSC
counterexample has at least FOUR radical layers of infinite projective
dimension on the side where `findim = ∞` (claim 62(e)). Since an
algebra of Loewy length `L` has exactly `L` layers, this forces
`L ≥ 4`, and at `L = 4` it forces EVERY layer to have infinite `pd`.
The `rad³ = 0` exclusion of claim 77(a) is the special case `L = 3`, so
(a) subsumes the Igusa--Todorov entry the sibling ledger records.
(d) (Computation.) The open Loewy-4 region of claim 77(c) — 42
non-monomial presentations on `C2L`, `K2R`, `L2A` over `GF(2)`, layers
tested on both sides at bound 6, cap 120, 44 s. The prune fires on
BOTH sides for 0, on exactly one side for 5, and on neither for 37.
All five firings are the same mechanism: the top layer `rad³` is
projective, because on `L2A` the surviving degree-three paths end at
the sink. Three of the five are the presentations P-71 already found
Gorenstein — the prune and the search agree where both speak — and two
were undecided, so they are now excluded in the orientation whose
infinite-`findim` side is the pruned one. Weak on this stratum, and
exactly as the sharp form (c) predicts: at Loewy 4 all four layers must
be infinite, and here they nearly always are.
(e) (Validation.) `kQ/rad²` with `Q : 1 → 2 → 3`: layers of `pd` 2 and
1, both finite, prune fires — correct, `gldim = 2`. `k[x]/(x³)`: three
layers, all of infinite `pd`, `3 ≤ 3`, prune fires — the rad-cube-zero
case.

Evidence:
- [`results/gorenstein-symmetry-proof/p72-radical-layer-prune-gf2.md`](../../results/gorenstein-symmetry-proof/p72-radical-layer-prune-gf2.md)
- `experiments/gorenstein-symmetry-proof/p72-radical-layer-prune.py`

Dependencies: claims 62(d),(e), 78; Huard--Lanzilotta--Mendoza
arXiv:0709.4253 (abstract-level audit)
Date: 2026-08-01T04:07:51+09:00
Agent: claude
Type: literature + proof + computation

<!-- former claim 80 -->

### 80. GSC reduces to the strongly connected blocks of the quiver

Status: (a),(c) proved/agent on ONE literature input (Fossum--Griffith--
Reiten Theorem 5.2, secondary-audited only — the same flag as claim 79);
(b) proved/agent with no new input; (d) verified-computationally.

Statement: (a) (Theorem P82-1, the SCC reduction.) Let `A = kQ/I` be a
basic artin algebra, `C_1, …, C_m` the strongly connected components of
`Q`, and `A_i = e_iAe_i` for `e_i = Σ_{v ∈ C_i} e_v`. Then
`findim A ≤ (m - 1) + Σ_i findim A_i`, and the same for `A^op`; so if
every `A_i` has finite finitistic dimension, `A` satisfies GSC. The
route is: reachability orders the components, `e_jAe_i = 0` for `j > i`,
the corner `fAf` on the later components has exactly those components,
and the triangular-matrix inequality of claim 79 applies at each step;
claim 62(d) converts. Claim 79(a) is the case where every component is a
single vertex, since `e_vAe_v` is local and claim 71(a) gives
`findim = 0`.
(b) (Single-arrow cycles, NO new input.) If every vertex of `Q` has one
incoming and one outgoing arrow then `kQ/I` is Nakayama, hence
representation-finite, hence `findim < ∞` and GSC holds by claims 58 and
62(d). So `C_2` and `C_3`, listed as open in claim 79(c), are CLOSED.
Two riders: every path space of `kC_n` is one-dimensional, so
`Σ_{d ≥ d_0} λ_d p_d = p_{d_0}·(unit)` and every admissible ideal is
monomial — Green--Kirkman--Kuzmanovich closes them a second time; and a
strongly connected quiver on `≥ 2` vertices that is not a single cycle
has a vertex of out-degree `≥ 2`, so two distinct paths out of it meet
again and it has PARALLEL PATHS.
(c) (What a counterexample contains.) A GSC counterexample has
`findim(A^op) = ∞` (claim 62(e)), so by (a) some component block has
`findim(A_i^op) = ∞`. By claim 71(a) that block has `≥ 2` vertices and
by (b) it is not a single cycle. Hence: A GSC COUNTEREXAMPLE CONTAINS A
STRONGLY CONNECTED BLOCK ALGEBRA WITH AT LEAST TWO VERTICES, WITH
PARALLEL PATHS, AND WITH INFINITE FINITISTIC DIMENSION ON ONE SIDE — a
counterexample to the little finitistic dimension conjecture. Claim
62(e) said the counterexample refutes little FDC; this says where the
refutation lives.
(d) (Check of the structural step, with a negative control.) Three
quivers with two components each, every `GF(2)`-subspace of the
degree-two span as ideal, Loewy 4 and 5: 352 presentations, 32
non-monomial, every backward corner `dim e_jAe_i = 0` and every diagonal
corner equal to the induced subquiver algebra, 0 failures. With the
component order reversed all 176 fail, so the test discriminates. This
checks the structural step ONLY; the inequality input is untouched.
(e) (Frontier.) The quivers that survive every row are strongly
connected with `≥ 2` vertices and parallel paths — on two vertices
`C2L`, `K2R`, `K22` and their supersets. Claim 82 subsequently searches
the `GF(2)` graded Loewy-4 ideals `V + W + rad⁴` on `C2L` and `K2R`,
with `W ⊆ (kQ)_3` free above `Q_1·V + V·Q_1`. The residual frontier is
the 513 unresolved representatives there, `K22` and larger quivers,
and fields beyond `GF(2)`.

Evidence:
- [`2026-08-01-081738-gsc-reduces-to-the-strongly-connected-blocks.md`](notes/2026-08-01-081738-gsc-reduces-to-the-strongly-connected-blocks.md)
- [`results/gorenstein-symmetry-proof/p74-scc-block-triangular-gf2.md`](../../results/gorenstein-symmetry-proof/p74-scc-block-triangular-gf2.md)
- `experiments/gorenstein-symmetry-proof/p74-scc-block-triangular-check.py`

Dependencies: claims 58, 62(d),(e), 72(a), 80; Fossum--Griffith--Reiten
LNM 456 Thm 5.2 (secondary-audited)
Date: 2026-08-01T08:17:38+09:00
Agent: claude
Type: proof + computation

<!-- former claim 81 -->

### 81. Two simples of infinite injective dimension are needed on each side

Status: (a),(b) proved/agent on a PRIMARY-held input (Green--
Psaroudakis--Solberg arXiv:1808.03564, arXiv source now in
`references/`, statements transcribed verbatim); (c),(d)
verified-computationally, closed scope.

Statement: (a) (Theorem P83-1.) Let `A` be an artin algebra. If AT MOST
ONE simple RIGHT `A`-module has infinite injective dimension, then
`findim(A^op) < ∞`, so by claim 62(d) `id(_AA) < ∞ ⟹ id(A_A) < ∞` and
`A` IS NOT A GSC COUNTEREXAMPLE. The same on the left simples gives
`findim(A) < ∞` and the reverse implication; FULL GSC NEEDS BOTH SIDES,
since claim 62(d) is one-directional and claim 62(a) already gives
`findim(A) ≤ id(_AA)` for free, so the left side alone says nothing
about a counterexample. Route: the corollary attributed to
Solberg in the source reads "Let `Λ` be an Artin algebra and `e` an
idempotent element. Then
`findim Λ ≤ findim eΛe + sup{ id_Λ S | S simple Λ/ΛeΛ-module }`"; take
`e` on the vertices whose simple has infinite injective dimension, so
the supremum is finite and `eΛe` is zero or local, where claim 71(a)
gives `findim = 0`. MORE GENERALLY it holds as soon as that CORNER has
finite finitistic dimension, so claims 58, 71(a), 78, 79, 80, 81 may be
applied to the corner instead.
(b) NEW PRUNING ROW (Corollary P83-2). A GSC counterexample has at least
TWO simple RIGHT modules of infinite injective dimension, equivalently
at least two simple LEFT modules of infinite projective dimension. On
two vertices that means BOTH. A quiver with a source has a simple
projective right module, hence a finite value there, so a counterexample
quiver has no source — one more proof that it must be strongly connected
(compare claim 80(c)).
(c) NEW CERTIFICATE (C11). Since `id(M) = pd(DM)` and `D` sends the
simple right module at `v` to the simple left module at `v`, the test is
a bounded `pd` run on the simples of `A` and of `A^op`. If at least
`r - 1` simples over `A^op` are PROVED to have finite `pd`, then `A` is
excluded as a counterexample; the run on `A` excludes `A^op`; both
together prove GSC. Unresolved simples only make it fail to fire.
Validated on `kQ/rad²` for `1→2→3` (`pd (2,1,0)` on both sides, fires
both ways, `gldim = 2`) and on `k[x]/(x³)` (one simple, infinite,
`1 ≤ 1`, fires both ways).
(d) (Measurement, read with the one-directional correction of (a).)
`C2L`, `K2R`, `L2A` over `GF(2)`, bound 6, cap 120. Loewy 4
(`V + rad⁴`, `rad³ ≠ 0`), 103 presentations, 39 s: fires on BOTH sides,
so GSC proved, 7; excludes the algebra as a counterexample (right side)
9; excludes only the opposite (left side) 66; neither 28. Loewy 3
(`V + rad³`), 135 presentations, 28 s: both 3, excludes the algebra 4,
excludes only the opposite 86, neither 46. THE FIRINGS ARE CONCENTRATED
ON `L2A`, which claim 79 had already closed: its sink makes one simple
projective on one side, which is exactly what the one-sided firing
detects. On the two STRONGLY CONNECTED quivers at Loewy 4 — 34
presentations on `C2L` and `K2R` — the prune fires on both sides 2
times, on the counterexample side 4, and not at all 28. So (C11) is
cheap and correct but WEAK on the actual frontier; its value there is
the pruning row of (b), not the case count.
(e) (Arrow removal, recorded, not yet usable.) Same source: if an arrow
`a` does not occur in a set of minimal generators of `I`, then
`findim Λ < ∞` iff `findim Λ/⟨ā⟩ < ∞`. Useless on Loewy truncations,
where `rad^L ⊆ I` forces every arrow into the minimal generators — a
reason to leave `V + rad^L` presentations. Erdmann--Giatagantzidis--
Psaroudakis--Solberg arXiv:2506.23747 (source held) weakens the
hypothesis to a strict `α`-monomial set, with `findim Λ ≤ findim Γ + 2`.
Both are written out in the note.

Evidence:
- [`2026-08-01-083335-two-simples-of-infinite-injective-dimension.md`](notes/2026-08-01-083335-two-simples-of-infinite-injective-dimension.md)
- [`results/gorenstein-symmetry-proof/p75-c11-simple-injective-dimension-gf2.md`](../../results/gorenstein-symmetry-proof/p75-c11-simple-injective-dimension-gf2.md)
- `experiments/gorenstein-symmetry-proof/p75-simple-injective-dimension-prune.py`
- `references/items/arxiv/1808.03564v1`, `references/items/arxiv/2506.23747v2`

Dependencies: claims 62(d), 72(a),(b), 78, 80, 81; Green--Psaroudakis--
Solberg arXiv:1808.03564 (primary source held)
Date: 2026-08-01T08:33:35+09:00
Agent: claude
Type: literature + proof + computation

<!-- former claim 82 -->

### 82. The graded cubic GF(2) stratum satisfies Gorenstein symmetry

Status: verified-computationally at the stated finite scope, with proved/agent opposite-isomorphisms for the residual cases

Statement: Over GF(2), every retained presentation in the following
finite stratum satisfies id(_A A)=id(A_A), with infinity permitted.
On C2L (a:1->2,b:2->1,x:1->1) and K2R (a,c:1->2,b:2->1), take
I=(V,W,J^4), where V and W are endpoint-block subspaces in path
degrees two and three and W contains Q_1 V+V Q_1. Require rad^3 A
nonzero, omit coordinate-monomial presentations, and take the recorded
representatives under graded linear changes of parallel arrows.
This scope contains 777 presentations; it is not an isomorphism
classification of arbitrary algebras.

Evidence:
- [Euler criterion and explicit opposite-isomorphisms](notes/2026-09-10-143834-graded-euler-closes-the-cubic-loewy-four-stratum.md)
- [Exact scope, results, commands and independent verification](../../results/gorenstein-symmetry-proof/p80-p81-graded-euler-cubic-frontier-gf2.md)

Dependencies: 67 for the necessary graded Euler criterion; the residual
opposite-isomorphisms are proved directly.

<!-- former claim 83 -->

### 83. Minimal syzygies can give periodic auxiliary approximations

Status: proved/agent

Statement: Over every field there exist a nine-dimensional algebra `A`
of global dimension two and a right module `M` of projective dimension
one such that `M` is a syzygy from a projective cover and is both a
submodule and a quotient of an indecomposable summand of `Omega D(A)`,
but `M` does not belong to `add(Omega D(A))`. For each
`G=Omega D(A)` and `G=A direct-sum Omega D(A)`, the right module
`Hom_A(G,M)` over `Gamma=End_A(G)`, acting by precomposition with
usual composition in `Gamma`, is Gorenstein-projective, nonprojective and satisfies
`Omega_Gamma Hom_A(G,M) ≅ Hom_A(G,M)`. Consequently both such
endomorphism algebras have infinite global dimension, and finite
projective dimension over `A` need not remain finite under `Hom_A(G,-)`.

Evidence:

- [The explicit construction and proof](notes/2026-09-05-163951-minimal-syzygy-and-periodic-approximation-obstruction.md)
- [Exact checks over GF(2) and Q](../../results/gorenstein-symmetry-proof/canonical-membership-obstruction.md)
- [Total acyclicity of the periodic auxiliary module](notes/2026-09-08-173916-auxiliary-ext-comparison-and-total-acyclicity.md)

Dependencies: none beyond projective covers, Krull--Schmidt and the
fully faithful functor `Hom_A(G,-)` on `add(G)`.

<!-- former claim 84 -->

### 84. Canonical syzygy endomorphism rings realize arbitrary algebras

Status: proved/agent

Statement: Let `B` be any nonzero finite-dimensional unital algebra over
any field `k`, and put `m=dim_k B` and `h=m^2(2m+1)`. There exists
a split basic three-vertex algebra `A` of dimension `3m+4` and global
dimension two with the following properties. For the minimal right
cosyzygies `Z_j` of `A_A` and `U=Omega Z_2`, one has
`End_A(U) ≅ M_h(B)`. Every endomorphism of `U` factoring through a
projective is zero. Moreover `End_A(Z_2) ≅ M_h(k)`, and the syzygy
map on endomorphisms is the scalar-entry inclusion into `M_h(B)`.
Its image is exactly the endomorphisms lifting through the projective
cover of `Z_2`, without any ambiguity in the lift. Endomorphism rings
use usual composition; syzygies use projective covers.

Evidence:

- [Realization theorem and canonical comparison defect](notes/2026-09-05-172522-canonical-syzygy-endomorphisms-and-comparison-defect.md)
- [Eight exact matrix-presentation checks](../../results/gorenstein-symmetry-proof/canonical-syzygy-lifting.md)

Dependencies: none beyond projective covers, injective envelopes,
Krull--Schmidt and endomorphisms of the regular module.

<!-- former claim 85 -->

### 85. Exact canonical horseshoe defect and its repair

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over any field, with
finite right modules. Put Z_0=A, I^j=E(Z_j), Z_(j+1)=I^j/Z_j, and
U_j=Omega Z_j using projective covers. For j>=2 the horseshoe sequence
0->U_(j-1)->E_j->U_j->0 has E_j in add(A direct-sum Omega I^(j-1)).
Writing its epimorphism q_j, every finite right M satisfies
Coker Hom_A(Omega M,q_j) isomorphic to Ext_A^j(M,A).

If T=D(A)_A has projective dimension two, put S=Omega T and G=A direct-sum S.
Then q_2 is never a right add(S)-approximation, while every q_j for j>=3
is a right add(G)-approximation. Put r=dim Ext_A^2(T,A)>0. Adjoining r
representative maps S->U_2 repairs q_2 to a right add(G)-approximation
with kernel L of projective dimension at most one and
Ext_A^1(S,L) isomorphic to Ext_A^1(S,S)^r direct-sum
Ext_A^1(S,P(Z_1)). For Gamma=End_A(G) and H=Hom_A(G,-),
H(U_2) and Ext_A^1(G,A) are isomorphic in D_sg(Gamma).
No vanishing of the displayed repair obstruction is asserted.

Evidence:
- [Uniform defect formula and repair](notes/2026-09-08-173026-canonical-horseshoe-defect-and-repair.md)
- [Gamma-linear defect and exact auxiliary comparison](notes/2026-09-08-173916-auxiliary-ext-comparison-and-total-acyclicity.md)

Dependencies: projective covers, injective envelopes and dimension shifting.

<!-- former claim 86 -->

### 86. Low-pd canonical cosyzygy summands and the first-Ext-only alternative

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over any field, with
finite right modules, T=D(A), n=pd T>=1 finite, and Z_j the minimal
right cosyzygies of A. If j>=n and Z_j has a noninjective indecomposable
summand C with pd C<=j, then T direct-sum C is a finite-pd
self-orthogonal module with |A|+1 indecomposable types; DC is a
nonprojective left ARC witness and A direct-sum DC is an oversized
left Wakamatsu tilting module. If n=2 and pd Z_2=3, the kernel W of
a minimal right add(T)-approximation onto Z_2 has pd W=2,
Ext^{>=2}(W,W)=0 and Ext^1(W,W) isomorphic to Ext^3(Z_2,A)!=0.
These are conditional constructions; no required C or GSC
counterexample is asserted to exist.

Evidence:
- [Cosyzygy witness, stable transport and approximation kernel](notes/2026-09-08-185819-cosyzygy-summands-and-first-ext-obstruction.md)

Dependencies: injective coresolutions, Auslander--Reiten duality conventions,
dimension shifting and the definition of Wakamatsu tilting.

<!-- former claim 87 -->

### 87. First self-Ext survives whole-module extensions and stable semibrick constructions

Status: proved/agent

Statement: If Ext_A^1(W,W)!=0 and Ext_A^2(W,W)=0, every nonzero
finite module filtered by copies of the whole W has nonzero first
self-Ext. More generally, in a Hom-finite idempotent-complete triangulated
category, if End(S) is a division ring, Hom(S,S[1])!=0 and
Hom(S,S[2])=0, the finite extension closure of S is summand-closed
and every nonzero object in it has nonzero first self-Hom. For the
canonical W of claim 86, if End(W) modulo maps through injectives is
a division ring, every noninjective direct summand of every module
filtered by whole copies of W and injectives has nonzero first self-Ext.
Over C, let S_1,...,S_t be orthogonal split bricks in a dg-enhanced
Hom-finite idempotent-complete triangulated category, with all pairwise
Hom in degree two zero. For any finite extension object X with a chosen
S_i-filtration, Hom(X,X[1]) surjects onto the sum of Hom(S_i,S_i[1])
over the types occurring in that filtration. If every S_i has nonzero
first self-Hom, their extension closure is summand-closed and contains
no nonzero rigid object. These hypotheses apply to the canonical
quotient when W has semisimple stable endomorphisms and each noninjective
indecomposable summand has nonzero first self-Ext. Neither condition
is asserted for arbitrary canonical W.

Evidence:
- [Extension surjection, triangulated summand proof and stable realization](notes/2026-09-08-193735-first-ext-survives-self-extensions-and-stable-summands.md)
- [Split semibrick trace theorem and cycle-only counterexample](notes/2026-09-08-200725-semibrick-loop-traces-and-cycle-boundary.md)

Dependencies: `gorenstein-symmetry-proof:86` for the canonical application;
Iyama--Yang, arXiv:1408.2678v3, TeX1035--1063,1149--1158,1252--1266;
Keller, arXiv:math/9910179v2, TeX725--752,899--939,1997--2084, and
arXiv:math/0510508v3, TeX772--789, for the enhanced models.

<!-- former claim 88 -->

### 88. Finite parameter endomorphism algebras have both self-injective dimensions two

Status: proved/agent

Statement: Let Λ(q) be the 36-dimensional algebra of
`periodicity-conjecture-proof:7`, defined by the same presentation over any
field k and any q∈k*. For every finite nonempty F⊂k*, put
M=Λ(q)⊕⊕_(λ∈F)U_λ and Γ=End_Λ(M), with ordinary composition.
Then id(_ΓΓ)=id(Γ_Γ)=2. For these right Λ-modules the Nakayama functor
sends U_λ to U_(λ/q), and τU_λ≅U_λ. No infinite-order or algebraic
closedness hypothesis is needed for these conclusions.

Evidence:
- [Frobenius calculation and both injective resolutions](notes/2026-09-08-234425-finite-parameter-endomorphism-algebras-are-two-gorenstein.md)

Dependencies: the all-field path basis and module recurrence in the evidence
note of `periodicity-conjecture-proof:7`; projective presentations and
injective copresentations defining Auslander–Reiten translation.

<!-- former claim 89 -->

### 89. One indecomposable added to a tau-stable generator preserves Gorenstein symmetry

Status: proved/literature

Statement: Let Λ be a finite-dimensional self-injective algebra over a
field and T a generator-cogenerator with add(τT⊕Λ)=add(T). For every
indecomposable Λ-module X, Γ=End_Λ(T⊕X) satisfies Gorenstein symmetry:
id(_ΓΓ) is finite if and only if id(Γ_Γ) is finite. No finiteness or
uniform bound on these dimensions is asserted.

Evidence:
- [Chen–Koenig source and proof check, with application to the mixed generator](notes/2026-09-09-000612-one-additional-indecomposable-preserves-gorenstein-symmetry.md)

Dependencies: Chen–Koenig, *Ortho-symmetric modules, Gorenstein algebras
and derived equivalences*, arXiv:1506.03337v1, TeX1491–1530 and
1577–1636; `gorenstein-symmetry-proof:88` only for the Λ(q) application.

<!-- former claim 90 -->

### 90. Mixed Markov generators have infinite self-injective dimensions

Status: proved/agent

Statement: Over any field k, let q,λ∈k×, let Λ=Λ(q) be the
36-dimensional skew Markov algebra, and put
M=Λ⊕U_λ⊕S₁⊕S₂ and Γ=End_Λ(M), with right Λ-modules and ordinary
composition. Then Γ is split basic with six simples and dimension 49,
both self-injective dimensions are infinite, and both little finitistic
dimensions are three. The finite M-resolution objects are exactly
add(M⊕P₁/soc P₁); the finite M-coresolution objects are exactly
add(M⊕rad P₂). Relative (co)resolutions mean those preserved by
Hom(M,−), respectively Hom(−,M). Every finite relative dimension is
at most one. Moreover Γ is isomorphic to Γ^op exactly when q=1.

Evidence:
- [Terminal Ext obstruction, exact relative classes and finitistic dimensions](notes/2026-09-09-022227-mixed-markov-generators-have-infinite-self-injective-dimensions.md)
- [Self-oppositeness classification](notes/2026-09-09-002438-two-simple-generator-is-not-self-opposite.md)

Dependencies: claim 88; the evidence note cites the all-field path basis
and simple resolutions of Λ(q).

<!-- former claim 91 -->

### 91. The canonical injective-trace quotient is an evaluated top-Ext defect

Status: proved/agent

Statement: Let A be finite-dimensional over any field, T=D(A),
pd_A T=n≥2 and 𝓑=T^{perp>0}. Let Z_n be the canonical n-th right
cosyzygy of A, let W be the kernel of a right add(T)-approximation
onto Z_n, and put Q(Y)=Y/Tr_T(Y). Then W∈𝓑 and, naturally for
Y∈𝓑, Ext_A^(n−1)(W,Y)≅Q(Y) as k-vector spaces and
Ext_A^i(W,Y)=0 for i≥n. If R=End_A(T) and Δ=Ext_A^n(T,A)
is a right R-module through the source T, then
Q(W)≅Δ⊗_R T as right A-modules, Q(W)∈Fac(add T), and Q²(W)=0.
For n=2, Q preserves 𝓑 and Ext_A^{>0}(W,Q(W))=0; no projective-
dimension or self-orthogonality assertion about Q(W) is imposed.
The R-action in the tensor formula is distinct from the target-A
action on Δ.

At n=2, if the approximation is right minimal, GSC(A), W=0,
rigidity of W, Q(W)=0 and Δ⊗_R T=0 are equivalent. This concerns
the whole canonical W; it does not exclude a rigid noninjective
proper summand. Writing J=D(A_A) as a left module, V=Ω²J=DZ₂,
C=Tr(ΩJ), G=DQ(W), and *=Hom(−,A), the source module Δ identifies
via R≅A with ker(C→C**), that evaluation is onto, and
G≅Ext_right¹(C**,A)≅coker(V→V**). There is a retraction
r:V**→V of evaluation with kernel G. Moreover id_left V≤3,
Ext_left^(≥2)(V,V)=0 and dim_k Ext_left¹(V,V)=dim_k G.
For E=DW one has id_left E≤2, Ext_left^{>0}(E,A)=0 and
G=ker(E→E**). Evaluation E→E** is onto exactly when W=0.
The quotient B=E/G is torsionless, with
Ext_left¹(B,A)≅G* and Ext_left^{≥2}(B,A)=0.
No vanishing of G or reflexivity of G is asserted.

Still at n=2, put L=Δ⊗_R T and S=End_A(W). Its natural S-bimodule
Ext¹(W,W) factors through Sbar=S/[injectives]. The canonical functor
Ω_(add T)Σ² induces α:A→Sbar. Restriction along α gives
η·α(a)=ηa and α(a)·η=(Ext²(T,l_a)⊗1)(η), where l_a is left
multiplication. For the corresponding additive decomposition
W=⊕W(i) from A=⊕e_iA, Ext¹(W(i),W(j))≅e_jLe_i.
With the target-left A-action, Hom_A(L,A)=Ext_A¹(L,A)=0, also for
every source-idempotent column Lp, p∈S. All its Ext into A is
concentrated in degree two. No surjectivity of α, right A-linearity
of arbitrary source actions, or vanishing diagonal corner is asserted.
The evaluation cokernel F=coker(DW→(DW)**) is isomorphic
as a left A–right Sbar bimodule to D({}_Sbar Sbar_α), where s·a=sα(a).
Moreover Ext_left¹(F,A)=0 and Ext_left²(F,A)≅G* as Sbar–A bimodules.

Evidence:
- [Canonical dimension shifts, pullback and evaluation proof](notes/2026-09-09-014308-canonical-injective-trace-and-corrected-ext-scope.md)
- [Canonical tilting completion](notes/2026-09-09-020650-canonical-tilting-completion-excludes-the-equality-staircase.md), section 3.
- [Source action, split biduality and the extension obstruction](notes/2026-09-09-025816-source-defect-biduality-and-the-extension-obstruction.md)
- [Canonical approximation and failure of repeated bidual embeddings](notes/2026-09-09-040318-one-canonical-bidual-embedding-and-the-next-kernel.md)
- [The full canonical evaluation cokernel](notes/2026-09-09-084719-the-full-canonical-evaluation-cokernel.md)
- [The restricted action, first Ext and hereditary summand](notes/2026-09-09-091240-hereditary-canonical-endomorphisms-force-a-rigid-summand.md)
- [Full actions and the second-Ext coupling](notes/2026-09-09-102017-canonical-serre-coupling-and-extraction-in-global-dimension-two.md)
- [Full actions, canonical corners and target-side grade](notes/2026-09-09-045428-canonical-ext-actions-diagonal-corners-and-target-grade.md)

Dependencies: `gorenstein-symmetry-proof:40` and
`gorenstein-symmetry-proof:68`; injective approximations, dimension
shifting, ring duality and tensor right exactness.

<!-- former claim 92 -->

### 92. Two distinct parameters give self-injective dimension six

Status: proved/agent

Statement: Over any field k, let q,λ,μ∈k× with λ≠μ, let Λ=Λ(q)
be the 36-dimensional skew Markov algebra, and put
M=Λ⊕U_λ⊕U_μ⊕S₁⊕S₂ and Γ=End_Λ(M), using finite right Λ-modules
and ordinary composition. Then Γ is split basic with seven simples,
dimension 56 and integer Cartan determinant 4. Both self-injective
dimensions and both little finitistic dimensions are six; its global
dimension is infinite. Writing T_i=τS_i=τ⁻¹S_i, the exact relative
dimensions are M-resdim(T₁)=M-coresdim(T₂)=4 and
M-resdim(T₂)=M-coresdim(T₁)=3. Relative resolutions are preserved by
Hom(M,−), and relative coresolutions by Hom(−,M).

Evidence:
- [Four minimal relative resolutions and homological dimensions](notes/2026-09-09-024235-two-distinct-parameters-give-gorenstein-dimension-six.md)

Dependencies: claim 88; the all-field basis and simple resolutions
in the evidence note of `periodicity-conjecture-proof:7`.

<!-- former claim 93 -->

### 93. Canonical Hochschild coinvariants exclude an isotypic nonzero kernel

Status: proved/agent

Statement: In the minimal n=2 setup of claim 91, use the specified target
and source A-actions on L=Δ⊗_(End T)T and put Sbar=End_A(W)/[injectives].
Over every field, HH_0(A,L)=HH_1(A,L)=0 and
HH_0(Sbar,Ext_A¹(W,W))=0. Here HH_0(S,E)=E/[S,E]. For the canonical
map α:A→Sbar there is an isomorphism
HH_1(Sbar,L)≅L⊗_(Sbar^e)Ω¹_(Sbar/A), where
Ω¹_(Sbar/A)=ker(Sbar⊗_A Sbar→Sbar); no vanishing of this tensor is
asserted. Also Sbar≅End_A(Z₂)/[injectives], with α induced by double
cosyzygy under this identification. If Sbar/rad Sbar
is split, W is zero or has at least two nonisomorphic indecomposable
summands. If Sbar is split semisimple and W≠0, every indecomposable
summand C of W is noninjective and self-orthogonal, pd C≤2, and
T⊕C is self-orthogonal with |T⊕C|=|A|+1; DC gives the corresponding
left Auslander–Reiten counterexample. Neither W≠0 nor semisimplicity
of Sbar is asserted; over algebraically closed k its semisimple quotient
is automatically split. Over every field there is a ten-dimensional algebra
of global dimension two and a two-summand module U of pd one with Ext^{≥2}(U,U)=0,
End U/[injectives]=End U and HH_i(End U,Ext¹(U,U))=0 for every i≥0,
while neither summand is rigid. This U does not belong to D(A)^{perp>0}.

Evidence:
- [Cyclic trace, spectral sequence and actual hereditary obstruction](notes/2026-09-09-052002-canonical-hochschild-coinvariants-and-summand-obstructions.md)
- [Exact degree-one transfer and an actual Ext countermodel](notes/2026-09-09-054733-first-hochschild-transfer-and-an-actual-ext-countermodel.md)

Dependencies: `gorenstein-symmetry-proof:91` and
`gorenstein-symmetry-proof:86`; derived cyclicity of the two-sided bar
construction; the split semisimple bimodule quotient.

<!-- former claim 94 -->

### 94. A cokernel criterion extracts a self-orthogonal module

Status: proved/agent

Statement: Let A be finite-dimensional over any field, T=D(A),
𝓑=T^{perp>0}, and X,Y∈𝓑. Bars denote Hom modulo maps through
injectives. Suppose Ext_A^{≥2}(X⊕Y,X⊕Y)=0 and Ext_A¹(Y,X)=0.
Let f:Y→X make both maps
bar End(Y)→bar Hom(Y,X), u↦fu, and
Ext_A¹(X,Y)→Ext_A¹(X,X)⊕Ext_A¹(Y,Y), η↦(f_*η,f^*η),
surjective. For any embedding i:Y→I into an injective module,
C=coker((f,i):Y→X⊕I) belongs to 𝓑 and is self-orthogonal.
If f is not an isomorphism modulo injectives, C has a noninjective
indecomposable summand C₀; a basic representative of T⊕C₀ refutes
Boundedness for A, and DC₀ refutes left Auslander–Reiten for A.
These are conditional constructions; existence of such X,Y,f is not
asserted. No finite-pd assumption is required. When pd T,pd X,pd Y
are finite, pd C≤max{pd X,pd T,pd Y+1}; in particular pd C≤3 if
all three input dimensions are at most two.

For X,Y∈𝓑 with Ext^{≥2}(X⊕Y,X⊕Y)=0, suppose instead that
bar End(X)=bar End(Y)=k, bar Hom(Y,X)=kf and bar Hom(X,Y)=0.
Put S=End(X⊕Y)/[injectives] and E=Ext¹(X⊕Y,X⊕Y). If HH_0(S,E)=0,
the same C is noninjective and satisfies Ext¹(C,C)=0,
Ext²(C,C)≅Ext¹(Y,X) and Ext^{≥3}(C,C)=0. Thus C is self-orthogonal
exactly when Ext¹(Y,X)=0. The reverse corner Ext¹(Y,X) is an
S-bimodule direct summand of E with HH_n(S,Ext¹(Y,X))=0 for all n≥0.
No occurrence of this pattern for the canonical GSC kernel is asserted.

Evidence:
- [Direct exact-sequence construction and lifting proof](notes/2026-09-09-054733-a-cokernel-criterion-for-self-orthogonality.md)

Dependencies: injective embeddings, long exact Ext sequences, their
naturality, and duality; no canonical-kernel occurrence is assumed.

<!-- former claim 95 -->

### 95. Coupled actions force a rigid summand for triangular stable endomorphisms

Status: proved/agent

Statement: Let A be finite-dimensional over any field, T=D(A),
S=T₂(k) with primitive idempotents e_X,e_Y and radical generator
f=e_Xfe_Y, α:A→S any unital homomorphism, and E a finite S-bimodule.
If HH_0(S,E)=0, Hom_left-A(Ee_X,A)=0 and e_YE∈Fac(add T) on the
right after restriction along α, then e_XEe_X=0 or e_YEe_Y=0.
No surjectivity of α is required. Consequently, in the minimal n=2
canonical setup of claim 91, if End_A(W)/[injectives]≅T₂(k), some
indecomposable summand C of W is noninjective and self-orthogonal,
pd C≤2, and T⊕C gives a finite-pd Boundedness witness while DC gives
a left Auslander–Reiten witness. No such canonical kernel is constructed.
In that canonical setup E=Ext¹(W,W) always satisfies E⊗_A E=0 and
E⊗_Sbar E=0. Over every field there is nevertheless a finite bimodule
F over the Kronecker algebra R with F⊗_R^L F=0 and HH_n(R,F)=0 for
all n≥0, while both primitive diagonal corners are nonzero. This last
example asserts neither the canonical grade/generation data nor actual
realization as a canonical Ext bimodule.

Evidence:
- [Projective-dual coupling, tensor consequence and Kronecker boundary](notes/2026-09-09-060114-triangular-stable-endomorphisms-force-a-rigid-summand.md)

Dependencies: `gorenstein-symmetry-proof:91` and
`gorenstein-symmetry-proof:93`; restriction, finite duality and the
split triangular module decompositions.

<!-- former claim 96 -->

### 96. Rigid stable projective presentations lift to self-orthogonal modules

Status: proved/agent

Statement: Let A be finite-dimensional over any field, T=D(A)_A, and
W a finite right A-module in T^{perp>0} with Ext_A^{≥2}(W,W)=0. Put
S=End_A(W)/[injectives] and E=Ext_A¹(W,W), with target-left and
source-right actions. If a nonzero finite right S-module V satisfies
pd_S V≤1, Ext_S¹(V,V)=0 and Tor_i^S(V,E)=0 for i=0,1, there is
an actual noninjective C∈T^{perp>0} with
bar Hom_A(W,C)≅V, Ext_A^{>0}(W,C)=Ext_A^{>0}(C,C)=0.
If pd W and pd T are finite, C may be chosen with
pd C≤max{pd W+1,pd T}. A noninjective indecomposable summand C₀
then gives a Boundedness witness by taking the basic representative of
T⊕C₀, and a left Auslander–Reiten witness DC₀. These consequences are
conditional on the stated inputs;
no such algebra or canonical occurrence is asserted.

Evidence:
- [Ordinary-module lifting and explicit singular-pencil construction](notes/2026-09-09-063852-rigid-cokernels-from-stable-projective-presentations.md)

Dependencies: injective embeddings, idempotent lifting, the quotient
Yoneda identification on add(W), and long exact Hom–Ext sequences.

<!-- former claim 97 -->

### 97. Canonical self-Tor and extraction in small endomorphism global dimension

Status: proved/agent

Statement: In the minimal canonical n=2 setup of claim 91, put
E=Ext_A¹(W,W) and S=End_A(W)/[injectives]. Over every field,
Tor_i^A(E,E)=0 for i=0,1. If W≠0 and S is hereditary, there is
an actual noninjective indecomposable direct summand W_i of W with
pd W_i≤2 and Ext_A^n(W,W_i)=0 for every n>0. More precisely some
primitive idempotent e of S satisfies eE=0 and Ee≠0 and lifts to
that summand. No surjectivity assumption on the canonical action
A→S, splitness or algebraic closure is needed. The basic representative
of D(A)⊕W_i is then a finite-pd Boundedness witness, and DW_i is a
nonprojective left Auslander–Reiten witness. In particular a canonical
split parallel-arrow S cannot have both primitive diagonal E-corners
nonzero, regardless of its canonical image. Actual occurrence of a
nonzero canonical W with hereditary S is not asserted.

More generally suppose W≠0 and gl.dim S≤2. Put F={}_α(DS)_S,
G=D(E_S) with its full right S-action, and *=Hom_left-A(−,A).
The left S-module F* is projective. If F*≠0, the same noninjective
direct-summand conclusion holds, with eE=0; Ee≠0 is not asserted.
For either branch, Tor₀,₁^S(E,G*)=0 and
G*≅(E⊗_S F*)⊕Tor₂^S(E,G*) as left S-modules; no splitting as
S–A bimodules is asserted. If F*=0, set X=G* and
J=Hom_A(S,A)=D Ext_S²(X,S). Then X≠0, E⊗_S^L X≅X[2],
Ext_S^{>0}(X,E)=0, and there is an S-bimodule epimorphism
X⊗_k DJ→E. In particular E_left∈Fac X and E_right∈Fac(DJ).
The residual branch is neither excluded nor realized.

Over C there is a four-simple S of global dimension two, a bimodule E
and a nonzero left module X with E⊗_S^L X≅X[2], dim eEe=1 at every
primitive vertex, and HH_i(S,E)=Tor_i^S(E,E)=0 for i=0,1. Moreover
E is injective on the right and Hom_S({}_S E,S)=Ext_S¹({}_S E,S)=0.
This example does not satisfy the canonical evaluation and A-dual
identifications; those hypotheses cannot be discarded in the residual branch.
Another four-simple global-dimension-two example over C satisfies
J=D Ext_S²(X,S), DE∈add J, X=Hom_S(DE,J), the evaluation
isomorphism X⊗DJ≅E, Ext_S^{>0}(X,E)=0, E⊗_S^L X≅X[2],
E⊗_S^L E≅E[2] and HH₀,₁(S,E)=0. Here X is indecomposable
injective and Schur, and all primitive diagonals of E are positive.
It fails the actual A-dual, torsionlessness and coinduction conditions.
Neither example supplies a canonical occurrence or classical resolution.

Evidence:
- [Actual evaluation action, injective coinduction and a rigid summand](notes/2026-09-09-091240-hereditary-canonical-endomorphisms-force-a-rigid-summand.md)
- [Serre coupling and the projective-dual extraction branch](notes/2026-09-09-102017-canonical-serre-coupling-and-extraction-in-global-dimension-two.md)
- [A derived tensor return without the canonical dual coupling](notes/2026-09-09-102418-a-derived-tensor-return-without-the-canonical-dual-coupling.md)
- [Canonical bimodule cogeneration and an internal sharpness example](notes/2026-09-09-105935-canonical-bimodule-cogeneration-and-its-internal-limit.md)
- [Finite source presentation and canonical self-Tor](notes/2026-09-09-063852-canonical-self-tor-and-kronecker-extraction.md)

Dependencies: `gorenstein-symmetry-proof:91`,
`gorenstein-symmetry-proof:93` and `gorenstein-symmetry-proof:95`;
finite duality, Serre equivalence, injective coresolutions and idempotent lifting.

<!-- former claim 98 -->

### 98. The exact source obstruction to canonical double-cosyzygy surjectivity

Status: proved/agent

Statement: Let A be finite-dimensional over any field, T=D(A) as a
right A-module, R=End_A(T), and Z₂ the second right cosyzygy of A.
Put S=End_A(Z₂)/[add T] and let α:End_A(A)→S be the canonical
map. Give Γ=Ext_A¹(T,A) and Δ=Ext_A²(T,A) their right R-actions
by precomposition. There is a natural exact sequence of vector spaces

    Tor₂^R(Δ,T) --d₂--> Γ⊗_R T → coker α → Tor₁^R(Δ,T) →0,

where d₂ is the evaluation transgression of the displayed two-step
injective coresolution, as defined in the evidence. Thus α is onto
exactly when Tor₁^R(Δ,T)=0 and d₂ is onto. The assertion imposes no
heredity or finite-projective-dimension hypothesis and supplies no
vanishing of either obstruction. In the canonical pd_A T=2 setup,
the dual criterion identifies D(coker α) with the kernel of the
natural map from the evaluation cokernel of DW to D(A).

Evidence:
- [Two lifting stages, injective trace and source Tor](notes/2026-09-09-084719-the-exact-source-obstruction-to-canonical-surjectivity.md)
- [Dual transgression and canonical evaluation](notes/2026-09-09-084719-the-full-canonical-evaluation-cokernel.md)

Dependencies: finite injective coresolutions, long exact sequences,
finite Ext--Tor duality and evaluation on add(T); the canonical W
identification in `gorenstein-symmetry-proof:91` for the last assertion.

<!-- former claim 99 -->

### 99. The canonical injective-Schur branch forces a reflexive ideal

Status: proved/agent

Statement: In the residual F*=0 canonical setup of claim 97 over C,
suppose X=Hom_left-A(DE,A) is indecomposable injective and Schur
as a left S-module. Choose primitive e∈S with X=D(eS), and write
K=C_χ for the commuting right character action on X. Then K is
reflexive, RHom_A(Res X,A)=K[−2], and pd_A(Res X)=∞.
The actual left module I=(DE)e embeds as a nonzero two-sided ideal
of A with ia=χ(a)i, End_A(I)=C, Hom_A(I,A)=C·inclusion,
Ext_A^{>0}(I,A)=Ext_A^{>0}(A/I,A)=0, and (A/I)*=ker χ.
One has I=K* inside A; I and N=DE are reflexive. Multiplication
gives N=I⊗_C eS and hence E=X⊗_C DI as full S-bimodules.
For J=Hom_A(S,A) and ν=DS⊗_S^L−, RHom_A(S,A)=νX[−2]
retains its S–A action, J=Hom_A(S,I), and I→J is S-monic and
splits over A. Moreover RHom_S(X,I)=C[−2], E⊗_S^L E=E[2]
as S-bimodules, and HH_n(S,E) is C for n=2 and zero otherwise.

The restricted left A-module J is semi-Gorenstein-projective,
J*=End_S(J) is K-isotypic, and End_S(J) has a unital character.
The A-linear complement J'=ker(ev_1)=Hom_A(S/im α,I) is also
semi-Gorenstein-projective, with J'^*=K^(dim End_S(J)−1).

The ideal I is projective exactly when χ(I)≠0; otherwise I²=0.
In the projective case I=Aa with a²=a and aA=K. A GSC
counterexample A then descends to (1−a)A(1−a), with fewer simple
types and left self-injective dimension at most two. Thus a
counterexample minimal in that at-most-two class requires I²=0
and I nonprojective. In this case, for primitive a∈A with χ(a)=1,
M=Aa/I is torsionless with simple top, M*=rad(aA), and
Ext_A^{>0}(M,A)=0; A/I is torsionless as well. Both I and M have
infinite left pd, and
0→M→M**→Ext_right-A¹(K,A)→0 is its evaluation sequence.
The canonical trace quotient W_e→DI factors through the minimal
right add(DA)-approximation D(Aa)→DI, with kernel DM.
The reduced U=Tr K is indecomposable and left semi-Gorenstein-projective.
There is a minimal two-step approximation 0→I→Aa→P₁*→U→0,
where P₁→rad(aA) is a projective cover, the intermediate image is M,
and stable End(U)=stable End(M)=C. Its evaluation sequence is 0→Ext_right¹(K,A)→U→U**→Ext_right²(K,A)→0.
Neither Ext_right-A¹(K,A)=0, self-orthogonality of I, nor a nonzero
canonical occurrence is asserted.

Evidence:
- [Source evaluation, the Schur ideal and the smaller-corner reduction](notes/2026-09-09-113537-a-canonical-schur-ideal-and-the-smaller-corner-reduction.md)
- [The canonical local module and its evaluation sequence](notes/2026-09-09-120822-the-canonical-local-module-and-its-right-simple-defects.md)
- [Actual-dual factorization, reflexivity and the full derived return](notes/2026-09-09-124101-the-actual-dual-forces-schur-factorization-and-reflexivity.md)
- [The selected transpose and canonical coinduction](notes/2026-09-09-130826-the-transpose-obstruction-and-canonical-coinduction.md)

Dependencies: `gorenstein-symmetry-proof:91` and
`gorenstein-symmetry-proof:97`; ring duality, Krull–Schmidt,
minimal projective resolutions and triangular-algebra exact sequences.

<!-- former claim 100 -->

### 100. The Serre line and the source-evaluation transgression

Status: proved/agent

Statement: Under the actual injective-Schur hypotheses and actions of
claim 99, let i:I→A be the canonical ideal inclusion. The composite
Ext²_S(X,I)→Ext²_A(X,I)→Ext²_A(X,A)=K is nonzero. Thus restriction
is injective, i_* is onto, and 0→Ext¹_A(X,A/I)→Ext²_A(X,I)→K→0
is exact. The resulting maps HH₂(A,E)→HH₂(S,E)=C and
Tor₂^A(E,E)→Tor₂^S(E,E)=E are surjective.

Put Δ=Ext²_right-A(DA,A), with target-left and source-right actions.
Its SOURCE ring evaluation π:Δ→Δ**=X is an A-bimodule epimorphism.
Let V=ker π and H=Ext²_left-A(Δ,A), using the TARGET left action.
For Λ=Δ⊗_A^L DA and the source-coefficient spectral sequence, let
d₂:HH₂(A,E)→HH₀(A,Tor₁^A(Δ,DA)). Write ℓ for the canonical line
im[D K→HH₂(A,E)] dual to i_*. Then ker d₂=ℓ when the actual
pullback π*:K→H is nonzero, and ker d₂=0 when it is zero.
The first alternative is equivalent to Ext¹_left-A(V,A)=0; in the
second this Ext is K. Neither alternative, nor a nonzero canonical
occurrence, is asserted.

Evidence:
- [The detected Serre line and its exact evaluation transgression](notes/2026-09-09-135431-the-canonical-serre-line-and-its-evaluation-transgression.md)

Dependencies: `gorenstein-symmetry-proof:91`, `gorenstein-symmetry-proof:93`
and `gorenstein-symmetry-proof:99`; Serre duality, derived tensor–Hom
adjunction, and the Hochschild coefficient spectral sequence.

<!-- former claim 101 -->

### 101. A nonzero admissible K0-zero complement over a finite field

Status: proved/agent; the complex-field input is proved/literature

Statement: There exist a finite field k and a finite-dimensional
split basic k-algebra B of finite global dimension with 13 simple
modules, together with an exceptional sequence E_1,...,E_13 in
D^b(mod-B) and a nonzero perfect X such that Hom(E_i,X[j])=0 for
all i and all integers j. The total right perpendicular is nonzero
and admissible and has integral K0=0. Consequently K^b(proj-B) has
a presilting object with 13 nonisomorphic indecomposable summands
which is not silting and cannot be completed to a silting object.
Its nonzero admissible perpendicular P has H^q HH(P)=0 for q>0
in cohomological indexing, but has no silting object; every classical
generator has a positive self-Hom. It admits a finite-dimensional dg
endomorphism model. No vanishing of all Hochschild homology or
canonical DA realization is asserted. The field size and ordinary
algebra presentation are not specified.

Evidence:
- [Finite-data specialization preserving a nonzero orthogonal witness](notes/2026-09-09-185059-finite-field-k0-zero-complements-from-an-orthogonal-witness.md)
- [Absolute Hochschild vanishing and the obstruction to every silting generator](notes/2026-09-09-213938-absolute-hochschild-homology-and-the-silting-obstruction.md)

Dependencies: Kalck's complex-field example, the closed-point
finite-residue-field fact, Keller's Hochschild splitting and the
Aihara–Iyama silting K0 theorem; exact sources are in the evidence notes.

<!-- former claim 102 -->

### 102. Canonical dual annihilation and the finite truncation window

Status: proved/agent

Statement: Let A be finite-dimensional over any field, T=DA and
n=pd(T_A)=id(_A A)<infinity. Put U=RHom_right-A(T,A), with target-left
and source-right A-actions, K=U tensor_A^L T, and let K->A->L be the
canonical counit triangle of A-bimodules. Then

    T tensor_A^L U=A,  L tensor_A^L L=L,
    K tensor_A^L L=L tensor_A^L K=0,
    T tensor_A^L L=0,  L tensor_A^L U=0,
    RHom_left-A(L,A)=0.

For every integer s, the finite upper truncation B_s=tau^(>=s)L
has RHom_left-A(B_s,A) in D^[2-s,n-s]. In particular, if L is nonzero
and Q is its highest cohomology module, then Hom_left-A(Q,A) and
Ext_left-A^1(Q,A) vanish. No vanishing of L or its positive
cohomology is asserted.

Evidence:
- [Actual idempotence, regular duality and the exact truncation obstruction](notes/2026-09-09-200507-canonical-dual-annihilation-and-the-truncation-window.md)

Dependencies: `gorenstein-symmetry-proof:13` for degreewise finiteness
and the upper cohomology bound; the tensor identities are proved directly.

<!-- former claim 103 -->

### 103. The localization algebra and all negative cosyzygy maps

Status: proved/agent

Statement: Let A be finite-dimensional over any field with
n=pd(D(A)_A)=id(_A A)<infinity. Write C_j for the minimal right
regular cosyzygies and L for the canonical DA-perpendicular
localization of A. Put C=C_n and S=End_A(C) modulo maps through
finite injectives. Then H^0(L)=S and the nonnegative cohomology
algebra is S direct_sum Ext_A^(>0)(C,C), with Yoneda multiplication.
For every r>=0,

    H^(-r)(L)=Hom_A(C_(n+r),C_n) modulo injective factorizations.

On positive Ext, the A-actions are target pushout and source pullback
through alpha_n, where alpha_j:A->End(C_j)/[injectives] is the
canonical cosyzygy action. At negative degree -r they are target
postcomposition through alpha_n and source precomposition through alpha_(n+r).
In particular L is bounded below exactly when the displayed stable
maps vanish for all sufficiently large r. No such vanishing is asserted.

Evidence:
- [Multiplication, canonical actions and finite-stage negative degrees](notes/2026-09-09-203857-the-full-localization-algebra-and-negative-cosyzygy-maps.md)

Dependencies: `gorenstein-symmetry-proof:13,102` for the canonical
localization and its bounded-above finite cohomology.

<!-- former claim 104 -->

### 104. The full canonical Hochschild trace excludes isotypic cosyzygies

Status: proved/agent

Statement: For finite-dimensional A over any field with
n=pd(DA_A)=id(_A A)<infinity, let L be its canonical right
DA-perpendicular localization of A. There is a dg homological
epimorphism A->R with R isomorphic to L in D(A^e), and
HH(R)=A tensor_(A^e)^L L has no positive cohomology. Here ordinary
Hochschild homological degree p is placed in cohomological degree -p.
If L is nonzero,
put c=sup H*(L)>0, Q=H^c(L), and S=End_A(C_n)/[injectives],
where C_j are the right regular cosyzygies. Then
HH_0(A,Q)=HH_0(S,Q)=HH_1(A,Q)=0.
If S/rad S is split, every C_j for j>=n has at least two
nonisomorphic noninjective indecomposable summand types.
Thus an isotypic noninjective part at any such stage forces GSC
under this splitness assumption. No rigid summand or eventual
vanishing of the backwards stable maps is asserted.

Evidence:
- [Derived cyclicity, finite bar diagonals and the top-coefficient restriction](notes/2026-09-09-211643-the-canonical-hochschild-trace-in-every-dimension.md)
- [Actual dg homological epimorphism and absolute trace identity](notes/2026-09-09-213938-absolute-hochschild-homology-and-the-silting-obstruction.md)
- [The unit removes the first Hochschild edge in every positive top degree](notes/2026-09-09-231446-the-localization-unit-and-the-first-nonzero-self-tor.md), section 5.

Dependencies: `gorenstein-symmetry-proof:13,102,103` for the
canonical localization, bimodule identities and stable cosyzygy algebra.

<!-- former claim 105 -->

### 105. The canonical dual and the unit at infinite bar length

Status: proved/agent

Statement: Let A be finite-dimensional over any field, T=DA,
n=pd(T_A)=id(_A A)<infinity, U=RHom_right-A(T,A), and
K=U tensor_A^L T. Let A->R be the canonical dg homological epimorphism
of claim 104, with counit triangle K->A->R->K[1]. Then

    R tensor_A^L DR=DR=DR tensor_A^L R,
    RHom_left-A(DR,A)=0,
    RHom_left-A(tau^(<=s)DR,A) lies in D^[-s,n-s-2],
    D HH(A,DR)=HH^*(R).

The last identity is not asserted in the reversed duality direction.
The restriction image of D(R-Mod) is exactly the full subcategory
of X in D(A-Mod) with RHom_left-A(X,A)=0, equivalently
DA tensor_A^L X=0. This does not assert standard-truncation closure.
If R!=0 and Q is its highest cohomology module, then
Ext_left-A^(n-1)(DQ,A)=Ext_left-A^n(DQ,A)=0 and
H^0 HH(A,DR)!=0. For every A-bimodule complex Y perfect as a left
A-complex, RHom_(A^e)(R,Y)=0. In particular RHom_(A^e)(R,P)=0
for every P in per(A^e).
Writing K_N for the finite two-sided bar prefix of U tensor_A^L T
of lengths 0,...,N, each K_N is perfect over A^e and K=hocolim_N K_N.
If R!=0, the canonical connecting map delta:R->K[1] is nonzero
and factors through no K_N[1]. Consequently

    hocolim_N RHom_(A^e)(R,K_N)=0,
    H^1 RHom_(A^e)(R,hocolim_N K_N)!=0.

This asserts neither unbounded cohomology support of R nor a finite
nonzero module with vanishing entire regular dual.

Evidence:
- [Canonical dual, derived bimodule adjunction and the surviving connecting unit](notes/2026-09-09-220658-canonical-dual-trace-and-the-infinite-bar-unit.md)
- [Full regular orthogonal and separation of the actual top dual modules](notes/2026-09-09-224608-regular-orthogonality-and-separated-top-duals.md)

Dependencies: `gorenstein-symmetry-proof:13,102,104` for the
canonical localization, regular dual annihilation and actual dg model.

<!-- former claim 106 -->

### 106. The localization unit controls the first nonzero self-Tor

Status: proved/agent

Statement: Let A be an ordinary finite-dimensional algebra over any
field and A->R a dg homological epimorphism, with degreewise finite
cohomology bounded above by c>0 and Q=H^c(R)!=0. The tensor square
of the canonical projection R->Q[-c] is zero in D(A^e).
For 1<=g<=c with H^(c-1)R=...=H^(c-g+1)R=0, put P=H^(c-g)R.
Then Tor_i^A(Q,Q)=0 for 0<=i<=g, and there is an exact A-bimodule
sequence, whose last map is the sum of cohomology products,

    0 -> Tor_(g+1)^A(Q,Q) -> P tensor_A Q direct_sum Q tensor_A P
      -> H^(2c-g)R -> 0.

If g=c, Q is a direct A-bimodule summand of Tor_(c+1)^A(Q,Q), so
c+1 is its exact first nonzero self-Tor degree. In particular Tor_1(Q,Q)=0
for every c>0. For c=1, put S=H^0R and C=coker(A->S). Naturally,

    Tor_2^A(Q,Q) is isomorphic to
    Q direct_sum (C tensor_A Q) direct_sum (Q tensor_A C)

as A-bimodules; no S-bimodule splitting is asserted.
Also Ext_left-A^i(Q,D(Q_A))=0 for 0<=i<=g; these left modules have
no common nonzero summand even after finite sums. The conclusions apply
to the actual GSC localization in claim 104 and the Wakamatsu
localization in homological-implications:104. They do not assert Q=0.

Evidence:
- [Zero top projection, functorial bar filtration and the exact multiplication kernel](notes/2026-09-09-231446-the-localization-unit-and-the-first-nonzero-self-tor.md)
- [The full second-Tor decomposition along the two unit sections](notes/2026-09-10-124306-first-regular-ext-and-the-two-localization-defects.md), sections 5–6.

Dependencies: none for the general statement; `gorenstein-symmetry-proof:104`
and `homological-implications:104` provide its canonical applications.

<!-- former claim 107 -->

### 107. Both top dual windows permit every localization diagonal to survive

Status: proved/agent

Statement: Over every field there is a dg homological epimorphism S->R
from a sixteen-dimensional algebra of global dimension two, obtained
from an actual perfect exceptional-module counit, with H^0R=S via the
unit, H^1R=Q of dimension 441, and no other cohomology. It satisfies

    Q tensor_S^L Q=Q[2], HH(S,Q)=k[2],
    dim e_i Q e_i=(9,24,24,64).

Here shifts are cohomological and D=Hom_k(-,k).
All four primitive diagonal corners are nonzero. Moreover
Hom_left-S(Q,S)=Ext_left-S^1(Q,S)=0 and D(Q_S) is projective as a
left S-module. Thus both canonical top regular-dual windows hold.
Nevertheless RHom_left-S(R,S) is concentrated in degree one of
dimension 65. The dual localization has regular dual supported in
degrees one and two, with dim H^2 minus dim H^1 equal to 95.
This example is not a canonical DA localization or a full-rank
Wakamatsu realization and fails both full regular-dual annihilations.

Evidence:
- [Actual counit, both top windows and the explicit full-dual defects](notes/2026-09-10-013400-a-unital-localization-passing-both-top-dual-windows.md)

Dependencies: derived exceptional-module localization and tensor duality;
GSC105–106 specify the canonical conditions being tested.

<!-- former claim 108 -->

### 108. The canonical unit obstruction and the negative cohomology window

Status: proved/agent

Statement: Let A be basic finite-dimensional over any field,
n=id(_A A)>=2, and suppose the ordinary left regular Ext Euler
matrix E of claim 67 is nonsingular. Let A->R be the actual canonical
DA localization of claim 104. When n=2 the unit A->H^0R cannot be
an isomorphism, regardless of the negative cohomology of R.
For n>=3, if the unit induces A~=H^0R, H^iR=0 for 1<=i<=n-2,
and H^(n-1)R!=0, then n is even and H^(-j)R!=0 for some
1<=j<=n-2. No vanishing of deeper negative cohomology is assumed.
These conditions and conclusions transport by Morita
equivalence. The Euler hypothesis holds for nonsingular ordinary
Cartan and for the graded and filtered classes of claim 67.
Also, a canonical R with only H^0R=A via the unit and one other
nonzero cohomology group H^cR cannot have even c>0 under this Euler
hypothesis. No exclusion of the odd nonmaximal pure case is asserted.

Without Euler injectivity, the hypotheses n=2 and A~=H^0R via the
unit still imply that, for V=Ext_right-A^2(DA,A) with its canonical
bimodule actions and τ=tr_(V_A)(A), the finite left module A/τ
satisfies Ext_left-A^i(A/τ,A)=0 for all i>=0. Nonvanishing of A/τ
is not asserted without further hypotheses.

Evidence:
- [Canonical dual, finite Ext splitting and the negative cohomology window](notes/2026-09-10-021336-the-canonical-localization-forces-nearby-negative-cohomology.md)
- [Right reflexivity, the finite trace quotient and exclusion of the whole n=2 branch](notes/2026-09-10-023442-reflexivity-and-the-canonical-trace-quotient.md)

Dependencies: `gorenstein-symmetry-proof:13,67,102,104,105`.

<!-- former claim 109 -->

### 109. Canonical ordinary biduality is scalar extension along the unit

Status: proved/agent

Statement: Let A be finite-dimensional over any field with id(_A A)=pd(DA_A)=2.
For its actual canonical DA localization A->R, put S=H^0R, alpha:A->S,
I=ker alpha, C=coker alpha, Q=H^1R, and V=Ext_right-A^2(DA,A), with
its target-left and source-right actions. All identities retain outside actions;
stars are ordinary regular duals on the indicated module side. Then
E=V*=D(Q_A) is left semi-Gorenstein-projective, and naturally

    V**=S tensor_A V,   e_V(v)=1 tensor v,   Tor_1^A(S,V)=0.

The first identity is left S–right A linear. There is an exact sequence
0->IV->ker e_V->Tor_1^A(C,V)->0, with
Tor_1(C,V)=Ext_left^1(DC,A) and coker e_V=C tensor V=Ext_left^2(DC,A).
Naturally E**=Hom_right-A(S,E)=E direct_sum D(C tensor Q),
with e_E(e)(s)=es. Put H=Ext_right-A^1(V,A), on its target-left side.
Then H embeds in DC, Ext_left^2(H,A)=C tensor V, and

    D(C tensor Q)=Hom_left-A(Q,H)=(Ext_left-A^2(H,A))*.

For 0->N --j--> P_1->P_0->H->0 with P_i left projective,
D(C tensor Q)=ker(j**:N**->P_1) embeds in coker e_N. Thus reflexivity
of Omega_left^2 H, or finite left Gorenstein-projective dimension of H,
forces C tensor Q=0, makes E reflexive, and gives Y<=-2 for Y below.
Put Y=Q tensor_A^L R, X=R tensor_A^L Q and J=Hom_left-A(S,A). Then

    Y<=-1, H^(-1)Y=C tensor Q;   X<=-1, H^(-1)X=Q tensor C,
    RHom_left-A(DY,A)=RHom_left-A(X,A)=0,
    RHom_left-A(Y,A)=RHom_left-A(R,J)[-2].

In particular Hom_left(Q tensor C,A)=Ext_left^1(Q tensor C,A)=0.
If alpha is surjective, H=0, E is reflexive,
0->I tensor_A V->V->V**->0 is exact, J=ann_r(I), Y<=-2, and

    H^(-2)Y=D Hom_right-A(IV,A)=D Hom_right-S(I/I^2,E)
       =(I/I^2) tensor_S Q=Tor_1^A(S,Q).

Here Hom_right-S(I/I^2,E)=Ext_right-A^1(S,E). The double localization satisfies

    Z=R tensor_A^L Q tensor_A^L R<=0,   H^0Z=Q tensor C tensor Q,
    RHom_left-A(Z,A)=RHom_left-A(DZ,A)=0.

No reflexivity of N, finite left Gorenstein-projective dimension of H,
perfection of J, or vanishing of the remaining defects is asserted.

Evidence:
- [Natural scalar extension and its finite defects](notes/2026-09-10-084326-the-general-unit-is-ordinary-bidual-scalar-extension.md)
- [Coinduction and the next localization](notes/2026-09-10-090305-coinduction-and-the-next-canonical-localization.md)
- [The conormal module and remaining full dual](notes/2026-09-10-093246-the-epic-unit-conormal-and-the-full-dual-gap.md)
- [First Ext, the second-syzygy condition and both localization orders](notes/2026-09-10-124306-first-regular-ext-and-the-two-localization-defects.md)

Dependencies: `gorenstein-symmetry-proof:104,105`; the natural bidual and
finite top-Ext comparisons are proved in the cited notes.

<!-- former claim 110 -->

### 110. Loewy-four looped two-cycles admit weighted gradings or are symmetric

Status: proved/agent

Statement: Let k be any field, Q the quiver a:1->2,b:2->1,x:1->1,
and J its arrow ideal. For every J^4 contained in I contained in J^2,
A=kQ/I either is symmetric or admits a positive grading with A_0=k^2
and arrow weights (x,a,b) equal to (1,1,1), (2,1,1), or (2,3,3)
after changing arrow lifts. On the quiver a,c:1->2,b:2->1, every ideal
between J^4 and J^2 is path-length homogeneous.

Every algebra in either class satisfies left and right Generalized
Nakayama, hence the Nakayama implication. Finite self-injective dimension
on one side also implies Strong Nakayama for all finite modules on that
side, with no module-gradability assumption. General Gorenstein symmetry
is not asserted for the positively graded branch.

Evidence:
- [Exhaustive filtered-ideal proof, symmetric trace and homological consequences](notes/2026-09-10-145015-weighted-gradings-for-loewy-four-looped-two-cycles.md)

Dependencies: 67 for conditional all-module Strong Nakayama;
homological-implications:80 for unconditional Generalized Nakayama.

<!-- former claim 111 -->

### 111. Strong Nakayama reduces to bricks at injective dimension two

Status: proved/agent

Statement: Let A be an Artin algebra with id(_A A)<=2, and let
O consist of finite left M with Ext_A^i(M,A)=0 for every i>=0,
including Hom. Every nonzero M in O contains a nonzero O-submodule
B whose endomorphism ring is a division ring. Moreover O is exactly
the class of modules with finite filtrations by bricks in O.
Over an algebraically closed field these endomorphism rings are k.
If Ext_A^{>0}(X,A)=0, the largest submodule t_A(X) with zero
regular Hom belongs to O. Neither vanishing of O nor self-orthogonality
of its bricks is asserted.

For any finite-dimensional A and brick B in O, without an injective-
dimension assumption, put Y_n=Omega^n B and Q_n=Tr Y_n using its
minimal left projective resolution. Both are actual projective-free
indecomposables; pd_right Q_n=n+1, Omega Q_(n+1)=Q_n,
End_st-right(Q_n)=End_A(B)^op, tau_right Q_n=DY_n and
tau_left Y_n=DQ_n. For every i,j>=0 and p>=1, as vector spaces,
Ext_right^p(Q_i,tau_right Q_j)=D Ext_A^(i-j-p+1)(B,B) and
Ext_left^p(Y_i,tau_left Y_j)=D Ext_A^(j-i-p+1)(B,B), interpreting
negative exponents as zero. In particular id_left(tau_left Y_j)=j+1.
Every descending-index map among Q_n factors through projectives;
a composite containing at least Loewy_length(A) such factors is zero.

Under id(_A A)<=2, the actual injective-envelope sequences
0→tau_right Q_n→DP_n→tau_right Q_(n+1)→0 have middle terms
of right pd at most two. Either all tau_right Q_n have finite pd
or all have infinite pd; the alternatives are id_left B finite or
infinite. In the infinite branch every ordinary AR middle term ending
at Q_n has an infinite-pd summand. No homological-dimension bound or
nonzero descending AR path is asserted.

For n>=1 set Z_n=tau_n B=DQ_(n-1), where tau_n=D Tr Omega^(n-1)
and tau_m^-=Tr Omega^(m-1) D.
Then tau_m^-Z_n=Omega^(n-m)B for 1<=m<=n and is zero for m>n.
The actual RHom_A(DA,Z_n) is [P_n→...→P_0], with only cohomology
Omega^(n+1)B in degree zero and B in degree n; its truncation does
not split. For 1<=p<n, Ext_A^p(Z_n,Z_n)=Ext_A^p(B,B), while
Ext_A^n(Z_n,Z_n)=coker[Hom(P_(n-1),B)→Hom(P_n,B)] surjects onto
Hom(P_n,top B), and every self-Ext above n is zero. These identities
need only full regular orthogonality of B, without the brick assumption.

Evidence:
- [Evaluation kernels and the full brick filtration](notes/2026-09-10-173625-strong-nakayama-brick-reduction-at-injective-dimension-two.md)
- [The actual transpose chain and the first-self-extension test](notes/2026-09-10-174907-self-extensions-and-the-transpose-chain-of-an-orthogonal-brick.md)
- [Ordinary AR translates, Ext matrices and descending composites](notes/2026-09-10-183117-ordinary-ar-constraints-of-the-orthogonal-transpose-chain.md)
- [All higher translates, their exact cutoff and complete self-Ext profile](notes/2026-09-10-191201-the-exact-cutoff-and-self-ext-of-all-higher-translates.md)

Dependencies: homological-implications:121 for projective-factor nilpotence.

<!-- former claim 112 -->

### 112. Top Ext, grade-two projectivity and canonical defects

Status: proved/agent

Statement: Let A be finite-dimensional over any field,
n=id(_A A)=pd(DA_A)<infinity, T=DA, U=RHom_right-A(T,A),
V=H^nU and Q=H^n(U tensor_A^L T)=V tensor_A T.
For every finite left H, naturally with the actual outside actions,
Tor_n(T,H)=Hom_left(V,H), Ext_left^n(H,A)=D Hom_left(V,H), and
Hom_right(Ext_left^n(H,A),A)=Hom_left(Q,H).
For every finite left fully regular-orthogonal M, Hom and first Ext
from V or Q to M vanish. For n>=2 this holds for every left
semi-Gorenstein-projective target G, meaning Ext_left^{>0}(G,A)=0.

At n=2 put F(H)=Hom_left(Q,H). Each F(H) is torsionless and
semi-Gorenstein-projective, F²=0, and (Omega²H)**=Omega²H direct_sum F(H),
with ordinary evaluation the split inclusion. The actual evaluation
Q tensor_A F(Q)→Q is a split bimodule epimorphism. In the exact category
G₂={N:Hom_left(N,A)=Ext_left^1(N,A)=0}, V is projective;
Ext_left^1(V,N)=0 for all N in G₂, and D Ext_left^2(V,A)=End_left(V).
Writing U'=tau_<=1 U and U_1=H^1U,
Ext_left^2(V,V)=Hom_left(U_1,V) and
Ext_left^(i+3)(V,V)=H^i RHom_left(U',V) for i>=0.
In fact V=tau_2^- A, and Z=tau_2 V is rigid. Here tau_2=D Tr Omega
and tau_2^-=Tr Omega D. Each indecomposable summand V_i of V has a
two-fold almost-split extension with Z_i=tau_2 V_i, and
Ext_A^2(V_i,Z_i)=D End_A(V_i). No closure of add(V) under tau_2 is asserted.
Universal full self-orthogonality of V is false: over every field,
the six-dimensional algebra on a:1→2,b:2→3,c:1→3 with ba=0
(right-to-left multiplication) has gl.dim A=2, V=N² for
N=(k,0,k), c=id, and dim Ext_A²(V,V)=4, while R=Q=0.

For any Artin A with id(_A A)<=2 and finite left H, there is a finite
left N with Hom(N,A)=Ext^1(N,A)=0 and Ext^2(N,A)=Ext^2(H,A)
as right modules. If this common top Ext has nonzero right regular
dual, then N is nonzero and has infinite left pd.

At n=2 use the actual R,C,H of claim 109. Quotienting H by any full
regular-orthogonal submodule preserves Hom_left(Q,H)=D(C tensor_A Q).
The actual bimodule N_0=t_A(H)=t_A(DC) also has this same Hom from Q,
and Ext_left^2(N_0,A)=C tensor_A V. If D(C tensor_A Q) is nonzero,
neither N_0 nor H embeds in any semi-Gorenstein-projective module.
No nonzero Q-generated left module is semi-Gorenstein-projective.
No tensor preservation of that class or vanishing of the defect is asserted.

Evidence:
- [Perfect evaluation and the regular-orthogonal quotient](notes/2026-09-10-174907-canonical-target-orthogonality-and-the-brick-removal-obstruction.md)
- [Universal representability, split evaluation and rigidity](notes/2026-09-10-183117-canonical-top-ext-representability-and-grade-two-rigidity.md)
- [Finite realization of top regular Ext](notes/2026-09-10-183117-finite-realization-of-top-regular-ext.md)
- [The actual zero-Hom core and its presentation repairs](notes/2026-09-10-183117-canonical-zero-hom-core-and-the-pushout-obstruction.md)
- [Applicable higher AR duality and the rigid partner](notes/2026-09-10-184136-canonical-top-and-higher-auslander-reiten-duality.md)
- [An actual canonical rigid top with nonzero second self-Ext](notes/2026-09-10-184136-canonical-rigidity-does-not-imply-full-self-orthogonality.md)

Dependencies: 109 for the actual localization defect; 111 for t_A.

<!-- former claim 113 -->

### 113. Canonical evaluation and the finite obstruction to relative covers

Status: proved/agent

Statement: Let A be finite-dimensional over any field with id(_A A)=2,
and use the actual T,U,V,Q,R,C of claims 109 and 112.
For every finite left H in G₂={Hom(-,A)=Ext¹(-,A)=0}, evaluation gives
0→H^(-1)(R tensor_A^L H)→V tensor_A Hom_A(V,H)→H→H⁰(R tensor_A^L H)→0.
In particular H is V-generated exactly when this final term is zero.
At H=Q the sequence is the actual bimodule sequence
0→Q tensor_A C→V tensor_A Hom_A(V,Q)→Q→0.

Put E=End_A(V)^op and O_Q=ker[V tensor_E Hom_A(V,Q)→Q].
Then O_Q is a canonical bimodule quotient of Q tensor_A C and belongs
to G₂. For every epimorphic right add(V)-approximation P→Q with
kernel K, one has K in G₂ and an exact sequence of left modules
0→trace_V K→K→O_Q→0. Thus K is V-generated exactly when O_Q=0,
independently of the approximation, and O_Q=H⁰(R tensor_A^L K).
Writing I=trace_V K, one has Ext_A¹(I,A)=Ext_A²(O_Q,A) and
Ext_A¹(V,I)=Hom_A(V,O_Q). Both are nonzero when O_Q is nonzero;
in that case I is outside G₂. Vanishing of O_Q is not asserted.

Writing W=Hom_left(V,Q), lambda:A→E for the right action on V,
and J_E=ker[V tensor_A W→V tensor_E W], one has canonically
coker lambda=D Hom_left(H¹U,A) and an epimorphism
V tensor_A coker(lambda) tensor_A W→J_E. Thus J_E is Q-generated,
and V tensor_E W=Q direct_sum O_Q as actual bimodules.
For every finite semi-GP target G, Hom and Ext¹ from O_Q or
Q tensor_A C to G vanish, and Ext¹(J_E,G) is the kernel of
Ext²(O_Q,G)→Ext²(Q tensor_A C,G). If lambda is onto, J_E=0.

The actual V need not be tau-rigid or satisfy Ext¹(V,Fac V)=0:
an all-field nine-dimensional algebra of global dimension two has
N⊕S4 as canonical summands, N→S3 epic, tau S4=S3 and
Ext¹(S4,S3)=k. Its R=Q=0, so it is not a nonzero O_Q example.

Evidence:
- [Evaluated localization, endomorphism balancing and the trace defect](notes/2026-09-10-184136-canonical-evaluation-and-the-relative-cover-kernel.md)
- [The actual action cokernel, compatible splitting and target constraints](notes/2026-09-10-191201-canonical-action-cokernel-and-the-relative-quotient.md)
- [An actual canonical top that is not tau-rigid](notes/2026-09-10-191201-a-nine-dimensional-canonical-top-is-not-tau-rigid.md)

Dependencies: 109 and 112.

<!-- former claim 114 -->

### 114. Endomorphism Tor gives all successive relative-cover obstructions

Status: proved/agent

Statement: Let A be finite-dimensional over any field with id(_A A)=2.
Use the canonical V=Ext_right-A^2(DA,A), Q=V tensor_A DA,
E=End_left-A(V)^op and W=Hom_left-A(V,Q), with the right E action
on V and left E action on W induced by evaluation and precomposition.
Let L=cone[V tensor_E^L W->Q][-1] for derived evaluation. Then
RHom_left-A(L,A)=0, H^(-i)L=M_i for i>=0, and H^(>0)L=0, where
M_0=O_Q is claim 113's evaluation kernel and M_i=Tor_i^E(V,W)
for i>=1. Naturally Ext_A^1(M_i,A)=0 and
Ext_A^2(M_i,A)=Hom_A(M_(i+1),A) for every i>=0.
In particular O_Q=0 iff Hom_A(Tor_1^E(V,W),A)=0.

Put K_0=Q and recursively take epimorphic right add(V)-approximations
P_i->K_i with kernels K_(i+1) whenever K_i is V-generated. All such
kernels lie in G2={H:Hom_A(H,A)=Ext_A^1(H,A)=0}. The kernel K_1
is V-generated iff O_Q=0. For i>=1, assuming O_Q=0 and
Tor_j^E(V,W)=0 for 1<=j<i, one has
K_(i+1)/trace_V K_(i+1)=Tor_i^E(V,W).
Thus continuation with every kernel V-generated, vanishing of all
positive Tor_i^E(V,W), and invertibility of derived evaluation
V tensor_E^L W->Q are equivalent. No such vanishing or implication
from this continuation property to Q=0 is asserted.

For any right-projective resolution 0->P_2->P_1->P_0->DA->0,
the right E-modules form an exact sequence
0->E->P_2 tensor_A V->P_1 tensor_A V->P_0 tensor_A V->0;
all three tensor terms belong to add(V_E).

Evidence:
- [Derived evaluation and the successive Tor tests](notes/2026-09-12-210036-endomorphism-tor-and-all-relative-cover-obstructions.md)
- [The regular endomorphism coresolution](notes/2026-09-12-213722-canonical-endomorphism-coresolution-and-tilting-test.md)

Dependencies: 112 and 113.

