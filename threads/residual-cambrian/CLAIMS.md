# Durable claims: residual-cambrian

## Canonical claim packages

Historical references to “ledger row `<ID>`” mean the claim with that stable ID in this catalog.

### 1. Basic calculus

Status: proved/agent

Statement: Basic calculus: `partial(C)` is submodule-closed, `nabla(D)` quotient-closed; both determined by one generator; `C` is a torsion class iff `C ∩ partial(C) = 0` (overlap lemma); no monotonicity or Galois connection between partial and nabla (fails already in A2).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-0917-residual-cambrian-projection.md`

Dependencies: none

### 2. Residual--Cambrian theorem

Status: proved/agent; independently verified with exact ORT/Reading source match (algebraically closed, right modules, sink-first `c`, right weak order)

Statement: **Residual--Cambrian theorem.** For every simply-laced Dynkin `Q`, `partial(C_w)=F_{pi_down^c(w)}` and `nabla partial(C_w)=C_{pi_up^c(w)}` via BGP sink-reflection recursion matching Reading. Thus residual fibers are Cambrian congruence classes, fixed quotient classes are torsion classes, and absorption holds in this hereditary scope.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1001-dynkin-residual-cambrian-theorem.md`; `threads/result-audit/notes/2026-07-11-1525-q8-hereditary-residual-cambrian-audit.md`

Dependencies: none

### 3. Linearly oriented An, all n

Status: proved/agent

Statement: Linearly oriented `A_n`, all n: same two identities, by an independent cutoff-vector/Lehmer-code record-minimum proof (`d_j < min(d_i..d_{j-1})` criterion (R)+(L)); absorption and deflation hold for this algebra. Independently reproved: codex 2026-07-10 (as the linear special case of the BGP recursion in row 2).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-0931-linear-residual-cambrian-theorem.md`; verification inside `archive/2026-07-11-structural-reset/scripts/python/residual_cambrian_fibers.py`

Dependencies: residual-cambrian:2

### 4. Residual fiber reciprocity

Status: proved/agent

Statement: Residual fiber reciprocity: `Theta: C_w^Q -> C_{w w0}^{Q^op}` satisfies `r(Theta C)=(N-|C|, |nabla partial C|, |partial C|)`, i.e. `H_{Q^op}(x,y,z)=x^N H_Q(x^{-1},z,y)`; fiberwise `w -> w w0` is a rank-reversing anti-isomorphism `Fib_c(v) -> Fib_{c^{-1}}(v*)`, `f_{c^{-1},v*}(q)=q^m f_{c,v}(q^{-1})`. Individual fibers need NOT be palindromic (alternating A3: `(1,1,2,1)` vs `(1,2,1,1)`). Uses Reading's Cambrian w0-anti-duality (literature; source in `references/items/papers/reading-sortable-elements-and-cambrian-lattices/source/`).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1010-residual-fiber-reciprocity.md`; verified 12,588 Weyl elements / 2,514 fibers over all A2–A5 orientations + 192 elements / 50 fibers of D4, 0 failures: `archive/2026-07-11-structural-reset/scripts/python/residual_cambrian_reciprocity.py`

Dependencies: none

### 5. Head/tail stable residual pair for EVERY radical-square-zero A=kQ/J² (no rep-finiteness needed)

Status: proved/agent

Statement: Head/tail stable residual pair for EVERY radical-square-zero `A=kQ/J²` (no rep-finiteness needed): `partial(C_H)=D_T`, `nabla(D_T)=C_H` with `C_H`=simples at arrow heads + isolated vertices, `D_T`=simples at arrow tails; overlap = simples at internal vertices; the pair is a classical torsion pair iff Q has no oriented length-two walk. First infinite source of genuinely non-torsion stable residual pairs (minimal case: rad²-zero linear A3, 13 fixed classes vs 12 torsion classes).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-0943-radical-square-zero-residual-pair.md`; boundary data `data/residual_bridge_comm_square_torsion.txt` + `archive/2026-07-11-structural-reset/scripts/gap/residual_bridge_comm_square_torsion.g` (comm. square: 52 fixed vs 46 torsion)

Dependencies: none

### 6. Absorption identities partial nabla partial = partial and nabla partial nabla = nabla are FALSE outside

Status: refuted

Statement: Absorption identities `partial nabla partial = partial` and `nabla partial nabla = nabla` are FALSE outside hereditary type: five-indecomposable cyclic Nakayama `k(1->2->1)/(ab)` with `C=add(S1,S2)`; infinite-family proof for every connected cyclic Nakayama algebra whose projectives share a simple socle; also fails inside rep-finite rad²-zero (transitive triangle `1->2->3, 1->3`, path `1->2->3`=0, 9 indecomposables), so failure is not a Loewy-length-3 artifact.

Evidence:
- counterexample memo `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1036-residual-absorption-counterexample.md` (+ triangle: `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1545-rad2-paired-separated-reduction.md`); certificates `results/residual_core_and_absorption.md`, `data/residual_bridge_generated_small.txt`, `data/residual_persistent_mechanism_audit.txt`; verifying scripts `archive/2026-07-11-structural-reset/scripts/gap/residual_bridge_absorption_counterexample.g`, `archive/2026-07-11-structural-reset/scripts/gap/residual_bridge_generated_small.g`, `archive/2026-07-11-structural-reset/scripts/gap/residual_bridge_mechanism_audit.g`

Dependencies: none

### 7. Alternating rejective normalization framing

Status: proved/agent

Statement: Alternating rejective normalization framing: quotient-closed = right rejective and submodule-closed = left rejective (Iyama Prop 1.5.2, literature: `references/items/papers/iyama-rejective-subcategories/source/CHAIN.tex`); `partial` = cokernel-support of the coreflection counit, `nabla` = kernel-support of the reflection unit; in preradical language `r_{partial C}=c(t_C)`, `t_{nabla D}=e(r_D)`, so the core maps are `ec` and `ce` (equalizer/coequalizer of Raggi et al., DOI 10.1142/S0219498802000136).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1200-alternating-rejective-normalization.md`

Dependencies: none

### 8. Nakayama deflation theorem

Status: proved/agent

Statement: Nakayama deflation theorem: `P(C)⊆C` and `Q(D)⊆D` for every finite-dimensional (split) Nakayama algebra; `partial(C)` = strict-record language of the reach function R relative to caps p (criterion (1)); reject boundary = last record.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1213-nakayama-residual-deflation-theorem.md`; verified on 278 cyclic Nakayama algebras / 181,104 quotient-closed classes, 0 failures: `archive/2026-07-11-structural-reset/scripts/python/nakayama_residual_records.py`, `data/nakayama_residual_record_theorem.txt`

Dependencies: none

### 9. Nakayama residual core theorem

Status: proved/agent

Statement: Nakayama residual core theorem: full core conjecture (`P⊆id, P²=P, Q⊆id, Q²=Q`) for all split Nakayama algebras. Mechanism: exact projected-reach formula `S(j)=p(j)` or `max(nu(j)-1, A(j))` + common-witness lemma. Fixed-core criterion: every top has a clear horizon or a cap rescue (9); torsion classes = bracket condition (10).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1320-nakayama-residual-core-theorem.md`; verified 278 cyclic algebras / 181,104 classes / 150,855 crossed-cap witnesses AND independent linear implementation, 625 linear algebras through 7 simples / 1,827,758 classes, 0 failures: `archive/2026-07-11-structural-reset/scripts/python/nakayama_residual_idempotence.py`, `data/nakayama_residual_idempotence.txt`, `archive/2026-07-11-structural-reset/scripts/python/nakayama_residual_idempotence_linear.py`, `data/nakayama_residual_idempotence_linear.txt`

Dependencies: none

### 10. Nakayama stable cores CoreQ(A) are closed under arbitrary intersections (closure system), but the skeleton is

Status: proved/agent

Statement: Nakayama stable cores `Core_Q(A)` are closed under arbitrary intersections (closure system), but the skeleton is NOT join-closed, NOT accessible, and anti-exchange fails (Kupisch series (2,2) witnesses all three) — so it is not a convex geometry.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1320-nakayama-residual-core-theorem.md` (section "The stable-core closure system"); 4,792,669 fixed-class pairs checked, 0 intersection failures, in `data/nakayama_residual_idempotence.txt`

Dependencies: none

### 11. Abstract persistent-witness reduction

Status: proved/agent

Statement: Abstract persistent-witness reduction: for `D'⊆D` submodule-closed, `r_{D'}(X)=r_D(X)` iff `L_D(X) ∈ D'`; hence idempotence `P²(C)=P(C)` follows (given both deflations) from finding, for each EXTREME point Y of `P(C)`, one witness X with Y a summand of `r_D(X)` and `X/r_D(X) ∈ partial(P(C))`. Strictly weaker than the refuted absorption; this is the designated mechanism for new families.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1320-nakayama-residual-core-theorem.md` (section "Abstract persistent-witness reduction", (12)/(13)); audits `archive/2026-07-11-structural-reset/scripts/gap/residual_bridge_mechanism_audit.g`, `data/residual_persistent_mechanism_audit.txt`

Dependencies: none

### 12. Rad²-zero folding + deflation

Status: proved/agent

Statement: Rad²-zero folding + deflation: for rep-finite `A=kQ/J²` with separated hereditary `B`, paired lift folds residuals exactly (`partial_A(C)=fold(partial_B(hat C))`, dually), `hat(P_A C)=Sat nabla_B Sat partial_B(hat C)`; middle Sat adds only sink simples, outer only source simples; consequently both deflation laws hold for every rep-finite rad²-zero algebra. Idempotence reduced exactly to the paired separated core lemma (PSC).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1545-rad2-paired-separated-reduction.md`; `archive/2026-07-11-structural-reset/scripts/gap/residual_rad2_separated_core_check.g`, `data/residual_rad2_separated_core_check.txt`

Dependencies: none

### 13. Rad²-zero residual core theorem

Status: proved/agent

Statement: Rad²-zero residual core theorem: full core conjecture for ALL rep-finite radical-square-zero algebras. Mechanism: the Sat-overlap `T ∩ F` consists of projective sink simples only; projective-overlap descent lemma (Ext¹(K,S)=0 descends the reject extension through the torsion quotient) builds a common trace/reject witness for every overlap simple; all nonsimple core objects self-witness. Second complete nonhereditary family after Nakayama.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1600-rad2-residual-core-theorem.md`; calibration audits as in row 11

Dependencies: none

### 14. Rad²-zero fixed cores are intersection-closed (closure systems on ind A, both sides). Classification

Status: proved/agent

Statement: Rad²-zero fixed cores are intersection-closed (closure systems on ind A, both sides). Classification: `Sat(T)` (T admissible separated torsion class) is fixed iff every sink simple `S ∈ T ∩ F` is Ext-protected: `Ext¹_B(Y,S)≠0` for some `Y ∈ F` (criterion (11)). Not a formal consequence of idempotence (P nonmonotone); canonical torsion representatives do NOT commute with intersection (exact rad²-zero A3 failure recorded).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1908-rad2-core-closure-system.md`

Dependencies: none

### 15. Linear kAn/J² stable-core enumerator

Status: proved/agent

Statement: Linear `kA_n/J²` stable-core enumerator: fixed cutoff words = words over {0,1,2} avoiding `(2,1,positive)` with left sentinel 2; rank polynomial recurrence `H_n=(1+q+q²)H_{n-1}-q³H_{n-2}+q³H_{n-3}`; torsion sub-skeleton satisfies the Pell-type `T_n=(1+q²)T_{n-1}+qT_{n-2}`; different dominant roots, so non-torsion stable cores are exponentially abundant (totals 2,5,13,36,100,277,...).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1615-linear-rad2-core-enumerator.md`; verified through n=10: `archive/2026-07-11-structural-reset/scripts/python/rad2_linear_core_polynomial.py`, `data/rad2_linear_core_polynomial.txt`

Dependencies: none

### 16. Linear kAn/J² copoint theorem

Status: proved/agent

Statement: Linear `kA_n/J²` copoint theorem: the stable-core closure system has exactly `n(n+1)/2` copoints (meet-irreducibles), canonically indexed by hereditary intervals `[i,j]` (= positive roots of untruncated `kA_n`): simple avoiders `A_i` and cap-rescue chains `B_{k,i}`; `P_i` has `i+1` maximal avoiders; the `A_i` cover adds `S_i` and `P_i` at once (the local anti-exchange obstruction).

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1918-linear-rad2-core-copoints.md`; verified through n=8 (copoint totals 1,3,6,10,15,21,28,36): `archive/2026-07-11-structural-reset/scripts/python/rad2_linear_core_copoints.py`, `data/rad2_linear_core_copoints.txt`

Dependencies: none

### 17. Positive-root copoint extension to other Dynkin trees is FALSE

Status: refuted

Statement: Positive-root copoint extension to other Dynkin trees is FALSE: the rad²-zero D4 outfork `k(1->2->3, 2->4)/J²` has 8 indecs, 72 quotient classes, 35 fixed cores, and 9 copoints, not the 12 positive roots of D4 (hereditary D4 star has 12). Copoint cover clusters can restore whole fork fibers (clusters `{4,5,6}`, `{3,4,5,6}`, ...). First hybrid QPA-oracle/Python computation per owner architecture.

Evidence:
- counterexample memo `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1930-rad2-copoint-root-counterexample.md`; certificates `data/rad2_core_copoint_qpa_cache.json`, `data/rad2_core_copoint_qpa.json`, `results/rad2_core_copoints_qpa.md`; verifying script `archive/2026-07-11-structural-reset/scripts/python/rad2_core_copoint_qpa.py`

Dependencies: none

### 18. General residual core conjecture

Status: open

Statement: **General residual core conjecture.** Deflation and idempotence of `P,Q` are open beyond Nakayama and radical-square-zero. Zero failures occur in the recorded cyclic-Nakayama, generated-string/monomial, Auslander-`k[x]/(x^3)`, bowtie, and larger QPA seed corpora through 22 indecomposables, but this is computational evidence only and is not an OP route.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1200-alternating-rejective-normalization.md`; `results/residual_core_and_absorption.md`; `data/residual_core_corpus_seed1.txt`; `data/residual_bridge_core_large_cases.txt`

Dependencies: none

### 19. Copoint cluster hypothesis

Status: parked

Statement: Copoint cluster hypothesis: for a copoint with one active overlap simple `S_v`, the root cluster `C^+−C` is the minimal top-v quotient fiber removing the Ext-protection defect. Proved only in the two displayed cases (rad²-zero D4 outfork, transitive triangle); general statement never attacked. Owner steering 2026-07-10 20:57: too narrow to be a main target unless it becomes an immediate lemma for a general construction.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1930-rad2-copoint-root-counterexample.md` (statement (5)); parking source: `archive/2026-07-11-structural-reset/agents/codex/CURRENT-RESEARCH-DIRECTIONS.md` ("Owner steering (2026-07-10 20:57 JST)" in section "Independent residual/Cambrian track")

Dependencies: none

### 20. Intersection-closure of fixed cores OUTSIDE Nakayama and rad²-zero

Status: open

Statement: Intersection-closure of fixed cores OUTSIDE Nakayama and rad²-zero. Passes every completed mechanism-audit case (lollipop, rad²-zero loop-with-two-exits, both bowties, hereditary calibrations) but is a theorem only for the two families of rows 10/14; evidence-only elsewhere.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1545-rad2-paired-separated-reduction.md` (computation section); `archive/2026-07-11-structural-reset/scripts/gap/residual_bridge_mechanism_audit.g`, `data/residual_persistent_mechanism_audit.txt`

Dependencies: residual-cambrian:10, residual-cambrian:14

### 21. Residual-rigidity boundary fact (owned by the pretorsion thread, cited here because it delimits this thread's

Status: proved/agent; independently verified: codex 2026-07-11 (Q7 audit)

Statement: Residual-rigidity boundary fact (owned by the pretorsion thread, cited here because it delimits this thread's objects): for rep-finite A and a pretorsion theory `(T,F)`, each of `partial(T)=F`, `nabla(F)=T`, `T∩F=0`, "(T,F) is an ordinary torsion pair" implies the others; hence `(T,partial(T))` is pretorsion iff T is a torsion class, and EVERY nonclassical stable residual pair (head/tail pairs with a length-two walk, non-torsion lollipop pairs, the six extra commutative-square pairs) is NOT a pretorsion theory.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2223-pretorsion-residual-rigidity.md`; `threads/result-audit/notes/2026-07-11-1510-q7-pretorsion-rigidity-audit.md`; theorem restated with QPA pair-census control (the commutative square's six nonclassical stable pairs are exactly its six pretorsion-rejected stable pairs) in `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2320-pretorsion-refactor-handoff.md`

Dependencies: none
