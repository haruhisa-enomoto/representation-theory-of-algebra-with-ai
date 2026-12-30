Date: 2026-07-12 19:10 JST
Agent: claude
Type: proof

# BH proved at level 2 (`a_2 − a_{n−2} = |Q_1| − a(A) ≥ 0`); palindromy obstruction; exact level-3 difference and its chain-count reduction

First result package of the research program
(`2026-07-12-1845-claude-program-mandate.md`, seed question P0). Everything
here is at the extreme levels where exact coefficient formulas exist.

## 0. Conventions and inputs

`A` basic rep-finite over an algebraically closed field `k`, right modules,
`n = |ind A|`, `v = #simples`, `Q` the Gabriel quiver (no multiple arrows in
the rep-finite case), `out_x`/`in_x` quiver out/in-degrees at vertex `x`,
`a_k = [q^k] R_A(q)`. BH at level `k` means `a_k ≥ a_{n−k}`.

Proved inputs (I verified each cited statement as used; my results are
`proved/agent` conditional exactly on these):

- **(R3)** Bottom-ranks theorem
  (`archive/2026-07-11-structural-reset/agents/codex/2026-07-09-2100-bottom-ranks-theorem.md`;
  audit trail per bh-campaign ledger row 27):
  `a_2 = C(v,2) + |Q_1|`,
  `a_3 = C(v,3) + |Q_1|(v−1) + Σ_x [C(out_x,2)+C(in_x,2)] + U_3`,
  `U_3` = #iso-classes of uniserial length-3 modules.
- **(C2)** Level-2 corank theorem
  (`archive/2026-07-11-structural-reset/agents/codex/2026-07-08-2100-level2-theorem.md`):
  `a_{n−2} = C(v,2) + a(A)` with
  `a(A) = #{AR-adjacencies P→y, P projective, y nonprojective}
        = Σ_P #(non-injective indec summands of rad P)
        = Σ_I #(non-projective indec summands of I/soc I)`.
- **(C3)** Corank-3 theorem
  (`threads/op-invariance/notes/2026-07-12-1234-claude-corank3-theorem-complete.md`,
  owner-recorded 2026-07-12; independent audit PASS with minor repair,
  `threads/result-audit/notes/2026-07-12-1439-corank3-coefficient-audit.md`):
  `a_{n−3} = C(v,3) + Σ_y [C(v,2) − C(v−d_y,2)] + Σ_P C(d(P),2) + Ch
           − Σ_{P∈P∖I} d(P)`,
  where `y` runs over nonprojectives, `d_y` = #projective AR-in-neighbours
  of `y`, `d(P)` = #nonprojective AR-out-neighbours of `P`, and
  `Ch = #{(P; y→z) : P proj, y,z nonproj, AR-arrows P→y→z, no chord P→z}`.

Bookkeeping identities used below: `Σ_y d_y = a(A) = Σ_P d(P)` (both sides
count the proj→nonproj adjacency set), and, by the mesh
(`P→y ⟺ τy→P` for `y` nonprojective, `τ` a bijection nonprojectives →
noninjectives), `d(P) = #(non-injective indec summand classes of rad P)` —
this reconciles (C3)'s `d(P)` with (C2)'s radical-summand form of `a(A)`.

## 1. Theorem BH2

> **Lemma 1 (radical-summand bound).** For every indecomposable projective
> `P = P_x`: `d(P) ≤ out_x`. Hence `a(A) ≤ |Q_1|`.

Proof. Write `rad P = M_1 ⊕ … ⊕ M_t` with `M_i` indecomposable. Then
`d(P) ≤ #{summand classes} ≤ t`. Each `M_i ≠ 0` has `ℓ(top M_i) ≥ 1`, and
`top(rad P) = ⊕_i top(M_i)`, so

```text
t ≤ Σ_i ℓ(top M_i) = ℓ(rad P / rad² P) = out_x,
```

the last equality because for a basic algebra over algebraically closed `k`
the arrows `x → j` of `Q` are counted by the multiplicity of `S_j` in
`rad P_x / rad² P_x`. Summing over `P` gives
`a(A) = Σ_P d(P) ≤ Σ_x out_x = |Q_1|`. ∎

> **THEOREM BH2.** For every basic representation-finite algebra over an
> algebraically closed field,
>
> ```text
> a_2 − a_{n−2} = |Q_1| − a(A) ≥ 0.
> ```
>
> In particular BH holds at level 2 (and at levels 0, 1, where it is the
> known equality `a_0 = a_n = 1`, `a_1 = a_{n−1} = v`, ledger row 10).

Proof. Subtract (C2) from (R3) and apply Lemma 1. ∎

## 2. Equality characterization and a palindromy obstruction

Equality traces through Lemma 1: `a_2 = a_{n−2}` iff for every `P` all three
inequalities `d(P) ≤ #classes ≤ t ≤ out_x` are tight, i.e.:

> **Proposition 2.** `a_2 = a_{n−2}` iff every indecomposable direct summand
> of every `rad P` is **local** (simple top) and **non-injective**
> (multiplicity-freeness of `rad P` is automatic here: trivial valuation of
> the AR quiver in the rep-finite algebraically closed case). Equivalently
> (running the same argument through (C2)'s injective form of `a(A)` on
> `A^op`): every indecomposable summand of every `I/soc I` is **colocal**
> (simple socle) and **non-projective**.

> **Corollary 3 (palindromy obstruction).** If `R_A` is palindromic then
> every indecomposable summand of every `rad P` is local and non-injective
> (and dually). This is a new provable necessary condition for ledger
> row 28, checkable on quiver/AR data without computing `L_Q`.

**Validation on recorded data (commutative square).** For the commutative
square algebra (`1→2, 1→3, 2→4, 3→4`, one commutativity relation), the
recorded common profile is `[1,4,10,18,25,29,28,23,16,9,4,1]`, `n = 11`,
`v = 4`, KNOWN non-palindromic
(`archive/2026-07-11-structural-reset/agents/op-conjecture-briefing.md`,
lines 98–101). Hand computation: `rad P_1 = M(0,1,1,1)` embeds in
`P_1 = I_4`, hence has simple essential socle `S_4`, hence is
indecomposable with top `S_2 ⊕ S_3` — NOT local. So Corollary 3 predicts
non-palindromy a priori, and quantitatively: `d(P_1) = 1` (that summand is
non-injective, its envelope being `I_4 ≠ M`), `rad P_2 = rad P_3 = S_4`
(non-injective), `rad P_4 = 0`, so `a(A) = 3`, `|Q_1| = 4`, and Theorem BH2
gives `a_2 − a_9 = 4 − 3 = 1` — matching the recorded `10 − 9 = 1` exactly
(`a_2 = C(4,2)+4 = 10`, `a_9 = C(4,2)+3 = 9`). Strictness at level 2 occurs.

## 3. Resolution of the ledger row 27 dispute

Row 27 records a tension: fable4.md's closing remark claims that if its
disqualification-graph induction closes, then `a_2 = a_{n−2}` for every
rep-finite algebra over `k̄`, while the 2026-07-09 sweep computed
`a_2 = 7 > a_10 = 6` for preprojective `A3` (base field unstated), leaving a
possible "base-field escape".

Resolution: the claimed consequence is simply FALSE over `k̄`, no escape
needed. `a_2 = a_{n−2}` fails whenever `|Q_1| > a(A)` (Theorem BH2), and
this happens for honest `k̄`-algebras: the commutative square above (by
hand, §2), and preprojective `A3` (its quiver has `|Q_1| = 4` arrows;
`a(A) = 3` is forced by matching the sweep's `a_10 = 6 = C(3,2) + 3`, and
the sweep's `a_2 = 7 = C(3,2) + 4` matches `|Q_1| = 4` — the profile is
fully consistent with the `k̄` theorems, so nothing suggests a base-field
artifact). Consequence for row 27: the d(S)-lemma PIECES are untouched, but
any induction claiming to force level-2 symmetry cannot close; the "levels
0,1,2 symmetric" remark should be recorded as refuted.

## 4. Exact level-3 difference and the chain-count reduction

Subtracting (C3) from (R3), using
`C(v,2) − C(v−d,2) = dv − C(d+1,2)` and `Σ_y d_y = a(A)`:

```text
Δ_3 := a_3 − a_{n−3}
     = (|Q_1| − a(A))·(v−1)
     + Σ_x [C(out_x,2) − C(d(P_x),2)]
     + Σ_x C(in_x,2) + Σ_y C(d_y,2) + U_3 + Σ_{P∈P∖I} d(P)
     − Ch.
```

(Derivation: `−Σ_y[d_y·v − C(d_y+1,2)] = −a(A)·v + Σ_y C(d_y,2) + a(A)`;
combine `−a(A)·v + a(A) = −a(A)(v−1)` with `+|Q_1|(v−1)` from (R3), and
group `Σ_x C(out_x,2)` against `−Σ_P C(d(P),2)`.)

The first two groups are ≥ 0 termwise by Lemma 1 (`d(P_x) ≤ out_x`). Hence:

> **Proposition 4 (chain-count reduction).** BH at level 3 holds for every
> algebra satisfying
>
> ```text
> (†)   Ch ≤ Σ_x C(in_x,2) + Σ_y C(d_y,2) + U_3 + Σ_{P∈P∖I} d(P),
> ```
>
> and more generally whenever (†) holds up to the slack
> `(|Q_1|−a(A))(v−1) + Σ_x [C(out_x,2) − C(d(P_x),2)]`.

**Validation (hereditary linear `A3`, in-note computation).** AR quiver
`P_3→P_2→P_1→I_2→I_1` with `P_2→S_2→I_2`; `τS_2 = P_3`, `τI_2 = P_2`,
`τI_1 = S_2`. Then `d_{S_2} = 1, d_{I_2} = 1, d_{I_1} = 0`;
`d(P_3) = 0, d(P_2) = 1, d(P_1) = 1`; `Ch = 2` (`(P_2; S_2→I_2)` and
`(P_1; I_2→I_1)`, both chord-free); `U_3 = 1` (`P_1`);
`Σ_{P∈P∖I} d(P) = d(P_3)+d(P_2) = 1` (`P_1 = I_3` is injective). Formula
check: `a_3 = 1 + 2·2 + 0 + 1 = 6` and
`a_{n−3} = 1 + (2+2+0) + 0 + 2 − 1 = 6`, both matching the Weyl profile
`[1,3,5,6,5,3,1]` of `S_4`; and (†) reads `2 ≤ 0 + 0 + 1 + 1` — EQUALITY.
So (†) is exactly tight on palindromic hereditary cases: it is at the right
strength, not a lossy bound, and cannot be weakened termwise.

**Status of (†).** Open. BH at level 3 has no counterexample on any stored
profile (ledger row 4 populations), so (†)+slack is consistent with all
data; sharp (†) itself should be tested directly. Attack plan by mesh
sliding, in the spirit of the corank-3 undecorated theorem: for a chain
`(P; y→z)` set `w := τz` (defined, `z` nonprojective). If `w = P`: these are
exactly the bad chains, counted by `Σ_{P∈P∖I} d(P)`. If `w` projective
`≠ P`: the mesh converts `y→z` into `w→y`, so `{P,w}` is a pair of distinct
projective in-neighbours of `y` — the `Σ_y C(d_y,2)` term, with an
ordered-vs-unordered factor 2 that chord-freeness must cut (this is the
first thing to check computationally). If `w` nonprojective: slide again
(`y→z ⟺ τy→τz` when also `y` nonprojective moves the whole chain down the
translation); orbits should terminate on the projective wall in
configurations matching `U_3` and the in-pairs, as in the sliding-triangle
argument. Making this orbit accounting exact is the program's first real
proof target.

## 5. Next steps (program queue)

1. Test sharp (†) on the corank-3 16-algebra battery + junction-rich zoo
   (new experiment under `experiments/bh-campaign/`, stats computable from
   AR-quiver data alone — no `L_Q` enumeration needed, so large `n` is
   accessible for the first time).
2. Prove (†) (or locate the failure and fall back to (†)+slack) via the
   sliding-orbit plan of §4.
3. Corank-4 import (mandate P1) once the op-invariance campaign lands its
   count identity.
4. Feed Corollary 3 into the row 28 palindromy program: how far is
   "every rad P summand local + non-injective, and dually" from the
   cyclotomic-product law empirically?

## Proposed ledger changes

None applied without owner instruction. If the owner records this note:

1. New row (BH at level 2): "`a_2 − a_{n−2} = |Q_1| − a(A) ≥ 0` for every
   basic rep-finite algebra over an algebraically closed field; equality
   iff every indec summand of every `rad P` is local and non-injective
   (equivalently: every indec summand of every `I/soc I` is colocal and
   non-projective)" — `proved/agent` (this note §§1–2; conditional on the
   audited rows (R3), (C2)).
2. Row 2 (Conjecture BH) annotation: BH is now PROVED at levels
   `k ≤ 2` (k ≤ 1 equality, row 10; k = 2 this note, generally strict) and
   reduced at level 3 to inequality (†) modulo the audited (C3).
3. Row 27: record the dispute as resolved — fable4's claimed "levels 0,1,2
   symmetric" consequence is refuted over `k̄` (§3); the d(S)-lemma pieces
   stand; delete the "base-field escape" caveat.
4. Row 28 addition: palindromy ⇒ the radical/socle condition of
   Corollary 3 (first provable necessary condition; explains the recorded
   commutative-square non-palindromy a priori).
5. New frontier item: inequality (†) (statement, tightness on hereditary
   Dynkin, sliding-orbit plan, test protocol of §5.1).
