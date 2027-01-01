# Durable claims: wide-sperner

## Canonical claim packages

Identifiers are current consecutive catalog coordinates. Historical notes and
ledger-row citations retain the numbering of their own checkpoint.

### 1. Wide ranks are the symmetric unimodal g-complex h-vector

Status: proved/literature

Statement: For every tau-tilting finite finite-dimensional algebra `A` over a field, the number `w_j` of rank-`j` wide subcategories equals the number of size-`j` semibricks and the h-number `h_j` of its flag simplicial g-sphere. With `n=#simples(A)`, `w_j=w_(n-j)` and `(w_0,...,w_n)` is unimodal.

Evidence:
- Aoki--Higashitani--Iyama--Kase--Mizuno, *Fans and polytopes in tilting theory I: Foundations*, arXiv:2203.15213v4, source `references/items/arxiv/2203.15213v4/source/arxiv-source.tex`, lines 1264--1282, 1329--1374, 1552--1559 and 1592--1603; exact hypothesis and rank-convention audit in [`2026-09-05-115905-endpoint-matching-and-all-demand-routing.md`](notes/2026-09-05-115905-endpoint-matching-and-all-demand-routing.md), section 7.

Dependencies: None.

### 2. NC(W) strongly Sperner (Simion–Ullman; Mühle 1509

Status: unverified (owner identifies as known literature; exact source audit deferred to a resumed P28 wide-Sperner program)

Statement: NC(W) strongly Sperner (Simion–Ullman; Mühle 1509.06942); Ψ(W) type A has SBD (Petersen 1108.5761); g-fan of Π(W) = Coxeter fan (AHIKM)

Evidence:
- archive/2026-07-11-structural-reset/agents/wide-sperner-status.md §2

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 3. Ψ(D₄) (192 elts, Whitney [1,44,102,44,1]) FAILS normalized matching between ranks 2–3

Status: verified-computationally (full 192-elt poset; run twice independently — pre-thread session + the 07-02 re-verification, certificate extracted; the S₃/S₄/B₃ pass claim rests on the pre-thread runs recorded in the status doc only)

Statement: Ψ(D₄) (192 elts, Whitney [1,44,102,44,1]) FAILS normalized matching between ranks 2–3: maxflow 4326 < 4488; min-cut certificate \|A\|=57, \|N(A)\|=23 (102·23 = 2346 < 44·57 = 2508); all other adjacent pairs pass; Ψ(S₃)/Ψ(S₄)/Ψ(B₃) pass NMP everywhere

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-02-0901-wide-d4-shard-nmp.md; results/wide_d4_shard_nmp.md; data/wide_d4_shard_nmp.json; archive/2026-07-11-structural-reset/scripts/python/wide_d4_shard_nmp.py; archive/2026-07-11-structural-reset/agents/wide-sperner-status.md §2 (S₃/S₄/B₃)

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 4. Explicit SBDs, exactly verified

Status: verified-computationally (six exact SBDs; full 14,400-element `H4` strong-Sperner certificate)

Statement: Explicit SBDs, exactly verified: `Psi(A3)=B3+8B1`, `Psi(B3)=B3+20B1`, `Psi(D4)=B4+40B2+16B0`, `Psi(H3)=B3+56B1`, `Psi(B4)=B4+72B2+80B0`, and `Psi(F4)=B4+232B2+208B0`.  `Psi(H4)` is strongly Sperner by exact certified linkages/`d_k`, but its SBD status remains undecided after the earlier ILP timeout.

Evidence:
- archived SBD notes/artifacts; `2026-07-11-2055-claude-psi-h4-strongly-sperner.md`; paired `shard_strong_sperner_h4` artifacts

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 5. P1: semibricks split uniquely into a core plus free outside-support simples, giving induced Boolean fibers

Status: proved/agent; independently reproved: codex 2026-07-11

Statement: P1: semibricks split uniquely into a core plus free outside-support simples, giving induced Boolean fibers and `w_A(t)=sum_C t^{rk C}(1+t)^{n-card(supp C)}`.  P2: for each support `F`, the core polynomial is palindromic about `card(F)/2`.

Evidence:
- archived P1/P2 sources; `2026-07-11-2324-codex-core-defect-and-rank4-flow.md` section 1

Dependencies: 1 (rank symmetry for idempotent quotients in P2).

### 6. Lattice-theoretic P1/P2 holds for finite semidistributive lattices with support data (S1)--(S4), including

Status: proved/agent; verified-computationally on `Psi(F4)` and `Psi(H4)`

Statement: Lattice-theoretic P1/P2 holds for finite semidistributive lattices with support data (S1)--(S4), including torsion lattices and finite Coxeter weak orders.  For wide categories, the induced-Boolean order statement has the direct module proof in ID 5 rather than following from the abstract counting theorem alone.

Evidence:
- archived lattice P1/P2 theorem; `2026-07-11-2324-codex-core-defect-and-rank4-flow.md`

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 7. S₄ Lefschetz gauge NO-GO

Status: proved/agent (computer-assisted, exact arithmetic)

Statement: S₄ Lefschetz gauge NO-GO: no ample ω on X_{S₄} admits a weak-order-triangular shard-order-raising gauge; obstruction = explicit cubic F(z) > 0 on the ample cone (exact rational + Gröbner; script re-runs the whole decision)

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-02-1415-s4-gauge-infeasibility-theorem.md; results/wide_s4_gauge_feasibility.md; archive/2026-07-11-structural-reset/scripts/python/wide_s4_gauge_feasibility.py

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 8. n=3 matching criterion

Status: proved/agent

Statement: n=3 matching criterion: wide(Λ) strongly Sperner ⟺ atom–coatom graph G(Λ) has a perfect matching; SBD ⟸ perfect matching in subgraph G′

Evidence:
- archive/2026-07-11-structural-reset/agents/wide-sperner-status.md §4

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 9. rad²-zero n=3 THEOREM

Status: proved/agent (second derivation by dimension induction — same agent lineage same day, NOT an independent second agent: archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2152-residue-exclusions.md §3)

Statement: rad²-zero n=3 THEOREM: every rad²-zero 3-simple τ-tf Λ has an explicit canonical perfect matching ⇒ Peck ⇒ strongly Sperner, plus SBD; τ-tf ⟺ no parallel arrows (n=3)

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-02-1115-rad2zero-n3-sperner-theorem.md

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 10. kAn/rad² (all n)

Status: proved/agent

Statement: kA_n/rad² (all n): canonical SBD; γ = path matching polynomial ⇒ w real-rooted; w_k Delannoy, totals Pell; cyclic case same

Evidence:
- archive/2026-07-11-structural-reset/agents/wide-sperner-status.md §4 Corollary 3
- Additional precise all-field path/cycle proof: [audited correspondence](../enomoto-questions/notes/2026-09-12-213900-wide-poset-and-relative-finiteness-boundaries.md#eno-033).

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 11. Transfer toolkit, all proved

Status: proved/agent; layer symmetry also verified-computationally (3530/3530 monomial + 393/393 binomial steps)

Statement: Transfer toolkit, all proved: exact edges (G(Λ)\|old×old = G(Λ/I)); layer symmetry (#new bricks = #new coatoms); layer-Hall reduction; owners-deep; feet-deep; fork-cluster theorem; Ext-multiplicity-freeness (τ-tf over INFINITE fields — hypothesis in the source)

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2103-transfer-lemma-progress.md; -2126-owners-deep-theorem.md; -2140-layer-hall-reduction.md; -2228-cluster-theorem-n3-close.md; layer symmetry proved: archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2058-ideal-step-transfer.md §1; Ext-mult-freeness: archive/2026-07-11-structural-reset/agents/codex/2026-07-02-1204-front-alpha-reduction-and-laws.md

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 12. CONDITIONAL n=3 THEOREM

Status: proved/agent

Statement: CONDITIONAL n=3 THEOREM: wide(Λ) matching-Peck for every τ-tf 3-simple Λ with a 1-dim socle ideal chain whose steps each satisfy Hall(H) or are arrow-steps satisfying (H*); Hall(H) unconditional at rad²-zero steps

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2228-cluster-theorem-n3-close.md

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 13. Zoo-level truth 100%

Status: verified-computationally (those 3011 checked cases, of which 2780 on the OWNER'S applet; generated sweeps, NOT a certified-exhaustive 3-simple τ-tf database; caveat: the 231-case string sweep ran on the later-banned FDB fork and its dataset is owner-flagged SUSPECT — CODEX.md entry 189: do not build on it without re-verification; the trusted FD-backend sweep independently checked 231 generated-monomial cases with 0 failures, but identity with the fork's 231 algebras is unverified; the real-rooted/γ-positive columns are vacuous at n=3 — see row 24)

Statement: Zoo-level truth 100%: perfect matching + core identity + real-rootedness + γ-positivity in ALL checked 3-simple rep-finite cases: 231 string-sweep + 284 FD-backend + 2375 long-relation (1808 long-monomial + 562 long-binomial + 5 fd_examples) + 121 truncated-monomial; zero failures

Evidence:
- results/wide_3simple_string_matching_sweep.md, results/wide_3simple_fd_backend_matching.md, results/wide_3simple_fd_long_relation_matching.md, results/wide_3simple_fd_truncated_monomial_matching.md + data/wide_3simple_*.json; reproduction: archive/2026-07-11-structural-reset/agents/codex/2026-07-02-1031-wide-task2-handoff.md

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 14. Transfer empirics (FD zoo

Status: verified-computationally (that scope)

Statement: Transfer empirics (FD zoo: 2053 monomial algebras, 3530 maximal-path socle steps): Hall(H) at 3387/3530; all 143 failures theft-resolved, depth ≤ 9 edges; every stranded atom a 3-dim fork; failure mode = fork contention (β₀); α₀ never occurs

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2218-transfer-hunt-session1.md; -2228-cluster-theorem-n3-close.md; archive/2026-07-11-structural-reset/scripts/python/theft_anatomy.py

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 15. THEOREM L0 (monomial n=3)

Status: proved/agent; 605 applet End-certifications, zero exceptions

Statement: THEOREM L0 (monomial n=3): over brick-finite monomial 3-simple algebras, no brick walk has an interior maximal-arrow letter (n=3 used exactly once; may fail n ≥ 4)

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-08-0900-L0-theorem.md; patch: archive/2026-07-11-structural-reset/agents/codex/2026-07-08-1500-band-lemma.md §3

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 16. One-peak band-brick lemma, final form (h1)–(h4) ⇒ band bricks ⇒ brick-infinite ⇒ not τ-tf

Status: proved/agent (corrects the flawed memo-198-form step (i))

Statement: One-peak band-brick lemma, final form (h1)–(h4) ⇒ band bricks ⇒ brick-infinite ⇒ not τ-tf

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-08-1500-band-lemma.md §2

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 17. THEOREM L2 (tail dichotomy; shape I by op-duality; hermit hypothesis not needed)

Status: proved/agent (a),(b),(c1),(c3); open ((c2),(c4) residue)

Statement: THEOREM L2 (tail dichotomy; shape I by op-duality; hermit hypothesis not needed): 0→K→M→U_a→0; either supp K = {u}, M ∈ μ(U_a), or K a brick, {U_a,K} semibrick, M in that deep new coatom. Hom-vanishing both ways proved; K-brickness: (c1),(c3) proved; (c2),(c4) open for GENERAL monomial (never observed: 0/90 non-brick tails)

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-08-1200-L2-proof.md; -1500-band-lemma.md §4; -1800-ext-pushout.md

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 18. (H) empirics

Status: verified-computationally (2053 monomial algebras/1782 arrow steps + 442 binomial/393 steps)

Statement: (H*) empirics: 180/180 monomial long new hermits (pair-level) + 96/96 binomial = 276/276; bonus laws: all length-≥4 new bricks at arrow steps are hermits; shapes 90/90, tails 45/45

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-08-0000-hstar-mechanism.md; -0300-nonmono-clean-L0.md; archive/2026-07-11-structural-reset/scripts/python/hstar_reconnaissance.py

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 19. Binomial socle steps obey the laws

Status: verified-computationally (that scope)

Statement: Binomial socle steps obey the laws: layer symmetry 393/393; Hall(H) 358/393, all 35 failures arrow-step fork-contention (theft-resolvability UNVERIFIED there). Caveats: 122/564 applet rejections unanalyzed; only path-class socle lines tested

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-08-0300-nonmono-clean-L0.md; archive/2026-07-11-structural-reset/scripts/python/nonmonomial_hstar_sweep_applet.py

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 20. An outfork SBD respecting its quotient partition

Status: proved/agent

Statement: Over every field, the algebra `A=k(1->2->{3,4})/(paths of length two)` has an SBD `B_4 disjoint-union 4 B_2` which respects the partition by whether a wide's simple objects are annihilated by the arrow ideal `I=(2->4)`. Its quotient part has an SBD `B_4 disjoint-union 2 B_2`, and the complementary part has an SBD `2 B_2`. No SBD using only intervals of the semibrick face poset exists: extension containments are necessary. The archived report does not refute SBD transfer for the natural quotient partition.

Evidence:
- [`2026-09-26-135330-quotient-partition-correction.md`](notes/2026-09-26-135330-quotient-partition-correction.md), Sections 1--3, with an explicit all-field decomposition and the source audit of the archived computation.

Dependencies: None.

### 21. Prop B: ddeg(W) = #bricks of the τ-perpendicular algebra (all n); dual udeg statement FAILS in Ψ(D₄); wide(Λ)

Status: proved/agent (Prop B, Lemma 4); refuted (dual — recorded only in the status doc's pre-thread session facts; no standalone counterexample memo/certificate file exists)

Statement: Prop B: ddeg(W) = #bricks of the τ-perpendicular algebra (all n); dual udeg statement FAILS in Ψ(D₄); wide(Λ) not self-dual; κ anti-incidence Lemma 4

Evidence:
- archive/2026-07-11-structural-reset/agents/wide-sperner-status.md §2, §4

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 22. W1--W4 package

Status: refuted (W2); proved/agent (W1, W3, W4 and the stronger upper-interval obstruction)

Statement: Even for representation-finite algebras over `C`, upper intervals of `wide(A)` need not be rank-symmetric and therefore need not be wide lattices of any tau-tilting finite algebra. This also refutes W2's proposed realization by tau-perpendicular algebras. For brick-finite algebras the full Möbius number is `(−1)^n` times the number of P1 cores (W1), and every interval has Möbius sign coherence (W3). W4 complementedness via the canonical 2-SMC complement is proved; its dynamics are the BTZ/Ringel kappa-epsilon circle.

Evidence:
- archived W2/literature/Mobius notes and scripts cited in the seeded ledger; status doc section 4
- [W1 and W3 from the sincere semibrick formula](notes/2026-12-22-231109-counting-overcategories-by-the-semibrick-link.md#the-older-möbius-questions).
- [`2026-09-26-124902-serre-corners-and-boolean-fibers.md`](notes/2026-09-26-124902-serre-corners-and-boolean-fibers.md), Section 5, and the [commutative-square certificate](../../results/wide-sperner/serre_corner_boundary.md) for the stronger upper-interval obstruction.

Dependencies: 5 and brick-semibrick-bicompact:140 for W1/W3. See the cited evidence for W2/W4.

### 23. Direction B

Status: proved/agent (decomposition, palindromicity); open ((A),(B))

Statement: Direction B: anchored decomposition c_[n] = Σ_ρ (1+t)^{n−\|ρ\|}Λ_ρ over mixed sign-faces; every Λ_ρ palindromic ⇒ γ_j(c) = Σ_ρ γ_j(Λ_ρ); (Λγ) ⟺ (A) Athanasiadis-flag instance + (B) link bound; at n=4, (A) alone settles (γ)

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2033-anchored-local-h-theorem.md; -2235-d4-gamma-reduction.md; archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0624-lambda-palindromicity-gamma-structure.md

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 24. (γ) γ-positivity and (ρ) real-rootedness of wΛ(t) for all τ-tf Λ

Status: open

Statement: (γ) γ-positivity and (ρ) real-rootedness of w_Λ(t) for all τ-tf Λ: open. n=3 "100%" sweep columns are VACUOUS ((1,b,b,1) always passes); preprojective family known (W-Eulerian); live falsification frontier = non-hereditary non-preprojective n ≥ 4

Evidence:
- archive/2026-07-11-structural-reset/agents/wide-sperner-status.md §6 + §9 caveat

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 25. Framework draft

Status: parked (scope caveat preserved)

Statement: **Framework draft.**  `archive/2026-07-11-structural-reset/paper/main.tex` compiles and is retained only as a structured memo; do not polish it without owner involvement.  Caveat: the literal owner feedback named two other drafts, so applying the generalized paper-freeze to this unreviewed draft is an inference from the durable calibration, not a direct owner order naming this file.

Evidence:
- archived framework draft; owner-feedback memo; status doc section 9; CODEX entries 144, 202, 208

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 26. EXCHANGE-RULE PROBLEM

Status: parked (owner-facing, handed to owner 2026-07-09)

Statement: The archived Exchange-Rule Problem asks for local surgery producing an SBD of `wide(A)` from an SBD of `wide(A/I)` and layer data, with the intended dimension induction toward Peckness in the recorded special-biserial scope. It remains owner-excluded as a campaign route. Extension containments are necessary in the outfork, but that example does not force recutting across the quotient boundary. Separate pure layer-Hall failures remain recorded in claim 14.

Evidence:
- archive/2026-07-11-structural-reset/agents/wide-sperner-status.md §10.3; archive/2026-07-11-structural-reset/agents/codex/2026-07-09-0400-sbd-transfer-recon.md; CODEX.md entries 207–208
- [`2026-09-26-135330-quotient-partition-correction.md`](notes/2026-09-26-135330-quotient-partition-correction.md), Sections 1--3, corrects the purported obstruction to preserving the quotient partition.

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 27. Rest-fixed SBD conjecture

Status: open (conjecture; verified-computationally on the six named posets)

Statement: Rest-fixed SBD conjecture: every CLO (all Ψ(W), all wide(Λ)) admits an SBD whose block edges are rest-fixed CJR moves — (T1) add a joinand, (T2) subdivide a joinand (module side: peeling SES). Petersen's valley-hops ARE rest-fixed (validated on S₄: 12 T1 + 8 T2); further verified on A₃, B₃, H₃ (perfect matchings) and D₄, F₄ (ILP)

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-02-1856-rest-fixed-sbd-conjecture.md; archive/2026-07-11-structural-reset/agents/codex/2026-07-02-1908-forcing-order-foundations.md

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 28. Legacy n=3 structural package

Status: mixed: proved/agent in the exact subscopes; open finite string residue; verified-computationally kappa input

Statement: **Legacy n=3 structural package.**  The coatom census, no-fulls SBD theorem, trapping/escape statements, and loop-free coatom-local degree formula are proved in their stated scopes; looped examples reach degree 5--6.  Twin Exclusion is proved for radical-square-zero and only mechanism-proved modulo finite string casework, despite later summaries overstating it.  Abstract kappa-transplant uses an unproved kappa-canonicity input verified with 0/2,965 mismatches.  This package is now owner-excluded from the active campaign.

Evidence:
- `archive/2026-07-11-structural-reset/agents/wide-sperner-status.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-02-1204-front-alpha-reduction-and-laws.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-02-1252-coatom-local-classification.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-02-1447-string-twin-exclusion-mechanism.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-02-1945-kappa-transplant-theorem.md`; `archive/2026-07-11-structural-reset/scripts/python/kappa_validate.py`

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 29. MAIN CONJECTURE (owner-corrected scope)

Status: open

Statement: For every representation-finite finite-dimensional algebra `A` over one fixed field, initially `C`, the inclusion poset `wide(A)`, ranked by the number of simple objects, is strongly Sperner, equivalently Peck. The renewed positive campaign retains the previously authorized field flexibility; its scope and exclusions are recorded in the mandate.

Evidence:
- `2026-07-11-1905-claude-campaign-mandate.md`; `2026-07-11-2025-claude-scope-correction-rep-finite.md`; `2026-07-11-2327-codex-field-flexible-campaign-correction.md`
- [`2026-09-26-094418-positive-campaign-mandate.md`](notes/2026-09-26-094418-positive-campaign-mandate.md).

Dependencies: 1 for the equivalence with Peckness.

### 30. Bounded resolution-search package

Status: verified-computationally, exactly the named corpora/presentations; bounded evidence only

Statement: **Bounded resolution-search package.**  Exact independent Sperner checks pass on all 654 four-simple and 183 five-simple cases in the existing certified string corpus; all 654 rank-four and 183 rank-five cases also have verified SCD certificates.  The stated GF(2) Dynkin-quotient family passes 122/122, and the complete one-arrow six-vertex extension family of five selected high-risk bases passes 49/49 symmetric-linkage tests.  Three target-class cases fail normalized matching but still have SCDs.

Evidence:
- `2026-07-11-2318-codex-n45-exact-sperner-census.md`; `2026-07-11-2334-codex-qpa-dynkin-quotient-sweep.md` plus runtime correction; `2026-07-11-2324-codex-core-defect-and-rank4-flow.md`; `2026-07-11-2353-codex-rank5-scd-exact-cover.md`; `2026-07-12-0010-codex-n6-risk-one-arrow-linkages.md`

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 31. Boolean-core defect package

Status: proved/agent

Statement: **Boolean-core defect package.**  For any poset partitioned into P1 Boolean fibers, the exact `k`-defect `Delta_k=sum_C beta_k(m(C))-S_k(w)` is nonnegative; `Delta_k=0` makes fiberwise SCDs a `k`-Sperner certificate, while any local recutting must gain the exact missing chain profit.  P1/P2 data alone do not imply Sperner, as shown by an explicit 12-element bounded graded lattice; an unrestricted demand to gain all `Delta_k` is target-equivalent.

Evidence:
- `2026-07-11-2324-codex-core-defect-and-rank4-flow.md` sections 2--4

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 32. Symmetric linkage, endpoint Hall, and Sperner certificates

Status: proved/agent (Stanley criterion exact-source checked for the agent proof)

Statement: A finite rank-symmetric graded poset is Peck iff, independently for every `i<n/2`, it has `|P_i|` vertex-disjoint saturated chains from `P_i` to `P_(n-i)`. For `wide(A)` with `A` tau-tilting finite, this is equivalent to a perfect matching in each symmetric-rank comparability graph. In the rank-unimodal case, a deficient linkage min-cut of size `f_i<|P_i|` yields a union of `n-2i` antichains exceeding the strong-Sperner bound by `|P_i|-f_i`.

Evidence:
- `2026-07-11-2348-codex-symmetric-linkage-peck-criterion.md`; active-fiber correction `2026-07-11-2350-codex-linkage-sign-correction.md`; `2026-07-12-0029-codex-linkage-cut-antichain-certificate.md`; [`2026-09-05-115905-endpoint-matching-and-all-demand-routing.md`](notes/2026-09-05-115905-endpoint-matching-and-all-demand-routing.md), section 7.

Dependencies: 1 and 33 for the wide-lattice endpoint-Hall formulation.

### 33. Wide interval thickness and all-demand saturated routing

Status: proved/agent (codex; inherited interval and fixed-pair results retain their recorded agent provenance)

Statement: In any finite graded lattice whose rank-two intervals have at least two middle elements, for arbitrary subsets of two distinct ranks, maximum comparability-matching size equals maximum vertex-disjoint saturated-chain count; the targets may be re-paired. Every tau-tilting finite `wide(A)` satisfies these hypotheses over arbitrary fields, and tau-exceptional mutations connect its saturated chains within each interval. The stronger fixed-pair assertion holds for at most five feasible pairs; target permutation is essential in general.

Evidence:
- [`2026-09-05-115905-endpoint-matching-and-all-demand-routing.md`](notes/2026-09-05-115905-endpoint-matching-and-all-demand-routing.md), sections 2--6: self-contained all-demand proof adapted from Bastide--Groenland--Jacob--Johnston's Lehman--Ron argument, with Logan--Shahriari literature provenance.
- `2026-07-12-0022-codex-tau-mutation-uncrossing.md`; wording correction `2026-07-12-0031-codex-interval-flip-wording-correction.md`; `2026-07-12-0028-codex-linear-window-four-path.md`; `2026-07-12-0048-codex-two-sided-lock-and-five-path.md` (interval connectivity and fixed-pair results).

Dependencies: None.

### 34. K{2,3} lock and exchange package

Status: proved/agent (realization, forced-z, exchange); verified-computationally (33,730 lock configurations and exact witness/corpus scopes)

Statement: **`K_{2,3}` lock and exchange package.**  The first six-window frozen insertion lock occurs in `wide(k(A2 disjoint-union A2))=M3 x M3` and in a lower interval of connected hereditary `A5`; it is pervasive in the stored n=4,5 corpus, so frozen-rank insertion is not universal.  Every such lock forces six distinct mixed `z` elements, and one available `z` gives a target-re-matching escape. This is an obstruction to fixed-pair insertion, compatible with ID 33's all-demand routing after re-pairing.

Evidence:
- `2026-07-13-0940-claude-k23-lock-realized.md`; `2026-07-13-1050-claude-k23-forced-z-escape.md`; `2026-07-13-1230-claude-six-path-theorem.md`; paired lock artifacts

Dependencies: None.

### 35. Rank-local core rigidity

Status: proved/agent; verified-computationally only for the stated FS/R2E local packet scopes (not a global routing theorem)

Statement: **Rank-local core rigidity.**  P1 identifies the exact rank-one/corank-one endpoint fibers and their supportwise balanced residual sets.  Every non-full brick has a collision-free T1 launch.  A full-support wide is the top of its core fiber, so a path above it never revisits a core fiber; a full rank-one symmetric path uses exactly `n-3` distinct intermediate core fibers.  Direct P2/SMC two-fiber routing has a rank gap and cannot supply the missing global cut bound.

Evidence:
- `2026-07-11-2356-codex-rankone-residual-no-mirror.md`; `2026-07-12-0035-codex-residual-linkage-packets.md`; durability correction `2026-07-12-0051-codex-residual-packet-durability-correction.md`

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 36. Low-rank SCD criteria

Status: proved/agent (criteria); verified-computationally (654 rank-four and 183 rank-five corpus certificates)

Statement: **Low-rank SCD criteria.**  A bounded rank-four poset with Whitney vector `(1,a,b,a,1)` has an SCD exactly when `a` disjoint rank-1--rank-3 saturated paths cover the outer ranks.  In rank five `(1,a,b,b,a,1)`, SCD is equivalent to a perfect middle matching with `a` marked edges admitting disjoint outer extensions.  These compatibility demands are stronger than the independent linkages needed for Peckness.

Evidence:
- `2026-07-11-2324-codex-core-defect-and-rank4-flow.md`; `2026-07-11-2353-codex-rank5-scd-exact-cover.md`; paired certificates

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 37. g-complex multiplication and its product obstruction

Status: proved/agent (basis, A3, generic no-go, product and nef obstructions, Newton endpoint obstruction and its all-field input, circularity); verified-computationally (original A4/outfork spaces over Q; dual-basis spaces for the specified F_2 outfork and preprojective A4 fans over Q; Newton-basis support space on the frozen outfork fan over Q)

Statement: The g-complex Artinian reduction has a wide-indexed shelling restriction basis. Its natural g-vector reduction admits cover-supported strong Lefschetz multiplication for hereditary A3/A4. On the 32-wide outfork, every endpoint-supported square `H_1 -> H_3` of a linear class is singular; a generic l.s.o.p. has no nonzero cover-supported linear multiplier. Adding an isolated simple rules out separate degreewise endpoint multipliers in the natural reduction and original restriction basis. In the perpendicular-labelled Poincare-dual gen-minimal monomial basis, the specified outfork fan admits a supported non-nef Lefschetz class but no supported nef one; the specified preprojective A4 fan has no nonzero supported linear multiplier. Its product with the field rules out separate endpoint multipliers in that dual product basis. In the Newton-product basis, every supported linear class on the outfork has square rank at most six from degree one to degree three (both dimension eight) and fourth power zero; the outfork times the field also excludes separate endpoint multipliers. This Newton obstruction applies to the outfork over every field. Arbitrary graded basis changes remain equivalent to Peckness.

Evidence:
- `2026-07-11-2358-codex-gcomplex-shelling-lefschetz-obstruction.md`; paired exact artifacts.
- [`2026-09-05-115905-endpoint-matching-and-all-demand-routing.md`](notes/2026-09-05-115905-endpoint-matching-and-all-demand-routing.md), section 8; `experiments/wide-sperner/endpoint_face_ring_probe.py`; `data/wide-sperner/endpoint_face_ring_v1.json`.
- [`2026-09-26-105452-dual-perpendicular-basis-obstruction.md`](notes/2026-09-26-105452-dual-perpendicular-basis-obstruction.md); [dual-basis certificate manifest](../../results/wide-sperner/dual_perpendicular_basis.md).
- [`2026-09-26-155353-newton-basis-multiplication-obstruction.md`](notes/2026-09-26-155353-newton-basis-multiplication-obstruction.md); [Newton-basis certificate manifest](../../results/wide-sperner/newton_basis_support.md).

Dependencies: 40 for the gen-minimal perpendicular encoding; 42 for the Newton-product basis.

### 38. Simple partners and failed high-rank SMC lift

Status: proved/agent (partner formula and no-mirror theorem); refuted (naive SMC lift); verified-computationally in the stated n=4,5 corpus

Statement: **Simple partners and failed high-rank SMC lift.**  For every non-simple brick, the number of ambient-simple partners is `n-card(top-supp(B) union soc-supp(B))`.  The naive n>=4 rule that a stuck deviant core has a simple-free `phi`- or `phi^{-1}`-mate is false in 1,164 stored witnesses; more strongly, a stuck core is incomparable with every element of its nonzero SMC-mirror fiber.

Evidence:
- `2026-07-12-0230-claude-n45-census-smc-law-refuted.md`; `2026-07-11-2320-codex-smc-mirror-order-obstruction.md`; `2026-07-11-2335-codex-third-fiber-defect-corollary.md`

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 39. Archived n=3 SMC/E2-prime residue

Status: mixed: proved/agent (reduction lemmas and partial cases); verified-computationally only in recorded scopes; open (general E2-prime and residues); parked as campaign route

Statement: **Archived n=3 SMC/E2-prime residue.**  The n=3 matching assembly reduces through the proved Ext membership criterion E1/E1' to E2-prime plus two assignment/incidence residues; E2-prime is proved in hereditary, adjacent-arrow, and projective/injective cases and has a monomial Hom-space criterion, but remains open generally.  This package is preserved as mathematics and is not an active campaign route under the owner mandate.

Evidence:
- `2026-07-12-0040-claude-smc-reduction-theorem-e.md`; `2026-07-12-0140-claude-e2prime-partial-proofs.md`; owner exclusions in mandate/STEERING

Dependencies: Not separately enumerated in this legacy entry; consult the cited evidence.

### 40. Two-sided shadow expansion and a rank-size criterion

Status: proved/agent

Statement: Let `A` be tau-tilting finite over any field, with `n` simples. For families `X` of rank-`p` wides and `Y` of rank-`q` wides, `0<p<q<n`, their upper and lower containment neighborhoods satisfy `|N_q^+(X)|>=K_(n-p,n-q)(|X|)` and `|N_p^-(Y)|>=K_(q,p)(|Y|)`, where `K_(a,b)(t)` is the Kruskal--Katona minimum size of the `b`-shadow of `t` distinct `a`-sets. Put `H(n,i)=sum_(r=0)^i C(n-2r,i-r)`. For `0<i<n/2`, families of size at most `H(n,i)` satisfy complementary-rank Hall on both sides; `w_i<=2H(n,i)` guarantees a perfect matching. If all these rank-size bounds hold, `wide(A)` is strongly Sperner. In particular at most `2n+2` bricks guarantees the rank-one/corank-one matching.

Evidence:
- [`2026-09-26-100011-two-sided-shadow-bounds.md`](notes/2026-09-26-100011-two-sided-shadow-bounds.md), Sections 1--6, including the exact literature inputs and the first deficient unrestricted shadow size.

Dependencies: 1 for rank symmetry; 32--33 for the strong-Sperner consequence.

### 41. A specified raising operator and product closure

Status: proved/agent (support and product closure); refuted (universal strong Lefschetz, over every field)

Statement: For tau-tilting finite `A`, use the encodings `S(W)` and `G(W)` from claim 40 and define `L_c[V,U]=[G(V) proper-subset G(U)]+c[S(U) proper-subset S(V)]` on adjacent ranks of `Q wide(A)`, for fixed `c in Q`. This operator is cover-supported; if all `L_c^(n-2i):V_i -> V_(n-i)` are isomorphisms, then `wide(A)` is strongly Sperner. Under the canonical product identification, `L_c(A x B)=L_c(A) tensor 1+1 tensor L_c(B)`, so the Lefschetz locus for fixed `c` is closed under finite direct products. Universal strong Lefschetz for `L_c` is false over every field `k`: on the 5-vertex 3-diamond poset incidence algebra `A_(3d)` (representation-directed, 22 bricks), `L_c: wide_2 -> wide_3` has rank `76 < 77` over `Q(c)`.

Evidence:
- [`2026-09-26-103230-two-shadow-raising-operator.md`](notes/2026-09-26-103230-two-shadow-raising-operator.md), Sections 1--3.
- [`2026-11-22-081900-aut-invariant-nogo-and-o2-o6-refutation.md`](notes/2026-11-22-081900-aut-invariant-nogo-and-o2-o6-refutation.md), Corollary 2; [QPA/symbolic certificate manifest](../../results/wide-sperner/refutations_aut_o5_pnew.md).

Dependencies: 40 for the categorical encodings; 1 and 32--33 for the strong-Sperner consequence; 51 for the general symmetry obstruction.

### 42. Newton bases and Hall for subquotient-closed families

Status: proved/agent

Statement: Let `A` be tau-tilting finite over `C`. In the integral g-fan Chow ring, `m_W=product_(M in G(W)) x_M` and `z_W=product_(B in S(W)) z_B`, where `z_B` is the brick Newton-polytope divisor, are bases in degrees `n-rk W` and `rk W`. Their equal-rank pairing is nonnegative and unitriangular for the order `U<=_sq V` defined by a bijection from `S(U)` to `S(V)` matching every source brick to an ambient subquotient of its target. In the rational presentation by the `z_B`, the initial ideal for weights `length_A(B)` is generated by squares and products of distinct non-Hom-orthogonal bricks. For `0<=p<=q<=n-p`, every rank-`p` family downward closed under `<=_sq` has at least its own cardinality of containing rank-`q` wides. There is no bound on the size of such a family.

Evidence:
- [`2026-09-26-113717-newton-bases-and-subquotient-hall.md`](notes/2026-09-26-113717-newton-bases-and-subquotient-hall.md), Sections 1--5; Section 6 also excludes arbitrary size-preserving neighborhood compression to the closed families.

Dependencies: 40 for the perpendicular-generator encoding; 1 for the h-vector/semibrick counts.

### 43. Filtered Newton restrictions and their gluing obstruction

Status: proved/agent

Statement: For tau-tilting finite `A` over `C`, every toric restriction from its g-fan Chow ring to the ring of a wide reduction `W` is a strict filtered surjection for the Newton filtration weighted by ambient composition length. Its associated graded map fixes brick variables in `W` and kills the others; these graded projections compose under wide inclusions. The ungraded restriction maps cannot in general be selected to compose on the wide-inclusion poset, and associated grading need not commute with intersections of their kernels, already for two uniquely represented coatoms of the representation-finite outfork `kQ/(ab,ac)`, over every field. Thus individual strictness does not supply the simultaneous kernel formula that would imply endpoint Hall.

Evidence:
- [`2026-09-26-121200-filtered-newton-restrictions.md`](notes/2026-09-26-121200-filtered-newton-restrictions.md), Sections 1--4; the [rational QPA certificate manifest](../../results/wide-sperner/newton_restriction_kernels.md) separately records its finite verification scope.

Dependencies: 42 for the Newton basis and filtration; 40 for uniqueness of the defining rays in the obstruction.

### 44. Serre corners and Boolean fibers from tops and socles

Status: proved/agent

Statement: Let `A` be representation-finite over a field, with `n` ambient simples. For an idempotent `e` retaining a subset `E` of these simples, the upper interval above `Filt{S_i:i not in E}` is order-isomorphic to `wide(eAe)`, with rank shift `n-|E|`; the corresponding semibrick link is the semibrick complex of `eAe`. For a semibrick `C` containing no ambient simple, let `H(C)` be the simple classes occurring in its members' tops or socles, `h=|H(C)|`, and `r=|C|`. Adjoining arbitrary ambient simples outside `H(C)` partitions `wide(A)` into induced Boolean lattices of ranks `r,...,r+n-h`, coarsening P1. Fixing the top and socle supports separately to disjoint `P,N` gives the local h-polynomial of the corresponding orthant of the corner on `P union N`, symmetric and unimodal about `(|P|+|N|)/2`. A rank-`p` family with `h<=2r` for every member's non-simple part satisfies Hall toward rank `n-p`, for `p<n/2`; the dual statement holds for target families with `h>=2r`. If every nonsimple brick has at most two distinct simple classes in its top and socle, this partition is a symmetric Boolean decomposition and `wide(A)` is strongly Sperner.

Evidence:
- [`2026-09-26-124902-serre-corners-and-boolean-fibers.md`](notes/2026-09-26-124902-serre-corners-and-boolean-fibers.md), Sections 1--4, including the explicit general matching-deficit bound.
- [Local h-vectors for fixed top and socle supports](notes/2026-12-22-225335-top-and-socle-supports-as-local-h-vectors.md).

Dependencies: 1 for rank symmetry of the corner algebras; 38 for the top/socle simple-partner characterization.

### 45. Projective-injective deletion preserves the positive induction

Status: proved/agent

Statement: Let `A` be basic representation-finite over any field, and let `P=e_i A` be nonsimple indecomposable projective-injective. The right socle `I=soc(P)` is a two-sided ideal, and `B=A/I` has precisely the indecomposables other than `P`. If `P` is not a brick, `wide(B)` and `wide(A)` are rank-preservingly order-isomorphic. If `P` is a brick with socle `S_j`, then `i!=j`; writing `C=A/A(e_i+e_j)A`, the wides whose simple sets omit or contain `P` form two induced subposets isomorphic to `wide(B)` and `wide(C)`, with rank shifts zero and one. Thus `w_A(t)=w_B(t)+t w_C(t)`, and strong Sperner, SCD, or SBD transfers from both smaller posets. A dimension-minimal basic counterexample to wide-Sperner over a fixed field is connected and has no projective-injective modules.

Evidence:
- [`2026-09-26-132006-projective-injective-rejection.md`](notes/2026-09-26-132006-projective-injective-rejection.md), Sections 1--5; Section 6 proves strong Sperner for the commutative square over every field.

Dependencies: 1 for rank symmetry and unimodality; 32 and 41 for product closure in the minimal-counterexample reduction. The application in Section 6 also uses 40.

### 46. Radical quotients: Boolean neighbors and transfer through corners

Status: proved/agent

Statement: Let `A` be representation-finite over any field, `I subset rad A`, and `n=#simples A`. Let `N` be the bricks not annihilated by `I`; a wide is new when its simple semibrick meets `N`. There are exactly `|N|` new coatoms, and every new rank-`r` wide belongs to induced Boolean subposets of new wides spanning ranks `1,...,r` and `r,...,n-1`. Suppose each `S in N` has a greatest wide in which it is simple. For each semibrick `E subset N`, the wides with affected simple set exactly `E` form an induced copy of `wide(B_E)`, shifted by `|E|`, for a representation-finite algebra with `n-2|E|` simples over the same field; `B_empty=A/I`. Thus `w_A(t)=sum_E t^|E| w_(B_E)(t)`, and strong Sperner, SCD, and SBD transfer from these pieces. The hypothesis holds when `N` is a semibrick; in that case each common two-sided Hom-orthogonal category `D_E` is wide of rank `n-2|E|`. In a counterexample minimal in `(#simples, basic-algebra dimension)`, every nonzero radical ideal affects a brick `S` having at least two maximal wides in which it is simple. Such `S` admits a nonsplit extension with a Hom-orthogonal brick whose middle term is a longer affected brick.

Evidence:
- [`2026-09-26-134233-one-brick-quotient-transfer.md`](notes/2026-09-26-134233-one-brick-quotient-transfer.md), Sections 1--4 and 7; Section 5 gives an all-field connected example with no projective-injectives, separately checked by the [rational QPA certificate](../../results/wide-sperner/one_brick_quotient.md).
- [`2026-09-26-142850-quotient-boolean-neighbors-and-cuts.md`](notes/2026-09-26-142850-quotient-boolean-neighbors-and-cuts.md), Sections 1--2, strengthens individual coatom coverage to Boolean neighborhoods within the new layer.
- [`2026-09-26-150401-orthogonal-brick-quotient-transfer.md`](notes/2026-09-26-150401-orthogonal-brick-quotient-transfer.md), Sections 1--6, proves the semibrick transfer and its minimal-counterexample consequence; Section 7 gives a connected two-brick example over every field.
- [`2026-09-26-154431-quotient-transfer-from-greatest-simple-wides.md`](notes/2026-09-26-154431-quotient-transfer-from-greatest-simple-wides.md), Sections 1--5, proves the greater generality and the strengthened minimal-counterexample restriction; Section 6 checks a quotient with interacting affected bricks and a nonwide orthogonal category.

Dependencies: 1 for rank symmetry and unimodality; 40 for cone and module-category realizations; 44 for Serre corners; 45 for quotient lifting and product closure; 48 and its orthogonal-category criterion for the semibrick hypothesis and extension consequence.

### 47. Deficient cuts persist in every radical quotient layer

Status: proved/agent

Statement: Let `A` be representation-finite over any field, with `n` simples, and write `P_j` for its rank-`j` wides. Let `1<=p<n/2`, `q=n-p`, and let `X subset P_p`, `Y subset P_q` have no containment edge. Set `delta=|X|+|Y|-w_p(A)`. For `I subset rad A`, suppose `wide(A/I)` has a perfect matching between ranks `p,q`. Call a wide new when it has an `I`-affected simple object, and set `d_I=w_p(A)-w_p(A/I)`. Then `delta<=|X_new|+|Y_new|-d_I`. If `delta>0`, each of `X`, `P_p minus X`, `Y`, and `P_q minus Y` contains a new wide. In a counterexample minimal in `(#simples, basic-algebra dimension)`, the nonambient simple bricks occurring in each of these four families have common annihilator zero. For `n>=3`, an atom--coatom matching transfers from `A/I` whenever `I` affects at most two bricks; this last assertion concerns only that outer rank pair.

Evidence:
- [`2026-09-26-142850-quotient-boolean-neighbors-and-cuts.md`](notes/2026-09-26-142850-quotient-boolean-neighbors-and-cuts.md), Sections 3--5.

Dependencies: 1 for rank symmetry; 32--33 for the quotient matching from strong Sperner; 45 for connectedness of a minimal counterexample; 46 for the quotient embedding and new Boolean neighbors.

### 48. Hom-orthogonal reductions from affected-brick components

Status: proved/agent

Statement: Let `A` be representation-finite over any field, with `n` simples and `I subset rad A`. Join distinct affected bricks by an undirected edge when either Hom space is nonzero. For every nonempty union `K` of connected components, its two-sided Hom-orthogonal category `D_K` is a representation-finite wide module category of rank at most `n-2`. If `S` has maximal composition length within one component, then `D_S` is likewise wide of rank `d<=n-2`. The wides having `S` as a simple object form an induced copy of `wide(D_S)` with rank shift one, by `V |-> Filt_A(S) direct-sum V`. If `wide(D_S)` is strongly Sperner, every rank-`n-p` family with `S` simple injects into contained rank-`p` wides also having `S` simple, for `1<=p<n/2`. Maximality among an arbitrarily shortened brick list does not suffice.

Evidence:
- [`2026-09-26-143045-maximal-brick-orthogonals.md`](notes/2026-09-26-143045-maximal-brick-orthogonals.md), Sections 1--3; Section 4 gives the all-field distinction between maximal affected bricks and maximal surviving bricks.
- [`2026-09-26-150401-orthogonal-brick-quotient-transfer.md`](notes/2026-09-26-150401-orthogonal-brick-quotient-transfer.md), Section 8, proves the componentwise strengthening and the assertion for unions of components.

Dependencies: 40 for the finite-dimensional module-category realization; 32--33 for the conditional family matching.

### 49. Two-brick quotients: coatom overlap and pure new-layer gluing obstruction

Status: proved/agent (overlap classification, centered product, and all-field refutation of pure new-layer matching)

Statement: Let `A` be representation-finite over `C`, with `n` simples, and let `I subset rad A` affect precisely two bricks `S,T`. Suppose the star of wides having `S` simple has no greatest member. Up to duality there is a unique Hom-orthogonal brick `X` with a nonsplit extension `0 -> X -> T -> S -> 0`. The two new coatoms `H_+,H_-` both have `S` simple, exactly `H_+` contains `T`, and their intersection has rank `n-2`. Their `S`-stars are shifted copies of `wide(B),wide(E)` for representation-finite wide categories of rank `n-2`. Their overlap is the shifted `wide(D)`, where `D` is the two-sided Hom-orthogonal category of `T`, of rank `n-3`; the `T`-star is another such copy. The `T`-star together with the wides having both `S,X` simple is a centered induced copy of `wide(D) times {0<1}`, shifted by one. Moreover `w_A=w_(A/I)+t w_B+t w_E`. Over every field `k`, pure new-layer matching inside `P_new = {W : S(W) cap {S,T} != empty}` fails in general: a 7-vertex representation-finite `rad^2 = 0` algebra with a two-brick ideal has `|P_new(3)|=|P_new(4)|=88` and maximum internal matching `87/88`, so any valid two-brick transfer proof must use cross-boundary containments into `wide(A/I)`. General two-brick strong-Sperner transfer remains open.

Evidence:
- [`2026-09-26-165632-two-brick-overlap-reduction.md`](notes/2026-09-26-165632-two-brick-overlap-reduction.md), including the unique-extension description and the explicit remaining cut comparison.
- [`2026-09-26-170657-identify-the-two-brick-overlap.md`](notes/2026-09-26-170657-identify-the-two-brick-overlap.md), identifies the overlap category with `D`, determines all cross-family containments, and proves the centered product assertion.
- [`2026-11-22-081902-two-brick-new-layer-gluing-obstruction.md`](notes/2026-11-22-081902-two-brick-new-layer-gluing-obstruction.md), proves the all-field `P_new` and `R_B` obstructions; [QPA certificate manifest](../../results/wide-sperner/refutations_aut_o5_pnew.md).

Dependencies: 1 for rank symmetry; 40 for g-cone and module-category realizations; 44 for Serre corners; 46 for new-coatom coverage and quotient g-fans; 47 for cut localization; 48 for the brick-filtration and maximal-brick reductions.

### 50. Hom-counting reduction to strong Sperner

Status: proved/agent (reduction and semisimple/boundary cases); refuted (universal `Q(t)`-invertibility, over every field)

Statement: Let `A` be representation-finite over a field, with `n` simples. Index `H_p(t)` by `p`-element semibricks `S` and basic gen-minimal tau-rigid modules `M` with `p` summands. Put `B_S=direct-sum(S)` and set its entry to `t^(dim Hom(B_S,M))` if `Hom(M,B_S)=Hom(B_S,tau M)=0`, and zero otherwise. This is a square matrix over `Z[t]`. If it is invertible over `Q(t)` for every `0<p<n/2`, then `wide(A)` is strongly Sperner. Invertibility holds for every semisimple algebra and all `0<=p<=n/2`; for arbitrary `A` it holds at `p=0` and `2p=n`. Universal invertibility over `Q(t)` is false over every field `k`: on the 5-vertex 3-diamond poset incidence algebra `A_(3d)` at `p=2`, `H_2(t)` has exact rank `76 < 77` over `Q(t)`.

Evidence:
- [`2026-09-26-175113-hom-counting-perpendicular-pairing.md`](notes/2026-09-26-175113-hom-counting-perpendicular-pairing.md), Sections 1--4. Section 5 and the [computational manifest](../../results/wide-sperner/hom_counting_pairing.md) give separately scoped finite evidence and the failure of the vanishing-only specialization.
- [`2026-11-22-081900-aut-invariant-nogo-and-o2-o6-refutation.md`](notes/2026-11-22-081900-aut-invariant-nogo-and-o2-o6-refutation.md), Corollary 2; [QPA/symbolic certificate manifest](../../results/wide-sperner/refutations_aut_o5_pnew.md).

Dependencies: 40 for the gen-minimal perpendicular correspondence; 1 for rank symmetry and unimodality; 32--33 for the endpoint-matching criterion; 51 for the general symmetry obstruction.

### 51. Automorphism-invariant matrix no-go theorem

Status: proved/agent

Statement: Over every field `k`, the 5-vertex 3-diamond poset incidence algebra `A_(3d)` is representation-directed with `W=(1,22,77,77,22,1)` and admits an `S_3`-automorphism group permuting its three middle vertices. For every field `F` (of any characteristic), every `S_3`-equivariant linear map `M: F^(wide_2(A_(3d))) -> F^(wide_3(A_(3d)))` supported on wide inclusions `U subset V` is singular (`rank(M) <= 76 < 77`), because the `8` splits of the projective-injective brick form `4` `S_3`-orbits whose entire rank-3 neighborhood consists of `12` octahedron edges forming `3` `S_3`-orbits. Every separable vertex-weighted operator `sum_M x_M U_(G,M) + sum_B y_B U_(S,B)` is also singular on `A_(3d)`. In contrast, an `Aut(A)`-invariant fractional matching exists whenever `wide(A)` is strongly Sperner.

Evidence:
- [`2026-11-22-081900-aut-invariant-nogo-and-o2-o6-refutation.md`](notes/2026-11-22-081900-aut-invariant-nogo-and-o2-o6-refutation.md), Sections 1--3; [QPA/symbolic certificate manifest](../../results/wide-sperner/refutations_aut_o5_pnew.md).

Dependencies: 40 for `S(W)` and `G(W)`.

### 52. All-field refutation of `U_G union U_S` (`O5`) on representation-finite gentle algebras and the three-shadow union

Status: proved/agent (gentle realization and all-field `O5` refutation); open (universal matching for `U_G union U_(G*) union U_S`)

Statement: Over every field `k` and for every `n >= 1`, the monomial gentle algebra `A_n^(gentle) = k(1 <-> 2 <-> ... <-> n)/(a_i b_i, b_i a_i)` is representation-finite with `2^(n+1)-n-2` indecomposables (all thin bricks) and satisfies `tors(A_n^(gentle)) cong Weak(S_(n+1))` and `wide(A_n^(gentle)) cong Psi(A_n)`. For every `n >= 7`, the `2^(n+1)-n^2-n-2` non-uniserial bricks have `U_S`-degree `0` toward rank `n-1` while `2^(n-1)-n` coatoms have `U_G`-in-degree `0`, giving a direct Hall violation in `U_G union U_S` (`O5`); already at `n = 6` (`120` bricks), `U_G union U_S` has maximum matching `116/120` (Hall cut `40 > 36`). Every proper two-shadow sub-union of `{U_G, U_(G*), U_S}` fails on representation-finite algebras, whereas the full three-shadow union `U_G union U_(G*) union U_S` (adding the dual cogen-minimal `tau^(-1)`-rigid shadow `G*`) remains unbroken across all tested algebras and Coxeter shard intersection orders.

Evidence:
- [`2026-11-22-081901-gentle-an-o5-refutation-and-three-shadow.md`](notes/2026-11-22-081901-gentle-an-o5-refutation-and-three-shadow.md), Sections 1--3; [QPA certificate manifest](../../results/wide-sperner/refutations_aut_o5_pnew.md).

Dependencies: 40 for `S(W)` and `G(W)`.

### 53. Semibrick links, weighted flags and coatom counts

Status: proved/agent

Statement: For representation-finite A and U ⊆ V of rank difference d, let L_V(U) count the semibricks in V containing S(U). The sum of weights of saturated chains in [U,V], giving Serre steps weight two and other steps weight one, is d! L_V(U). The sum of L_V(X) over X in this interval of relative rank j equals the sum of binom(rk V−|T|,j) over the semibricks T counted by L_V(U). For d>0 the number of coatoms is the support size of U in V minus rk U plus the number of brick partners of S(U) in V. There are at least as many atoms. If S(U) is maximal in V the interval is Boolean.

Evidence:
- [Counting overcategories by the semibrick link](notes/2026-12-22-231109-counting-overcategories-by-the-semibrick-link.md).

Dependencies: brick-semibrick-bicompact:139, 142, 143.

### 54. Attaching a hereditary path at a sink or source

Status: proved/agent

Statement: Over C attach an arbitrarily oriented type A path H to a representation-finite bound quiver algebra R by identifying a sink i of H with a source of R and killing the length-two paths through that junction, or use the dual construction. The result is representation-finite. Strong Sperner, respectively SBD, transfers from wide(R) and wide(R−i). In particular every radical-square-zero algebra on an oriented forest with indegrees and outdegrees at most two admits an SBD. The subposet of wide(H) using the marked vertex without its simple as a member has a symmetric Boolean decomposition with the ambient center.

Evidence:
- [Attaching a type A path at a sink or source](notes/2026-12-22-233601-attaching-a-type-a-path-at-a-sink-or-source.md).

Dependencies: 1, 32, 33 and the product argument in 41.

### 55. Two marked vertices and a sign choice

Status: proved/agent

Statement: Over C the wides of a hereditary path whose simple lists use, through members of length at least two, a specified source and a specified sink have an SBD at the original center. For a radical-square-zero algebra whose separated quiver is a union of paths, choose a default sign at each original vertex. If every segment containing no repeated original vertex has at most one nondefault copy of each sign, the wide lattice admits an SBD. Such a choice can be tested by clauses of size two.

Evidence:
- [Two marked vertices and a sign choice for radical-square-zero algebras](notes/2026-12-22-235013-two-marked-vertices-and-a-sign-choice.md).

Dependencies: 54.

### 56. Keeping a directed path and choosing signs successively

Status: proved/agent

Statement: Over any field, in the doubled-line algebra with immediate backtracks killed, one SBD restricts to all quotients keeping the full directed path in a given direction, and to differences of nested such quotient families. Over C, for a representation-finite radical-square-zero algebra with every single-copy induced separated quiver a union of paths, Claim 55 permits defaults depending on earlier sign choices. In particular the wide lattice admits an SBD if each underlying undirected component, after removing loops and merging opposite arrows, has at most one cycle.

Evidence:
- [Quotients of a doubled line and successive sign choices](notes/2026-12-23-001229-quotients-of-a-doubled-line-and-successive-sign-choices.md).

Dependencies: 52, 55, brick-semibrick-bicompact:142, 143.

### 57. A Boolean decomposition preserving paths in one direction

Status: proved/agent

Statement: Over every field, for every orientation of a path and
one chosen direction, wide has a symmetric Boolean decomposition
preserving exactly which paths in that direction act nontrivially
on some simple object of the wide. It restricts to all quotients
killing paths in that direction and differences of nested such
lists. The endpoint attachment of Claim 54 also works with a path
quotient on the marked side when its path relations point the way
of the incident arrow.

Evidence: [Noncrossing recursion with interval tests](notes/2026-12-31-215833-a-boolean-decomposition-preserving-every-path-in-one-direction.md)

Dependencies: Claim 54 for the interval model and attachment.

### 58. Marked type D and forests of hereditary pieces

Status: proved/agent

Statement: In type D for each reflection t and Coxeter element c,
the noncrossing partitions outside [1,tc] and [t,c] have an SBD
with the original center. Over C the transfer of Claim 54 works
for a hereditary D diagram at any source or sink. A radical-square-zero
algebra on an oriented forest has an SBD on wide if every arrow
group formed by common heads or common tails has type A or D.

Evidence: [Signed permutation recursion and attachment](notes/2026-12-31-220633-one-marked-vertex-for-every-hereditary-algebra-of-type-d.md)

Dependencies: Claim 54 and Mühle's noncrossing decomposition.

### 59. All marked hereditary diagrams and pseudoforests

Status: proved/agent, using verified-computationally for the 19
exceptional reflection orbits

Statement: Over C, deleting or marking a source or sink of any
hereditary Dynkin diagram gives a symmetric chain decomposition
on wide, with the original center in the marked case. The
strong Sperner and symmetric chain transfers hold in the attachment
of Claim 54. Every representation-finite algebra on a pseudoforest
(erase loops and merge opposite arrows) with all length-two paths
between distinct endpoints killed has symmetric chains on wide,
in particular for radical square zero.

Evidence: [Mask recursion and applications](notes/2026-12-31-221402-symmetric-chains-at-a-marked-dynkin-vertex-and-on-pseudoforests.md) and
[exceptional certificates](../../results/wide-sperner/marked_exceptional_chains.md).

Dependencies: Claims 54–56 and 58.
