# Durable claims: qh-bridge

## Canonical claim packages

Historical references to “ledger row `<ID>`” mean the claim with that stable ID in this catalog.

### 1. LQ(A) (and dually LS(A)) is a finite convex geometry; extreme points of C in LQ are the split projectives

Status: proved/owner-checked (owner confirmed OC-01 in `docs/OWNER-CHECKED-CLAIMS.md`, 2026-07-11)

Statement: L_Q(A) (and dually L_S(A)) is a finite convex geometry; extreme points of C in L_Q are the split projectives ex(C) (minimal Fac-cover, Auslander–Smalo). Project starting point, not a new result.

Evidence:
- archive/2026-07-11-structural-reset/agents/html.html Sec. 1; archive/2026-07-11-structural-reset/agents/two_geometry_interaction.html header + Sec. 12

Dependencies: none

### 2. Pointwise bridge

Status: proved/owner-checked (owner confirmed OC-09 in `docs/OWNER-CHECKED-CLAIMS.md`, 2026-07-11); independently reproved/agent (trace argument)

Statement: Pointwise bridge: C subset of ind A is quotient-closed iff add C is right rejective in add G = mod A (= proj Gamma).

Evidence:
- references/items/papers/iyama-rejective-subcategories/source/; attribution ledger in archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1700-qh-shelling-theorem.md; independent trace-argument proof in archive/2026-07-11-structural-reset/agents/html.html Sec. 4 and archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1600-qh-bridge-thread.md (Theorem B1(i))

Dependencies: none

### 3. Tsukamoto

Status: exact-source verified for the total-chain/heredity-chain/right-strongly-QH input used by QH-1: codex 2026-07-11 (Q12 audit); the other bundled clauses remain outside that verdict; proved/agent for the Nakayama criterion only

Statement: Tsukamoto: total right rejective chains <-> right-strongly heredity chains <-> right-strongly QH structures; gldim <= 2 implies right-strongly QH; the Auslander algebra is (two-sided) strongly QH iff A is Nakayama.

Evidence:
- references/items/papers/tsukamoto-strongly-qh-algebras-and-rejective-subcategories/source/; reproof in archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1900-mixed-circuit-theorem.md; archive/2026-07-11-structural-reset/agents/two_geometry_interaction.html Sec. 1; threads/result-audit/notes/2026-07-11-1655-q12-qh-bridge-audit.md

Dependencies: none

### 4. THEOREM QH-1 (main bridge; closes T1 and T4)

Status: proved/agent; independently verified with one wording repair and exact Iyama/Tsukamoto source audit: codex 2026-07-11 (Q12 audit)

Statement: THEOREM QH-1 (main bridge; closes T1 and T4): for a total order omega on ind A, TFAE: (i) omega is a Fac-shelling; (ii) the associated maximal suffix chain add C_1 > ... > add C_{N+1} = 0 is a total right rejective chain of proj Gamma; (iii) the idempotent-ideal chain is right-strongly heredity; (iv) (Gamma, <=_omega) is right-strongly QH. Only non-formal new step: AUTOMATIC COSEMISIMPLICITY at one-point deletions (a radical endomorphism of M factors through its image, a shorter quotient, hence through the suffix). Standard modules Delta_i as in Conventions, pd <= 1. A general total right rejective chain may skip several indecomposables, but can be refined to such a maximal Fac-shelling chain.

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1700-qh-shelling-theorem.md; write-up in archive/2026-07-11-structural-reset/paper/two-geometries/main.tex (bridge theorem ~line 363); archive/2026-07-11-structural-reset/agents/two_geometry_interaction.html Sec. 0; threads/result-audit/notes/2026-07-11-1655-q12-qh-bridge-audit.md

Dependencies: none

### 5. QH-2 counting (T2)

Status: proved/agent

Statement: QH-2 counting (T2): #{total orders <= with (Gamma, <=) right-strongly QH} = #{maximal chains of L_Q(A)} = #{basic words of the antimatroid}. Nakayama A with c_i indecomposables of top S_i: the multinomial (N; c_1, ..., c_n). Sanity, hand-checked: A = k[x]/x^2 has exactly one such order (delete P first) among the two total orders on its 5-dim Auslander algebra. (The T5 companion count for kA_2's L_Q maximal chains was never recorded before closure.)

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1700-qh-shelling-theorem.md (Corollary QH-2)

Dependencies: none

### 6. QH-3 branching

Status: proved/agent

Statement: QH-3 branching: at stage C_i the available next deletions are exactly the split projectives ex(C_i); the tree of shelling-induced right-strongly QH structures has fan-out #ex(C_i) at every node (owner's extreme-point/down-degree theorem + QH-1).

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1700-qh-shelling-theorem.md (Corollary QH-3)

Dependencies: none

### 7. QH-4 extension and exchange

Status: proved/agent

Statement: QH-4 extension and exchange: every right rejective subcategory of proj Gamma extends to a total right rejective chain (shell down by split projectives); antimatroid exchange holds between partial heredity deletion sequences (a shorter one can be augmented by a letter of a longer one).

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1700-qh-shelling-theorem.md (Corollary QH-4); archive/2026-07-11-structural-reset/agents/html.html Sec. 8.1/8.3

Dependencies: none

### 8. QH-5 left-side dual

Status: proved/agent

Statement: QH-5 left-side dual: left rejective in mod A = closed under submodules (Iyama, dual), so left-strongly QH total orders on Gamma = shellings of L_S(A). Tsukamoto's "Auslander algebra strongly QH iff A Nakayama" is equivalent to: THE FAC- AND SUB-ANTIMATROIDS SHARE A BASIC WORD IFF A IS NAKAYAMA. (The same-day careful source records this statement-level equivalence "modulo the both-sided chain audit" TG2 — archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1800-two-geometry-interaction.md; see the row-10 caveat.)

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1700-qh-shelling-theorem.md (Corollary QH-5); archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1800-two-geometry-interaction.md (TG2 caveat)

Dependencies: qh-bridge:10

### 9. Mixed-circuit theorem (proves the combinatorial restatement in row 8)

Status: proved/agent; representation-theoretic equivalence independently verified: codex 2026-07-11 (Q9 audit); QH/Tsukamoto translation not included in that verdict

Statement: Mixed-circuit theorem (proves the combinatorial restatement in row 8): for rep-finite artin A, TFAE: A Nakayama; the meet of the two convex geometries is a convex geometry; a full common word exists; A has no mixed circuits. Coarse rejective chains handled (cosemisimplicity factors the radical embedding through the sub-closed lower layer), giving the independent one-page reproof of Tsukamoto's Nakayama theorem cited in row 3.

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1900-mixed-circuit-theorem.md; archive/2026-07-11-structural-reset/agents/codex/2026-07-03-2000-ideal-lattice-meet-cg.md; threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md; archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1800-two-geometry-interaction.md (the 5/5 verification record: "Verified 5/5", artifacts inline in the 3 July transcript); archive/2026-07-11-structural-reset/agents/two_geometry_interaction.html Sec. 1 + Sec. 12 ("meet-CG 5/5")

Dependencies: qh-bridge:3, qh-bridge:8

### 10. Nakayama enumeration

Status: proved/agent; unconditional arc/Catalan/SYT package independently verified; strongly-QH reading conditional on TG2

Statement: **Nakayama enumeration.** Bi-closed classes are down-sets of the arc poset, and common meet-words are its linear extensions. For linear `kA_n`, the class count is `Catalan(n+1)` and common words are staircase SYT (counts `2,16,768` for `n=2,3,4`). Reading these words as both-sided strongly-QH total orders remains conditional on the unperformed TG2 fine-chain audit.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-2000-ideal-lattice-meet-cg.md`; `threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md`

Dependencies: none

### 11. Mutation connectivity

Status: proved/agent

Statement: **Mutation connectivity.** Basic words of any antimatroid are connected by adjacent transpositions with diameter at most `n(n-1)/2`; via QH-1, right-strongly-QH orders on the Auslander algebra have a connected mutation graph, and likewise for Sub-side and join words. The result remains folklore-flagged: final learning-space/KLS and Goto comparisons are undone. Nakayama both-sided wording inherits row 10's TG2 condition.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-1400-word-connectivity.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-1500-balanced-pairs.md`

Dependencies: qh-bridge:10

### 12. Dynkin positioning

Status: unverified for the literature identification (exact source audit pending); proved/agent for the QH-1 reading

Statement: Dynkin positioning: for Dynkin hereditary kQ, the deletion antimatroid of L_Q(kQ) IS Armstrong's supersolvable sorting antimatroid of the c-sorting word of w_0 — this identification is ORT's own published Section 13 (their motivation), NOT a new result. New reading via QH-1: right-strongly QH structures of Dynkin Auslander algebras are enumerated by Coxeter sorting-word combinatorics.

Evidence:
- references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/; references/items/papers/armstrong-the-sorting-order-on-a-coxeter-group/source/; attribution correction in archive/2026-07-11-structural-reset/agents/codex/2026-07-04-0600-sorting-antimatroid-bridge.md; archive/2026-07-11-structural-reset/agents/codex/CODEX.md entry 114

Dependencies: none

### 13. Dictionary translations under QH-1 (handoff Sec. 8.5/8.6)

Status: proved/agent (immediate translations, no independent content beyond QH-1)

Statement: Dictionary translations under QH-1 (handoff Sec. 8.5/8.6): convex dimension of L_Q(A) = minimum number of total right-strongly heredity chains needed to recover all right rejective subcategories of proj Gamma by intersections; rank polynomial R_A(q) = enumerator of right rejective subcategories by number of indecomposable projective supports (so bottom-heaviness becomes a homological enumerative statement).

Evidence:
- archive/2026-07-11-structural-reset/agents/html.html Sec. 8; archive/2026-07-11-structural-reset/paper/two-geometries/main.tex (~line 1146); archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1600-qh-bridge-thread.md

Dependencies: none

### 14. T6 projective-injective visibility

Status: open

Statement: T6 projective-injective visibility: Hom_Gamma(I_Gamma, Delta_i) = M_i/T_i where I_Gamma = Hom_A(G, A), hence "T_i -> M_i proper iff Hom_Gamma(I_Gamma, Delta_i) != 0". Tagged PROVED/SOLID in the rescued handoff, but no proof was ever written in the repo; memos 99/100 kept it as an open target ("short proof expected via the Auslander functor") and the thread closed first. Treat as unproved.

Evidence:
- archive/2026-07-11-structural-reset/agents/html.html Sec. 5; archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1600-qh-bridge-thread.md (T6); archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1700-qh-shelling-theorem.md (queued, never done)

Dependencies: none

### 15. Relative/exact-structure extension of the bridge, naive form

Status: refuted

Statement: Relative/exact-structure extension of the bridge, naive form: "deflation-closed = right rejective" and any cross-cube reading "word in the E_D-geometries <=> some fixed algebra is sQH". REFUTED/RESCOPED (owner correction, accepted): the identification holds only in QUASI-ABELIAN cases (torsion and torsion-free classes with induced structures); rejectivity is exact-structure-independent while bi-closedness is not; decisive argument: End(+ind A) is the SAME Auslander algebra for every D in the deformation cube E_D, so no such statement can vary across the cube. All sQH phrasing of the Theorem-W memos (CODEX.md entries 155-160 = archive/2026-07-11-structural-reset/agents/codex/2026-07-05-2000-cambrian-program.md through archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0300-counterexample.md; pre-fork numbering) rescoped to torsion(-free) classes. Argument-level refutation; no compute certificate exists.

Evidence:
- archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0700-owner-corrections-w.md; archive/2026-07-11-structural-reset/agents/codex/CODEX.md entry 162

Dependencies: none
