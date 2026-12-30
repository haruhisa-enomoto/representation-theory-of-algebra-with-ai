Date: 2026-10-07T08:02:56+09:00
Agent: claude (refactor helper)
Type: canonical record history

# pretorsion-partner claim catalog before the 2026-10-07 compaction

The 2026-10-07 refactor compacted and renumbered `CLAIMS.md`.  Compacted
entries dropped proof sketches, census detail, witnesses, audit provenance
(agent names, dates), and route history from the catalog text.  To keep
everything, the complete previous catalog is copied verbatim below, with its
old numbering.  The crosswalk is in
`2026-10-07-080256-claim-catalog-curation.md`.  No status changed.

## Verbatim previous CLAIMS.md

````markdown
# Durable claims: pretorsion-partner

## Canonical claim packages

Historical references to “ledger row `<ID>`” mean the claim with that stable ID in this catalog.

### 0. CFY literature package

Status: mixed: the Q6-invoked definitions, L_t/L_tf closure descriptions, appendix nonemptiness statement, and kA2=17 calibration are exact-source matched in the CFY arXiv preprint (codex 2026-07-11); the distributivity/simple-top equivalence is proved/literature over an algebraically closed field (codex 2026-09-13); the bundled full quiver-classification claim is not upgraded by that check

Statement: CFY literature package: L_t(A) = L_Q(A); appendix builds all pretorsion theories in mod A from L_t(A) x L_tf(A); full kA2 census = 17; Thm 4.4/Prop 4.20 (k = k-bar: L_Q distributive iff every indec has simple top) and Thm 4.7 (quiver classification of distributive algebras).

Evidence:
- references/items/papers/campanini-fedele-yildirim-lattices-of-pretorsion-classes/source/CampaniniFedeleYildirim.tex, lines 117--119, 219--240, 262--289, 319--321, 468--475, 1426--1456, 1513--1516; archive/2026-07-11-structural-reset/agents/codex/2026-07-06-1200-cfy-correction.md
- [Versioned CFY simple-top source check](notes/2026-09-13-143609-global-pretorsion-lattice-property-classification.md): arXiv:2511.19223v1, `CampaniniFedeleYildirim.tex` lines 117--119 and 1249--1256

### 1. THEOREM A (exact criterion)

Status: proved/agent; independently reproved: codex 2026-07-10 (relative kernel/cokernel derivation, RM); independently verified: codex 2026-07-11 (Q6 audit)

Statement: THEOREM A (exact criterion): (T,F) is pretorsion iff for every indec X: t(X/r(X)) = t(X)/r(X) and r(X) ≤ r(t(X)); equivalently r(X)=r(t(X)) and f(t(X)) → t(f(X)) is an iso. Resolves CFY's "further check" gap; reproduces CFY's kA2 census (17).

Evidence:
- PM; RM; threads/result-audit/notes/2026-07-11-1502-q6-pretorsion-criterion-audit.md; SCRIPT

### 2. FFG axiom (i) is AUTOMATIC for T ∈ LQ, F ∈ LS

Status: proved/agent; independently verified: codex 2026-07-11 (Q6 audit)

Statement: FFG axiom (i) is AUTOMATIC for T ∈ L_Q, F ∈ L_S: im(T_0 → F_0) is a quotient of a T-object and a submodule of an F-object, hence in Z.

Evidence:
- PM; RM; threads/result-audit/notes/2026-07-11-1502-q6-pretorsion-criterion-audit.md

### 3. The Z-exact sequence is forced canonical (TX = t(X), ker = r(X)); every X has a functorial flag 0 ≤ r(X) ≤

Status: proved/agent; independently verified: codex 2026-07-11 (Q6 audit)

Statement: The Z-exact sequence is forced canonical (T_X = t(X), ker = r(X)); every X has a functorial flag 0 ≤ r(X) ≤ t(X) ≤ X with middle z(X) = f(t(X)) = t(f(X)) ∈ Z; outer factors generate the residuals: nabla(F) = add{r(T_0): T_0∈T}, partial(T) = add{F_0/t(F_0): F_0∈F}; [X]=[r]+[z]+[X/t] in K_0.

Evidence:
- RM; PM (forced-canonical step in the Theorem A proof skeleton); threads/result-audit/notes/2026-07-11-1502-q6-pretorsion-criterion-audit.md

### 4. RESIDUAL RIGIDITY

Status: proved/agent; independently verified: codex 2026-07-11 (Q7 audit)

Statement: RESIDUAL RIGIDITY: A rep-finite, (T,F) pretorsion — either partial(T)=F or nabla(F)=T alone forces Z=0, i.e. an ordinary torsion pair (strictly-increasing-length iteration; directions dual).

Evidence:
- RM; threads/result-audit/notes/2026-07-11-1510-q7-pretorsion-rigidity-audit.md

### 5. Corollary

Status: proved/agent; independently verified: codex 2026-07-11 (Q7 audit)

Statement: Corollary: (T, partial(T)) pretorsion iff T is a torsion class; dually (nabla(F), F) pretorsion iff F torsion-free.

Evidence:
- RM; threads/result-audit/notes/2026-07-11-1510-q7-pretorsion-rigidity-audit.md

### 6. Corollary

Status: proved/agent; independently verified: codex 2026-07-11 (Q7 audit; computations remain checks, not inputs)

Statement: Corollary: NO nonclassical stable residual pair is pretorsion (rad² head-tail pairs, non-torsion stable lollipop pairs, the 6 extra comm-square stable pairs). Cross-check: every pair that is both stable and pretorsion has Z = 0 (DATA stable_and_pretorsion_nonzero_overlap_count = 0) in all 10 cases; the predicted rejected stable pairs match exactly.

Evidence:
- RM; RES; DATA; threads/result-audit/notes/2026-07-11-1510-q7-pretorsion-rigidity-audit.md

### 7. CF nested torsion pairs T2 ≤ T1

Status: proved/agent; independently verified from Q6 without importing CF: codex 2026-07-11 (Q7 audit)

Statement: CF nested torsion pairs T_2 ≤ T_1: the pretorsion theory (T_1,F_2) has partial(T_1)=F_1, nabla(F_2)=T_2 (residuals recover the interval endpoints); CF's criterion = nabla(F_2) ≤ T_1 iff partial(T_1) ≤ F_2.

Evidence:
- RM; threads/result-audit/notes/2026-07-11-1510-q7-pretorsion-rigidity-audit.md

### 8. "partial(T) ≤ F and nabla(F) ≤ T is necessary for pretorsion" — FALSE

Status: refuted

Statement: "partial(T) ≤ F and nabla(F) ≤ T is necessary for pretorsion" — FALSE: in mod k(1→2), CFY's T=add(S_1,P_1), F=add(S_1,S_2) has nabla(F)=add(S_2) ⊄ T (dual example fails the other half).

Evidence:
- counterexample in RM; certificate DATA (A2_hereditary); SCRIPT

### 9. Pretorsion counts

Status: verified-computationally — exact scope: the 10 cases, every (T,F) ∈ L_Q×L_S tested (A5: 720×720). A2=17 is exact-source matched to the CFY preprint appendix (codex 2026-07-11)

Statement: Pretorsion counts: A2 17; A3 linear 155, fork 163; A3 rad² 91; lollipop rad³ 91; A4 linear 2073, one-flip 2297, alternating 2441; comm square 3325; A5 linear 38227. Torsion pairs stay 5/14/42/132 (Catalan, orientation-free); non-hereditary controls: A3 rad² 12, lollipop 5, comm square 46 (torsion = stable∩pretorsion, by rigidity row 4).

Evidence:
- RES; DATA; SCRIPT; CFY tex, lines 1513--1516; threads/result-audit/notes/2026-07-11-1502-q6-pretorsion-criterion-audit.md

### 10. Pretorsion count is ORIENTATION-DEPENDENT (unlike |LQ| and torsion count), maximal at alternating in the data

Status: verified-computationally — exact scope: A3 linear vs fork, A4 all three orientations (QPA); A3 peak+valley only via the lost script

Statement: Pretorsion count is ORIENTATION-DEPENDENT (unlike \|L_Q\| and torsion count), maximal at alternating in the data (echoes faithful counts). CAVEAT: "A3 peak 163, valley 163" is from PM whose scratchpad script is NOT in the repo; QPA re-verified only the fork orientation (163).

Evidence:
- PM; RES

### 11. Pretorsion count is op-invariant (D swaps halves)

Status: proved/agent; independently verified: codex 2026-07-11 (Q6 audit; finiteness of the numerical count requires representation-finiteness)

Statement: Pretorsion count is op-invariant (D swaps halves): a canonical self-dual invariant strictly between torsion pairs and L_Q×L_S.

Evidence:
- PM; threads/result-audit/notes/2026-07-11-1502-q6-pretorsion-criterion-audit.md

### 12. Partner sets nonempty

Status: proved/agent; independently verified and exact-source matched to the CFY preprint: codex 2026-07-11 (Q6 audit)

Statement: Partner sets nonempty: (T, mod A) is always pretorsion (r=0 in Theorem A).

Evidence:
- references/items/papers/campanini-fedele-yildirim-lattices-of-pretorsion-classes/source/CampaniniFedeleYildirim.tex, lines 1450--1456; PM; threads/result-audit/notes/2026-07-11-1502-q6-pretorsion-criterion-audit.md

### 13. Partner sets of fixed T (dually fixed F) are intersection-closed; for rep-finite A the unique minimal

Status: proved/agent (claude 2026-07-11, THEOREM B; conditional on row 1; two within-session adversarial audits, no gaps; scope: pairwise/finite intersections over any fin.dim. algebra, phi/psi existence uses finiteness of the partner set)

Statement: Partner sets of fixed T (dually fixed F) are intersection-closed; for rep-finite A the unique minimal partners phi(T), psi(F) exist.

Evidence:
- threads/pretorsion-partner/notes/2026-07-11-1700-claude-partner-intersection-theorem.md §3; RES; DATA

### 14a. Galois-like identity psi(phi(T)) ≤ T

Status: verified-computationally — exact scope: all 10 cases (DATA flag psi_phi_below_input = true in every case; re-derived from the raw phi/psi masks during verification 2026-07-11)

Statement: Galois-like identity psi(phi(T)) ≤ T.

Evidence:
- HM; DATA

### 14b. phi o psi o phi = phi is false in general

Status: refuted

Statement: `phi o psi o phi = phi` is false in general.  The stored A4-linear certificate has one witness (`T=78`, `phi(T)=411`, `psi(phi(T))=70`, `phi(psi(phi(T)))=137`), and A5-linear has 21; the identity holds in the other eight stored cases.  HM's “all ten cases” and the corresponding CODEX milestone are contradicted by their own cited data.

Evidence:
- DATA fields `partner_relation.phi_psi_phi_identity` and raw masks; SCRIPT triple-identity check; contradicts HM

### 15. phi(T) = partial(T) iff T is a torsion class (wherever phi exists); on the torsion locus phi(T) = T^perp =

Status: proved/agent; independently verified from Q6: codex 2026-07-11 (Q7 audit); also verified in all 10 cases

Statement: phi(T) = partial(T) iff T is a torsion class (wherever phi exists); on the torsion locus phi(T) = T^perp = partial(T). Forward = rigidity (row 4); backward = ordinary torsion pair + CFY's necessary condition T^perp ≤ F.

Evidence:
- RM; PM; RES; threads/result-audit/notes/2026-07-11-1510-q7-pretorsion-rigidity-audit.md

### 16. "(T,T^perp) always pretorsion" / "phi = T^perp" — FALSE for non-torsion T

Status: refuted

Statement: "(T,T^perp) always pretorsion" / "phi = T^perp" — FALSE for non-torsion T: linear A3, T = add(S_1,S_2) has T^perp = add(M[1,3],M[2,3],S_3) but phi(T) = add(M[1,2],M[1,3],S_2,M[2,3],S_3). Sharpens CFY's necessary condition.

Evidence:
- counterexample in PM; certificate DATA (A3_linear_hereditary); SCRIPT

### 17. "Partner sets are principal up-sets above phi(T)" — FALSE already in A2

Status: refuted

Statement: "Partner sets are principal up-sets above phi(T)" — FALSE already in A2: T=add(S_2) has phi(T)=add(S_1) but add(S_1,S_2) is not a partner; "principal partner sets?: no" in all 10 cases.

Evidence:
- PM (correction banner); RES; DATA; SCRIPT

### 18. "|im phi| = torsion count (Catalan)" — FALSE (supersedes PM's original claim)

Status: refuted

Statement: "\|im phi\| = torsion count (Catalan)" — FALSE (supersedes PM's original claim). Values vs torsion count: A2 5=5; A3 linear 15≠14, fork 14=14, rad² 13≠12; lollipop 9≠5; A4 52/46/43 vs 42; comm square 62≠46 (46 = stable∩pretorsion = torsion; the 52 in the tables is the STABLE-pair count); A5 203≠132.

Evidence:
- corrections in RM + PM banner; certificates DATA; RES; SCRIPT

### 19. First extra minimal pair (linear A3, both halves nonclassical)

Status: verified-computationally — exact certificate on A3_linear_hereditary

Statement: First extra minimal pair (linear A3, both halves nonclassical): T=add(S_1,S_2,M[2,3]), F=add(S_2,S_3,M[1,2]), Z=add(S_2), partial(T)=nabla(F)=add(S_1,S_3); neither residual-fixed nor a CFY easy add(T∪F)=mod A case.

Evidence:
- RM; DATA

### 20. "psi(phi(T)) = largest torsion class inside T" — FALSE (tested; the core map is subtler, Frontier 6)

Status: refuted (PM records "tested, false" with no witness; verifier re-derived witnesses from DATA 2026-07-11: already in A2_hereditary, T = add(S_1,S_2) has two incomparable maximal torsion classes add(S_1), add(S_2) inside it — no largest exists — while psi(phi(T)) = add(S_1); in A3_linear_hereditary, T = add(S_1,S_2,M[2,3]) gives psi(phi(T)) = T, which is not a torsion class at all)

Statement: "psi(phi(T)) = largest torsion class inside T" — FALSE (tested; the core map is subtler, Frontier 6).

Evidence:
- PM; certificate DATA (phi_masks/psi_masks + stable∩pretorsion T-masks); SCRIPT

### 21. BELL PROJECTION THEOREM (linear An)

Status: proved/agent (claude 2026-07-11; conditional on row 1; both ingredient theorems audited within-session with exhaustive machine verification of intermediate lemmas; independent codex reproof welcome)

Statement: BELL PROJECTION THEOREM (linear A_n): \|im phi\| = B_{n+1} for ALL n, with an explicit bijection im phi ↔ set partitions of [n+1] (restricted-growth strings). Proof = Theorem T1 (row 30) + Theorem T2 (row 31). Supersedes the pre-reset succession-rule evidence (which is now Corollary 6 of T2).

Evidence:
- threads/pretorsion-partner/notes/2026-07-11-1810-claude-linear-a-bell-theorem.md; experiments/pretorsion-partner/pretorsion_phi_formula_probe.py + paired data/results

### 22. Implementation guard for all censuses

Status: verified-computationally (bug + fix recorded; regression targets in HM)

Statement: Implementation guard for all censuses: L_Q membership must use the Gen-criterion (T closed iff every indec with full T-trace lies in T); closing under single-indec quotients overcounts (26≠24 on peak A3: M[1,2]⊕M[2,3] ↠ M[1,3]). Caught by the ORT \|L_Q\|=24 sanity check.

Evidence:
- PM; HM

### 23. Abbreviation for rows 23-28

Status: L2, L2′ proved/agent (claude 2026-07-11, conditional on row 1); r-identity refuted with certificates (violations in all 5 small cases, e.g. 3/72 triples in A2; L2 dimension check 0 violations in 14,249 triples)

Statement: Abbreviation for rows 23-28: NOTE = threads/pretorsion-partner/notes/2026-07-11-1700-claude-partner-intersection-theorem.md. LEMMA L2 (trace-quotient): for partners F_1,F_2 of one T, t(X/(r_1+r_2)) = t(X)/(r_1+r_2) for every X. LEMMA L2′: for one pretorsion (T,F) and ANY N ≤ r(X), t(X/N) = t(X)/N. Companion identity r_{F_1∩F_2} = r_1 + r_2 is FALSE (only ⊇ holds).

Evidence:
- NOTE §2, §5(5f); experiments/pretorsion-partner/pretorsion_meet_lemmas_qpa.py; data/pretorsion-partner/pretorsion_meet_lemmas_qpa.json; results/pretorsion-partner/pretorsion_meet_lemmas_qpa.md

### 24. PROPOSITION R (reconstruction)

Status: proved/agent (claude 2026-07-11, conditional on row 1); FFG attribution is a literature pointer (CFY tex ≈ lines 1421-1448), FFG original not source-checked

Statement: PROPOSITION R (reconstruction): for pretorsion (T,F) with Z = T∩F: F = {Y : t(Y) ∈ Z} and T = {X : X/r(X) ∈ Z}; hence any two of T, F, Z determine the pretorsion theory (2-out-of-3), and for fixed T the map F ↦ T∩F is an order-iso of the partner poset onto the realized-Z poset. With row 13 + top (T, mod A) (row 12): the partner poset of fixed T is a finite LATTICE (bottom phi(T), top mod A), iso to an intersection-closed family of subcategories of T. Determination per se = FFG Prop 2.7 as quoted in the CFY appendix (F = T^{⊥_Z}); the pointwise trace/reject forms and the poset iso are the new content. Also: Z = T∩F is image-closed for ANY T ∈ L_Q, F ∈ L_S.

Evidence:
- NOTE §4; CFY tex

### 25. GLOBAL PRETORSION LATTICE THEOREM

Status: proved/agent (codex 2026-07-12; owner accepted and authorized recording 2026-07-12; M′ and formulas independently audited; Lemmas U and P independently reproved in the cited note; exact earlier census evidence remains corroborative)

Statement: GLOBAL PRETORSION LATTICE THEOREM: Lemma M′ holds for every finite-dimensional A. Hence for representation-finite A, PT(A), ordered by (T,F) ≤ (T′,F′) iff T⊆T′ and F⊇F′, is a finite lattice with meet (T∩T′, mp_{T∩T′}(F∨F′)) and dual join (mp*_{F∩F′}(T∨T′), F∩F′). The T-coordinate preserves meets and the F-coordinate sends PT joins to L_S-meets. Key new one-sided lemma: reject compatibility r(X)=r(tX) plus reconstruction T={X:X/r(X)∈Z} forces trace compatibility and hence pretorsion.

Evidence:
- threads/pretorsion-partner/notes/2026-07-12-0940-codex-fixed-middle-and-global-lattice-theorems.md §§3-4; earlier NOTE §5 and paired pair-lattice probes

### 26. Joint (|T|,|F|)-profile of PT(A) is swap-symmetric exactly for the census cases with A ≅ A^op; NOT for fork

Status: verified-computationally — exact scope: the 10 stored cases + 4 D4 orientations

Statement: Joint (\|T\|,\|F\|)-profile of PT(A) is swap-symmetric exactly for the census cases with A ≅ A^op; NOT for fork A3 (L¹ 14), lollipop (14), one-flip A4 (162), any D4 orientation — op-invariance of the total count (`pretorsion-partner:11`) does not refine to a fixed-algebra self-duality. Kills the naive "OP conjecture for pretorsion pairs". The single-variable version also fails: over GF(2) the counts of pretorsion theories with \|T\|=i and with \|F\|=i differ for the fork A3 (`1,6,16,30,42,44,24` versus `1,6,16,32,40,44,24`), and they agree in the stored census exactly when A ≅ A^op.

Evidence:
- NOTE §6; data/pretorsion-partner/pretorsion_pair_lattice_probe.json + _d4.json
- [Middle-parity note](notes/2026-09-23-173637-middle-parity-identity.md), Outcome (single-variable counts)

### 27. D4 hereditary pretorsion counts (GF(2), full LQ×LS enumeration)

Status: verified-computationally — exact scope: D4, four orientations, every (T,F) ∈ L_Q×L_S

Statement: D4 hereditary pretorsion counts (GF(2), full L_Q×L_S enumeration): bipartite orientations (0-in, 3-in hub) 6305, mixed (1-in, 2-in) 5353; op-pairs agree (row 11 check). \|L_Q(D4)\| = 192 = \|W(D4)\| (ORT-consistent); torsion pairs 50 = Cat(D4), orientation-free, = stable∩PT with zero overlap (row 4 check). \|im phi\| = 50 = torsion count at bipartite orientations (as fork A3: 14 = Catalan), 58 at mixed. Bipartite maximizes the count, matching row 10's alternating-A4 pattern.

Evidence:
- NOTE §7; experiments/pretorsion-partner/pretorsion_census_dynkin_d.py; data/pretorsion-partner/pretorsion_census_dynkin_d.json; results/pretorsion-partner/pretorsion_census_dynkin_d.md

### 28. Realized middles

Status: verified-computationally — exact scope: 10 stored cases + 4 D4 orientations

Statement: Realized middles: every T ∈ L_Q and F ∈ L_S occurs as Z of some pretorsion theory ((T, mod A), (mod A, F)), but realized Z's escape L_Q ∪ L_S massively (linear A4: 410 of 608; A5: 8132 in neither); all are image-closed (row 24). Fibers of F ↦ T∩F over fixed T are all singletons in every stored case incl. D4 (determination check); #(Z=0) = torsion count everywhere.

Evidence:
- NOTE §6; data/pretorsion-partner/pretorsion_pair_lattice_probe.json + _d4.json
- [Middle-parity note](notes/2026-09-23-173637-middle-parity-identity.md), Outcome (single-variable counts)

### 29. Abbreviations

Status: proved/agent (claude 2026-07-11, conditional on row 1)

Statement: Abbreviations: NOTE2 = threads/pretorsion-partner/notes/2026-07-11-1730-claude-partner-lattice-structure.md, NOTE3 = threads/pretorsion-partner/notes/2026-07-11-1810-claude-linear-a-bell-theorem.md. Partner poset of fixed T (rep-finite A) is a finite LATTICE: meets = intersections (row 13), top mod A (row 12), bottom phi(T); order-iso to the family of realized middles Z(T) between Z_min(T) = T∩phi(T) and T. Z_min(T) = 0 iff T is a torsion class. NECESSITY LEMMA (any fin.dim. A): every realized middle contains Z_min(T) and is closed under submodules-lying-in-T.

Evidence:
- NOTE2 §1

### 30. THEOREM T1 (linear An, any field)

Status: proved/agent (claude 2026-07-11, conditional on row 1; full proof NOTE3 §7 with within-session audit + agent's exhaustive machine verification of all intermediate lemmas, n ≤ 4 all (T,Z) + n = 5 samples)

Statement: THEOREM T1 (linear A_n, any field): for additive Z ⊆ T: (T, F_Z) is pretorsion with T∩F_Z = Z ⟺ Z ⊇ Z0(T) and Z closed under submodules-in-T, where Z0(T) = add{M[a,d] ∈ T : ∃a'<a with β_{a'}(T) = d−1} ("a row above stops exactly one short of d"). Hence Z_min = Z0, phi(T) = F_{Z0(T)} with explicit column vector (intrinsic phi — resolves Frontier 2 for linear A), and the partner lattice is an explicit product of chains: \|P_T\| = ∏_d (c_d+1), c_d = #{a ∈ E_d : a ≤ s_d}. Upgrades NOTE2's box characterization from verified-computationally to proved.

Evidence:
- NOTE3 §§2,7; NOTE2 §3; experiments/pretorsion-partner/pretorsion_linear_a_box_probe.py + paired data/results (set equality 870/870)

### 31. THEOREM T2

Status: proved/agent (claude 2026-07-11; purely combinatorial, unconditional; audited; agent machine-verified structure exhaustively n ≤ 6 and counts n ≤ 8)

Statement: THEOREM T2: the image of the alpha-formula (= im phi by T1) has cardinality B_{n+1}: fibers of beta ↦ alpha are closed under coordinatewise max, giving a canonical maximal realization, an exact extension law, the classical Bell generating tree, and an explicit bijection with restricted-growth strings. Byproducts: intrinsic one-pass membership test for im phi; #{d : alpha_d = d+1} = #blocks − 1.

Evidence:
- NOTE3 §§3,6

### 32. Pair-poset PT(A) invariants

Status: height proved/agent; the rest verified-computationally — exact scopes in NOTE2 §5

Statement: Pair-poset PT(A) invariants: height = 2·#indec (PROVED, NOTE2 §2 — L_Q is graded by #indecs via a minimal-dimension argument, chains route through (T, mod A)); PT(A) is never graded/distributive/modular in the census; semidistributivity mixed (both laws hold in linear cases; SD∨ fails for fork, SD∧ for lollipop and one-flip A4; both fail for alternating/comm-square/D4 — full checks ≤ 163, sampled witnesses above); #JI ≥ 2·#indec with equality in linear-ish cases.

Evidence:
- NOTE2 §§2,5; experiments/pretorsion-partner/pretorsion_partner_poset_probe.py + paired data/results

### 33. Partner-lattice structure

Status: proved/agent (gradedness); verified-computationally (stated scopes); open (remaining conjectures)

Statement: Partner-lattice structure: in representation-finite type every fixed-half partner lattice is graded by ID 42, extending the 14-case census. The conjecture “every `P_T` is distributive iff every indecomposable has simple socle” remains open; failing counts track nonsimple socles (fork 4/24, D4 hub-source 96/192). For linear `A_n`, `#distinct Z_min=n!` is checked through `n<=8` but open. Also `#distinct Z_min` is not `|im phi|`: the former counts minimal middles, the latter minimal partners.

Evidence:
- `2026-07-12-1044-codex-fixed-half-convex-geometries.md`; NOTE2 §§5--6; NOTE3 §4

### 34. General image-closed middle theorem

Status: proved/agent (owner-significant; direct proof independently audited after the 09:13 prekernel repair); verified-computationally in the exact 14-case GF(2) audit

Statement: **General image-closed middle theorem.**  For every finite-dimensional algebra and every full additive summand-closed `Z`, the following are equivalent: `Z` is image-closed; `Z=Gen(Z) intersect Cogen(Z)`; and `Z=T intersect F` for a pretorsion theory.  The intrinsic endpoint constructions `(T-,F+)` and `(T+,F-)` bound every fixed-`Z` realization.  Boundedness alone does not say that the fiber is an interval or lattice; ID 37 supplies its exact concept-lattice structure.

Evidence:
- `2026-07-12-0907-codex-general-image-middle-formatting-correction.md`; `2026-07-12-0913-codex-prekernel-factorization-correction.md`; paired `pretorsion_image_middle_general_probe` artifacts

### 35. MEDIAN GENOCCHI MIDDLE COUNT (equioriented linear An)

Status: representation-theoretic reduction proved/agent (codex 2026-07-12); Pilaud's combinatorial bijection exact-source matched in arXiv:2512.05001v1 (preprint, so not labeled proved/literature); exhaustive census equality n=2..5

Statement: MEDIAN GENOCCHI MIDDLE COUNT (equioriented linear A_n): the interval supports of image-closed Z are exactly Pilaud's intersection-closed subinterval collections, so #distinct pretorsion middles = A005439(n+1) = 2,8,56,608,9440,198272,… for n=1,2,3,4,5,6,…; equivalently they admit Pilaud's plumbing bijection to Yoshi permutations.

Evidence:
- threads/pretorsion-partner/notes/2026-07-12-0830-codex-image-closed-middle-theorem.md §5-6; references/items/arxiv/2512.05001v1/source/MarioLuigi.tex lines 201-208, 242-261; paired script/data/results in row 34

### 36. STABLE-QUOTIENT BOUNDARY

Status: stable-quotient theorem proved/literature (Campanini-Fedele, Algebr. Represent. Theory 28 (2025), exact statement/source checked); non-preabelian witness proved/agent (codex 2026-07-12) with fixed certificate

Statement: STABLE-QUOTIENT BOUNDARY: Campanini-Fedele's ideal quotient C/[Z] sends every additive pretorsion theory to a genuine pointed torsion theory and its canonical Z-exact sequences to kernel-cokernel pairs; nevertheless it need not be preabelian. A linear-A3 pair with Z=add M[1,3] gives a quotient in which M[1,2]→M[1,1] has no kernel (nonrepresentable kernel functor).

Evidence:
- threads/pretorsion-partner/notes/2026-07-12-0831-codex-stable-quotient-not-preabelian.md; references/items/papers/campanini-fedele-building-pretorsion/source/main.tex lines 431-498; experiments/pretorsion-partner/pretorsion_stable_quotient_a3.py; paired data/results

### 37. FIXED-MIDDLE CONCEPT-LATTICE THEOREM (every finite-dimensional A, no rep-finiteness)

Status: proved/agent (codex 2026-07-12; owner accepted and authorized recording 2026-07-12; direct FFG-preexactness proof, independently audited; FFG Prop 2.7 supplies only the necessary existing-pair reconstruction, exact source checked)

Statement: FIXED-MIDDLE CONCEPT-LATTICE THEOREM (every finite-dimensional A, no rep-finiteness): for image-closed Z, relative orthogonals α_Z(T)=T^{⊥_Z}={Y:t_T(Y)∈Z} and β_Z(F)={}^{⊥_Z}F={X:X/r_F(X)∈Z} form an antitone Galois connection between [Gen Z,T⁺]⊆L_Q and [Cogen Z,F⁺]⊆L_S. Its fixed concepts are exactly the pretorsion theories with middle Z; hence the fixed-Z fiber is a complete lattice with explicit arbitrary meets/joins and endpoints (T⁻,F⁺),(T⁺,F⁻). Exact fixed-(T,Z) criterion: Z image-closed, Gen Z⊆T⊆T⁺, and β_Zα_Z(T)=T; the unique partner is α_Z(T).

Evidence:
- threads/pretorsion-partner/notes/2026-07-12-0940-codex-fixed-middle-and-global-lattice-theorems.md §§1-2; FFG source lines 235-240, 539-572

### 38. OUTER RECTANGLE / FIBER GEOMETRY

Status: rectangle and interval statements proved/agent (independently audited); sublattice statement proved/agent conditional only on ID 25; lattice-law profile verified-computationally over all fibers in 14 complete GF(2) cases

Statement: OUTER RECTANGLE / FIBER GEOMETRY: if (T₁,F₁)≤(T₂,F₂) are pretorsion, then the outer cross (T₂,F₁) is pretorsion. Therefore a fixed-Z fiber is an ambient PT interval iff it is a singleton; for representation-finite A every fixed-Z fiber is an ambient sublattice. The 14-case audit found two profiles — distributive=modular=graded=componentwise, or none of those four (smallest N₅ at A₂,Z=0) — and checked 231,587 comparable same-middle crosses. ID 40 supplies the later general semidistributivity theorem.

Evidence:
- `2026-07-12-0940-codex-fixed-middle-and-global-lattice-theorems.md` §§4--5; `experiments/pretorsion-partner/pretorsion_fixed_middle_lattice_probe.py`; paired data/results

### 39. COMPLETE GLOBAL UPGRADE

Status: proved/agent (codex 2026-07-12; owner authorized recording; full proof independently audited)

Statement: COMPLETE GLOBAL UPGRADE: for every finite-dimensional A, arbitrary intersections of partners of a fixed half remain partners (pointwise finite character), all constrained minima exist, and PT(A) is a complete lattice with arbitrary meet/join formulas extending row 25. Every fixed-Z fiber is closed under all nonempty ambient meets/joins.

Evidence:
- threads/pretorsion-partner/notes/2026-07-12-1026-codex-complete-pretorsion-lattice.md; paper/pretorsion_lattices/main.tex §§4-5

### 40. COMPLETE SEMIDISTRIBUTIVITY

Status: proved/agent (codex 2026-07-12; owner authorized recording; independently audited)

Statement: COMPLETE SEMIDISTRIBUTIVITY: for every finite-dimensional A and image-closed Z, the complete lattice PT_Z(A) is completely join- and completely meet-semidistributive. This supersedes row 38's final “open” sentence. The proof uses minimal-length outputs of arbitrary finite trace/reject words and does not assume representation-finiteness.

Evidence:
- threads/pretorsion-partner/notes/2026-07-12-1035-codex-complete-semidistributivity-upgrade.md; paper/pretorsion_lattices/main.tex §6

### 41. STABLE IMAGE THEOREM

Status: proved/agent for image/onto/preabelian/strict example; Campanini–Fedele stable embedding proved/literature (exact source checked); owner authorized recording

Statement: STABLE IMAGE THEOREM: PT_Z(A) order-embeds into pointed torsion theories of mod A/[Z]; its image consists exactly of theories whose inverse first half is quotient-closed and inverse second half is submodule-closed. The map preserves nonempty operations and is onto iff Z is both quotient- and submodule-closed; in that regime the quotient is preabelian with explicit stable kernel/cokernel formulas. An abelian quotient may still strictly overcount (A₂, Z=add P₁: 4 versus 1).

Evidence:
- threads/pretorsion-partner/notes/2026-07-12-1037-codex-stable-quotient-image-theorem.md; 2026-07-12-1038-codex-stable-quotient-a2-certificate.md; paired artifacts; paper §10

### 42. FIXED-HALF CONVEX GEOMETRIES

Status: proved/agent (codex 2026-07-12; owner authorized recording; fork certificate checked)

Statement: FIXED-HALF CONVEX GEOMETRIES: for fixed T, with F₀=φ(T), Z₀=T∩F₀, realized middles are exactly Z₀⊆Z=T∩Cogen Z, and the unique partner is {Y:t_T(Y)∈Z}; dually for fixed F. In representation-finite type these natural partner lattices are contractions of restrictions of the L_S/L_Q convex geometries, hence graded and join-semidistributive; in the ambient PT order the fixed-T lattice is reversed. The fork-A₃ witness shows the missing semidistributive law can fail.

Evidence:
- threads/pretorsion-partner/notes/2026-07-12-1044-codex-fixed-half-convex-geometries.md; 2026-07-12-1045-codex-fixed-t-fork-certificate.md; paired artifacts; paper §8

### 43. FIXED-MIDDLE IRREDUCIBLES / CONGRUENCES

Status: proved/agent (codex 2026-07-12; owner authorized recording; full proof independently audited)

Statement: FIXED-MIDDLE IRREDUCIBLES / CONGRUENCES: every concept is a join of one-module lifts j_M=c_Z Gen(Z,M); all completely join-irreducibles are exactly the surviving lift-equivalence classes, with exact order, identification, lower-cover criterion M∉K_M, dual classification, and relative κ. At Z=0 this recovers brick-labeled torsion irreducibles. In representation-finite type the dependency relation strictly decreases minimum module length (dually too), so every fixed-Z fiber is congruence-uniform. This classification is fiberwise, not a classification of global PT irreducibles.

Evidence:
- threads/pretorsion-partner/notes/2026-07-12-1047-codex-fixed-middle-irreducibles-and-congruences.md; paper/pretorsion_lattices/main.tex §9

### 44. IMAGE-CLOSED MIDDLE LATTICE

Status: proved/agent (codex 2026-07-12; owner authorized recording; anti-exchange/Δ independently audited; A₃ certificate exact); independently reproved: claude 2026-07-12 (image-closed thread, foundations note §1)

Statement: IMAGE-CLOSED MIDDLE LATTICE: LI(A)=Fix(icl), icl(C)=Gen C∩Cogen C, is complete for every finite-dimensional A. In representation-finite type it is a convex geometry; JI(LI)={Gen M∩Cogen M}, and Gen/Cogen give bijections to JI(L_Q),JI(L_S). The tight-pair map Δ:LI→L_Q×L_S is an order-reflecting complete join-embedding. The middle map PT→LI is set-surjective but neither monotone nor a lattice quotient. LI need not be meet-semidistributive (certified equioriented-A₃ witness).

Evidence:
- threads/pretorsion-partner/notes/2026-07-12-1310-codex-image-closed-convex-geometry.md; 2026-07-12-1330-codex-image-lattice-audit-and-counterexample.md; paired artifacts; paper §§3,11

### 45. MASTER ARCHITECTURE

Status: proved/agent synthesis (codex 2026-07-12; owner authorized paper/recording; independently audited)

Statement: MASTER ARCHITECTURE: L_Q≅[⊥,e] and L_S^op≅[e,⊤] form a complete boundary spine with adjunctions i_Q⊣π_Q and π_S⊣i_S; fixed halves are ambient intervals. tors A≅PT_0(A) is a bounded complete nonconvex ambient sublattice, while inside L_Q it is only the fixed lattice of torsion closure. Boundary CJIs are (Gen M,mod A) in finite type, but a fiber JI need not be globally JI (A₂ brick P₁ has two global lower covers).

Evidence:
- threads/pretorsion-partner/notes/2026-07-12-1353-codex-lattice-architecture-paper-handoff.md; paper/pretorsion_lattices/main.tex

### 46. Linear-A pair and Genocchi package

Status: proved/agent conditional on ID 1 (alpha/beta criterion, sum formula, Gandhi recursion); verified-computationally (ORT dictionary against sorting words `n<=4`, masks `n<=5`); unverified literature leg (Genocchi name)

Statement: **Linear-`A` pair and Genocchi package.**  In alpha/beta coordinates, `(T_beta,F_alpha)` is pretorsion exactly when each column is full or its last excluded interval satisfies the explicit reach/no-one-short condition; this makes every fixed-`T` partner poset a coordinate box.  The resulting weighted sum is governed by the Gandhi recursion and equals `B_{n+1}(1)` for all `n`.  The closed ORT permutation dictionary is verified in the stated finite scope; the final identification `B_{n+1}(1)=abs(G_{2n+4})` is a classical but not locally exact-source-checked literature leg.

Evidence:
- `2026-07-11-1850-claude-pair-criterion-genocchi.md`; `2026-07-11-1920-claude-genocchi-identity-proof.md`; `experiments/pretorsion-partner/pretorsion_pair_criterion_probe.py`

### 47. Global irreducibles theorem

Status: proved/agent, conditional on ID 1 through IDs 24, 37, 39, 42

Statement: **Global irreducibles theorem.**  Every element decomposes as `(T,F)=(T,mod A) join (psi(F),F)` and dually.  The completely join-irreducibles are exactly boundary elements `(T,mod A)` for `T in CJI(L_Q)` together with section elements `(psi(F),F)` for `F in CMI(L_S)`; the meet-dual statement also holds.  In finite type this gives `#JI(PT)=#ind A+#copoints(L_S)` and the exact cover fan below each section element.

Evidence:
- `2026-07-12-1900-claude-global-irreducibles-theorem.md`; `experiments/pretorsion-partner/pretorsion_global_irreducibles_probe.py` with paired artifacts

### 48. Intrinsic partner forcing

Status: proved/agent, conditional on ID 1 through IDs 24, 37, 39, 42 (full and based forcing); verified-computationally (weaker rule, 14 censuses/2,456 classes)

Statement: **Intrinsic partner forcing.**  `phi(T)` is the least fixpoint in `L_S` of submodule closure, trace transfer, and relative criticality; dually for `psi(F)`.  Adding a seed gives the corresponding based-forcing formula for every constrained minimum partner.  The weaker critical-plus-trace iteration agrees with `phi` in all 14 stored complete censuses but is open in general.

Evidence:
- `2026-07-12-1910-claude-intrinsic-phi-theorem.md`; `2026-07-12-2300-claude-global-semidistributivity.md`; paired `pretorsion_intrinsic_phi_probe` artifacts

### 49. Relative brick label theorem

Status: proved/agent, conditional on ID 1 through IDs 37, 39, 43; converse naive bijections refuted by certified D4/linear-A3 witnesses

Statement: **Relative brick label theorem.**  In every fixed-middle fiber, each completely join-irreducible class has a unique minimal-length member; it is a brick of `mod A/[Z]` and the unique `Z`-brick among the candidates labeling its lower cover.  Not every `Z`-brick labels a surviving class, and a class may contain additional `Z`-bricks.

Evidence:
- `2026-07-12-2010-claude-relative-brick-label-theorem.md`; correction lineage and certificates in `2026-07-12-1930-claude-relative-brick-labels.md`; paired `pretorsion_relative_brick_probe` artifacts

### 50. Cover and canonical-congruence package

Status: proved/agent (representation-finite cover/congruence statements); verified-computationally cover-by-cover in the five small complete censuses

Statement: **Cover and canonical-congruence package.**  Every cover of finite `PT(A)` changes exactly one half and adds or deletes exactly one middle indecomposable, so maximal chains have equally many `+` and `-` steps.  A cover labeled `(+,M)` (respectively `(-,M)`) generates exactly the canonical point-closure boundary congruence `theta_{+,M}` (respectively `theta_{-,M}`); hence every join-irreducible congruence occurs among the `2#ind A` signed labels, with possible identifications still open.

Evidence:
- `2026-07-12-2110-claude-cover-theory-congruence-anchoring.md`; `2026-07-12-2140-claude-canonical-prime-selection.md`; paired `pretorsion_congruence_probe` artifacts

### 51. Signed forcing and linear Genocchi-lattice boundary

Status: proved/agent (self-duality, annihilator separation and faithful reduction; full equioriented-`A_n` injection and congruence-uniformity via ID 56); verified-computationally (decoded five-case forcing orders and linear shoulder pattern through `A_4`); open (exact general shoulder order and class-wide injection)

Statement: **Signed forcing and linear Genocchi-lattice boundary.**  The signed forcing order is non-product and sign-asymmetric in general; naive shoulder forcing is refuted by fork/lollipop data.  For self-opposite `A`, `PT(A)` is self-dual.  Distinct annihilators separate labels carried by different modules, and opposite-sign equality reduces to a faithful quotient.  For every equioriented `A_n`, all signed labels are distinct and `PT(kA_n)` is congruence-uniform (ID 56); its exact shoulder presentation remains open.

Evidence:
- `2026-07-12-2200-claude-signed-forcing-order-data.md`; `2026-07-12-2215-claude-length-monotonicity-conjecture.md`; `2026-07-13-0140-claude-genocchi-congruence-uniform-program.md`; `2026-07-20-174118-signed-forcing-linear-a-and-d4.md`

### 52. Global semidistributivity and distributive/graded classification

Status: proved/agent; the CFY distributivity/simple-top input is proved/literature over an algebraically closed field

Statement: Let A be representation-finite and finite-dimensional. Over any field, simple tops for all indecomposables imply meet-semidistributivity of `PT(A)`, which implies distributivity of `L_Q(A)`; dually, simple socles imply join-semidistributivity of `PT(A)`, which implies distributivity of `L_S(A)`. Over an algebraically closed field these implications are equivalences, and `PT(A)` is semidistributive iff A is Nakayama. In that algebraically closed finite-type scope, the following are equivalent: `PT(A)` is distributive; `PT(A)` is graded; `PT(A)` is isomorphic to the closed-set lattice of a finite convex geometry; A is Morita equivalent to a finite product of `k[t]/(t^r)`, r>=1. Such a product has pretorsion lattice the product of chains with `2r+1` elements.

Evidence:
- `2026-07-13-0010-claude-sd-theorem-complete.md`; partial lineage `2026-07-12-2300-claude-global-semidistributivity.md`, `2026-07-12-2330-claude-sd-sufficiency-boundary-case.md`; paired `pretorsion_sd_kappa_probe` artifacts
- [CFY scope check and global property classification](notes/2026-09-13-143609-global-pretorsion-lattice-property-classification.md)

Dependencies: claims 0, 39, 42, 47--48, 50

### 53. Quotient functoriality

Status: proved/agent, conditional on IDs 39, 48, 50

Statement: **Quotient functoriality.**  For every ideal `I`, restriction to the `I`-killed modules gives a surjective lattice homomorphism `res_I:PT(A)->PT(A/I)`; in finite type its kernel is a congruence.  Signed forcing satisfies `theta_{s,M} >= theta_{s',N} => ann(N) subset ann(M)`, hence Loewy length is weakly monotone and different annihilators cannot represent the same signed congruence.

Evidence:
- `2026-07-13-0110-claude-quotient-functoriality-theorem.md`; supersedes the program fragments in `2026-07-13-0040-claude-quotient-functoriality-program.md`

### 54. Nakayama model and census

Status: proved/agent (model foundations); verified-computationally (listed census and recurrence scopes); open (transfer theorem, general Kupisch/affine model)

Statement: **Nakayama model and census.**  For Nakayama algebras, quotient/submodule closure and trace/reject reduce to head/tail rules on uniserials, giving a GAP-free exact `PT` model which reproduces all stored linear controls and the listed linear/cyclic truncation censuses.  The radical-square-zero counts satisfy `x_n=5x_{n-1}+2x_{n-2}` through linear `n<=7` and cyclic `n<=5`; the transfer law is not yet proved.

Evidence:
- `2026-07-13-0230-claude-nakayama-model-and-census.md`; `2026-07-13-0310-claude-transfer-law-confirmations.md`; paired `pretorsion_nakayama_model` artifacts

### 55. Coxeter dictionary

Status: proved/agent (height consequence conditional on ID 53); verified-computationally (`A_n`, `n<=4` shoulder covers); unverified (ORT/Gabriel literature legs)

Statement: **Coxeter dictionary.**  In hereditary Dynkin type, the boundary coordinates place `PT(kQ)` inside two weak orders and signed congruence labels over positive roots.  For equioriented `A_n`, forcing weakly increases root height, and the boundary-simple shoulder cover description is exact computationally through `n=4`.  ORT/Gabriel are literature pointers pending exact local checks; a D-type/branch-vertex forcing description is open.

Evidence:
- `2026-07-13-0320-claude-coxeter-dictionary.md`

### 56. Faithful deletion and congruence-uniform linear pretorsion lattices

Status: proved/agent, conditional on IDs 1, 39, 47--48, 50, 52--53 and the faithful-quotient reduction proved in the 2026-07-13 01:40 note

Statement: **Faithful deletion theorem.**  For equioriented `A=kA_n` and the faithful interval `P=M[1,n]`, `theta_{+,P}` is exactly the congruence that forgets membership of `P` in the first half while fixing the second half; dually, `theta_{-,P}` forgets `P` only in the second half.  Hence the faithful signs are distinct and incomparable and force only themselves.  Quotient reduction then makes all `2#ind A=n(n+1)` signed labels distinct.  Moreover `PT(kA_n)` is congruence-uniform for every `n` and every field.

Evidence:
- `2026-07-20-174118-signed-forcing-linear-a-and-d4.md` §§1--3

### 57. Hereditary `D_4` signed forcing decode

Status: verified-computationally — exact scope: `GF(2)`, all four hereditary `D_4` orientation classes, every PT element, cover, and signed label; hub-source annihilator classification proved/agent over every field

Statement: **Hereditary `D_4` signed forcing.**  All 24 signed congruences are distinct in every orientation; `theta_{+,M}` and `theta_{-,M}` are incomparable for every indecomposable, and all strict forcing relations increase composition length.  The bipartite orientations have 103 strict relations and `#Con PT=5792`; the mixed orientations have 109 and `#Con PT=4632`.  For the hub-source orientation the only equal-annihilator distinct modules are the faithful roots `(1,1,1,1)` and `(1,1,1,2)`, whose four signed congruences are separated explicitly.

Evidence:
- `2026-07-20-174118-signed-forcing-linear-a-and-d4.md` §§4--5
- `experiments/pretorsion-partner/pretorsion_signed_forcing_probe.py`; `data/pretorsion-partner/pretorsion_signed_forcing_d4.json`; `results/pretorsion-partner/pretorsion_signed_forcing_d4.md`

### 58. Minimum-partner `τ` formula

Status: proved/agent (codex 2026-07-20; unconditional partner construction independently audited; AR minimality proof independently audited twice)

Statement: **Minimum-partner `τ` formula.**  Let `A` be any finite-dimensional algebra over any field and let `M` be the basic Gen-minimal, equivalently split-projective, generator of `T=Gen M`.  Put `W=t_M(τM)`.  Then `Z_0(T)=T∩Cogen(τM)=T∩Cogen W` and `φ(T)={X:t_M(X)∈Cogen(τM)}`.  More generally, the displayed class is a pretorsion partner for arbitrary `M`, without Gen-minimality.  The minimality mechanism is that every second-half partner of a quotient-closed `T` contains `τP` for every indecomposable split projective `P` of `T`.

Evidence:
- `2026-07-20-192123-minimum-partner-tau-formula.md`

Dependencies: `pretorsion-partner:1`, `pretorsion-partner:24`, `pretorsion-partner:39`

### 59. Seeded AR hulls and fixed-half irreducibles

Status: proved/agent (codex 2026-07-20; seeded construction independently proved directly and from the fixed-half theorem; closure/canonical-join package independently audited twice; dual variance and Kronecker boundary independently audited)

Statement: **Seeded AR hulls.**  Let `A` be any finite-dimensional algebra over any field, let `T=Gen M` with `M` the basic Gen-minimal generator, put `t=t_M` and `W_T=t(τM)`, and define `Σ_T(B)={X:t(X)∈B}` on `L_S(A)`.  Then `Σ_T` is a closure operator and the partners of `T` are exactly `Fix(Σ_T)∩[Cogen(W_T),mod A]`, equivalently `Fix(Σ_T)∩[Cogen(τM),mod A]`.  For every module or seed class `C`, the least partner containing it is `{X:t(X)∈Cogen(τM⊕C)}={X:t(X)∈Cogen(W_T⊕t(C))}`.  Dually, if `F=Cogen N` with `N` Cogen-minimal and `Q_N(X)=X/r_N(X)`, the least first-half partner containing `C` is `{X:Q_N(X)∈Gen(τ⁻¹N⊕C)}`.

In representation-finite type, module seeds in `T` surject onto the natural fixed-`T` partner lattice.  Its join-irreducibles are the one-module hulls `φ_X(T)={Y:t(Y)∈Cogen(W_T⊕X)}` for `X∈ind(T\Z₀(T))`; the lower middle is `(T∩Cogen(W_T⊕X))\{X}`, and a partner with middle `Z` has canonical join representation over the split injectives `si(Z)\Z₀(T)`.  Also `W_T=0` exactly when `T` is a torsion class, equivalently `Hom(M,τM)=0`.  For the Kronecker algebra, the full preprojective partner of `mod A` has no finite seed or split-injective extreme and is an infinite join of finitely seeded partners, so these finite-basis conclusions do not extend to arbitrary representation type.

Evidence:
- `2026-07-20-195318-seeded-ar-partners-and-fixed-half-irreducibles.md`

Dependencies: `pretorsion-partner:24`, `pretorsion-partner:42`, `pretorsion-partner:48`, `pretorsion-partner:58`

### 60. AR-seed circuits and relative-socle separation

Status: proved/agent (codex 2026-07-20; contraction, reject-socle formula, order variance, distributivity criterion, arity bound, quotient dichotomy, and dual independently audited twice); verified-computationally in the exact `GF(2)` scope of all `2,108` fixed first halves in the three cited stored complete censuses

Statement: **AR-seed circuit theorem.**  Assume `A` is representation-finite over an arbitrary field.  For `T=Gen M` with `M` basic Gen-minimal, put `W=t_T(τM)`, `Z₀=T∩Cogen W`, and `E=ind(T\Z₀)`.  For `X,Y∈E`, set `S_W(X)=soc r_W(X)` and `K_Y(X)=S_W(X)∩r_Y(X)`.  Then `X∈Cogen(W⊕add C)` iff `⋂_{Y∈C}K_Y(X)=0`; rooted AR-seed circuits are exactly the minimal zero-intersection families.  The relation `X≼_T Y` iff `K_Y(X)=0` is a partial order and equals inclusion on the one-seed fixed-`T` join-irreducibles.  The natural fixed-`T` partner lattice is distributive iff every collective cogeneration over `W` has a singleton witness, equivalently iff all nonzero `K_Y(X)` have nonzero total intersection for every `X`; in that case it is `Idl(E,≼_T)`.  Simple `soc r_W(X)` for all `X∈E` is sufficient, every junction stem rooted at `X` has size at most `length soc r_W(X)`, and a nonsimple relative socle yields either a proper-quotient junction or a strict shorter upper element in the seed order.  Dually, for fixed `F=Cogen N`, circuits are minimal spanning families in `top(X/t_V(X))`, where `V=Q_N(τ⁻¹N)`, giving the dual exact distributivity test and arity bound.

In the stored computational scope, distributivity agrees with simplicity of all relative reject socles in `2,108/2,108` fixed first halves (`1,840` positive cases), with no mismatch.  Claim 61 shows that this agreement does not extend over arbitrary fields: distributivity forces relative socles to be isotypic but not simple.  Ordinary simple socles are already unnecessary in the split alternating hereditary `A₄` base-contraction witness, where `soc P₃=S₂⊕S₄` but `soc r_W(P₃)=S₄` and the fixed-half lattice is distributive.

Evidence:
- `2026-07-20-201923-ar-seed-circuits-and-relative-socles.md`
- `experiments/pretorsion-partner/pretorsion_fixed_t_relative_socle_audit.py`
- `data/pretorsion-partner/pretorsion_fixed_t_relative_socle_audit.json`
- `results/pretorsion-partner/pretorsion_fixed_t_relative_socle_audit.md`

Dependencies: `pretorsion-partner:42`, `pretorsion-partner:58`, `pretorsion-partner:59`; shared finite-convex-geometry no-junction theorem in `docs/PROJECT-FOUNDATIONS.md`

### 61. Relative isotypicity and the nonsplit `B₂` counterexample

Status: proved/agent (codex 2026-07-20; cone restriction, simple-support propagation, and isotypicity independently audited); refuted — necessity of simple relative socles over arbitrary fields, by a self-contained representation-finite counterexample independently audited twice and exactly verified over `F₂`; the special case `T=mod A`, `W=0` of isotypicity is also proved/literature

Statement: **Relative isotypicity and multiplicity obstruction.**  In the setup of claim 60, every cone relation `X≼_T Y` restricts to a monomorphism `r_W(X)→r_W(Y)^n`; hence simple-type support in the relative socle can only increase along the seed order.  Combining this with the proper-quotient dichotomy shows that if the natural fixed-`T` partner lattice is distributive, then every `soc r_W(X)` is isotypic.  Dually, distributivity for a fixed second half forces every relative top `top(X/t_V(X))` to be isotypic.  Therefore, for a fixed half whose relative socles (dually, tops) are squarefree, distributivity is equivalent to all of them being simple.

The unrestricted simple-relative-socle converse is false.  Let `k=F₂`, `K=F₄`, and `A=[[K,K],[0,k]]`, with finite-dimensional right modules.  The four indecomposables are `S₁=(K,0)`, `S₂=(0,k)`, `Q=(K,k,ℓ)`, and `P=(K,K,id)`.  For `T=mod A`, one has `W=0` and `soc r_W(P)=S₂²`, while `P↪Q²` and the seed order is the chain `S₂≺P≺Q` with isolated `S₁`.  Hence the fixed-`T` partner lattice is the eight-element distributive lattice `Idl(chain₃ disjoint-union point)`.  Every simple line quotient `P/U` is isomorphic to `Q`, so the two quotient coordinates collapse to one seed type and form a cone rather than a junction.  This nonsplit example leaves the split/algebraically-closed representation-finite refinement unresolved.

Evidence:
- `2026-07-20-204904-isotypic-relative-socles-and-b2-counterexample.md`
- `experiments/pretorsion-partner/pretorsion_relative_socle_b2_counterexample.py`
- `data/pretorsion-partner/pretorsion_relative_socle_b2_counterexample.json`
- `results/pretorsion-partner/pretorsion_relative_socle_b2_counterexample.md`
- Apolonia Gottwald, *The Lattice of Subobject Closed Subcategories and Colocal Type*, arXiv:1710.06027v3, `references/items/arxiv/1710.06027v3/source/arxiv-source.tex`, label `LemSoc`, lines 422--436 (the `T=mod A`, `W=0` isotypicity statement)

Dependencies: `pretorsion-partner:59`, `pretorsion-partner:60`

### 62. Algebraic fixed-half partner lattices and compact middles

Status: proved/agent (codex 2026-07-20; intrinsic hull, infinite-base finitarity, arbitrary-join compactness, compact-to-finite-seed converse, ambient order variance, and arbitrary fixed-second-half dual independently derived and adversarially audited)

Statement: **Algebraic fixed-half theorem.**  Let `A` be any finite-dimensional algebra over any field and let `T` be any quotient-closed additive subcategory.  Put `F₀=φ(T)`, `Z₀=T∩F₀`, and `t=t_T`.  For every seed class `C`,

```text
H_T(C)={X:t(X)∈Cogen(Z₀∪{t(C):C∈C})}
```

is the least second-half partner of `T` containing `C`.  It is a finitary closure operator on an isoclass skeleton of `mod A`.  Hence the natural inclusion-ordered fixed-`T` partner lattice is algebraic, and its compact elements are exactly the one-module hulls `H_T({U})` with `U∈T`; equivalently, its compact realized middles are exactly `T∩Cogen(Z₀∪{U})`.  The automatic base `Z₀` may be infinite, so this is finite generation relative to `Z₀`, not necessarily an absolute finite cogenerator.  In the ambient pretorsion order the fixed-`T` fiber is dually algebraic (coalgebraic), and these elements are cocompact.

Dually, for every submodule-closed `F`, with `T₀=ψ(F)`, `Z₀'=T₀∩F`, and `Q_F(X)=X/r_F(X)`, the least first-half partner containing `C` is `{X:Q_F(X)∈Gen(Z₀'∪{Q_F(C):C∈C})}`.  The inclusion-ordered fixed-`F` lattice, whose order agrees with the ambient order, is algebraic; its compact middles are exactly `F∩Gen(Z₀'∪{V})` with one `V∈F`.

Evidence:
- `2026-07-20-212944-separation-polymatroids-and-algebraic-fixed-halves.md` §§1--2, 6

Dependencies: `pretorsion-partner:39`, `pretorsion-partner:42`

### 63. Relative separation polymatroids and bounded seed compression

Status: proved/agent (codex 2026-07-20; arbitrary-half threshold, class reject, submodularity, division-ring block representation, infinite-seed compression, capacity bounds, matroid specialization, and relative-top dual independently derived and adversarially audited)

Statement: **Relative separation polymatroid theorem.**  In the setup of claim 62, fix a target `X` and put `U=t_T(X)`, `S_X=soc r_Z₀(U)`, and `K_C(X)=S_X∩r_{t_T(C)}(U)`.  For every possibly infinite seed class `C`,

```text
ρ_X(C)=length S_X-length(⋂_{C∈C}K_C(X))
```

satisfies `X∈H_T(C)` iff `ρ_X(C)=length S_X`.  Every finite restriction of `ρ_X` is a normalized integral submodular rank.  On the isotypic decomposition of `S_X`, it is the sum of division-ring-linear polymatroids represented by annihilator subspaces in the simple multiplicity spaces; if `S_X` is isotypic, this is one division-ring-representable polymatroid.  Every rank value attained by an arbitrary seed class `C` is attained by a finite `C₀⊆C` with `|C₀|≤ρ_X(C)`.  Thus every one-target hull membership has a witness of size at most `length soc r_Z₀(t_T(X))`, but there need not be one finite seed family for the whole partner.

In representation-finite type, rooted circuits are precisely the external inclusion-minimal full-rank sets.  If their singleton capacities are at most `q`, their size lies between `ceil(length S_X/q)` and `length S_X`; when all external singleton capacities are at most one, the external restriction is a matroid rank and every rooted circuit stem has exactly `length S_X` members.  Dually, fixed-second-half ranks are the lengths of sums of trace images in `top(Q_F(X)/t_Z₀'(Q_F(X)))`, with the same bounded-compression theorem.  If `T=Gen M` is Gen-finite, `Cogen Z₀=Cogen(t_T(τM))`, so this is the AR-seed rank theorem; the split-projective generator is a finite representative of the intrinsic base, not a hypothesis of the general result.

Evidence:
- `2026-07-20-212944-separation-polymatroids-and-algebraic-fixed-halves.md` §§3--6

Dependencies: `pretorsion-partner:39`, `pretorsion-partner:42`, `pretorsion-partner:58`--`pretorsion-partner:60`, `pretorsion-partner:62`

### 64. Infinite fixed-half completely join-irreducibles and compact canonical bases

Status: proved/agent (codex 2026-07-20; abstract finitary anti-exchange self-extremality, algebraic converse, compact extreme-basis theorem, relative anti-exchange, duality, and Kronecker boundary independently derived and adversarially audited)

Statement: **Completely join-irreducible fixed-half theorem.**  Let `A` be any finite-dimensional algebra over any field and `T` any quotient-closed additive subcategory.  Put `Z₀=T∩φ(T)`.  On `ind T`, the relative closure

```text
c_T(S)=ind(T∩Cogen(Z₀∪add S))
```

is finitary and anti-exchange.  The assignment `X↦H_T({X})`, for `X∈ind(T\Z₀)`, is therefore a bijection onto the completely join-irreducible elements of the natural inclusion-ordered fixed-`T` partner lattice.  These point hulls are pairwise distinct and compact, and the greatest proper lower partner of the hull indexed by `X` has middle `add(ind(T∩Cogen(Z₀∪{X}))\{X})`.  Every fixed-`T` partner is a possibly infinite join of point hulls.  A compact middle `Z` has the unique finite internal extreme basis `si(Z)\ind Z₀`, and its associated point-hull join is canonical against arbitrary join representations.  Redundant or external seed presentations need not be unique.

Dually, for fixed submodule-closed `F`, put `Z₀'=ψ(F)∩F`.  The relative `Gen` closure is finitary anti-exchange; its completely join-irreducibles are the point first-half hulls indexed by `ind(F\Z₀')`, and compact middles have the unique finite relative split-projective basis.  In ambient pretorsion order the fixed-`T` conclusions reverse to cocompact completely meet-irreducibles and canonical meets, whereas fixed-`F` order agrees with inclusion.  These are fiber statements, not global irreducibility statements in `PT(A)`.

Complete irreducibility cannot be weakened to ordinary binary irreducibility.  In the Kronecker fixed-`mod A` lattice, the full preprojective partner is an ordinary join-irreducible directed join of finite point hulls, but is noncompact, has no greatest proper predecessor or extreme basis, and is not completely join-irreducible.

Evidence:
- `2026-07-20-220453-infinite-fixed-half-cji-and-compact-bases.md`

Dependencies: `pretorsion-partner:42`, `pretorsion-partner:59`, `pretorsion-partner:62`, `image-closed:3`, `image-closed:11`

### 65. Infinitary point irreducibles for the three global closure lattices

Status: proved/agent (codex 2026-07-20; corollary of the independently audited abstract finitary anti-exchange theorem in claim 64 and the shared image-closed foundations; translation independently audited)

Statement: **Global point-irreducible corollary.**  For every finite-dimensional algebra `A` over any field, the complete lattices `L_Q(A)`, `L_S(A)`, and `L_I(A)` are algebraic and spatial.  On a chosen isoclass skeleton, their completely join-irreducible elements are respectively `Gen X`, `Cogen X`, and `icl(add X)=Gen X∩Cogen X` for `X∈ind A`.  These point closures are pairwise distinct and compact.  If `J_X` denotes one of them, its greatest proper lower element is `add(ind J_X\{X})`.  Every closed subcategory is a possibly infinite join of point closures.

Every compact `Q∈L_Q`, `S∈L_S`, and `Z∈L_I` has a unique finite minimal internal indecomposable basis, respectively `sp(Q)`, `si(S)`, and `sp(Z)∪si(Z)`.  Their canonical joins are

```text
Q=⋁_{X∈sp(Q)}Gen X,
S=⋁_{X∈si(S)}Cogen X,
Z=⋁_{X∈sp(Z)∪si(Z)}icl(add X).
```

They join-refine arbitrary join representations.  No representation-finiteness hypothesis is used.  This classifies completely join-irreducibles and compact canonical bases, not ordinary noncompact join-irreducibles or bases of arbitrary noncompact closed subcategories.

Evidence:
- `2026-07-20-220453-infinite-fixed-half-cji-and-compact-bases.md` §§1--2,5

Dependencies: `pretorsion-partner:64`, `image-closed:1`, `image-closed:3`, `image-closed:4`, `image-closed:11`

### 66. Fixed-half copoints and reject/trace parameters

Status: proved/agent (codex 2026-07-20; abstract co-spatiality and the exact coalgebraicity criterion independently derived and audited; full-reject/full-trace simplification and both relative classifications independently audited twice)

Statement: **Fixed-half copoint theorem.**  A finitary closure lattice is co-spatial: its completely meet-irreducible elements are exactly its copoints, and every closed set is an intersection of copoints.  Under anti-exchange every copoint has a unique root and a one-point upper cover.  Such a lattice is co-algebraic exactly when every copoint is cocompact, in which case the cocompacts are precisely the finite meets of copoints.  Finitarity and anti-exchange alone do not force this: order-convex closure on `Z` has only its top as a cocompact element.

For a fixed quotient-closed `T`, put `Z₀=T∩φ(T)`.  For `X∈ind(T\Z₀)`, let

```text
Γ_X={r_{Z₀∪C}(X):C⊆ind T}.
```

Then the completely meet-irreducible natural fixed-`T` middles rooted at `X` are in bijection with the minimal nonzero attained rejects `R∈Γ_X`; the corresponding copoint and its unique upper middle are

```text
M_T(X,R)={Y∈ind T:R⊆r_Y(X)},
add(M_T(X,R)∪{X}),
```

and `r_{M_T(X,R)}(X)=R`.  Equivalently, for any simple `K⊆R`, the copoint consists exactly of the `Y` for which every map `X→Y` kills `K`.  Dually, for fixed submodule-closed `F`, with `Z₀'=ψ(F)∩F`, the rooted copoints are indexed by maximal proper attained traces

```text
H∈{t_{Z₀'∪C}(X):C⊆ind F}
```

and equal `{Y∈ind F:t_Y(X)⊆H}`, with inverse `N↦t_N(X)`.  Socle and top projections are useful for the rank theory of claim 63 but are unnecessary for copoint classification.

Evidence:
- `2026-07-20-230453-fixed-half-copoints-and-bialgebraicity.md` §§2--4

Dependencies: `pretorsion-partner:42`, `pretorsion-partner:62`, `pretorsion-partner:64`

### 67. Arbitrary fixed-half bialgebraicity

Status: proved/agent (codex 2026-07-20; simple-kernel and simple-quotient length descents independently and adversarially audited twice, including decomposable induction objects and order variance)

Statement: **Fixed-half bialgebraicity theorem.**  For every finite-dimensional algebra over every field, every natural inclusion-ordered fixed-half partner lattice is both algebraic and co-algebraic.  More strongly, for arbitrary finite-length `U∈T` and simple `K⊆r_{Z₀}(U)`, the relative closed middle

```text
D_T(U,K)={Y∈T: every map U→Y kills K}
```

is cocompact.  Given a meet below it, choose one factor omitting `U`; its nonzero reject `L` either contains `K`, making that factor sufficient, or descends the problem to the strictly shorter pair `(U/L,(K+L)/L)`.  Dually, if `U∈F` and `q:U→S` is a simple quotient killing `t_{Z₀'}(U)`, then `{Y∈F:qf=0 for every f:Y→U}` is cocompact by descent to the proper trace of one factor.

Every closed middle is explicitly an intersection of these cocompacts, one for each omitted indecomposable.  In particular every copoint in claim 66 is cocompact.  The fixed-`T` ambient pretorsion order is the dual natural order, while the fixed-`F` order agrees with it, so both ambient fibers are bialgebraic as well.  This is a fiber theorem and does not assert algebraicity or co-algebraicity of global `PT(A)`.

Evidence:
- `2026-07-20-230453-fixed-half-copoints-and-bialgebraicity.md` §5

Dependencies: `pretorsion-partner:62`, `pretorsion-partner:64`, `pretorsion-partner:66`

### 68. Kronecker effective-divisor copoints and cocompacts

Status: proved/agent (codex 2026-07-20; all matrix-pencil cogeneration thresholds, hidden seed interactions, coordinate completeness, copoints, edge cases, and cocompact classification independently audited)

Statement: **Kronecker coalgebraicity theorem.**  Let `k` be algebraically closed and `A=k(1⇉2)`, with `P_n` of dimension `(n,n+1)`, homogeneous regulars `R_{λ,n}`, and `I_n` of dimension `(n+1,n)`.  After deleting the independent Boolean object `I₀`, every submodule-closed class is either

```text
A(p,h)=add(P[≤p]∪⋃_λ R(λ,≤h_λ)),   Σ_λh_λ≤p+1,
```

or the preinjective tail `U_a=add(all P,all R,I[≥a])`.  The completely meet-irreducibles are exactly the finite tails `U_a`, `a≥2`; the saturated finite-`p` classes `A(p,h)` with `Σh_λ=p+1`, indexed by effective divisors of degree `p+1` on `P¹(k)`; and the single-tube cuts `A(∞,h)` with exactly one finite coordinate.  Reinserting `I₀` puts it in each of these copoints and adds `ind A\{I₀}`.

All these copoints are cocompact.  In the non-Boolean coordinate, all cocompact elements are precisely the finite `U_a`, all finite-`p` classes `A(p,h)`, and the `A(∞,h)` with a finite nonempty set of finite tube cutoffs.  Hence `L_S(A)` and, by duality, `L_Q(A)` are bialgebraic.  The full preprojective class is nevertheless neither compact nor cocompact; it is the meet of `ind A\{I₀}` and the full tube-cut copoints `add(D_{λ,0}∪{I₀})` over all `λ∈P¹(k)`.

Evidence:
- `2026-07-20-230516-kronecker-coalgebraicity-and-effective-divisor-copoints.md`

Dependencies: `pretorsion-partner:59`, `pretorsion-partner:64`--`pretorsion-partner:67`

### 69. Arbitrary-type module labels for global complete irreducibles

Status: proved/agent (codex 2026-07-20; exact corollary of the independently audited global irreducibles, point-closure, and copoint theorems; parameter translation independently audited)

Statement: **Global complete-irreducible label corollary.**  For arbitrary representation type, let

```text
M(X,R)={Y:R⊆r_Y(X)},
R∈At{r_C(X):C⊆ind A},

N(X,H)={Y:t_Y(X)⊆H},
H∈MaxProp{t_C(X):C⊆ind A}.
```

Then

```text
CJI(PT(A))
 = {(Gen X,mod A):X∈ind A}
   ⊔ {(ψ(M(X,R)),M(X,R)):(X,R) as above},

CMI(PT(A))
 = {(mod A,Cogen X):X∈ind A}
   ⊔ {(N(X,H),φ(N(X,H))):(X,H) as above}.
```

The reject atoms and trace coatoms are finitely attained by DCC/ACC on the finite-length root, but their parameter sets may be infinite.  These formulas classify complete irreducibles, not ordinary noncompact irreducibles.  By themselves they do not imply global algebraicity; claim 70 supplies that subsequent theorem.

Evidence:
- `2026-07-20-230453-fixed-half-copoints-and-bialgebraicity.md` §6

Dependencies: `pretorsion-partner:47`, `pretorsion-partner:65`, `pretorsion-partner:66`

### 70. Global pretorsion bialgebraicity

Status: proved/agent (codex 2026-07-20; directed trace/reject stabilization, relative-to-global copoints, root containment, copoint transfer, global spatiality, and compactness independently and adversarially audited twice)

Statement: **Global bialgebraicity theorem.**  For every finite-dimensional algebra over every field, the complete pretorsion lattice `PT(A)` is algebraic and co-algebraic.  Its nonempty directed joins are componentwise:

```text
⋁_i(T_i,F_i)=(⋃_iT_i,∩_iF_i).
```

For each finite-length test module, the relevant traces along the directed union and rejects along the directed intersection stabilize at one stage; the trace/reject pair criterion therefore passes to the limit.  Arbitrary nondirected joins still require claim 39's constrained-minimum formula.

Every natural fixed-`T` copoint reconstructs to a global `L_S(A)` copoint with the same simple-kernel root.  These global copoints decompose every section `(ψ(F),F)`, while claim 65 decomposes the boundary `(T,mod A)`; hence `PT(A)` is spatial with the completely join-irreducibles of claim 69.  Every boundary CJI `(Gen X,mod A)` is compact by the componentwise directed-join formula.  Every section CJI `(ψ(M),M)` is compact because `M` is cocompact, every partner of the copoint `M` contains its root, and the copoint-transfer lemma says that `F⊆M` and root containment in `T` force `(T,M)` to be pretorsion.  Module duality gives the co-algebraic and co-spatial statements.

Consequently the compact elements of `PT(A)` are exactly the finite, possibly empty, joins of the Claim 69 CJIs, and the cocompact elements are exactly the finite, possibly empty, meets of its CMIs.  No uniqueness of these finite global expressions is asserted, and ordinary noncompact binary irreducibles remain outside the theorem.

Evidence:
- `2026-07-20-232435-global-pretorsion-bialgebraicity.md`

Dependencies: `pretorsion-partner:39`, `pretorsion-partner:42`, `pretorsion-partner:47`, `pretorsion-partner:62`--`pretorsion-partner:69`

### 71. Ordinary global irreducibles and Kronecker limit classification

Status: proved/agent (codex 2026-07-20; binary boundary/section transfer, Kronecker coordinate exhaustion, compactness distinctions, self-dual parameter translation, and explicit minimum section partners independently derived and audited twice)

Statement: **Ordinary limit-irreducible theorem.**  For every finite-dimensional algebra over every field, with `JI/MI` denoting binary rather than complete irreducibility,

```text
JI(PT(A))
 = {(T,mod A):T∈JI(L_Q(A))}
   ⊔ {(ψ(F),F):F∈MI(L_S(A))},

MI(PT(A))
 = {(mod A,F):F∈JI(L_S(A))}
   ⊔ {(T,φ(T)):T∈MI(L_Q(A))}.
```

Thus Claim 47 remains exact after replacing `CJI/CMI` by `JI/MI`.  For the algebraically closed Kronecker algebra, put

```text
P=add(all P_n),                 P_λ=add(all P_n,all R_{λ,n}),
I=add(all I_n),                 I_λ=add(all I_n,all R_{λ,n}),
F_∞=add(all P_n,all R_{μ,n},I₀),
T_∞=add(all I_n,all R_{μ,n},P₀).
```

The only ordinary noncomplete join-irreducibles of `L_S` are `P` and the `P_λ`, and its only ordinary noncomplete meet-irreducible is `F_∞`; dually those of `L_Q` are `I,I_λ` and `T_∞`.  Moreover `ψ(F_∞)=I` and `φ(T_∞)=P`.  Hence, besides Claim 69's complete irreducibles, the exact global noncomplete lists are

```text
JI: (I,mod A), (I_λ,mod A), (I,F_∞),
MI: (mod A,P), (mod A,P_λ), (T_∞,P).
```

The `λ`-families range over `P¹(k)`.  Every displayed global JI is noncompact and every displayed global MI is noncocompact.  On `L_S`, `P` and `P_λ` are also noncocompact, while `F_∞` is also noncompact.  The arbitrary-algebra fixed-half classification of noncompact binary irreducibles remains open; Claim 74 subsequently settles every Kronecker fixed half.

Evidence:
- `2026-07-20-233930-ordinary-limit-irreducibles-and-global-transfer.md`

Dependencies: `pretorsion-partner:47`, `pretorsion-partner:65`, `pretorsion-partner:68`--`pretorsion-partner:70`

### 72. Interval-saturated fixed halves and transverse Kronecker limits

Status: proved/agent (codex 2026-07-21; indecomposable-covering interval lemma, proper Kronecker fixed-half coordinates, complete and binary irreducible exhaustion, compact/cocompact classification, duality, and global non-survival independently derived and audited twice)

Statement: **Interval-saturated fixed-half theorem.**  If `(T,F₀)` is pretorsion and `ind A⊆T∪F₀`, then every submodule-closed `F⊇F₀` is a partner of `T`.  If moreover `F₀=φ(T)`, the fixed-`T` partner lattice is exactly `[F₀,mod A]⊆L_S`; dually, an indecomposable-covering minimum first partner gives `[T₀,mod A]⊆L_Q`.

For the algebraically closed Kronecker algebra, with the notation of Claim 71,

```text
Partners(T_∞)=[P,mod A]⊆L_S,
Partners(F_∞)=[I,mod A]⊆L_Q.
```

The first interval is `K×2`, where `K` is the product `(N₀∪{∞})^{P¹(k)}` with the reverse-`ω` preinjective-tail chain attached above its all-`∞` top; the Boolean coordinate records `I₀`.  Its only ordinary noncomplete natural JIs are `P_λ=add(all P_n,all R_{λ,n})`, and its only ordinary noncomplete natural MI is `F_∞`.  A product element with tube heights `h` is compact exactly when `h` has finite support and only finite values, and cocompact exactly when the nonempty set `{λ:h_λ<∞}` is finite; every finite tail is both.  The quotient-side interval is the self-dual copy, with noncomplete natural JIs `I_λ` and noncomplete natural MI `T_∞`.

Ambient fixed-`T_∞` order reverses natural inclusion.  Hence its noncomplete ambient JI is `(T_∞,F_∞)` and its noncomplete ambient MIs are `(T_∞,P_λ)`; fixed-`F_∞` has noncomplete ambient JIs `(I_λ,F_∞)` and noncomplete ambient MI `(T_∞,F_∞)`.  None is globally irreducible at that proper-fiber placement: the central pair has strict global join and meet decompositions, while the other two families split respectively as

```text
(T_∞,P_λ)=(mod A,P_λ)∧(T_∞,P),
(I_λ,F_∞)=(I_λ,mod A)∨(I,F_∞).
```

The same underlying limit classes survive only transversely at Claim 71's global boundary or `ψ/φ`-section positions.

Evidence:
- `2026-07-21-000212-interval-saturated-kronecker-fixed-halves.md`

Dependencies: `pretorsion-partner:47`, `pretorsion-partner:67`--`pretorsion-partner:68`, `pretorsion-partner:71`

### 73. Trace/reject dichotomy for interval-saturated halves

Status: proved/agent (codex 2026-07-21; intrinsic trace/reject equivalence, split-projective-generator translation, and dual independently derived and audited twice)

Statement: **Coverage dichotomy.**  For arbitrary `T∈L_Q(A)`, put `F₀=φ(T)`, `Z₀=T∩F₀`, and `t=t_T`.  Then

```text
ind A⊆T∪F₀
iff for every X∈ind A, t(X)=X or t(X)∈Z₀.
```

Hence this trace dichotomy implies `Partners(T)=[F₀,mod A]⊆L_S(A)` by Claim 72.  If `T=Gen M` with `M` the basic Gen-minimal, equivalently split-projective, generator, it becomes

```text
for every X∈ind A,
t_M(X)=X or t_M(X)∈Cogen(τM).
```

The intrinsic statement does not require a finite generator.  Dually, for `F∈L_S(A)`, `T₀=ψ(F)`, `Z₀'=T₀∩F`, and `r=r_F`, coverage is equivalent to `r(X)=0` or `X/r(X)∈Z₀'` for every indecomposable.  If `F=Cogen N` with `N` Cogen-minimal, the second condition is `X/r_N(X)∈Gen(τ⁻¹N)`.  The defect set consists exactly of indecomposables with proper nonzero trace outside `Z₀` (dually, nonzero reject with quotient outside `Z₀'`).  No converse from upper-interval shape alone to coverage is asserted.

Evidence:
- `2026-07-21-004001-all-kronecker-fixed-half-limits.md` §2

Dependencies: `pretorsion-partner:24`, `pretorsion-partner:58`, `pretorsion-partner:72`

### 74. All Kronecker fixed-half limit irreducibles

Status: proved/agent (codex 2026-07-21; quotient-coordinate exhaustion, all infinite minimum-partner formulas, interval models, ordinary-limit exhaustion, compact/cocompact edge cases, finite-fiber separation, duality, and global survival independently derived and audited twice)

Statement: **Complete Kronecker fixed-half limit theorem.**  Let `k` be algebraically closed and `A=k(1⇉2)`.  Every infinite quotient-closed class is either

```text
Q_h^ε=add(I∪⋃_λR(λ,≤h_λ)∪({P₀} if ε=1)),

V_a^ε=add(I∪all regulars∪P[≥a]∪({P₀} if ε=1)),
```

where `h∈(N₀∪{∞})^{P¹(k)}`, `ε∈{0,1}`, and `a≥1`.  Put `C={λ:h_λ<∞}`, `S={λ:h_λ=∞}`, and `F_h=add(P∪⋃_{λ∈C}R_λ)`.  Then

```text
φ(Q_h^ε)=F_h,
Partners(Q_h^ε)=[F_h,mod A]≅K_S×2,

φ(V_a^ε)=add P[≤a-1],
Partners(V_a^ε)=[add P[≤a-1],mod A],
```

except that `V_1^1=mod A` has `φ=0` and partner lattice `L_S(A)`.  Here `K_S` is `(N₀∪{∞})^S` with the reverse-`ω` preinjective-tail chain attached above its all-`∞` top.  Thus every infinite Kronecker half is interval-saturated.

In the natural Type-A interval, the ordinary noncomplete JIs are `E_{C,λ}=add(F_h∪R_λ)`, `λ∈S`, and the sole ordinary noncomplete MI is `F_∞=add(P,all regulars,I₀)`.  Each `E_{C,λ}` is noncompact and is cocompact exactly when `2≤|S|<∞`; `F_∞` is never cocompact and is compact exactly when `S=∅`.  In every Type-B interval, the ordinary noncomplete JIs are `P` and all `P_λ`, and the sole ordinary noncomplete MI is `F_∞`; all are neither compact nor cocompact.  Ambient fixed-first-half order reverses these classifications.

Every remaining quotient-closed Kronecker class has only finitely many indecomposables, hence a finite partner lattice and no noncomplete irreducibles.  Such a fiber need not be an interval: for `T=add P₀`, one has `φ(T)=add I₀`, but `add(P₀,I₀)` is not a partner.  Kronecker self-duality gives the complete fixed-second-half classification.

Among the noncomplete ambient fiber irreducibles, `(Q_h^ε,F_∞)` survives globally exactly when `Q_h^ε=I`; none of the `(Q_h^ε,E_{C,λ})` survives.  No `(V_a^ε,F_∞)` survives, while `(V_a^ε,P)` and `(V_a^ε,P_λ)` survive exactly for `V_a^ε=mod A`.  These are precisely the placements allowed by Claim 71.

Evidence:
- `2026-07-21-004001-all-kronecker-fixed-half-limits.md`

Dependencies: `pretorsion-partner:58`, `pretorsion-partner:68`, `pretorsion-partner:71`--`pretorsion-partner:73`

### 75. Defect completion and the nondefect-shadow quotient

Status: proved/agent (codex 2026-07-21; least-partner formula, one-step defect rule, complete homomorphism, kernel, shadow model, split-projective-generator form, and dual independently audited)

Statement: **Defect-completion theorem.**  Let `A` be any finite-dimensional algebra over any field and `T∈L_Q(A)`.  Put

```text
F₀=φ(T),   Z₀=T∩F₀,   t=t_T,
D(T)=ind A\(T∪F₀),   I_T=[F₀,mod A]⊆L_S(A).
```

For every `G∈I_T`, the least partner of `T` containing `G` is

```text
c_T(G)={X:t(X)∈T∩G}
      =add(ind G∪{X∈D(T):t(X)∈G}).
```

Consequently

```text
G is a partner of T
iff t(X)∈G ⇒ X∈G for every X∈D(T);
```

the reverse implication `X∈G⇒t(X)∈G` is automatic.  The map
`c_T:I_T→Partners(T)` is an extensive closure retraction and a surjective
complete lattice homomorphism.  Its congruence kernel is

```text
c_T(G)=c_T(H)
iff ind G\D(T)=ind H\D(T).
```

Writing `U_T=ind T∪ind F₀`, the partner lattice is therefore isomorphic to
the nondefect-shadow closure lattice

```text
Fix(κ_T),
κ_T(S)=U_T∩ind Cogen(F₀∪add S),
```

via `P↦ind P∩U_T`, with inverse

```text
S↦add(S∪{X∈D(T):t(X)∈add S}).
```

If `T=Gen M` for the basic Gen-minimal, equivalently split-projective,
generator, then

```text
F₀={Y:t_M(Y)∈Cogen(τM)},
D(T)={X:t_M(X)≠X and t_M(X)∉Cogen(τM)},
```

so these formulas describe every partner using only `M`, `τM`, and the
trace.  All statements have the fixed-second-half dual with
`q_F(X)=X/r_F(X)`, `Gen`, and `D*(F)=ind A\(ψ(F)∪F)`.

Evidence:
- `2026-07-21-013515-defect-completion-quotient-and-splitness.md` §§2--3,7

Dependencies: `pretorsion-partner:24`, `pretorsion-partner:39`, `pretorsion-partner:42`, `pretorsion-partner:58`, `pretorsion-partner:73`

### 76. Fiber endpoints and ordinary irreducible transfer

Status: proved/agent (codex 2026-07-21; fiber-bottom formula, binary and complete irreducible transfer, compactness and cocompactness transfer, arbitrary-defect survival locus, and finite-defect theorem independently derived and audited twice)

Statement: **Fixed-half quotient and limit-transfer theorem.**  In Claim 75's setup, for a partner `P` put

```text
b_T(P)=Cogen(add(ind P\D(T))).
```

Then the complete-congruence fiber is exactly

```text
c_T⁻¹(P)=[b_T(P),P]⊆I_T.
```

In natural inclusion order,

```text
P∈JI(Partners(T))   iff b_T(P)∈JI(I_T),
P∈CJI(Partners(T))  iff b_T(P)∈CJI(I_T),
P compact in Partners(T) iff b_T(P) compact in I_T.
```

For `q∈I_T` put `δ_T(q)=Cogen(add(ind q\D(T)))`.  Completion and fiber
bottom restrict to inverse bijections

```text
{q∈JI(I_T):δ_T(q)=q} ↔ JI(Partners(T)),
```

and likewise for `CJI` and for noncompact binary JIs.  More generally,
`c_T(q)` is a JI exactly when `δ_T(q)` is a JI.  The CJI representatives are
the point closures `Cogen(F₀∪{X})` with `X∈ind(T\Z₀)`, recovering Claim
64.  On the meet side there is literal transfer:

```text
P∈MI(Partners(T))  iff P∈MI(I_T),
P∈CMI(Partners(T)) iff P∈CMI(I_T),
P cocompact in Partners(T) iff P cocompact in I_T.
```

If `D(T)` is finite of size `d`, partnerhood is a finite Horn system supported
on `D(T)∪⋃_{X∈D(T)}ind(t(X))`, every fiber has at most `2^d` elements,
and every noncompact JI of `I_T` is a fiber bottom.  Hence completion gives a
bijection between all noncompact JIs of `I_T` and all noncompact natural
partner JIs; finite defect can shift representatives but cannot create or
destroy a join-limit family.  Natural noncomplete MIs are exactly the
noncomplete MIs of `I_T` satisfying the Horn partner conditions.  Dually the
fixed-`F` fiber bottom is `Gen(add(ind P\D*(F)))`, and every assertion above
dualizes.

Evidence:
- `2026-07-21-013515-defect-completion-quotient-and-splitness.md` §§4--7

Dependencies: `pretorsion-partner:62`, `pretorsion-partner:65`, `pretorsion-partner:75`

### 77. Coverage as stable splitness

Status: proved/agent (codex 2026-07-21; local-endomorphism, stable-isoclass, reconstruction, objectwise splitting, and abelian `Ext¹` arguments independently audited)

Statement: **Stable-splitness theorem.**  Let `(T,F)` be any pretorsion theory,
put `Z=T∩F`, and let `π:mod A→mod A/[Z]` be the ideal quotient.  The
pointed torsion theory `(πT,πF)` induced by Claim 36 is objectwise split
exactly when

```text
ind A⊆T∪F.
```

Indeed, every indecomposable outside `Z` remains indecomposable and distinct
in the ideal quotient because its stable endomorphism ring is a quotient of a
local ring by a proper radical ideal, while the replete inverse images of the
two stable halves are `T` and `F`.  Thus `ind A\(T∪F)` is exactly the family of
mixed stable indecomposables.  If the ideal quotient is abelian, objectwise
splitness is further equivalent to

```text
Ext¹_(mod A/[Z])(πF,πT)=0.
```

For the minimum pair `(T,φ(T))`, Claim 73's trace dichotomy is therefore
precisely stable splitness, and finite defect means that the induced stable
torsion theory has only finitely many mixed indecomposables.

Evidence:
- `2026-07-21-013515-defect-completion-quotient-and-splitness.md` §8

Dependencies: `pretorsion-partner:36`, `pretorsion-partner:41`, `pretorsion-partner:73`

### 78. Shadow adjunction and defect-colored covers

Status: proved/agent (codex 2026-07-21; adjoint triple, middle operations, cover contraction, canonical cover lifts, legal roots, halo formula, and vertical fiber geometry independently derived and audited twice)

Statement: **Shadow-adjunction and cover-coloring theorem.**  In Claims
75--76's fixed-`T` setup, write `I_T=[F₀,mod A]`, `K_T=Partners(T)`, let
`c_T:I_T→K_T` be defect completion, and put

```text
b_T(P)=Cogen(add(ind P\D(T))).
```

Then there is an adjoint triple

```text
b_T ⊣ c_T ⊣ inclusion.
```

Thus `b_T` preserves arbitrary joins, and

```text
δ_T=b_Tc_T,
δ_T(G)=Cogen(add(ind G\D(T)))
```

is a join-preserving interior retraction whose fixed image is `b_T(K_T)`.
For `Z_P=T∩P`,

```text
b_T(P)=Cogen(F₀∪Z_P),

Z_{⋁_{K_T,i}P_i}=T∩Cogen(Z₀∪⋃_iZ_{P_i}),
Z_{⋂_iP_i}=⋂_iZ_{P_i}.
```

Every cover `G≺H` in `I_T` adds one unique indecomposable root `X`.
It is contracted by `c_T` exactly when `X∈D(T)`; otherwise
`c_T(G)≺c_T(H)` and `X∈T\Z₀`.  For each partner cover `P≺Q`, the unique
canonical ambient lift is

```text
P≺P∨_{I_T}b_T(Q).
```

Equivalently, legal roots above `P` are the `X∈ind(T\Z_P)` for which
`add(ind P∪{X})` is submodule-closed, or equivalently for which

```text
T∩Cogen(Z₀∪Z_P∪{X})=add(ind Z_P∪{X}).
```

They biject with partner covers through

```text
Q_X={Y:t_T(Y)∈add(ind Z_P∪{X})}.
```

The exact cover difference is one middle root plus its full defect halo:

```text
ind(Q_X\P)
 ={X}
  ∪{Y∈D(T)\ind P:
       t_T(Y)∈add(ind P∪{X})}.
```

No general finiteness conclusion for the halo is asserted.  Finally, with
`B=b_T(P)` and

```text
E_P=ind P\ind B
   ={Y∈D(T):t_T(Y)∈Z_P,
               Y∉Cogen(F₀∪Z_P)},
```

the ambient congruence fiber `[B,P]` is the finitary anti-exchange closure
geometry on `E_P` given by

```text
S↦ind Cogen(B∪add S)\ind B.
```

Its CJIs are `Cogen(B∪{Y})`, `Y∈E_P`; every element compact relative to
the fiber has the unique finite basis `si(G)\ind B`.  No finite basis is
asserted for noncompact fiber elements.  All statements dualize for fixed
`F`, with `Gen`, `q_F(X)=X/r_F(X)`, split projectives, and `D*(F)`.

Evidence:
- `2026-07-21-020431-shadow-adjunction-and-defect-colored-covers.md`

Dependencies: `pretorsion-partner:42`, `pretorsion-partner:62`, `pretorsion-partner:64`--`pretorsion-partner:65`, `pretorsion-partner:75`--`pretorsion-partner:76`

### 79. Compact cofinality for infinite-defect survival

Status: proved/agent (codex 2026-07-21; compact-basis criterion,
cofinality theorem, finite module witnesses, infinitary failure certificate,
compact-ideal reduction, and fixed-second-half dual independently audited)

Statement: **Compact-cofinality theorem.**  In Claims 75--78's fixed-`T`
setup, write

```text
F₀=φ(T),   Z₀=T∩F₀,   D=D(T),
I=[F₀,mod A]⊆L_S(A),
δ(G)=Cogen(add(ind G\D)).
```

For compact `h∈I`, let `B(h)=si(h)\ind F₀` be its finite relative
split-injective basis.  Then

```text
δ(h)=h
iff B(h)∩D=∅
iff B(h)⊆ind(T\Z₀)
iff h=Cogen(F₀∪add C)
    for some finite C⊆ind(T∩h).
```

Call such an `h` shadow-clean.  For every `q∈I`,

```text
δ(q)=⋁{h≤q:h compact and shadow-clean}.
```

The displayed family is directed, and `δ(q)=q` exactly when it is cofinal
among all compact elements below `q`.  The cofinality may be tested on any
chosen cofinal compact exhaustion.  Equivalently, for every defect
`X∈ind(q∩D)` there is a finite set `C_X⊆ind(T∩q)` such that

```text
X∈Cogen(F₀∪add C_X),
```

or, concretely, a monomorphism

```text
X ↪ F_X⊕C₁⊕⋯⊕C_m
```

with `F_X∈add F₀` and `C_i∈T∩q`.  If `q` is a noncompact binary
JI and `δ(q)<q`, some `X∈ind(q\δ(q))⊆D` has compact point hull
`Cogen(F₀∪{X})` below no shadow-clean compact, and

```text
q=⋁↑_{k compact, k≤q}(δ(q)∨k)
```

with every term strictly below `q`.  Thus failure of survival is genuinely
infinitary, not a finite-stage defect.

For completeness, if `K_q` is the ideal of compact elements below `q`, then
`[⊥,q]≅Idl(K_q)`.  Hence a noncompact natural partner JI is represented
exactly by a `q∈I` for which: `K_q` has no greatest element; no two proper
ideals have mixed joins cofinal in `K_q`; and the shadow-clean compacts are
cofinal in `K_q`.  The first two clauses are an equivalent-strength ideal
reformulation of noncompact binary irreducibility; Claim 82 subsequently
supplies their exact module label by persistent prime roots.  The third is
the defect-survival criterion proved here.  For arbitrary
nonbottom `q`, the mixed-ideal clause alone is equivalent to binary
join-irreducibility.

If `T=Gen M` for the basic split-projective generator, `F₀` and `D` are
given by Claim 58's `M`, `τM`, and trace formulas, so every test above is
representation-theoretic and algebra-independent.  All statements dualize
for fixed `F`, replacing `Cogen`, monomorphisms, and split injectives by
`Gen`, epimorphisms, and split projectives.

Evidence:
- `2026-07-21-021842-compact-cofinality-for-infinite-defect-survival.md`

Dependencies: `pretorsion-partner:58`, `pretorsion-partner:62`,
`pretorsion-partner:64`--`pretorsion-partner:65`,
`pretorsion-partner:76`, `pretorsion-partner:78`

### 80. Persistent reject kernels and prime-root limit JIs

Status: proved/agent (codex 2026-07-21; prime-root equivalences,
prime-cofinality theorem, prime-core dichotomy, collective convex-geometry
counterexample, ordinary uniform/hollow stabilization, and trace dual
independently audited)

Statement: **Prime-root theorem.**  Let `B∈L_S(A)`, `q∈[B,mod A]`, and
for `X∈ind(q\B)` put

```text
p_X=Cogen(B∪{X}),
Γ_X(q)={r_G(X):B⊆G⊆q}.
```

The following are equivalent: `p_X` is join-prime, equivalently completely
join-prime, in `[B,q]`; any two nonzero attained rejects in `Γ_X(q)`
intersect nontrivially; `Γ_X(q)` has a least nonzero member `K_X`; and
`[B,q]` has a unique copoint rooted at `X`.  The kernel `K_X` is persistent:
it lies in `r_G(X)` for every `G≤q` omitting `X`.  These point hulls are
exactly the nonbottom compact join-prime elements of `[B,q]`.

If the prime point hulls are compact-cofinal below `q`, then `q` is a
binary JI; it is noncompact exactly when that directed family has no
greatest member.  For a binary JI, prime points are compact-cofinal exactly
when they join-generate `q`.  This need not hold for an arbitrary finitary
anti-exchange closure: a certified two-points-per-level convex geometry has
a noncompact binary-JI top, compact-cofinal point hulls, and no prime point.
Claim 82 subsequently proves that no `Cogen` or `Gen` interval of
finite-dimensional modules can realize this collective behavior: finite
prime resolution forces its top to be generated by prime point hulls.

In Claims 75--79's fixed-`T` setup, if such a cofinal prime family has roots
in `T\Z₀`, then its point hulls are shadow-clean, `δ_T(q)=q`, and
`c_T(q)` is a natural partner JI.  It is noncompact when the prime family
has no greatest hull.

Ordinary uniform modules give completely join-prime Cogen point hulls, but
all directed families of them stabilize: uniform modules embed in the
injective envelopes of simples, so their lengths are uniformly bounded,
and strict point-hull inclusion strictly raises length.  Thus ordinary
uniformity can label only compact prime elements; persistent attained rejects
are the correct relative infinitary notion.  Dually, join-prime Gen point
hulls are characterized by a greatest proper attained trace, and directed
families generated by ordinary hollow modules also stabilize.

Evidence:
- `2026-07-21-025928-persistent-reject-kernels-and-distributive-defect-deletion.md` §§2--3,6,8

Dependencies: `pretorsion-partner:64`--`pretorsion-partner:66`,
`pretorsion-partner:79`

### 81. Distributive defect deletion and middle-root posets

Status: proved/agent (codex 2026-07-21; arbitrary-type downset model,
defect-deletion formula, whole principal partner interval, irreducible and
compactness classification, Kronecker checks, and fixed-second-half dual
independently audited)

Statement: **Distributive defect-deletion theorem.**  In Claim 80's setup,
the following are equivalent: `[B,q]` is distributive; every point hull is
join-prime; every root has a persistent reject kernel, equivalently a unique
rooted copoint; and relative Cogen closure is unary.  Under these conditions,

```text
[B,q]≅Down(P_q),
P_q=ind(q\B),
X≼_B Y iff X∈Cogen(B∪{Y}).
```

For `q>B`, it follows that `q` is a binary JI exactly when `P_q` is
directed, and is a noncompact binary JI exactly when `P_q` is directed
without a greatest element.

In the fixed-`T` setup, take `B=F₀=φ(T)`, `Z₀=T∩F₀`, and

```text
M_q=ind((T∩q)\Z₀)⊆P_q.
```

In downset coordinates the lower-shadow interior is

```text
δ_T(S)=↓_{P_q}(S∩M_q),
```

and defect completion induces a lattice isomorphism

```text
[F₀,c_T(q)]_Partners(T)≅Down(M_q).
```

A downset `U⊆M_q` corresponds to the partner

```text
{Y:t_T(Y)∈add(Z₀∪U)}.
```

Thus the entire principal partner interval, not only its irreducibles, is
obtained by deleting defect vertices from the root poset.  Its binary JIs
are nonempty directed downsets, its CJIs are principal downsets, its compact
elements are finitely generated downsets, and its noncompact JIs are
directed downsets without greatest elements; the meet and cocompact
classifications are the order-duals.  In particular,

```text
c_T(q) is a noncompact binary JI
iff M_q is directed and has no greatest element,

δ_T(q)=q
iff M_q is cofinal in P_q.
```

This gives an exact representation-theoretic classification of all limit
partner JIs whose canonical lower-shadow interval is distributive.  It
recovers every established natural fixed-half Kronecker limit JI and
distinguishes a single cofinal root branch from independent product axes.
The whole theorem dualizes for fixed `F`, using Gen, greatest proper
attained traces, and relative split-projective roots.

Evidence:
- `2026-07-21-025928-persistent-reject-kernels-and-distributive-defect-deletion.md` §§4--5,7--8

Dependencies: `pretorsion-partner:60`,
`pretorsion-partner:64`--`pretorsion-partner:66`,
`pretorsion-partner:75`--`pretorsion-partner:80`

### 82. Finite prime resolution and no collective module limits

Status: proved/agent (codex 2026-07-21; Cogen and Gen length inductions,
exponential leaf bound, prime join-generation, exact binary-JI criterion,
and collective nonrealizability independently audited three ways)

Statement: **Finite prime-resolution theorem.**  Let `A` be any
finite-dimensional algebra over any field; no representation-finiteness
assumption is made.  For `B⊆q` in `L_S(A)` and `X∈ind(q\B)`, put

```text
p_X=Cogen(B∪{X}),
Π_B(q)={p_Y:Y∈ind(q\B), p_Y join-prime in [B,q]}.
```

There are prime roots `Y₁,…,Y_m∈ind(q\B)`, equal to `X` in the prime case
and otherwise obtained as iterated proper quotients of `X`, such that

```text
p_X⊆p_{Y₁}∨⋯∨p_{Y_m}⊆q,
m≤2^(length X−1).
```

Equality with the final prime join is not asserted: quotient roots can lie
outside `p_X`.  Consequently

```text
q=⋁Π_B(q).
```

For `q>B`, with directed meaning nonempty and all lattice properties
understood relative to the displayed interval,

```text
q is a binary JI
iff Π_B(q) is directed,

q is a noncompact binary JI
iff Π_B(q) is directed and has no greatest member,

q is a CJI
iff q is a compact binary JI
iff Π_B(q) has a greatest member.
```

The prime roots are exactly Claim 80's persistent-kernel roots.  Hence the
abstract collective prime-free binary JI of Claim 80 cannot be realized by
any module `Cogen` interval.

Dually, for `B⊆q` in `L_Q(A)`, every point hull `Gen(B∪{X})` is dominated
by at most `2^(length X−1)` prime point hulls rooted at `X` itself in the
prime case and otherwise at iterated proper submodules of `X`.  These are
characterized by a greatest proper attained trace, join-generate `q`, and
give the same directedness, compactness, and
complete-irreducibility classification.  Thus collective limits are also
impossible in module `Gen` intervals.  Primality is always relative to the
chosen upper endpoint: the `q`-relative primes need not join-generate every
lower element without recomputing primality at that lower endpoint.

Evidence:
- `2026-07-21-033414-finite-prime-resolutions-and-middle-root-limits.md` §§2--4

Dependencies: `pretorsion-partner:64`--`pretorsion-partner:66`,
`pretorsion-partner:80`

### 83. Prime defect deletion and all fixed-half limit JIs

Status: proved/agent (codex 2026-07-21; middle-prime deletion formula,
cofinality criterion, fixed-half JI/CJI/compactness transfer, quantitative
clean resolution, and fixed-second-half dual independently audited)

Statement: **Middle-prime theorem.**  In Claims 75--80's fixed-`T` setup,
for `q∈I_T=[F₀,mod A]` define

```text
Π_T(q)=
 {p_X=Cogen(F₀∪{X}):
    X∈ind((T∩q)\Z₀),
    p_X is join-prime in [F₀,q]}.
```

Then the lower-shadow interior has the prime-deletion formula

```text
δ_T(q)=⋁Π_T(q).
```

Indeed, `δ_T(q)` is generated by all middle point roots.  In Claim 82's
resolution of such a root, quotient closure keeps every descendant in `T`;
descendants in `Z₀⊆F₀` are discarded, so every nonbase leaf lies in
`T\Z₀`.  If `Π_{F₀}(q)` is the full family of prime point hulls,
then

```text
δ_T(q)=q
iff Π_T(q) is cofinal in Π_{F₀}(q)
iff Π_T(q) joins to q.
```

This is the non-distributive extension of Claim 81's middle-vertex
deletion formula.

For every fixed-`T` partner `P`, put `q=b_T(P)`.  Then `δ_T(q)=q`, and

```text
P∈JI(Partners(T))
iff Π_T(q) is directed,

P is a noncompact binary JI
iff Π_T(q) is directed and has no greatest member,

P∈CJI(Partners(T))
iff Π_T(q) has a greatest member.
```

Thus a binary-JI partner is compact exactly when it is completely
join-irreducible.  For an arbitrary `G∈I_T`, the same test classifies
`c_T(G)` after replacing `G` by its canonical lower shadow
`δ_T(G)=b_T(c_T(G))`.  The completed middle prime hulls are compact CJIs
and completely join-prime relative to the displayed principal partner
interval; they may acquire defect halos, and no join-primality in the whole
`Partners(T)` lattice or in `PT(A)` is asserted.

Quantitatively, every middle root `X` resolves into at most
`2^(length X−1)` middle prime roots.  A shadow-clean compact with finite
relative split-injective basis `E` is therefore dominated by at most

```text
Σ_{X∈E}2^(length X−1)
```

middle prime point hulls relative to the chosen top.

Explicitly, for fixed `F` put `T₀=ψ(F)`, `Z₀'=T₀∩F`, and
`I_F=[T₀,mod A]`.  For `q∈I_F`, define

```text
Π_F(q)=
 {g_X=Gen(T₀∪{X}):
    X∈ind((F∩q)\Z₀'),
    g_X is join-prime in [T₀,q]}.
```

Then `δ_F(q)=⋁Π_F(q)`.  For a fixed-`F` partner `P`, with
`q=b_F(P)`,

```text
P is a binary JI
iff Π_F(q) is directed,

P is a noncompact binary JI
iff Π_F(q) is directed and has no greatest member,

P∈CJI(Partners(F))
iff Π_F(q) has a greatest member.
```

Here proper quotient descendants become proper submodules, persistent reject
kernels become greatest proper attained traces, and relative split-injective
bases become split-projective bases.

Evidence:
- `2026-07-21-033414-finite-prime-resolutions-and-middle-root-limits.md` §§5--6

Dependencies: `pretorsion-partner:75`--`pretorsion-partner:82`

## Inherited two-geometries claim packages

On 2026-07-21 the owner consolidated the complete former
`two-geometries` catalog into this thread.  The reversible migration rule is

```text
pretorsion-partner ID = two-geometries ID + 83.
```

The inherited gaps `87, 92, 98, 99, 119, 123` preserve the absent legacy
IDs `4, 9, 15, 16, 36, 40`.  Every statement, evidence status, and
provenance line below is inherited without a mathematical upgrade.
The old `two-geometries:*` identifiers remain permanent deprecated
compatibility aliases; new work and primary citations use the IDs below.

### 84. Foundations

Legacy ID: `two-geometries:1`

Status: proved/owner-checked for the convex-geometry/extreme-point and Iyama-rejective clauses (owner confirmed OC-01/OC-09 in `docs/OWNER-CHECKED-CLAIMS.md`, 2026-07-11); copoint/coatom clause independently verified: codex 2026-07-11 (Q11 audit); unverified for the other bundled clauses (OC-02 delegated; OC-03 split known-literature/delegate)

Statement: Foundations: L_Q, L_S convex geometries, extreme points = split projectives/injectives; bi-closed = ind mod(A/I), lattice = Ideals(A)^op (modular); AS formula Hom(X,tauY)=0 <=> Ext^1(Y,FacX)=0; Iyama rejective = quotient-closed; Tsukamoto chains <=> right-strongly QH; Armstrong SS <=> min-augmentation; June copoint theorem: copoints at x <-> coatoms of Lambda_x, count mu(x)

Evidence:
- TGI secs. 0,12; archive/2026-07-11-structural-reset/agents/quotient_convex_geometry_research_brief.html sec. 5.2; threads/result-audit/notes/2026-07-11-1638-q11-meet-irreducible-invariants-audit.md

### 85. QH-1: total order is a Fac-shelling of LQ iff its maximal suffix chain is a total right rejective chain of

Legacy ID: `two-geometries:2`

Status: proved/agent; independently verified with exact Iyama/Tsukamoto source audit: codex 2026-07-11 (Q12 audit)

Statement: QH-1: total order is a Fac-shelling of L_Q iff its maximal suffix chain is a total right rejective chain of proj(Auslander algebra) iff the order is right-strongly QH; new step: automatic cosemisimplicity at one-point deletions. General total chains may skip indecomposables but refine to maximal ones. Owner verdict: translation-level

Evidence:
- codex/2026-07-03-1700-qh-shelling-theorem; TGI sec. 0; threads/result-audit/notes/2026-07-11-1655-q12-qh-bridge-audit.md

### 86. Meet theorem

Legacy ID: `two-geometries:3`

Status: proved/agent; representation-theoretic and unconditional arc/Catalan/SYT parts independently verified; strongly-QH enumeration conditional on TG2

Statement: **Meet theorem.** `A` is Nakayama iff the bi-closed sets form a convex geometry iff a full common word exists iff there are no mixed circuits iff every indecomposable is local and colocal. In Nakayama type the bi-closed sets are arc-poset down-sets; for linear `A_n` their count is Catalan and common words are staircase SYT. The Tsukamoto reproof includes coarse rejective chains, but reading hook-length-counted meet-words as both-sided strongly-QH orders remains conditional on TG2.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1900-mixed-circuit-theorem.md`; `threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md`

### 88. M1: sub-mixed circuit roots = non-uniform indecomposables; Fac-mixed roots = non-local ones; mumix =

Legacy ID: `two-geometries:5`

Status: proved/agent; independently verified with minor proof repair: codex 2026-07-11 (Q9 audit — maximize K_i subject to already containing the other socle summands)

Statement: M1: sub-mixed circuit roots = non-uniform indecomposables; Fac-mixed roots = non-local ones; mu_mix = #non-uniform + #non-local measures distance from Nakayama

Evidence:
- codex/2026-07-03-2100-mixed-circuit-classification; tex thm:M1; threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md

### 89. "Sub-mixed root iff not right serial"

Legacy ID: `two-geometries:6`

Status: refuted; independently verified: codex 2026-07-11 (Q9 audit) — D4-subspace quiver: right serial, non-uniform highest root (2;1,1,1); inline counterexample, no script

Statement: "Sub-mixed root iff not right serial"

Evidence:
- codex/2026-07-03-2200-interaction-theory sec. 2 (counterexample + withdrawal); codex/2026-07-03-2100-mixed-circuit-classification Cor. 2 (the withdrawn claim); TGI sec. 1; threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md

### 90. N not Fac-prime <=> irredundant junction exists <=> some circuit at N has >=2 stems; not-Fac-prime =>

Legacy ID: `two-geometries:7`

Status: proved/agent; independently verified, including a field-independent proof for the displayed Jordan module: codex 2026-07-11 (Q9 audit)

Statement: N not Fac-prime <=> irredundant junction exists <=> some circuit at N has >=2 stems; not-Fac-prime => Fac-mixed root. CONVERSE REFUTED: the "4.5 module" over k(1->2, loop x)/(x^2) is a Fac-mixed root yet Fac-prime (all its mixed circuits redundant)

Evidence:
- TGI sec. 1 warning; archive/2026-07-11-structural-reset/agents/quotient_convex_geometry_research_brief.html secs. 4.3/4.5/5.3; data/loop_x2_trace_top.json; threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md

### 91. IMAGE PINCER (C q-closed, D sub-closed, disjoint => quotient of add C embedding in add D is 0) + SP-2 (Thm

Legacy ID: `two-geometries:8`

Status: proved/agent; independently verified: codex 2026-07-11 (Q9 audit)

Statement: IMAGE PINCER (C q-closed, D sub-closed, disjoint => quotient of add C embedding in add D is 0) + SP-2 (Thm B): partitions ind A = C ⊔ D of that shape are automatically splitting torsion pairs; the C's = out-closed sets of the Hom-digraph; Spl(A) = ideal lattice of the Hom-SCC DAG

Evidence:
- codex/2026-07-04-0000-splitting-pairs-theorem; tex lem:pincer, thm:splitting; threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md

### 93. COMMUTATION

Legacy ID: `two-geometries:10`

Status: proved/agent; independently verified: codex 2026-07-11 (Q9 audit)

Statement: COMMUTATION: cl_Q cl_S = cl_S cl_Q = (X -> ind mod(A/ann X)), one round

Evidence:
- codex/2026-07-03-2200-interaction-theory; tex thm:commute; threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md

### 94. INTERACTION DIAMOND

Legacy ID: `two-geometries:11`

Status: proved/agent; independently verified: codex 2026-07-11 (Q9 audit)

Statement: INTERACTION DIAMOND: operators generated by cl_Q, cl_S under composition + pointwise meet = exactly five: id < J < P,S < B

Evidence:
- codex/2026-07-04-0500-geometry-combinations; tex thm:diamond; threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md

### 95. T1 + relative co-Krein–Milman

Legacy ID: `two-geometries:12`

Status: proved/agent; independently verified with minor scope repair: codex 2026-07-11 (Q9 audit — coex(C) is nonempty when C is nonempty; generation is vacuous for C=empty)

Statement: T1 + relative co-Krein–Milman: trace of a convex geometry on any subset is a convex geometry; coex(C) nonempty and Sub-cogenerates every q-closed C (ex-conjecture I1)

Evidence:
- codex/2026-07-04-0500-geometry-combinations; tex thm:coKM; threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md

### 96. JOIN GEOMETRY

Legacy ID: `two-geometries:13`

Status: proved/agent; independently verified: codex 2026-07-11 (Q9 audit; acyclic means no cycle among distinct indecomposables)

Statement: JOIN GEOMETRY: closed sets = (Q-closed)∩(S-closed); top extremes = proj ∪ inj; join-words always exist. T4: bipartition words exist iff Hom-digraph acyclic, then = linear extensions of the Hom-preorder (count e(Hom-poset))

Evidence:
- codex/2026-07-04-0500-geometry-combinations; tex prop:join; threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md

### 97. AS PACKAGE (Thm D + thm

Legacy ID: `two-geometries:14`

Status: proved/agent

Statement: AS PACKAGE (Thm D + thm:core-flow + thm:mixed): (i) q-closed C is a torsion class iff Hom(E_C, tau E_C)=0 (dual via tau^-); (ii) relative Ext-projectives P(C) always tau-rigid, tcore(C)=Fac(P(C)) torsion class inside C; extension tower stays q-closed, stabilizes at torsion closure, depth d(C)<=1 iff torsion, depth NOT bounded by Sub-side data (mod(A/rad): depth = Loewy length); (iii) Thm M: Ext^1(D,C)=0 <=> Hom(E_C,tauY)=0 ∀Y∈D <=> Hom(tau^- M,F_D)=0 ∀M∈C — only the Ext^1(Sub-side,Fac-side) orientation is cover-reducible

Evidence:
- codex/2026-07-04-0100-torsion-depth-and-tau; codex/2026-07-04-0300-AS-formula-harvest; codex/2026-07-04-0400-mixed-AS-formula

### 100. DUALITY NO-GO

Legacy ID: `two-geometries:17`

Status: proved/agent (negative, counterexamples in memos)

Statement: DUALITY NO-GO: Hom-pairings collapse to tors/torf; tau-pairings leak (explicit A3 counterexamples); Ext-pairings round up to maximal rectangles (2 vs 5 on A2); tors/torf = the unique sharp antitone pairing

Evidence:
- codex/2026-07-03-2300-duality-interactions; codex/2026-07-04-0200-tau-hat-resolution; codex/2026-07-04-0400-mixed-AS-formula sec. 3 (the 2-vs-5 Ext calibration); TGI sec. 7

### 101. "Cover-based tau-hat = AIR torsion-free partner"

Legacy ID: `two-geometries:18`

Status: refuted — AIR uses ALL Ext-projectives, not the min cover; A2, T = Fac P1: cover formula gives ∅, truth {S_2}

Statement: "Cover-based tau-hat = AIR torsion-free partner"

Evidence:
- codex/2026-07-04-0200-tau-hat-resolution sec. 0

### 102. SS CRITERION (Thm E(a), any finite convex geometry)

Legacy ID: `two-geometries:19`

Status: proved/agent; independently verified with exact Armstrong input: codex 2026-07-11 (Q10 audit)

Statement: SS CRITERION (Thm E(a), any finite convex geometry): supersolvable <=> min-aug order exists <=> Gamma acyclic; min-aug orders = exactly topological orders of Gamma. (Pre-07-04 the criterion existed as computation only)

Evidence:
- codex/2026-07-04-0700-dependency-criterion-audit; codex/2026-07-04-0800-criterion-proved; tex thm:ss; threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md

### 103. THEOREM LM (Thm E(b))

Legacy ID: `two-geometries:20`

Status: proved/agent; independently verified with scope repair: codex 2026-07-11 (Q10 audit)

Statement: THEOREM LM (Thm E(b)): closed w left-modular iff no circuit straddles w (root outside, a stem inside). Corollaries: LM elements = meet-subsemilattice; LM = junction-leak-free; SPLITTING PAIRS ARE LEFT-MODULAR (generalizes ORT's [IT] remark); dependency cycles obstruct an all-LM maximal chain (a globally LM-free rank is certified for the lollipop example, not proved in general)

Evidence:
- codex/2026-07-04-0900-LM-theorem; tex thm:LM; threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md

### 104. DICTIONARY

Legacy ID: `two-geometries:21`

Status: proved/agent

Statement: DICTIONARY: circuit roots = non-projectives; Gamma_Q ⊆ TH(A) ⊆ Hom-digraph; every dependency cycle has a non-local root; TH(A) acyclic => SS (covers hereditary AND Nakayama; sufficiency only — lollipop is TH-cyclic yet non-SS, frontier strict); hierarchy notSS => fac-mixed circuits exist => not Nakayama, both gaps strict (recorded first-gap witness: zigzag A3, non-local M13 but SS)

Evidence:
- codex/2026-07-04-1000-gamma-dictionary; tex thm:dict

### 105. Lollipop Ar = kQ/(ax, x^r)

Legacy ID: `two-geometries:22`

Status: verified-computationally: exact QPA/Sage r=2..12 ONLY (11 successful, 11/11 formula + parametrization; Peck via Greene–Kleitman for r>=3); r=3 non-SS also by direct 20-element LM-chain computation (8/20 LM elements, none at ranks 3–4)

Statement: Lollipop A_r = kQ/(ax, x^r): 2r+1 indecs, (r+1)(r+2) closed sets, rank poly [r+1]_q[r+2]_q; dependency cycles for every computed r>=3 (=> non-SS via `pretorsion-partner:102`); Peck for every computed r

Evidence:
- results/lollipop_supersolvable_family.md; archive/2026-07-11-structural-reset/scripts/python/lollipop_supersolvable_family.py; codex/2026-06-09-0820-lollipop-nonsupersolvable-peck; codex/2026-07-04-0700-dependency-criterion-audit sec. 3 (LM-chain check)

### 106. CRIT + cones

Legacy ID: `two-geometries:23`

Status: proved/agent

Statement: CRIT + cones: junction critical (Korte–Lovasz) iff each stem non-regenerated after root removal and hits the root's top irreducibly through its own top; via CCK: L_Q(A) = one open cone ∩ orthants, <= crc(A) facets (Nakayama: arc-poset Hasse edges)

Evidence:
- codex/2026-07-04-1200-critical-circuits-cones; tex prop:crit

### 107. TUTTE-1 + CHI-RIGIDITY (Thm F)

Legacy ID: `two-geometries:24`

Status: proved/agent

Statement: TUTTE-1 + CHI-RIGIDITY (Thm F): any antimatroid: f(t,z) = Σ_{C closed} t^\|C\|(1+z)^(\|C\|-#ex C); L_Q: f(t,0) = rank poly, f(t,-1) = (1+t)^s, chi = λ^(n-s)(λ-1)^s ALWAYS — Mobius data sees only (n,s)

Evidence:
- codex/2026-07-04-1300-tutte-program; tex thm:tutte

### 108. W-1 FLIP CONNECTIVITY (Thm G)

Legacy ID: `two-geometries:25`

Status: proved/agent

Statement: W-1 FLIP CONNECTIVITY (Thm G): basic words of any antimatroid connected under adjacent transpositions (<= n(n-1)/2); corollary: right-strongly-QH mutation graph connected (also Sub/meet/join words). Folklore-flagged, unfound in print

Evidence:
- codex/2026-07-04-1400-word-connectivity; tex prop:flip

### 109. BALANCE (closed axis)

Legacy ID: `two-geometries:26`

Status: proved/agent (BAL-3 cdim step: verified-computationally r=3,4 only; structural all-r cdim proof sketched, unwritten — scoreboard says "mod the all-r cdim write-up")

Statement: BALANCE (closed axis): BAL-1 quiver sink => Eppstein 1/3–2/3 (simple projectives in no circuit); BAL-3 lollipops balanced (cdim 2 — computed r=3,4 only); rad^2-zero cyclic Nakayama (height 2); BAL-4 automorphism swapping two indecs => exact 1/2. Lollipop ground truth 33 words, simples 13/33, projectives 6/11

Evidence:
- codex/2026-07-04-1500-balanced-pairs; codex/2026-07-04-1600-balance-corrections-lollipop; codex/2026-07-04-1700-balance-closeout

### 110. BAL-2 / "cyclic arc posets are 2-dimensional"

Legacy ID: `two-geometries:27`

Status: refuted — cyclic 3-vertex rad^2-zero algebra gives the 3-crown (dim 3)

Statement: BAL-2 / "cyclic arc posets are 2-dimensional"

Evidence:
- codex/2026-07-04-1600-balance-corrections-lollipop

### 111. QUOTIENT THEOREM (Thm H a,b,d)

Legacy ID: `two-geometries:28`

Status: proved/agent; independently verified: codex 2026-07-11 (Q10 audit)

Statement: QUOTIENT THEOREM (Thm H a,b,d): all x-labelled covers generate the same congruence; every congruence = kernel of restriction to E∖A, A stable; Con(L) ≅ stable subsets; L/theta = trace geometry — quotients of convex geometries are convex geometries

Evidence:
- codex/2026-07-04-2300-congruence-discovery; codex/2026-07-05-0000-quotient-theorem; tex thm:quotient; threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md

### 112. FORCING THEOREM (Thm H c)

Legacy ID: `two-geometries:29`

Status: proved/agent; independently verified: codex 2026-07-11 (Q10 audit)

Statement: FORCING THEOREM (Thm H c): deletion kernels additive; a⊢₁z = circuit + isolation condition; stable = ⊢₁-closed; Con = downsets of the forcing preorder; junction purity (singletons never force); forcing ⊊ Gamma_Q, gap = isolation

Evidence:
- codex/2026-07-05-0100-forcing-theorem-complete; tex thm:forcing; threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md

### 113. "Junction-stem => forcing" (thetax >= thetar iff x stems a junction at r)

Legacy ID: `two-geometries:30`

Status: refuted — 24/485 over-predictions, all isolation failures via parallel circuits

Statement: "Junction-stem => forcing" (theta_x >= theta_r iff x stems a junction at r)

Evidence:
- codex/2026-07-04-2300-congruence-discovery sec. 2

### 114. BOOLEAN DICHOTOMY (Thm I)

Legacy ID: `two-geometries:31`

Status: proved/agent; independently verified: codex 2026-07-11 (Q10 audit)

Statement: BOOLEAN DICHOTOMY (Thm I): Con Boolean <=> distributive <=> no junctions; every junction forces. Second one-step proof via CF

Evidence:
- codex/2026-07-05-0200-updegree-boolean-dichotomy; codex/2026-07-05-1000-forcing-closed-form; tex thm:dichotomy; threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md

### 115. FRINGE PACKAGE

Legacy ID: `two-geometries:32`

Status: proved/agent

Statement: FRINGE PACKAGE: every upper cover adds one point; module criterion for O(C) (cone boundary dM ⊆ C + no junction fires); per-label balance {C: M∈O(C)} ≅ {D: M∈ex(D)}; C = cl(ex C). Correction absorbed: dM = ind Fac(add M)∖{M} (M-POWERS, not one copy)

Evidence:
- codex/2026-07-05-0200-updegree-boolean-dichotomy; tex prop:fringe

### 116. INVARIANTS (Thm J)

Legacy ID: `two-geometries:33`

Status: proved/agent; independently verified with two minor repairs: codex 2026-07-11 (Q11 audit)

Statement: INVARIANTS (Thm J): Helly = s (Helly-independent <=> pairwise disjoint top supports); Radon = s+1; Caratheodory = max(1, maximum circuit-stem size) (=1 iff distributive); independence number alpha = max down-degree; cdim = copoint-poset width (Edelman–Saks)

Evidence:
- codex/2026-07-05-0300-invariants-package; tex thm:helly, thm:radon; threads/result-audit/notes/2026-07-11-1638-q11-meet-irreducible-invariants-audit.md

### 117. "alpha(LQ(A)) = Helly number"

Legacy ID: `two-geometries:34`

Status: refuted — D4-subspace: six-module free family, alpha >= 6 > s = 4

Statement: "alpha(L_Q(A)) = Helly number"

Evidence:
- codex/2026-07-05-0300-invariants-package

### 118. LEMMA SC (no circuit stem lies in cl({root})) + CJR/CJC

Legacy ID: `two-geometries:35`

Status: mixed audit provenance: SC/CJR/SD-join independently verified by codex 2026-07-11 (Q10 audit); CJC/flag clause remains proved/agent but was outside Q10

Statement: LEMMA SC (no circuit stem lies in cl({root})) + CJR/CJC: every closed set has a canonical join representation = cones of its extreme points (L_Q: cones of split projectives); every convex geometry is SD-join; canonical join complex ≅ independence complex, flag iff every junction has an echo

Evidence:
- codex/2026-07-05-0600-cjr-sd-dichotomy; threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md

### 120. SD DICHOTOMY

Legacy ID: `two-geometries:37`

Status: proved/agent; independently verified: codex 2026-07-11 (Q10 audit)

Statement: SD DICHOTOMY: meet-SD <=> SD <=> distributive; canonical MEET representations exist iff distributive

Evidence:
- codex/2026-07-05-0600-cjr-sd-dichotomy; threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md

### 121. KAPPA BUNDLE + exclusion covers

Legacy ID: `two-geometries:38`

Status: punctured-cone, MI-fiber, and copoint-count clauses independently verified: codex 2026-07-11 (Q11 audit); exclusion-cover/minimal-representation clauses remain proved/agent from the original note

Statement: KAPPA BUNDLE + exclusion covers: every copoint at x contains punctured cone cl(x)∖{x}; MI(L) = ⊔_x Cop(x) with \|Cop(x)\| = mu(x); minimal meet representations = minimal covers of the exclusion hypergraph on O(C); meet side genuinely non-canonical (one-junction example: 3 distinct minimal reps)

Evidence:
- codex/2026-07-05-0700-copoint-bundle; threads/result-audit/notes/2026-07-11-1638-q11-meet-irreducible-invariants-audit.md

### 122. THEOREM MI + FP

Legacy ID: `two-geometries:39`

Status: proved/agent; independently verified: codex 2026-07-11 (Q11 audit)

Statement: THEOREM MI + FP: meet-irreducibles of L_Q(A) = trace-bounded classes K(x,H) = {M: tau_M(x) <= H}, H coatom of Lambda_x, = kernel classes of Hom(-,pi) (simples: object-perps, torsion classes; non-simples: map-perps only); canonical fringe presentation C = ∩_{x∈O(C)} K(x, tau_C(x)) — genuinely representation-theoretic (abstract analogue not closed); factor at x droppable iff x contributes to another fringe top over C

Evidence:
- codex/2026-07-05-0800-mi-characterization; codex/2026-07-05-0900-support-envelopes; codex/2026-07-05-1800-audit-and-reconstruction; archive/2026-07-11-structural-reset/scripts/python/audit_and_reconstruction.py; threads/result-audit/notes/2026-07-11-1638-q11-meet-irreducible-invariants-audit.md

### 124. THEOREM SE

Legacy ID: `two-geometries:41`

Status: proved/agent (machine-verified on zigzag)

Statement: THEOREM SE: support envelopes SK(x,T) are torsion classes, hence in T_E for EVERY exact structure; support pumping: x ∈ cl_E(U) forces S_U(x) ⊇ hsupp(x). Limit: multiplicity-blind (SP Lemma B does NOT follow)

Evidence:
- codex/2026-07-05-0900-support-envelopes; codex/2026-07-05-1800-audit-and-reconstruction

### 125. FORCING CLOSED FORM

Legacy ID: `two-geometries:42`

Status: proved/agent; independently verified: codex 2026-07-11 (Q10 audit)

Statement: FORCING CLOSED FORM: min launchpad of a = cone boundary da; a⊢₁z <=> some circuit (T,z), a∈T, z ∉ cl((T∖a) ∪ da) — Con computable from circuits + cones (L_Q: from trace-top data). CRIT-FORCE: critical junctions force at every stem

Evidence:
- codex/2026-07-05-1000-forcing-closed-form; threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md

### 126. Paper main.tex (Thms A–J, 14pp, compiles, red TODO citations)

Legacy ID: `two-geometries:43`

Status: parked (owner directive 2026-07-05)

Statement: Paper main.tex (Thms A–J, 14pp, compiles, red TODO citations): FROZEN as structured memo; owner: lacks background/examples/figures, style hides math; do NOT fix now. Agent grades: A/E/H/I strong, C/J/F solid, B/D/G demote

Evidence:
- codex/2026-07-05-0500-owner-paper-feedback; codex/2026-07-05-0400-honest-assessment

### 127. Middle-parity identity for the reduction class

Status: proved/agent (Claude Opus 5.5, 2026-09-23; not independently audited)

Statement: For representation-finite `A` over any field put `H_A(q)=Σ_{(T,F)∈PT(A)} q^{|T∩F|}`.
(i) Restriction to `mod(A/AeA)` has the canonical section `(T',F')↦(T',{X : t_{T'}X∈T'∩F'})`.
(ii) If `S_v` is simple injective or simple projective, then `H_A(q)-H_{A/Ae_vA}(q)∈(1+q)N[q]`.
(iii) If `P` is an indecomposable projective-injective and `A'=A/A·soc P`, then `H_A=H_{A'}+(1+q)N_{11}`, where `N_{11}` counts `(T',F')∈PT(A')` with `P/soc P∈T'` and `rad P∈F'`.
Consequently, if `A` reaches the zero algebra by these two moves (the class 𝔄, containing every representation-finite triangular algebra and every Nakayama algebra), then `H_A(q)=1+(1+q)G_A(q)` with `G_A∈N[q]`; in particular `Σ(-1)^{|T∩F|}=1` and `|PT(A)|` is odd.

Evidence:
- [Middle-parity note](notes/2026-09-23-173637-middle-parity-identity.md)

Dependencies: `pretorsion-partner:1`, `pretorsion-partner:58`, `pretorsion-partner:59`

### 128. Middle parity fails outside the reduction class

Status: verified-computationally — exact scope: over GF(2), six named algebras and the 48 connected radical-square-zero algebras `kQ/rad²` with `Q` a simple digraph (loops allowed) on at most three vertices, Dynkin separated graph and at most 18 indecomposables, up to isomorphism

Statement: The rad²-zero algebra of the doubled `A_3` quiver and the preprojective algebra `Π(A_3)` have `H(-1)=0`. In the stated scope, `H(-1)=1` holds exactly for the algebras in the class 𝔄 of claim 127. The 18 algebras not in 𝔄 give `H(-1)=0` (12), `-7` (4), `-8` (1), `-6` (1).

Evidence:
- [Middle-parity note](notes/2026-09-23-173637-middle-parity-identity.md), Section 6
- [Computation summary](../../results/pretorsion-partner/pretorsion_middle_parity.md)

Dependencies: `pretorsion-partner:127`
````
