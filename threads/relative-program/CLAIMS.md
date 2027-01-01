# Durable claims: relative-program

## Canonical claim packages

Historical notes use the catalog numbering at the time.

### 1. Extraction lemma (exact-category Nakayama)

Status: proved/agent

Statement: Extraction lemma (exact-category Nakayama): a deflation X ⊕ z^m ↠ z with all z-components in rad End(z) yields a deflation X ↠ z (self-substitution + radical nilpotency + Bühler cancellation).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1200-deflation-geometries.md` §1; conclusion machine-tested via #2's audits (`archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1800-audit-and-reconstruction.md`)

Dependencies: none

### 2. Foundation

Status: proved/agent

Statement: Foundation: deflation-closed subcategories of any suitable exact category form a convex geometry on ind E (anti-exchange via extraction); dually inflation-closed. Owner's observation, agent proof.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1200-deflation-geometries.md`; zero CG failures at every computed cube vertex (56 vertices: A3-zigzag, A3-linear, block, lollipop-3 — `archive/2026-07-11-structural-reset/scripts/python/rank_cube_attack.py`, `archive/2026-07-11-structural-reset/scripts/python/deformation_cube.py`)

Dependencies: none

### 3. Tier-1 transfer

Status: proved/agent

Statement: Tier-1 transfer: the entire abstract layer built for L_Q(A) (CJR = cones of extreme points, quotient theorem, forcing closed form, Boolean & SD dichotomies, κ-bundle, supersolvability criterion, greedoid Tutte, flip connectivity) applies verbatim to every (E, exact structure).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1200-deflation-geometries.md` §2; `archive/2026-07-11-structural-reset/agents/relative_program_summary.html` §0

Dependencies: none

### 4. Extreme points = relative split projectives

Status: proved/agent

Statement: Extreme points = relative split projectives: ex(C) = {x ∈ C : every deflation from add C onto x splits}; for C = ind E these are the E-projectives (owner's formulation).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1800-audit-and-reconstruction.md` §2

Dependencies: none

### 5. Trace-defect canonical form

Status: proved/agent

Statement: Trace-defect canonical form: z ∈ cl_D(X) ⟺ z ∈ Fac(add X) and supp δ(z;X) ⊆ D; the finite production table P(A) (rooted circuits/cones + defect supports) determines every vertex of the cube.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1400-deformation-theory.md` (incl. addendum); `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1600-cube-corrected.md`

Dependencies: none

### 6. Activation (ACT)

Status: proved/agent

Statement: Activation (ACT): a production is usable in E_D iff its defect support ⊆ D. Single-source productions can have multi-element supports (zigzag: supp(P1↠S1) = {S1-seq, N-seq}, hand-verified).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1400-deformation-theory.md`

Dependencies: none

### 7. Catalysis (CAT)

Status: proved/agent

Statement: Catalysis (CAT): closed(D ∪ D′) can be strictly smaller than closed(D) ∩ closed(D′); D ↦ D(E_D) is order-reversing but preserves neither meets nor joins.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1400-deformation-theory.md`; machine instances: zigzag (40 vs 36), linear A3 (10 instances), lollipop-3 (486) in `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1600-cube-corrected.md`

Dependencies: none

### 8. AR-activation

Status: proved/agent

Statement: AR-activation: for non-projective z, z ∈ cl_{E_D}(ind A ∖ z) ⟺ z ∈ D.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1600-cube-corrected.md` §2

Dependencies: none

### 9. Injectivity

Status: proved/agent

Statement: Injectivity: D ↦ D(E_D) is injective for every rep-finite A (D recovered as non-extremes of the top class); there are NO geometrically inert AR sequences.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1600-cube-corrected.md` §2 (supersedes the withdrawn NONINJ claim, see Dead ends #1)

Dependencies: none

### 10. Down-degree

Status: proved/agent

Statement: Down-degree: downdeg(top class) = n − #D; E_D-split projectives = projectives + non-projectives outside D.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1600-cube-corrected.md` §2; conceptual form via #4

Dependencies: relative-program:4

### 11. "The cube is a function of the marked abelian geometry (LQ, projectives, D)"

Status: refuted

Statement: "The cube is a function of the marked abelian geometry (L_Q, projectives, D)": REFUTED. Witness: linear kA3 vs k[x]/x³ × k[y]/y² × k — isomorphic marked geometries, cubes differ at three matched vertices (56 vs 56 different geometries; 32 vs 36; 42 vs 36).

Evidence:
- counterexample memo `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1800-audit-and-reconstruction.md` §3; verifying script `archive/2026-07-11-structural-reset/scripts/python/audit_and_reconstruction.py` (witness inline in memo; no separate certificate file)

Dependencies: none

### 12. Induced junctions

Status: verified-computationally (linear kA3 and block algebra, those two vertices; mechanism explained)

Statement: Induced junctions: middle cube vertices acquire junction circuits absent at both endpoints (linear kA3 at D = {I12}: ({I13,I22}, I12); block at D = {M2}). Circuits are created along the cube, not just deleted.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1800-audit-and-reconstruction.md` §4; `archive/2026-07-11-structural-reset/scripts/python/audit_and_reconstruction.py`

Dependencies: none

### 13. "χ-rigidity (χ = λ^{n−s}(λ−1)^s) holds for all relative geometries"

Status: refuted

Statement: "χ-rigidity (χ = λ^{n−s}(λ−1)^s) holds for all relative geometries": REFUTED. Witness F0 = add{S2,P1,P3,N} in A3-zigzag, χ = λ(λ−1)²(λ−2); rigidity holds at both cube endpoints, fails at middle vertices (lollipop-3: 13 of 32) — χ is an informative invariant relatively, detecting junctions among E-simples.

Evidence:
- counterexample memo `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1200-deflation-geometries.md` §4; machine audit `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1800-audit-and-reconstruction.md` §1; scripts `archive/2026-07-11-structural-reset/scripts/python/deformation_cube.py`, `archive/2026-07-11-structural-reset/scripts/python/audit_and_reconstruction.py` (witness inline in memo; no separate certificate file)

Dependencies: none

### 14. Lollipop-3 nonSS locus

Status: verified-computationally (lollipop r=3, all 32 vertices)

Statement: Lollipop-3 nonSS locus: non-supersolvable exactly at the 4 vertices containing {U2, W2, W3}; an up-set with unique minimal element. Monotonicity in general NOT proved.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1600-cube-corrected.md` §3; `archive/2026-07-11-structural-reset/scripts/python/deformation_cube.py`

Dependencies: none

### 15. Transfer theorem T1

Status: proved/agent (also verified-computationally: all 98 torsion-free classes of A3-RL, A4-RRL, A4-RLR; Catalan anchors 14/42/42)

Statement: Transfer theorem T1: for sub-closed F, deflations = all epis and D(F) = trace of L_Q(A) on F; junction at r iff r not Fac-prime; D(F) distributive ⟺ all members Fac-prime; Hom-digraph acyclic (all Dynkin path algebras) ⇒ every D(F) supersolvable.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-2000-cambrian-program.md`; `archive/2026-07-11-structural-reset/scripts/python/cambrian_tables.py`

Dependencies: none

### 16. Kernel starvation

Status: verified-computationally (A3-zigzag: 6 of 13 nonzero torsion classes differ)

Statement: Kernel starvation: for non-sub-closed E (torsion classes) the kernel condition genuinely changes the geometry — D(T) ≠ trace(T) and deforms toward Boolean.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1200-deflation-geometries.md` §3(b)

Dependencies: none

### 17. Cambrian statistics

Status: verified-computationally (A3-RL full table, 14 classes; A4-RRL/RLR, 42 classes each, W up to 12610/12510; the original sQH verdict column INVALIDATED — see Dead ends #7)

Statement: Cambrian statistics: each c-sortable w carries D(F_w) with invariants #closed sets L_w, s_w, distributivity (⟺ no multi-peak inversion in type A), and W_w = #basic words. Tables computed.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-2000-cambrian-program.md`; `archive/2026-07-11-structural-reset/scripts/python/cambrian_tables.py`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1200-deflation-geometries.md` §6

Dependencies: none

### 18. Relative QH-bridge boundary

Status: unverified (quasi-abelian input exact-source checked; relative rejective and strongly-QH bridge unproved)

Statement: **Relative QH-bridge boundary.** Torsion and torsion-free classes are quasi-abelian and their intrinsic all-short-exact structure agrees with the ambient induced structure (exact preprint source match). But Iyama's ambient module-category theorem does not prove that admissible-quotient-/subobject-closed subcategories are rejective inside an arbitrary quasi-abelian category; hence the common-word/right-strongly-QH interpretation remains unverified. It is false for general exact-structure-cube variation because `End(⊕ind A)` is constant across the cube.

Evidence:
- `threads/relative-program/notes/2026-07-12-1037-codex-exact-op-literature-map.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0700-owner-corrections-w.md`

Dependencies: none

### 19. Word-killing

Status: proved/agent

Statement: Word-killing: a fully attached relative mixed circuit forbids common words.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-2000-cambrian-program.md` (corrected, conflation-anchored definition); `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-2200-relative-meet-theorem.md` §3

Dependencies: none

### 20. Zigzag classification

Status: proved/agent (killing circuit + ambient Tsukamoto at the top; explicit words recorded only for the N-containing proper classes — the memos assert the remaining classes; independently decidable via Theorem-W stuckness, and the `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0300-counterexample.md` sweep covered both A3 orientations without reporting a zigzag discrepancy)

Statement: Zigzag classification: 13 of 14 torsion-free classes of A3-zigzag are relatively sQH; unique failure F = mod A (consistent with ambient Tsukamoto).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-2000-cambrian-program.md`; consistency check `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-2200-relative-meet-theorem.md` §5

Dependencies: none

### 21. THEOREM W (final form of the relative meet theorem; unconditional, any exact category)

Status: proved/agent (owner reviewed and confirmed the plain restatement, 2026-07-06)

Statement: THEOREM W (final form of the relative meet theorem; unconditional, any exact category): a common word exists ⟺ no bi-closed subset is stuck ⟺ the meet of the two closure systems is a convex geometry; greedy deletion never dead-ends.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-2300-stuck-set-theorem.md`; owner review `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0700-owner-corrections-w.md`

Dependencies: none

### 22. Engine lemmas (sub-closed F)

Status: proved/agent (as corrected by the counterexample memo)

Statement: Engine lemmas (sub-closed F): coupled conflation framework, alternation (stuck ⇒ ex_D, ex_I nonempty, disjoint, cross-generated), Lemmas A–F + C′, multiplicity reduction, Q-dichotomy — Q-dichotomy valid ONLY with both hypotheses explicit (Q ∈ F AND coker(μ) ∈ F).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-2200-relative-meet-theorem.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0000-absorption-engine.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0100-escaping-quotient.md`; corrections in `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0300-counterexample.md` (3)

Dependencies: none

### 23. Circuit-form conjecture ("stuck ⟺ fully attached relative mixed circuit exists")

Status: refuted

Statement: Circuit-form conjecture ("stuck ⟺ fully attached relative mixed circuit exists"): REFUTED. Witness: A4(RLR) (1→2, 3→2, 3→4), F = U = all intervals except [11],[33] — stuck, no fully attached circuit (every candidate disarmed by the two escaping quotients); + LRL mirror. Corollary: first relative Auslander algebra that is not sQH though circuit-free; the obstruction is configurational (a deflation/inflation 2-cycle [14]↔[24]). Sweep scope: all torsion-free classes of A3 (RL, RR) and all 8 orientations of A4; 55 stuck (F,U) pairs, 53 with circuits, 2 without.

Evidence:
- counterexample memo `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0300-counterexample.md` (machine-found, hand-verified root by root); verifying script `archive/2026-07-11-structural-reset/scripts/python/escaping_quotient_hunt.py` (witness inline in memo; no separate certificate file)

Dependencies: none

### 24. Ambient/relative boundary

Status: proved/agent (explanation, recorded with the counterexample)

Statement: Ambient/relative boundary: mod A has no escaping quotients — this is why the ambient meet theorem is circuit-shaped and the mixed-circuit form does not relativize.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0300-counterexample.md` (1)

Dependencies: none

### 25. E-PORT/F-PORT

Status: proved/agent

Statement: E-PORT/F-PORT: deflation absorption ((f,g) is a deflation for any g) and source deletion (unipotent removal of a component factoring through the rest) hold in ANY exact category/exact structure.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0500-three-shadows.md` §3

Dependencies: none

### 26. Distributivity trichotomy (a), sub-closed — FINAL

Status: refuted (the upgrade "distributive ⇒ all members simple top" for sub-closed F)

Statement: Distributivity trichotomy (a), sub-closed — FINAL: D(F) distributive ⟺ all members Fac-prime (T1, sharp); the simple-top upgrade is REFUTED: over C = k(ε,μ)/(ε³, ε²μ) both Fac-prime non-locals M12, N0 have all-Fac-prime submodule closures — first distributive module convex geometries with non-local members.

Evidence:
- counterexample memo `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-1600-r1-refuted.md` (GF(2), all 14 indec classes of C rebuilt and matched against the stored June table incl. μ-anchors); verifying script `archive/2026-07-11-structural-reset/scripts/python/r1_zoo_verification.py` (witness inline in memo; no separate certificate file)

Dependencies: none

### 27. The sub-closed witnesses do NOT upgrade to extension-closed

Status: proved/agent (owner's double-perp method)

Statement: The sub-closed witnesses do NOT upgrade to extension-closed: their left perps are empty, torsion-free closure = mod C imports the junction-carrier N2. Corollary: a torsion-free class containing all simples equals mod A; two-vertex algebras admit no torsion-free witness.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-1700-ext-check.md`

Dependencies: none

### 28. Carrier mechanism

Status: verified-computationally (C explicitly; chain-exit algebra D: all 20 torsion-free classes, every prime non-local's minimal torf catches its carrier; loop_x2)

Statement: Carrier mechanism: junction-carriers are extensions of submodule-closure members (over C: 8 monos M12 ↪ N2 with cokernel dim [1,1] ∈ Sub(add M12)); extension-closure imports the junction in every checked case — the exact dividing line between trichotomy cases (a) and (b), whose GENERAL form is precisely the open Carrier Theorem (#34).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-1900-carrier-tracking.md`; `archive/2026-07-11-structural-reset/scripts/python/r1_prime_torf_hunt.py`

Dependencies: relative-program:34

### 29. Distributivity trichotomy (b), torsion-free (R1′-THM)

Status: open

Statement: Distributivity trichotomy (b), torsion-free (R1′-THM): D(F) distributive ⟺ all members have simple top. Conjecture; mechanism found (#28), no witness in 3 algebras / 20+ torsion-free classes with proper perps. Since torsion-free classes ARE sub-closed, (b) reduces PURELY to the Carrier Theorem (#34).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-1900-carrier-tracking.md`; `archive/2026-07-11-structural-reset/agents/relative_program_summary.html` §3(b); reduction: `archive/2026-07-11-structural-reset/agents/codex/CODEX.md` milestone entry 209

Dependencies: relative-program:28, relative-program:34

### 30. Absolute distributivity endpoint

Status: unverified (exact preprint statement/hypotheses matched; publication certification pending)

Statement: **Absolute distributivity endpoint.** For algebraically closed `k`, `L_Q(A)` is distributive iff every indecomposable has simple top; the June G2 example shows the hypothesis is necessary. The exact statement is matched in CFY's public preprint, but no published-source identity is recorded, so this row is not `proved/literature`.

Evidence:
- `threads/relative-program/notes/2026-07-12-1037-codex-exact-op-literature-map.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-1200-cfy-correction.md`

Dependencies: none

### 31. No-prime-cover lemma

Status: proved/agent (WARNING: novelty/hidden-hypothesis check vs CFY Thm 3.10 and the June lazy-maximal material never completed — flagged G-a; `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-1200-cfy-correction.md` additionally marks it "NOT claimed new; to be checked ... before any future use")

Statement: No-prime-cover lemma: a non-local Fac-prime indecomposable is generated by a single proper local submodule.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0900-distributivity-program.md` §1; flag in `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-1400-r1-fork-extraction.md`

Dependencies: none

### 32. Lemma F-EX (fork extraction)

Status: proved/agent (the descent built on it died — see Dead ends #4 — but the lemma stands)

Statement: Lemma F-EX (fork extraction): two local submodules with tops at distinct vertices and nonzero intersection span an indecomposable with non-isotypic top, hence non-Fac-prime.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-1400-r1-fork-extraction.md`

Dependencies: none

### 33. Rank polynomials of D(ED) are unimodal and coefficientwise bottom-heavy at every computed cube vertex

Status: verified-computationally (56 vertices: zigzag, linear, block, lollipop-3 cubes)

Statement: Rank polynomials of D(E_D) are unimodal and coefficientwise bottom-heavy at every computed cube vertex. (Spun out into the BH campaign — see that thread's ledger.)

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-2100-cube-rank-attack.md`; `archive/2026-07-11-structural-reset/scripts/python/rank_cube_attack.py`; `archive/2026-07-11-structural-reset/agents/bh_campaign_summary.html`

Dependencies: none

### 34. CARRIER THEOREM (conjecture; headline target closing the trichotomy per the milestone-209 assessment — an

Status: open

Statement: CARRIER THEOREM (conjecture; headline target closing the trichotomy per the milestone-209 assessment — an agent assessment answering the owner's publication request; the bounded core attack was owner-permitted and is spent): every Fac-prime non-local indecomposable N (rep-finite, split) has a non-Fac-prime indecomposable in ext(sub(N)). With T1 (#15) this yields trichotomy (b) (#29). Model: over C, 0 → M12 → N2 → (J1,0) → 0.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/CODEX.md` milestone entry 209; `archive/2026-07-11-structural-reset/agents/codex/2026-07-09-0900-carrier-attack-1.md`; `archive/2026-07-11-structural-reset/agents/relative_program_summary.html` open problem (1)

Dependencies: relative-program:15, relative-program:29

### 35. Carrier attack, banked reductions

Status: proved/agent (the reductions; the isotypic core stays open, see #34)

Statement: Carrier attack, banked reductions: SELF-REPRODUCTION (N prime non-local ⇒ top isotypic, N ∈ Fac(proper submodule)); CASCADE LEMMA (Carrier Theorem reduces to the ENGINE configuration: P local proper submodule of W prime non-local with W ∈ Fac(P), k ≥ 2 copies); CARRIER DICHOTOMY (mixed-top case non-prime outright modulo one unproven Ext-existence lemma; isotypic corner — C's situation — is the open core, proposed formalization a one-vertex corner reduction Γ = eAe).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-09-0900-carrier-attack-1.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-09-1200-carrier-attack-2.md`

Dependencies: relative-program:34

### 36. Relative-OP formal package

Status: proved/agent

Statement: **Relative-OP formal package.** `R_def(E;q)` and `R_inf(E;q)` grade by present indecomposable isoclasses; opposition swaps them and an exact anti-self-equivalence proves graded OP. Split structures give `(1+q)^n`, products multiply, and refinement decreases both profiles coefficientwise. For `E_D(A)`, duality transports walls by `D^vee={D_k(tau_A Z):Z in D}` and pairs the profiles across `A^op`. Under extraction, the corank-one coefficients count indecomposable projectives/injectives.

Evidence:
- `threads/relative-program/notes/2026-07-12-1030-codex-relative-op-formalities.md`

Dependencies: none

### 37. Canonical duality and the limits of stable syzygy

Status: proved/agent

Statement: For a CM-finite commutative Cohen–Macaulay local ring with a
canonical module, canonical duality exchanges the two closure systems
of maximal Cohen–Macaulay modules preserving size. In general the stable
syzygy of a finite Frobenius category need not take a deflation-closed
support without projectives to an inflation-closed support.

Evidence:
- [Canonical duality, §2](notes/2026-07-12-1037-codex-exact-op-literature-map.md)
- [Syzygy obstruction](notes/2026-07-12-1030-codex-relative-op-formalities.md)

Dependencies: relative-program:36

### 38. Equidistribution in finite extriangulated categories

Status: proved/agent. No independent audit or owner check.

Statement: In an idempotent-complete extriangulated category of finite
type whose underlying additive category is linear and Hom-finite over a
commutative Artinian ring, the full replete additive subcategories closed
under targets of deflations from their objects and those closed under
sources of inflations into their objects are in bijection preserving the number of present
indecomposable isoclasses and the smallest subcategory closed both ways
containing the input. The bijection fixes every subcategory closed both
ways. Both closure systems are determined by the marked valued AR quiver.
The families in each common hull B correspond, after removing the
respective compulsory boundaries, to the two unrestricted families
in B modulo its injectives with the relative extriangulated structure
making the injectives projective before quotienting. This recursion
preserves the sequence of boundary residue division-ring multisets.
More generally, quotienting by a successor-closed set of AR vertices
with this relative construction realizes the deflation-closed interval
of subcategories containing that set, and dually for predecessors.

The matching reverses under opposites. In this same generality
it is computed by the hereditary arrows of claim 191. Starting
at a deflation-closed T, any sequence of nonidentity arrows
continued until no move is possible terminates at its partner,
even if only the single exchanges of claim 201 are allowed.
The projectives of the hereditary category of left approximation
copresentations give a move reaching the partner in at most |T|
iterations, as do the lifting tests of claim 185.

Evidence:
- [Finite-type mutation, termination, symmetry and direct comparison](notes/2027-01-01-020357-a-diamond-for-mutations-and-the-last-almost-split-row.md)
- [Categorical recursion, faithful strata and terminal parts](notes/2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md)
- [Extriangulated proof](notes/2026-12-15-234006-equidistribution-in-finite-extriangulated-categories.md)
- [Exact case and common closure calculations](notes/2026-12-15-233015-equidistribution-in-finite-exact-categories.md)
- [Alternative counting proof by a marked Hecke pairing](notes/2026-12-16-000230-marked-hecke-trace-for-extriangulated-equidistribution.md)

Dependencies: none for the categorical recursion beyond its stated sources.
The sorting construction uses op-invariance:30. The alternative count
uses its descent cancellation and the Hecke algebra of the supplied
field proof linked in op-invariance:31.

### 39. Relative-OP separation controls

Status: verified-computationally (the three named controls; stuckness also governed by row 21)

Statement: **Relative-OP separation controls.** Equality need not arise from an object permutation (a linear-`A3` torsion class fails all `5!` ground-set relabelings), need not be palindromic (29/318 type-A representatives are not), and need not admit a common deflation--inflation word (the stuck circuit-free `A4(RLR)` class has common profile `[1,6,14,19,19,15,9,4,1]`). Thus palindromy and Theorem-W/sQH mechanisms are not necessary for graded relative OP.

Evidence:
- `threads/relative-program/notes/2026-07-12-1105-codex-exact-op-first-milestone.md`; `threads/relative-program/notes/2026-07-12-1040-codex-dynkin-type-a-relative-op.md`

Dependencies: relative-program:21

### 40. Restriction and boundary recursion for graded meshes

Status: proved/agent. No independent audit or owner check.

Statement: For finite graded mesh matrices with integral valuations and
the strict inequalities of §2 of the evidence, the two mixed inverse
positivity tests define closure systems. Schur complementation outside
a set closed both ways preserves the class and restricts both families.
Left and right closed sets are parametrized by the same recursive hull
choices, with the same boundary sizes and total cardinality. In the
scope of claim 38 these are the deflation and inflation families.

Evidence:
- [Restriction, rigidity and recursion](notes/2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md)

Dependencies: the categorical application uses the AR and radical-layer
calculations of claim 38. The abstract theorem is independent.

### 41. Reflection transport and comparison with periodic sorting

Status: proved/agent. No independent audit or owner check.

Statement: On the graded meshes of claim 40 the recursive bijection
equals periodic middle sorting. It matches omitted occurrences forward,
periodically and with bounded displacement. In every finite interval
the starts and ends of the matches lying wholly inside have the same
ordered reflection product. Matched reflections are conjugate. For
claim 38 the matched residue division rings are isomorphic, so the
bijection preserves their multiset on the kept subcategories.

Evidence:
- [Reflection transport, interval identity and comparison](notes/2026-12-16-104941-what-the-reflections-remember-about-restriction.md)

Dependencies: relative-program:40, op-invariance:30.

### 42. Induced defects and the degrees of restricted meshes

Status: proved/agent. No independent audit or owner check.

Statement: In claim 38, for B closed both ways in C, induction embeds
the contravariant defects of B exactly and fully faithfully as a wide
subcategory of the defects of C. For an AR extriangle a → M → y in B
the ambient defect F is a brick with simple top at y, simple socle at
τ_C⁻¹ a and opposite radical and socle filtrations. The graded Schur
complement on B pairs a with y in degree Loewy length(F) + 1, with
middle M after summing the arrow multiplicities over degrees. Its
eliminating column records the radical layers of F. The categorical
bijection of claim 38 agrees with the sorting bijection of claim 41,
including the matching of omitted objects.

Evidence:
- [Defect induction, radical layers and regrading](notes/2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md)

Dependencies: relative-program:38, relative-program:40, relative-program:41.

### 43. Equidistribution for two Serre subcategories

Status: proved/agent. No independent audit or owner check.

Statement: Let ν from U to W be an equivalence of Serre subcategories
of an Artin module category A. Suppose Ext¹_A(F,s) and Ext¹_A(s,νF)
vanish together for every F in U and simple s of A. On subsets of
simple labels take the implications from the nonvanishing support
to the top of F, respectively to the socle of νF. The two closed
families are in bijection preserving hulls and the multiset of simple
endomorphism rings. The equivalence descends through each common hull
and gives a recursion by wide subcategories of U with face weights
as in (10)–(13). The natural duality D Ext¹_A(F,G) ≅ Ext¹_A(G,νF)
for all G, when present, descends too. It holds for claim 38 with
A = mod C, U the defects, ν the defect duality followed by Artin duality.

Evidence:
- [Extension supports, recollement and wide subcategories](notes/2026-12-16-111738-equidistribution-from-two-serre-subcategories-and-first-extensions.md)

Dependencies: none for the abstract theorem. The categorical specialization
uses the hypotheses and defect identifications of relative-program:38 and
relative-program:42.

### 44. Lifting higher AR translation from selected simples

Status: proved/agent. No independent audit or owner check.

Statement: Let n ≥ 2 and choose nonprojective simples s of an Artin
algebra Λ with Ext^i(s,Λ) = 0 for 0 < i < n and τₙs simple. Between
the Serre subcategories on those simples and their translates, τₙ
on nonprojective indecomposables extends uniquely to an additive
bijection on isoclasses transporting composition factors and preserving
short exact triples in both directions. It sends ambient projectives
to ambient injectives and preserves radical and socle filtrations.
Over a field with Λ/rad Λ separable it lifts to an exact equivalence
of these support categories. For n = 2 the natural duality in claim 43
forces this same object correspondence, with additional isolated
projective-simple to injective-simple pairs allowed.

Evidence:
- [Horseshoe construction, Euler identity and bimodule lift](notes/2026-12-16-112616-when-higher-ar-translation-sends-selected-simples-to-simples.md)

Dependencies: Iyama’s higher AR translation and duality as specified in
the evidence. The application uses relative-program:43.

### 45. A local second-translation test for the graded comparison

Status: proved/agent. No independent audit or owner check.

Statement: For claim 44 at n = 2, also allowing additional pairs of
projective simples with injective simples, the first-extension closure
systems of claim 43 using the object correspondence have the abelian
recursion, graded mesh recursion and periodic sorting bijection, all
agreeing. The induced corner simples are bricks with reversed radical
and socle filtrations. Elimination recovers their layers, the new
second-translation pairs with degree Loewy length plus one and the
middle projective multiplicities. Omitted matches preserve endomorphism
division rings if the additional pairs do.

Evidence:
- [Corner restriction and the two-sided projective resolutions](notes/2026-12-16-113047-a-local-second-translation-test-for-the-graded-theory.md)

Dependencies: relative-program:40–44.

### 46. Filtered AR pairing and reflection functors on two radical layers

Status: proved/agent. No independent audit or owner check.

Statement: In claim 42, the negative coefficients on matched rows
and columns record the associated graded of the smaller irreducible
spaces filtered by the ambient radical powers. The AR pairing in the
hull gives perfect pairings in complementary degrees summing to the
new pair degree. Over a field with all residue division algebras equal
to the field, two consecutive radical layers of the induced simple
give exceptional representations of the bipartite quivers on the
translation chains across each cut. The omitted occurrences act by
sink reflection functors and give the root transport of claim 41.
The arrow formula and slice construction also hold under claim 45.

Evidence:
- [Filtered pairing, reflection functors and a type A family](notes/2026-12-16-113351-radical-filtrations-on-irreducibles-and-reflection-functors-on-defects.md)

Dependencies: relative-program:41, relative-program:42, relative-program:45.

### 47. Radical layers through arbitrary recursion flags

Status: proved/agent. No independent audit or owner check.

Statement: In claim 38 keep the original grading through all successive
restrictions and deletions. Embed defects at any step by induction
and Serre inclusion back in the original functor category. The radical
layers of every embedded defect are the linear extension by successive
eliminating columns of their restriction to the surviving labels.
The associated graded has a filtration by shifted associated gradeds
of embedded simples as specified in §5. At every depth the embedded
simples have reversed radical and socle filtrations, the pair degrees
are one plus their original ambient Loewy lengths, and arrow degrees
on matched rows and columns come from the original radical powers.

Evidence:
- [Strictness and composition of the layer formula](notes/2026-12-16-113956-the-entire-recursion-inside-one-filtered-category-of-defects.md)

Dependencies: relative-program:38, relative-program:40, relative-program:42–44, relative-program:46.

### 48. Uniqueness of legal periodic Hecke states

Status: proved/agent. No independent audit or owner check.

Statement: For every graded mesh of claim 40 and every periodic choice
of positions, the forward parabolic transfer on common letters has
exactly one legal periodic trajectory if the choice is right sorted
and none otherwise. The reverse transfer has the dual property.
For claim 38 this holds for the two-level transfer, so the ordinary
degree-zero Hecke trace counts each valid mask once, at every period.

Evidence:
- [Uniqueness by decreasing exchanges](notes/2026-12-16-120046-strict-mesh-inequalities-force-a-unique-periodic-hecke-state.md)
- [Two-level transfer and degree-zero adjunction](notes/2026-12-16-000230-marked-hecke-trace-for-extriangulated-equidistribution.md)

Dependencies: relative-program:40, relative-program:41, op-invariance:30.

### 49. Length differences, Bruhat covers and defect layers

Status: proved/agent. No independent audit or owner check.

Statement: For the two matched masks D,E of claim 41 let x be the
stable past suffix on future colours at any cut, y its reverse.
Then x(D)y(D)⁻¹ = x(E)y(E)⁻¹ length additively. The length increase
from x(E) to x(D) equals that from y(D) to y(E) and counts matches
crossing the cut. A saturated Bruhat chain from x(E) to x(D) has
one right reflection per crossing, with roots given by the expanded
eliminating rows. For claim 38 before an integral height these are
two consecutive radical layers of the embedded defects of claim 47
with the stated residue normalization. The length increase is the
sum of their Loewy lengths plus one per elementary step before lifting.

Evidence:
- [Internal greedy words and labels of the crossings](notes/2026-12-16-120751-the-coxeter-length-difference-counts-moving-defects.md)

Dependencies: relative-program:40, relative-program:41, relative-program:47, relative-program:48.

### 50. Full subcategories of graded dg mesh categories

Status: proved/agent. No independent audit or owner check.

Statement: Over any field take a graded mesh of claim 40 with integral
arrow multiplicities and perfect mesh tensors. Form the free dg
category with one generator of cohomological degree −1 per pair whose
differential is its mesh. On a set closed both ways the full dg
subcategory is quasi-isomorphic in internal degree to that for the
Schur complement with suitable perfect tensors. Thus the ordinary
mesh categories agree on this corner as graded categories. On
killing a left or right closed set the dg mesh has no negative
cohomology and the ordinary path Hilbert matrix is the inverse
of the remaining principal matrix.

Evidence:
- [Path presentations, cancellation and rigidity of homogeneous relations](notes/2026-12-16-121503-full-subcategories-of-graded-dg-mesh-categories.md)

Dependencies: relative-program:40, relative-program:41. The comparison to
ambient irreducibles uses relative-program:46.

### 51. One-sided rejectivity and degrees of approximations

Status: proved/agent. No independent audit or owner check.

Statement: In claim 38 assume every injective has epic minimal source,
equivalently every projective has monic minimal sink. Deflation closure
is equivalent to right rejectivity and containing all deflation targets
from zero. The dual result holds. The two mixed inverse matrices give
radical layers of the ideal quotient and the degrees of strict monic
right approximations as in (5)–(6). Hulls inherit the boundary
hypothesis, and the entire Schur complement records filtered
irreducibles, including arrows from injectives to projectives. The
boundary hypothesis holds automatically after the costable step,
even if the original category did not satisfy it.

Evidence:
- [Ladders, second extensions and strict approximations](notes/2026-12-16-122807-closure-rejective-subcategories-and-the-degrees-of-approximations.md)

Dependencies: relative-program:38, relative-program:40, relative-program:46.
The module case of rejectivity is qh-bridge:2.

### 52. Exact gluing and the hereditary categories of the cuts

Status: proved/agent. No independent audit or owner check.

Statement: In claim 50 on each finite interval in the height lift,
use contravariant dg modules with finite-dimensional total cohomology.
Left closure is equivalent to vanishing of negative cohomology after
killing the kept positions and t-exactness of coinduction from their
corner, on all intervals. Right closure uses induction instead.
Mesh pairs are Serre pairs of simples with shift two. Across a cut
the next occurrences of common colours generate a hereditary derived
category realizing the Coxeter form. Replacing an active occurrence
by its successor is derived sink reflection through a common
orthogonal subcategory. In the split case of claim 38, induction
and inflation realize the associated graded of the embedded defects
of claim 47, and the roots of claim 49 are exceptional representations.

Evidence:
- [Derived gluing, Serre pairs and the hereditary slices](notes/2026-12-16-123313-closure-as-exact-gluing-and-the-coxeter-group-of-a-hereditary-slice.md)

Dependencies: relative-program:41, relative-program:46, relative-program:47, relative-program:49, relative-program:50.

### 53. Original filtration on all morphisms after a boundary deletion

Status: proved/agent. No independent audit or owner check.

Statement: In claim 38 use the costable flag and retain the original
degrees. At any stage after at least one boundary deletion, let X
be the surviving labels, Z the deleted boundaries and I the original
injectives. The associated graded of the current category for the
image filtration of the original radical is the full subcategory
on X of the ordinary graded mesh of C/[I ∪ Z]. Every arrow degree,
including between unmatched ends, is given by the filtration on
irreducibles, and there are no extra graded irreducibles. For a
deflation-closed set the mixed inverse computes filtered quotient
morphisms and strict monic right approximations. In split type the
associated graded has the full graded mesh presentation for the
current matrix. Dually use a stable flag.

Evidence:
- [Quotients, row supports and graded morphisms](notes/2026-12-16-123951-all-morphisms-after-the-first-boundary-deletion.md)

Dependencies: relative-program:38, relative-program:40, relative-program:47, relative-program:50, relative-program:51.

### 54. AR translation on filtered morphisms and arbitrary flags

Status: proved/agent. No independent audit or owner check.

Statement: At any stage of claim 38, allowing both stable and costable
deletions, filter morphisms by the images of the original radical
powers. Let n_y be the inherited degree of the pair ending at y.
The actual stable-to-costable AR equivalence sends filtration step
d on maps y → z onto step d+n_y−n_z on maps τy → τz. The identity
(2) of the evidence gives the shift on arbitrary embedded defects.
After the first deletion the morphism and approximation formulas
of claim 53 hold on both sides for any mixture of the two deletions.

Evidence:
- [Identities in coinduced functors and the change of filtration](notes/2026-12-16-124421-the-actual-ar-equivalence-has-the-predicted-shifts.md)

Dependencies: relative-program:38, relative-program:40, relative-program:47, relative-program:53.

### 55. Common factors of the two additive quotients

Status: proved/agent. No independent audit or owner check.

Statement: For a matched pair T,U of claim 38 the ideal quotients
C/[T] and C/[U] admit descending full subcategories with the same
successive ideal quotients C_j/[B_j] for the successive hulls.
The equivalences respect original filtrations up to the differences
of accumulated object shifts. For monic projective sinks the two
bounded derived functor categories admit semiorthogonal decompositions
with these same derived pieces, each of global dimension at most
two on its heart. Without that hypothesis the first piece is the
supported subcategory with this heart. Inflation from its ordinary
derived category need not be fully faithful. The whole categories
need not be derived equivalent even for modules of type A₃.

Evidence:
- [Corners, derived gluings and two type A examples](notes/2026-12-16-125149-common-factors-of-the-two-ideal-quotients.md)

Dependencies: relative-program:38, relative-program:42, relative-program:51, relative-program:54.

### 56. Simultaneous reflection over residue division rings and a degree bound

Status: proved/agent. No independent audit or owner check.

Statement: In claim 54 at each cut the embedded simple defects of
all pairs crossing at a given stage give Hom-orthogonal exceptional
representations in the original hereditary slice over the residue
division rings. Their endomorphisms, normalized dimension vectors
and valued Ext-quiver recover the current residues, transported
roots and active diagram. Their extension closures are nested wide
hereditary subcategories through the flag and induce embeddings of
the active Coxeter groups. The sum of the inherited pair degrees
at any stage is at most twice the original number of nonprojective
indecomposables. Equality holds precisely when all original pairs
remain with their degrees.

Evidence:
- [Reflection functors of species and the simultaneous bound](notes/2026-12-16-130743-simultaneous-reflection-of-defects-over-the-residue-division-rings.md)

Dependencies: relative-program:41, relative-program:46, relative-program:47, relative-program:49, relative-program:54.

### 57. Exact embeddings of hereditary slices under mesh restriction

Status: proved/agent. No independent audit or owner check.

Statement: For an integral graded mesh as in claim 50, at any cut,
inflate the representations of the active quiver of a hull's Schur
complement, induce from the hull and evaluate on the original active
quiver. This gives a fully faithful exact functor of hereditary
categories with extension-closed image, fully faithful also on bounded
derived categories. Its image is characterized by the propagation
test in §3. On modules supported at paired ends, evaluation commutes
with induction as in (3), hence also with flags of restrictions
and principal boundary deletions.

Evidence:
- [Kernels, cokernels and the slice embeddings](notes/2026-12-16-130949-exact-embeddings-of-hereditary-slices-under-mesh-restriction.md)

Dependencies: relative-program:40, relative-program:41, relative-program:50, relative-program:52.

### 58. Uniform functorial lifting of higher translation

Status: proved/agent. No independent audit or owner check.

Statement: For each fixed n ≥ 2, a commutative Artinian ring R has
the property that for all Artin R-algebras and choices of nonprojective
simples in claim 44 the object correspondence lifts to an R-linear
exact equivalence if and only if R is a finite product of perfect
fields. The same characterization holds if one merely requires
R-linear equivalence of the two support categories. They can fail
even to be additively equivalent over an imperfect field or in
mixed characteristic. At n = 2 the local theorem in claim 45 can
therefore apply to a projective category admitting no extriangulated
structure with the prescribed boundaries.

Evidence:
- [Local endomorphism rings on a line and syzygies of the simples](notes/2026-12-16-131810-the-uniform-lifting-property-for-higher-translation.md)

Dependencies: relative-program:38, relative-program:43–45.

### 59. Recovery of defect categories from one noncrossing partition

Status: proved/agent. No independent audit or owner check.

Statement: For any stage in claim 54 a defect of the original category
belongs to the embedded defect category iff all its consecutive pairs
of radical layers, including the pure top and last layer, belong to
the wide subcategory of claim 56 in the separated hereditary category
of the stable category. Inclusion of the defect images is equivalent
to inclusion of the wide subcategories, absolute order of their
noncrossing partitions, ordinary inclusion of their reflection
subgroups and inclusion of their cones of simple classes. At the
first hull the partition recovers the least hull with the same image.
For ordinary modules the fibre consists precisely of the independent
semisimple factors, with enumerator (6) of the evidence.

Evidence:
- [Recovery, the order comparison and the Boolean fibres](notes/2026-12-16-132814-a-noncrossing-partition-recovers-a-category-of-defects.md)

Dependencies: relative-program:43, relative-program:47, relative-program:54, relative-program:56. Hubery–Krause as detailed in §3 of the evidence.

### 60. Noncrossing flags and the factors of the sorting states

Status: proved/agent. No independent audit or owner check.

Statement: Both closed families of claim 38 have the same parameters,
strict descending chains in the single noncrossing interval of claim
59 with the tests of §2 of the evidence and one independent face per
entry. Formula (4) there recovers the only possible least hull from
the simple classes in each slice subcategory. The nonterminal weight
is the hull size minus the number of pure sink simples, the terminal
weight the whole hull size. At each entry the Serre subcategory on
the translated pairs advancing omissions gives a noncrossing element
below it. Their reverse product is the inverse left state times the
right state of claim 49, and the sum of their reflection lengths is
the ordinary length difference.

Evidence:
- [Recognition, size weights and the noncrossing factors](notes/2026-12-16-133052-common-noncrossing-flags-and-the-factors-of-the-sorting-word.md)

Dependencies: relative-program:38, relative-program:40, relative-program:43, relative-program:47, relative-program:49, relative-program:56, relative-program:59.

### 61. Two-sided ideals and the noncrossing rank gap

Status: proved/agent. No independent audit or owner check.

Statement: For a representation-finite Artin algebra Λ, let u_I
be the partition of mod(Λ/I) in claim 59. Then u_I ≤ u_L iff
I ∩ rad Λ contains L ∩ rad Λ. Moreover I contains L iff u_I ≤ u_L and
the simples killed by I are among those killed by L. Strict
inclusion inside the radical decreases absolute length by at least
two, with the stronger bound (4) of the evidence. At the top the
partitions in this image two ranks below the Coxeter element
correspond to the nonsimple indecomposable projective injectives.
The order embedding of the radical ideals need not preserve
ambient meets or joins.

Evidence:
- [The two ideal tests, gap and four partitions of the fork](notes/2026-12-16-133521-two-sided-ideals-in-a-noncrossing-interval.md)

Dependencies: relative-program:38, relative-program:46, relative-program:47, relative-program:56, relative-program:59–60.

### 62. Linear recovery and the nilpotent shift

Status: proved/agent. No independent audit or owner check.

Statement: For any stage of claim 59 membership of an original defect
in the embedded category is equivalent to membership of every adjacent
radical-layer class (including both ends) in the real span S of the
crossing roots. It is also equivalent to the top test and ordinary
composition-span test of §1. Inclusion of the spans detects inclusion
of the categories. The two partial shifts (1) on S have Jordan blocks
of sizes the inherited pair degrees. Equations (5)–(6) and the ungraded
closure tests of §4 recognize the realized subspaces and noncrossing
entries without mesh expansion.

Evidence:
- [Linear tests, Jordan blocks and the recognition criterion](notes/2026-12-16-134923-the-subspace-test-and-the-nilpotent-shift-of-a-mesh.md)

Dependencies: relative-program:47, relative-program:56, relative-program:59, relative-program:60.

### 63. Defect subbundles and the two boundary depths

Status: proved/agent. No independent audit or owner check.

Statement: The kernel bundle (1) for every stage of claim 59 splits
with twists minus the inherited pair degrees. Its H¹ after twisting
by −1 realizes the subspace of claim 62 and its inclusion order.
For ordinary module categories of representation-finite Artin algebras
the integral sequence (5) has torsion cokernel only at zero and infinity.
For any ideal I in the radical its lengths at individual projectives
and injectives are the depths of p → p/pI and ann_i(I) → i. Their sum
is the absolute corank of u_I, and coordinatewise comparison detects
ideal inclusion. The simultaneous coordinates (8) are compatible with
base change.

Evidence:
- [Bundles, truncation at the two sections and the order test](notes/2026-12-16-135614-the-defect-subbundle-on-the-projective-line.md)

Dependencies: relative-program:47, relative-program:51, relative-program:59, relative-program:61, relative-program:62.

### 64. A common exceptional sequence for all two-sided ideals

Status: proved/agent. No independent audit or owner check.

Statement: For any representation-finite Artin algebra the adjacent
radical layers of Hom(−,s) and the translated opposite layers of
Hom(s,−) for the vertex simples s give the explicit complete
exceptional sequence of root lines (1) in the separated stable
species. Every partition of claim 61 comes from a subsequence
selected by the two boundary depths (2). All subsequences give a
Boolean subposet with meets and joins in the ambient noncrossing
interval, even for infinite Coxeter groups.

Evidence:
- [The factorization and its threshold subsequences](notes/2026-12-16-135807-all-radical-ideals-select-subwords-of-one-exceptional-sequence.md)

Dependencies: relative-program:51, relative-program:59, relative-program:61, relative-program:62, relative-program:63.

### 65. Semistability along the defect flags

Status: proved/agent. No independent audit or owner check.

Statement: At any stage in claim 59 the embedded defect category in
mod C and in Def C is the perpendicular of the two-term presilting
complex (1) in the evidence, hence the semistable category for every
weight (2). Its simples are the stable objects. Formula (5) describes
all coordinate choices for this construction with prescribed stables.
Every whole defect flag can be realized by successive perturbations of
weights in one original space over the given Artinian base, uniformly
for all modules.

Evidence:
- [Presilting complexes, support intervals and perturbation](notes/2026-12-16-140322-semistability-and-two-term-reduction-along-the-defect-flags.md)

Dependencies: relative-program:43, relative-program:47, relative-program:59, relative-program:62.

### 66. The size and periodicity of negative Calabi–Yau configurations

Status: proved/agent. No independent audit or owner check.

Statement: In the finite triangulated setting of §1 of the evidence
with shift orbit of N vertices and radical nilpotency index L, put
m = (d+1)(L+1) − 2, ν = Serre composed with shift by d. A ν-stable
d-orthogonal set A has m |A| ≤ 2N, with equality exactly for
(−d)-Calabi–Yau configurations. Equivalently one has equality and the
power identity (1) on the separated slice, with no prior orthogonality
test. The counts refine by division rings and separately by fixed
points as in (3). In particular the simple count in each stable
component of a representation-finite selfinjective Artin algebra is
the number of vertices divided by L, also separately by residue type.

Evidence:
- [The two-layer shift, the configuration criterion and signed cyclic bases](notes/2026-12-16-141706-the-size-and-periodicity-of-negative-calabi-yau-configurations.md)

Dependencies: relative-program:56, relative-program:59, relative-program:64 (for the comparison of the two strings).

### 67. Initial ideals, products and the valued AR quiver

Status: proved/agent. No independent audit or owner check.

Statement: For any representation-finite Artin algebra, grading the
regular module and its endomorphisms by radical depth in the module
category induces a bijection of module labels preserving the two
closures and their universal approximations. All two-sided ideals
after grading are homogeneous. Taking initial ideals is a lattice
isomorphism preserving multiplication and both residuals, with the
submodule formulas (2) in the evidence. The valued AR translation
quiver alone determines the ideal lattice with products and the
annihilators, universal quotients and universal submodules at every
hull.

Evidence:
- [AR grading, ideal residuals and endpoint chains over Artin bases](notes/2026-12-16-142215-ideal-multiplication-survives-passage-to-the-ar-grading.md)

Dependencies: relative-program:38, relative-program:40, relative-program:51, relative-program:61.

### 68. A one-sided radical-length criterion for abelianness

Status: proved/agent. No independent audit or owner check.

Statement: For a finite strict τ-category over an Artinian base as
in §1 of the evidence, let d_p be the last nonzero radical degree out
of a τ-projective p. Their sum is at least twice the number of
nonprojective labels. Equality is equivalent to abelianness, also
equivalent to every τ-injective appearing at a last degree out of
some p. The excess is a length at infinity. In the abelian case
the matrix identity (5) is realized by perfect pairings in
complementary degrees.

Evidence:
- [The boundary matrix, last layers and abelianness](notes/2026-12-16-142706-a-radical-length-criterion-for-a-finite-strict-tau-category-to-be-abelian.md)

Dependencies: relative-program:63, relative-program:67 (for the pairing).

### 69. The Grothendieck group along the integer lift

Status: proved/agent. No independent audit or owner check.

Statement: For an ordinary degree-two mesh as in §1 of the evidence,
the cokernel sheaf of the paired columns has H⁰ after twisting by −1
equal to the separated slice. Coordinate multiplication gives its
partially defined shift. On the reversible part the symmetric form is
positive definite and the shift has finite order. The Smith factors
over ℂ are squarefree with roots of unity, also for all inherited
stages of claim 47. With integral scaling as in §5 the cyclic mesh
presentations have group (5), a linear free part plus a correction
depending only on a gcd. Ordinary module summands are indexed by
simples and the subsequences in claim 64 are intervals on each chain.

Evidence:
- [Cokernel sheaf, finite order and the cyclic presentation](notes/2026-12-16-143638-the-grothendieck-group-along-the-integer-lift.md)

Dependencies: relative-program:40, relative-program:42, relative-program:47, relative-program:56, relative-program:63, relative-program:64, relative-program:68.

### 70. Completing the stable mesh from a configuration

Status: proved/agent. No independent audit or owner check.

Statement: In the setting of claim 66, add a vertex p_a in a path
a → p_a → τ⁻¹a for each chosen a. The extended mesh matrix has
determinant one. The block C of its inverse on the new vertices
has the presentation and signed reciprocity of (1) in the evidence.
For d = 1 this realizes the additive gr D as the stable category
of a representation-finite selfinjective Artin algebra. For d > 1
the inverse has a negative coefficient in degree 2L+1.

Evidence:
- [Compression of the shift, reciprocity and the abelian realization](notes/2026-12-16-144417-completing-a-stable-mesh-from-a-configuration.md)

Dependencies: relative-program:51, relative-program:56, relative-program:66, relative-program:68, relative-program:69.

### 71. Cyclotomic blocks of the radical-layer matrix

Status: proved/agent. No independent audit or owner check.

Statement: For a finite strict τ-category as in claim 68 take rows
R₀ and columns Y of the integral radical-layer matrix with R₀
containing the projectives, Y and all defined τ⁻¹Y. Every rational
Smith factor is squarefree cyclotomic. Over ℤ[z,z⁻¹] the transpose
presents a finitely generated abelian group with z of finite order.
For the full Cartan block of a selfinjective algebra it is free of
rank twice the number of nonprojective labels, with the dual of z⁻¹
given by the stable shift of two layers. For selected columns it
can have torsion even when all rational factors are units.

Evidence:
- [Complementary presentations, cyclic groups and a valued example](notes/2026-12-16-144656-cyclotomic-blocks-of-the-radical-layer-matrix.md)

Dependencies: relative-program:66, relative-program:68, relative-program:69.

### 72. Realizing configurations by a projected derived reflection

Status: proved/agent. No independent audit or owner check.

Statement: With the species and the insertion of claim 70, the dg
mesh Γ of §1 of the evidence is proper of amplitude [1−d,0].
Composition gives (1) there. The new-vertex corner Λ is
d-self-injective over the common residue field, with Γ computing
all nonpositive derived maps on its finite CM window. Its additive
H⁰ is equivalent to that window, whose stable category identifies
additively with gr D with the given shift on labels. The weights
of all d shifts of the simples are given by (4).

Evidence:
- [Nilpotence, perfect composition and recognition of the entire window](notes/2026-12-16-145454-from-the-coxeter-cut-to-a-selfinjective-dg-algebra.md)

Dependencies: relative-program:52, relative-program:56, relative-program:66, relative-program:70.

### 73. Classifying hulls by maps between the boundaries

Status: proved/agent. No independent audit or owner check.

Statement: In claim 38 the two closures commute. Maps through the
hull between projectives and injectives give a join map to the
subbimodule lattice, an order embedding under the monic sink
hypothesis of claim 51 and onto under §1(3) of the evidence. For
a proper nonpositive d-truncated dg algebra over a field, d ≥ 2,
the hulls of its d-extended category are exactly the windows of
quotients by subbimodules of H^{1−d}, even without finite type.
In finite type the latter lattice is distributive, its opposite
embeds into absolute order with (6)–(8), without extra labels.

Evidence:
- [Boundary maps, bottom cohomology, depths and endpoint chains](notes/2026-12-16-150517-classifying-hulls-by-maps-between-the-boundaries.md)

Dependencies: relative-program:38, relative-program:51, relative-program:59, relative-program:60, relative-program:62, relative-program:63, relative-program:67.

### 74. Universal boundary paths separate the hulls

Status: proved/agent. No independent audit or owner check.

Statement: In every graded mesh of claim 40 a label belongs to
the hull of T exactly when its space of paths between the two
boundaries modulo mesh relations is contained in the sum of those
for T, using all copies for valuations as in §2 of the evidence.
One finite weight bound suffices, at most 4n for n labels and
ordinary degrees. The corresponding boundary blocks of the
omitted inverse series change strictly on strict hull inclusions.
The actual boundary spaces in a finite exact category need not
distinguish hulls without the hypothesis in claim 73.

Evidence:
- [A five-object example and a finite weight bound](notes/2026-12-16-151337-universal-boundary-paths-separate-the-hulls.md)

Dependencies: relative-program:40, relative-program:50, relative-program:73.

### 75. The next hull is a common extension annihilator

Status: proved/agent. No independent audit or owner check.

Statement: Work in any fixed first hull in claim 38. The extensions
from injectives to projectives killed by all pushouts to T are
exactly those killed by all pullbacks from U when T and U match.
For full-hull inputs this equality is equivalent to having the
same next hull. The attainable subbimodules are exactly (7) in
the evidence. Each has a unique largest member on each side.
These pairs are precisely the two zero sets of the defects of
any single conflation with projective start and injective end.

Evidence:
- [The one-sided AR pairing, common images and the two-step polynomial](notes/2026-12-16-151642-choosing-the-next-hull-by-a-single-extension.md)

Dependencies: relative-program:38, relative-program:73.

### 76. Reversible roots and the largest triangulated subcategory

Status: proved/agent. No independent audit or owner check.

Statement: In claim 38 a sink simple reaches its first negative
root under the partial shift of claim 69 exactly for an object x
forced by deflations from zero. Allow the last negative sink
to be projective. The return is to the negative simple at Ωx
after 1 + LL C(−,x) steps, where Ωx → 0 → x. The cycles give
the largest summand-closed triangulated subcategory. The derived
partial reflection on the separated slice has a reversible thick
subcategory with hereditary Dynkin heart. Its indecomposables
are the positive real roots in the reversible space, given by
the consecutive Hom layers for those cycles.

Evidence:
- [The sign change, path calculation and derived reflection](notes/2026-12-16-153921-the-reversible-roots-and-the-largest-triangulated-subcategory.md)

Dependencies: relative-program:38, relative-program:42, relative-program:56, relative-program:69.

### 77. A fixed point classification of thick subcategories

Status: proved/agent. No independent audit or owner check.

Statement: The thick subcategories of the largest triangulated
subcategory in claim 76 are order isomorphic to the noncrossing
partitions of the reversible hereditary category fixed by conjugation
by the partial shift there. Perpendiculars are the two Kreweras
complements. A label belongs exactly when its sink root lies in the
moved space. For finite triangulated input the whole separated slice
is used, without standardness or algebraicity. Additive equivalences
preserve the thick subcategories on all nonisolated components.

Evidence:
- [The perpendicular test and the fixed subposet](notes/2026-12-16-154246-thick-subcategories-as-fixed-noncrossing-partitions.md)

Dependencies: relative-program:59, relative-program:76.

### 78. Induced defects for a triangulated subcategory

Status: proved/agent. No independent audit or owner check.

Statement: For any thick A in claim 77 the simple objects of
its fixed hereditary subcategory are exactly the adjacent layers
of the induced simple defects of A. The elimination matrices
and the Schur complement give those radical layers, the graded
irreducibles and the mesh degrees, even with a signed omitted
inverse. The adjoints are strict, AR translation shifts the
ambient filtration as in claim 54, and the layer-span test
recovers the entire wide category induced from mod A.

Evidence:
- [Reflection with the selected sinks removed and the equality of the layer bounds](notes/2026-12-16-154718-induced-defects-for-triangulated-subcategories.md)

Dependencies: relative-program:42, relative-program:46, relative-program:54, relative-program:62, relative-program:76, relative-program:77.

### 79. The integer lift is the hereditary derived cover

Status: proved/agent. No independent audit or owner check.

Statement: For any thick A in claim 77, the integer cover of A
graded in the original radical filtration is the bounded derived
category of its fixed hereditary subcategory. Height translation
is B. Its dg orbit is triangulated with underlying additive
category gr_C A. It is also per Δ modulo its perfect objects of
finite total cohomology, where Δ is the full corner of the ambient
dg mesh on A. For triangulated C and A = C this identifies the
ordinary AR lift, including mesh composition and translation.

Evidence:
- [The dg reflection, density of the orbit and localization](notes/2026-12-16-155346-the-integer-lift-as-a-hereditary-derived-category-and-a-dg-orbit.md)

Dependencies: relative-program:76, relative-program:77.

### 80. Independence of the stable triangulation in the dg realization

Status: proved/agent. No independent audit or owner check.

Statement: For the data of claim 72 the stable Cohen–Macaulay
category of the dg corner is triangle equivalent to the orbit of
claim 79. The equivalence preserves the labelled graded mesh.
It therefore identifies all the stable triangulations obtained
from the same stable species, even for different configurations
and different d. It does not identify an arbitrary original
triangulation on the ungraded category.

Evidence:
- [The two quotient orders and the singularity category](notes/2026-12-16-155513-one-stable-triangulation-for-all-configuration-realizations.md)

Dependencies: relative-program:72, relative-program:79.

### 81. Reducing each choice of projective-injectives to one quotient

Status: proved/agent. No independent audit or owner check.

Statement: Prescribe the exact intersection with the common
boundary J. Both closures, the hull and the bijection on
remaining labels are those of C/[J] with the relative structure
making all surviving outgoing neighbours of the omitted members
of J projective. For Frobenius C this is a problem in one stable
triangulated category. Its right perpendicular to the thick
closure of all such neighbours identifies the largest triangulated
subcategory of C.

Evidence:
- [Quotienting, omitting and marking the projective-injectives](notes/2026-12-16-160042-fixing-the-projective-injectives-reduces-to-one-quotient.md)

Dependencies: relative-program:38, relative-program:76.

### 82. The gap between periodic vectors and periodic roots

Status: proved/agent. No independent audit or owner check.

Statement: For Frobenius input take the shift-orbit span of
the outgoing boundary vectors in the stable slice. Its right
Euler perpendicular is the linear reversible space. Passing
first to the least noncrossing moved space containing the span
gives the root-generated reversible space by the same operation.
For t ≥ 3 and 1 ≤ k < t a family with a single boundary vertex
has zero reversible roots, linear dimension
2(t−1)(gcd(k,t)−1) and cyclic groups given by (5) in the evidence.

Evidence:
- [The two perpendiculars and a calculation for all heights](notes/2026-12-16-160255-periodic-vectors-and-periodic-roots-differ-by-noncrossing-closure.md)

Dependencies: relative-program:69, relative-program:70, relative-program:72, relative-program:76, relative-program:77, relative-program:81.

### 83. All higher mesh terms preserve the graded cohomology

Status: proved/agent. No independent audit or owner check.

Statement: On a finite species over a field with positive integer
weights, locally finite arrows, perfectly paired meshes and at most
one mesh per start and end, add arbitrary higher-weight series of
ordinary paths to the relation differentials, respecting bimodules.
In the weight completion the associated graded cohomology category
is the original bigraded cohomology with composition. This holds in
the simultaneous family over any commutative coefficient algebra.
No ordinary flatness or finite-dimensional mesh hypothesis is needed.

Evidence:
- [The two filtrations and generation on the cover](notes/2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md)

Dependencies: Iyama's radical layers, §7.2, and the truncated-shift
argument of extended-module-categories with sources in the evidence.

### 84. A filtered mesh enhancement and lifting prescribed equivalences

Status: proved/agent. No independent audit or owner check.

Statement: For a fully paired finite-dimensional ordinary mesh over
a field, every higher deformation A of the completed dg mesh has
per A / fd additively equivalent to add H⁰A by the representables.
The quotient preserves all nonpositive Hom between them. A finite
additive category with separable residue division rings admits a
triangulation iff its radical grading is such an ordinary mesh, iff
it admits a dg-enhanced triangulation. Any k-linear equivalence between
two such enhanced categories lifts to a triangle equivalence provided
it intertwines suspension on the isolated vertices up to natural
isomorphism. The completed presentation models the connective
truncation with the prescribed degree-zero maps.

Evidence:
- [The first sign change, density and base change to the completion](notes/2026-12-16-161818-a-triangulation-from-a-deformed-mesh-and-lifting-a-prescribed-equivalence.md)

Dependencies: relative-program:79, relative-program:83.

### 85. Deformation and occurrence for finite windows

Status: proved/agent. No independent audit or owner check.

Statement: Suppose a homogeneous dg mesh over a field is proper in
degrees 1−d through 0 with projective and injective boundaries paired
by shifted duality as in (1) of the evidence. Every completed higher
mesh perturbation is the connective enhancement of a finite d-layer
window with the same full AR data, with a finite dg model. This applies
to every configuration of claim 72 and every full AR quiver of an
existing finite window over an algebraically closed field. In
characteristic two all subsets of the available marks in
extended-module-categories:9 occur on that fixed quiver, with split
prime-field models preserving all indecomposables under any field
extension.

Evidence:
- [Lifted traces, coinduction and occurrence](notes/2026-12-16-162355-all-higher-mesh-terms-realize-finite-windows.md)

Dependencies: relative-program:72, relative-program:83,
extended-module-categories:3,8,9, multiplicative-basis-conceptual-proof:6,7.

### 86. Deletion and singularities of arbitrary dg mesh corners

Status: proved/agent. No independent audit or owner check.

Statement: Let A be a proper completed dg mesh of claim 83 with
ordinary weights one and mesh weights two. For any subset P, put
Λ = A(P,P) and project away P to form B, retaining empty relation
generators. Then per A modulo the representables at P is per B,
and D_fd(Λ) / per Λ is per B / D_fd(B). For a finite triangulated
category over a field with separable residue division rings, inserting
the vertices of a configuration of claim 66 in a deformed presentation
recovers the original additive category as stable CM of a finite
window. For dg-enhanced input this identifies the given triangles
through the prescribed equivalence.

Evidence:
- [Projection by simple resolutions and the two quotients](notes/2026-12-16-162630-vertex-deletion-and-the-singularities-of-the-complementary-corner.md)

Dependencies: relative-program:66, relative-program:72, relative-program:80,
relative-program:83, relative-program:84, relative-program:85.

### 87. The singularity graph of the complementary mesh

Status: proved/agent. No independent audit or owner check.

Statement: For a completed dg mesh B as in claim 86 with finite H⁰,
let K,H be its mesh and radical-layer polynomials in multiplicity
coordinates. Put T(z)=K(z)H(z)−1, directed by columns. The quotient
per B / D_fd(B) vanishes iff T(1) is nilpotent. It is Hom-finite iff
T(1) has bounded powers, and then has precisely the cyclic vertices
as indecomposables, with inverse shift given by their cycles. Nonzero
maps require equal mean cycle weights. The filtration from H⁰B gives
the corresponding graded quotient of the homogeneous model, including
composition. This computes singularities for arbitrary corners in
claim 86, including End(X) for sums of modules over a representation-
finite algebra with separable indecomposable residue division rings.

Evidence:
- [The syzygy graph, stabilization and the grading on surviving maps](notes/2026-12-16-163238-finite-singularities-from-the-two-radical-layer-recurrences.md)

Dependencies: relative-program:83, relative-program:84, relative-program:86,
extended-module-categories:2.

### 88. The Dynkin section of a finite singularity category

Status: proved/agent. No independent audit or owner check.

Statement: In claim 87 with bounded powers, the graded quotient
for the homogeneous model is a hereditary Dynkin derived category.
Its integral Grothendieck group is coker K(z) over ℤ[z,z⁻¹], of
rank deg det K(z), and the positive roots count the total weights
of the syzygy cycles. A backwards greedy basis recovers its AR
quiver and the valued AR quiver of the singularity category for
every higher deformation. In this scope vanishing is equivalent
to det K(z) = 1, the ambient graded Cartan determinant criterion
in the ordinary corner case.

Evidence:
- [The section, the integer classes and their AR relations](notes/2026-12-16-164057-recovering-the-dynkin-cover-of-a-singularity-category-from-the-mesh-polynomial.md)

Dependencies: relative-program:86, relative-program:87.

### 89. The Tor bimodule of a quotient and the ordinary corner over an Artin base

Status: proved/agent. No independent audit or owner check.

Statement: For C a finite idempotent complete Hom-finite strict
τ-category over a commutative Artin ring and P a sum of selected
indecomposables, let E=C/[P]. Its representables have filtered
minimal resolutions over C which remain minimal exact over gr C
on taking the grading. The weights follow from the valued mesh.
Tor₂^C(E,E) is projective on each side and realizes the discarded
matrix T(z) of claim 87 by taking approximation kernels modulo P.
The singularity category of End_C(P) is the stabilization by this
functor, with the tests of claim 87 and the graded comparison and
AR reconstruction of claim 88, using the ambient filtration.

Evidence:
- [The resolutions, lifts and singularity category](notes/2026-12-16-164909-approximation-kernels-tor-and-singularities-over-an-artin-base.md)

Dependencies: relative-program:86, relative-program:87, relative-program:88,
enomoto-questions:11, enomoto-questions:12.

### 90. Lifting through the nonperiodic vertices

Status: proved/agent. No independent audit or owner check.

Statement: For completed dg meshes as in claim 83 with finite
species, weights one and two, any filtered dg isomorphism after
projection onto the periodic translation orbits lifts if its
leading data extend to the quadratic species. With separable
residues and finite-dimensional H⁰ there, an ordinary additive
equivalence and compatible empty mesh data suffice. For the
insertion of claim 70 the extension condition just matches the
marked vertices.

Evidence:
- [The relative rotation argument](notes/2026-12-16-165234-lifting-an-isomorphism-of-the-periodic-mesh-through-its-boundary.md)

Dependencies: relative-program:83, relative-program:84,
multiplicative-basis-conceptual-proof:3.

### 91. A cone test for recovering nonpositive Hom

Status: proved/agent. No independent audit or owner check.

Statement: Let C be a finite-type full extension-closed idempotent
complete subcategory of a k-linear dg-enhanced triangulated category
D, with all shifted Hom between its objects finite dimensional and
residue division rings separable. Its connective dg category is a
completed deformation of the full dg mesh iff D(C,b[i])=0 for
every i<0 and every cone b of a minimal sink at a projective.
Under this test, k-linear equivalences matching projectives, pairs
and empty generator bimodules lift to connective dg equivalences.
For finite windows of proper nonpositive d-truncated dg algebras
with these residues the test holds, and these functors lift to
zigzags of quasi-isomorphisms of the basic projective dg algebras.

Evidence:
- [Truncating the total complex of a mesh](notes/2026-12-16-165629-which-negative-hom-spaces-are-forced-by-an-extriangulated-mesh.md)

Dependencies: relative-program:51, relative-program:83, relative-program:84,
extended-module-categories:2.

### 92. The stable category with marked simples classifies the basic dg algebra

Status: proved/agent. No independent audit or owner check.

Statement: Fix d≥1. For proper nonpositive d-self-injective dg
algebras with finite windows and separable stable residue division
rings, omit semisimple factors at d=1. A k-linear additive stable
equivalence lifts to a zigzag of quasi-isomorphisms of the basic
projective dg algebras iff it matches the ordinary simple labels
and intertwines suspension on isolates. The corresponding data are
exactly the finite stable additive inputs of claim 84 with the
isolated suspension and a configuration of claim 66. In claim 81
omitting the projectives of simple labels R amounts to testing
factorizations from inverse Serre translates of R.

Evidence:
- [Insertion at syzygies and lifting a prescribed functor](notes/2026-12-16-165926-reconstruction-from-the-stable-category-with-its-simple-objects-marked.md)

Dependencies: relative-program:66, relative-program:81, relative-program:84,
relative-program:86, relative-program:90, relative-program:91.

### 93. The closures of zero give initial bivariant negative extensions

Status: proved/agent. No independent audit or owner check.

Statement: Under claim 51 let r be the right adjoint for deflation
closure of zero, l the left adjoint for inflation closure of zero,
and Σ the equivalence from the latter to the former by zero-middle
extriangles. Then λ=Σl is left adjoint to ρ=Σ⁻¹r. The functors
C(λ^n X,Y) in degrees −n extend Yoneda extensions to an initial
bivariant δ-functor with fixed nonnegative part and commuting mixed
squares. Its degree −1 need not be terminal. The matrix of ρ is
K(1)H(1)−1, with weights given by (4) in the proof. These functors
recover actual negative Hom in finite dg windows.

Evidence:
- [Contractions and the formula for discarded degrees](notes/2026-12-16-170755-the-two-closures-of-zero-give-adjoint-shifts-and-negative-extensions.md)

Dependencies: relative-program:51, relative-program:76, relative-program:87,
relative-program:91, extriangulated-triangulated-embedding:21.

### 94. Universal bivariant extensions need not exist

Status: proved/agent. No independent audit or owner check.

Statement: Over every field there are Hom-finite idempotent complete
hereditary topological 0-Auslander categories with three indecomposables
and no universal bivariant δ-functor continuing Yoneda extensions.
This refutes existence in Gorsky–Nakaoka–Palu Question 5.40 and
part (b) of ProblemBivariant in arXiv:2303.07134v2. In the family
with arrow space V, components of the comparison category are
indexed by GL(V), each with a terminal object satisfying (C).
Only the identity component contains ambient graded Hom.

Evidence:
- [Three indecomposables, two lifts and one change of basis](notes/2026-12-16-171811-three-object-obstruction-to-universal-bivariant-extensions.md)

Dependencies: extriangulated-triangulated-embedding:18.

### 95. Hereditary bivariant extensions reduce to a groupoid of first terms

Status: proved/agent. No independent audit or owner check.

Statement: With enough projectives and injectives, quotienting any
first term by the subfunctor generated on injective–projective pairs
reflects into the groupoid of first terms zero on those pairs. For
hereditary input these extend canonically to systems satisfying (C),
giving the reflection of full systems. Universality is equivalent to
this groupoid being equivalent to the trivial groupoid. Use the
published mixed-square convention. Claim 51 gives terminal degree
−1, and in the hereditary case a terminal full system. For hereditary
full extension-closed triangulated realizations a system with (C)
always exists in the same linearity.

Evidence:
- [Reduction, continuation, automorphisms and the ambient quotient](notes/2026-12-16-172235-reduction-at-injective-projective-pairs-and-hereditary-continuation.md)

Dependencies: relative-program:93.

### 96. All ordinary conflations, and the classification with a dg realization

Status: proved/agent. No independent audit or owner check.

Statement: In finite idempotent complete Hom-finite k-linear additive
categories with separable residue division rings, the nonempty
AR pairs passing the two-sided minimal weak kernel and cokernel
test can be chosen independently. Empty pairs are partial matchings
of zero sources and sinks with isomorphic residue rings. Every choice
is dg-realizable, with a prescribed invertible k-linear bimodule
at each empty pair. The paired labels determine the ordinary
conflations even for unenhanced inputs. With the empty bimodules
they classify the k-linearly dg-realizable structures up to a lift
of the identity. Any additive equivalence respecting these data lifts.

Evidence:
- [The dg category of the minimal relations and its Serre subcategories](notes/2026-12-16-173000-ordinary-conflations-and-algebraic-structures-from-the-minimal-relations.md)

Dependencies: relative-program:38, relative-program:40, relative-program:84.

### 97. AR translation is exact with no common scalar action on extensions

Status: proved/agent. No independent audit or owner check.

Statement: Under claim 38, AR translation identifies the stable
and costable relative reductions as extriangulated categories.
The comparison identifies extensions killed by pushforward to T
with those killed by pullback from T after translation, simultaneously
for all T containing both boundaries. For bilinear extensions this
uses the He–Pan symmetry. The extension to merely biadditive E
compares the two Artin dualities on a central subring.

Evidence:
- [An octahedral check for two scalar actions](notes/2026-12-16-173637-exact-ar-translation-with-two-scalar-actions.md)

Dependencies: relative-program:38, relative-program:75.

### 98. Derived defect flags in the finite-cohomology category of the relations

Status: proved/agent. No independent audit or owner check.

Statement: In the setting of claim 96 the entire recursion takes
place inside D_fd(A) for the completed dg category of all minimal
relations with the chosen empty pairs. A hull gives the left
orthogonal of omitted simples inside the thick span of defect
simples, equivalently its intersection with the thick span of the
retained representables. The result is stable under truncations,
with the actual wide defect heart, and realizes the finite-cohomology
category for either next boundary deletion of the algebraic model.
Every further pairing is intrinsic by degree-two Serre duality.

Evidence:
- [Orthogonals, induced resolutions and the two deletion equivalences](notes/2026-12-16-174127-the-entire-recursion-inside-one-triangulated-category.md)

Dependencies: relative-program:42, relative-program:43, relative-program:96,
relative-program:97.

### 99. Restoring the boundary test by square-zero extensions

Status: proved/agent. No independent audit or owner check.

Statement: For the field and residue hypotheses of claim 96 the
complete ordinary mesh M retaining the actual paired relations
is determined over C up to isomorphism. For J = ker(M → C) the
finite categories M/J^m admit compatible algebraic structures with
the original closure systems. From m = max(1,2r), where r counts
the pairs, maps between projectives and injectives distinguish
all hulls. There is an ideal test for the least m. If M is finite
the uniform bound r+1 is sharp. For each hull cover exactly one
projective and one injective of the larger hull are missing.

Evidence:
- [Lifting the relations, the depth test and the boundaries of a cover](notes/2026-12-16-180708-restoring-boundary-maps-by-square-zero-extensions.md)

Dependencies: relative-program:74, relative-program:83, relative-program:90,
relative-program:96.

### 100. One strict inequality per mesh characterizes finite Hom realization

Status: proved/agent. No independent audit or owner check.

Statement: For the finite valued data of claim 40 before imposing
positivity, a Hom-finite realization as in claim 38 exists exactly
when positive weights make the sum at the two ends strictly greater
than the weighted middle at every pair. Equivalently either homogeneous
mesh after boundary deletion is finite dimensional, or the inequalities
hold for all positive parameters in any compatible grading. A top and
socle estimate gives an explicit stable radical cutoff. With separable
residues any given species and higher mesh terms can be retained by
imposing extra relations only from injectives to projectives.

Evidence:
- [Finite inverse problem, cyclic quotients and construction](notes/2026-12-16-181649-one-strict-inequality-per-mesh-characterizes-finite-hom-realization.md)

Dependencies: relative-program:38, relative-program:83, relative-program:96.

### 101. Equidistribution for arbitrary finite translation quivers

Status: proved/agent. No independent audit or owner check.

Statement: For the graded mesh data of claim 40 without the strict
inequalities, take the two closures by factorization from the original
projectives and to the original injectives. The mixed inverse tests
with boundary detection characterize these families. Schur restriction
to a common hull preserves both. The recursive bijection preserves
size, hull and successive boundary sizes with the interval reflection
identity of claim 41. In particular the exact TQ-OP conjecture holds
in all sizes including for infinite ladders.

Evidence:
- [Boundary detection, restriction, bijection and original ladder test](notes/2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md)

Dependencies: relative-program:40, relative-program:41, relative-program:50,
relative-program:83. Comparison with finite realization uses relative-program:100.

### 102. The homotopy class of a match

Status: proved/agent. No independent audit or owner check.

Statement: For finite valued mesh data with specified rotations the
elimination matrices and new pairs in claim 101 lift to the
Bongartz–Gabriel walk groupoid with the same coefficientwise signs
and pair rule. Each matched omission carries a canonical forward
class, inducing the match on all coverings of the data for full
inverse images. The integer displacement is its length in any
positive grading. The reflection product identity holds on every
finite order-convex subset of the universal cover.

Evidence:
- [Walks, elimination and transport on all sheets](notes/2026-12-16-184605-the-homotopy-class-of-a-match.md)

Dependencies: relative-program:40, relative-program:41, relative-program:50,
relative-program:101.

### 103. The covering tree and the kernel of length

Status: proved/agent. No independent audit or owner check.

Statement: On connected input of claim 102 the graph of translation
chains and rotation strings in the universal cover is the universal
covering tree of that graph in one height component. Its deck group
over the latter is the kernel of signed length. The original loop
group is a free product of a free group and periodic factors virtually
free times cyclic, with the graph formula in the evidence. It is
residually finite, and is free under the inequalities of claim 100.
Finite covers distinguish all the classes in claim 102.

Evidence:
- [The graph, its cycles and the finite-cover test](notes/2026-12-16-185144-the-covering-tree-and-the-cycles-forgotten-by-height.md)

Dependencies: relative-program:41, relative-program:100, relative-program:102.

### 104. Weak order and real roots on the covering tree

Status: proved/agent. No independent audit or owner check.

Statement: On the graph of claim 103 the Coxeter weak order is
the inclusion order of deck-invariant biclosed sets of positive
real roots of its covering tree consisting of finitely many orbits.
Length counts orbits. Each real root below has a single orbit of
orthogonal lifts. A tree root projects to a real root exactly
when the projection has positive squared norm, equivalently when
the root is orthogonal to every nonidentity deck translate of
itself. Only these roots can change sign under simultaneous
reflections over the letters.

Evidence:
- [Folding, sign test and invariant biclosed sets](notes/2026-12-16-185441-which-roots-of-the-covering-tree-can-change-sign.md)

Dependencies: relative-program:41, relative-program:103.

### 105. Paths from the boundary and paths from infinity

Status: proved/agent. No independent audit or owner check.

Statement: On arbitrary finite graded mesh data the sign closures use paths
from the original boundary or from arbitrarily far away. The common hull uses
one surviving composite with both extensions. For finite arrow data agreement
with ordinary closure on all sets on either side or for hulls characterizes
finite Hom realization. Equivalently every nonempty period-one mask greedy
both ways meets the projectives. Sign equidistribution uses the ordinary
principal recursion restricted to determinant one after restriction to the
sign hull and deletion of the compulsory boundary. Both bijections preserve
the determinant on omissions and can differ on four labels.

Evidence:
- [The two boundary conditions](notes/2026-12-16-192601-paths-from-the-boundary-and-paths-from-infinity.md)

Dependencies: relative-program:40, relative-program:41, relative-program:49, relative-program:50, relative-program:74, relative-program:100, relative-program:101.

### 106. The matching in a long window

Status: proved/agent. No independent audit or owner check.

Statement: On every graded mesh the sign matching is the limit in the
interior of finite boundary matchings. Hence it gives middle Coxeter sorting
without a finite-parabolic assumption. For n labels and w the sum of pair
degrees raised to at least one, distance (2nw+2)(6n+6)w in height from
both ends suffices for agreement of all starts, ends and individual partners.
The number of pairs across any cut cannot increase under sign restriction.

Evidence:
- [Finite windows and width](notes/2026-12-16-193002-the-matching-in-a-long-window.md)

Dependencies: relative-program:40, relative-program:41, relative-program:101, relative-program:105.

### 107. Polynomial equivalence and closed walks under sorting

Status: proved/agent. No independent audit or owner check.

Statement: Under periodic sorting both polynomial matrices on omissions
reduce by invertible polynomial operations to the matrix on the stationary
omissions plus identity. This holds before specialization over positive walk
classes and gives a canonical cokernel isomorphism. Both ordinary and sign
matching preserve the trace of the logarithm in each conjugacy class of
closed walks, hence all twisted determinants. Ordinary matching can split a
Jordan block and change polynomial growth on three labels.

Evidence:
- [Polynomial operations and cyclic traces](notes/2026-12-16-193357-polynomial-equivalence-and-closed-walks-under-sorting.md)

Dependencies: relative-program:40, relative-program:50, relative-program:101, relative-program:102, relative-program:105, relative-program:106.

### 108. Restriction and translation for deformed graded meshes

Status: proved/agent. No independent audit or owner check.

Statement: For split graded meshes with homogeneous higher terms in the
relations and no realization hypothesis, sign restriction has a deformed
dg mesh model compatible with all further vertex quotients. The two
principal dg meshes after deleting opposite boundaries are isomorphic by
translation with its change of grading. These constructions can preserve
the original walk classes.

Evidence:
- [The deformed corner and the two principal categories](notes/2026-12-16-193812-restriction-and-translation-for-deformed-graded-meshes.md)

Dependencies: relative-program:40, relative-program:50, relative-program:52, relative-program:98, relative-program:102, relative-program:107.

### 109. Common pieces and cyclic homology of the omitted meshes

Status: proved/agent. No independent audit or owner check.

Statement: For either matching on split graded meshes with homogeneous
higher terms, the perfect categories of the principal ordinary meshes on
omissions have semiorthogonal decompositions with the same pieces up to
order. The Hochschild mixed complexes agree in the derived category in
each free homotopy class. For sorting both project to the stationary mesh
by quasi-isomorphisms in positive degrees. In characteristic zero the cyclic
Euler series recovers the classwise logarithmic determinant.

Evidence:
- [Decompositions and the mixed complexes](notes/2026-12-16-194059-common-mesh-pieces-and-cyclic-homology.md)

Dependencies: relative-program:50, relative-program:101, relative-program:105, relative-program:107, relative-program:108, Keller §2.5 as cited.

### 110. Matched families generate the same paths of every length

Status: proved/agent. No independent audit or owner check.

Statement: In the setting of claim 38 take any list of
bimodules surjecting onto D E(y,x) with kernel generated through
injectives on the source and projectives on the target as in (2)
of the note. The balanced composites from a projective to an
injective with all nodes in a matched family span exactly the same
submodule on the two sides, in every length. More generally the
existence of subrepresentations between prescribed boundary bounds
with the specified partial action is equivalent on both families.

Evidence:
- [Interchanging maps and dual extensions](notes/2026-12-16-200853-matched-families-generate-the-same-paths-of-every-length.md)

Dependencies: relative-program:38, relative-program:75.

### 111. Generating a family by relative AR translates

Status: proved/agent. No independent audit or owner check.

Statement: In its hull an inflation-closed family U represents
D E(−,x) on U modulo projectives for every x in U. Iterate this
operation from the projectives, allowing arbitrary additional
projective summands. First occurrences are exactly the successive
projective boundaries of the recursion, and their inflation closure
is U. The dual assertion holds for deflation-closed families.

Evidence:
- [Relative translates and first occurrences](notes/2026-12-16-201439-following-inverse-translation-inside-one-closed-family.md)

Dependencies: relative-program:38, relative-program:51, relative-program:73, relative-program:110.

### 112. Deflation polynomial of a hereditary extended heart

Status: proved/agent. No independent audit or owner check.

Statement: Let A be a hereditary finite-dimensional algebra over a
field and n ≥ 1. In Dᵇ(mod A)^[1−n,0] with the triangle structure,
inverse image under H⁰ identifies quotient-closed additive families
in mod A with deflation-closed additive families, in inclusion order.
Dually H^{1−n} does this for submodule and inflation closure. If
N = |ind A| is finite, both maps increase size by (n−1)N. For a
Dynkin path algebra over any field, both extended enumerators are
q^((n−1)N) Σ_{w∈W} q^ℓ(w), where W is the Weyl group and N counts
positive roots.

Evidence:
- [The forced layers and scalar extension](notes/2026-12-19-090811-deflation-polynomial-of-the-dynkin-extended-heart.md)

Dependencies: none.

### 113. Finite-size equidistribution fails in infinite-type exact categories

Status: refuted. Counterexample proved/agent without independent audit or owner check.

Statement: Claim 38 with finite type dropped and size restricted to finite
integers is false. Over any field the Kronecker preprojective category
with its inherited exact structure has zero deflation-closed and exactly
one inflation-closed additive subcategory of each finite size n ≥ 2.
At sizes zero and one both counts are one.

Evidence:
- [The preprojective category and its two counts](notes/2026-12-27-154317-kronecker-preprojective-finite-size-failure.md)

Dependencies: none.

### 114. Equidistribution with full hull under AR duality

Status: proved/agent. No independent audit or owner check.

Statement: Let C be an essentially small idempotent-complete Hom-finite
extriangulated category over a commutative Artinian ring with bilinear
extensions, enough projectives and injectives and AR–Serre duality.
The deflation-closed and inflation-closed additive subcategories whose
smallest hull closed both ways is C are in bijection at each finite
present size. Existence on either side forces finite equal numbers of
indecomposable projectives and injectives. When both boundaries are
finite, the costable reduction (make injectives projective before
quotienting) admits a hull-preserving bijection at every finite size
without the full-hull restriction. In the original category a
hull-preserving finite-size bijection exists if the hull of each
finite deflation-closed or inflation-closed family is functorially
finite in the ambient category.

Evidence:
- [Shorter recursion via the quotient by T](notes/2026-12-29-080151-the-torsion-class-after-deleting-a-full-hull-input.md)

Dependencies: relative-program:147.

### 115. A hull with unequal contributions despite AR duality

Status: refuted for the hull-preserving extension. Counterexample proved/agent, no independent audit or owner check.

Statement: Under the hypotheses of claim 114, even for an exact category
over a field with three indecomposable projectives and three indecomposable
injectives, a deflation-closed subcategory of size two can have a hull
which no finite inflation-closed subcategory generates. The example
admits an exact duality, so the unrestricted counts agree.

Evidence:
- [Relative Kronecker modules](notes/2026-12-27-161450-unequal-hull-contributions-with-ar-duality.md)

Dependencies: none.

### 116. Closed singletons and simple objects

Status: proved/agent. No independent audit or owner check.

Statement: For essentially small idempotent-complete extriangulated
categories, additively Hom-finite and linear over a commutative Artinian
ring, the two counts agree at sizes zero and one in arbitrary type.
If zero is closed, either closure of add M for indecomposable M is
equivalent to splitting of every conflation with middle Mⁿ for every
n ≥ 1. This is ordinary simplicity in a Jordan–Hölder length exact
category. In exact categories with three indecomposables the first
failure of splitting can occur at any prescribed n ≥ 2. If zero is
not closed, each side admits a singleton exactly when its closure of
zero has size one, and that closure is then the unique singleton.

Evidence:
- [Splitting on finite sums and the parallel-arrow examples](notes/2026-12-27-165731-closed-singletons-and-simple-objects.md)

Dependencies: extriangulated-triangulated-embedding:21.

### 117. A finite algebra detects the hulls represented on only one side

Status: proved/agent. No independent audit or owner check.

Statement: Under the hypotheses of claim 114, let T be finite and
deflation-closed with hull B. Choose p projective deflating onto a
generator of T and l representing the inverse AR translate of that
generator modulo injectives. Then B is contravariantly finite and
B/[T] is additively equivalent to U = {}^⊥(D C(p ⊕ l,−)|T) in mod T,
using Hom-orthogonality. A finite inflation-closed family has hull B
iff B is functorially finite in C, equivalently iff U is functorially
finite, equivalently iff U is generated under quotients and extensions
by one module. The dual statement holds. Every hull occurring on both
sides gives equal counts at all finite sizes. For a finite deflation
input, functorial finiteness of B is also equivalent to compactness
of {}^⊥(D C(p,−)|T) in mod (T/[Q(0)]). With just enough projectives,
compactness of this last test is equivalent to enough projectives
in B and to existence of a finite projective generator there.
Under claim 114 hull-preserving equidistribution holds through
size |ind Q(0)| + 1 when this number is finite.

Evidence:
- [Direct proof of the implication from the residue test to the hull](notes/2026-12-29-081457-both-approximations-to-a-hull-from-one-module-category.md)
- [Presentation by a torsion class and both approximation tests](notes/2026-12-27-172101-a-torsion-class-detects-one-sided-hulls.md)
- [Unrestricted presentations and the reduced obstruction](notes/2026-12-27-175655-removing-the-objects-forced-by-zero-from-the-obstruction.md)
- [Individual projective deflations and the converse test](notes/2026-12-29-025632-projectives-in-a-hull-and-unrestricted-deflation-presentations.md)
- [The intrinsic criterion with no ambient duality](notes/2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md)

Dependencies: relative-program:114, asai-bicompact:1.

### 118. A missing stability weight forces splitting on all powers

Status: proved/agent. No independent audit or owner check.

Statement: Let W be sincere over a finite-dimensional algebra over any
field k. Let θ be rational outside the two-term silting fan and
nonpositive on submodules of W. Suppose a weight nonnegative on
θ-semistables and zero on all weight-zero submodules of W is
proportional to θ. In the category of two-term projective complexes
f with Hom(f,W) injective, there are max(ℵ₀,|k|) distinct
indecomposables such that every triangle in this category with middle
a sum of them splits. They can be taken acyclic against any prescribed
finite list of θ-semistables. The splitting families lift through
the central radical of an Artin algebra.

Evidence:
- [Shorter proof of infinitude using trace and a bimodule retraction](notes/2026-12-29-081457-splitting-on-all-sums-by-generic-matrices-and-a-trace.md)
- [The length quotient, matrix evaluations and residue-field construction](notes/2026-12-27-190020-splitting-all-powers-at-a-missing-stability-weight.md)
- [Descent and central radical, §§1–5](notes/2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md)

Dependencies: brick-semibrick-bicompact:23.

### 119. Lifting a splitting family through the objects forced by zero

Status: proved/agent. No independent audit or owner check.

Statement: Under claim 114 over a local Artinian ring with residue
field k, let T be a finite deflation-closed family. An infinite
family with splitting as in claim 118 on the algebra of claim 117
gives as many inflation labels as complexes in H(T) outside S(0),
every subset of which gives an inflation-closed family together
with S(0). The lift uses minimal approximations to Q(0) and has
finite fibers. The dual holds.

Evidence:
- [Minimal lifts, the diagonal argument and the two-vertex cone](notes/2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md)
- [The Artin case, §6](notes/2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md)

Dependencies: relative-program:114, relative-program:117, relative-program:118, asai-bicompact:1.

### 120. Marked quotients and the submodule cone

Status: proved/agent. No independent audit or owner check.

Statement: Use A,W as in claim 118 and V={}^⊥W. A positive multiple
of a rational projective class θ occurs for a two-term complex
with cokernel in V surjecting onto the same multiple of a module X
iff −θ[N] ≥ dim Hom(X,W/N) for all N⊆W. For a brick X in V whose
powers have only split V-submodules, a complex surjecting onto X
can be taken indecomposable with splitting on all powers as in
claim 118. If V is noncompact, W can be replaced for the numerical
weight problem by a semibrick of its submodules with the same
submodule cone, still with noncompact perpendicular, each member
stable on a facet that still generates that perpendicular by quotients.

Evidence:
- [The matrix criterion, added projectives and minimal submodule list](notes/2026-12-27-195936-marked-quotients-and-a-reduction-of-the-submodule-cone.md)

Dependencies: relative-program:118, asai-bicompact:1.

### 121. Extending a closed family and lifting the weight test

Status: proved/agent. No independent audit or owner check.

Statement: In any Hom-finite idempotent-complete extriangulated
category over a commutative Artinian base a finite deflation-closed
family extends by one indecomposable without changing the hull
whenever the hull is strictly larger. The intervening sizes between
nested finite closed families also occur. Dually for inflation closure.
For sincere W
the existence of a weight as in claim 118 follows from its existence
over a vertex quotient with the largest submodule supported there.
It also follows from existence over a corner eAe with We if the
largest submodule of W killed by e contains every omitted simple
as a composition factor.

Evidence:
- [Approximation, simple quotients and deletion](notes/2026-12-29-063227-filling-sizes-and-returning-through-a-finite-subcategory.md)
- [Growth in a hull, vertex quotients and corners](notes/2026-12-27-203506-extending-a-family-and-extending-a-weight.md)

Dependencies: relative-program:117, brick-semibrick-bicompact:23.

### 122. Lifting a missing weight from a semistable category

Status: proved/agent. No independent audit or owner check.

Statement: Let W be sincere over a finite-dimensional algebra over
any field. Let p be a nonzero rational weight covered by the two-term
silting fan and nonpositive on submodules of W. A solution of
the test in claim 118 on the Serre support of the largest
p-semistable submodule of W inside J(p) lifts to a solution
upstairs. If {}^⊥W is noncompact, every extreme ray of this
weight cone covered and every corresponding reduced perpendicular
compact, every nonzero module in {}^⊥W whose submodule classes
belong to the submodule cone of W has class uniformly in its
interior after normalization. No nonzero weight in the weight
cone is nonnegative on every quotient of the sum of degree-zero
modules of the presilting representatives of the extreme rays.

Evidence:
- [Lifting through a ray and the interior obstruction](notes/2026-12-28-222303-lifting-a-missing-weight-from-a-semistable-category.md)
- [Support lifting, the uniform bound and the two cones](notes/2026-12-29-001952-separating-the-two-cones-and-lifting-from-the-support.md)

Dependencies: relative-program:120, asai-bicompact:1, asai-bicompact:32, brick-semibrick-bicompact:23.

### 123. Retaining a label in the two-choice count

Status: proved/agent. No independent audit or owner check.

Statement: In the local setting of claim 119 put r=|ind Q(0)| and
κ=max(ℵ₀,|k|). Consider a one-sided
deflation input with surviving vertices a,b, only a in the socle
of the test module W after central reduction. Suppose a nonzero
submodule N of W maximizing dim N(b)/dim N(a) has N(b) killed by
the radical of the reduced endomorphism algebra of b. A family of κ compatible
inflation labels as in claim 119 can be used also with the cocone of
a minimal left Q(0)-approximation of b. Dually for inflation inputs.

Evidence:
- [Splitting with an extra shift and counting its lifts](notes/2026-12-28-231726-keeping-a-specified-label-when-two-choices-are-free.md)

Dependencies: relative-program:118, relative-program:119.

### 124. A splitting complex alongside prescribed shifts

Status: proved/agent. No independent audit or owner check.

Statement: For projectives over an Artin algebra over a local Artinian
base, write the indecomposable list as a and B. Suppose W is sincere,
its socle contains the simple at a, and its restriction to B contains
every simple of B in its socle. Among two-term projective complexes
with injective evaluation on W there is an indecomposable minimal f
with a in degree −1 and only B terms in degree zero, such that every
triangle in this category with middle in add(f,B[1]) splits.

Evidence:
- [Lifting along the radical of the prescribed subcategory](notes/2026-12-28-234037-adjoining-a-splitting-complex-to-prescribed-projective-shifts.md)

Dependencies: relative-program:118, relative-program:120.

### 125. Changing the direction of one enlargement

Status: proved/agent. No independent audit or owner check.

Statement: Under claim 114, if finite B is closed both ways and
add(B,a) is deflation-closed for an indecomposable a outside B,
then add(B,L) is inflation-closed for some indecomposable L outside B
in a conflation L → a^s ⊕ b → c with s>0 and b,c in B. The dual
holds.

Evidence:
- [Left approximations and the cardinal comparison](notes/2026-12-28-234037-one-more-object-over-a-finite-subcategory-closed-both-ways.md)

Dependencies: relative-program:114, relative-program:117, relative-program:119, relative-program:121, relative-program:124.

### 126. Deletion in a tilted heart

Status: proved/agent. No independent audit or owner check.

Statement: In the setting of claim 118, for W a finite semibrick
sum, tilting at a functorially finite torsion subclass of {}^⊥W
and deleting any summands of W shifted to heart simples preserves
noncompactness for the induced test of §§1–2 in the evidence.
Solutions satisfying the stronger inequalities (2) lift through
this operation.

Evidence:
- [Tilting, restricting to a corner and carrying the signs back](notes/2026-12-29-003955-three-surviving-vertices-by-tilting-and-deleting-a-simple.md)

Dependencies: relative-program:118, asai-bicompact:1, brick-semibrick-bicompact:23.

### 127. Deleting a left finite part of the test semibrick

Status: proved/agent. No independent audit or owner check.

Statement: For a sincere semibrick sum W with noncompact left
Hom-perpendicular, each nonempty left finite subset admits a
deletion as in claim 126 for which the new test module is sincere.
Its cone is the face imposing weight zero on all selected bricks,
and solutions of the ordinary missing-weight test of claim 118
lift.

Evidence:
- [The smaller tilt and its weight cone](notes/2026-12-29-010334-deleting-a-left-finite-part-of-the-test-semibrick.md)

Dependencies: relative-program:120, relative-program:126, asai-bicompact:1.

### 128. The perpendicular on each face of the weight cone

Status: proved/agent. No independent audit or owner check.

Statement: In claim 118 take a nonzero d-dimensional face D
of the weight cone. The modules with no maps to W/L for every
submodule L tight on D form a left Hom-perpendicular to a
single finite module. These are exactly the quotients of
degree-zero modules of presentations passing the W test on a
fixed rational ray in the relative interior of D. Compactness
excludes solutions of the missing-weight test in that relative
interior. If the face has no solution, the classes of the stable
factors of the tight submodules at a relative-interior point are
independent and they become simple after shifting in a finite tilt.

Evidence:
- [Tight factors, flags of faces and simultaneous deletion](notes/2026-12-29-011905-the-perpendicular-attached-to-a-face-of-the-submodule-inequalities.md)

Dependencies: relative-program:120, relative-program:122, relative-program:126, asai-bicompact:1, brick-semibrick-bicompact:23.

### 129. Equal classes at a common nonzero weight

Status: proved/agent. No independent audit or owner check.

Statement: For a sincere W, noncompactness of {}^⊥W is equivalent
to the existence of nonzero X in {}^⊥W and Y in Filt Sub W with
equal classes. Such a pair can be taken semistable at a common
nonzero weight of K(W) iff the quotient classes of some finite
M in {}^⊥W and the submodule classes of W admit a nonzero weak
separator but no strict separator.

Evidence:
- [Simultaneous semistability, strict separation and the single possible top](notes/2026-12-29-020045-equal-classes-at-one-semistable-weight.md)

Dependencies: relative-program:120, asai-bicompact:1.

### 130. Adjoining a complex over a compact perpendicular

Status: proved/agent. No independent audit or owner check.

Statement: In the setting of claim 124 retain the socle condition
at a, and assume the left perpendicular to the restriction of W
to the remaining m projectives B is compact. In the category
of two-term complexes on B evaluating injectively on W there
are m indecomposable projective types. In the full injectivity
category they form an inflation-closed family and can be enlarged
by one indecomposable with a in degree −1, retaining inflation
closure.

Evidence:
- [Approximations, a new test on projectives and lifting triangles](notes/2026-12-29-030646-one-extra-vertex-over-a-compact-perpendicular.md)

Dependencies: relative-program:124, asai-bicompact:1.

### 131. Reversing one enlargement over a functorially finite hull

Status: proved/agent. No independent audit or owner check.

Statement: Under claim 114 over a local base let T₀ and T=T₀+a
be finite deflation-closed families with a new indecomposable a.
If H(T₀) is functorially finite there is an inflation-closed U
of size |T| in H(T) with H(T₀) contained in H(U), and a conflation
X → a^s ⊕ b → c with s>0, X in U and b,c in T₀. Thus the number
of such T at size n is at most the maximum of the total inflation
count there, ℵ₀ and the residue field cardinality. The dual holds.

Evidence:
- [Size control under lifting and the cardinal bound](notes/2026-12-29-030646-reversing-an-enlargement-over-a-functorially-finite-smaller-hull.md)

Dependencies: relative-program:117, relative-program:119, relative-program:121, relative-program:125, relative-program:130.

### 132. Testing inflations by ordinary submodule inclusion

Status: proved/agent. No independent audit or owner check.

Statement: For a sincere W over an Artin algebra, two-term projective
complexes evaluating injectively on W correspond on isoclasses by
f ↦ H⁻¹(νf) to modules whose minimal injective copresentation is
surjective on Hom from W. Existence of an inflation is exactly
existence of an embedding of these modules. The radical for
{}^⊥W is full on this module category and distinguishes all
nonprojective types. For the test from a finite deflation-closed
family T in an exact category, the module model is hereditary
exact and maps faithfully, exactly and essentially surjectively
to the hull. It records a choice of the subfunctor of maps into
T extending along an inflation. If T is injective in the hull
this gives an exact equivalence.

Evidence:
- [The Nakayama equivalence, radicals and the functor to the hull](notes/2026-12-29-033514-ordinary-submodule-tests-for-the-two-term-category.md)

Dependencies: relative-program:117, relative-program:130, relative-program:131.

### 133. Limiting equality forces a noncompact face or exact equality

Status: proved/agent. No independent audit or owner check.

Statement: At a nonzero weight z of K(W), suppose modules in the
perpendicular to W with nonnegative weight on all quotients have
normalized classes approaching a point in the cone of the z-tight
submodule classes of W. Then either the two sides have equal nonzero
classes in J(z) as in claim 129, or the perpendicular attached to
the face of z is noncompact.

Evidence:
- [The finite internal test and passage through tilted deletion](notes/2026-12-29-035704-what-happens-to-the-limiting-class-after-tilting.md)

Dependencies: relative-program:128, relative-program:129.

### 134. Uniform one-sided perturbation at a rational weight

Status: proved/agent. No independent audit or owner check.

Statement: Over an Artin algebra take the class T_x of modules of
nonnegative weight on all quotients. For rational x and all nearby
real y, T_x ⊆ T_y iff y is nonnegative on every x-semistable.
The same sign condition preserves strict positivity on quotients.
More precisely v[Y] ≥ −C ‖v‖ x[Y] on T_x for every v nonnegative
on the semistables, with one constant depending only on x and
the norm. There is a dual version.

Evidence:
- [A fixed filtration in the tilted heart](notes/2026-12-29-044957-uniform-one-sided-perturbation-at-a-rational-weight.md)
- [The cogenerator and the noetherian property](notes/2026-12-29-090404-the-length-criterion-and-perturbation-from-one-cogenerator.md#perturbation)

Dependencies: relative-program:118 (tilt conventions only).

### 135. A missing weight on every face with noncompact perpendicular

Status: proved/agent. No independent audit or owner check.

Statement: For a sincere finite module W over any finite-dimensional
algebra over any field, each nonzero face with noncompact perpendicular
as in claim 128 contains a rational weight outside the two-term
silting fan satisfying the sign test of claim 118. On a face minimal
under inclusion with this noncompactness there is such a weight
in the relative interior. The full cone applies whenever the left
Hom-perpendicular to W is noncompact.

Evidence:
- [Shortest failed quotients and a dual cone over an algebraically closed field](notes/2027-01-01-031716-a-shortest-quotient-exposes-the-missing-weight.md)
- [The two endpoint weights and the full cone by the local Asai lemma](notes/2026-12-29-094803-two-endpoint-weights-on-a-common-stability-cone.md)
- [A single induction on cone dimension](notes/2026-12-29-080151-a-single-induction-on-the-common-stability-cone.md)
- [The full cone using tilted hearts](notes/2026-12-29-090404-choosing-the-weight-using-finite-length-tilts.md)
- [One filtration for the entire boundary argument](notes/2026-12-29-092400-one-filtration-at-a-face-of-the-weight-cone.md)
- [The common-cone reduction](notes/2026-12-29-013440-reduction-to-the-common-stability-cone-of-a-semibrick.md)
- [Maximal classes and the two bounds on a face](notes/2026-12-29-022409-maximal-weak-quotient-conditions-on-a-common-cone.md)
- [Removing the boundary and taking an extreme point](notes/2026-12-29-045954-a-missing-weight-on-every-face-with-noncompact-perpendicular.md)

Dependencies: relative-program:134, asai-bicompact:1 for the shorter proof.

### 136. Compatible opposite labels in every one-sided hull

Status: proved/agent. No independent audit or owner check.

Statement: Under the additive assumptions of claim 116 with bilinear
extensions over a local Artinian base let κ be the maximum of ℵ₀ and
the residue field cardinality. Take a finite deflation-closed T
on which deflations are detected by injectivity on one finite
contravariant module, as holds with enough projectives. If there is
no finite inflation-closed generator of its hull, there are κ distinct
indecomposables in that hull outside S(0) such that any subset together
with S(0) is inflation-closed. This applies whenever the hull is not
functorially finite. The dual holds.

Evidence:
- [Over algebraically closed fields, |k| labels for any fixed bound on the number used at once](notes/2027-01-01-025906-two-simple-objects-for-the-missing-end.md)
- [Arbitrarily long finite lists by flags over an algebraically closed field](notes/2027-01-01-023103-splitting-all-powers-by-triangular-elimination.md#application-to-the-missing-end)
- [The local test without ambient AR duality](notes/2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md)
- [One simple object and arbitrarily long compatible lists over an algebraically closed field](notes/2026-12-31-121313-how-one-simple-object-supplies-the-closed-families-in-a-one-sided-hull.md)
- [Splitting families in each one-sided hull and the cardinal comparison](notes/2026-12-29-045954-finite-size-equidistribution-up-to-the-cardinal-bound-of-the-residue-field.md)
- [The algebraically closed case by module quotients](notes/2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md#application-to-the-finite-count-problem)
- [Generic presentations over the algebraically closed field](notes/2026-12-29-091509-splitting-all-quotients-of-generic-powers-by-lifting-projections.md)
- [Detecting all subsums by tensoring](notes/2026-12-29-090404-detecting-quotients-with-a-single-tensor-functor.md)

Dependencies: relative-program:118, relative-program:119, relative-program:135, relative-program:150, relative-program:153. The algebraically closed proof uses relative-program:152.

### 137. Projectives of a face and splitting with transitive sources

Status: proved/agent. No independent audit or owner check.

Statement: In the two-term category on a nonzero face F of claim
128 with compact V_F, there are dim F indecomposable projectives
and each object has a projective presentation with projective
first term. A semilinear symmetry group with one-dimensional
fixed space on span F forces all triangles there to split. Suppose
the projective vertices are two nonempty transitive sets B,R, the
radical on B vanishes and all R simples belong to the socle of W.
If m=|R|>l(l+1)² with l the sum of the dimensions of W on B,
there are m further indecomposable types which together with the
B shifts have the splitting property of claim 118.

Evidence:
- [Projectives on a face and the incidence graph](notes/2026-12-29-054753-projectives-on-a-face-and-the-case-of-a-transitive-list-of-sources.md)

Dependencies: relative-program:118, relative-program:128, relative-program:130, relative-program:132, relative-program:135.

### 138. Reducing the target radical with prescribed shifts

Status: proved/agent. No independent audit or owner check.

Statement: For projective vertices B,R as in claim 137 without
symmetry or size conditions, allow nonzero radical on B with
all B simples in the socle of W restricted to B. A splitting list
retaining the B shifts after reduction by the ideal generated
by the B radical gives a new test with one source per further
list member. The Loewy length on B decreases when greater than
one. Splitting lists retaining B for this test lift without loss
of size to the original problem.

Evidence:
- [Adding columns, shortening the test and returning the list](notes/2026-12-29-054753-lifting-a-list-through-the-radical-of-the-target-category.md)

Dependencies: relative-program:130.

### 139. One prescribed presilting object

Status: proved/agent. No independent audit or owner check.

Statement: In the two-term category of claim 118 prescribe an
indecomposable presilting P with W_p sincere in J(p) for p=[P].
A splitting list for J(p),W_p gives a test as in claim 138 with
one target vertex P and one source per list member. Splitting
lists for the new test retaining the P shift give inflation-closed
families in the original two-term category containing P, of the
same size. Any nonempty starting list gives at least one further
indecomposable.

Evidence:
- [The two-term restriction and the return through the prescribed object](notes/2026-12-29-054753-lifting-through-a-presilting-ray-with-one-prescribed-object.md)

Dependencies: relative-program:122, relative-program:124, relative-program:138.

### 140. All finite sizes with prescribed shifts

Status: proved/agent. No independent audit or owner check.

Statement: Partition the projective vertices of an Artin algebra
over a local base into B and R. Suppose the socle of W contains
all R simples and that of W restricted to B all B simples.
In the two-term category of claim 132 every available finite size
at least |B| occurs for an inflation-closed family containing B[1].
Under claim 114, if H₀ is finite and closed both ways and H₀+a is
deflation-closed for one further indecomposable a, every finite
size from |H₀| through the size of H(H₀+a) occurs on the inflation
side within that hull retaining H₀. The dual holds.

Evidence:
- [Filling and the bijection by minimal approximations](notes/2026-12-29-063227-filling-sizes-and-returning-through-a-finite-subcategory.md)
- [A layer of the target radical and a chain of families](notes/2026-12-29-063227-all-finite-sizes-with-prescribed-projective-shifts.md)

Dependencies: relative-program:118, relative-program:121, relative-program:125, relative-program:132, relative-program:135, relative-program:137, relative-program:138.

### 141. All finite sizes with one prescribed presilting object

Status: proved/agent. No independent audit or owner check.

Statement: In claim 139 suppose moreover that all triangles in
the two-term category with middle in add P split, as holds
together with sincerity in J(p) for a covered extreme ray of
K(W). Then every positive finite size up to the number of
indecomposable types of the two-term category occurs for an
inflation-closed family containing P.

Evidence:
- [Universal extensions and the chain through the restriction](notes/2026-12-29-063227-families-of-all-sizes-containing-a-prescribed-presilting-object.md)

Dependencies: relative-program:120, relative-program:122, relative-program:139, relative-program:140.

### 142. A bound from finitely many first terms

Status: proved/agent. No independent audit or owner check.

Statement: In the two-term category on a finite deflation-closed
input as in claim 117, take a subcategory closed both ways.
If only finitely many indecomposable types occur among first terms
of its minimal lifts, its Grothendieck group for triangles is
finitely generated. The first terms of the hull of any family
belong to the hull of its first terms together with S(0).

Evidence:
- [The lattice of possible subfunctors of maps into the input](notes/2026-12-29-063227-bounding-the-grothendieck-group-when-finitely-many-first-terms-occur.md)

Dependencies: relative-program:117, relative-program:119, relative-program:131.

### 143. Enlargement by deleting components of inflations

Status: proved/agent. No independent audit or owner check.

Statement: Assume the category hypotheses in claim 145. Let U be
finite inflation-closed with
B=Q(U) finite, K indecomposable outside B. Suppose for every
inflation into K^s ⊕ U₁ with U₁ in U one can retain some subset
of the K components and all U₁ components, and append a map into
B, to get an inflation with third term in B. Then inflation-closed
families retaining B exist in H(B,K) at every finite size from
|B| to the size of H(B,K). This applies with U=B=H(T₀) finite
when T₀ and T₀+K are deflation-closed. The dual holds.

Evidence:
- [The graph rule in the relative structure and a minimal universal arrow](notes/2027-01-01-031716-retaining-a-covered-ray-by-comparing-image-modules.md#3-from-deletion-to-a-single-relative-generator)
- [Testing relative deflations without a translate](notes/2027-01-01-023103-arbitrary-cardinal-counts-without-ambient-ar-duality.md)
- [Relative deflations and a maximal extension over the old hull](notes/2026-12-29-065827-enlarging-a-finite-hull-by-deleting-components-of-inflations.md)

Dependencies: relative-program:121, relative-program:140.

### 144. Detecting a specified new indecomposable at every size

Status: proved/agent. No independent audit or owner check.

Statement: Assume the category hypotheses in claim 145 over a local
base. Take finite
deflation-closed T₀ and T=T₀+a differing by one type. For each
finite m with |Q(0)|<m≤|H(T)| there is an inflation-closed family
of size m in H(T) containing X in a conflation X → a^s ⊕ b → c
with s>0 and b,c in T₀. For any covered extreme ray of the residue
test in claim 117, take any central lift of its indecomposable
presilting representative. The first term of its minimal presentation
in the original category can be retained at each of these sizes.
The dual holds.

Evidence:
- [Return by image modules and the combined test](notes/2027-01-01-031716-retaining-a-covered-ray-by-comparing-image-modules.md)
- [Marked singleton and the nonlength case over algebraically closed fields](notes/2027-01-01-025906-two-simple-objects-for-the-missing-end.md#5-counting-and-detecting-a-marked-object)
- [Detection without ambient AR duality](notes/2027-01-01-023103-arbitrary-cardinal-counts-without-ambient-ar-duality.md)
- [Restriction, extension lifting and the chain over a local base](notes/2026-12-29-065827-a-chain-after-restriction-at-a-covered-extreme-ray-over-a-local-base.md)
- [Returning to actual inflations and their cones](notes/2026-12-29-065827-keeping-a-covered-extreme-ray-after-returning-to-the-original-category.md)
- [Choice of the extreme ray, §2](notes/2026-12-29-065827-finite-size-equidistribution-under-ar-serre-duality-in-arbitrary-cardinality.md#2-detecting-the-last-object-added)

Dependencies: relative-program:117, relative-program:118, relative-program:119, relative-program:135, relative-program:139, relative-program:142, relative-program:143.

### 145. Finite-size equidistribution in arbitrary cardinality

Status: proved/agent. No independent audit or owner check.

Statement: In every essentially small idempotent-complete
extriangulated category Hom-finite over a commutative Artinian
ring with bilinear extensions, enough projectives and injectives,
the total numbers of deflation-closed and
inflation-closed full replete additive subcategories are equal at
each finite number of present indecomposable isoclasses. Include
the closures of zero. The counts may be infinite, and no finite
generation or cardinality bound is required.

Evidence:
- [Full cardinal comparison with only the boundary hypotheses](notes/2027-01-01-023103-arbitrary-cardinal-counts-without-ambient-ar-duality.md)
- [The comparison of the supports and the two cardinalities](notes/2026-12-29-065827-finite-size-equidistribution-under-ar-serre-duality-in-arbitrary-cardinality.md)

Dependencies: relative-program:241, relative-program:116, relative-program:117, relative-program:121, relative-program:136, relative-program:143, relative-program:144.

### 146. Arbitrarily large counts with one projective-injective generator

Status: proved/agent. No independent audit or owner check.

Statement: For every field k and infinite cardinal λ there is a
connected Frobenius extriangulated category under claim 145 with
one indecomposable projective P, End(P) = k and zero closed
both ways. Both counts equal λ at every positive finite size.
With four projective and four injective types there can be at
least λ distinct hulls generated by deflation-closed triples and
by no finite inflation-closed family. If P is a projective generator
with faithful Hom(P,−), each finite-size count is at most
max(ℵ₀, |k|).

Evidence:
- [The conflations, counts, product with the relative Kronecker category and faithful case](notes/2026-12-29-071949-arbitrarily-large-finite-size-counts-with-one-projective-injective-generator.md)

Dependencies: relative-program:115 for the product.

### 147. The exact quotient by a full-hull input

Status: proved/agent. No independent audit or owner check.

Statement: Under the hypotheses of claim 114, let T be finite,
deflation-closed and of full hull. In the relative quotient E=C/[T]
let J be its injectives, the images of τT. Then D E(X,−)|J
identifies E exactly with a torsion class in mod J containing
all the injectives, with the ordinary short exact sequences.
For I the injectives of C, the hull of T ∖ I in the relative
costable category is the inverse image of the modules vanishing
on τI and is functorially finite. The dual holds.

Evidence:
- [The quotient, the two ranks and the next hull](notes/2026-12-29-080151-the-torsion-class-after-deleting-a-full-hull-input.md)

Dependencies: none.

### 148. Subsets closed on one side give a Boolean interval of hulls

Status: proved/agent. No independent audit or owner check.

Statement: Under the additive hypotheses of claim 116 with enough
projectives and injectives, put Z′=S(0), Z=Q(0) of finite common
size r. Suppose every subset of distinct indecomposables Xᵢ
outside Z′ gives an inflation-closed family with Z′. The cones Yᵢ
of minimal right Z′-approximations of Xᵢ are distinct indecomposables
whose corresponding subsets with Z are deflation-closed and give
the same hulls. At most r indices have Xᵢ in H(0). After their
removal the subsets parametrize the entire interval of hulls from
H(0) to the joint hull, in inclusion order. For each finite subset
the displayed generators are the respective least ones. Dually
for deflations.

Evidence:
- [Approximations and the subhulls of a family](notes/2026-12-29-080151-matching-families-for-which-every-subset-is-closed.md)

Dependencies: relative-program:116.

### 149. A finite count at one size gives matching in every hull

Status: proved/agent. No independent audit or owner check.

Statement: Under the additive hypotheses of claim 116 with bilinear
extensions and enough projectives and injectives, if either count
at a finite n is finite then both are finite and equal. If n exceeds
|ind Q(0)|, every hull generated by a finite closed family on either
side is functorially finite and has AR–Serre duality, and there is a
hull-preserving bijection at all finite sizes. For these conclusions
one can replace enough projectives and injectives by the local tests
of claim 136 on each side. With enough projectives and injectives
the hull conclusions also follow from finiteness of the set of hulls
with generators of size n on both sides, or of the families of size
n closed both ways when Q(0)=0.

Evidence:
- [Selecting the weight by separation over an algebraically closed field](notes/2027-01-01-031716-a-shortest-quotient-exposes-the-missing-weight.md)
- [Two simple objects over an algebraically closed field](notes/2027-01-01-025906-two-simple-objects-for-the-missing-end.md)
- [One finite count without ambient AR–Serre duality](notes/2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md)
- [The missing end via projective maps and a pullback, for general algebras over an algebraically closed field](notes/2026-12-31-195036-the-missing-projective-generator-and-a-category-of-maps-between-projectives.md)
- [The missing end by traces of cokernels and simultaneous changes of basis over an algebraically closed field](notes/2026-12-31-182128-finding-the-missing-end-by-evaluating-maps-between-projectives.md)
- [Direct induction at the given size using the finite count in the quotient](notes/2026-12-29-111506-passing-a-finite-count-to-the-costable-quotient.md)
- [One test of the same composition vector as a sum of submodules of W](notes/2026-12-29-100121-one-tensor-test-by-equality-of-composition-vectors.md)
- [The pencil proof over an algebraically closed field, with all repetitions](notes/2026-12-29-095710-lemma-two-by-a-pencil-of-extensions-and-a-trace.md)
- [The shorter product argument for finite counts over algebraically closed fields](notes/2026-12-29-093740-arbitrary-powers-from-one-quotient-over-the-function-field.md)
- [One finite count and the two structural facts](notes/2026-12-29-080151-one-finite-count-gives-the-hull-preserving-bijection.md)

Dependencies: relative-program:114, relative-program:136, relative-program:148, relative-program:153.

### 150. Inflation sources via module quotients

Status: proved/agent. No independent audit or owner check.

Statement: Under the additive assumptions of claim 116, let T be finite
and deflation-closed, with a test W as in claim 136. For conflations
X→a→b in which a,b belong to T use the image N of C(a,−)→C(X,−)
on T and suppose N vanishes on Q(0). Denote by K(N) the first term
from its minimal presentation over T. The sources of inflations into
K(N) are exactly K(M) ⊕ Z′, for Z′ in S(0) and M a quotient of N
arising by the same image construction. The latter condition is
equivalent to injectivity of the W test on the minimal
presentation over T/[Q(0)].

Evidence:
- [Minimal presentations, lifting quotients and finite fibers](notes/2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md)

Dependencies: relative-program:116.

### 151. Length of an integral-weight tilt

Status: proved/agent. No independent audit or owner check.

Statement: For a finite-dimensional algebra over a field and
an integral weight x, let H be the HRS tilt at the torsion class
of strictly positive weight on all nonzero quotients, and J the
semistable category. Then H is noetherian. It has finite length
if and only if H/J[1] is Hom-finite, equivalently if and only if
all simple endomorphism rings in this quotient are finite-dimensional.
Over an algebraically closed field failure of finite length is
equivalent to a two-dimensional subspace of Ext¹(V,U) with x[V]>0
and middle term in J for every nonzero class. Over any field the
equivalent condition uses arbitrarily large finite-dimensional
subspaces with x[V] fixed and positive, allowing V and U to vary.

Evidence:
- [Shortest representatives of a quotient simple with infinite endomorphism ring](notes/2027-01-01-031716-translation-finite-separation-and-pencils-before-rank-one.md)
- [The criterion by semistable extensions](notes/2026-12-29-095710-infinite-length-and-pencils-of-semistable-extensions.md)
- [Chains and the torsion part of the injective cogenerator](notes/2026-12-29-090404-the-length-criterion-and-perturbation-from-one-cogenerator.md)

Dependencies: none.

### 152. A single open set giving splitting on every power

Status: proved/agent. No independent audit or owner check.

Statement: Let A be basic finite-dimensional over an algebraically
closed field k and W a sincere right module with left Hom-perpendicular
not functorially finite. Write X for the finite left modules N with
Tor₁ᴬ(Y,N)=0 for every submodule Y of W. For some disjoint projective
terms P₁,P₀ and each sufficiently large m coprime to the positive
characteristic (all large m in characteristic zero), a nonempty open
set in Hom(P₁ᵐ,P₀ᵐ) has cokernels in X such that every surjection
from any power to a member of X splits. One can choose |k| points
without shared indecomposable summands satisfying this simultaneously
on all mixed sums.

Evidence:
- [Open mixed splitting for each fixed number of distinct inputs](notes/2027-01-01-025906-two-simple-objects-for-the-missing-end.md)
- [The determinant and projection lifting](notes/2026-12-29-091509-splitting-all-quotients-of-generic-powers-by-lifting-projections.md)

Dependencies: relative-program:135, relative-program:151, asai-bicompact:1.

### 153. Projectives and AR–Serre duality in a hull from its defects

Status: proved/agent. No independent audit or owner check.

Statement: Under the additive hypotheses of claim 116 with bilinear
extensions take T finite and deflation-closed. The cokernels of T(−,f)
for deflations f between objects of T form a torsion class. Functorial
finiteness of this class is equivalent to each of the following in
the hull of T — enough projectives, existence of a finite generator
under deflations, existence of a finite inflation-closed generator of
the hull. In that case the hull is functorially finite in the ambient
category, is a dualizing variety with enough projectives and injectives
and has AR–Serre duality. Closed generators of the hull on the two
sides correspond at every finite size. The dual holds.

Evidence:
- [Arrows, Hom sequences, approximations and almost split maps](notes/2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md)
- [The matching using only the defects vanishing on the deleted vertices](notes/2026-12-29-113619-recursion-by-restriction-of-the-defect-category.md)

Dependencies: relative-program:114 or relative-program:154 for matching the two families.

### 154. The kernel of relative AR translation on a finite subcategory

Status: proved/agent. No independent audit or owner check.

Statement: Under the additive hypotheses of claim 116 with bilinear
extensions let T be finite and deflation-closed with hull B and
write P,I for the projectives and injectives of B. The functor
D𝔼_B(X,−)|T is representable on T/[I] by σX for each X in B.
If B has enough projectives there is an exact sequence of split
Grothendieck groups 0→K(P)→K(T)→K(T/[I])→0 via the left T-approximation
index and σ. The projectives of the hereditary category of T-deflations
modulo homotopy, divided by the presentations of P from these
approximations, are equivalent to T/[I]. Successive deletions in
the bijection remove exactly the new summands in the iterates of σ
on I, using representatives without injective summands.

Evidence:
- [Both defects, a change of basis and the categorical quotient](notes/2026-12-29-113619-relative-ar-translation-on-a-finite-subcategory-and-its-kernel.md)
- [The restriction of defects and the successive injectives](notes/2026-12-29-113619-recursion-by-restriction-of-the-defect-category.md)
- [The index sequence from the hereditary structure on the hull](notes/2026-12-29-125106-two-torsion-classes-on-a-finite-deflation-closed-subcategory.md)

Dependencies: none for the exact sequence and quotient. The recursion uses the structural part of relative-program:153.

### 155. Splitting from a functorial flag and an irreducible polynomial

Status: proved/agent. No independent audit or owner check.

Statement: Let D be a full additive summand-closed subcategory of
finite modules over a finite-dimensional algebra over an algebraically
closed field. Suppose the underlying vector space on D has a finite
functorial flag with all layers naturally E, and z is a natural
endomorphism of E. In a rational family over an irreducible variety
with rational flag, identifications and z, suppose the characteristic
polynomial of z is irreducible separable over the function field.
On a nonempty open, indecomposable summands have a common E-dimension
and every surjection to a member of D from any sum of members at
points with pairwise disjoint spectra, allowing repetitions, splits.

Evidence:
- [A directed graph on spectral subspaces](notes/2026-12-29-120620-irreducibility-over-a-function-field-forces-splitting-on-all-powers.md)

Dependencies: none.

### 156. A hereditary thick subcategory with no nonzero rigid object

Status: proved/agent. No independent audit or owner check.

Statement: With A,W,X,k as in claim 152, for some finite right
module Y the subcategory of N∈X with Y ⊗ N=0 is nonzero, thick
in the ambient module category, hereditary and closed under
quotients in X. All nonzero objects have self-extensions and
proportional composition vectors. There are |k| distinct
indecomposables at one dimension on whose mixed sums every quotient
in X splits. The radical of their additive closure is nilpotent.

Evidence:
- [A pencil, ordinary flags and the exact structure](notes/2026-12-29-120620-a-thick-hereditary-subcategory-with-no-rigid-objects.md)

Dependencies: relative-program:135, relative-program:151, relative-program:155, asai-bicompact:1.

### 157. A torsion radical detecting inflations and retaining extensions

Status: proved/agent. No independent audit or owner check.

Statement: Under the hypotheses of claim 153 over an algebraically
closed field, assume a finite contravariant module on T detects
deflations by injectivity. If the hull B of T lacks enough projectives,
it contains an inflation-closed U with a hereditary extriangulated
structure using B-conflations and a full dense exact functor to the
opposite of a thick subcategory as in claim 156. It matches types
outside S(0) with indecomposable module types, detects ambient
inflations by surjectivity and induces isomorphisms on first
extensions for this structure. Its kernel modulo maps through S(0)
is nilpotent. Every object of U outside S(0) has a nonsplit
self-extension with middle term in U. In the exact case U is
biclosed and the functor is an equivalence identifying conflations
with terms in U with reversed short exact sequences.

Evidence:
- [The torsion radical of restricted Hom and the extension injection](notes/2026-12-29-120620-recovering-a-subcategory-of-the-hull-by-a-torsion-radical.md)
- [The finite cogenerator, hereditary structure and nilpotent kernel](notes/2026-12-29-123446-lifting-the-hereditary-exact-structure-and-bounding-the-kernel-on-maps.md)

Dependencies: relative-program:150, relative-program:153, relative-program:156.

### 158. A criterion by the stable factors of multiples of one class

Status: proved/agent. No independent audit or owner check.

Statement: For a finite module S over a finite-dimensional algebra
over an algebraically closed field, let B_G be its stable factors
in the relative interior of each face G of its semistability cone.
Functorial finiteness of the torsion classes generated by B_G for
all G is equivalent to the dual torsion-free condition and to
uniqueness of the multiset of stable factors at every weight in
the cone and every positive multiple of [S]. Failure gives a single
primitive integral weight at which for each r≥1 some such multiple
has a projective r-space of semistable extensions with only finitely
many points per multiset. For sincere S the equivalent conditions
also characterize simultaneous inversion. For every collection
of modules of one fixed positive multiple of [S], if every finite
part together with S sends some nonisomorphism between projectives
to an isomorphism by Hom into those modules, then the entire
collection together with S does so for a single nonisomorphism.

Evidence:
- [The criterion and a basepoint-free system of determinants](notes/2026-12-29-121443-the-stable-factors-of-all-multiples-of-one-composition-vector.md)
- [Simultaneous inversion, parallel maps and realization of the obstruction](notes/2026-12-31-180027-when-one-map-between-projectives-suffices-for-infinitely-many-modules.md)

Dependencies: relative-program:135, relative-program:151, asai-bicompact:1.

### 159. The torsion pair in the defects and one-sided AR translation

Status: proved/agent. No independent audit or owner check.

Statement: Under the assumptions on T and B of claim 153, write V
for the contravariant defects and L for the objects of V having
zero Hom to 𝔼_B(−,t)|T for all t∈T. Then L is a torsion class,
functorially finite exactly when V is. The L-radical of the defect
of Y→a→b with a,b in T depends only on Y. It gives an equivalence
Δ:B/[T]→L. The other part V∩L^⊥ is wide, equivalent to
mod(T/[inj B]) by restriction along σ from claim 154. The interval
[L,V] is isomorphic to the torsion lattice of V∩L^⊥. In B/[inj B]
the functor D𝔼_B(X,−) is represented
by τX and Δ(τX) is the L-radical of D B(X,−)|T.

Evidence:
- [Defect duality, trace and representability](notes/2026-12-29-122346-the-two-parts-of-a-defect-and-one-sided-ar-translation.md)
- [Restriction along σ and the two projective criteria](notes/2026-12-29-125106-two-torsion-classes-on-a-finite-deflation-closed-subcategory.md)
- [The interval isomorphism](notes/2026-12-29-125106-two-embeddings-and-every-subsequent-deletion.md)

Dependencies: none.

### 160. Enlargements of a hereditary extriangulated structure

Status: proved/agent. No independent audit or owner check.

Statement: Let H⊆B be extriangulated structures with bilinear
extensions on the same essentially small idempotent-complete
Hom-finite category over an Artinian commutative ring. If H is
hereditary with enough injectives of finite type T then B also has
enough injectives of finite type I and D𝔼_B(X,−) is represented on
B/[I] by τ_B X. If H has enough projectives, both structures have
enough projectives of finite type Q,P respectively and both have
AR–Serre duality. Then K(Q)≅K(T) by the copresentation index on
split Grothendieck groups, τ_B identifies Q/[P] with T/[I] and
induces τ_H on the further quotients. In particular |ind P|=|ind I|.

Evidence:
- [Schanuel's lemma, the trace and the AR pairing](notes/2026-12-29-125106-enlarging-a-hereditary-extriangulated-structure.md)

Dependencies: none.

### 161. The sequence of wide intervals from two embeddings

Status: proved/agent. No independent audit or owner check.

Statement: In claim 159 put F₀=mod T and Fⱼ=mod Tⱼ for the surviving
subcategory after j relative costable deletions, viewed inside F₀.
Let Ψ:F₁→V∩L^⊥ identify restriction along the quotient with
restriction along σ. Then Fⱼ is the domain of Ψʲ. The image of the
j-th power of the torsion lattice endomorphism U↦L ∗ Ψ(U∩F₁) is
a wide interval with wide subcategory Ψʲ(Fⱼ). It stabilizes at
the first empty deletion, with wide subcategory Fⱼ then Serre.
The first interval contains a functorially finite torsion class
exactly when V is functorially finite, in which case the interval
isomorphism preserves and reflects functorial finiteness.

Evidence:
- [Restriction, iteration and the surviving category](notes/2026-12-29-125106-two-embeddings-and-every-subsequent-deletion.md)

Dependencies: relative-program:159, relative-program:160.

### 162. Structures with one fixed finite deflation-closed cogenerator

Status: proved/agent. No independent audit or owner check.

Statement: Under the additive hypotheses of claim 160 fix an
extriangulated structure B and a finite T. The substructures making
T deflation-closed and cogenerating by inflations form a Boolean
interval when nonempty. Its bottom is the hereditary structure with
injectives T. A non-B-injective t∈ind T may be dropped independently
from the injectives exactly when a radical left almost split map from
t in T has third term in T in B. For exact B this means the covariant
simple at t has projective dimension two. This applies to all exact
structures by using the greatest one. In the wide interval of defects
the retained structures correspond to Serre subcategories.

Evidence:
- [Testing on the simples and passing to all presentations](notes/2026-12-29-130512-a-boolean-interval-of-structures-with-one-finite-deflation-closed-cogenerator.md)

Dependencies: relative-program:159, exact-structures:3 for the greatest exact structure.

### 163. The partial Serre functor and the graph of deletions

Status: proved/agent. No independent audit or owner check.

Statement: For the equivalence Ψ of claim 161 in A=mod T one has
D Ext¹_A(ΨN,X)≅Ext¹_A(X,N) for all N in F₁ and all X in A.
In the exact case Ψ⁻¹ is the shifted derived Nakayama equivalence
on the two thick subcategories with cohomology in W=V∩L^⊥ and F₁.
The deletion numbers are directed distances from the injectives of
the hull, with x→y when the simple at x occurs in Ψ of the simple
at y. This graph is determined by T, the injectives and the partial
suspension on T∩S(0). The unreachable vertices form disjoint cycles.

Evidence:
- [Dual resolutions, minimality and distances](notes/2026-12-29-130512-a-partial-serre-functor-and-a-graph-on-the-finite-input.md)

Dependencies: relative-program:161.

### 164. General presentations on a ray determined by semistability

Status: proved/agent. No independent audit or owner check.

Statement: Let θ≠0 be primitive integral on right modules over a
basic finite-dimensional algebra over an algebraically closed field.
Suppose the θ-semistable classes span the hyperplane θ=0. Write
θ as tensor evaluation against P−Q with disjoint left projectives.
The general map P→Q is indecomposable. If the minimum degree-one
Hom dimension e on independent such maps is zero, the general map
Pᵐ→Qᵐ is the sum of m general maps for every m≥1. If e>0 it is
indecomposable for every m≥1. In this case the degree-one Hom
dimension between any two maps at sizes m,n is at least mn.

Evidence:
- [Coprime sizes, direct sums and the semistable hyperplane](notes/2026-12-29-131620-presentations-determined-up-to-a-ray-by-semistability.md)

Dependencies: none. The numerical inequality also follows from brick-semibrick-bicompact:85.

### 165. Two kinds of hereditary obstruction

Status: proved/agent. No independent audit or owner check.

Statement: In the category D constructed for claim 156 write r for
dimension of one layer of the functorial flag. Either there are |k|
objects of rank one with zero first extensions between distinct
members, or dim Ext¹(M,N)≥r(M)r(N) for all M,N in D. In the second
case one has |k| indecomposables of each sufficiently large rank.
In both cases one can choose all indicated objects simultaneously
with the splitting and nilpotence properties of claim 156, including
mixed sums across ranks. Their disjoint spectra yield an intersection-
preserving embedding of the power set into thick subcategories of D
closed under quotients in X. Both alternatives occur for exact hulls.

Evidence:
- [Extensions in the thick subcategory and mixed ranks](notes/2026-12-29-131620-two-kinds-of-hereditary-obstruction-to-finite-counts.md)
- [Relative exact structures on parallel arrows](notes/2026-12-29-131620-the-two-obstructions-for-parallel-arrows.md)

Dependencies: relative-program:156, relative-program:157, relative-program:164.

### 166. A direct bijection by iterating defects

Status: proved/agent. No independent audit or owner check.

Statement: In claim 153 take T finite deflation-closed with hull B
and functorially finite defect class V in mod T. Put
F(M)(t)=D Hom(M,𝔼_B(−,t)|T). The greatest and least torsion classes
Λ=V∩F⁻¹(Λ) are functorially finite and obtained by at most |ind T|
iterations from mod T and zero. For any functorially finite solution
take the first terms of X→a→b with a,b∈T, contravariant defect in Λ
and M(b)→M(a) onto for every M∈Λ. This gives the size- and
hull-preserving bijection with the dual inputs, with inverse the
dual construction, and agrees with the stable-category recursion.

Evidence:
- [Construction, basis and inverse](notes/2026-12-29-133909-a-direct-bijection-by-iterating-the-defect-of-a-conflation.md)
- [Finite stabilization](notes/2026-12-29-133909-when-iteration-of-the-defect-stabilizes.md)
- [Shorter stopping proof even without functorial finiteness](notes/2026-12-29-140057-stopping-defect-iteration-by-exchanging-injectives-and-projectives.md)
- [Comparison with the recursive proof](notes/2026-12-29-133909-comparing-first-terms-of-projective-presentations-with-the-stable-category-bijection.md)

Dependencies: relative-program:153 for the hull criterion, relative-program:159 for the two defects. The comparison uses relative-program:154, relative-program:160.

### 167. A symmetric criterion and a tilting equivalence over the hull

Status: proved/agent. No independent audit or owner check.

Statement: A finite deflation-closed T and inflation-closed U
in the setting of claim 166 are matched iff for each u∈U,t∈T
there are conflations u→aᵤ→bᵤ and cₜ→dₜ→t with aᵤ,bᵤ∈T and
cₜ,dₜ∈U such that the maps u→t extending along u→aᵤ are exactly
those lifting along dₜ→t, and the common images K satisfy
K(−,aᵤ)→K(−,bᵤ) and K(dₜ,−)→K(cₜ,−) surjective. In an exact
category K is a classical tilting bimodule on both sides.
Equivalently, for a common hull B, there is a triangle equivalence
Kᵇ(T)→Kᵇ(U) over Dᵇ(B) taking T to complexes in degrees −1,0.

Evidence:
- [Recognition, the two bases and the derived characterization](notes/2026-12-29-133909-recognizing-matched-subcategories-by-a-bimodule-inside-hom.md)

Dependencies: relative-program:166.

### 168. The least bimodule and a hereditary category above the hull

Status: proved/agent. No independent audit or owner check.

Statement: For a matched pair in claim 167 the greatest fixed
points of claim 166 on opposite sides give the same K, least
among all choices in claim 167. Over each X in the hull B
take pairs of submodules of B(−,X)|U and B(X,−)|T maximal with
all composites in K. With maps preserving the submodules this
category has a faithful dense forgetful functor with fully faithful
left and right adjoints. If B is exact it is hereditary exact
with projectives U and injectives T and forgetful exact.
It identifies in mod U with the modules of projective dimension
at most one left Ext¹-orthogonal to K(−,t) for every t∈T.
In the general extriangulated case the description by projective
presentations on the finite categories is asserted on object types.

Evidence:
- [Maximal pairs of submodules and realization by modules](notes/2026-12-29-135003-a-hereditary-exact-category-over-the-common-hull.md)
- [The example with two lifts of the middle simple](notes/2026-12-29-135003-splitting-one-role-into-two-in-type-a3.md)

Dependencies: relative-program:166, relative-program:167.

### 169. The minimum of all inflation closures and the choices of maps

Status: proved/agent. No independent audit or owner check.

Statement: In claim 166 drop functorial finiteness of V and allow
arbitrary finite additive summand-closed U in B. Pairs (U,J) with J as in the
conflation criterion of claim 167 correspond to functorially
finite torsion classes Θ⊆V with FΘ⊆Θ. Inclusion reverses on
inflation closures of U. In exact B the existence of J is
equivalent to existence of the triangle equivalence in claim
167 even for these U. For functorially finite V the partner
of T is the minimum of these inflation closures. U is itself
inflation-closed iff Θ=V∩F⁻¹(Θ). The possible J for that pair
are parametrized by F-invariant functorially finite torsion
classes on the stationary Serre category of claim 161.

Evidence:
- [Classification, minimum and fixed points](notes/2026-12-29-140057-the-least-inflation-closure-among-tilting-equivalences-over-the-hull.md)
- [Stabilization and the stationary autoequivalence](notes/2026-12-29-140057-stopping-defect-iteration-by-exchanging-injectives-and-projectives.md)

Dependencies: relative-program:161, relative-program:163, relative-program:166, relative-program:167.

### 170. Matching and the common hereditary category in a dg realization

Status: proved/agent. No independent audit or owner check.

Statement: Assume the ambient category or hull in claim 169 is
realized as a full extension-closed subcategory of a dg-enhanced
triangulated category. Write 𝒯,𝒰 for the connective truncations of
the dg subcategories on T,U. Existence of J is equivalent to a
triangle equivalence per 𝒯→per 𝒰 over the realization taking T into
U∗U[1]. For functorially finite V the partner is the image of the
greatest two-term silting subcategory in T[−1]∗T with image in
the hull and full realization there. Identifying the perfect
categories using the least J, (T[−1]∗T)∩(U∗U[1]) realizes the
category of claim 168 as a hereditary extriangulated category.
Its conflations are hull conflations with surjectivity on
the allowed incoming maps to the last term and outgoing maps
from the first term.

Evidence:
- [Connective truncation, the two silting subcategories and compatible maps](notes/2026-12-29-141237-matching-by-a-perfect-equivalence-and-the-intersection-of-two-categories-of-presentations.md)

Dependencies: relative-program:168, relative-program:169. The finite-type application to ordinary conflations uses relative-program:96.

### 171. The drop in size and the first coefficient above zero

Status: proved/agent. No independent audit or owner check.

Statement: Without assuming functorial finiteness in claim 166,
the greatest fixed point still gives a finite inflation-closed
family including the hull projectives. Its size is at most that
of T. Equality holds iff the hull has enough projectives, and
otherwise the drop d is at least two. All d≥2 occur in exact
categories with finite projective and injective generators.
The drop counts simples in the wide module category where
evaluation on each selected f is bijective. The restriction of
the fixed class is sincere there with no nonzero Ext-projective.
At size r+1 for finite r=|ind Q(0)|=|ind S(0)| one has a
hull-preserving bijection with no ambient projective, injective,
AR or finite-count hypothesis.

Evidence:
- [Partial bases, reduction and sincerity](notes/2026-12-29-142306-the-partial-basis-of-a-torsion-class-and-the-rank-after-reduction.md)
- [Size theorem, application at r+1 and sharp examples](notes/2026-12-29-142306-the-defect-rule-never-loses-just-one-type.md)

Dependencies: relative-program:153, relative-program:161, relative-program:166.

### 172. Tilting on the two faithful quotients in an extriangulated hull

Status: proved/agent. No independent audit or owner check.

Statement: For any finite T,U and common maps K satisfying the
two systems and surjectivities of claim 167, K is classical
tilting of projective dimension at most one on both additive
quotients T₀,U₀ by its annihilators. The discarded types
correspond by partial suspension. For the least K of a matched
pair the maximal compatible pairs map densely to the hereditary
exact category of N∈mod U₀ with pd N≤1 and Ext¹(N,K(−,t))=0
for all t. The functor takes the nondegenerate part of the
composition pairing. The description over T₀ is dual.

Evidence:
- [Resolutions on the faithful quotients and the two descriptions](notes/2026-12-29-145622-classical-tilting-on-the-quotients-acting-faithfully-on-the-common-maps.md)

Dependencies: relative-program:167, relative-program:168.

### 173. Balanced first extensions for the category of compatible pairs

Status: proved/agent. No independent audit or owner check.

Statement: For claim 172 with the least K, take hull conflations
of compatible pairs with surjections on incoming maps to the
last term and outgoing maps from the first. The first extension
bifunctor computed by either resolution admits both six-term
sequences and maps onto first extensions in the exact category.
If this comparison and that to the hull are jointly injective,
in particular if either action on K is faithful, the pairs give
a hereditary extriangulated category with projectives U and
injectives T. No enhancement is required.

Evidence:
- [Two calculations, composition diagrams and realizations](notes/2026-12-29-145622-first-extensions-from-both-resolutions-of-a-compatible-pair.md)

Dependencies: relative-program:168, relative-program:172.

### 174. The universal functor to an exact category

Status: proved/agent. No independent audit or owner check.

Statement: In any essentially small hereditary extriangulated
category with enough projectives, restricted Yoneda on the
projectives modulo maps killed by an inflation has hereditary
extension-closed full image. It is universal for additive functors
to exact categories taking conflations to conflations and is onto
on first extensions. With enough injectives in the Hom-finite
idempotent-complete setting the objects killed are the extensions
of deflation targets of zero by inflation sources of zero.
The functor in claim 172 is universal for the pairs of claim 173
even without its joint injectivity hypothesis.

Evidence:
- [Universal property, kernel and application to compatible pairs](notes/2026-12-29-145622-the-universal-exact-category-of-a-hereditary-extriangulated-category.md)

Dependencies: none for the universal construction. The application uses relative-program:172, relative-program:173.

### 175. Lifting conflations, the kernel exact structure and AR duality

Status: proved/agent. No independent audit or owner check.

Statement: In claim 173, admissible pairs split in the hull form
an exact category with first extensions the kernel of the comparison
to the hull. Among hull extensions passing pushforward along i_X
and pullback along p_Z, liftability is splitting of (2) in the note.
The cokernel there of the comparison is dual to stable Hom from
the largest quotient of M_X vanishing on injectives to F M_Z in
Λ₁=Λ∩mod(T/[inj B]), modulo its projectives. The bifunctor of
claim 173 has AR duality taking Z⁻ to (τ_B Z)⁺ and inducing AR
duality for the exact category of pairs split in B.

Evidence:
- [Lifts as sections, the stable Hom obstruction and the two adjoints](notes/2026-12-29-150708-lifting-one-conflation-and-why-the-next-defect-category-occurs.md)

Dependencies: relative-program:166, relative-program:168, relative-program:173.

### 176. Two-sided ideals as common parameters in the ambient category

Status: proved/agent. No independent audit or owner check.

Statement: In the setting of claim 153 take two-sided ideals I of C
generated both by their inflations and by their deflations. Require
each inflation source in I to have a left I-approximation X→A in a
conflation X→A→B with I(−,A)→I(−,B) onto, and dually for deflation
targets. The two families have the same size and hull. At common
finite size n the inclusion-minimal such ideals parametrize via
deflation targets the deflation-closed families of size n whose
hull has enough projectives, and dually via inflation sources.
The least ideal for given targets is generated by one deflation
and also by one inflation. The extension test (1) in the iteration
note gives it from zero in at most n steps on ideals. The right
extension property on an additive generator detects stabilization
after a positive step. Under claim 149 above the minimum the
parametrization covers all finite sizes.

Evidence:
- [Iteration on ideals and the right extension test for stopping](notes/2026-12-29-203035-recovering-the-next-deflations-from-the-current-ideal.md)
- [One generator on each side, leastness and correction of the iteration](notes/2026-12-29-201952-one-deflation-and-one-inflation-generating-the-same-least-ideal.md)
- [The ideal conditions, equal sizes, opposite argument and infinite type example](notes/2026-12-29-195200-closed-subcategories-from-one-ideal-of-the-ambient-category.md)

Dependencies: relative-program:153, relative-program:166 for the stopping and approximation lemmas. The finite-count application uses relative-program:149.

### 177. Multiplication of ideals along a common family

Status: proved/agent. No independent audit or owner check.

Statement: In the setting of claim 176 let J and K satisfy the
three ideal conditions in two extriangulated substructures of C,
with respective inflation sources and deflation targets (U,V)
and (V,T). If U is inflation-closed and T deflation-closed in C,
the ordinary product KJ satisfies the conditions in C with families
(U,T). Both approximation systems can be chosen by composition.
The families may be infinite.

Evidence:
- [The composition diagram and the hereditary factor](notes/2026-12-29-204326-multiplication-of-ideals-with-two-approximation-properties.md)

Dependencies: relative-program:176 for the minimal approximation description.

### 178. The AR recursion transports the entire poset of ideals

Status: proved/agent. Exactness of AR translation proved/literature. No independent audit or owner check.

Statement: In claim 176 take T finite deflation-closed with hull B
having enough projectives P. In the relative costable category B⁺
delete the injectives from T to obtain T′. The ideals satisfying
the three conditions with targets T′ in B⁺ and those with targets
T in C are order isomorphic. For an ideal I′ downstairs form
`[T](τπ⁻)⁻¹I′` in B and generate in C, where [T] denotes factorization
through T, π⁻ projects modulo P and τ is AR translation of B.
In particular the recursion transports least and greatest ideals.

Evidence:
- [Existence by multiplication, inverse by postcomposition and an example](notes/2026-12-29-204326-deleting-a-boundary-from-a-two-sided-ideal.md)

Dependencies: relative-program:153, relative-program:154, relative-program:159, relative-program:160, relative-program:177.

### 179. The least ideal from one projective deflation and tensor powers

Status: proved/agent. No independent audit or owner check.

Statement: For the least ideal I in claim 176 with T=add t and
n=|ind T|>0 choose a projective deflation P→t in the hull B.
Put A=End(t), L=D𝔼_B(t,t) and H_X=C(X,t). The left A-submodule
I(X,t) is the radical of H_X for the smallest torsion class
containing H_P and stable under L⊗_A−. This class is generated by
the modules L^{⊗r}⊗_A H_P for 0≤r<n. Taking their traces repeatedly
in the remaining quotient computes I(X,t) for every X in C.

Evidence:
- [The finite formula and a case requiring two traces](notes/2026-12-29-204655-computing-the-ideal-by-tensor-powers-and-traces.md)

Dependencies: relative-program:166, relative-program:176.

### 180. Symmetric construction from a graded object

Status: proved/agent. No independent audit or owner check.

Statement: Given a hull with enough projectives P and injectives N
of finite type, the least admissible ideal with that hull is [N][P].
In claim 176 every least ideal at size n arises from an object of C
graded in |j|<n. In each of n rounds take the
biclosed hull of the current terms, discard degree zero and move
positive and negative degrees one step inward by costable projection
and AR translation after stable projection, respectively. Require
the hulls to have AR–Serre duality and enough projectives and
injectives of finite type, with finitely many deflation targets
of zero in the last category. From zero going back, generate by
the inflations whose two images lie in the preceding ideal, or
equivalently by the deflations passing the same test. Equal hull
sequences characterize equal outputs. Opposite reverses the grading.

Evidence:
- [Two projections, the graded input and a type A₃ example](notes/2026-12-29-210055-constructing-the-ideal-from-a-graded-object.md)

Dependencies: relative-program:176, relative-program:178.

### 181. The two projections and the maps between the lifted boundaries

Status: proved/agent. No independent audit or owner check.

Statement: In claim 180 with d rounds let E,F collect the projectives
and injectives lifted through R=τπ⁻ and L=π⁺ respectively. The
canonical ideal I is generated by maps E→F whose R-image, equivalently
L-image, belongs to the next canonical ideal. Its families are the
inflation closure of E and the deflation closure of F. Using only
intersections of the two inverse images at every step gives G with
the same families and G^(d+1)⊆I⊆G. For any next ideal K the
intersection is the joint annihilator of its AR orthogonal. The
quotient by the intersection is the category of pairs in V/K
identified over their common quotient of the next reduction, as
in §5 of the evidence.

Evidence:
- [The two readings, a strict example, finite generators and gluing](notes/2026-12-29-211919-what-the-two-projections-remember-about-an-ideal.md)

Dependencies: relative-program:114, relative-program:180.

### 182. Two distinguished representatives of an ordinary object class

Status: proved/agent. No independent audit or owner check.

Statement: In claim 176 give an object M with one of Sub M,Q M
finite and a hull with enough projectives and injectives the two
bounds A=Sub M, D=Q M. Record the largest biclosed B with
B=H(A∩B)=H(D∩B), for H the biclosed hull. Until both boundaries
vanish, repeat with R(A∩B), L(D∩B) as in claim 181. Identify
objects with equal lists. Each class has a largest basic generator
and a largest basic cogenerator of its hull under summand inclusion.
Their additive closures recover respectively the inflation and
deflation families of claim 176 bijectively. For any two closed
bounds with one finite and a two-sided first largest hull this rule
selects the lexicographically greatest class fitting the bounds,
using inclusion at the first differing hull. This partial order
extends both inclusion orders.

Evidence:
- [The two bounds, termination, the two representatives and an example](notes/2026-12-29-213030-a-symmetric-construction-from-one-ungraded-object.md)

Dependencies: relative-program:114, relative-program:153, relative-program:160. The ideal comparison uses relative-program:180.

### 183. A forward construction by traces of dual extensions

Status: proved/agent. No independent audit or owner check.

Statement: Under the hypotheses on M of claim 182 the two largest
representatives are obtained on two shrinking full subcategories
X,Y of the original hull, with retained conflations as in §4 of
the evidence. Start with ordinary Hom as the bimodule Z and the
bounds Q M, Sub M. At each step the two updates D𝔽 ⊗_X Z and
Z ⊗_Y D𝔾 using the retained extension bifunctors in traversal
order are naturally isomorphic and pointwise of finite length.
Intersecting the bounds by the two trace tests (6) and restricting
to their new hulls terminates with the desired families themselves.

Evidence:
- [The two tensor products, trace tests and a calculation in type A₃](notes/2026-12-30-150058-from-hom-to-dual-extensions-inside-the-original-category.md)

Dependencies: relative-program:182. The relative exactness input is as in relative-program:178.

### 184. First terms of retained deflations and individual membership

Status: proved/agent. No independent audit or owner check.

Statement: In claim 176 for T finite deflation-closed with hull B
having enough projectives, start with all conflations x→t₀→t₁
with t₀,t₁ in T. Write Xⱼ for the possible first terms at step j,
starting at zero. Mark the t in T at which every remaining
conflation beginning there splits, obtaining Nⱼ₊₁. Keep deflations
lifting maps from Nⱼ₊₁. The Xⱼ descend from B to T in at most
|ind T| steps. Equality of lists through j is the interval test
Q Nⱼ₊₁ ⊆ T′ ⊆ Xⱼ. Inclusion at the first difference gives the
order of claim 182. The inflation partner is detected by following
minimal right almost split deflations inside these successive
full subcategories, as in §2 of the evidence.

Evidence:
- [The object test, intervals, relative translates and example](notes/2026-12-30-150518-a-descending-list-from-deflations-in-one-family.md)

Dependencies: relative-program:154, relative-program:182, relative-program:183.

### 185. Two approximation operations and products of finite chains

Status: proved/agent. No independent audit or owner check.

Statement: In claim 176 let s(A) consist of x in Sub A lifting
through all deflations a→b in A whose first arrow is a left
A-approximation. Let q be dual. Nonempty collections of finite
additive families stable under both operations, with mutual
reachability and stationary pure iterates, parametrize the two
sides of claim 176 via the unique q-fixed and s-fixed members.
Every member has the same size n and sⁿ,qⁿ reach the respective
fixed points. The collection is a product of chains with coordinates
0 through mᵢ. Here the block lengths mᵢ count consecutive deletions
ending at each proper next hull, stopping at the first full family.
The operation s increases the first nonmaximal coordinate by one
and q decreases the first positive one, doing nothing when absent.

Evidence:
- [The two rules, four identities, string description and examples](notes/2026-12-30-151554-two-approximation-operations-and-their-finite-orbits.md)

Dependencies: relative-program:114, relative-program:153, relative-program:154. Relative exactness as in relative-program:178.

### 186. The ideal and the tensor product along any increasing path

Status: proved/agent. No independent audit or owner check.

Statement: On any complete increasing path from T to U in the
product of chains of claim 185, the product of the factorization
ideals in that order is the greatest admissible ideal with these
families. Replacing either extreme by its final marked family in
claim 184 gives the least. Composition identifies the ordinary
tensor product of the Hom bimodules along the reverse path with
the greatest ideal on Uᵒᵖ × T. Any segment has path-independent
product ideal. In the exact case the tensor assertion holds on
every segment and gives classical tilting bimodules with derived
products concentrated in degree zero.

Evidence:
- [The commuting square, formal paths, extremal choices and a type A₅ obstruction](notes/2026-12-30-152228-multiplying-along-the-paths-between-two-closed-families.md)

Dependencies: relative-program:167, relative-program:169, relative-program:178, relative-program:184, relative-program:185.

### 187. A one-sided test gives both systems on every segment

Status: proved/agent. No independent audit or owner check.

Statement: In the extriangulated setting of claim 167 take any
chain A₀,…,A_d of families of the same finite size, the last
inflation-closed. For each consecutive A,B assume A⊆Q B and
that extensions between members of A killed by pullback from B
vanish. Write Kᵢⱼ=[Aᵢ]⋯[Aⱼ] for i≤j. On Aⱼᵒᵖ × Aᵢ this product
satisfies both systems of claim 167, is the ordinary tensor of
the successive Hom bimodules by composition and consists of the
f with f Kⱼd⊆Kᵢd. For a single bimodule inside Hom with equally
many types, the right system alone forces the left without any
closure hypotheses.

Evidence:
- [Two-term presentations, division through the last vertex and the two systems](notes/2026-12-30-153530-one-direction-of-approximation-suffices-on-a-whole-chain.md)

Dependencies: relative-program:166, relative-program:177. The tensor argument uses the weak cokernel calculation of relative-program:186.

### 188. Connected components of a graph on all basic objects

Status: proved/agent. No independent audit or owner check.

Statement: In the extriangulated setting of claim 176 draw an
arrow between finite additive families A→B if A⊆Q B, B⊆Sub A,
extensions inside A killed by pullback from B vanish and extensions
inside B killed by pushforward to A vanish. Each undirected
component contains at most one closed vertex of each kind. Any
such vertex has maximum size and equals the intersection of the
corresponding closures over all maximum-size vertices. Components
with both kinds give precisely the matched pairs of claim 176.
This holds with unrestricted vertex sizes or at any one fixed
size. In a hereditary module category the unrestricted component
of the injectives consists of all faithful rigid basic modules.

Evidence:
- [The matrix bound, transport in either direction and the hereditary example](notes/2026-12-30-154430-a-graph-of-ordinary-objects-detects-the-matching.md)

Dependencies: relative-program:153, relative-program:185, relative-program:186, relative-program:187.

### 189. All vertices in the fixed-size component of a closed family

Status: proved/agent. No independent audit or owner check.

Statement: For T deflation-closed of finite size n the component
of T at that size in claim 188 is the graph on functorially finite
torsion classes Θ⊆V of claim 166 with FΘ⊆Θ and FⁿΘ=0, with arrows
Θ→Ω exactly for FΩ⊆Θ⊆Ω. The vertex is given by the first terms
of claim 169. This includes every vertex of size n in the
unrestricted component. In these coordinates q of claim 185 is F.
When the hull has enough projectives, s is its right adjoint
V∩F⁻¹(−). The two rules give shortest paths from T and to U at
every vertex, and all directed paths with given ends give the
same product ideal as in claim 186. Dropping FⁿΘ=0 gives disjoint
copies indexed by the stationary choices of §5 of the evidence.

Evidence:
- [Classification of the graph, approximation rules and path products](notes/2026-12-30-155434-all-vertices-of-the-same-size-between-the-closed-families.md)

Dependencies: relative-program:166, relative-program:169, relative-program:187, relative-program:188. Comparison of ideals uses relative-program:186.

### 190. The order on a component and multiplication of its choices of maps

Status: proved/agent. No independent audit or owner check.

Statement: In a size-n component Γ of claim 188 with both closed
ends T,U put A≤B when a bimodule inside Hom on Bᵒᵖ×A satisfies
the two systems of claim 167. This is inclusion of the coordinates
in claim 189. Here q is left adjoint to s and A→B iff A≤B≤s(A).
For each A≤B the choices of bimodule are order-isomorphic to
the inclusion poset 𝒥 of choices between T and U. A single
associative product on 𝒥 gives ordinary composition on every
chain. With at most one factor other than a greatest choice,
composition identifies the balanced tensor with the product,
also for derived tensor in an exact category. The inclusion order
on all the classes in claim 189 without FⁿΘ=0 is Γ×𝒥ᵒᵖ.

Evidence:
- [Intrinsic order, correspondence of choices, products and tensors](notes/2026-12-30-160108-the-order-between-the-closed-families-and-its-spaces-of-maps.md)

Dependencies: relative-program:167, relative-program:169, relative-program:187, relative-program:189.

### 191. Hereditary categories as the arrows of a graph

Status: proved/agent. No independent audit or owner check.

Statement: In the setting of claim 188 a full summand-closed
hereditary extriangulated subcategory with inherited realization
and enough injectives A and projectives B of finite type is
uniquely determined, including its extension subfunctor, by
A and B. Its existence is exactly the two systems of claim 167
with the whole Hom. Use these categories as arrows A→B. Components
whose vertices satisfy the approximation condition of claim 185
and having a source and a sink give the matching. The ends
can be detected by exchanges of one indecomposable. Each arrow
in such a component identifies its interval in claim 190 with
the full-size rigid families in that hereditary category, ordered
by extension vanishing. Subintervals inherit the structure on
the indicated perpendiculars. In module categories a quotient
of inverse AR translates and projectives gives s, dually for q.

Evidence:
- [Boundaries, rigidity, exchanges, intervals and the module formula](notes/2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)

Dependencies: relative-program:185, relative-program:187, relative-program:188, relative-program:189, relative-program:190.

### 192. The common defect gives an exact duality and an adjunction

Status: proved/agent. No independent audit or owner check.

Statement: For any two finite families and J as in the two
systems of claim 167, the extensions annihilated by J on one
side equal those annihilated on the other. This bimodule W
recovers J and gives an exact duality G=D Hom(W,−) between
the two torsion classes annihilated by tensor with J. The
two defect operations are adjoint under G. Sending Θ to the
G-image of its right Hom perpendicular inside that class
reverses the entire torsion intervals and preserves both
functorial finiteness and stability under the defect operation.
No closure hypothesis on either family is required.

Evidence:
- [Two projective generators, the adjunction and torsion classes](notes/2026-12-30-162033-the-common-defect-on-two-finite-families.md)

Dependencies: relative-program:166, relative-program:167.

### 193. Arbitrary intervals carry the same defect description

Status: proved/agent. No independent audit or owner check.

Statement: For any A≤B in claim 190 use the greatest maps
and let N_AB be their tensor annihilator in mod A. Then F_A
on N_AB is nilpotent of exponent at most n and the interval
[A,B] identifies by X↦N_AX with the functorially finite F_A-stable
torsion classes in N_AB. Arrows are given by the same rule
as in claim 189. Tensor gives the change of coordinates,
commuting with F and preserving the corresponding intervals
even for all torsion classes. On the enlarged lattice of stable
classes the shortest directed distance from V to Z≥V is the
least r with F_AʳZ⊆V.

Evidence:
- [Two dualities give change of coordinates on the entire interval](notes/2026-12-30-162320-torsion-classes-and-the-defect-operation-on-any-interval.md)

Dependencies: relative-program:189, relative-program:190, relative-program:192.

### 194. Single exchanges, covers and finite intervals

Status: proved/agent. No independent audit or owner check.

Statement: Covers in claim 190 are precisely arrows changing one
summand. Every strict comparison A<B admits such a move at
either end staying inside [A,B]. Outgoing covers at A in the
interval correspond to simples in N_AB killed by F_A, with the
simple specifying the summand to remove. A finite interval is
the entire lattice of stable torsion classes of claim 193. It
is finite iff there is no infinite sequence of outgoing covers
from A in the interval. The component between injectives and
projectives for the Kronecker algebra has order type ω+ωᵒᵖ,
so its undirected cover graph is disconnected.

Evidence:
- [Simple labels, finiteness and the two Kronecker chains](notes/2026-12-30-162412-moving-inside-an-interval-by-changing-one-summand.md)

Dependencies: relative-program:191, relative-program:193.

### 195. Omitted indecomposables and Auslander–Reiten translation

Status: proved/agent. No independent audit or owner check.

Statement: In finite type the nonloop arrows of claim 191 on
families omitting one indecomposable x move the omission to
τ⁻¹x whenever defined and distinct. Matched components there are
precisely the chains from projectives to injectives. If A omits
a set of noninjectives disjoint from its inverse translates,
the outgoing neighbours of A are indexed by upper sets for
the order generated by nonzero maps in C/[A] on the omissions.
The chosen omissions move by τ⁻¹. This is the inclusion order
under rigidity comparison in the largest outgoing hereditary
category. The algebra of a generator of C/[A] is hereditary.

Evidence:
- [The relative AR pairing, chains and several simultaneous omissions](notes/2026-12-30-163321-omitting-one-indecomposable-gives-the-auslander-reiten-chains.md)

Dependencies: relative-program:159, relative-program:160, relative-program:191, relative-program:192.

### 196. A hereditary path by making injectives projective

Status: proved/agent. No independent audit or owner check.

Statement: For finite deflation-closed T with enough projectives
in its hull, retaining conflations lifting maps from any finite
subfamily of T gives a new hull of T with enough projectives.
Use the current injectives at each step until T is the entire
current hull. Returning through these substructures gives a path
of at most |ind T| hereditary arrows to the partner, read backwards
as repeated q in C. This proves the existence and the rule
of claim 185 using the AR pairing on each hull without relative
ideal quotients or exactness of AR translation.

Evidence:
- [Projective deflations, the last arrow and the fixed operation](notes/2026-12-30-163936-reaching-the-other-end-by-making-injectives-projective.md)

Dependencies: relative-program:153, relative-program:160, relative-program:188 for uniqueness only. The existence argument is given in the evidence.

### 197. An infinite exchange sequence at a size with finite counts

Status: proved/agent. No independent audit or owner check.

Statement: For the alternating square with two sources and two
sinks over any field, both counts at sizes zero through four
are 1,4,10,20,36. Yet an infinite strictly increasing sequence
of single exchanges starts at the injectives in the size-four
component, where the maximal step s reaches the projectives in
one arrow. Over any infinite field k both counts equal |k| at
all finite sizes at least five.

Evidence:
- [Counting by support, the scalar family and graded Kronecker projections](notes/2026-12-30-164202-finite-counts-and-an-infinite-sequence-of-exchanges-at-the-same-size.md)

Dependencies: relative-program:121, relative-program:191, relative-program:194.

### 198. Backward arrows and the ordered product of object ideals

Status: proved/agent. No independent audit or owner check.

Statement: Over an algebraically closed field in a component
omitting one type as in claim 195, let J be the ordered product
of the object ideals and G their intersection. Between the
inflation-closed and deflation-closed ends, Hom/J has as basis
the paths of backward irreducible arrows on the interior of
the chain of omissions. G/J has precisely the positive-length
paths. For an ordinary module category the path description
of Hom/J includes the entire chain on unrestricted arguments.
G/J on the two ends can be nonzero already for a four-vertex
representation-finite algebra.

Evidence:
- [Last-arrow factorization and a radical-square-zero example](notes/2026-12-30-170238-which-maps-survive-an-ordered-product-of-object-ideals.md)

Dependencies: relative-program:190, relative-program:195.

### 199. A neutral sum of images on a star and an ambiguity of direct sums

Status: proved/agent. No independent audit or owner check.

Statement: On a star directed into one sink, full-support
families marking every arrow with at most two types beyond
the injectives or projectives correspond on both sides to
collections of at most two nonempty leaf subsets, nested or
disjoint for two. Exactness of the corresponding sums of images
gives the matching hereditary arrow. At size six for four
leaves both counts are 179 over every field. Two distinct
matches there have identical direct sums of their two basic
generators, even with multiplicities.

Evidence:
- [Subspace tests, classification and the size-six count](notes/2026-12-30-170811-a-sum-of-images-distinguishes-two-matches-with-the-same-direct-sum.md)

Dependencies: relative-program:185, relative-program:191, relative-program:195.

### 200. The common object ideal of a component and its two readings

Status: proved/agent. No independent audit or owner check.

Statement: In the components of claim 191 the intersection G of
all vertex object ideals has the two closed ends as its deflation
targets and inflation sources. It identifies the component.
Inside the common hull with projectives P and injectives N,
G[P]+[N]G is the least ideal with those readings and is generated
by a single morphism. This works in C itself with the ambient
boundaries if it has enough of both. Every ideal between the
least one and G gives the same pair. The approximation test of
claim 191 propagates from either kind of closed vertex by the
matrices of claim 188 alone.

Evidence:
- [Intersections, the least ideal with the prescribed readings and matrix transport](notes/2026-12-30-171229-intersect-the-object-ideals-in-a-component.md)

Dependencies: relative-program:188, relative-program:191, relative-program:196.

### 201. Exchange with a fixed complement is a rigid relative syzygy

Status: proved/agent. No independent audit or owner check.

Statement: In the graph of claim 191 a nonidentity arrow from
R ∪ {x} to R ∪ {y}, with x,y indecomposable outside R, amounts
to a conflation y → r → x with r in R, both R-approximations
and (C/[R])(y,x)=0. The vanishing is equivalent to rigidity
of either end for the conflations exact under both Hom tests
against R. The quotient endomorphism rings are isomorphic.
These arrows form a partial bijection at fixed R. For an arrow
changing m types the number of distinct nonsplit minimal rows
at indecomposable arguments lies between m and 2m and equals
one exactly for m=1. This is equivalent to no subdivision
A → X → B through a third vertex with all maps B → A factoring
through X. For m=1 the exchange maps are almost split in the
additive union precisely if `End(x)/[R](x,x)` is a division ring,
equivalently H(A,B) has only one nonsplit indecomposable
conflation up to isomorphism, or just the types in A ∪ B.

Evidence:
- [Uniqueness among all nonsplit indecomposable sequences](notes/2026-12-30-213511-one-minimal-row-versus-one-nonsplit-indecomposable-sequence.md)
- [Four criteria for adjacency and the almost split test](notes/2026-12-30-212220-four-ways-to-recognize-an-adjacent-arrow.md)
- [Approximations, rigidity and three small module examples](notes/2026-12-30-210808-one-exchange-as-a-relative-syzygy.md)

Dependencies: relative-program:191.

### 202. Lattice covering a component with finite neighbourhoods

Status: proved/agent. No independent audit or owner check.

Statement: In any component of claim 191 with finite incoming and
outgoing neighbourhoods, distinguishing paths up to subdivision
in hereditary intervals gives a locally finite lattice with unique
lifting of arrows both ways, canonical on fixing a base lift.
Each arrow interval is the full-size rigid lattice of its
hereditary category. Covers are exactly single exchanges.
Outgoing and incoming neighbours including identities form
intervals [a,s(a)] and [q(a),a] with q left adjoint to s.
A source or sink makes projection an isomorphism. In a finite
component acyclicity, existence of a source and existence of a
sink are equivalent. In that case reachability is a finite
lattice. Otherwise the covering lattice of a finite component
is infinite and there are no closed vertices.

Evidence:
- [Gluing the hereditary intervals, comparing paths and detecting the ends](notes/2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md)
- [Finite neighbourhoods and the one-sided hereditary argument](notes/2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md)

Dependencies: relative-program:189, relative-program:191, relative-program:196, relative-program:200, relative-program:201.

### 203. Simultaneous mutation and polygon relations

Status: proved/agent. No independent audit or owner check.

Statement: At any A in claim 191 the join in the local outgoing
order of any subset of outgoing single exchanges replaces
the chosen summands by the first terms of minimal right
approximations by the remaining R. Its interval is the poset
of functorially finite torsion classes in mod(A/[R]). These
joins are exactly the arrows with one distinct minimal nonsplit
row per type removed. For finite outgoing neighbourhoods the
interval is the whole torsion lattice. Every representation-finite
Artin algebra occurs as the quotient algebra up to Morita
equivalence in a finite-type exact example. Under claim 202 two
outgoing covers give a polygon up to their join, and the polygon
moves relate all cover paths with given lifted ends.

Evidence:
- [Simultaneous approximations, counting common rows and polygon relations](notes/2026-12-30-211613-simultaneous-mutation-and-the-polygons-between-exchange-sequences.md)
- [Local orders without finiteness of the ambient category](notes/2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md)

Dependencies: relative-program:169, relative-program:191, relative-program:201, relative-program:202.

### 204. Obstructions for components missing both closed vertices

Status: proved/agent. No independent audit or owner check.

Statement: For a representation-directed finite-type exact category
all components in claim 191 are acyclic. Even in linear A₃ a
two-vertex component can lack both closures, and in linear A₄
such a component lattice can fail join-semidistributivity.
For the five-cycle truncated at length three, identifying
mutually reachable vertices in a cyclic component can give a
poset without binary joins. These examples work over any field.

Evidence:
- [The two-vertex component and a cycle](notes/2026-12-30-210808-one-exchange-as-a-relative-syzygy.md)
- [Missing joins after identification and failure of semidistributivity](notes/2026-12-30-211940-two-limits-on-the-order-in-components-without-closed-vertices.md)

Dependencies: relative-program:193, relative-program:194, relative-program:201, relative-program:202.

### 205. Recognizing closed ends from one family

Status: proved/agent. No independent audit or owner check.

Statement: In claim 191 an inflation-closed vertex exists in the
component of a size-n vertex A iff the following iteration
succeeds. Start at X=A. At each of n steps require H⁺(X)
to have enough projectives of size n and replace X by them.
Require the final vertex to be inflation-closed.
It is the unique sink and every vertex reaches it. Dually for
a deflation-closed source. Either end implies both in finite
components and in mod Λ for any Artin algebra Λ. In mod Λ
the test reduces to finite AR and approximation operations,
including a submodule-closure test by one inverse image per
indecomposable in the final family.

Evidence:
- [The one-sided tests and finite recognition in mod Λ](notes/2026-12-30-212846-recognizing-a-component-with-closed-ends-without-enumerating-it.md)
- [From either end to the other in a finite component](notes/2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md)

Dependencies: relative-program:189, relative-program:191, relative-program:200, relative-program:202.

### 206. A perfect matching for the shortest possible mutation paths

Status: proved/agent. No independent audit or owner check.

Statement: For an arrow A → B of claim 191 put H=H(A,B) and
m=|A ∖ B|. Join x in A ∖ B and y in B ∖ A if E_H(x,y)≠0.
There is a perfect matching, unique iff a directed path of m
single exchanges goes from A to B. For a matching xᵢ ↔ yᵢ use
the preorder generated by j ≼ i for E_H(xⱼ,yᵢ)≠0. The full-size
rigid families in H using only A ∪ B form a distributive lattice
of lower sets, with joins and meets in the full local order.
When the matching is unique its linear extensions are exactly
the m-step paths.

Evidence:
- [Matching by extension groups and three different counts in A₄](notes/2026-12-30-213346-a-perfect-matching-detects-when-temporary-summands-are-needed.md)

Dependencies: relative-program:191, relative-program:201, relative-program:202, relative-program:203.

### 207. Rigid completion and the silting orders of the graph

Status: proved/agent. No independent audit or owner check.

Statement: For H⁺(A) of claim 191 every finite rigid family
has a least completion to size |A| in the local order, given
by universal extensions over the injectives. If H⁺(A) has
enough projectives there is a greatest completion too and
all completions form the interval. The local order and each
arrow interval are the silting orders of their hereditary
categories. An arrow is a simultaneous mutation of claim 203
iff its category is 0-Auslander, equivalently its target is
right silting mutation of its source at the common summands
in that category.

Evidence:
- [Universal extensions, elimination by radical powers and the local results of Adachi–Tsukamoto, Gorsky–Nakaoka–Palu and Pan–Zhu](notes/2026-12-30-214458-rigid-completion-and-the-local-silting-orders.md)

Dependencies: relative-program:160, relative-program:191 for H⁺ and heredity, relative-program:201. The identification of all silting families uses the Adachi–Tsukamoto basis theorem.

### 208. Comparing the exchange partner with AR translation

Status: proved/agent. No independent audit or owner check.

Statement: For A → B of claim 191 put R=A ∩ B, Γ=A/[R],
H=H(A,B) and M_Z=E_H(−,Z)|A with image the torsion class N.
In N the Ext-projectives are M_B and the Ext-injectives
are M_{τ_H A}. For L_X=(H/[R])(X,−)|A one has
E_H(X,Z) ≅ M_Z ⊗_Γ L_X and M_{τ_H X} ≅ t_N D L_X.
In a simultaneous mutation the exchange partners give the
indecomposable projectives of Γ and τ_H gives the corresponding
injectives. In one exchange the objects agree iff Γ is
self-injective. When τ_C x exists the row y → r → x is almost
split in C iff y ≅ τ_C x and Γ is a division ring.

Evidence:
- [The two exact boundaries of the torsion class and the Nakayama functor](notes/2026-12-30-214657-the-exchange-partner-and-the-auslander-reiten-translate.md)

Dependencies: relative-program:159, relative-program:191, relative-program:201, relative-program:203.

### 209. The two common closures of a finite component

Status: proved/agent. No independent audit or owner check.

Statement: In a finite size-n component of claim 191 the
reachability poset modulo mutual reachability is bounded.
The deflation targets and inflation sources of the intersection
of all vertex object ideals are precisely the intersections
of the respective closures, attained at the least and greatest
classes. Each has at least n types. Either has size n iff the
component has both closed vertices. In a two-vertex component
of the four-leaf star one intersection has five types and the
other infinitely many. The lower bound can fail for infinite
components of exact categories.

Evidence:
- [The common ideal, a star and the Kronecker preprojectives](notes/2026-12-30-215158-the-two-closures-in-components-without-closed-vertices.md)

Dependencies: relative-program:113, relative-program:202, relative-program:205.

### 210. The reachability order in a presilting component

Status: proved/agent. No independent audit or owner check.

Statement: A component of claim 191 containing a closed end
or a family with no positive self-extensions is acyclic. For every arrow its
reachability interval is exactly the local silting poset of
its hereditary category. Covers are precisely single exchanges.

Evidence:
- [Passing the vanishing along paths without finiteness assumptions](notes/2026-12-30-220246-the-order-in-a-presilting-component-without-any-finiteness-of-neighbourhoods.md)

Dependencies: relative-program:187, relative-program:189, relative-program:191, relative-program:201, relative-program:207, positive extension sequences of Gorsky–Nakaoka–Palu.

### 211. Acyclic infinite components without joins or common upper bounds

Status: proved/agent. No independent audit or owner check.

Statement: Over every field for Γ the path algebra of the
transitively oriented triangle, the size-three component of
the injectives in claim 191 has both closed ends but can
lack binary joins. Adding a source 0 with an arrow d to the
old source and equating the two paths from 0 to the old sink
gives a component on triples with a source, no sink and a pair
without any common upper bound. Both components are acyclic
and all comparisons are arrows.

Evidence:
- [The two pairs, their entire components and a uniform obstruction](notes/2026-12-30-220422-two-vertices-without-a-join-and-two-without-any-common-upper-bound.md)

Dependencies: relative-program:169, relative-program:191, relative-program:203, relative-program:210.

### 212. The poset of hereditary subcategories by restriction

Status: proved/agent. No independent audit or owner check.

Statement: Order the size-n hereditary subcategories of claim
191 by full inclusion with equality of the restricted extension
structures. The principal lower set at H is the poset of
nonempty closed intervals of its silting order under inclusion.
The minimal elements and those covering them give the once
subdivided graph of single exchanges. Each edge is directed
by the two boundaries of its hereditary category.

Evidence:
- [The order by restriction, directed unions and small sizes](notes/2026-12-30-221326-recovering-the-exchanges-from-a-poset-of-hereditary-subcategories.md)

Dependencies: relative-program:191, relative-program:201, relative-program:207.

### 213. A silting poset covering a component with arbitrary neighbourhoods

Status: proved/agent. No independent audit or owner check.

Statement: In the setting of claim 191 for exact C, any
component with vertex T has a connected graph covering by
tilting subcategories in Kᵇ(T) ordered by reachability. Every
arrow interval upstairs is the entire silting interval and
projects isomorphically to its local order downstairs. The
covers upstairs are exactly the lifted single exchanges. For
extriangulated C with a dg realization as in claim 170 the
same holds with silting subcategories in per 𝒯.

Evidence:
- [The graph over one family and the equivalence on each interval](notes/2026-12-30-221531-lifting-the-entire-component-to-silting-subcategories-over-one-vertex.md)

Dependencies: relative-program:170, relative-program:191, relative-program:201, relative-program:207.

### 214. Summands which disappear and return on a directed path

Status: proved/agent. No independent audit or owner check.

Statement: In claim 191 on a directed k-arrow path from A to
B let F be the family present throughout. Use either the
ambient structure or the one making F projective-injective.
Every type r in (A ∩ B) ∖ F has Eⁱ(r,B) ≠ 0 and Eʲ(A,r) ≠ 0
for some 1 ≤ i,j ≤ k. Every family on the path lies in
Sub(F ∪ (A ∖ B)) ∩ Q(F ∪ (B ∖ A)). A bypass of a single
exchange with neither endpoint in its interior must lose such
an r. The bound k on the first positive self-extension degree
is attained at both ends over finite-dimensional algebras.

Evidence:
- [A return test and correction of the former degree bound](notes/2026-12-30-222201-how-a-summand-can-disappear-and-return-and-a-correction-to-the-degree-bound.md)

Dependencies: relative-program:191, relative-program:201, positive extension sequences of Gorsky–Nakaoka–Palu.

### 215. A join with the least completion of a rigid family

Status: proved/agent. No independent audit or owner check.

Statement: In claim 191 suppose A → M and T rigid in H⁺(A)
with all T → A maps factoring through M. Then T is rigid in
H⁺(M) and c_T(M)=M ∨ c_T(A) in O(A) for the least completions
of claim 207. In an acyclic component, any k-arrow detour
of claim 214 across an exchange removing x and adding y
forces Eᵈ(y,B) and Eᵉ(A,x) nonzero for some 1 ≤ d,e ≤ k.
If k=2 neither map of the exchange row can factor through
the intermediate family.

Evidence:
- [The completion square and the two failures of factorization](notes/2026-12-30-223204-carrying-a-rigid-family-along-a-path-and-two-obstructions-to-a-detour.md)

Dependencies: relative-program:191, relative-program:201, relative-program:207, relative-program:214.

### 216. Isomorphic subgraphs at a relative syzygy

Status: proved/agent. No independent audit or owner check.

Statement: In claim 191 fix F, make it projective-injective
by the two Hom tests and write E′ for the resulting extensions.
For a retained row y → f → x with f in F, x,y indecomposable
outside F and E′(x,x)=0, the subgraph on V containing F,x
with E′(x,V)=0 is isomorphic by least completion at y to that
on U containing F,y with E′(U,y)=0. Their outgoing and
incoming neighbourhoods respectively coincide and partition
into the disjoint local intervals between paired vertices.

Evidence:
- [Transport of arrows, the partition and the gap in a detour](notes/2026-12-30-223419-isomorphic-subgraphs-on-the-two-sides-of-a-relative-syzygy.md)

Dependencies: relative-program:191, relative-program:201, relative-program:203, relative-program:207, relative-program:215.

### 217. An acyclic interval with a detour across a single exchange

Status: proved/agent. No independent audit or owner check.

Statement: Over any field the preprojective algebra of type
A₃ has a size-seven component of claim 191 with a single
exchange and a path of six single exchanges between the
same endpoints. The entire reachability interval of eight
vertices is acyclic. Thus the exchange gives a strict
non-cover between singleton classes even after identification
of mutually reachable vertices.

Evidence:
- [Seven summands, the twelve modules and all possible exchanges](notes/2026-12-30-224102-a-single-exchange-with-an-acyclic-interval-and-a-six-step-detour.md)

Dependencies: relative-program:201, relative-program:202.

### 218. Finite components by two defect supports

Status: proved/agent. No independent audit or owner check.

Statement: A component of claim 191 is finite if only finitely
many indecomposable types both enter and leave on its arrows.
A finite list of arrows survives in a substructure with finite
components if the unions of the supports of their contravariant
and covariant row defects have finite intersection. In an
acyclic component a path across an arrow satisfying this test
for the path and the arrow stays in its local interval and
respects the order there.

Evidence:
- [Finiteness from the types that can return and the two relative structures](notes/2026-12-30-224208-two-defect-supports-and-a-sufficient-condition-for-finite-components.md)

Dependencies: relative-program:191, relative-program:202.

### 219. Distributive lattices when choices of exchange commute

Status: proved/agent. No independent audit or owner check.

Statement: In a component of claim 191 suppose at every vertex
all maps between distinct individually removable types factor
through the remaining family after deleting both. Each component
of the single-exchange graph is covered by the Hasse diagram
of a locally finite distributive lattice. In the acyclic case
projection is an isomorphism. If all exchange middle terms lie
in a permanently fixed family, the hypothesis holds and every
arrow has Boolean local interval and factors into exchanges.

Evidence:
- [Boolean intervals, rectangular grids and injectivity of projection](notes/2026-12-30-224901-when-pairs-of-mutations-commute-acyclicity-gives-a-distributive-lattice.md)

Dependencies: relative-program:191, relative-program:201, relative-program:202, relative-program:203, relative-program:206.

### 220. All components when extensions have at most one partner each way

Status: proved/agent. No independent audit or owner check.

Statement: Suppose E(x,y)≠0 defines a partial permutation
on indecomposables in claim 191. Each such pair has a canonical
row y → pₓ → x with projective-injective middle, almost split
if x≠y. For a fixed set of projective-injectives keep only
the edges supported by them. Arrows move any subset of occupied
sites to initially unoccupied immediate successors, components
are given by counts per path and cycle, and closure means
occupying all tails or all heads respectively. The quotient
by mutual reachability is a distributive lattice.

Evidence:
- [The canonical rows, the position orders and the two ends](notes/2026-12-30-225037-placing-marks-on-the-chains-and-cycles-of-the-extension-relation.md)

Dependencies: relative-program:191, relative-program:201, relative-program:219.

### 221. Short detours across an exchange

Status: proved/agent. No independent audit or owner check.

Statement: Suppose a single exchange R+x → R+y of claim
201 has neither endpoint on a directed cycle. A directed
path between its ends through a third vertex needs at least
five steps if all steps are single exchanges. A path by two
arbitrary arrows forces [x] to lie in the rational span of
the classes of R modulo the conflation relations of just the
three arrows.

Evidence:
- [Constraints at the first two moves, cancellation of middle maps and additive functions](notes/2026-12-30-230654-how-short-can-a-detour-across-a-single-exchange-be.md)

Dependencies: relative-program:201, relative-program:203, relative-program:206, relative-program:216.

### 222. A lattice of lifts with infinite arrow intervals

Status: proved/agent. No independent audit or owner check.

Statement: If the orders of outgoing choices have binary joins
and the incoming orders have binary meets at all vertices in a
component of claim 191, it has a lattice of lifts with unique
arrow lifting in both directions, the same local intervals
and the single exchanges as covers. A source or a sink makes
projection an isomorphism. The hypotheses always hold in size
two, also in the induced graph with at most two places free
after fixing summands.

Evidence:
- [The two grids, fractions of paths and the rank-two weight](notes/2026-12-30-231705-a-lattice-of-lifts-without-finite-neighbourhoods.md)

Dependencies: relative-program:191, relative-program:201, relative-program:202.

### 223. Completing local orders and changing injectives

Status: proved/agent. No independent audit or owner check.

Statement: The full lattice of extension- and deflation-closed
subcategories in H⁺(A) containing A calculates every existing
join and meet of outgoing neighbours. Each strict comparison
with a represented element allows a single exchange from it
toward the other element. An arrow A → B identifies the whole
upper interval above H(A,B) with the lower interval at B cut
out by the vanishing E(−,B)=0 in H⁺(A). These partial
bijections compose with nonempty domain exactly on paths in
the local order of one arrow. The associated total adjunctions
are invariant under local subdivisions.

Evidence:
- [Exchange toward a subcategory from either side and the two interval maps](notes/2026-12-30-231833-completing-the-outgoing-orders-and-passing-across-an-arrow.md)

Dependencies: relative-program:191, relative-program:202, relative-program:207, relative-program:208.

### 224. The triangulated part when two places are free

Status: proved/agent. No independent audit or owner check.

Statement: Fix F and consider the induced graph with two free
places. In an acyclic component, failure of injectivity of the
lattice projection of claim 222 forces the entire component
into the triangulated part after making F projective-injective
and dividing it out. A rigid pair there has infinitely many
distinct syzygies. In an exact category failure thus requires a
nonperiodic rigid indecomposable Gorenstein-projective module
over the endomorphism algebra of the basic sum of F.

Evidence:
- [Branching above every point, arbitrarily many shifts and complete resolutions](notes/2026-12-30-232315-two-free-summands-and-the-triangulated-part-of-the-category.md)

Dependencies: relative-program:191, relative-program:203, relative-program:222.

### 225. A shift bound for the lattice on an acyclic component of pairs

Status: proved/agent. No independent audit or owner check.

Statement: In a triangulated category an acyclic size-two component
is the lattice of claim 222 if one pair is contained in a proper
subcategory of its thick closure closed under extensions, summands
and [1], or dually [−1]. Eventual vanishing of positive self-extensions
of one pair suffices. In claim 224 the same tests apply inside the
triangulated part. For exact categories one can test eventual
vanishing over the endomorphism algebra of the fixed family.

Evidence:
- [The shift height, rigid paths and comparability at a constant height](notes/2026-12-30-232706-a-shift-bound-detects-the-order-when-two-summands-vary.md)

Dependencies: relative-program:203, relative-program:222, relative-program:224.

### 226. Infinite paths forced by a detour in an acyclic component

Status: proved/agent. No independent audit or owner check.

Statement: In any acyclic component of claim 191 a path from
A to B outside the local order of an arrow A → B forces an
infinite forward path of single exchanges from B and an infinite
backward one from A. They can stay in the extension and summand
closure of the diagram, keeping its common types. They preserve
respectively the closure under extensions and cones of B and
under extensions and cocones of A. Thus absence of either kind
of path suffices for equality of the local and reachability
intervals, with their orders.

Evidence:
- [Filling squares without joins and reading the bottom path backwards](notes/2026-12-30-233150-a-detour-forces-infinite-paths-in-both-directions.md)

Dependencies: relative-program:191, relative-program:201, relative-program:202.

### 227. One order on all families above a deflation-closed family

Status: proved/agent. No independent audit or owner check.

Statement: For size-n families of claim 191 let A ≼ B mean that
the basic generator a of A admits a conflation X → Y → a with
X,Y in B, rigid first differential in the termwise split morphism
category, and all endomorphisms of a lifting to Y. On families
above some deflation-closed T this is a partial order, realized
by right divisibility of the greatest ideals generated by
the last maps for T ≼ A, or inclusion of full subcategories
of the morphism category. Its principal filters at minimal elements
are exactly the full components with a deflation-closed vertex.
Its covers are precisely their single exchanges. Requiring all
maps from B to a to lift gives the full arrow relation.

Evidence:
- [The presentation test, ideals and covers with only one closed end](notes/2026-12-30-235718-one-order-on-all-families-above-a-deflation-closed-family.md)

Dependencies: relative-program:187, relative-program:189, relative-program:190, relative-program:191, relative-program:192, relative-program:210.

### 228. A self-dual poset without choosing either closed end

Status: proved/agent. No independent audit or owner check.

Statement: In finite type under claim 191 keep size-n A when,
for every opposite presentation b → v → w of claim 227 in A
with n types in b and every inflation x → bᵐ which is a left
add b-approximation, the cone of x → bᵐ → vᵐ belongs to A.
Equivalently use the dual test or the finite iteration of
approximations and lifts at A alone. Claim 227's comparison
on these vertices is a self-dual construction. Its Hasse
components are exactly the lattices of single exchanges with
deflation-closed least and inflation-closed greatest families,
each such family occurring once. Equivalently compare the
terminal ideals by simultaneous factorization (10).

Evidence:
- [The two tests, the new existence argument and the factorization order](notes/2026-12-31-002858-a-self-dual-poset-of-families-in-finite-type.md)

Dependencies: relative-program:187, relative-program:190, relative-program:191, relative-program:202, relative-program:227.

### 229. Two numerical inequalities for every basic object

Status: proved/agent. No independent audit or owner check.

Statement: In finite type under claim 191 the two counts (1)–(3)
from self-extensions, traces and evaluation at a size-n family
decrease weakly and are at least n. Equality at r detects a
directed path of at most r full arrows to an inflation-closed
vertex or from a deflation-closed vertex respectively. At n
either equality selects precisely claim 228's poset inside
the factorization order on the pairs of ideals for all inputs.
At an arbitrary A the torsion classes of defects stable under
F = − ⊗ D𝔼(a,a) on which F is locally nilpotent form a finite
lattice and are all functorially finite.

Evidence:
- [The tensor and evaluation tests and the order on all pairs](notes/2026-12-31-004024-detecting-the-vertices-by-two-numerical-inequalities.md)

Dependencies: relative-program:187, relative-program:189, relative-program:192, relative-program:202, relative-program:228.

### 230. A perpendicular in a tilted heart and a uniform displacement

Status: proved/agent. No independent audit or owner check.

Statement: In finite modules over a finite-dimensional algebra
over an algebraically closed field let S be a finite semibrick
semistable at a rational p with length tilt Hₚ at tₚ. Here tₚ
tests strict positivity on all nonzero quotients, Tₚ uses weak
positivity and Fₚ=tₚ^⊥. Functorial finiteness of the left
perpendicular of S among p-semistables is equivalent to that
of S[1] in Hₚ and to a rational weight v killing each summand
of S uniformly positive on {}^⊥S ∩ Fₚ. For every x making S
semistable with tₚ ⊆ tₓ, x+εv is uniformly positive on
{}^⊥S ∩ Tₓ for all sufficiently small ε>0. Uniformity is per
unit of ordinary length.

Evidence:
- [Transport in a regular heart and the boundary argument](notes/2026-12-31-121313-a-hom-perpendicular-in-the-tilted-heart-controls-the-boundary.md)

Dependencies: asai-bicompact:1.

### 231. A uniform lifting identity for relations in arbitrary multiplicity

Status: proved/agent. No independent audit or owner check.

Statement: Over a finite-dimensional k-algebra, allow left
modules with a projective presentation inverted by tensoring
with a fixed finite list of finite right modules. Fix E=U⊗−
for a finite right module U and an algebraic family N of
finite allowed modules over an integral affine variety. Suppose
over its function field, for every surjection π from a direct
sum of copies of N onto an allowed module, ker E(π) is the sum
of im E(h) over maps h from N killed by π. Include infinite
sums. Then one nonempty open has this property at all points
over all extension fields, with a finite formula for the lifts
given vector space splittings.

Evidence:
- [The universal quotient, its representable functor and simultaneous splitting](notes/2026-12-31-121313-one-universal-quotient-suffices-for-every-multiplicity.md)

Dependencies: none.

### 232. A perpendicular category closed under admissible submodules

Status: proved/agent. No independent audit or owner check.

Statement: For a finite-dimensional hereditary algebra over an
algebraically closed k and a sincere finite right W with left
Hom-perpendicular failing functorial finiteness, there is H
of the same composition vector as a submodule of a power of W
whose summands span a hyperplane with nonpositive Euler quadratic
form on the right orthogonal line. The simultaneous right Hom
and Ext¹ perpendicular to H contains |k| simple objects of this
perpendicular of one class with Ext¹(W,−)=0. Any submodule
with that vanishing of any object in the perpendicular stays
in it.

Evidence:
- [Euler inequalities, lifting perpendiculars and transfer through hereditary quotients](notes/2026-12-31-123619-a-perpendicular-category-in-which-admissible-submodules-split.md)

Dependencies: asai-bicompact:1.

### 233. Two scalar parameters through a prescribed presentation

Status: proved/agent. No independent audit or owner check.

Statement: Let k be algebraically closed and p a prime congruent
to 3 modulo 4 different from char k. On a GLₚ-invariant open
in a finite-dimensional space of maps Pᵖ → Qᵖ with simultaneous
basis changes, take an equivariant rank-p vector bundle on which
scalars act by themselves and an equivariant endomorphism.
Through any nonscalar value there is a Laurent polynomial family
in s,t on which the characteristic polynomial is irreducible
and separable over k(s,t).

Evidence:
- [Finite symmetries, interpolation and the application to simultaneous splitting](notes/2026-12-31-174917-two-scalar-parameters-suffice-to-make-all-powers-split.md)

Dependencies: none.

### 234. Simultaneous splitting from one tensor functor detecting isomorphisms

Status: proved/agent. No independent audit or owner check.

Statement: For a finite-dimensional algebra over an infinite
field k, allow left modules with a projective presentation d
such that H ⊗ d is invertible. Assume U ⊗ − detects isomorphisms
on them, allowing infinite sums of finite projectives.
Here H,U are fixed finite right modules. For positive r,q
suppose that on a nonempty open of maps Pʳ → Qʳ
between finite projectives, d gives an allowed cokernel N with
dim(U ⊗ N)=r. On a nonempty open of q-tuples of these maps, every
surjection from any finite sum of their cokernels to an allowed
module splits.

Evidence:
- [The trace coordinate on the original arrays gives one open set](notes/2027-01-01-025906-a-trace-coordinate-and-an-open-set-for-all-multiplicities.md)
- [One cyclic shift in all characteristics and one kernel vector for specialization](notes/2026-12-31-193031-one-cyclic-shift-for-ranks-and-splitting.md)
- [Two simultaneous changes of basis and specialization by Fitting's lemma](notes/2026-12-31-181035-moving-several-blocks-together-and-splitting-all-their-quotients.md)

Dependencies: none.

### 235. The torsion radical as the trace closure of one cokernel

Status: proved/agent. No independent audit or owner check.

Statement: Fix finite projectives P,Q over a finite-dimensional
algebra over an infinite field k. For each finite X the maximum
R of rank Hom(f,X)/m over f:Pᵐ → Qᵐ is integral and attained
for every positive m≥R. For every maximizing
f the smallest L ⊆ X with Hom(coker f,X/L)=0 is the radical
in X of the intersection of all Filt Fac(coker g) for maps g
of the indicated form, allowing all sizes. Hom(f,L) is onto.
One f can be used on any prescribed finite list of modules.

Evidence:
- [A size bound and a separate ground-field proof of eventual attainment](notes/2026-12-31-193031-one-cyclic-shift-for-ranks-and-splitting.md)
- [Uniform perturbation for unbounded lengths by a pullback](notes/2026-12-31-195036-the-missing-projective-generator-and-a-category-of-maps-between-projectives.md#2-two-facts-about-ranks)
- [The trace construction, optimal ranks and two torsion pairs](notes/2026-12-31-181816-the-torsion-pair-obtained-by-taking-traces-of-cokernels.md)

Dependencies: none.

### 236. Enough projectives among the maps inverted by a semibrick

Status: proved/agent. No independent audit or owner check.

Statement: Let S be a sincere finite semibrick over a finite-dimensional
algebra over an algebraically closed field. Take the two-term
complexes F of finite projectives for which Hom(F,S) is acyclic,
with triangles in the homotopy category. Suppose for some one F
the summands of S are simple among the modules X with Hom(F,X)
acyclic. The category of these complexes has enough projectives
iff the left Hom-perpendicular to S is functorially finite, iff
the torsion class generated by all their cokernels is functorially
finite. In that case the two torsion classes coincide. Dually it
has enough injectives iff Filt Fac S is functorially finite.

Evidence:
- [The generator from one approximation and the separation of two simples](notes/2026-12-31-184449-enough-projectives-among-the-maps-inverted-by-a-semibrick.md)

Dependencies: asai-bicompact:1.

### 237. The two closures and the double perpendicular for inversion

Status: proved/agent. No independent audit or owner check.

Statement: Over a finite-dimensional algebra over an algebraically
closed field let J(h) be the modules X inverting a given map h
of finite projectives under Hom(−,X). Let D(S) be the two-term
complexes f with S in J(f), up to homotopy. For a finite sum S
of distinct simples of one J(h), the two closures of D(S) under
deflations and inflations in the two-term category are exactly
the complexes evaluating on S to injections and surjections,
respectively. Quotients of cokernels of members of D(S) exhaust
the left Hom-perpendicular to S. The intersection of their J(f)
is Filt S. Every D(X) for a finite module X equals such a D(S).

Evidence:
- [Simultaneous completion by adjoining equations](notes/2026-12-31-185635-the-two-closures-of-a-category-defined-by-inverting-maps.md)

Dependencies: none.

### 238. Rigidity and simultaneous inversion on a line

Status: proved/agent. No independent audit or owner check.

Statement: With the conventions of claim 237 let H be sincere
and assume the indices of D(H) span a line. Let J consist of the
modules inverting some nonzero object of D(H). An object of D(H)
is rigid exactly when every member of J inverts it. Either D(H)
is the additive closure of one rigid indecomposable or it has no
nonzero rigid object. In the latter case take a sincere W such
that some nonzero f in D(H) evaluates injectively on W and [H]
is the class of a submodule of a sum of W. There are arbitrarily
long lists of distinct indecomposable admissible left modules
of bounded length with all admissible quotients of mixed sums
split. Admissibility means W tensors the minimal presentation
to an injection.

Evidence:
- [The two perpendiculars and the deformation of one differential](notes/2026-12-31-191457-rigidity-and-simultaneous-inversion-when-the-indices-span-a-line.md)

Dependencies: relative-program:234, relative-program:235, relative-program:237, asai-bicompact:1.

### 239. Finiteness or a strictly descending chain of categories of inverted maps

Status: proved/agent. No independent audit or owner check.

Statement: For sincere S as in claim 237 consider all D(S ⊕ Y)
with [Y] a positive integral multiple of [S]. For f in D(S)
write B(f) for the distinct simple factors of S in J(f). The
collection satisfies the descending chain condition iff it
consists precisely of the finitely many D(B(f)), iff all these
D(B(f)) have enough projectives, iff all have enough injectives.
Equivalently every member of the collection whose indices span
a line contains a nonzero rigid object. Failure gives a member
meeting the second alternative of claim 238.

Evidence:
- [Finite lists, restrictions and the two perpendiculars](notes/2026-12-31-191903-finitely-many-categories-of-inverted-maps-or-a-descending-chain.md)
- [The implication from rank one by ordinary ranks and reflection](notes/2026-12-31-195036-the-missing-projective-generator-and-a-category-of-maps-between-projectives.md#4-a-finite-list-of-maps)

Dependencies: relative-program:235, relative-program:236, relative-program:237, relative-program:238, asai-bicompact:1.

### 240. The change in a module under reflection into J(h)

Status: proved/agent. No independent audit or owner check.

Statement: For a rigid two-term projective complex h over a
finite-dimensional algebra, the inclusion of the finite modules
inverting h under Hom has both adjoints. For the unit of the
left adjoint at X, the sum of the lengths of the kernel and
cokernel is bounded by a fixed constant times the sum of the
kernel and cokernel dimensions of Hom(h,X), uniformly in X.
The same holds for the counit of the right adjoint.

Evidence:
- [The pushout, the trace quotient and transport of the internal perpendicular](notes/2026-12-31-192925-reflecting-a-module-into-the-modules-that-invert-a-rigid-map.md)

Dependencies: none.

### 241. The two lifts of maximal mutation in arbitrary type

Status: proved/agent. No independent audit or owner check.

Statement: Under the additive hypotheses of claim 116 with bilinear
extensions let T be finite deflation-closed and B its biclosed hull
with enough projectives. For any D⊆T the hull of T after making D
projective by pullback tests has enough projectives. In B both
boundaries are finite of equal size. With L costable projection
and F stable projection followed by AR translation, maximal
mutation s and its dual q satisfy sL⁻¹=F⁻¹, qF⁻¹=L⁻¹,
sF⁻¹=F⁻¹s and qL⁻¹=L⁻¹q on finite families downstairs.
At n=|T| the hereditary moves sⁿ and qⁿ give the mutually
inverse costable matchings on two-sided hulls.

Evidence:
- [The pullback, representing form and two lifts](notes/2027-01-01-023103-two-lifts-of-a-mutation-path-in-an-infinite-hull.md)

Dependencies: relative-program:207.

### 242. A common flag by finite inversion tests

Status: proved/agent. No independent audit or owner check.

Statement: For a basic finite-dimensional algebra over an algebraically
closed field let a be a primitive integral weight of both signs.
Suppose the classes of the semistable modules J span a=0. There
exists a module R of weight −1 nonpositive on all submodules.
For any finite list of X one can specify finitely many members of
J such that for every map f of finite projectives evaluating
invertibly on them, the kernel and cokernel of Hom(f,X) have
functorial flags with layers coker Hom(f,R). Their lengths are
max a(L) and max −a(X/L) over L⊆X respectively.

Evidence:
- [Image lattices, transfer by ordinary homology and the strict-sign case](notes/2027-01-01-023103-from-the-snake-lemma-to-a-common-flag.md)

Dependencies: none.

### 243. Simultaneous splitting by block permutations

Status: proved/agent. No independent audit or owner check.

Statement: Over an algebraically closed field suppose the underlying
vector space on an additive family of finite modules has a fixed
positive length functorial flag with layers E. Take a rational
family on an open of tuples of m-square matrices with dim E=m,
equivariant under simultaneous conjugation. Require the flag data
and action to be rational equivariant constructions on subquotients
of copies of the standard space. For m,q prime to the characteristic
(unrestricted in characteristic zero), every surjection from a
mixed sum of a general q-tuple to the additive family splits,
simultaneously for all multiplicities.

Evidence:
- [Triangular elimination and the application to a missing end](notes/2027-01-01-023103-splitting-all-powers-by-triangular-elimination.md)

Dependencies: none.

### 244. Lifting splitting families through an annihilator

Status: proved/agent. No independent audit or owner check.

Statement: For an Artin algebra A, a sincere right module W and
an ideal I annihilating W, put B=A/I and X=(Filt Sub W)^{⊥₁}
over each algebra. Taking I-annihilators maps X over A onto X
over B up to isomorphism. Arbitrary lifts of indecomposables
remain indecomposable and preserve the property that all
X-submodules of mixed sums split. For I the torsion radical
of A for V={}^⊥W, functorial finiteness of V is equivalent over
A and B, and adjoining B to W over B leaves V and X unchanged.
Even over a field with faithful W and V failing functorial
finiteness, X can contain no nonzero brick.

Evidence:
- [Lifting, faithful reduction and the dual numbers example](notes/2027-01-01-025906-lifting-through-an-annihilator-and-a-missing-end-without-bricks.md)

Dependencies: none.

### 245. Finite generation modulo the semistable category

Status: proved/agent. No independent audit or owner check.

Statement: For any integral weight on an Artin algebra let T
test nonnegativity on quotients, F nonpositivity on submodules
and J=T∩F. There are finite lists U in T and V in F with
T=Filt Fac(U∪J) and F=Filt Sub(V∪J). Every class in T is a sum
of classes from J and vectors from a fixed finite list of
strictly positive weight.

Evidence:
- [One pullback and simultaneous induction](notes/2027-01-01-025906-generation-modulo-the-semistable-category-by-one-pullback.md)

Dependencies: none.

### 246. An isolated maximal class from finite quotient tests

Status: proved/agent. No independent audit or owner check.

Statement: Let D be a nonzero pointed rational polyhedral cone
of weights on an Artin algebra and V a quotient-closed class.
For nonzero x in D put M(x)=V∩Tₓ, with Tₓ testing nonnegative
weight on quotients. Suppose a finite list in V contains a
module strictly positive on nonzero quotients at each nonzero
relative boundary weight, and no listed module has this property
at any weight with inclusion-maximal M. Then some rational
relative-interior x has M(x)⊆M(y) only for positive multiples y
of x in D.

Evidence:
- [Supporting functional from shortest quotients](notes/2027-01-01-031716-a-shortest-quotient-exposes-the-missing-weight.md#the-separation-lemma)

Dependencies: none.

### 247. Translation on the perpendicular after faithful reduction

Status: proved/agent. No independent audit or owner check.

Statement: For an Artin algebra B and sincere right W such that
B belongs to F=Filt Sub W, the transpose dual induces an
equivalence from the left Hom-perpendicular of W to F^{⊥₁}
modulo injectives. Every member of F^{⊥₁} has injective
dimension at most one.

Evidence:
- [Translation and the limitation for inclusions](notes/2027-01-01-031716-translation-finite-separation-and-pencils-before-rank-one.md#the-translation-suggested-by-the-owner)

Dependencies: none.

### 248. One approximation and weak kernels in arbitrary type

Status: proved/agent. No independent audit or owner check.

Statement: Under the additive hypotheses of claim 116 with bilinear
extensions let T=add t be finite deflation-closed with hull B. If an
ambient projective p deflates onto t, B is contravariantly finite.
Existence of a left B-approximation of this one p is equivalent to
covariant finiteness of B, enough projectives in B and existence of a
finite inflation-closed input of hull B. Even without p, if every map
admits an inflation as weak kernel then B is reflective with epic units.
With both weak (co)kernel conditions, finite zero closures and a finite
injective cogenerator, every inflation-closed family is reflective
with epic units. All assertions dualize. The weak (co)kernel conditions
hold in finite windows of t-structures with inherited triangles.

Evidence:
- [Approximations, the correction at zero and the test using the finite union](notes/2027-01-01-090321-one-approximation-decides-whether-a-closed-family-has-a-partner.md)

Dependencies: relative-program:241.

### 249. Two-sided hulls and the Gorenstein dimension

Status: proved/agent. No independent audit or owner check.

Statement: In the Hom-finite Artin-linear setting of claim 248 every
finite closed input has a two-sided hull in abelian categories, in
quasi-abelian categories with enough projectives and injectives, and
in mod Λ with exactness tested by Hom from a quotient-closed family
of injectives or dually. This holds in GP Λ for Artin algebras of
self-injective dimension at most one on both sides. Over every field
there is an algebra of self-injective dimension two on both sides
whose Gorenstein-projectives have a one-sided hull from a finite input,
even though the category is Frobenius, functorially finite resolving
and additively equivalent to a module category.

Evidence:
- [Exact structures and the symmetric algebra construction](notes/2027-01-01-090321-admissible-kernels-and-a-gorenstein-example-in-dimension-two.md)

Dependencies: relative-program:115, relative-program:248.

### 250. A finite count rules out cycles after an exact functor

Status: proved/agent. No independent audit or owner check.

Statement: In claim 248 over a field with enough ambient projectives
suppose bₙ is finite at some n>0. In B let D be the common zero locus
of additive functors taking conflations to short exact sequences in
length categories. Let F from B to a Hom-finite abelian k-category be
k-linear exact, reflecting isomorphisms on D. Assume F(D) lies in a
full abelian length subcategory with inherited exact sequences and
contains representatives of all its simples. Only finitely many types
in D map to simples. On one lift per simple the extensions killed by
pushout to T but nonsplit after F form an acyclic directed graph.
If T consists of B-injectives, the lifts are unique, filter D and F
detects nonsplitting between them, D has a finite projective generator.

Evidence:
- [The finite list, minors and the free representations over the dual numbers](notes/2027-01-01-090321-a-finite-count-rules-out-cycles-after-an-exact-functor.md)

Dependencies: none.

### 251. A parallel-arrow dichotomy and transfer of generators

Status: proved/agent. No independent audit or owner check.

Statement: For m≥2 parallel arrows over any field and any finite W,
the hull of the ordinary injectives in the Hom(W,−)-exact structure
has a finite projective generator or has no nonzero projectives and
an infinite list of indecomposable types every subset of which is
biclosed. In the setting of claim 248 over a field with enough
projectives put A=T/[Q(0)] and W=D Hom(p,−)|T. When A is the
category of projectives of a parallel-arrow algebra,
failure of enough projectives in B gives
infinitely many types outside S(0) every subset of which together
with S(0) is inflation-closed.

Evidence:
- [Arrays, reflections, finite fields and a triangular copresentation](notes/2027-01-01-090321-packing-copies-of-parallel-arrows-and-lifting-a-generator.md)

Dependencies: relative-program:150.

### 252. Finite generators through the annihilator reduction

Status: proved/agent. No independent audit or owner check.

Statement: In the field setting of claim 251, let I be the largest
right ideal of A with Hom(I,W)=0 and B=A/I. For L=A,B write X_L
for the finite right L-modules Y with Ext¹_L(N,Y)=0 for every N⊆W.
Enough projectives in the hull is equivalent to existence of a
finite generator of X_A by surjections with kernel in X_A, and to
the same for X_B. The latter equivalence holds for any sincere W.
Finite bₙ above the forced size rules out an infinite list of distinct
indecomposables of X_B on whose mixed sums all X_B-submodules split.
For a set E of minimal types this splitting holds exactly when for
every minimal S the radical maps from S to members of E have
nonzero common kernel.
It need not imply a finite size-n inflation count in X_B, even
for exact finite-type input with I=0 and n=|ind T|.

Evidence:
- [Transfer and the failure for counts in Dynkin D₄](notes/2027-01-01-091753-generators-pass-both-ways-but-the-count-can-grow.md)

Dependencies: relative-program:150, relative-program:244, relative-program:251.

### 253. Minimal objects and powers after faithful reduction

Status: proved/agent. No independent audit or owner check.

Statement: In claim 252 minimal means having no nonzero proper
X_B-submodule. Over every infinite field there is a faithful test
from an exact full hull with finite b₁ both there and in X_B but
infinitely many minimal types of one length whose squares admit
nonsplit X_B-subobjects. Over every field the unique shortest nonzero
type can fail first on the third power with all counts finite. Tied
shortest types can fail on squares. The failure on powers persists
in examples where deleting the projectives gives a nonzero exact
category without nonzero projectives, without the finite count
assumption in this last assertion.

Evidence:
- [Four subspaces and infinitely many minima](notes/2027-01-01-091753-infinitely-many-minimal-objects-with-finite-singleton-count.md)
- [Equal shortest lengths and a nonsplit square](notes/2027-01-01-091753-shortest-objects-can-fail-on-their-squares.md)
- [The third power, relative quotient and projective-free variant](notes/2027-01-01-091753-the-unique-shortest-object-and-removing-projectives.md)

Dependencies: none.

### 254. Maximal minimal objects over a hereditary algebra

Status: proved/agent. No independent audit or owner check.

Statement: If B in claim 252 is hereditary, order the minimal
types by ordinary surjection with the source larger. If finitely
many maximal types dominate every minimal type, their extension
graph is acyclic and X_B has a finite projective generator. Domination
alone suffices given a finite ambient inflation count above the
forced size, in particular when minimal lengths are bounded under
that count assumption. On all minimal types there can be a loop
or a two-cycle even with finitely many minima and all counts finite
over a finite field. A two-cycle is possible with finite b₁ over
every field.

Evidence:
- [Surjections between minima, the minor argument and examples](notes/2027-01-01-091753-maximal-minimal-objects-and-two-failures-of-acyclicity.md)
- [Application with the ambient count](notes/2027-01-01-091753-generators-pass-both-ways-but-the-count-can-grow.md#4-what-a-finite-minimal-list-gives-directly)

Dependencies: relative-program:252.

### 255. Deleting projectives and the nonnegative hereditary case

Status: proved/agent. No independent audit or owner check.

Statement: For a finite-dimensional hereditary algebra over any field
put X={Y | Ext¹(W,Y)=0} for finite W. For any nonzero projective P
of X, intersecting X with the simultaneous Hom and Ext¹ right
perpendicular of P gives another such test over a hereditary algebra
with fewer simple types. A finite projective generator or an infinite
list of different indecomposables with all X-subobjects of mixed sums
split transfers from the smaller test. For a finite acyclic quiver
with positive semidefinite Euler quadratic form one of these two
outcomes always holds. Hence in this case the ambient finite count
in claim 252 forces a generator and bounds the lengths of all minima.

Evidence:
- [Deleting any projective of a hereditary test category](notes/2027-01-01-094617-deleting-a-projective-of-a-hereditary-test-category.md)
- [Sink reflection and nonnegative quadratic form](notes/2027-01-01-094617-sink-reflection-and-nonnegative-hereditary-forms.md)

Dependencies: relative-program:252.

### 256. Adjoining a sink to a hereditary test

Status: proved/agent. No independent audit or owner check.

Statement: For the path algebra of a finite acyclic quiver over any
field use X as in claim 255. Delete a sink and suppose the restricted
test has a finite projective generator. If the incoming map of W at
the sink has kernel of dimension at most one, or the functor L of
§1 is generated on one indecomposable projective type of the
restricted test, there is a finite projective generator or a list
as in claim 255. The alternative holds outright when every incoming
kernel has dimension at most one. For general kernels a star test
transfers generators, and transfers lists when the incoming spaces
kill radical maps between active projectives. Transfer of lists
for arbitrary choices of complements can fail.

Evidence:
- [Adjoining a sink, the star and a three-vertex obstruction](notes/2027-01-01-094617-adjoining-a-sink-and-removing-the-part-invisible-there.md)

Dependencies: relative-program:251, relative-program:252.

### 257. Adjoining a source and deleting a vertex in the socle

Status: proved/agent. No independent audit or owner check.

Statement: Write X_A(W)={M | injdim M≤1, Ext¹(W,M)=0} over a
finite-dimensional algebra over a field. For a one-point extension
by a right A-module R and test (W₀,U,w) as in the evidence, a list
as in claim 255 for X_A(W₀⊕R) gives one for the new test if its
dimensions are bounded over infinite fields and the cokernel
of Hom(W₀,M)→Hom_k(U,Hom_A(R,M)) kills the radical on the list.
Separately, if B is basic in Filt Sub W and the simple at j embeds
in W, coinduction from eBe with e=1−e_j identifies X_{eBe}(We)
with the subcategory of X_B(W) receiving no maps from that simple.
It is closed under admissible subobjects and quotients.

Evidence:
- [Source addition and coinduction](notes/2027-01-01-094617-a-splitting-family-survives-adjoining-a-source.md)

Dependencies: relative-program:251, relative-program:252.

### 258. A split extension by a simple arrow

Status: proved/agent. No independent audit or owner check.

Statement: Let A∈Filt Sub W over a finite-dimensional algebra over
a field, with basic projective generator P of X_A(W) as in claim 257.
Inflate W to the split square-zero extension by DS⊗_k T for simples
S,T with T∈Filt Sub W. If Hom(T,Q)=0 on the summands Q of P supporting
the top of Ext¹(S,−) on add P, the new test has a finite projective
generator. A violating Q with residue k gives an infinite list as in
claim 255 if k is finite, if the top there has dimension ≥2, or if
the maximum in §3 is attained on one copy.

Evidence:
- [Adding one arrow which kills all radical paths](notes/2027-01-01-094617-adding-one-arrow-which-kills-all-radical-paths.md)

Dependencies: relative-program:251, relative-program:252.

### 259. Removing all relative projectives over arbitrary algebras

Status: proved/agent. No independent audit or owner check.

Statement: In claim 252 let P sum the p indecomposable projectives
of X_B, with B having n simple types. Then p≤n, with equality
precisely for a finite projective generator. The simultaneous left
Hom and Ext¹ perpendicular U of P is a module category with n−p
simple types. After adjoining B to W, its largest submodule without
maps to P is a sincere test in U. The smaller test after annihilator
reduction has no nonzero projectives and preserves existence of a
finite projective generator in both directions. A list splitting
on all mixed sums there lifts to different indecomposables whose
arbitrary subsets together with add P are closed under X_B-subobjects.

Evidence:
- [Deleting all projectives and counting the remaining types](notes/2027-01-01-100121-removing-all-relative-projectives-at-once.md)

Dependencies: relative-program:252.

### 260. The quotient in which deflations become epimorphisms

Status: proved/agent. No independent audit or owner check.

Statement: In the hull H of claim 248 let I be the projectively trivial
maps and J the maps entering I after precomposition by some deflation.
J is the least ideal containing I making deflations epic in the
additive quotient. Its zero objects are exactly the objects receiving
a projective deflation. Enough projectives is equivalent to every
nonzero pointwise finite covariant linear functor sending deflations
onto having a simple quotient. From any surviving object one obtains
an infinite chain into it with surviving composites and each arrow
entering I upon precomposition from any earlier source or any
prescribed finite list.

Evidence:
- [The two ideals, finite tests and functors](notes/2027-01-01-100121-what-survives-every-deflation-in-a-hull.md)

Dependencies: relative-program:248.

### 261. A submodule detecting right approximations

Status: proved/agent. No independent audit or owner check.

Statement: For B,F,V,X as in the reduced problem of claim 252,
write t for largest V-submodule. Intersect d(tE) over epimorphisms
d:E→M with kernel in X. The result R is an idempotent subfunctor
of the identity, takes those epimorphisms onto and vanishes at M
exactly when M has a right F-approximation. On X it identifies with
D(H/J)(−,DB) for H=X as in claim 260. Failure of finite generation
in X yields an ordinary simple S and infinitely many different
indecomposable R-fixed modules Uᵢ mapping onto S, with each map
killing the images of all earlier Uⱼ in Uᵢ.

Evidence:
- [The submodule and a marked ordinary simple](notes/2027-01-01-100121-the-submodule-that-survives-all-deflations.md)
- [Identification with the quotient functor](notes/2027-01-01-100121-what-survives-every-deflation-in-a-hull.md)

Dependencies: relative-program:252, relative-program:260.
