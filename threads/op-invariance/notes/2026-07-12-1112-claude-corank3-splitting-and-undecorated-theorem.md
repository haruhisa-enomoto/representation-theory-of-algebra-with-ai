Date: 2026-07-12 11:12 JST
Agent: claude
Type: proof

# Corank 3: the residual identity splits, the undecorated half is a translation-quiver theorem, and the defect condition localizes to tau-boundary chains

Owner-directed route (conversation, 2026-07-12): attack the level-specific
coefficient identities — corank 3, rank 4, and a per-level induction; no
counterexample hunting. This note reports the corank-3 outcome of the first
sustained session. Scope throughout: `A` basic representation-finite over an
algebraically closed field, right modules, ledger conventions; `Γ` its AR
quiver (no loops, no multiple arrows, trivial valuation — Bautista/ARS as
cited in `threads/result-audit/notes/2026-07-11-1403-q2-low-coefficient-audit.md`),
`τ` the translation, `P`/`I` the projective/injective vertex sets,
`N⁻/N⁺` in/out-neighbours in `Γ`.

Summary of what is NEW here relative to the archived level-3 memos
(`2026-07-09-0900-level3-structure.md`, `2026-07-09-1500-level3-ledger.md`,
`2026-07-09-1800-level3-final-attack.md`, all under
`archive/2026-07-11-structural-reset/agents/codex/`):

1. The five-term residual identity SPLITS into two independently valid
   identities (undecorated + bad-chain), machine-verified on 16 algebras.
2. The undecorated identity is PROVED — it is a theorem about finite
   translation quivers, established by a new sliding-triangle (spiral orbit)
   argument.
3. The defect/decoration problem ("mesh-duality of the defect condition",
   the blocker in the archived memos) LOCALIZES: a chain can fail to give a
   closed triple only when `τz ∈ {P, z}`; the τ-fixed case never fails
   (proved); so all decoration content sits on chains with `τz = P`.
4. The clean bad-chain identity is PROVED by a 2-cycle ladder argument.
5. What remains for unconditional corank 3 is exactly three residual
   statements (N1), (N2), (M') below, each verified on all 16 test algebras.

All computations cited here are scratch-layer diagnostics
(`.research-scratch/op-invariance/fable-20260712-opweak/`:
`ar_mesh_extract.py`, `corank3_classify.py`, `corank3_extended.py`,
`undecorated_identity.py`, plus `mesh_data.json`); the load-bearing claims
are the proofs, and the 16-algebra checks are stated with exact scope. Test
set: A3 fork/line/rad², D4 subspace, dual x³-lollipop, crossing, k[x]/x⁴,
k[x]/x⁵, 2-cycle Nakayama rad³, loop-two-exits, commutative square, A4 line,
A4 mixed, A5 zigzag, and the poset incidence algebras of the two 5-element
posets from `data/op-invariance/poset_incidence_op_hunt_v1.json` (18 and 19
indecomposables). "Verified on 16 algebras" always means exactly this list.

## 1. The characterization, re-derived and simplified

Let `D ⊆ ind A`, `C = ind∖D`, `|D| = 3`. Write `t_C(M)` for the trace of
`add C` in `M`.

**Generation criterion.** `C` is quotient-closed iff no `w ∈ D` satisfies
`t_C(w) = w`; projective `w` never does; for nonprojective `w`, using the
sink map `E(w) → w` and additivity of traces,

```text
t_C(w) = w  ⟺  t_C(E(w)) + τw = E(w).                         (1.1)
```

**Lemma A1 (coordinate reduction).** Splitting `E(w) = U ⊕ V` with
`U` = surviving summands, `V` = deleted summands, the modular law gives

```text
(1.1) ⟺ π_V(τw) + Σ_{M | V} t_C(M) = V.                        (1.2)
```

**Lemma A2 (projective kill).** If a deleted in-neighbour of `w` is
projective `P`, then (1.2) fails: an epimorphism onto a projective splits,
so `π_P(τw) ⊆ rad P`, and `t_C(P) ⊆ rad P`. Hence `w` is safe whenever a
deleted in-neighbour is projective.

**Lemma A3.** If no in-neighbour of `w` is deleted, `w` is generated.

**Lemma A4 (cover lift).** If `P → y` is an arrow with `P` projective, then
`P | P(y)`: the irreducible map lifts through the projective cover
(projectivity of `P`), the cover epi is not split, so the lift is a split
mono. (This recovers strict cover-anchoring of the archived memos, whose
"cover-summand" is thereby identified with projective-cover summand.)

**Characterization (types).** The closed complement-triples are exactly:
(a) three projectives, `C(v,3)` of them;
(b) `{P,P',y}` with an arrow `P→y` or `P'→y`,
    `Σ_y [C(v,2) − C(v−d_y,2)]` of them (`d_y` = # projective in-neighbours);
(c) `{P,y,z}` with `y,z` nonprojective and either
    (V) arrows `P→y` and `P→z` — always closed;
    (X) arrows `P→y`, `y→z`, no chord `P→z`, and the DEFECT condition
        `π_y(τz) + t_C(y) ≠ y`                                  (1.3)
        (`π_y(τz)` = the `y`-component image of the AR inclusion
        `τz ↪ E(z)`; well-defined mod `t_C(y)`);
    (M) no `P`-arrows, `y ⇄ z`, and both mutual defect conditions.

This is my independent re-derivation of the archived characterization,
with two repairs: the τ-fixed stratum (TF) of the archived version is NOT a
separate type — τ-fixed `z` occurs inside type (X) (e.g. the unique closed
type-(c) triple of `k[x]/x⁴`) — and type (M) is stated with its two exact
conditions. Exactness verified on all 16 algebras: every closed triple
falls in exactly one type, no unclassified triples
(`corank3_classify.py`, `corank3_rows*.json`).

## 2. The splitting

Set (Q-side; duals with arrows reversed and `P ↔ I`):

```text
V_Q = Σ_{P∈P} C(out_{P^c}(P), 2)          (V-pattern count)
Λ_Q = Σ_{y∉P} C(in_P(y), 2)               (binomial correction from (b))
Ch_Q = #{(P;y→z): P proj, y,z nonproj, P→y, no chord P→z}
B_Q  = #{bad chains: chains where (1.3) FAILS}                  (2.1)
M'_Q = # closed mutual triples
```

Corank-3 equality is equivalent to the archived five-term identity, which
by `Ch − B = X` is

```text
[V_Q + Ch_Q − Λ_Q] − B_Q + M'_Q = [V_S + Ch_S − Λ_S] − B_S + M'_S. (2.2)
```

NEW empirical fact (16/16 algebras): the identity SPLITS —

```text
(I)  V_Q + Ch_Q − Λ_Q = V_S + Ch_S − Λ_S      (undecorated),
(II) B_Q = B_S,        (III) M'_Q = M'_S = 0.
```

The archived memos verified only the total. (I) moreover holds on synthetic
ZΔ-windows that are not AR quivers of algebras (`undecorated_identity.py`),
which suggested — correctly — that it is a translation-quiver theorem.

## 3. THEOREM (undecorated corank-3 identity). Identity (I) holds for every
finite translation quiver with no loops and no multiple arrows.

Proof. Write `d(v) := out_{P^c}(v) = in_{I^c}(v)` — the two are equal for
every vertex `v` by meshing each arrow at its non-`v` endpoint
(`v→y ⟺ τy→v`). Throughout, "(T)" denotes the master telescoping: `τ`
identifies the in-neighbourhood of a nonprojective `y` with the
out-neighbourhood of `τy` as SETS, so for every statistic `f` and marker
class `M`: `Σ_{y∉P} f(in_M(y)) = Σ_{u∉I} f(out_M(u))`.

Step 1 (chord split). `Ch_Q = R_Q − T_Q` with
`R_Q = Σ_{y∉P} in_P(y)·d(y)` and
`T_Q = Σ_{P∈P} e(out-neighbourhood of P inside P^c)`, where `e(S)` is the
number of arrows inside `S`. Dually for `S`.

Step 2 (mesh transport). Pair-meshing (`y→z ⟺ τy→τz` for `y,z ∉ P`,
by two single meshes) preserves arrow counts of subsets of `P^c`, so
`T_Q = Σ_{P∈P} e(W(P))`, `W(P) :=` noninjective in-neighbours of `P`; note
`|W(P)| = d(P)`. By definition `T_S = Σ_{I∈I} e(U(I))`,
`U(I) :=` noninjective in-neighbours of `I`, `|U(I)| = d(I)`.
By (T), `Λ_Q = Σ_{u∉I} C(out_P(u),2)` and
`R_Q = Σ_{u∉I} out_P(u)·(d(u) + out_P(u) − out_I(u))` (transport the
in-statistics `in_P·in_{I^c}` to out-statistics; note
`in_{I^c} ↦ out_{I^c} = d + out_P − out_I`).

Step 3 (h-collapse). A direct computation with `C(k,2)` gives, per vertex
`u ∉ I`:

```text
[R_Q − Λ_Q] − [R_S − Λ_S] pointwise = C(out_{I^c}(u)+1, 2) − C(d(u)+1, 2),
```

and by (T) again `Σ_{u∉I} C(out_{I^c}(u)+1,2) = Σ_{y∉P} C(d(y)+1,2)`, so

```text
(R−Λ)-difference = Σ_v C(d(v)+1,2)·([v∈I] − [v∈P]).            (3.1)
```

Step 4 (assembly). With `V_Q = Σ_{P∈P} C(d(P),2)`, `V_S = Σ_{I∈I} C(d(I),2)`
and `C(m,2) − C(m+1,2) = −m`:

```text
LHS − RHS of (I) = −[Σ_{P∈P} (d(P) + e(W(P))) − Σ_{I∈I} (d(I) + e(U(I)))].
```

Step 5 (linear wall). `Σ_{P∈P} d(P) = Σ_{I∈I} d(I)`: both equal
`#(injective → nonprojective)` arrows by the σ-cancellation argument of the
level-2 theorem (σ: `(u→y) ↦ (τy→u)` bijects arrows-with-nonprojective-head
onto arrows-with-noninjective-tail; splitting off the common classes twice
gives `#(noninj→proj) = #(inj→nonproj) = #(noninj→inj)`).

Step 6 (triangle wall — the sliding-triangle argument).
`Σ_{P∈P} e(W(P)) = Σ_{I∈I} e(U(I))`. Both sides count transitive triangles
`(a→b, b→c, a→c)` with legs `a,b` noninjective and sink `c` in `P` (left)
or in `I` (right). Define, for a triangle with nonprojective sink,

```text
ρ(a, b, c) := (τc, a, b),
```

a new transitive triangle by two meshes at `c`. ρ is invertible where
defined (inverse: two meshes at the noninjective source). Iterating ρ
slides the triangle along a spiral: orbits are encoded by vertex sequences
`(s_i)` with `s_{i+3} = τ(s_i)`, `T_i = (s_{i+2}, s_{i+1}, s_i)`. A maximal
non-cyclic orbit `T_0..T_M` has `s_M ∈ P` (forward wall), `s_2 ∈ I`
(backward wall), and — because any earlier/later membership would have
stopped the orbit sooner —

```text
s_i ∈ P ⟹ i ∈ {M, M+1, M+2},        s_j ∈ I ⟹ j ∈ {0, 1, 2}.
```

Hence for `M ≥ 2` the orbit contains exactly one sink-`P` triangle with
noninjective legs (at `i = M`; legs `s_{M+1}, s_{M+2}` cannot be injective)
and exactly one sink-`I` triangle with noninjective legs (at `j = 2`; its
legs `s_3, s_4` cannot be injective), while for `M ∈ {0,1}` it contains
none of either (the guaranteed `s_2 ∈ I` spoils the leg condition), and
cyclic orbits contain none. Summing over orbits proves Step 6, hence the
theorem. ∎

Every step was machine-verified separately on the 16 AR quivers and on 9
synthetic ZΔ-windows (types A3, A4, D4, D5, E6-shaped, 5-star; 2–5 shifts).

## 4. The badness law: decoration content localizes to `τz ∈ {P, z}`

**Lemma B1.** In a chain `(P; y→z)` with `τz` surviving (`τz ∉ {P,y,z}`),
the defect condition (1.3) HOLDS automatically (the chain is good): the
image `π_y(τz)` is the image of a map from a surviving module, hence lies
in `t_C(y)`, and `t_C(y) ≠ y` because `P` is a deleted projective
in-neighbour of `y` (Lemma A2 at the pair `{P,y}`). Note `τz = y` is
impossible (it forces a loop through the mesh).

**Lemma B2 (τ-fixed chains are good).** If `τz = z`, badness would give
`im(z → y) + t_C(y) = y` with `z ∈ ind∖{P,y}`, hence
`t_{ind∖{P,y}}(y) = y`, i.e. `y ∈ Fac(ind∖{P,y})` — contradicting the
LEVEL-2 theorem, which says `ind∖{P,y}` is quotient-closed whenever `P→y`
is an arrow. ∎

So `B_Q` is carried entirely by chains with `τz = P` (which forces, by the
mesh, `P→y` for every `y | E(z)` and forbids the chord automatically).

**Verified on 16/16 algebras** (`corank3` badness-law check, zero
violations): every chord-free chain with `τz = P` and no backarrow `z→y`
is bad; chains with `τz = P` and a backarrow never occur; τ-fixed chains
are always good (as proved). Hence empirically

```text
B_Q = Σ_{P ∈ P∖I} [ d(P) − #{y ∈ N⁺(P)∖P : arrow τ⁻¹P → y} ].   (4.1)
```

## 5. THEOREM (clean bad-chain identity). The right side of (4.1) equals
its dual for every finite translation quiver in which no 2-cycle joins two
projectives or two injectives.

Proof. Linear part: `Σ_{P∈P∖I} d(P) = Σ_{I∈I∖P} d(I)` follows from Step 5
of §3 by subtracting the common projective-injective contribution.
Correction part: the subtracted terms count ordered 2-cycles `(a,b)` with
`a ∈ P ∩ I^c`, `b ∈ I^c` (after pair-meshing) versus `a ∈ I ∩ P^c`,
`b ∈ P^c`. Pair-meshing organizes 2-cycles into LADDERS
`(τ^k y ⇄ τ^k z)_k`; a maximal non-periodic ladder has a unique bottom rung
(first rung containing a projective; no rung above contains one) and a
unique top rung (dually), rungs strictly between contain neither, the
bottom rung contains no injective when the ladder has length ≥ 1, and
single-rung ladders contribute zero to both sides. With the no-`PP`/no-`II`
hypothesis each qualifying bottom rung has exactly one projective member
and each qualifying top rung exactly one injective member, giving a
per-ladder matching. ∎

In AR quivers the no-`PP`/no-`II` hypothesis is a two-line length argument:
an irreducible map between projectives is a proper mono into the radical
(an epi onto a projective splits; a non-surjective image lands in the
unique maximal submodule), so a 2-cycle would give `len a < len b < len a`.

**Lemma C (2-cycles at projectives have τ-fixed partners).** If `P ⇄ w`
with `P` projective, then `w = τw`; moreover `P ↠ w` (the irreducible map
`P → w` cannot be mono since `w ↪ rad P`) and `w ↪ rad P`. Proof: `w → P`
and (by meshing `P → w` at `w`) `τw → P` are arrows, so `w` and `τw` are
summands of `rad P`; if `w ≠ τw` then
`len rad P ≥ len w + len τw = len E(w) ≥ len P` (as `P | E(w)`),
contradicting `len rad P < len P`. ∎

## 6. Status of corank 3 and the residual statements

Assembling §3–§5 (and the type-(b) binomial bookkeeping, which reduces to
the level-2 identity as in the archived ledger memo): the corank-3
coefficient identity holds for a representation-finite algebra over an
algebraically closed field PROVIDED the following three residual
statements hold; each is verified on all 16 test algebras, and each is a
statement about narrow AR-quiver strata:

- **(N1) Automatic badness.** Every chord-free chain `(P; y→z)` with
  `τz = P` and no backarrow `z→y` is bad. Partial proof recorded here:
  if such a chain were good, with `W := y/(im ℓ_y + t_C(y)) ≠ 0`, the
  composite `E(z) → y → W` kills `im ℓ` and the surviving summands, hence
  factors through an epi `z ↠ W`; lifting cover components of `W` through
  the AR epi `E(z) ↠ z` (projectivity of `P`) shows
  `t_C(y) + tr_P(y) = y`. The remaining gap: conclude a contradiction by
  expanding `rad(P,y)` modulo maps that die in `W` — with no arrow
  `z → y`, all channels either factor through `C` (die), through `ℓ_y`
  (dies), or spiral through `rad(P,z)rad(z,P)`-loops, which a
  Harada–Sai/nilpotency bound should kill. Not yet closed.
- **(N2) No 2-cycles at noninjective projectives.** By Lemma C such a
  2-cycle has a τ-fixed partner `w` with `P ↠ w ↪ rad P`; realized
  examples (`k[x]/xⁿ`) all have `P` injective. If (N2) holds, the
  backarrow subcase of `τz = P` chains is empty (its ladder would bottom
  out at a 2-cycle at the noninjective projective `P`), making (4.1)
  unconditional.
- **(M′) No closed mutual triples.** Proved above for rank-1 tubes with
  projective top (`k[x]/xⁿ`-type): a longer surviving tube module
  generates `z` unless excluded configurations force `P`-arrows. Open in
  general; empirically zero everywhere.

Unconditionally, the corank-3 defect `b₃(Q) − b₃(S)` equals the sum of the
residual-class differences, all supported on 2-cycle/τ-boundary strata.

## 7. Proposed ledger changes

None without owner instruction. If the owner records this round:

1. Update row 29 (corank-3): "characterization proved (independently
   re-derived, TF stratum absorbed into chains; this note §1); residual
   identity SPLIT: undecorated half `proved/agent` as a general
   translation-quiver theorem (sliding-triangle argument, §3); bad-chain
   half localized to `τz ∈ {P,z}` (Lemma B1) with the τ-fixed case
   `proved/agent` (Lemma B2) and the clean combinatorial identity
   `proved/agent` (§5); remaining gap = residual statements (N1), (N2),
   (M′), each `verified-computationally` on the 16-algebra scope of this
   note."
2. Record Lemma C and the no-`PP`/no-`II` lemma as `proved/agent`
   AR-quiver facts.
3. Frontier: replace "corank-3 wall-accounting" by the three residuals;
   note that rank 4 was not attacked this session.
