# Thread: trace-top-peck

Status: dormant
Active mode: none
Last updated: 2026-07-20T11:23:59+09:00 by codex
Claim catalog: CLAIMS.md
Active state: none

## Owner direction

Dormant, not owner-parked. The owner's former Priorities 1--7 remain valid
re-entry coordinates, especially the all-`r` lollipop theorem, but broad
rank-polynomial theory now belongs to `bh-campaign` and the opposite-profile
question belongs to `op-invariance`. Resume this thread only on owner request;
do not extend bounded censuses simply for more positive evidence.

## Conventions
- Base field `GF(2)` unless stated (`GF(3)` for the D4 check and cross-checks). Right modules; paths compose left-to-right (`a x` = first `a`, then `x`).
- Closure: `cl(X) = ind Fac(add X)`; a "closed set" is a quotient-closed additive subcategory identified with its set of indecomposables. `L_Q(A)` = the lattice/convex geometry of all closed sets, ranked by cardinality; rank polynomial `R_A(q) = sum_S q^{|S|}` listed as a coefficient vector.
- Trace-top semilattice: `L_N = { sum_{M in S} tau_M(N) : S finite subset ind A } subset Sub(top N)`, `tau_M(N) = im(Tr_M(N) -> top N)`; `mu(N) = |Coat(L_N)|`.
- Peck = rank-symmetric + rank-unimodal + strongly Sperner. Normalized matching (NM) is used ONLY as a sufficient certificate; exact strong-Sperner checks use Sage Greene-Kleitman (`greene_shape()` conjugate vs sums of k largest ranks).
- Supersolvability tested by acyclicity of the dependency graph `Gamma_Q` (`M -> N` iff some coatom `H` of `L_N` has `tau_M(N) not subset H`).
- "string/no-band certificate" = monomial string-algebra local conditions + no band => representation-finite, with exact string-module counting.
- Bowtie quiver: vertices 1,2,3; arrows `a1:1->2, a2:1->3, a3:2->1, a4:3->1`. Lollipop: `A_r = kQ/(a x, x^r)`, `Q: 1 --a--> 2`, loop `x:2->2`.

## Current theory map

Trace-top semilattices classify copoints locally, and the resulting dependency
graph detects supersolvability. Exact computations separate the main ranked
properties: bowties are supersolvable and strongly Sperner but nonpalindromic;
the loop-exit example is Peck but not log-concave; lollipops are
nonsupersolvable and fail normalized matching yet are Peck throughout the
computed range. The bowtie is computer-assisted minimal in the recorded
monomial string/no-band scope. The central unfinished family theorem is the
all-`r` lollipop parametrization and Peck proof; no unimodality or
strong-Sperner failure is known.

## Durable claims

Exact statements, statuses, and evidence for 24 stable claim IDs are in
[`CLAIMS.md`](CLAIMS.md). Historical references to a ledger row mean the
claim with that ID in the catalog.

## Current opportunities

Dormant re-entry map; successor-thread ownership and the no-more-evidence-only
constraint apply.

| ID | Question | Current leverage | Best next discriminator |
|---|---|---|---|
| P1 | All-`r` lollipop theorem (row 16) | Exact parametrization and profiles hold for `r=2..12`; dependency criterion proves the computed non-SS cases. | Prove the closed-set parametrization and a uniform Greene--Kleitman/Peck mechanism. |
| P2 | Peckness beyond normalized matching | Lollipops and the section-7.6 variants are exact controls. | A structural chain decomposition, not another bounded positive scan. |
| P3 | Unimodality/Sperner failure (row 23) | All exact examples remain strongly Sperner. | A certified new failure mode; rank asymmetry alone is already understood. |
| P4 | Palindromy mechanisms | Bowtie and loop-tail refute naive reversal/cycle laws. | Characterize loop attachments or use the active BH program. |
| P5 | Minimality/Component A | Computer-assisted bowtie boundary and standalone nonrealization searches are filed. | A structural nonrealization or a genuinely broader certified class, without rerunning closed endpoints. |

## Corrections and durable obstructions

- Reversal formula `R_{A^op}(q)=q^N R_A(q^{-1})`: refuted by self-opposite bowties (row 19). results/reversal_conjecture_check_fable.md.
- Strong cycle-obstruction "no oriented cycle of length >= 2 => palindromic": refuted by `loop_tail_rank_fail` (row 20). results/counterexamples/loop_tail_rank_fail.md.
- Fable's `kD_4` non-log-concave polynomial: not reproduced; caused by omitted mixed generation rules for `Y`; do not cite as a counterexample (row 17). results/d4_fable_rank_check.md.
- Treating normalized matching as the definition of / necessary for Peck: wrong; only a sufficient certificate (row 21, owner Priority 6).
- Re-running cap-11 endpoint enumeration for monomial string/no-band minimality at relation lengths <= 5: closed scopes per Working Policy bullets in archive/2026-07-11-structural-reset/agents/codex/CURRENT-RESEARCH-DIRECTIONS.md. The length-6 endpoint runs of row 13 (v3a4/v4a7/v5a6) are likewise already computed and recorded under results/ + data/ — do not rerun them — but NOTE: length 6 has no Working Policy closed-scope bullet and no closure memo (row 13 caveat). `module_count_gt_max` skips are not smaller-counterexample blockers.
- Brute-force `2^n` closed-set enumeration: superseded by closure expansion in the shared pipeline (cross-checked); also prefer trace-top semilattice computations over full-lattice enumeration for pointwise `mu`/Fac-primality (Working Policy).
- `archive/2026-07-11-structural-reset/scripts/python/small_monomial_peck_scan.py` and the old baseline (results/peck_analysis_baseline.md, results/small_monomial_peck_scan.md): superseded by `experiments/trace-top-peck/small_exact_peck_census.py` and the broad census; the baseline's "no rank-symmetry failure" conclusion is obsolete.
- Old candidate/hybrid lattice files (pre trace-top reset, under archive/2026-05-25-trace-top-reset/): not current evidence (Working Policy).
- Section 7.6 expected polynomial `[1,3,6,10,12,12,9,6,3,1]` as ground truth: unverified specification; do not benchmark against it (row 3).
