Date: 2026-07-12 18:20 JST
Agent: claude
Type: computation

# The lethal-tower structure: singleton balance proved, 3-core counts = the corank-3 quantity, one refinement blocked

Claude corank-4 campaign, working within Theorem M
(`2026-07-12-1814-claude-mu-expansion-theorem.md`). Three results toward the
packet correspondence, and one blocked route recorded.

## 1. BLOCKED: relevant-closure (touched-set) refinement of Theorem M

Attempt: replace graph cones by "ladder-relevant closures" (the touched
supports of the dead ladders) to shrink configurations and align the Q/S
statistics cell-by-cell. FAILS — not just in implementation but in design:
the touched set is not intrinsic under adding free vertices, because
τ-subtraction sources enter the touched set exactly when they lie in `D`
(`τu ∈ D` toggles a subtraction), so the closure of `(T, D)` genuinely
depends on `F`. Machine symptom: systematic overcounts (e.g. A4_line `k=4`:
formula 26 vs direct 20) on both sides, even after grouping zones per dead
subset (`mu_prime_expansion.py`). The graph-cone version (Theorem M) is
exact precisely because ancestor-closure is stable under free extension.
Do not re-derive; any refinement must keep an F-stable closure operator.

## 2. Singleton balance (proved)

The size-1 lethal configurations are the nonprojective vertices `w`
(`Dead({w}) = {w}`, `μ = −1`, `zone = {w} ∪ N⁻(w)`). Their `(μ, 1, zone)`
statistics match the reversed side CELL-BY-CELL:

**Lemma T1.** The multiset `{1 + |N⁻(w)| : w ∉ P}` equals the reversed
multiset `{1 + |N⁺(v)| : v ∉ I}`.

Proof. `τ: V∖P → V∖I` is a bijection and `N⁻(w) = N⁺(τw)` (mesh),
so `w ↦ τw` matches the terms one-to-one. ∎

(Same argument as Theorem R's `k = 1`; recorded because in the Λ-enumerator
this handles ALL contributions with `|C| = 1`, every corank.)

## 3. The extension towers and the A3_fork mechanism, exactly

Within Theorem M, a 3-core `(P, y, z)` (`τz = P`, `y ∈ N⁻(z)∖P`) generates a
TOWER: the lethal configurations obtained by adjoining ancestor-closed sets
of "harmless" upstream vertices (vertices of `zone∖core` feeding only
already-cancelled parts — e.g. feeders of `P`). Each tower member has
`μ = −1` and zone growing by exactly the newly exposed in-neighbours. Worked
exactly on hereditary A3 `1→2←3` (A3_fork; the checklist-6 control):

- Q-side: cores `{2,4,3}`, `{0,4,5}`, zones of size 5, one harmless
  upstream vertex each (the projective feeder `1`): tower enumerator
  `−x³(1+x)^{n−5} − x⁴(1+x)^{n−5} = −x³(1+x)^{n−4}`.
- S-side: cores `{4,0,1}`, `{4,2,1}`, zones of size 6, two harmless
  upstream vertices each (`3, 5 ∈ N⁻*(4)`): tower enumerator
  `−x³(1+x+x·x... ) = −x³(1+x)²(1+x)^{n−6} = −x³(1+x)^{n−4}`.

EQUAL tower enumerators, `−x³(1+x)^{n−3−b}` with `b` = the number of
BLOCKING zone vertices (rescuers: extra feeders of `y` or `z`); here
`b = 1` on both sides. The packet phenomenon of the 1814 note §4 is exactly
this: towers, not single configurations, are the objects to pair.

## 4. Core counts are the corank-3 quantity

The number of Q-side 3-cores is `Σ_{P ∈ P∖I} d(P)` (`d(P)` = nonprojective
out-neighbours of `P`; via `N⁻(τ⁻P) = N⁺(P)`), which is EXACTLY the
corank-3 bad-chain count `B_Q`, already proved equal to
`B_S = Σ_{I ∈ I∖P} d(I)` (row 29 machinery, level-2 wall identity). So the
3-core towers are equinumerous side-to-side; what remains for their packet
matching is that the BLOCKER STATISTICS `{b(core)}` (and the tower shapes
when upstream regions interact) also balance. Conjecture (next targeted
step): the multiset `{b(core)}` over Q-cores equals that over S-cores; the
natural pairing candidate sends the Q-core at `(P, y)` to an S-core at
`(τ-slid anchor)`, and `b` counts `|N⁻(y)∖{P}| + |N⁻(z)∖{y}|`-type local
degrees which the mesh transports.

## 5. Assembly status for corank 4

In `Λ`'s `x⁴`-coefficient the contributing configurations have `|C| ≤ 4`:

- `|C| = 1`: balanced (Lemma T1, cell-by-cell).
- `|C| = 2`: `μ = +1` pairs of independent unfed singletons (and loop-quiver
  specials); pairing = pairs of Lemma-T1 matches with zone-interaction
  bookkeeping.
- `|C| = 3`: 3-cores (counts balanced, §4; blocker stats open) + cyclic
  3-configs (kx4/kx5/nak2c3-type; small list).
- `|C| = 4`: tower extensions of 3-cores (§3), end-return chains
  (`μ = −1`), independent (singleton + 3-core) pairs (`μ = +1`), cyclic.

The remaining work is bounded: (i) blocker-statistics balance for 3-cores;
(ii) end-chain tower balance (the `τu₃ = u₁` events — counts likely equal
via the same mesh-slide, `Σ_{u noninj, nonproj} #(nonproj N⁺(u)∖…)` vs its
dual); (iii) the interaction terms (`μ = +1` products, overlapping zones);
(iv) the cyclic residue. Each is a finite local-degree identity of the
level-2 family. The polymer/cluster shape of Λ (independent cores multiply,
overlaps correct) is the organizing principle to formalize next.

## Proposed ledger changes

None applied without owner instruction. If recorded: annotate the row-29
corank-4 frontier with "Λ-balance decomposition status: |C|=1 proved
(Lemma T1); 3-core counts = B_Q = B_S (proved); towers identified as the
packet objects (A3_fork worked exactly); relevant-closure refinement
BLOCKED (intrinsicness failure — do not re-derive)."
