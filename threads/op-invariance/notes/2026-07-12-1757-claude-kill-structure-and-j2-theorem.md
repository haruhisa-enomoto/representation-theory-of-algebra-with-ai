Date: 2026-07-12 17:57 JST
Agent: claude
Type: proof

# Kill structure at corank 4: the stratum theorem, the complete j = 2 typology with closed formula, and two falsifications

Claude corank-4 campaign (`2026-07-12-1717-claude-corank4-campaign-mandate.md`),
progress after Theorem R (`2026-07-12-1737-claude-theorem-r-rooted-wall-identity.md`).
The remaining campaign wall is the kill identity `K₄(Γ) = K₄(Γ*)`.

Status input: Theorem L is now INDEPENDENTLY REPROVED by codex
(`2026-07-12-1718-codex-factor-hom-correction-and-ladder-law-audit.md`, which
also corrects their 1654 Q3 verdict and notes the artin-algebra field
generality). Everything below builds on Theorem L as cross-verified.

Conventions: ledger header; `D` deleted `k`-set, `P_D = D ∩ proj`,
`j = |P_D|` (the stratum), "dead" = the member's factor-ladder never reaches
a member of `P_D` (Theorem L), "killed" = rooted with a dead member.
`in_D(w) = N⁻(w) ∩ D`. Trivial valuation (algebraically closed `k`) assumed
for the mesh multiplicities; the battery data is GF(2)-QPA.

## 1. Stratum theorem (k = 4)

**Lemma S1.** At `k = 4`: no killed set has `j ≥ 3`, i.e. kills occur only in
strata `j ∈ {1, 2}`.

Proof. `j = 4` has no nonprojective member. At `j = 3` the unique
nonprojective `w` has `in_D(w) ⊆ P_D`; rooted forces `in_D(w) ≠ ∅`, so the
first ladder item `θ̄₁w = in_D(w)` already contains a deleted projective —
coverage at step 1, before any `τ̄`-subtraction (subtractions start at step
2). ∎

**Lemma S2 (strata formulas, top half).** The covered counts in strata 4 and
3 are `C(v,4)` and `Σ_{w ∉ P} [C(v,3) − C(v−d_w,3)]` (`v = #proj`,
`d_w = #(projective in-neighbours of w)`).

Proof. Stratum 4: any 4 projectives (rooted, covered trivially). Stratum 3:
choose nonprojective `w` and 3 projectives; rooted ⟺ covered (Lemma S1's
computation) ⟺ some chosen projective feeds `w`; count by complement. ∎

Verified exactly on all 16 battery algebras (scratch `stratum_tables.py`).

**Warning (strata mix).** The kill identity does NOT hold stratum-by-stratum:
D4_star has Q-side kills `(j=2, j=1) = (9, 9)` but S-side `(3, 15)`; loop_two_exits
Q `(6, 9)` vs S `(0, 15)`. Totals agree (18, 15). Any proof of
`K₄ = K₄*` must pair across strata — per-stratum bijections cannot exist.
(Scratch `pairing_discovery2.py`; also joint `(|D∩P|, |D∩I|)`-refined
symmetry fails, and per-pattern embedding counts are not symmetric —
`pairing_discovery.py` — so the identity is genuinely aggregate, consistent
with the thread's standing "no pointwise refinement" verdict.)

## 2. The complete stratum-2 typology and formula (proved)

**Theorem J2.** A rooted 4-set `D` with `j = 2`, `D = {P, P′, y, z}`
(`y, z` nonprojective), is killed if and only if (up to swapping the two
nonprojective labels):

```text
τz ∈ {P, P′}   (say τz = P),   y ∈ N⁻(z),   in_D(z) = {y},
in_D(y) ⊆ {P, z},   in_D(y) ∋ P,
```

i.e. `D` = the corank-3 bad chain `(P; y → z)` with `τz = P` (backarrow
`z → y` allowed) plus a SPECTATOR projective `P′` with no arrow into `y` or
`z`. The dead member is `z` alone.

Proof. (⇐) Ladder of `z`: `Y₁ = in_D(z) = {y}`;
`Y₂ = (θ̄y − τ̄z)₊ = (in_D(y) − P)₊` which is `0` (no backarrow,
`in_D(y) = {P}`) or `{z}` (backarrow, `in_D(y) = {P, z}`). In the backarrow
case `y ⇄ z` is a 2-cycle and `τz = P ≠ z` forces `τy = y` by Lemma D
(row 33), so `Y₃ = (θ̄z − τ̄y)₊ = ({y} − {y})₊ = 0`. Either way the ladder
dies without reaching `{P, P′}`: `z` dead. Rooted: `P` feeds `y` feeds `z`.
Other members: `y` is covered (`θ̄₁y ∋ P`), projectives are covered (n = 0).

(⇒) Let `w` be dead. `in_D(w)` contains no projective (else covered at step
1) and is nonempty (rooted ⟹ fed; unfed is impossible for a dead member of
a ROOTED set? unfed `w` nonprojective IS dead and rooted fails only if `w`
unreachable — rooted means reachable, so `in_D(w) ≠ ∅`). With only two
nonprojectives, `in_D(w) = {u}` with `u` the other nonprojective. Rooted
forces `in_D(u) ∋` some projective, say `P` (if `in_D(u) ⊆ {w}` then
`{u, w}` is unreachable). Ladder of `w`: `Y₁ = {u}`,
`Y₂ = (in_D(u) − τ̄w)₊`. Since `in_D(u)` contains a projective and the
subtraction `τ̄w` removes at most the single vertex `τw` (multiplicity 1 —
`θ̄w = {u}` has multiplicity 1, so all ladder coefficients here are ≤ 1),
deadness at this step forces `in_D(u) ∖ {τw}` to contain no projective and
`Y₂ ⊆ {nonprojectives}`. Possibilities for `in_D(u) ⊆ {P, P′, w}`:
`in_D(u) = {P}` with `τw = P`: dead (chain case). `in_D(u) = {P, w}` with
`τw = P`: `Y₂ = {w}`, 2-cycle `u ⇄ w`, `τu = u` by Lemma D, `Y₃ = 0`: dead
(backarrow case). `in_D(u) = {P, P′}` with `τw ∈ {P, P′}`: `Y₂` = the other
projective: covered — multi-anchor rescue, NOT killed. `in_D(u) ∋ P` with
`τw ∉ D` or `τw = u` (impossible: `u ∈ N⁻(w) = N⁺(τw)` would give a loop)
or `τw = w` (τ-fixed: then `N⁻(w) = N⁺(w) ∋ u` gives backarrow `w → u`,
and `Y₂ = (in_D(u) − w)₊ ∋ P`: covered): covered. This exhausts all cases:
dead ⟺ the stated configuration with `w = z`, `u = y`. ∎

**Corollary (closed formula).**

```text
K₄^{j=2} = Σ_{z : τz ∈ P} Σ_{y ∈ N⁻(z)∖P} #{P′ ∈ P ∖ {τz} : P′ ∉ N⁻(y) ∪ N⁻(z)}.
```

Machine check: exact on all 16 battery algebras, BOTH sides
(`j2_formula_check.py`; e.g. crossing 8/8, A5_zigzag Q 12, S 14 — matching
the direct enumerations).

Remarks. (i) The inner condition depends only on local degree data of the
mesh at `z = τ⁻P` and the spectator's out-neighbourhood. (ii) Without the
spectator factor this is exactly the corank-3 bad-chain count `B_Q` (row 29);
the `j = 2` kill count is thus a "decorated" corank-3 quantity. (iii)
`N⁻(z) = N⁺(P)`, so `y` ranges over the nonprojective middle terms of the
almost-split sequence starting at `P`: everything is anchored at the
projective wall.

## 3. Kill structure lemmas (all k)

**Lemma C1 (cone-locality).** For `w ∈ D`, let
`cone_D(w) = {v ∈ D : v ⇝ w inside D}` (ancestors, including `w`). Then `w`
is dead in `D` iff `w` is dead in `cone_D(w)`.

Proof. `cone_D(w)` is closed under internal in-neighbours, so the ladder
items `θ̄ₙw` computed in `D` are supported in `cone_D(w)` and only ever
consume `in_D(v)` for `v` in the cone; the `τ̄`-subtractions either act
inside the cone (both computations see them identically: `τ̄v` for cone
members `v` is subtracted from coefficients supported... more precisely if
`τv ∉ cone_D(w)` the subtraction hits a vertex with coefficient 0 in the
cone-computation and is truncated in both) — the two recursions produce
IDENTICAL vectors restricted to the cone by induction on `n`: the `θ̄`-terms
agree (in-neighbours of cone members are cone members), and a `τ̄`-term
`τv ∉ cone` subtracts outside the support in the `D`-computation (giving a
negative entry truncated by `(−)₊` at a vertex that never becomes positive:
no arrow from `τv`'s... ) — CAVEAT: this last step needs that a vertex
outside the cone never acquires positive coefficient in the `D`-run of `w`'s
ladder, which holds since positive mass only propagates along internal
in-neighbour steps from `{w}`. Coverage is read off inside the cone in both.
Empirically asserted without failure on all 704 killed 4/5-sets of the
battery (`death_cores.py`). ∎

**Empirical map (death cores, k ≤ 5).** Minimal ROOTED sub-configurations in
which a dead member stays dead, over all killed 4/5-sets of the battery: 22
canonical cores, dominated by τ-RETURN CHAINS — single-fed chains
`P = u₀ → u₁ → ⋯ → u_m` with some `τu_i = u_{i−2}` (wall-extension
convention `u₋₁ := P`... precisely: `τu_i` = an ancestor `u_j`, the realized
cases being `j = i−2` and `τu_i = P`) — 789 of 834 core instances; the rest
are small cycle cores (3/4/5-cycles through `P` with internal τ-links) and
one two-anchor diamond family. A killed set may have SEVERAL distinct
minimal cores (51 of 178 at k = 4), so any core-based count needs
inclusion–exclusion. Cores are the σ-objects to pair under reversal in the
eventual `K₄` identity.

**Observation (non-sectionality).** The chain-kill event `τu_i = u_{i−2}`
says exactly that the feeding path is NOT SECTIONAL at step `i`. Sectional
paths never trigger the `τ̄`-subtraction along themselves.

## 4. Falsification: coverage ≠ sectional rooting (Conjecture S refuted)

The natural sharpening — "`D` covered ⟺ every member is the endpoint of a
sectional path inside `D` from `P_D`" — is FALSE, in one direction only:
ladder-covered but not sectionally-rooted sets exist. Witnesses: 272 on the
battery (`sectional_conjecture.py`), first at `k = 4`:
poset_n5_a Q-side `D = (0, 8, 12, 17)`, poset_n5_b Q-side `(1, 12, 14, 15)`;
none below `k = 4`. Mechanism: at a multi-fed vertex the ladder ADDS the two
feeders' contributions before the single `τ̄`-subtraction, so two
individually non-sectional routes can jointly cover ("2 − 1 ≥ 1"); the
sectional-forest criterion ignores multiplicity. Consequences: (i) coverage
is genuinely quantitative — path-existence reformulations are dead
(route-blocked; do not re-derive); (ii) sectional-path counts (Igusa–Todorov
/ hammock combinatorics) can inform but cannot replace the ladder.

## 5. Campaign state and next steps

Proved so far: Theorem R (backbone identity, all k); Lemma S1/S2 (strata);
Theorem J2 + closed formula (stratum-2 kills); Lemma C1 (cone-locality).
Verified maps: death-core zoo; strata mixing; per-pattern asymmetry;
Conjecture S refuted.

Remaining for the campaign target `K₄ = K₄*`:

1. **Stratum-1 typology** (the analogue of Theorem J2 for `j = 1`, three
   nonprojectives): finite ladder case analysis; the realized kill patterns
   are chains `P→u₁→u₂→u₃` with τ-returns (three variants), branch
   configurations (a lethal 3-core plus a non-rescuing appendage below it),
   and the small cycle cores. Expect a closed formula
   `K₄^{j=1} = Σ (local mesh counts)`.
2. **The cross-strata pairing**: `K₄^{j=2} + K₄^{j=1} = (same, reversed)`.
   Given both closed formulas in local wall-anchored data (`τz ∈ P` events,
   middle-term degrees `d(P)`, spectator counts), the identity should reduce
   to level-≤2 wall identities (`Σ_{P∖I} d(P) = Σ_{I∖P} d(I)` and
   refinements) plus new but finite pairing identities — exactly the
   corank-3 assembly pattern one level up.
3. If the assembled identity resists, the fallback is the (K)-style
   generating-function route: encode kills as evaluations of the mesh
   operator calculus and pair by the τ-slide of Theorem R.

## Proposed ledger changes

None applied without owner instruction. If recorded: annotate row 29's
corank-4 frontier with "Theorem R + Lemma S1/S2 + Theorem J2 (this note)
reduce corank 4 to the stratum-1 kill formula and a cross-strata pairing;
coverage ≠ sectional rooting (272 witnesses, first at k = 4) is a blocked
reformulation."
