# Durable claims: td-interpolation

## Canonical claim packages

Historical references to “ledger row `<ID>`” mean the claim with that stable ID in this catalog.

### 1. L1: each TD is a complete lattice, meet-subsemilattice of LQ(A), with join-preserving reflector FiltD

Status: proved/agent

Statement: L1: each `T_D` is a complete lattice, meet-subsemilattice of `L_Q(A)`, with join-preserving reflector `Filt_D`; `Filt_{D'} = Filt_{D'}Filt_D` (D⊆D′)

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2208-exact-structure-interpolation.md

Dependencies: none

### 2. L2 defect calculus (ξ∈FD(Y,X) iff defect constituents in D iff Hom(Z,−) exact ∀Z with ARZ∉D; defect of ARY =

Status: proved/agent

Statement: L2 defect calculus (`ξ∈F_D(Y,X)` iff defect constituents in D iff `Hom(Z,−)` exact ∀Z with `AR_Z∉D`; defect of `AR_Y` = `S_Y`; nonsplit class with defect `S_Y` is the AR class — memo caveat: "multiplicity-free over the fields used"); L3 indecomposable-ends reduction; L4 AR conflations are Fac-weakest; L6 Galois glue (double-perp = Filt; Galois-closed = tors/torf)

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2208-exact-structure-interpolation.md §2

Dependencies: none

### 3. P5 separation

Status: proved/agent

Statement: P5 separation: quotient-closed + naive AR-closure is strictly weaker than `F_D`-extension-closure (witness `add(S1⊕S3⊕M[1,2])`, linear A3) — the subfunctor calculus is genuinely needed

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2208-exact-structure-interpolation.md §2

Dependencies: none

### 4. External spine

Status: unverified (owner identifies Enomoto and Auslander–Smalø as known literature; BHLR/DIRRT source audits delegated only if needed; see OC-07)

Statement: External spine: exact-structure classification (Enomoto 1705.02163); BHLR Boolean lattice; DIRRT brick labeling; Auslander–Smalø split projectives / unique minimal cover (H.E. 2005.05536)

Evidence:
- SUMMARY §0, §10; references/items/

Dependencies: none

### 5. Endpoint calibrations |LQ|→|tors|

Status: verified-computationally (those 6 algebras, GF(2), exact)

Statement: Endpoint calibrations `\|L_Q\|→\|tors\|`: 4→2, 6→5, 24→14 (both A3), 120→42, 12→5 (Λ)

Evidence:
- results/exact_structure_interpolation_small.md; data/exact_structure_interpolation_small.json; Λ datum: SUMMARY §2, data/loop_rad2_interpolation.json, archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0716-gap-lemma-and-cji-refutations.md ("sizes 12 -> 5")

Dependencies: none

### 6. Faithfulness

Status: disputed (certificate data vs consolidated brief; unadjudicated)

Statement: Faithfulness: `D↦T_D` monotone on the whole small base; stored injectivity flags TRUE for A2, A3 ×2, A4 RRR/RRL/RLL (and k[x]/x³: 4 pairwise-distinct families). But the stored flag is **FALSE for A4 RLR**: 12 wall-set pairs collapse, `T_D = T_{D∪{w(M[3,3])}}` (family-identical in the stored data, incl. `T_∅ = T_{{w(M[3,3])}}`, both size 120). SUMMARY §2's "injective on all seven A-series sweeps" contradicts its own cited data and no memo records the RLR failure; Λ injectivity was never checked anywhere

Evidence:
- data/exact_structure_interpolation_small.json (per-algebra `injective` flags + stored families); results/exact_structure_interpolation_small.md ("A_4 ... RLR ... injective=False"); SUMMARY §2

Dependencies: none

### 7. Faithfulness conjecture

Status: disputed — SUMMARY §9 lists it as a live conjecture, but the stored base data contains an apparent counterexample (A4 RLR, row 6: the `w(M[3,3])` wall absorbed in 12 contexts) that no memo notices or adjudicates (data bug vs genuine "AR-middle absorption", the very phenomenon named as companion-candidate B); do not restate as open or refuted until resolved

Statement: Faithfulness conjecture: injective for every rep-finite A

Evidence:
- SUMMARY §9; data/exact_structure_interpolation_small.json; archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0910-split-projective-down-degree.md (candidate B: faithfulness = "AR middles never absorbed")

Dependencies: td-interpolation:6

### 8. Fragility

Status: verified-computationally (that scope)

Statement: Fragility: hereditary A_n (n≤4, all orientations): `T_D` graded iff meet-distributive iff D=∅; but `T_{X-wall}(Λ)` is graded (non-hereditary walls can preserve gradedness)

Evidence:
- SUMMARY §2; data/exact_structure_interpolation_small.json (hereditary gradedness); data/loop_rad2_interpolation.json (Λ); archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0716-gap-lemma-and-cji-refutations.md §2 (side observation)

Dependencies: none

### 9. Gradedness conjecture

Status: open

Statement: Gradedness conjecture: connected non-semisimple hereditary A ⇒ `T_D` graded iff D=∅

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2208-exact-structure-interpolation.md §4

Dependencies: none

### 10. Linear An (n=2,3,4, all wall-subsets)

Status: verified-computationally (that scope)

Statement: Linear A_n (n=2,3,4, all wall-subsets): every `T_D` SD both sides, `#JI=#MI=#ind` constant, no fusion. NOT proved in general

Evidence:
- results/exact_structure_interpolation_small.md

Dependencies: none

### 11. Zigzag A3 phase laws (SD∧ iff end-wall present and junction wall only with both; SD∨ fails iff junction wall

Status: verified-computationally (A3 RL, all 8 subsets)

Statement: Zigzag A3 phase laws (SD∧ iff end-wall present and junction wall only with both; SD∨ fails iff junction wall without both end-walls; `#MI=#JI+1` while no end-wall) — exact on all 8 subsets

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2208-exact-structure-interpolation.md F4; results/exact_structure_interpolation_small.md

Dependencies: none

### 12. Every naive per-junction generalization of the phase laws (incl. #MI=#JI+#unresolved) is false

Status: refuted

Statement: Every naive per-junction generalization of the phase laws (incl. `#MI=#JI+#unresolved`) is false: 10–42 mismatches on each non-linear A4 orientation; resolvers can be non-simple walls

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2208-exact-structure-interpolation.md §5; data/exact_structure_interpolation_small.json; archive/2026-07-11-structural-reset/scripts/python/exact_structure_interpolation_small.py

Dependencies: none

### 13. Copoint splitting

Status: verified-computationally (A4 RLR witness, independently recomputed)

Statement: Copoint splitting: A4 RLR, `D={w(M[2,3])}`: `μ_D(M[3,4])=2` vs 1; #MI 12→14 with #JI fixed; `δ_D` NOT monotone; covers can add 2 indecs at once

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2208-exact-structure-interpolation.md §5; data/exact_structure_interpolation_small.json

Dependencies: none

### 14. No filtration normal form

Status: proved/agent (witnesses machine-verified)

Statement: No filtration normal form: Fac/Filt_D towers reach depth 3 and 4 (A4 RLR witnesses; D=∅ depth ≤1, D=all ≤2); hence no bounded normal form and relative right-exactness of `F_D` fails even over hereditary A

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2240-relative-copoint-theorem.md; data/relative_copoint_analysis.json; SUMMARY §3

Dependencies: none

### 15. Unbounded tower depth over all (A,D)

Status: open

Statement: Unbounded tower depth over all (A,D)

Evidence:
- SUMMARY §3, §9

Dependencies: none

### 16. R1–R3 relative copoint theory

Status: proved/agent (R1 verified 96/96 (D,N) pairs, both A3)

Statement: R1–R3 relative copoint theory: `Cop_D(N)` = complements of minimal transversals of the minimal-D-generating-support hypergraph; two-stage locality in classical copoints `C_H`; `μ_D(N)` = #minimal transversals of `Esc_D(C_H)` for Fac-prime N

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2240-relative-copoint-theorem.md; data/relative_copoint_analysis.json

Dependencies: none

### 17. E1/E2 escape calculus

Status: proved/agent; pipeline verified 176/176 (D,N) pairs (A3 linear 48/48, A3 zigzag 48/48, A4 RLR 50/50, A4 RRL 30/30; incl. junction roots, tors end); recursion essential (109 witnesses, already in linear A3)

Statement: E1/E2 escape calculus: escapes only at `F_D`-firings; `Esc_D(C_H)` by well-founded recursion from escape pairs — computes `Cop_D(N)` for every root

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0605-escape-calculus-verified.md; data/relative_copoint_local.json; archive/2026-07-11-structural-reset/scripts/python/relative_copoint_local.py

Dependencies: none

### 18. J-A: every CJI of TD is GenD(B), B a D-brick (every radical-endo conflation ξf escapes FD); J-S/J-P:

Status: proved/agent

Statement: J-A: every CJI of `T_D` is `Gen_D(B)`, B a D-brick (every radical-endo conflation `ξ_f` escapes `F_D`); J-S/J-P: single-generator quotient steps stay in the fusion class; CJI criterion + unique lower cover `cl_D(Gen_D(M)∖[M]_D)`

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0640-dbrick-cji-classification.md; SUMMARY §5

Dependencies: none

### 19. Lemma G: minimal-length modules in any gap of TD are D-bricks (no SD or join normal form needed; DIRRT's

Status: proved/agent

Statement: Lemma G: minimal-length modules in any gap of `T_D` are D-bricks (no SD or join normal form needed; DIRRT's route unavailable in `T_D`)

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0716-gap-lemma-and-cji-refutations.md

Dependencies: none

### 20. J-C (every point closure CJI)

Status: refuted — owner's counterexample: Λ tors end, het-top `X`, `T(X) ⊇ Filt(S1,S2) = mod Λ`

Statement: J-C (every point closure CJI)

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0716-gap-lemma-and-cji-refutations.md; data/loop_rad2_interpolation.json; archive/2026-07-11-structural-reset/scripts/python/loop_rad2_interpolation.py

Dependencies: none

### 21. J-B (D-brick ⇒ CJI), J-C′ (CJI iff class has D-brick) at intermediate D

Status: refuted — Λ, `D={X-wall}`: 5 D-bricks, 4 CJIs (stem-import + junction re-production)

Statement: J-B (D-brick ⇒ CJI), J-C′ (CJI iff class has D-brick) at intermediate D

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0716-gap-lemma-and-cji-refutations.md; data/loop_rad2_interpolation.json; archive/2026-07-11-structural-reset/scripts/python/loop_rad2_interpolation.py

Dependencies: none

### 22. J-B″ Fac-prime protection

Status: proved/agent

Statement: J-B″ Fac-prime protection: all of `[B]_D` Fac-prime ⇒ `Gen_D(B)` CJI unless an active two-ended firing hits `[B]_D` as middle summand from below; sharp on Λ

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0716-gap-lemma-and-cji-refutations.md

Dependencies: none

### 23. Fusion: two D-bricks can fuse (k[x]/x³, D={AR2}: M2 ~ M3) — labeling object = fusion class with D-brick

Status: verified-computationally (k[x]/x³ hand extension table; Λ full family)

Statement: Fusion: two D-bricks can fuse (`k[x]/x³`, `D={AR_2}`: M2 ~ M3) — labeling object = fusion class with D-brick representative; at D=all on Λ the DIRRT brick bijection reappears exactly

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0640-dbrick-cji-classification.md §4; archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0716-gap-lemma-and-cji-refutations.md §2; SUMMARY §5; data/loop_rad2_interpolation.json; data/exact_structure_interpolation_small.json (kxx3 families)

Dependencies: none

### 24. Hereditary no-fusion (at any D)

Status: open

Statement: Hereditary no-fusion (at any D)

Evidence:
- SUMMARY §5, §9

Dependencies: none

### 25. Theorem S1

Status: proved/agent; verified on all 53,605 covers of the 278 A-series/k[x]/x³ lattices

Statement: Theorem S1: per cover `c⋖w`, gap is c-fused; minimal joinands = point closures of D-bricks in the gap; SD∨/SD∧ of `T_D` = per-cover uniqueness of minimal D-brick joinand / maximal copoint (escape-computable)

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0740-sd-assembly-s1.md; results/exact_structure_interpolation_small.md (Addendum 6); SUMMARY §6 — no dedicated script/certificate for the 53,605-cover sweep (memo-level counts; archive/2026-07-11-structural-reset/scripts/python/relative_copoint_local.py verifies row 17's escape pipeline, NOT S1)

Dependencies: none

### 26. Closed-form SD law in static junction data is false (669 SD∨-failure covers

Status: refuted (census on the 278-lattice base)

Statement: Closed-form SD law in static junction data is false (669 SD∨-failure covers: 656 original-junction, 13 wall-created); S1 is the exact criterion

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0740-sd-assembly-s1.md; results/exact_structure_interpolation_small.md (Addendum 6); SUMMARY §6, §8

Dependencies: none

### 27. Theorem SP (full bijective statement, every exact structure)

Status: **parked** (owner 2026-07-04); verified-computationally on all 21,544 (C,D) pairs of the 286-lattice base, zero exceptions; proved modulo rows 34–35 (assembly = row 36, given rows 29–31)

Statement: **Theorem SP** (full bijective statement, every exact structure)

Evidence:
- SKELETON; archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0910-split-projective-down-degree.md; archive/2026-07-11-structural-reset/agents/codex/CURRENT-RESEARCH-DIRECTIONS.md

Dependencies: td-interpolation:29, td-interpolation:30, td-interpolation:31, td-interpolation:34, td-interpolation:35, td-interpolation:36

### 28. SP endpoints

Status: proved/owner-checked (both endpoint statements; owner confirmed OC-08 in `docs/OWNER-CHECKED-CLAIMS.md`, 2026-07-11); torsion endpoint also independently reproved/agent

Statement: SP endpoints: split case = extreme-point theory of the CG (owner); tors case = folklore (DIRRT ~Prop 4.17). Independently reproved (tors end): Codex 2026-07-03, elementary, via trace pumping

Evidence:
- SKELETON §1; archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1240-trace-pumping.md

Dependencies: none

### 29. Lemma KEY

Status: proved/agent

Statement: Lemma KEY: maps from split projectives of C lift along every `F_D`-conflation with ends in add C (split projectivity ⇒ relative projectivity for EVERY exact structure)

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1000-lemma-key-l0-proved.md

Dependencies: none

### 30. Pillar + L-0′

Status: proved/agent; independently verified 75,221/75,221 (all C, Q = ex(C) and ex(C) minus each single extreme; the memo states "all 294 stored lattices" — vs the frozen 286, discrepancy unresolved)

Statement: Pillar + L-0′: `cl_D(Q) = Fac(add Q)` for Q ⊆ ex(C) — split-projective corner exact-structure-independent; Krein–Milman `C = cl_D(ex C)` along the family; hence every proper closed subcategory misses a split projective

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1000-lemma-key-l0-proved.md; SKELETON §2

Dependencies: none

### 31. Lemma 4: maximal members of 𝒜x = {closed U ⊆ C : ex(C)∖{x} ⊆ U, x∉U} are lower covers, distinct per x; Lemma

Status: proved/agent

Statement: Lemma 4: maximal members of `𝒜_x = {closed U ⊆ C : ex(C)∖{x} ⊆ U, x∉U}` are lower covers, distinct per x; Lemma 5/A1/A2′: regeneration of x must pass a conflation with x a middle summand, quotient-end ∉ `Fac(ex∖x)` and containing a deep quotient `x/K, K ≤ R_x`

Evidence:
- SKELETON §2; archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1010-extreme-firing-lemmas.md; archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1035-ae-ex-reduction.md

Dependencies: none

### 32. Lemma Q2 stable normal form

Status: proved/agent; corollary verified 11/11 on Λ

Statement: Lemma Q2 stable normal form: x split projective ⇒ every member of `cl_D(U∪{x})` has an x-power cover with U-module cokernel; hypothesis essential (40 explicit failure witnesses for non-extreme generators, on Λ)

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1200-stable-normal-form.md

Dependencies: none

### 33. Lemma A (no double loss) — proved cases

Status: proved/agent

Statement: Lemma A (no double loss) — proved cases: principal case (collision: normalization + substitution + Noether splicing + rad-nilpotency of End(x⊕y)); cover reduction; tight k=k′=1; trace pumping (closes tors end); squeeze P1–P3 (WLOG `C=Filt(U-mod)`); sandwich dichotomy TIGHT/SCAFF; R-A/R-B/R-C (single first firing, indecomposable non-split-projective quotient-end); S-a/S-b

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1105-collision-principal-case.md; archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1130-lemma-a-cover-reduction.md; archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1240-trace-pumping.md (pumping lemma + tors end); archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1330-squeeze-and-cbar.md; archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1420-sandwich-dichotomy.md; archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1510-final-reductions-and-assessment.md; archive/2026-07-11-structural-reset/agents/codex/2026-07-04-1800-lemma-a-fresh-assault.md (S-a/S-b)

Dependencies: none

### 34. Lemma A (full)

Status: **parked** (open); verified in 543,858 configurations, zero exceptions (AE-ex form, base-wide sweep — origin memo states "294 lattices"; archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0500-three-shadows.md calls the configurations A_n-based)

Statement: Lemma A (full): residue = exactly two five-line configurations — (T2) tight, sub-end multiplicity ≥2, normalized, quotient-end in U; (S1) scaffold quotient-end. Named wall: both splitting mechanisms exhausted; missing = injectivity-side/duality control

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1010-extreme-firing-lemmas.md (origin of the 543,858/0 verification); archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1510-final-reductions-and-assessment.md (exact configurations); archive/2026-07-11-structural-reset/agents/codex/2026-07-04-1800-lemma-a-fresh-assault.md (engine diagnosis); SKELETON §3

Dependencies: none

### 35. Lemma B (uniqueness)

Status: **parked** (open); verified in 53,689 instances, zero exceptions (with the `⊇ ex(C)∖{x}` condition; base-wide sweep, origin memo states "294 lattices"); containment condition essential (6,001 counterexamples without it, already in tors A2)

Statement: Lemma B (uniqueness): `𝒜_x` has a unique maximal member

Evidence:
- SKELETON §3; archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1010-extreme-firing-lemmas.md (53,689/0 verification WITH containment); archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0935-sp-proof-campaign.md (naive-version refutation, 6,001/53,689)

Dependencies: none

### 36. SP assembly from Lemmas A + B (given rows 29–31)

Status: proved/agent (conditional)

Statement: SP assembly from Lemmas A + B (given rows 29–31)

Evidence:
- SKELETON §4

Dependencies: td-interpolation:29, td-interpolation:30, td-interpolation:31, td-interpolation:34, td-interpolation:35

### 37. Three-shadows ports (any exact structure)

Status: proved/agent

Statement: Three-shadows ports (any exact structure): absorption + source-deletion (unipotent + Bühler cancellation); T2 reduction (k,d)→(k−1,d−1), WLOG middle x/y-copies defect-essential, irreducible heart = d=0 corner. (Prediction "Lemma A true via E-shadow extraction" is heuristic, not a claim)

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0500-three-shadows.md

Dependencies: none

### 38. Defect stratification

Status: verified-computationally (A2, A3 ×2, A4 ×4 — the JSON stores `blocking` tables for these seven only; k[x]/x³ has none)

Statement: Defect stratification: `C ∈ T_D` iff no minimal blocking wall-set ⊆ D; blocking antichains computed for the small base

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2208-exact-structure-interpolation.md F6; data/exact_structure_interpolation_small.json; results/exact_structure_interpolation_small.md (zigzag blocking table)

Dependencies: none

### 39. Theorem SE (support envelopes)

Status: proved/agent

Statement: Theorem SE (support envelopes): `SK(x,T) = {M : S_M(x) ⊆ T}` is a torsion class, hence in `T_D` for EVERY exact structure; support pumping: `x ∈ cl_D(U)` ⇒ `S_U(x) ⊇ hsupp(x)` (head support, finer than supp), uniformly in D; canonical D-stable avoiders `C ∩ SK(x,T)` for all D simultaneously. Limits (memo's own): multiplicity-blind within isotypic heads — **Lemma B does NOT follow**; no `T_D` fringe presentation. Supplies the head-support obligations on the (T2)/(S1) chains that row 37's frontier plan invokes

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-05-0900-support-envelopes.md §3; archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0500-three-shadows.md §5 (cites them as "the memo-148 support obligations")

Dependencies: td-interpolation:37
