# Durable claims: faithful-coefficient

## Canonical claim packages

For equality of the entire faithful profiles, including FL1, see
[op-invariance:31](../op-invariance/CLAIMS.md#31-quotientsubmodule-equidistribution).

### 1. Faithful normal form

Status: proved/agent (independently verified, Q3 pass)

Statement: Faithful normal form: a quotient-closed `C` is faithful (`ann C=0`) iff it contains all injectives; a submodule-closed `D` is faithful iff it contains all projectives.  Faithful strata are the principal filters above `cl_Q(inj)` and `cl_S(proj)`.  This thread is the primary home; `op-invariance:8` records the localization package.

Evidence:
- `threads/result-audit/notes/2026-07-11-1408-q3-localization-faithful-audit.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-0800-faithful-normal-form.md`; `paper/op_invariance/op_theorem.tex` (Lemma faithful)

Dependencies: op-invariance:8

### 2. Localization

Status: proved/agent (Q3 pass; equivalent-strength reduction)

Statement: Localization: bi-closure/annihilator-refined OP for `A` <=> OP for every quotient `A/I`; hence OP for all rep-finite algebras <=> the faithful identity `F_Q(B;q)=F_S(B;q)` for all rep-finite `B`. Cross-link: op-invariance thread. Independently verified: codex 2026-07-11

Evidence:
- `threads/result-audit/notes/2026-07-11-1408-q3-localization-faithful-audit.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-0700-localization-theorem.md`; paper thm:localization

Dependencies: none

### 3. Ringel core cardinality

Status: proved/literature (exact source/scope audit: codex 2026-07-11)

Statement: For every Artin algebra, the isomorphism classes of indecomposable
torsionless modules `K_S(A)` and indecomposable factor modules of injectives
`K_Q(A)` have the same cardinality.  Ringel's Theorem 1 and Corollary 1 give
the torsionless left/right correspondence, and Artin duality identifies the
right-module side with factor modules of injectives.  In the
torsionless-finite case, in particular for representation-finite algebras,
the exact finite count is Corollary 5 of his WS 2007/8 note.

Evidence:
- `threads/result-audit/notes/2026-07-11-1415-q4-hereditary-schubert-audit.md`; `references/items/papers/ringel-torsionless-modules/source/torsionless.txt`; `archive/2026-07-11-structural-reset/agents/chatgpt-briefing-addendum-2026-07-10.md`

Dependencies: none.

### 4. Pointwise tau-bijection for the minimal cells

Status: refuted (witnesses: lollipop, commutative square, crossing; no standalone certificate file)

Statement: Pointwise tau-bijection for the minimal cells: tau maps torsionless-nonprojectives to a set of the right SIZE but NOT equal to `Fac(inj)`-noninjectives.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-0800-faithful-normal-form.md`; `archive/2026-07-11-structural-reset/agents/chatgpt-status-briefing-2026-07-10.md` item 4.5

Dependencies: none

### 5. One-inverse Green deletion test

Status: proved/agent

Statement: **One-inverse Green deletion test.** For a Q-closed core with complement `D`, `G=Phi[D,D]^{-1}`, and `u^T=alpha_D^T G`, adjoining `x` is Q-closed iff `G_xx u_j-u_xG_xj>0` for all `j!=x`; the S-side is the column-dual formula using `v=G beta_D`.  Jacobi/Schur-complement identities prove all deleted minors nonsingular.  At the faithful core these exact inequalities count FL1 and retain all direct-sum trace/joint-kernel data.

Evidence:
- `2026-07-13-0155-codex-extreme-faithful-coefficients-and-green-deletion.md`

Dependencies: none

### 6. Pointwise Green signatures fail to match


Status: refuted; verified-computationally on exactly the five stated controls over `GF(2)`

Statement: The pointwise signature consisting of a Green diagonal, wall defect, failure count, minimum deletion margin, and addability is not transported Q-to-S: it fails on the `A_3` fork, hereditary `D_4`, and lollipop, although all 64 individual deletion predictions pass across five controls.  This refutes only the pointwise matching, not the aggregate row/column count or FL1.

Evidence:
- `2026-07-13-0155-codex-extreme-faithful-coefficients-and-green-deletion.md`; paired `faithful_green_deletion_probe` artifacts

Dependencies: none

### 7. Trace/reject reduction

Status: proved/agent

Statement: Trace/reject reduction: `Tr_{K_Q}(X) = Tr_I(X)` and `r_{K_S}(X) = r_P(X)` (I, P = additive injective/projective generators); hence `M in O_Q(K_Q)` iff `Tr_I(Y) + Tr_M(Y) != Y` for every indecomposable `Y notin K_Q u {M}`, and dually. This trace/joint-kernel test is CANONICAL.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2119-faithful-first-layer.md`

Dependencies: none

### 8. Auslander one-vertex nonseparation

Status: proved/agent

Statement: Auslander one-vertex nonseparation: `x in O_Q(K_Q)` iff `p B_Q(x) e_y != 0` for all `y in X_Q - {x}` (`B_Q(x) = B_Q/B_Q e_x B_Q`), dually on the S-side; FL1 = equality of the numbers of non-separating vertices of `B_Q` and `B_S`.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2119-faithful-first-layer.md`

Dependencies: none

### 9. Relative isomorphism

Status: refuted

Statement: Relative isomorphism: the relative convex geometries on `X_Q = ind - K_Q` and `X_S = ind - K_S` are isomorphic. Holds 5/6 on the zoo but FAILS for hereditary D4 3-subspace star (singleton-closure signature multisets `{1x7,5}` vs `{1x7,4}`, profiles still equal); D4's relative pair = minimal toy of the conjecture (8 points, 104 closed sets/side).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-relative-geometries.md`; signatures re-recorded in `results/faithful_second_coefficient_qpa.md` and `data/faithful_second_coefficient_qpa.json`; `experiments/faithful-coefficient/faithful_second_coefficient_qpa.py`

Dependencies: none

### 10. Cone-boundary formula

Status: refuted

Statement: Cone-boundary formula: `f^1` = number of outsiders M whose absolute cone boundary lies in the core. FAILS: lollipop has 3 Q-side candidates but only 2 addable (mixed trace completion with the core generates a second outsider).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2119-faithful-first-layer.md`; `data/faithful_second_coefficient_qpa.json`; `experiments/faithful-coefficient/faithful_second_coefficient_qpa.py`

Dependencies: none

### 11. Raw AR-defect dimension formula

Status: refuted

Statement: Raw AR-defect dimension formula: addability of X detected by `dim Ext^1(tau^- X, A)`. FAILS: opposite lollipop has an addable and a non-addable point both with defect 2.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2119-faithful-first-layer.md`; `data/faithful_second_coefficient_qpa.json`; `experiments/faithful-coefficient/faithful_second_coefficient_qpa.py`

Dependencies: none

### 12. Induced-AR-sink formula

Status: refuted

Statement: Induced-AR-sink formula: `O(K)` = sinks of the AR quiver induced on the complement. FAILS: D4, loop-two-exits, star-tail (a module with an outgoing AR arrow can stay addable when the target mesh has several surviving predecessors).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2119-faithful-first-layer.md`; `data/faithful_second_coefficient_qpa.json`; `experiments/faithful-coefficient/faithful_second_coefficient_qpa.py`

Dependencies: none

### 13. Immediate singleton mesh-boundary formula. FAILS

Status: refuted

Statement: Immediate singleton mesh-boundary formula. FAILS: commutative square and bowtie (effective dependencies run through longer trace paths / junctions).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2119-faithful-first-layer.md`; `data/faithful_second_coefficient_qpa.json`; `experiments/faithful-coefficient/faithful_second_coefficient_qpa.py`

Dependencies: none

### 14. Ringel-lift refinement

Status: refuted (no standalone certificate file)

Statement: Ringel-lift refinement: the joint distribution `(|C|, dim Ext^1_Gamma(B_C, Gamma))` over closed sets is op-invariant. FAILS: A3-zigzag and lollipop (memo asserts explicit diffs; the diffs themselves and the QPA defect tables were session-only — no repo certificate file or script exists). (Defect formula at N: `hom(t_C G,N) - hom(G,N) + hom(G/t_C G,N)` — proved/agent as a formula.)

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-ringel-lift.md`

Dependencies: none

### 15. Over algebraically closed k, hereditary faithful identity

Status: proved/agent (Q4 pass with minor repair; ORT exact-source audited)

Statement: Over algebraically closed `k`, hereditary faithful identity: `F_Q(A;q) = F_S(A;q)` for every hereditary Dynkin algebra, any orientation (= top cell of the hereditary localization tower). Proof: injective slots = last letter-occurrences; deletion leaves `supp_c(c^{-1}w_0)`; faithful stratum = Bruhat ideal below `c^{-1}w_0` (row 16); `c(op) = c^{-1}`; inversion + `w_0`-conjugation. Independently verified: codex 2026-07-11. In paper as thm:hereditaryfaithful. Cross-link: PRIMARY development in the op-invariance thread; here hereditary cases are FL1 controls

Evidence:
- `threads/result-audit/notes/2026-07-11-1415-q4-hereditary-schubert-audit.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-11-hereditary-faithful-proved.md`; lemmas L1-L3 in `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-hereditary-faithful.md` (L4 is not part of this proof chain — see row 18); `paper/op_invariance/op_theorem.tex`

Dependencies: faithful-coefficient:16, faithful-coefficient:18

### 16. Key Coxeter lemma (any Coxeter system, any Coxeter word c)

Status: proved/agent (Q4 pass)

Statement: Key Coxeter lemma (any Coxeter system, any Coxeter word c): for c-sortable `v`, `{w : supp_c(w) subseteq supp_c(v)} = [e,v]_Bruhat`. Proof by lifting property, nestedness, and parabolic exclusion. Independently verified: codex 2026-07-11. NOT contained in Armstrong-Hersh arXiv:0909.2828 or Muehle arXiv:1407.7507 (checked); implies Armstrong's announced sortable-coincidence statement

Evidence:
- `threads/result-audit/notes/2026-07-11-1415-q4-hereditary-schubert-audit.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-11-hereditary-faithful-proved.md`; literature check in `archive/2026-07-11-structural-reset/agents/codex/2026-07-11-schubert-faithful-geometry.md` sec. 6

Dependencies: none

### 17. Over algebraically closed k, sincere identity for hereditary Dynkin algebras (idempotent cells of the tower):

Status: proved/agent (Q4 pass with minor repair; ORT exact-source audited)

Statement: Over algebraically closed `k`, sincere identity for hereditary Dynkin algebras (idempotent cells of the tower): support-stratified counts agree, via inclusion-exclusion over vertex subsets + ORT. Argument due to the owner; note faithful is STRICTLY finer than sincere (`{S1,S2}` over kA2 is sincere, not faithful). Independently verified: codex 2026-07-11. In paper as prop:sincere

Evidence:
- `threads/result-audit/notes/2026-07-11-1415-q4-hereditary-schubert-audit.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-hereditary-faithful.md` (addendum); `paper/op_invariance/op_theorem.tex`

Dependencies: none

### 18. Linear descent

Status: proved/agent, no independent audit or owner check

Statement: For linearly oriented `A_j` over any field, `j>=2`, the faithful relative quotient geometry is isomorphic to the quotient geometry of the linearly oriented `A_(j-1)`. The dual statement holds for submodules.

Evidence:
- [Proof](notes/2026-12-31-184347-one-word-for-both-faithful-boundaries.md)

Dependencies: none

### 19. Over algebraically closed k, Schubert dictionary + type-A smoothness classification

Status: proved/agent (Q4 pass with minor repair)

Statement: Over algebraically closed `k`, Schubert dictionary + type-A smoothness classification: faithful profile of hereditary Dynkin = reversed Poincare polynomial of `X(c^{-1}w_0)` (up to `q^rank`); for `A_m` the faithful stratum is rank-symmetric iff the edge-bit string has at most 2 runs. Exact Schubert inputs and pattern proof independently verified: codex 2026-07-11. Cross-link: op-invariance thread

Evidence:
- `threads/result-audit/notes/2026-07-11-1415-q4-hereditary-schubert-audit.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-11-schubert-faithful-geometry.md` secs. 1-2; in paper as prop:schubertdict, lem:coxline, thm:smoothclass, `paper/op_invariance/op_theorem.tex`

Dependencies: none

### 20. Over algebraically closed k, type-A 2-run product formula

Status: proved/agent (Q4 pass with minor repair)

Statement: Over algebraically closed `k`, type-A 2-run product formula: for runs `(a,b)`, `a+b=m-1`, `F(r;q) = q^m [a+1]_q [b+1]_q [m-1]_q!`, so the faithful count is `(m-1)!(a+1)(b+1)` (linear case `m!`). Proof by double parabolic peel and the Richmond--Slofstra BP criterion. Independently verified: codex 2026-07-11. Minor paper repair: the displayed general permutation assumes `b>0`; the separate linear case is correct

Evidence:
- `threads/result-audit/notes/2026-07-11-1415-q4-hereditary-schubert-audit.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-11-schubert-faithful-geometry.md` sec. 3; in paper as thm:productfaithful, `paper/op_invariance/op_theorem.tex`

Dependencies: none

### 21. Faithful symmetry and the flow product in types D and E

Status: proved/agent, no independent audit or owner check

Statement: Over an algebraically closed field, a hereditary Dynkin algebra of type `D_n`, `n>=5`, has a symmetric faithful profile exactly when all edges point toward the long endpoint or all point away. For `D_4` allow any distinguished leaf. In these cases `F_Q=F_S=q^n [n−1]_q^2 product_(i=1)^(n−2) [2i]_q`. No orientation of `E_6,E_7,E_8` has a symmetric faithful profile. These criteria also classify smoothness of the associated Schubert varieties.

Evidence:
- [Proof](notes/2026-12-31-184124-faithful-symmetry-in-types-d-and-e.md)

Dependencies: faithful-coefficient:15, faithful-coefficient:19

### 22. The exp/log bridge (OEIS A111537)

Status: proved/agent (Q5 pass with minor repair)

Statement: The exp/log bridge (OEIS A111537): `log(sum_{n>=0}(n+1)!x^n)=sum_{n>=1}phi_{n+2}x^n/n`, `phi_M=# {u>=c_bip in S_M}`; over algebraically closed `k`, this is the faithful quotient-closed count of bipartite `A_{M-1}`. Proof: bottom-run renewal + final written Fulton-essential-set/first-failure renewal; the superseded scan encoding is not used. Independently verified: codex 2026-07-11. Minor repair: `lem:staircase` requires `M>=3`; the `M=2` renewal base is direct and the theorem is unchanged. Novelty plausible, not certified

Evidence:
- `threads/result-audit/notes/2026-07-11-1421-q5-bipartite-log-bridge-audit.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-12-bridge-theorem-proved.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-11-bridge-renewal-theorem.md`; `paper/op_invariance/op_theorem.tex` (thm:logident and lemmas)

Dependencies: none

### 23. Self-injective reduction

Status: proved/agent (Q3 pass; conditional on proper quotients)

Statement: Self-injective reduction: for self-injective A (more generally whenever `Fac(inj) = mod A`) the faithful stratum is the single point `{mod A}`, so the faithful identity is trivial there and OP for A follows from OP for its proper quotients; the Brauer-tree campaign's content migrates to quotient algebras of Brauer trees (non-self-injective special biserial). Independently verified: codex 2026-07-11

Evidence:
- `threads/result-audit/notes/2026-07-11-1408-q3-localization-faithful-audit.md`; `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-0800-faithful-normal-form.md`; in paper as cor:selfinj, `paper/op_invariance/op_theorem.tex`

Dependencies: none

### 24. AR-duality reformulation of row 3

Status: proved/agent (the equivalence; the statement itself now follows from row 3)

Statement: AR-duality reformulation of row 3: `#K_Q = #K_S` <=> op-invariance of `e(A) = #{N ind nonprojective : Ext^1(N,A) = 0}` (via `Ext^1(N,A) iso D Hombar(A, tau N)`, so `Ext^1(N,A)=0 <=> tau N in Fac(inj)` for N nonprojective) — the purely homological form of the settled baby conjecture, useful shape for Auslander-Bridger-style arguments at higher coefficients.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-0800-faithful-normal-form.md`

Dependencies: faithful-coefficient:3

### 25. The faithful relative AR-defect hypergraph is built natively on one algebra

Status: verified-computationally in exactly the stated 16-algebra library and opposites over `GF(2)`

Statement: The faithful relative AR-defect hypergraph is built natively on one algebra: kill digraphs, graded defects, minimal covers, cones, and tau/AR transports.  FL1, trace-vs-closure, and opposite-duality controls pass on the nine base algebras and opposites plus seven extended controls.

Evidence:
- `2026-07-11-1412-claude-fl1-defect-hypergraph.md`; `2026-07-11-1443-claude-fl1-orbit-balance.md`; paired `faithful_defect_hypergraph` artifacts; `experiments/faithful-coefficient/faithful_defect_hypergraph_qpa.py`

Dependencies: none

### 26. Level-one lemma kit

Status: proved/agent

Statement: **Level-one lemma kit.**  The AR defect is an Auslander corner and an Ext defect; projective outsiders are never victims and projectives in `K_Q` are projective-injective; coverability is the coatom condition; projective kills admit the top-isotypic criterion; kill relations unroll and recurse through meshes; adjacency transports factor incidence; tau-orbits have polarized projective/injective endpoints; and the stable-equivalence corner formula places S-kill data in `B_Q` one tau-step left.

Evidence:
- `2026-07-11-1412-claude-fl1-defect-hypergraph.md`; `2026-07-11-1421-claude-fl1-mesh-transport.md`; `2026-07-11-1443-claude-fl1-orbit-balance.md`; `2026-07-11-1450-claude-fl1-alternation.md`; oracle promotion in `2026-07-11-1522-claude-orbit-graded-verdict.md`

Dependencies: none

### 27. Coverability marginal theorem

Status: proved/agent (invariance corollary conditional on `op-invariance:7`; inherited audit caveat retained)

Statement: **Coverability marginal theorem.**  Uncoverable outsiders are the coatoms of `L_Q` minus projective-injectives; hence the number of coverable outsiders is op-invariant conditional on the cross-thread corank-one coefficient theorem.  The killer/coverable `2x2` cells flip on `D_4` while both marginals remain invariant.

Evidence:
- `2026-07-11-1412-claude-fl1-defect-hypergraph.md`

Dependencies: op-invariance:7

### 28. Refined hypergraph aggregates—victim and edge counts, defect/top-defect multisets, cone multisets

Status: refuted; verified-computationally in the row-25 certificate scopes

Statement: Refined hypergraph aggregates—victim and edge counts, defect/top-defect multisets, cone multisets, minimal-cover profiles/totals, and killer/coverable cells—are not op-invariant, with exact witnesses among `D_4`, lollipop, loop-two-exits, star-tail, and string-cycle.

Evidence:
- `2026-07-11-1412-claude-fl1-defect-hypergraph.md`; paired row-25 artifacts

Dependencies: faithful-coefficient:25

### 29. Pointwise level-one transports are refuted

Status: refuted in the exact recorded `GF(2)` witness scopes

Statement: Pointwise level-one transports are refuted: naive `SigmaTau`, tau-inverse killer transport (including the projective/injective repair), and mesh-walk edge transport all fail.  Mesh-walk failure has the three recorded boundary types: diagonal collision, core landing, and cover failure.

Evidence:
- `2026-07-11-1412-claude-fl1-defect-hypergraph.md`; `2026-07-11-1421-claude-fl1-mesh-transport.md`

Dependencies: none

### 30. The FL1-orbit ballot conjecture fails

Status: refuted, no independent audit or owner check

Statement: For representation-finite bound tree algebras over any field the Q- and S-killer totals can differ on a linear translation orbit, even without interior killers. A proper prefix read from the projective end can already contain more S-killers than Q-killers. A representation-finite bound quiver algebra over any field can have killer counts (0,1) on a three-element periodic translation orbit.

Evidence:
- [Linear orbits](notes/2026-12-31-183842-orbit-ballot-counterexamples.md)
- [Periodic orbit](notes/2026-12-31-185230-cyclic-killer-imbalance.md)
- [Original formulation](notes/2026-07-11-1443-claude-fl1-orbit-balance.md)

Dependencies: none

### 31. Stable-boundary semisimple-leaf lemma and obstruction

Status: proved/agent (one-way lemma, any basic artin algebra); refuted and verified-computationally (converses, exact `D_4` presentation over `GF(2)`)

Statement: **Stable-boundary semisimple-leaf lemma and obstruction.** If `pBe_uB` lies in `soc(pB)`, it is inclusion-minimal among nonzero coordinate ideals; dually for `Be_uBt` in `soc(_B Bt)`.  The converses and all simple-support/multiplicity counts fail for the special stable-Auslander marking of hereditary `D_4`: both leaf counts are 7, with six nonsimple row minima and four nonsimple column minima.  This refutes the reduction, not FL1.

Evidence:
- `2026-07-11-1928-stable-socle-top-obstruction.md`; paired `stable_boundary_socle_probe` artifacts

Dependencies: none

### 32. OGR (orbit-graded Ringel) is refuted

Status: refuted (OGR, exact `GF(2)` witnesses); proved/agent (R1 only)

Statement: **OGR (orbit-graded Ringel) is refuted.**  The proposed per-tau-orbit equality `|K_Q intersect O|=|K_S intersect O|` fails on `comm_square_tail`, `crossing_tail`, and their variants; the original 16-case pass was a census artifact.  `grid_2x3` passes, so the failure is tail asymmetry.  Lemma R1 survives: the two orbit contents equal their respective Ext-vanishing counts, with endpoint terms handled by the Auslander--Bridger sequence and duality.

Evidence:
- `2026-07-11-1522-claude-orbit-graded-verdict.md`; correction `2026-07-11-1528-claude-ogr-refuted.md`; paired `faithful_orbit_graded` artifacts

Dependencies: none

### 33. The full orbit-graded faithful identity is refuted in middle ranks on D4, loop-two-exits, star-tail

Status: refuted; verified-computationally in the paired row-32 scopes

Statement: The full orbit-graded faithful identity is refuted in middle ranks on `D_4`, loop-two-exits, star-tail, string-cycle, and hereditary `D_5`; after the tail corrections even ranks `m` and `m+1` are not generally orbit-graded.  Unit cross-orbit charge migrations preserve total rank counts while changing orbit content.

Evidence:
- `2026-07-11-1522-claude-orbit-graded-verdict.md`; correction `2026-07-11-1528-claude-ogr-refuted.md`

Dependencies: faithful-coefficient:32

### 34. A common word for the two faithful boundaries

Status: proved/agent, no independent audit or owner check

Statement: For a representation-finite Artin algebra, sums of composition images in the costable boundary have coordinate lengths given by differences of valued factor-Hom lengths. For the projective and translated injective marks, saturated row and column sets of each size correspond by the two sorting directions of the same periodic word. This matches their minimal nonzero coordinate ideals. The faithful profiles admit a finite sorting test on `L+3` heights for full radical-layer bound `L`. In representation-directed type over an algebraically closed field they equal `q^N B_d(q^(-1))` for `N=|ind A|` and `d` the Demazure product of the AR word with injectives erased, with first faithful coefficient the number of Bruhat coatoms of `d`.

Evidence:
- [Proof](notes/2026-12-31-184347-one-word-for-both-faithful-boundaries.md)

Dependencies: faithful-coefficient:1, faithful-coefficient:26, op-invariance:14, op-invariance:30, op-invariance:31, op-invariance:32
