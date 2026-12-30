Date: 2026-07-11 18:15 JST
Agent: claude
Type: computation

# Weak-OP campaign wave 2: three refinement refutations; the q=1 bilinear
# identity isolated as the two-walk WOP mechanism, with its structure mapped

Campaign: WOP (`#L_Q(A) = #L_S(A)` for all rep-finite `A`), mandate note
`2026-07-11-1636-weak-op-campaign-mandate.md`. Conventions: op-invariance
ledger header (right modules, GF(2) machine runs, direct-sum trace / joint-
kernel closures).

## 1. Three refinements REFUTED (new dead ends, exact witnesses)

All scripts in `.research-scratch/op-invariance/claude-weakop-c70a3617/`
(scratch; the load-bearing bilinear results are promoted, see §3; these
three refutations are recorded here with witnesses small enough to recheck
by hand or rerun).

1a. **Torsion-fiber multiset refinement.** `L_Q` fibers over `tors A` by
`C ↦ ⊥(C^⊥)` (torsion closure), `L_S` over `torf A` dually; `#tors = #torf`
trivially. Candidate: the fiber-size multisets agree. REFUTED:
`A3_zigzag` multisets differ (also D4_hereditary, lollipop_r3 and _op,
loop_two_exits, star_tail, string_cycle, sb_cycle_pendant, comm_square_tail,
crossing_tail). The pointwise pairing `fib_Q(T) = fib_S(T^⊥)` fails on ALL
18 battery cases including kA2. (Bivariate `(|T|, fib)` also fails
everywhere.) Torsion closure does not stratify WOP.

1b. **Per-E line-fiber counts at q=1** (q=1 shadow of the gradedly-refuted
per-E fiber equality): for type-A lines vs their opposites, fiber counts
over end-segment restriction states differ at almost every orientation with
mixed senses (44 of 46 tested A3-A5 configurations fail; only fully linear
ones pass). The q=1 shortcut through S-side fibers is as dead as the graded
one.

1c. **Extreme-point (Krein-Milman) refinement.** `C ↦ ex(C)` bijects `L_Q`
with Fac-independent subsets (`X ∉ Fac(add(E∖X))`), dually Sub-independent
— so WOP ⟺ #Fac-independent = #Sub-independent. Refinements by `|ex C|`
(unigraded) and `(|C|, |ex C|)` (bivariate): REFUTED at hereditary
`A3_zigzag` already (also D4, lollipops, loop_two_exits, star_tail,
string_cycle, sb_cycle_pendant, crossing_tail; and comm_square_tail fails
the bivariate while passing the unigraded). Consistent with checklist item
4: nothing finer than bi-closure survives, now also at q=1.

## 2. The isolated two-walk mechanism: q=1 bilinear identity

For uncrossed acyclic SB with two maximal walks sharing an end-segment
overlap of length ≥ 2, the PROVED Gluing Lemma
(`archive/.../2026-07-11-0100-gluing-proved.md`) gives
`#L_Q(A) = Σ_E f₁(E)·f₂(E)` over overlap states. The walks' two
continuations at the divergence vertex have OPPOSITE senses (part (0) of
the Gluing Lemma, with dead composite). WOP for this class therefore
follows from the

**q=1 bilinear identity.** For every type-A overlap line ℓ and every pair
of hereditary line extensions with opposite divergence senses:
`Σ_E f_dir(E)·f_inv(E) = N_dir·N_inv / P` (P = #overlap states).

Because line counts `N = (n+1)!` and `P` are op-invariant and `A^op` swaps
the roles dir ↔ inv, the identity applied to both `A` and `A^op` yields
`#L_Q(A) = #L_Q(A^op) = N₁N₂/P`, i.e. WOP (in fact the exact product
formula, the q=1 nerve).

### Verified scope (promoted artifacts)

`experiments/op-invariance/weakop_bilinear_q1_probe.py` +
`data/op-invariance/weakop_bilinear_q1_probe.json` +
`results/op-invariance/weakop_bilinear_q1_probe.md`:

- 5 glued algebras (linear overlap L=2 with extension lengths (1,1), (2,1),
  (1,2), (2,2); L=3 with (1,1); dead turn `c1·b1 = 0`): the Gluing-Lemma
  count and the bilinear value all agree with direct QPA enumeration
  (600, 3600, 3600, 21600, 4320).
- 36 dir×inv pairings over overlap sense patterns 'L', 'RL', 'LR', 'LL'
  (extensions R, RR, LR × L, LL, RL): bilinear identity exact in all.
- Same-sense sanity: dir-dir and inv-inv centered correlations are NONZERO
  (32, 120, 384, 640; 192, 1272, 1944, 2448) — the opposite-sense
  structure is essential, exactly as the divergence geometry provides.

### Structure discovered (the proof skeleton)

S1. **Extension-sense wash.** The fiber vector `f(E)` of a line over its
overlap depends on the extension ONLY through (divergence-letter sense,
extension length): the 'LR' and 'RR' columns are IDENTICAL, as are
'RL'/'LL', on every overlap tested. Any proof only has to handle the
divergence letter; the rest of the extension enters through length alone.

S2. **Far-source sector: complete mechanism.** When the far end of the
overlap (the walks' common end) is a SOURCE of ℓ:
  (i) the direct side's one-step-longer fiber vector is an AFFINE function
      of the one-step vector (`f_RR = 10·f_R − 20` on 'RL'; `8·f_R − 12`
      on 'L'), hence ALL direct deviations are parallel to one vector
      `u_ℓ = dev(one-step direct)`;
  (ii) `u_ℓ(E) = ±1` according to presence of the far-end simple `S_far`
      in E, and `u_ℓ = 0` exactly where `S_far` is forced (a longer
      interval reaching the far end is present);
  (iii) the toggle involution `σ: E ↦ E Δ {S_far}` on the `u ≠ 0` states
      satisfies `f_inv(σE) = f_inv(E)` for every inverse-side line.
  (i)+(ii)+(iii) ⟹ `⟨u_ℓ, dev_inv⟩ = 0` ⟹ the bilinear identity in this
  sector. Two local lemmas remain to be proved: the affine transfer (i)
  and the toggle-invariance (iii).

S3. **Far-sink sector: genuinely bilinear.** When the far end is a sink
('LR' overlap), the direct transfer is NOT affine (checked exactly:
`(f_R, f_RR) = (3,12),(5,28),(7,50),(4,20),(6,40)` fails affinity) and
direct deviations are not parallel — yet all pairings still vanish. The
candidate mechanism: each side's fiber count depends only on E's trace
near its own end of the overlap, and the two end-traces are INDEPENDENT
under the uniform measure on overlap states. Unproved; the next concrete
object to compute is the joint distribution of the two end-trace
statistics.

## 3. Intel handoff to the graded campaign (row 23, not my target)

While probing q=1 structure I found and QPA-validated a transfer-matrix
formulation of row 23's missing assembly telescope, at generic q:

- demand-state transfer matrices `T_i` over subsets of `[0..m_i−1]` (grid
  model, exit weight `q`/`(1+q)` folded in) satisfy
  `tr(T_k⋯T_1) = ∏ᵢ Gauss(m_i+n_i+2, m_i+1)·[2]^{#exits}` — verified
  polynomially on 14 cyclic systems (k ≤ 3, m ≤ 3, mixed exits) and
  END-TO-END against QPA on five actual cyclic algebras (k=2,3 with exits;
  e.g. m=(1,1) exits: 144 closed sets, profile
  `[1,4,10,18,25,28,25,18,10,4,1]`, S-side = trace = prediction);
- each square `T` has exact spectrum `{r, 0, …, 0}`;
- the right eigenvector is UNIVERSAL and multiplicative:
  `v[D] = ∏_{d∈D} q^{d+1}/[d+2]_q`, independent of both m and the exit
  data, and chains exactly across mixed grid sizes (all rectangular
  right-chain tests proportional; left chains do NOT exist locally —
  the telescope must be one-sided);
- `f(d) = q^{d+1}/[d+2]_q` is precisely the cascade-conditioning factor of
  the PROVED k=1 cyclic chain lemma.

Scripts: `.research-scratch/op-invariance/claude-weakop-c70a3617/
cyclic_transfer_lab{,2,3}.py`, `cyclic_qpa_validate.py`. This note is the
record; the codex campaign may promote/extend. NOTE: the codex memo
2026-07-11 (`...0900-cycle-case.md`) reported its (different) transfer
operator as NOT rank-one-modulo-cost; the demand-state operator here is a
different object, so there is no contradiction.

## Honest status vs completion contract

Not complete. The campaign target (general WOP) stands; this wave produced
three refutations with certificates, an exactly-verified reduction of the
two-walk uncrossed class to one bilinear identity with its mechanism
mapped (one sector reduced to two local lemmas), and cross-campaign intel.
Next actions (in order): prove S2(i) affine transfer and S2(iii) toggle
invariance (closes the far-source sector); compute the joint end-trace
distribution for S3; then the multi-walk Möbius assembly at q=1; in
parallel, keep the faithful-count identity (the general normal form) under
attack — its only functorial input remains Ringel's stable Στ.

## Proposed ledger changes

None without owner instruction. If accepted as progress:
1. Dead ends += torsion-fiber multiset refinement (witness A3_zigzag);
   extreme-point/Krein-Milman size refinements (witness A3_zigzag);
   per-E line-fiber counts at q=1 (44/46 orientations fail).
2. New row: "q=1 bilinear identity for two-walk uncrossed gluings —
   verified-computationally (exact scope: 5 glued algebras L≤3; 36
   opposite-sense pairings over 4 overlap patterns); reduces two-walk
   uncrossed WOP to itself via the proved Gluing Lemma; far-source sector
   further reduced to the affine-transfer and toggle-invariance lemmas
   (open)." Evidence: this note + paired probe artifacts.
3. Row 23 annotation (intel): demand-state transfer formulation with
   universal multiplicative right eigenchain, QPA-validated; see §3.
