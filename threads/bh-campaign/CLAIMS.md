# Durable claims: bh-campaign

## Canonical claim packages

Historical references to “ledger row `<ID>`” mean the claim with that stable ID in this catalog.

### 1. Conjecture U

Status: open

Statement: Conjecture U: R_A(q) unimodal for every rep-finite A; cube form: every deformation-cube vertex D(E_D) has unimodal rank polynomial

Evidence:
- archive/2026-07-11-structural-reset/agents/bh_campaign_summary.html; archive/2026-07-11-structural-reset/agents/codex/2026-07-06-2100-cube-rank-attack.md

Dependencies: none

### 2. Bottom-heaviness

Status: proved/agent (directed and radical-square-zero cases at the stated scopes), open in general

Statement: For every representation-finite algebra, BH asks whether `a_i>=a_{n-i}` for `i<=n/2`. For representation-directed algebras over an algebraically closed field, or with all indecomposable endomorphism residue fields the ground field, `a_i>=a_j` whenever `i<j` and `i+j>=n`. In particular the upper half is weakly decreasing. For radical-square-zero algebras over an algebraically closed field BH holds with equality.

Evidence:
- `threads/bh-campaign/notes/2026-12-31-182822-directed-rank-inequalities-and-cyclotomy.md`
- `threads/result-audit/notes/2026-07-11-1354-q1-radical-square-zero-audit.md`

Dependencies: op-invariance:14, op-invariance:36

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

Status: verified-computationally (all 485 four-point geometries, exhaustive); proved/agent (module exclusions over algebraically closed fields)

Statement: BH and U FALSE for abstract convex geometries: V-poset [1,1,2,1] at 3 points; 64/485 four-point geometries fail BH, 6/485 fail unimodality ([1,2,1,2,1]). The V is non-module-realizable by the proved common-top principle, and the claw is not a Fac-poset of any distributive algebra over an algebraically closed field. Claim 9 excludes nonunimodal distributive examples over algebraically closed fields.

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-06-2300-bh-dichotomy.md; archive/2026-07-11-structural-reset/agents/codex/2026-07-07-0300-unimodality-landscape.md; archive/2026-07-11-structural-reset/agents/fable4.md

Dependencies: bh-campaign:9

### 7. Hereditary Dynkin profiles and type A Peckness

Status: proved/literature (ORT profile), proved/agent (Peck cases)

Statement: Over an algebraically closed field, a hereditary Dynkin quiver has the Weyl-group Poincaré polynomial for its profile, with missing modules counted by Coxeter length. Its lattice is Peck for every orientation of type A. A radical-square-zero algebra in the same field scope is also Peck if the full separated graph is a disjoint union of paths, including isolated vertices.

Evidence:
- `threads/bh-campaign/notes/2026-12-31-182515-weak-order-and-type-a-peckness.md`
- `threads/result-audit/notes/2026-07-11-1415-q4-hereditary-schubert-audit.md`, `threads/result-audit/notes/2026-07-11-1354-q1-radical-square-zero-audit.md`

Dependencies: none

### 8. Local type and the rectangle description

Status: proved/literature (CFY criterion and Gottwald theorem after duality)

Statement: For a finite-dimensional algebra over an algebraically closed field, distributivity of `L_Q` is equivalent to all indecomposables having simple top. Under this hypothesis the lattice is a product of rectangular Young lattices, one per simple.

Evidence:
- `threads/bh-campaign/notes/2026-12-31-182139-distributive-rectangles-and-peckness.md`
- [Campanini–Fedele–Yıldırım](https://arxiv.org/abs/2511.19223v1) `prop_iff_unique_max`, [Gottwald](https://arxiv.org/abs/1710.06027v3) `arxiv-source.tex` lines 1862–1915.

Dependencies: none

### 9. Peckness in the distributive case

Status: proved/agent

Statement: Over an algebraically closed field a distributive `L_Q(A)` is Peck and `R_A` is a product of Gaussian binomials, hence cyclotomic. Each rectangle of height `h` and width `w` contributes the Gaussian binomial with parameters `h+w,h`.

Evidence:
- `threads/bh-campaign/notes/2026-12-31-182139-distributive-rectangles-and-peckness.md`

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

### 21. Self-injective palindromy

Status: proved/agent (classification), refuted (unconditional self-injective implication)

Statement: For a representation-finite self-injective algebra over an algebraically closed field, rank symmetry, equality of rank two and corank two, and the Nakayama property are equivalent. In that case `L_Q` is a product of chains and `R_A` a product of q-integers. Even symmetric algebras can fail rank symmetry.

Evidence:
- `threads/bh-campaign/notes/2026-12-31-182217-projective-deletion-and-self-injective-palindromy.md`

Dependencies: bh-campaign:29

### 22. Log-concavity FALSE

Status: refuted

Statement: Log-concavity FALSE: loop-exit radical-cube C = k(eps:v->v, mu:v->u)/(eps^3, eps^2 mu): 14 indecs, 80 closed sets, R = [1,2,3,5,7,8,9,10,9,8,7,5,3,2,1], symmetric+unimodal+Peck but 3^2 = 9 < 2*5 = 10 at ranks 2, 12 (GF(2), same result over GF(3))

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-06-12-2326-loop-exit-rad3-c.md; results/loop_exit_rad3_fable.md; data/loop_exit_rad3_fable.json; archive/2026-07-11-structural-reset/scripts/python/loop_exit_rad3_fable.py

Dependencies: none

### 23. Normalized matching is unnecessary

Status: refuted (necessity)

Statement: The lollipops for every `r>=3` over every field are Peck despite failing normalized matching. The matching condition holds at `r=2`.

Evidence:
- `threads/trace-top-peck/notes/2026-12-31-180926-lollipop-symmetric-chains.md`

Dependencies: trace-top-peck:16

### 24. Middle-peak conjecture (max at middle rank) FALSE

Status: refuted

Statement: Middle-peak conjecture (max at middle rank) FALSE: 48/354 completed gentle profiles have left-shifted peaks; witness general_m3_00131 (N=60, a_28 = 23007 > a_30 = 22252), still unimodal+BH+log-concave

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-09-1146-middle-peak-failure.md; results/systematic_gentle_rank_v3_connected_gentle_rank_le4_connected_2026-07-09.md; data/systematic_gentle_rank_v3_connected_gentle_rank_le4_connected_2026-07-09.json (witness; v1/v2/v4 sibling JSONs cover the other 316 profiles)

Dependencies: none

### 25. Top-heavy cube step

Status: refuted

Statement: Removal along an edge of the deflation cube can have mean rank strictly below the ambient midpoint, already for the inward type A3 fork over any field.

Evidence:
- `threads/bh-campaign/notes/2026-12-31-182252-two-dynkin-counterexamples-to-local-rank-laws.md`

Dependencies: none

### 26. Socle-step fiber palindromy

Status: refuted

Statement: A one-dimensional socle ideal can give a nonpalindromic fiber of restriction to the quotient, even in a hereditary radical-square-zero algebra of type D4 over any field.

Evidence:
- `threads/bh-campaign/notes/2026-12-31-182252-two-dynkin-counterexamples-to-local-rank-laws.md`

Dependencies: bh-campaign:15

### 27. The cost of projective deletion

Status: proved/agent (formula), refuted (outdegree equality)

Statement: For a representation-finite Artin algebra the number `d(S)` of nonprojective split projectives after deleting `P_S` is the number of distinct noninjective indecomposable summand types of `rad P_S`. Over an algebraically closed field this can be strictly smaller than the quiver outdegree, even for symmetric algebras.

Evidence:
- `threads/bh-campaign/notes/2026-12-31-182217-projective-deletion-and-self-injective-palindromy.md`
- `archive/2026-07-11-structural-reset/agents/fable4.md`, `archive/2026-07-11-structural-reset/agents/codex/2026-07-08-2100-level2-theorem.md`

Dependencies: none

### 28. Palindromy characterization

Status: proved/agent (directed criterion and finite Coxeter case), verified-computationally (278 palindromic profiles), open (general converse)

Statement: In the directed scope of claim 2, palindromy is equivalent to the Kazhdan–Lusztig polynomial `P_{e,w_A}=1`. Its first nonconstant coefficient measures the first strict BH difference. If the ambient Coxeter group is finite, palindromy is equivalent to a cyclotomic product. For general representation-finite algebras cyclotomy implies palindromy and the converse remains open.

Evidence:
- `threads/bh-campaign/notes/2026-12-31-182822-directed-rank-inequalities-and-cyclotomy.md`
- `threads/bh-campaign/notes/2026-07-12-2330-claude-cyclotomic-law-sweep.md`

Dependencies: bh-campaign:2, op-invariance:14

### 29. BH2 theorem

Status: proved/agent (using the audited extreme-coefficient formulas)

Statement: **BH2 theorem.** For every basic representation-finite algebra over an algebraically closed field, `a_2-a_{n-2}=|Q_1|-a(A)>=0`. Equality holds exactly under the radical/socle condition stated in the proof; in particular palindromy forces that condition. Thus BH is proved through level two.

Evidence:
- `threads/bh-campaign/notes/2026-07-12-1910-claude-bh-level2-theorem-and-level3-reduction.md`

Dependencies: none

### 30. The third coefficient and its comparison

Status: proved/agent (numerical formula and reduction), open (general BH3)

Statement: For a basic representation-finite algebra over an algebraically
closed field with v vertices and e arrows,
a₃ = C(v,3) + (v−1)e + Σ_i (C(out_i,2) + C(in_i,2)) + U₃,
where U₃ counts uniserial types of length three. The quotient-closed
supports need not be quotient chains. The comparison with corank three
reduces to the local both-epimorphism lemma and the aggregate bound
for local monomorphism chains in the cited assembly.

Evidence:

- [Numerical coefficient via annihilator factors](notes/2026-12-31-183756-numerical-rank-three-by-annihilators.md)
- [Difference](notes/2026-07-12-1910-claude-bh-level2-theorem-and-level3-reduction.md), [transport](notes/2026-07-12-2000-claude-chain-transport-bijection.md)
- [Reduction](notes/2026-07-13-1200-claude-program-milestone-synthesis.md), [assembly](notes/2026-07-13-0225-claude-r3-shrunk-final-assembly.md), [two vertices](notes/2026-07-13-0240-claude-v2-case-falls.md)

Dependencies: op-invariance:7, bh-campaign:29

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

### 35. Copoint traces and lazy maximal submodules

Status: proved/agent (stated positive cases), refuted (unrestricted extension), open (general algebraically closed finite type)

Statement: Over every Artin algebra each copoint trace `V` in an indecomposable `N` contains its radical and `N/V` is semisimple isotypic. Lazy maximals correspond to copoints with simple quotient. All such quotients are simple for split representation-directed finite type (all indecomposable residues equal the field), representation-finite special biserial bound quiver algebras over any field, and indecomposables of Loewy length at most two in algebraically closed finite type. In infinite type `mu=2, lambda=0` can occur over any field.

Evidence:
- `threads/bh-campaign/notes/2026-12-31-181855-copoint-quotients-and-directed-peeling.md`
- `threads/bh-campaign/notes/2026-12-31-183128-copoints-on-strings-and-separated-quivers.md`
- `threads/bh-campaign/notes/2026-12-31-183156-zero-lazy-maximals-at-a-two-copoint-module.md`
- `threads/bh-campaign/notes/2026-07-13-0830-claude-lambda-trace-theorem.md`, `threads/bh-campaign/notes/2026-07-13-0930-claude-local-lambda-mu-theorem.md`

Dependencies: none

### 36. Supersolvability and quotient-minimal obstructions

Status: refuted (lollipop converse), proved/agent (classification in the displayed family)

Statement: A lollipop quotient of length at least three forces nonsupersolvability.
Over every field there are quotient-minimal loopless radical-cube-zero
obstructions of unbounded order. More generally take an oriented path
or cycle with admissible monomial relations and attach one distinct new
source arrow at each marked vertex, killing all continuations of new
arrows. These algebras have finite representation type. Nonsupersolvability
occurs exactly on a cycle with nonempty markings where at each mark e
a path ending at e survives of length one more than the positive forward
distance from the preceding mark (one full turn for a single mark).

Evidence:

- [Full criterion and minimal quotients](notes/2026-12-31-183756-quotient-minimal-supersolvability-obstructions.md)
- [Original conjecture](notes/2026-07-13-1230-claude-lollipop-witness-4of4.md)

Dependencies: bh-campaign:32,33, trace-top-peck:16

### 37. Fourth coefficient and corank counts

Status: proved/agent (formulas), open (general fourth inequality)

Statement: In Claim 30's setting let D count ideals whose quotient has
four indecomposable torsionless types, m count nonloop arrows, F,G count
unordered arrow pairs sharing head or tail without and with a loop,
respectively, and U,V count uniserial length-three types with unequal
outer factors or equal outer factors different from the middle,
respectively. Then a₄ = D + m(v−2) + 3F + 2G + 2U + V. For every
representation-finite Artin algebra the number of closed complements
omitting precisely X among nonprojectives and t projectives equals the
number of t-subsets of simple types meeting every residual top support
of x in X after dividing by the trace of all nonprojectives outside X.

Evidence:

- [Exact difference and remaining sign comparison (4)](notes/2026-12-31-183756-fourth-rank-difference-and-top-supports.md)

Dependencies: op-invariance:7, bh-campaign:29,30
