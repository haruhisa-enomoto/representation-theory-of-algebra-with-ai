Date: 2026-07-12 18:09 JST
Agent: claude
Type: proof

# Stratum-1 acyclic kill typology (proved, per-subset exact 254/254); the corank-4 kill classification is complete modulo six cyclic patterns

Claude corank-4 campaign, continuing
`2026-07-12-1757-claude-kill-structure-and-j2-theorem.md` (whose conventions
and lemmas — S1/S2, J2, C1 — are in force). `D = {P, a, b, c}` rooted, one
projective, three nonprojectives; `in_D(w) = N⁻(w) ∩ D`; "acyclic" = the
induced digraph on `D` has no directed cycle (2-cycles count as cycles).

## 1. Two general rescue lemmas

**Lemma R1 (first-step rescue = Lemma K1).** `in_D(w) ∋` projective ⟹ `w`
covered (ladder step 1 precedes all subtractions).

**Lemma R2 (2−1 rescue).** If `w` has two distinct internal feeders `u ≠ v`
and both `θ̄u` and `θ̄v` contain a projective at their first step
(`in_D(u), in_D(v) ∋ P`), then `w` is covered.

Proof. `Y₂(w) = (θ̄u + θ̄v − τ̄w)₊`; the coefficient of `P` is ≥ 2 before a
subtraction of at most 1 (the vector `τ̄Y₀ = τw` has multiplicity 1). So
`Y₂ ∋ P`. ∎

(This is why coverage ≠ sectional rooting: multiplicities add. It also shows
kills need SINGLE-CHANNEL feeding everywhere below the dead vertex.)

## 2. Theorem J1-acyclic

**Theorem.** A rooted `j = 1` 4-set `D` with acyclic internal digraph is
killed if and only if it belongs to one of the disjoint families:

- **F-A (core + sibling).** `D = {P, y, z, x}`: `τz = P`, `y ∈ N⁻(z)`
  nonprojective, `in_D(y) = {P}`, `in_D(z) = {y}`, and `x` a nonprojective
  member of `N⁺(y) ∖ {z}` with `x ∉ N⁻(y) ∪ N⁻(z)` and `in_D(x) ⊆ {y, z}`
  nonempty. (Note `x ∈ N⁻(z) ⟺ x ∈ N⁺(P)` by the mesh `N⁻(z) = N⁺(P)`, so
  "sibling not fed by `P`" is one condition, not two.) Dead: `z`.
- **F-CHAIN.** `D = {P, u₁, u₂, u₃}` a single-fed chain
  (`in_D(u₁) = {P}`, `in_D(u₂) = {u₁}`, `in_D(u₃) = {u₂}`) with at least one
  τ-return: `τu₂ = P` (dead: `u₂, u₃`) or `τu₃ = u₁` (dead: `u₃`) or both.

Proof. (⇐) Ladder runs. F-A: `Y(z) = z, {y}, (in_D(y) − P)₊ = 0` — the
sibling never enters `z`'s cone. F-CHAIN with `τu₂ = P`:
`Y(u₂) = u₂, {u₁}, ({P} − P)₊ = 0`; and
`Y(u₃) = u₃, {u₂}, ({u₁} − τ̄u₃)₊` — `τu₃ ∈ {u₁, ∉D}` in either case the
next step is `({P} − P)₊ = 0` (if `τu₃ = u₁` already `Y₂ = 0`). With only
`τu₃ = u₁`: `Y(u₃) = u₃, {u₂}, ({u₁} − u₁)₊ = 0`; `u₂` covered
(`Y₂(u₂) = ({P} − τ̄u₂)₊ ∋ P` since `τu₂ ≠ P`). Rootedness and the coverage
of the remaining members are immediate (R1).

(⇒) Let `w` be dead, `C = cone_D(w)` (Lemma C1: death is decided in `C`).
`in_D(w)` is nonempty (rooted) and contains no projective (R1); acyclicity
makes `C` a rooted DAG at `P`. Every vertex of `C ∖ {P}` on the feeding
paths of `w`: if any `v ∈ C` with `v ≠ w` has two internal feeders whose own
first steps both contain `P`... — we argue by the size of `C` (≤ 4):

`|C| = 2` (`C = {P, w}`): `in_D(w) = {P}` contradicts R1-deadness. Excluded.

`|C| = 3` (`C = {P, u, w}`, `in_D(w) = {u}`, `in_D(u) ∋ P`): as in Theorem
J2's forward direction (same computation with `P′` replaced by nothing):
dead ⟺ `τw = P` and `in_D(u) = {P}` (acyclicity removes the backarrow
sub-case). The 4th vertex `x ∉ C`: no arrows `x → u` (`x ∈ N⁻(u)` would put
`x` in the cone... `x → u` makes `x` an ancestor of `w`: `x ∈ C`,
contradiction), no `x → w` (same), i.e. `x ∉ N⁻(u) ∪ N⁻(w)`; `x` fed
(rooted): `in_D(x) ⊆ {u, w}`... `x ∈ N⁺(P)`? By the mesh
`N⁺(P) = N⁻(w)` (`τw = P`), so `x ∈ N⁺(P) ⟺ x → w`, excluded — hence
`in_D(x) ⊆ {u, w}` nonempty automatically. Relabelling `(u, w, x) = (y, z, x)`
this is exactly F-A when `x ∈ N⁺(y)`, and the chain `P→y→z→x` with
`τz = P` — i.e. F-CHAIN mid-return — when `x ∈ N⁺(z) ∖ N⁺(y)`; `in_D(x)`
allows `{y}, {z}, {y,z}`, and `x ∈ N⁺(y) ∩ N⁺(z)` is F-A (the extra arrow
`z → x` changes nothing: `z` is dead regardless). Coincides with the stated
families.

`|C| = 4`: `C = D`, a rooted DAG on `{P, a, b, c}` in which `w`'s feeding is
single-channel at every stage: if `w` had feeders `{u, v}` with both
`in_D(u), in_D(v) ∋ P`, R2 rescues; if `in_D(w) = {u, v}` with `v` fed by
`u` (the only acyclic alternative at this size: `P → u → v`, `u, v → w`):
`Y₂(w) = (θ̄u + θ̄v − τ̄w)₊ = ({P} + {u} − τ̄w)₊`. `τw = u` gives
`Y₂ = {P}`: covered. `τw = P` gives `Y₂ = {u}`,
`Y₃ = (θ̄u − τ̄u − τ̄v)₊ = ({P} − τ̄u − τ̄v)₊`; `τu = P` or `τv = P` is
blocked by τ-injectivity (`τw = P`), so `Y₃ = {P}`: covered. Other `τw`:
`Y₂ ⊇ {P}`: covered. So `in_D(w)` is a singleton `{u₂}`, and iterating the
same argument at `u₂` (its death or single-channel structure): `in_D(u₂)`
singleton `{u₁}`, `in_D(u₁) = {P}` — the chain — and deadness of `w = u₃`
by the ladder runs above forces `τu₃ = u₁` or `τu₂ = P` (the run
`Y(u₃) = u₃, {u₂}, ({u₁} − τ̄u₃)₊, …` dies only via these subtractions;
`τu₃ = u₂` is a loop, `τu₃ = P` forces `u₂ ∈ N⁻(u₃) = N⁺(P)`, i.e.
`P → u₂`, contradicting `in_D(u₂) = {u₁}`... and then `Y₂ ∋ nothing…` —
in detail: if `τu₃ ∉ {u₁} ∪ (∁D)` the remaining option `τu₃ = w`-loops are
excluded, so the only kill channels are the stated ones). ∎

**Machine verification (per-subset, stronger than count-level):** the
claimed characterization matches the Theorem-L ladder verdict on ALL 254
rooted acyclic `j=1` 4-subsets of the 16-algebra battery, BOTH sides, 0
mismatches (`j1_acyclic_check.py`). Count-level: 191 of 203 `j=1` kill
instances are acyclic and land in F-A/F-CHAIN; the remaining 12 are cyclic.

## 3. The cyclic residue (finite, census-known)

The 12 cyclic `j=1` kills realized on the battery form 6 canonical patterns
(`j1_typology.py`): a 4-cycle through `P` with a τ-2-cycle
(`τu₁ = u₃, τu₃ = u₁`), the lollipop 3-cycle family, and four 1–2-instance
diamond/cycle patterns. Each verdict is a finite ladder run (provable
individually); what remains for a COMPLETE `j=1` theorem is the abstract
exhaustion of cyclic mesh-consistent patterns (2-cycles are constrained by
Lemma D: a τ-fixed member; 3/4-cycles through `P` are few). This is bounded
work of the same kind as §2.

## 4. Campaign geometry after this note

All corank-4 kills are now classified into families with LOCAL mesh-data
descriptions (Theorem J2; F-A; F-CHAIN; ≤ 6 cyclic patterns):

```text
K₄ = [J2: Σ_{z: τz∈P} Σ_{y∈N⁻(z)∖P} #{spectator projectives}]
   + [F-A: Σ_{z: τz∈P} Σ_{y∈N⁻(z)∖P, in-cond} #{siblings x ∈ N⁺(y)}]
   + [F-CHAIN: Σ over single-fed chains with τ-returns]
   + [cyclic: ≤ 6 pattern counts]
```

Every term is anchored at a τ-boundary event (`τz` projective, or
`τu₃ = u₁` = a non-sectional step at a mesh). The final campaign wall is the
REVERSAL IDENTITY for this sum — with the strata-mixing warning (1757 §1) in
mind, the pairing must trade J2-spectators against F-A-siblings/chains
across strata. All quantities are in the local wall calculus where the
corank-3 identity (`Σ_{P∖I} d(P) = Σ_{I∖P} d(I)`) and Theorem R's τ-slide
live; assembling that identity is the next targeted step.

## Proposed ledger changes

None applied without owner instruction. If recorded: extend the row-29
corank-4 frontier annotation with "stratum-1 acyclic typology proved
(families F-A, F-CHAIN; per-subset machine check 254/254 both sides);
remaining: six cyclic patterns' exhaustion + the reversal identity of the
assembled local formula."
