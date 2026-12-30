Date: 2026-07-12 20:55 JST
Agent: claude
Type: proof

# The flux proof of the packet identity: chain sector run-by-run, cyclic sector closed

Corank-4 campaign, round 6 master note. Continues `2026-07-12-2040-...`
(Lemmas S1, S2 proved there). All standing lemmas in force: X, NF, W, V,
D (row 33), CBHR, Theorem E0.

## 0. Two elementary arrow exclusions (used throughout)

(i) No arrow `τw → w` exists: `τw ∈ N⁻(w) = N⁺(τw)` would be a loop.
(ii) No arrow `y_{e} → y_{e+1}` (ascent along the orbit's own arrows) —
a 2-cycle between two heads would have a τ-fixed head, against Lemma NF.
Consequently on a chain strand: `y₃ → y₁` and `y₂ → y₃`-type arrows never
exist; `w → τw` ("ascent arrows", lollipop-type) MAY exist and are handled
as ordinary runs below.

## 1. The run dichotomy (from Lemma S2)

Fix a chain orbit `O` (strand `y_0 … y_L`). Every σ-orbit `O′` (chain or
cyclic) whose arrows touch the strand does so in ONE contiguous ascending
run of head-visits `e₀, e₀+2, …, e₁`: from any visit, `σ²` forces the
visit at `+2` until `O′`'s terminal — which is then an arrow
`(y_{e₁+2} → v′)`, `v′ ∈ P`, i.e. a `p_{e₁}`-EVENT (`v′ ∈ P ∩ N⁻(y_{e₁})`
registers `s = v′` at position `e₁`) — or until the visit index would
leave `[0, L]` (exit through an end); and `σ⁻²` forces the visit at `−2`
down to `O′`'s start `(v₀ → y_{e₀})`, `v₀ ∈ I` — an `i_{e₀}`-EVENT — or
an end exit. A CYCLIC `O′` visiting a chain strand is impossible (its run
would ascend forever), and a chain `O′` visiting a CYCLIC strand has both
events on the strand.

## 2. Cyclic-sector theorem (PROVED)

**Theorem C.** Let `O` be a cyclic σ-orbit none of whose heads is τ-fixed.
Then `W_Q(O) = W_S(O) = #{chain σ-orbits visiting the strand of O}`.

Proof. On a cyclic strand there are no walls (σ and σ⁻¹ always apply), so
all meshes are interior-form and, by Lemma NF-analysis being vacuous here
(no τ-fixed heads by hypothesis) and Lemma S1 (wall satellites have
singleton clusters), `W_Q(O) = Σ_e p_e` and `W_S(O) = Σ_e i_e` over the
cycle. By §1 each visiting chain orbit contributes exactly one `p`-event
and one `i`-event (its run cannot exit: a cyclic strand has no ends), and
these exhaust all events. Hence both sums equal the number of visiting
chain orbits. ∎

(τ-fixed-head cyclic orbits — the period-2 strand collapses of
kx4/lollipop type — are the remaining cyclic degeneracies; they carry the
τ-fix exclusions and are a finite local list, queued in §5.)

## 3. Chain-sector flux bookkeeping (run-by-run; generic cases closed)

With Lemma S1 and `|P| = |I|`, the verified conservation law reduces to
(FLX) of `...2040` §1. Contributions per run `R = [e₀, e₁]`:

- LHS(R) `= 1_{p-event in [2, L−6]} + 1_{R visits L−5 or L−4}`;
- RHS(R) `= 1_{i-event in [4, L−4]} + 1_{R visits 2 or 3}`
  (a step-2 run visits at most one of two adjacent slots).

Case check (all positions of `e₀ ≤ e₁` relative to the cuts): interior
runs give `1 = 1`; corner runs (`{0}`, `{L−2}`, …) give `0 = 0`; runs
spanning a cut trade the event-indicator for the visit-indicator — every
generic run contributes equal amounts to the two sides. Special runs:

1. **`O`'s self-run**: `p`-event at `L−2` and `i`-event at `0` (both
   outside the windows), visits `+2` on each side's `m`-slots, fed-count
   `+1` from `s = y_{L−4}` against cofed `+1` from `s = y₄`, and the
   explicit exclusions `s ≠ y_{L−3}`, `s ≠ y₃` remove the remaining two
   self-satellites symmetrically (their qualifying patterns are forced by
   §0(i),(ii)): net `+3 = +3`.
2. **τ-fixed satellites** (interior, by S1.2): their orbits zigzag between
   `s` and the strand, spanning it end-to-end with start/terminal heads
   OFF-strand (no `p`/`i`-events); their visit contributions on both edge
   pairs are cancelled exactly by the overlap corrections `X_f, X_g`
   (the satellite hits both `{L−5,L−4}` and `{L−3,L−2}`, resp. both
   `{2,3}` and `{0,1}`): net `0 = 0`.
3. **Ascent-arrow degeneracies** (`w → τw` present near an edge): the
   dropped fed/cofed count of the affected self-satellite is compensated
   by the ascent arrow's own run, which enters the visit bookkeeping as a
   generic run. (Finite local pairing; the only battery instances are in
   lollipop_dual's cyclic region, where the chain windows are empty.)

Machine status: the aggregated law is exact on all `L ≥ 5` battery orbits
(324 satellite pairs, 0 mismatches) and the per-orbit balance is exact on
ALL orbits including `L ≤ 4` (`orbit_term_decomposition.py`). What remains
before calling the chain sector PROVED is the exhaustive tabulation of the
case check above (runs × cut positions, plus §3.3's pairing and the
small-`L` window collisions where the same run meets both cuts) — finite,
mesh-local, no new mechanisms.

## 4. Consequence layout for W₄ᵗᵒᵗ

`W₄ᵗᵒᵗ = Σ_{chain orbits} W_Q + Σ_{cyclic} W_Q` and mirrored; Theorem C
settles the cyclic sector (non-degenerate), §3 the chain sector (generic),
Lemma V + Theorem E0 the wall monomials. The corank-4 identity assembles
as in `...1844` once §3's tabulation, the τ-fixed cyclic list, the `D₄`
descent corrections, and the cyclic hook law are written out.

## 5. Remaining queue (all bounded, mechanisms identified)

1. §3 case tabulation + small-`L` window collisions (`L = 3, 4`).
2. τ-fixed-head cyclic orbits (kx4/kx5/nak2c3/lollipop list).
3. `D₄ = B₄` descent corrections (ascent arrows at the penultimate head;
   same run-pairing as §3.3).
4. Cyclic hook law (rooted cyclic 4-sets: Lemma D/X pin a τ-fixed member;
   finite ladder case analysis as in J1/J2).
5. Assembly + adversarial checklist audit.

## Proposed ledger changes

None yet — the assembly note will carry the consolidated proposal
(Theorem C and Lemmas S1/S2/X/NF/E0 to be recorded with it).
