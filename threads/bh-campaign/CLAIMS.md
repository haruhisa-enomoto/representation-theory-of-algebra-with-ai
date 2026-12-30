# Durable claims: bh-campaign

## Canonical claim packages

Historical references to “ledger row `<ID>`” mean the claim with that stable ID in this catalog.

### 1. Conjecture U

Status: open

Statement: Conjecture U: R_A(q) unimodal for every rep-finite A; cube form: every deformation-cube vertex D(E_D) has unimodal rank polynomial

Evidence:
- archive/2026-07-11-structural-reset/agents/bh_campaign_summary.html; archive/2026-07-11-structural-reset/agents/codex/2026-07-06-2100-cube-rank-attack.md

Dependencies: none

### 2. Conjecture BH

Status: open

Statement: Conjecture BH: a_k >= a_{n-k} for k <= n/2; equivalent: V_k <= V_{n-k} (violator counts); #closed_k >= #feasible_k; junction-closed ideals_k >= junction-traced filters_k (all forms for k <= n/2). Over an algebraically closed field, holds WITH EQUALITY on all rep-finite rad^2-zero algebras (palindromicity corollary of the cross-thread r2z theorem - see row 28)

Evidence:
- archive/2026-07-11-structural-reset/agents/bh_campaign_summary.html; archive/2026-07-11-structural-reset/agents/codex/2026-07-07-0900-recursion-corrected.md; archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1200-r2z-theorem-proved.md; threads/result-audit/notes/2026-07-11-1354-q1-radical-square-zero-audit.md

Dependencies: bh-campaign:28

### 3. Conjecture S

Status: open

Statement: Conjecture S: L_Q(A) strongly Sperner; extends to all cube vertices

Evidence:
- archive/2026-07-11-structural-reset/agents/bh_campaign_summary.html; results/conjecture_s_census.md

Dependencies: none

### 4. U + BH pass on

Status: verified-computationally (exactly these populations)

Statement: U + BH pass on: 3873 stored June-census polynomials; 12 fresh A3/A4 orientations; 56 cube vertices (zigzag, linear, block, lollipop-3); all 8 known rank-asymmetric algebras; 14 self-injective zoo algebras (incl. n=21, 1114 closed sets); 354 completed connected gentle profiles (v<=4 run 2026-07-09, v=4 incomplete). Zero failures; every symmetry break points downward

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-06-2300-bh-dichotomy.md; archive/2026-07-11-structural-reset/agents/codex/2026-07-09-0000-selfinjective-refuted.md; archive/2026-07-11-structural-reset/agents/codex/2026-07-09-1146-middle-peak-failure.md; archive/2026-07-11-structural-reset/scripts/python/rank_cube_attack.py

Dependencies: none

### 5. S passes on 1416 deduped zoo cases + 58 exact Greene-Kleitman checks incl

Status: verified-computationally (that scope)

Statement: S passes on 1416 deduped zoo cases + 58 exact Greene-Kleitman checks incl. all 56 cube vertices, zero failures; 171 zoo cases + 7 cube vertices satisfy S while normalized matching FAILS (incl. intermediate exact structure zigzag D={S1,S3}) - any proof must be chain-theoretic, not LYM

Evidence:
- results/conjecture_s_census.md; archive/2026-07-11-structural-reset/scripts/python/conjecture_s_census.py; archive/2026-07-11-structural-reset/scripts/python/sperner_check_sage.py

Dependencies: none

### 6. BH and U FALSE for abstract convex geometries

Status: verified-computationally (all 485 four-point geometries, exhaustive); proved/agent (V and claw exclusions); unverified (conditional Stanton exclusion)

Statement: BH and U FALSE for abstract convex geometries: V-poset [1,1,2,1] at 3 points; 64/485 four-point geometries fail BH, 6/485 fail unimodality ([1,2,1,2,1]). The V is non-module-realizable by the proved common-top principle, and the claw is not a Fac-poset of any distributive algebra over an algebraically closed field. The Stanton-shape exclusion via Gottwald rectangles remains conditional on row 8's exact source audit.

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-06-2300-bh-dichotomy.md; archive/2026-07-11-structural-reset/agents/codex/2026-07-07-0300-unimodality-landscape.md; archive/2026-07-11-structural-reset/agents/fable4.md

Dependencies: bh-campaign:8

### 7. ORT: hereditary Dynkin profile = Poincare polynomial of the Weyl group (bijection Cw <-> w, |ind Cw| = N - l(w))

Status: proved/literature (exact source audit in `result-audit/notes/2026-07-11-1415-q4-hereditary-schubert-audit.md` and `op-conjecture-paper`)

Statement: ORT: hereditary Dynkin profile = Poincare polynomial of the Weyl group (bijection C_w <-> w, \|ind C_w\| = N - l(w), which still yields the palindromic Poincare polynomial P_W(q)), orientation-independent, palindromic + unimodal (classical), so U and BH (with equality) hold there. S there is NOT literature - only computationally verified (rows 4-5)

Evidence:
- references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/

Dependencies: bh-campaign:4, bh-campaign:5

### 8. Gottwald

Status: unverified (literature source cited; exact source audit pending)

Statement: Gottwald: distributive L_Q = product of rectangle-grid ideal lattices (Gaussian binomials)

Evidence:
- references/items/papers/gottwald-the-lattice-of-subobject-closed-subcategories-and-colocal-type/source/

Dependencies: none

### 9. P1 (distributive case)

Status: unverified (conditional on row 8's pending exact Gottwald audit; the elementary assembly is proved/agent)

Statement: P1 (distributive case): CFY-distributive A (all indecs local) has R_A = product of Gaussian binomials: symmetric, unimodal, BH with equality; mechanism = common-top principle (two locals with a common quotient share their top simple; every abstract V completes to a diamond under the projective cover; common-top attribution vs Gottwald's own proof left unchecked at CODEX.md milestone 174)

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-06-2300-bh-dichotomy.md; archive/2026-07-11-structural-reset/agents/bh_campaign_summary.html

Dependencies: bh-campaign:8

### 10. P2: a0 = an = 1, a1 = a{n-1} = s always; maximal-element law: cone-maximal elements = projectives +

Status: proved/agent

Statement: P2: a_0 = a_n = 1, a_1 = a_{n-1} = s always; maximal-element law: cone-maximal elements = projectives + cone-maximal junction roots

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-07-0600-width2-structure.md

Dependencies: none

### 11. P3 (mirror dominance)

Status: proved/agent

Statement: P3 (mirror dominance): violators of one circuit (T,z) = Boolean interval {S : T <= S, z not in S}; levels k vs n-k (k <= n/2): exactly balanced iff |T|=1, strictly top-dominant iff |T|>=2 - cones neutral, junctions push closed-set mass down

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-07-0100-bh-violator-calculus.md

Dependencies: none

### 12. P4 (free-element cancellation)

Status: proved/agent

Statement: P4 (free-element cancellation): violation of S depends only on S cap R (R = all stems and targets); free elements factor as (1+q)^free; a size-complementary injection on violating patterns within R would prove BH

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-07-0100-bh-violator-calculus.md

Dependencies: none

### 13. P5 (two-minor recursion)

Status: proved/agent

Statement: P5 (two-minor recursion): for cone-maximal z, A(q) = A_res(q) + q^{d+1}A_con(q), d = |cone z|-1; restriction gains forbidden pairs (stem-pairs of z-targeting junctions), contraction forces cone(z), drops z-target junctions, keeps z's stem-implications; verified exactly on the bowtie component. Earlier version (2026-07-07-0600 memo sec. 2) missed z-target junctions - use only the corrected form

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-07-0900-recursion-corrected.md

Dependencies: none

### 14. P6 (minimal asymmetric model)

Status: proved/agent (product verified exactly)

Statement: P6 (minimal asymmetric model): bowtie 7-element component = two 3-chains + one extra maximal junction root, single junction {4,6}=>10; ideal profile [1,2,3,5,5,5,3,1] top-heavy, violators [0,0,0,0,1,2,1,0], difference [1,2,3,5,4,3,2,1] bottom-heavy; bowtie R = [1,2,3,5,4,3,2,1]*[1,1,2,1,1]; one module causes the excess and its cure

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-07-0100-bh-violator-calculus.md; results/bowtie_structural_analysis.md; data/bowtie_structural_analysis.json; archive/2026-07-11-structural-reset/agents/fable4.md

Dependencies: none

### 15. Socle-step fibration lemma

Status: proved/agent (verified on 5 socle steps)

Statement: Socle-step fibration lemma: for 1-dim socle ideal I = kx, mod(Lambda/I) is quotient-closed in mod Lambda; restriction L_Q(Lambda) -> L_Q(Lambda/I) surjects and R_Lambda = sum_{C'} q^{|C'|}F_{C'}(q) - the only known induction staying inside the module class

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-07-1500-socle-fibration.md; archive/2026-07-11-structural-reset/agents/codex/2026-07-07-1700-ls-refuted.md

Dependencies: none

### 16. Fence-ideal lattices never literally arise as LQ(A) (a fence peak forces a non-local, hence a junction with

Status: proved/agent

Statement: Fence-ideal lattices never literally arise as L_Q(A) (a fence peak forces a non-local, hence a junction with violators); fence theorems are neighbors, not special cases

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-07-0600-width2-structure.md; archive/2026-07-11-structural-reset/agents/bh_campaign_summary.html

Dependencies: none

### 17. Top Moebius is Boolean on projectives

Status: proved/agent (Fable)

Statement: Top Moebius is Boolean on projectives: [C,E] Boolean iff E\C consists of projectives; sum_C mu(C,E)x^{|C|} = x^{n-s}(x-1)^s; bottom Moebius supported on free sets - rank symmetry of C or D4 is NOT lattice self-duality

Evidence:
- archive/2026-07-11-structural-reset/agents/fable4.md (Theorem 3)

Dependencies: none

### 18. Palindromy/Peck FALSE

Status: refuted (minimality: exhaustive computation + #ind >= vertices+arrows bound)

Statement: Palindromy/Peck FALSE: bowties (11 indecs, 126 closed sets, R = [1,3,7,13,18,22,21,18,12,7,3,1], strongly Sperner, not Peck); bowties are MINIMAL non-Peck (<11 indecs impossible) in the connected monomial string/no-band class with relation length <= 5

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-05-25-2234-bowtie-rank-counterexamples.md; results/counterexamples/bowtie_cycle_rank_fail.md; results/counterexamples/bowtie_cross_rank_fail.md; data/counterexamples/bowtie_cycle_rank_fail.json; data/counterexamples/bowtie_cross_rank_fail.json; lib/python/subcat/broad_monomial_peck_census.py; results/length5_monomial_string_minimality_theorem.md

Dependencies: none

### 19. Reversal formula R{A^op}(q) = q^n RA(1/q) FALSE

Status: refuted

Statement: Reversal formula R_{A^op}(q) = q^n R_A(1/q) FALSE: bowties are self-opposite with non-palindromic R

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-06-13-0109-reversal-conjecture-refuted.md; results/reversal_conjecture_check_fable.md; data/reversal_conjecture_check.json; archive/2026-07-11-structural-reset/scripts/python/reversal_conjecture_check.py

Dependencies: none

### 20. "No oriented cycle of length >= 2 => palindromic" FALSE

Status: refuted

Statement: "No oriented cycle of length >= 2 => palindromic" FALSE: loop-tail (2->3->1, loop x at 3, ab = x^2 = 0; 14 indecs, 190 closed sets, R = [1,3,6,11,17,22,25,26,24,20,15,10,6,3,1]) - non-palindromic yet unimodal, log-concave, strongly Sperner; NM fails

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-06-13-0147-loop-tail-palindromy-failure.md; results/counterexamples/loop_tail_rank_fail.md; data/counterexamples/loop_tail_rank_fail.json; archive/2026-07-11-structural-reset/scripts/python/fable4_cycle_palindromy_and_bowtie_autopsy.py

Dependencies: none

### 21. "Self-injective => palindromic" was reported false on 9/14 self-injective zoo algebras, including symmetric

Status: unverified (legacy counterexample sweep lacks the required paired data artifact)

Statement: "Self-injective => palindromic" was reported false on 9/14 self-injective zoo algebras, including symmetric Brauer trees, preprojective A3 with profile `[1,3,7,13,18,23,23,21,17,11,6,3,1]`, and `fd_binomial_00017`; only Nakayama members were palindromic.

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-09-0000-selfinjective-refuted.md; archive/2026-07-11-structural-reset/scripts/python/selfinjective_palindromy_sweep.py

Dependencies: none

### 22. Log-concavity FALSE

Status: refuted

Statement: Log-concavity FALSE: loop-exit radical-cube C = k(eps:v->v, mu:v->u)/(eps^3, eps^2 mu): 14 indecs, 80 closed sets, R = [1,2,3,5,7,8,9,10,9,8,7,5,3,2,1], symmetric+unimodal+Peck but 3^2 = 9 < 2*5 = 10 at ranks 2, 12 (GF(2), same result over GF(3))

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-06-12-2326-loop-exit-rad3-c.md; results/loop_exit_rad3_fable.md; data/loop_exit_rad3_fable.json; archive/2026-07-11-structural-reset/scripts/python/loop_exit_rad3_fable.py

Dependencies: none

### 23. Normalized matching FALSE in general (only a sufficient certificate)

Status: refuted

Statement: Normalized matching FALSE in general (only a sufficient certificate): lollipop family fails NM for every computed r = 3..12 yet is Peck (NM holds at r = 2); loop-tail and D4 also fail NM

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-06-09-0820-lollipop-nonsupersolvable-peck.md; results/lollipop_supersolvable_family.md; data/lollipop_supersolvable_family.json; archive/2026-07-11-structural-reset/scripts/python/lollipop_supersolvable_family.py; results/d4_fable_rank_check.md (D4 NM=False); results/counterexamples/loop_tail_rank_fail.md

Dependencies: none

### 24. Middle-peak conjecture (max at middle rank) FALSE

Status: refuted

Statement: Middle-peak conjecture (max at middle rank) FALSE: 48/354 completed gentle profiles have left-shifted peaks; witness general_m3_00131 (N=60, a_28 = 23007 > a_30 = 22252), still unimodal+BH+log-concave

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-09-1146-middle-peak-failure.md; results/systematic_gentle_rank_v3_connected_gentle_rank_le4_connected_2026-07-09.md; data/systematic_gentle_rank_v3_connected_gentle_rank_le4_connected_2026-07-09.json (witness; v1/v2/v4 sibling JSONs cover the other 316 profiles)

Dependencies: none

### 25. The top-heavy step lemma (cube-edge removals are top-centered) was reported false

Status: unverified (legacy counterexample sweep lacks the required paired data artifact)

Statement: The top-heavy step lemma (cube-edge removals are top-centered) was reported false: 30/92 nonzero edges had removal center of mass below the ambient center, including lollipop `[U2]+U1` with `3.30 < 3.5`.

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-06-2100-cube-rank-attack.md; archive/2026-07-11-structural-reset/scripts/python/rank_cube_attack.py

Dependencies: none

### 26. Conjecture LS (every socle-step fiber polynomial palindromic) was reported false

Status: unverified (legacy counterexample run has no stored data or reverification script)

Statement: Conjecture LS (every socle-step fiber polynomial palindromic) was reported false: loop-exit `C -> C/(eps^2)` had 4/20 non-palindromic fibers, despite global symmetry of `R_C`; monomiality did not rescue the claim.

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-07-1700-ls-refuted.md

Dependencies: none

### 27. Fable deletion package

Status: open (listed pieces proved/agent; level-two-symmetry consequence refuted)

Statement: Fable deletion package: the zero case for `d(S)=outdeg(S)`, the split-projective identity `d(S)+(s-1)=#split projectives of C_S`, and the D4 relocation instance are retained. The claimed consequence `a_2=a_{n-2}` for all rep-finite algebras is false: row 29 gives `a_2-a_{n-2}=|Q_1|-a(A)`, generally positive. The full `d(S)=outdeg(S)` statement remains open.

Evidence:
- `archive/2026-07-11-structural-reset/agents/fable4.md`; `threads/bh-campaign/notes/2026-07-12-1910-claude-bh-level2-theorem-and-level3-reduction.md`

Dependencies: bh-campaign:29

### 28. Palindromy characterization

Status: open (characterization/converse); proved/agent (cyclotomic product implies palindromic); verified-computationally (278-profile converse scope); conditional/unverified components as cited

Statement: Palindromy characterization. Positive classes include hereditary Dynkin, Nakayama, the row-9 distributive package conditional on its Gottwald audit, and rep-finite radical-square-zero over an algebraically closed field. Certified negative families include bowties, loop-tail, and an acyclic gentle crossing algebra; the legacy self-injective sweep is row 21 certification debt. Neither gentleness, acyclicity, nor OP decides palindromy. Necessary obstruction: row 29. Empirical law: palindromic profile iff cyclotomic product; the forward implication is proved, while the converse is verified on 278/278 independently harvested palindromic profiles.

Evidence:
- `threads/bh-campaign/notes/2026-07-12-2330-claude-cyclotomic-law-sweep.md`; `threads/bh-campaign/notes/2026-07-12-1910-claude-bh-level2-theorem-and-level3-reduction.md`; `threads/result-audit/notes/2026-07-11-1354-q1-radical-square-zero-audit.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2100-crossing-counterexample.md`

Dependencies: bh-campaign:9, bh-campaign:21, bh-campaign:29

### 29. BH2 theorem

Status: proved/agent (using the audited extreme-coefficient formulas)

Statement: **BH2 theorem.** For every basic representation-finite algebra over an algebraically closed field, `a_2-a_{n-2}=|Q_1|-a(A)>=0`. Equality holds exactly under the radical/socle condition stated in the proof; in particular palindromy forces that condition. Thus BH is proved through level two.

Evidence:
- `threads/bh-campaign/notes/2026-07-12-1910-claude-bh-level2-theorem-and-level3-reduction.md`

Dependencies: none

### 30. Level-three package

Status: proved/agent (named tools and reduction); open (Lemma L, R3 aggregate, and BH3)

Statement: **Level-three package.** Chain transport and the PP, MP, SDR, PO, R2, AS, and LP results give the corrected species decomposition of `a_3-a_{n-3}`. After the refutations of sharp `(dagger)` and global INT, BH at level three is reduced exactly to Lemma L (both-epi at a local summand forces injectivity) plus the R3 aggregate for local mono chains.

Evidence:
- `threads/bh-campaign/notes/2026-07-13-1200-claude-program-milestone-synthesis.md`; `threads/bh-campaign/notes/2026-07-13-0210-claude-r2-theorem-proved.md`; `threads/bh-campaign/notes/2026-07-13-0225-claude-r3-shrunk-final-assembly.md`

Dependencies: none

### 31. Abstract Sperner boundary

Status: refuted (abstract extension; exhaustive ground-set minimality through four points); open (optimal lattice size and module conjecture)

Statement: **Abstract Sperner boundary.** Strong Sperner, and even ordinary Sperner, fails for finite abstract convex geometries, including distributive examples. The minimal ground-set size is five. The smallest known failure has 13 lattice elements and is non-distributive; the explicit distributive witness `J(K_{2,2} disjoint-union point)` has 14 elements. Optimal lattice size remains open. The module-side Conjecture S remains open.

Evidence:
- `threads/bh-campaign/notes/2026-07-12-2245-claude-abstract-sperner-refuted.md`; `threads/bh-campaign/notes/2026-07-12-2355-claude-five-point-minimality.md`

Dependencies: bh-campaign:3

### 32. UC package

Status: proved/agent; exact literature support only for the cited general cover characterization

Statement: **UC package.** In every finite convex geometry, a closed set is left-modular iff its union with every closed set is closed. Equivalently it passes the junction-unsplitting criterion and the Liu--Sagan cover-local test. Consequently supersolvability of `L_Q(A)` is equivalent to a maximal chain of union-compatible closed sets. Liu--Sagan supplies the general cover theorem, not the UC equivalence itself.

Evidence:
- `threads/bh-campaign/notes/2026-07-13-0400-claude-theorem-uc-left-modular.md`; `threads/bh-campaign/notes/2026-07-13-0455-claude-uc-circ-and-ss-characterization.md`; `threads/bh-campaign/notes/2026-07-13-1330-claude-ls-cover-form.md`

Dependencies: none

### 33. QF package

Status: proved/agent; provenance overlap recorded

Statement: **QF package.** For an ideal `I`, `L_Q(A/I)` is the principal ideal on `ind(A/I)` inside `L_Q(A)`, and intersection with `ind(A/I)` is a split surjective lattice homomorphism. Hence union-compatibility and supersolvability descend to quotient algebras. This overlaps the owner's June retract/descent theorem; the recorded proof supplies the explicit join argument and UC consequence.

Evidence:
- `threads/bh-campaign/notes/2026-07-13-0430-claude-theorem-qf-quotient-functoriality.md`; `threads/bh-campaign/notes/2026-07-13-0650-claude-may-brief-collision-corrections.md`

Dependencies: none

### 34. Junction/copoint dictionary

Status: proved/agent (dictionary and junction roots nonlocal); refuted (nonlocal implies junction root/J2)

Statement: **Junction/copoint dictionary.** An indecomposable `W` is not a junction root iff the closed sets avoiding `W` are join-closed iff `W` has a unique copoint (`mu(W)=1`). Junction roots are nonlocal, but the converse is false: the known algebra B has a nonlocal Fac-prime module with `mu=1`.

Evidence:
- `threads/bh-campaign/notes/2026-07-13-0525-claude-junction-roots-nonlocal.md`; `threads/bh-campaign/notes/2026-07-13-0630-claude-j2-mu-reformulation.md`; `threads/bh-campaign/notes/2026-07-13-0650-claude-may-brief-collision-corrections.md`

Dependencies: none

### 35. Lazy-maximal/copoint trace package

Status: proved/agent (structural and local theorems); verified-computationally (specified GF(2) scope); open (general equality and scope)

Statement: **Lazy-maximal/copoint trace package.** For every indecomposable, `lambda<=mu`; lazy maximals are exactly copoint traces that are maximal submodules, and every outside indecomposable co-covers such a trace. A local indecomposable has `lambda=mu=1`, with radical as its unique trace. Equality holds on 19 specified split GF(2) models (about 200 indecomposables). In general, coatom-hyperplane and radical-absorption remain independent residues; shallow-cover addresses only the latter. Whether representation-finiteness is necessary is open.

Evidence:
- `threads/bh-campaign/notes/2026-07-13-0830-claude-lambda-trace-theorem.md`; `threads/bh-campaign/notes/2026-07-13-0900-claude-trace-maximality-scoped.md`; `threads/bh-campaign/notes/2026-07-13-0930-claude-local-lambda-mu-theorem.md`; `threads/bh-campaign/notes/2026-07-13-1030-claude-algebra-b-certification.md`; `results/bh-campaign/lambda_mu_scan_v1.md`

Dependencies: none

### 36. Lollipop-quotient witness conjecture

Status: proved/agent (descent implication); unverified (reported 4/4 sweep lacks paired data/results); open (converse)

Statement: **Lollipop-quotient witness conjecture.** By QF, any algebra with a lollipop `A_r` (`r>=3`) quotient has non-supersolvable `L_Q`. Conversely every currently known non-supersolvable example has such a quotient: four reported new/target cases in an interrupted 25-config sweep, with a radical-cube threshold. The converse classification is open.

Evidence:
- `threads/bh-campaign/notes/2026-07-13-1230-claude-lollipop-witness-4of4.md`; row 33

Dependencies: bh-campaign:33
