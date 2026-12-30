# Durable claims: two-geometries

Status: deprecated compatibility catalog
Canonical successor: `../pretorsion-partner/CLAIMS.md`

On 2026-07-21 the owner migrated every mathematical claim in this catalog
to `pretorsion-partner`.  This file remains permanently so all historical
`two-geometries:*` citations resolve.  No new IDs or mathematical work are
recorded here.  Each entry points to its primary successor; the
2026-10-07 renumbering of `pretorsion-partner` is listed in
`../pretorsion-partner/notes/2026-10-07-080256-claim-catalog-curation.md`.
Statements, evidence statuses, and provenance are retained below for
compatibility.

## Canonical claim packages

Historical references to “ledger row `<ID>`” mean the claim with that stable ID in this catalog.

### 1. Foundations

Canonical successor: `qh-bridge:1` (convex geometries, extreme points), `qh-bridge:2` (Iyama), `qh-bridge:3` (Tsukamoto), `trace-top-peck:1` (copoints), `op-invariance:8` (bi-closed sets), `pretorsion-partner:70` (Auslander--Smalø formula), `pretorsion-partner:72` (supersolvability)

Status: proved/owner-checked for the convex-geometry/extreme-point and Iyama-rejective clauses (owner confirmed OC-01/OC-09 in `docs/OWNER-CHECKED-CLAIMS.md`, 2026-07-11); copoint/coatom clause independently verified: codex 2026-07-11 (Q11 audit); unverified for the other bundled clauses (OC-02 delegated; OC-03 split known-literature/delegate)

Statement: Foundations: L_Q, L_S convex geometries, extreme points = split projectives/injectives; bi-closed = ind mod(A/I), lattice = Ideals(A)^op (modular); AS formula Hom(X,tauY)=0 <=> Ext^1(Y,FacX)=0; Iyama rejective = quotient-closed; Tsukamoto chains <=> right-strongly QH; Armstrong SS <=> min-augmentation; June copoint theorem: copoints at x <-> coatoms of Lambda_x, count mu(x)

Evidence:
- TGI secs. 0,12; archive/2026-07-11-structural-reset/agents/quotient_convex_geometry_research_brief.html sec. 5.2; threads/result-audit/notes/2026-07-11-1638-q11-meet-irreducible-invariants-audit.md

Dependencies: none

### 2. QH-1: total order is a Fac-shelling of LQ iff its maximal suffix chain is a total right rejective chain of

Canonical successor: `qh-bridge:4`

Status: proved/agent; independently verified with exact Iyama/Tsukamoto source audit: codex 2026-07-11 (Q12 audit)

Statement: QH-1: total order is a Fac-shelling of L_Q iff its maximal suffix chain is a total right rejective chain of proj(Auslander algebra) iff the order is right-strongly QH; new step: automatic cosemisimplicity at one-point deletions. General total chains may skip indecomposables but refine to maximal ones. Owner verdict: translation-level

Evidence:
- codex/2026-07-03-1700-qh-shelling-theorem; TGI sec. 0; threads/result-audit/notes/2026-07-11-1655-q12-qh-bridge-audit.md

Dependencies: none

### 3. Meet theorem

Canonical successor: `qh-bridge:9`, `qh-bridge:10`

Status: proved/agent; representation-theoretic and unconditional arc/Catalan/SYT parts independently verified; strongly-QH enumeration conditional on TG2

Statement: **Meet theorem.** `A` is Nakayama iff the bi-closed sets form a convex geometry iff a full common word exists iff there are no mixed circuits iff every indecomposable is local and colocal. In Nakayama type the bi-closed sets are arc-poset down-sets; for linear `A_n` their count is Catalan and common words are staircase SYT. The Tsukamoto reproof includes coarse rejective chains, but reading hook-length-counted meet-words as both-sided strongly-QH orders remains conditional on TG2.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1900-mixed-circuit-theorem.md`; `threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md`

Dependencies: none

### 5. M1: sub-mixed circuit roots = non-uniform indecomposables; Fac-mixed roots = non-local ones; mumix =

Canonical successor: `pretorsion-partner:64`

Status: proved/agent; independently verified with minor proof repair: codex 2026-07-11 (Q9 audit — maximize K_i subject to already containing the other socle summands)

Statement: M1: sub-mixed circuit roots = non-uniform indecomposables; Fac-mixed roots = non-local ones; mu_mix = #non-uniform + #non-local measures distance from Nakayama

Evidence:
- codex/2026-07-03-2100-mixed-circuit-classification; tex thm:M1; threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md

Dependencies: none

### 6. "Sub-mixed root iff not right serial"

Canonical successor: `pretorsion-partner:64`

Status: refuted; independently verified: codex 2026-07-11 (Q9 audit) — D4-subspace quiver: right serial, non-uniform highest root (2;1,1,1); inline counterexample, no script

Statement: "Sub-mixed root iff not right serial"

Evidence:
- codex/2026-07-03-2200-interaction-theory sec. 2 (counterexample + withdrawal); codex/2026-07-03-2100-mixed-circuit-classification Cor. 2 (the withdrawn claim); TGI sec. 1; threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md

Dependencies: none

### 7. N not Fac-prime <=> irredundant junction exists <=> some circuit at N has >=2 stems; not-Fac-prime =>

Canonical successor: `pretorsion-partner:65`

Status: proved/agent; independently verified, including a field-independent proof for the displayed Jordan module: codex 2026-07-11 (Q9 audit)

Statement: N not Fac-prime <=> irredundant junction exists <=> some circuit at N has >=2 stems; not-Fac-prime => Fac-mixed root. CONVERSE REFUTED: the "4.5 module" over k(1->2, loop x)/(x^2) is a Fac-mixed root yet Fac-prime (all its mixed circuits redundant)

Evidence:
- TGI sec. 1 warning; archive/2026-07-11-structural-reset/agents/quotient_convex_geometry_research_brief.html secs. 4.3/4.5/5.3; data/loop_x2_trace_top.json; threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md

Dependencies: none

### 8. IMAGE PINCER (C q-closed, D sub-closed, disjoint => quotient of add C embedding in add D is 0) + SP-2 (Thm

Canonical successor: `pretorsion-partner:66`

Status: proved/agent; independently verified: codex 2026-07-11 (Q9 audit)

Statement: IMAGE PINCER (C q-closed, D sub-closed, disjoint => quotient of add C embedding in add D is 0) + SP-2 (Thm B): partitions ind A = C ⊔ D of that shape are automatically splitting torsion pairs; the C's = out-closed sets of the Hom-digraph; Spl(A) = ideal lattice of the Hom-SCC DAG

Evidence:
- codex/2026-07-04-0000-splitting-pairs-theorem; tex lem:pincer, thm:splitting; threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md

Dependencies: none

### 10. COMMUTATION

Canonical successor: `op-invariance:8`

Status: proved/agent; independently verified: codex 2026-07-11 (Q9 audit)

Statement: COMMUTATION: cl_Q cl_S = cl_S cl_Q = (X -> ind mod(A/ann X)), one round

Evidence:
- codex/2026-07-03-2200-interaction-theory; tex thm:commute; threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md

Dependencies: none

### 11. INTERACTION DIAMOND

Canonical successor: `pretorsion-partner:67`

Status: proved/agent; independently verified: codex 2026-07-11 (Q9 audit)

Statement: INTERACTION DIAMOND: operators generated by cl_Q, cl_S under composition + pointwise meet = exactly five: id < J < P,S < B

Evidence:
- codex/2026-07-04-0500-geometry-combinations; tex thm:diamond; threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md

Dependencies: none

### 12. T1 + relative co-Krein–Milman

Canonical successor: `pretorsion-partner:68`

Status: proved/agent; independently verified with minor scope repair: codex 2026-07-11 (Q9 audit — coex(C) is nonempty when C is nonempty; generation is vacuous for C=empty)

Statement: T1 + relative co-Krein–Milman: trace of a convex geometry on any subset is a convex geometry; coex(C) nonempty and Sub-cogenerates every q-closed C (ex-conjecture I1)

Evidence:
- codex/2026-07-04-0500-geometry-combinations; tex thm:coKM; threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md

Dependencies: none

### 13. JOIN GEOMETRY

Canonical successor: `pretorsion-partner:69`

Status: proved/agent; independently verified: codex 2026-07-11 (Q9 audit; acyclic means no cycle among distinct indecomposables)

Statement: JOIN GEOMETRY: closed sets = (Q-closed)∩(S-closed); top extremes = proj ∪ inj; join-words always exist. T4: bipartition words exist iff Hom-digraph acyclic, then = linear extensions of the Hom-preorder (count e(Hom-poset))

Evidence:
- codex/2026-07-04-0500-geometry-combinations; tex prop:join; threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md

Dependencies: none

### 14. AS PACKAGE (Thm D + thm

Canonical successor: `pretorsion-partner:70`

Status: proved/agent

Statement: AS PACKAGE (Thm D + thm:core-flow + thm:mixed): (i) q-closed C is a torsion class iff Hom(E_C, tau E_C)=0 (dual via tau^-); (ii) relative Ext-projectives P(C) always tau-rigid, tcore(C)=Fac(P(C)) torsion class inside C; extension tower stays q-closed, stabilizes at torsion closure, depth d(C)<=1 iff torsion, depth NOT bounded by Sub-side data (mod(A/rad): depth = Loewy length); (iii) Thm M: Ext^1(D,C)=0 <=> Hom(E_C,tauY)=0 ∀Y∈D <=> Hom(tau^- M,F_D)=0 ∀M∈C — only the Ext^1(Sub-side,Fac-side) orientation is cover-reducible

Evidence:
- codex/2026-07-04-0100-torsion-depth-and-tau; codex/2026-07-04-0300-AS-formula-harvest; codex/2026-07-04-0400-mixed-AS-formula

Dependencies: none

### 17. DUALITY NO-GO

Canonical successor: `pretorsion-partner:71`

Status: proved/agent (negative, counterexamples in memos)

Statement: DUALITY NO-GO: Hom-pairings collapse to tors/torf; tau-pairings leak (explicit A3 counterexamples); Ext-pairings round up to maximal rectangles (2 vs 5 on A2); tors/torf = the unique sharp antitone pairing

Evidence:
- codex/2026-07-03-2300-duality-interactions; codex/2026-07-04-0200-tau-hat-resolution; codex/2026-07-04-0400-mixed-AS-formula sec. 3 (the 2-vs-5 Ext calibration); TGI sec. 7

Dependencies: none

### 18. "Cover-based tau-hat = AIR torsion-free partner"

Canonical successor: `pretorsion-partner:71`

Status: refuted — AIR uses ALL Ext-projectives, not the min cover; A2, T = Fac P1: cover formula gives ∅, truth {S_2}

Statement: "Cover-based tau-hat = AIR torsion-free partner"

Evidence:
- codex/2026-07-04-0200-tau-hat-resolution sec. 0

Dependencies: none

### 19. SS CRITERION (Thm E(a), any finite convex geometry)

Canonical successor: `pretorsion-partner:72`

Status: proved/agent; independently verified with exact Armstrong input: codex 2026-07-11 (Q10 audit)

Statement: SS CRITERION (Thm E(a), any finite convex geometry): supersolvable <=> min-aug order exists <=> Gamma acyclic; min-aug orders = exactly topological orders of Gamma. (Pre-07-04 the criterion existed as computation only)

Evidence:
- codex/2026-07-04-0700-dependency-criterion-audit; codex/2026-07-04-0800-criterion-proved; tex thm:ss; threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md

Dependencies: none

### 20. THEOREM LM (Thm E(b))

Canonical successor: `pretorsion-partner:73`

Status: proved/agent; independently verified with scope repair: codex 2026-07-11 (Q10 audit)

Statement: THEOREM LM (Thm E(b)): closed w left-modular iff no circuit straddles w (root outside, a stem inside). Corollaries: LM elements = meet-subsemilattice; LM = junction-leak-free; SPLITTING PAIRS ARE LEFT-MODULAR (generalizes ORT's [IT] remark); dependency cycles obstruct an all-LM maximal chain (a globally LM-free rank is certified for the lollipop example, not proved in general)

Evidence:
- codex/2026-07-04-0900-LM-theorem; tex thm:LM; threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md

Dependencies: none

### 21. DICTIONARY

Canonical successor: `pretorsion-partner:74`

Status: proved/agent

Statement: DICTIONARY: circuit roots = non-projectives; Gamma_Q ⊆ TH(A) ⊆ Hom-digraph; every dependency cycle has a non-local root; TH(A) acyclic => SS (covers hereditary AND Nakayama; sufficiency only — lollipop is TH-cyclic yet non-SS, frontier strict); hierarchy notSS => fac-mixed circuits exist => not Nakayama, both gaps strict (recorded first-gap witness: zigzag A3, non-local M13 but SS)

Evidence:
- codex/2026-07-04-1000-gamma-dictionary; tex thm:dict

Dependencies: none

### 22. Lollipop Ar = kQ/(ax, x^r)

Canonical successor: `pretorsion-partner:75`

Status: verified-computationally: exact QPA/Sage r=2..12 ONLY (11 successful, 11/11 formula + parametrization; Peck via Greene–Kleitman for r>=3); r=3 non-SS also by direct 20-element LM-chain computation (8/20 LM elements, none at ranks 3–4)

Statement: Lollipop A_r = kQ/(ax, x^r): 2r+1 indecs, (r+1)(r+2) closed sets, rank poly [r+1]_q[r+2]_q; dependency cycles for every computed r>=3 (=> non-SS via row 19); Peck for every computed r

Evidence:
- results/lollipop_supersolvable_family.md; archive/2026-07-11-structural-reset/scripts/python/lollipop_supersolvable_family.py; codex/2026-06-09-0820-lollipop-nonsupersolvable-peck; codex/2026-07-04-0700-dependency-criterion-audit sec. 3 (LM-chain check)

Dependencies: two-geometries:19

### 23. CRIT + cones

Canonical successor: `pretorsion-partner:76`

Status: proved/agent

Statement: CRIT + cones: junction critical (Korte–Lovasz) iff each stem non-regenerated after root removal and hits the root's top irreducibly through its own top; via CCK: L_Q(A) = one open cone ∩ orthants, <= crc(A) facets (Nakayama: arc-poset Hasse edges)

Evidence:
- codex/2026-07-04-1200-critical-circuits-cones; tex prop:crit

Dependencies: none

### 24. TUTTE-1 + CHI-RIGIDITY (Thm F)

Canonical successor: `pretorsion-partner:77`

Status: proved/agent

Statement: TUTTE-1 + CHI-RIGIDITY (Thm F): any antimatroid: f(t,z) = Σ_{C closed} t^\|C\|(1+z)^(\|C\|-#ex C); L_Q: f(t,0) = rank poly, f(t,-1) = (1+t)^s, chi = λ^(n-s)(λ-1)^s ALWAYS — Mobius data sees only (n,s)

Evidence:
- codex/2026-07-04-1300-tutte-program; tex thm:tutte

Dependencies: none

### 25. W-1 FLIP CONNECTIVITY (Thm G)

Canonical successor: `qh-bridge:11`

Status: proved/agent

Statement: W-1 FLIP CONNECTIVITY (Thm G): basic words of any antimatroid connected under adjacent transpositions (<= n(n-1)/2); corollary: right-strongly-QH mutation graph connected (also Sub/meet/join words). Folklore-flagged, unfound in print

Evidence:
- codex/2026-07-04-1400-word-connectivity; tex prop:flip

Dependencies: none

### 26. BALANCE (closed axis)

Canonical successor: `pretorsion-partner:78`

Status: proved/agent (BAL-3 cdim step: verified-computationally r=3,4 only; structural all-r cdim proof sketched, unwritten — scoreboard says "mod the all-r cdim write-up")

Statement: BALANCE (closed axis): BAL-1 quiver sink => Eppstein 1/3–2/3 (simple projectives in no circuit); BAL-3 lollipops balanced (cdim 2 — computed r=3,4 only); rad^2-zero cyclic Nakayama (height 2); BAL-4 automorphism swapping two indecs => exact 1/2. Lollipop ground truth 33 words, simples 13/33, projectives 6/11

Evidence:
- codex/2026-07-04-1500-balanced-pairs; codex/2026-07-04-1600-balance-corrections-lollipop; codex/2026-07-04-1700-balance-closeout

Dependencies: none

### 27. BAL-2 / "cyclic arc posets are 2-dimensional"

Canonical successor: `pretorsion-partner:78`

Status: refuted — cyclic 3-vertex rad^2-zero algebra gives the 3-crown (dim 3)

Statement: BAL-2 / "cyclic arc posets are 2-dimensional"

Evidence:
- codex/2026-07-04-1600-balance-corrections-lollipop

Dependencies: none

### 28. QUOTIENT THEOREM (Thm H a,b,d)

Canonical successor: `pretorsion-partner:79`

Status: proved/agent; independently verified: codex 2026-07-11 (Q10 audit)

Statement: QUOTIENT THEOREM (Thm H a,b,d): all x-labelled covers generate the same congruence; every congruence = kernel of restriction to E∖A, A stable; Con(L) ≅ stable subsets; L/theta = trace geometry — quotients of convex geometries are convex geometries

Evidence:
- codex/2026-07-04-2300-congruence-discovery; codex/2026-07-05-0000-quotient-theorem; tex thm:quotient; threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md

Dependencies: none

### 29. FORCING THEOREM (Thm H c)

Canonical successor: `pretorsion-partner:80`

Status: proved/agent; independently verified: codex 2026-07-11 (Q10 audit)

Statement: FORCING THEOREM (Thm H c): deletion kernels additive; a⊢₁z = circuit + isolation condition; stable = ⊢₁-closed; Con = downsets of the forcing preorder; junction purity (singletons never force); forcing ⊊ Gamma_Q, gap = isolation

Evidence:
- codex/2026-07-05-0100-forcing-theorem-complete; tex thm:forcing; threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md

Dependencies: none

### 30. "Junction-stem => forcing" (thetax >= thetar iff x stems a junction at r)

Canonical successor: `pretorsion-partner:80`

Status: refuted — 24/485 over-predictions, all isolation failures via parallel circuits

Statement: "Junction-stem => forcing" (theta_x >= theta_r iff x stems a junction at r)

Evidence:
- codex/2026-07-04-2300-congruence-discovery sec. 2

Dependencies: none

### 31. BOOLEAN DICHOTOMY (Thm I)

Canonical successor: `pretorsion-partner:82`

Status: proved/agent; independently verified: codex 2026-07-11 (Q10 audit)

Statement: BOOLEAN DICHOTOMY (Thm I): Con Boolean <=> distributive <=> no junctions; every junction forces. Second one-step proof via CF

Evidence:
- codex/2026-07-05-0200-updegree-boolean-dichotomy; codex/2026-07-05-1000-forcing-closed-form; tex thm:dichotomy; threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md

Dependencies: none

### 32. FRINGE PACKAGE

Canonical successor: `pretorsion-partner:83`

Status: proved/agent

Statement: FRINGE PACKAGE: every upper cover adds one point; module criterion for O(C) (cone boundary dM ⊆ C + no junction fires); per-label balance {C: M∈O(C)} ≅ {D: M∈ex(D)}; C = cl(ex C). Correction absorbed: dM = ind Fac(add M)∖{M} (M-POWERS, not one copy)

Evidence:
- codex/2026-07-05-0200-updegree-boolean-dichotomy; tex prop:fringe

Dependencies: none

### 33. INVARIANTS (Thm J)

Canonical successor: `pretorsion-partner:84`

Status: proved/agent; independently verified with two minor repairs: codex 2026-07-11 (Q11 audit)

Statement: INVARIANTS (Thm J): Helly = s (Helly-independent <=> pairwise disjoint top supports); Radon = s+1; Caratheodory = max(1, maximum circuit-stem size) (=1 iff distributive); independence number alpha = max down-degree; cdim = copoint-poset width (Edelman–Saks)

Evidence:
- codex/2026-07-05-0300-invariants-package; tex thm:helly, thm:radon; threads/result-audit/notes/2026-07-11-1638-q11-meet-irreducible-invariants-audit.md

Dependencies: none

### 34. "alpha(LQ(A)) = Helly number"

Canonical successor: `pretorsion-partner:84`

Status: refuted — D4-subspace: six-module free family, alpha >= 6 > s = 4

Statement: "alpha(L_Q(A)) = Helly number"

Evidence:
- codex/2026-07-05-0300-invariants-package

Dependencies: none

### 35. LEMMA SC (no circuit stem lies in cl({root})) + CJR/CJC

Canonical successor: `pretorsion-partner:85`

Status: mixed audit provenance: SC/CJR/SD-join independently verified by codex 2026-07-11 (Q10 audit); CJC/flag clause remains proved/agent but was outside Q10

Statement: LEMMA SC (no circuit stem lies in cl({root})) + CJR/CJC: every closed set has a canonical join representation = cones of its extreme points (L_Q: cones of split projectives); every convex geometry is SD-join; canonical join complex ≅ independence complex, flag iff every junction has an echo

Evidence:
- codex/2026-07-05-0600-cjr-sd-dichotomy; threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md

Dependencies: none

### 37. SD DICHOTOMY

Canonical successor: `pretorsion-partner:86`

Status: proved/agent; independently verified: codex 2026-07-11 (Q10 audit)

Statement: SD DICHOTOMY: meet-SD <=> SD <=> distributive; canonical MEET representations exist iff distributive

Evidence:
- codex/2026-07-05-0600-cjr-sd-dichotomy; threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md

Dependencies: none

### 38. KAPPA BUNDLE + exclusion covers

Canonical successor: `pretorsion-partner:87`

Status: punctured-cone, MI-fiber, and copoint-count clauses independently verified: codex 2026-07-11 (Q11 audit); exclusion-cover/minimal-representation clauses remain proved/agent from the original note

Statement: KAPPA BUNDLE + exclusion covers: every copoint at x contains punctured cone cl(x)∖{x}; MI(L) = ⊔_x Cop(x) with \|Cop(x)\| = mu(x); minimal meet representations = minimal covers of the exclusion hypergraph on O(C); meet side genuinely non-canonical (one-junction example: 3 distinct minimal reps)

Evidence:
- codex/2026-07-05-0700-copoint-bundle; threads/result-audit/notes/2026-07-11-1638-q11-meet-irreducible-invariants-audit.md

Dependencies: none

### 39. THEOREM MI + FP

Canonical successor: `pretorsion-partner:88`

Status: proved/agent; independently verified: codex 2026-07-11 (Q11 audit)

Statement: THEOREM MI + FP: meet-irreducibles of L_Q(A) = trace-bounded classes K(x,H) = {M: tau_M(x) <= H}, H coatom of Lambda_x, = kernel classes of Hom(-,pi) (simples: object-perps, torsion classes; non-simples: map-perps only); canonical fringe presentation C = ∩_{x∈O(C)} K(x, tau_C(x)) — genuinely representation-theoretic (abstract analogue not closed); factor at x droppable iff x contributes to another fringe top over C

Evidence:
- codex/2026-07-05-0800-mi-characterization; codex/2026-07-05-0900-support-envelopes; codex/2026-07-05-1800-audit-and-reconstruction; archive/2026-07-11-structural-reset/scripts/python/audit_and_reconstruction.py; threads/result-audit/notes/2026-07-11-1638-q11-meet-irreducible-invariants-audit.md

Dependencies: none

### 41. THEOREM SE

Canonical successor: `pretorsion-partner:89`

Status: proved/agent (machine-verified on zigzag)

Statement: THEOREM SE: support envelopes SK(x,T) are torsion classes, hence in T_E for EVERY exact structure; support pumping: x ∈ cl_E(U) forces S_U(x) ⊇ hsupp(x). Limit: multiplicity-blind (SP Lemma B does NOT follow)

Evidence:
- codex/2026-07-05-0900-support-envelopes; codex/2026-07-05-1800-audit-and-reconstruction

Dependencies: none

### 42. FORCING CLOSED FORM

Canonical successor: `pretorsion-partner:81`

Status: proved/agent; independently verified: codex 2026-07-11 (Q10 audit)

Statement: FORCING CLOSED FORM: min launchpad of a = cone boundary da; a⊢₁z <=> some circuit (T,z), a∈T, z ∉ cl((T∖a) ∪ da) — Con computable from circuits + cones (L_Q: from trace-top data). CRIT-FORCE: critical junctions force at every stem

Evidence:
- codex/2026-07-05-1000-forcing-closed-form; threads/result-audit/notes/2026-07-11-1620-q10-convex-structure-audit.md

Dependencies: none

### 43. Paper main.tex (Thms A–J, 14pp, compiles, red TODO citations)

Canonical successor: none (frozen paper memo; owner direction in `../pretorsion-partner/LEDGER.md`)

Status: parked (owner directive 2026-07-05)

Statement: Paper main.tex (Thms A–J, 14pp, compiles, red TODO citations): FROZEN as structured memo; owner: lacks background/examples/figures, style hides math; do NOT fix now. Agent grades: A/E/H/I strong, C/J/F solid, B/D/G demote

Evidence:
- codex/2026-07-05-0500-owner-paper-feedback; codex/2026-07-05-0400-honest-assessment

Dependencies: none
