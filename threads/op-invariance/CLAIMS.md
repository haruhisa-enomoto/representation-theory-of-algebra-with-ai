# Durable claims: op-invariance

This is the compact present-facing prerequisite catalog.  It contains only
current non-subsumed reusable claims; proofs, computations, route history, and
superseded milestones remain in the linked notes and Git history.

### 1. Nakayama algebras

Status: proved/agent

Statement: For every basic finite-dimensional Nakayama algebra over an
arbitrary field, if `c_i=length(P_i)`, then
`R_Q(A;q)=R_S(A;q)=prod_i[c_i+1]_q`; indeed the quotient- and
submodule-closed lattices are products of chains of the projective and
injective lengths, whose multisets agree.

Evidence:

- `notes/2026-07-12-2355-codex-nakayama-cancellation-lattice-isomorphism.md`

Dependencies: none.

### 2. Radical-square-zero algebras

Status: proved/agent; independently verified by agent

Statement: If `A` is basic representation-finite over an algebraically closed
field with `(rad A)^2=0`, `G` is its full separated graph, and `v` is the
number of simples, then
`R_Q(A;q)=R_S(A;q)=P_{W(G)}(q)/(1+q)^v`.

Evidence:

- `../result-audit/notes/2026-07-11-1354-q1-radical-square-zero-audit.md`
- `../../paper/op_invariance/op_theorem.tex`, Section 6

Dependencies: none.

### 3. Branch-separated algebras

Status: proved/agent

Statement: Let `A=kQ/I` be representation-finite, monomial, and acyclic over
an algebraically closed field, with in- and out-degree at most two and every
length-two path through a branch vertex killed.  If the maximal strings have
`m_i` positions, `i_0` vertices lie on none, and `mu` vertices occur twice,
then
`R_Q(A;q)=R_S(A;q)=(1+q)^(i_0-mu) prod_i[m_i+1]!_q`.

Evidence:

- `../../paper/op_invariance/op_theorem.tex`, Section 7
- `../../archive/2026-07-11-structural-reset/agents/codex/2026-07-11-1300-branch-separated-theorem.md`

Dependencies: none.

### 4. In-degree-one string algebras

Status: proved/agent

Statement: For a representation-finite string algebra over an arbitrary
field whose quiver has in-degree at most one, let
`l_1(u)>=l_2(u)` be the two maximal outgoing path lengths at `u`, using zero
for a missing arm.  Then
`R_Q(A;q)=R_S(A;q)=prod_u Gauss(l_1(u)+l_2(u)+2,l_1(u)+1)`, including loops
and oriented cycles.

Evidence:

- `notes/2026-07-25-141304-descent-lemma-proved-claim-23-closed.md`
- `notes/2026-07-25-135033-flag-descent-telescope-for-cyclic-grids.md`
- `../../paper/op_invariance/op_theorem.tex`, Sections 2--5

Dependencies: none.

### 5. Projective-injective almost-split middles

Status: proved/agent

Statement: In a finite marked translation quiver with matched middle
supports contained in the projective-injective set, extend the translation
by fixing all projective-injectives and bijecting the remaining projectives
with the remaining injectives. The permutation sends the subsets whose
factor ladders all meet the projective boundary to those passing the dual
test. In the AR quiver of a representation-finite Artin algebra with this
property, it bijects quotient- and submodule-closed supports.

Evidence:

- `notes/2026-07-13-0623-codex-projective-injective-middle-tq-op.md`
- `notes/2026-07-13-0633-codex-projective-injective-middle-independent-audit.md`
- `notes/2026-07-13-0833-codex-endpoint-hook-normalization-correction.md`

Dependencies: none.

### 6. Dynkin quotients

Status: proved/agent; independently audited

Statement: Let `H=kQ` for Dynkin `Q` over an algebraically closed field and
`A=H/I`.  If the indecomposables killed by `I` represent `b` in an
Auslander--Reiten word for `w_0`, then
`R_Q(A;q)=R_S(A;q)=sum_(b<=v<=w_0)q^(|ind H|-ell(v))`.  The folded analogue
holds for quotients of representation-finite hereditary algebras over finite
fields.

Evidence:

- `notes/2026-07-12-2126-codex-dynkin-quotient-op-theorem.md`
- `notes/2026-07-12-2152-codex-dynkin-quotient-op-audit.md`
- `notes/2026-07-13-0130-claude-dqf-finite-field-dynkin-quotient-op.md`
- `notes/2026-07-13-0140-codex-dqf-independent-audit-and-grading-repair.md`

Dependencies: none.

### 7. Universal numerical coefficients through level four

Status: proved/agent; faithful-core repair independently audited

Statement: For a basic representation-finite algebra over an algebraically
closed field with `n=|ind A|`, the coefficients of `R_Q` and `R_S` agree in
degrees `j` and `n-j` for `0<=j<=min(4,n)`; hence OP holds for `n<=9`.
Corank four also holds over any field when every Auslander--Reiten arrow has
valuation `(1,1)`. In the algebraically closed scope, each quotient B
contributes exactly one faithful triple on each side if its minimal
faithful core has size three or B is Morita equivalent to `kA_2`, and
zero otherwise.

Evidence:

- `notes/2026-08-01-224013-pointwise-faithful-proof-bottom-level-four.md`
- `notes/2026-08-01-215702-direct-faithful-factor-formula-level-three.md`
- `notes/2026-08-01-004049-level-three-structural-counterexample-and-faithful-core-repair.md`
- `notes/2026-08-01-004106-faithful-core-bottom-coefficient-repair-independent-audit.md`
- `../result-audit/notes/2026-07-11-1403-q2-low-coefficient-audit.md`
- `../result-audit/notes/2026-07-12-1439-corank3-coefficient-audit.md`
- `notes/2026-07-13-0455-codex-bottom-rank4-via-small-torsionless-core.md`
- `notes/2026-07-13-0507-codex-bottom-rank4-independent-adversarial-audit.md`
- `notes/2026-07-13-2151-codex-simple-corank4-proof.md`
- `notes/2026-08-09-173942-short-cosize-three-four-contact-proof.md`
- `notes/2026-07-13-0350-codex-acyclic-hook-definition-scope-correction.md`
- `notes/2026-07-13-1947-codex-rank4-corank4-consolidated-proof.md`
- `notes/2026-07-13-0415-codex-corank4-complete-assembly-independent-audit.md`
- `notes/2026-07-13-0452-codex-valued-corank4-independent-adversarial-audit.md`
- `notes/2026-08-02-130313-paper-gap-versus-primary-evidence-audit.md`

Dependencies: claims 1, 6, and 8; Ringel's torsionless--cotorsionless
cardinality theorem.

### 8. Annihilator localization and faithful strata

Status: proved/agent; independently verified by agent

Statement: For `C subseteq ind A`,
`cl_S cl_Q(C)=cl_Q cl_S(C)=ind mod(A/ann C)`.  Consequently OP for all
representation-finite algebras is equivalent to equality of the faithful
Q/S profiles for all their quotients.  A quotient-closed subcategory is
faithful exactly when it contains all injectives, and dually a
submodule-closed one is faithful exactly when it contains all projectives.

Evidence:

- `../result-audit/notes/2026-07-11-1408-q3-localization-faithful-audit.md`
- `../../archive/2026-07-11-structural-reset/agents/codex/2026-07-10-0700-localization-theorem.md`
- `../../archive/2026-07-11-structural-reset/agents/codex/2026-07-10-0800-faithful-normal-form.md`

Dependencies: none.

### 9. One-step factor induction loses ambient wall data

Status: proved/agent; proved/literature for one-way rejective descent

Statement: Deleting a projective and computing intrinsic factor closure does
not determine ambient quotient closure, already for hereditary inward `A_3`.
Right-rejective subcategories containing the projective descend to the
factor, but a converse induction requires additional ambient wall data.

Evidence:

- `notes/2026-07-14-202222-codex-one-step-projective-factor-induction-boundary.md`
- Iyama, `../../references/items/arxiv/math-0311281v1/source/CHAIN.tex`,
  Proposition 2.1(2)

Dependencies: none.

### 10. Rigid Q/S correspondence mechanisms fail

Status: refuted

Statement: Neither a universal grading-preserving linear intertwiner of the
Q/S closure operators nor a universal permutation of `ind A` can induce the
OP correspondence.  Explicit inward-`A_3` and seven-vertex mesh witnesses
rule out these mechanisms, without ruling out signed or
configuration-dependent constructions.

Evidence:

- `notes/2026-07-16-063238-claude-graded-intertwiner-refutation-and-cover-profile-map.md`
- `notes/2026-07-11-1634-hall-coideal-antipode-obstruction.md`
- `notes/2026-07-16-131023-codex-hom-order-and-valid-mesh-reciprocity-synchronization.md`

Dependencies: none.

### 11. Perpendicular corepresentability

Status: proved/agent

Statement: Over an Artin algebra, if `Q` is generated by `add E` and
`0->K->T_0->Q->0` is an epic right `add E`-approximation, then its extension
class induces naturally
`Hom_A(K,N)~=Ext_A^1(Q,N)` for every
`N` with `Hom_A(add E,N)=Ext_A^1(add E,N)=0`.

Evidence:

- `notes/2026-07-16-212630-claude-corepresentability-theorem.md`
- `notes/2026-07-17-003051-eorth-criticality-fullness-obstruction.md`

Dependencies: none.

### 12. Interval-alternating word meshes

Status: proved/agent; independently reproved by agent

Statement: Let `Q` be a word in a finite simply-laced graph such that every
two-letter edge projection has no internal constant run longer than one.
If `K_Q(t)` has diagonal `1`, predecessor-same-letter entries `t^2`, and
at each position `q` an entry `-t` at the last occurrence of every neighbor
after the same-letter predecessor (with no lower bound at a first
occurrence), then `Q` is Coxeter-reduced exactly when
`K_Q(1)^(-1)>=0`; in that case `K_Q(t)^(-1)` is coefficientwise nonnegative.

Evidence:

- `notes/2026-07-17-162632-interval-alternating-mesh-positivity-theorem.md`
- `notes/2026-07-17-163658-interval-word-reducedness-iff-mesh-positivity.md`
- `notes/2026-07-17-185208-representation-directed-graded-op-complete-proof-audit.md`

Dependencies: none.

### 13. Categorical closure and the mixed-basis criterion

Status: proved/agent; proved/literature for right rejectivity

Statement: In a Hom-finite Krull--Schmidt abelian category, a finite full
additive subcategory closed under summands is quotient-closed exactly when
its traces lie inside it, equivalently when it is right rejective.  For a
basic representation-directed algebra over an algebraically closed field,
with Hom matrix `H`, `K=H^(-1)`, and mixed matrix `M_D` using identity
columns off `D` and `K`-columns on `D`, `add(D^c)` is quotient-closed exactly
when `M_D^(-1)>=0`; transposition gives the submodule criterion.

Evidence:

- `notes/2026-07-18-092024-categorical-and-combinatorial-simplification-campaign-synthesis.md`
- `notes/2026-07-18-181648-abstract-trace-right-rejective-operator-tex-synchronization.md`
- `notes/2026-07-17-185208-representation-directed-graded-op-complete-proof-audit.md`
- Iyama, `../../references/items/arxiv/math-0311281v1/source/CHAIN.tex`,
  lines 519--540 and 771--850

Dependencies: none.

### 14. Representation-directed graded OP

Status: proved/agent; independently reproved by agent

Statement: If `A` is basic representation-directed over an algebraically
closed field, its Auslander--Reiten mesh word is reduced and represents an
element `w_A` of the Coxeter group, and
`R_Q(A;q)=R_S(A;q)=sum_(u<=w_A)q^(|ind A|-ell(u))`; the two closure
families are complements of the greedy-left and greedy-right supports.

Evidence:

- `representation-directed-graded-op-categorical-proof.tex`
- `notes/2026-07-20-164419-self-contained-literature-inputs-revision.md`
- `notes/2026-07-17-185208-representation-directed-graded-op-complete-proof-audit.md`
- `notes/2026-07-20-132807-streamlined-claim124-proof-audit.md`
- `notes/2026-08-02-130313-paper-gap-versus-primary-evidence-audit.md`
- `notes/2026-08-15-121258-terminal-rotation-proof-of-two-orbit-geometry.md`
- `notes/2026-08-15-122827-mesh-basis-reuse-and-first-simplification-audit.md`
- `notes/2026-08-15-124024-fixed-offset-dictionary-and-direct-discrepancy-proof.md`
- `notes/2026-08-15-124647-representation-directed-proof-simplification-resolution.md`

Dependencies: `op-invariance:12`, `op-invariance:13`.

### 15. Push-down transfer

Status: proved/agent

Statement: For a free admissible action of `G` on a locally bounded,
locally representation-finite category `R`, with `G` free on `ind R`,
push-down gives orbit-rank-preserving poset isomorphisms
`L_Q(R)^G~=L_Q(R/G)` and `L_S(R)^G~=L_S(R/G)`.  Thus OP downstairs is
equivalent to equivariant orbit-graded OP upstairs.

Evidence:

- `notes/2026-07-25-101023-pushdown-transfer-theorem.md`
- `notes/2026-07-25-101450-covering-literature-pin.md`

Dependencies: none.

### 16. Finite sorting does not descend equivariantly

Status: proved/agent; refuted for the asserted restriction mechanisms

Statement: The representation-directed sorting bijection is canonical under
Hom-compatible reorderings and self-equivalences, but it is not compatible
with restriction to convex finite windows.  Moreover independent endpoint
reflection on each full orbit fails on exact hereditary-`D_4` and
loop-with-two-exits controls.

Evidence:

- `notes/2026-07-25-104033-sorting-bijection-canonicity.md`
- `experiments/op-invariance/sorting_restriction_compatibility.py`
- `data/op-invariance/sorting_restriction_compatibility.json`
- `notes/2026-07-25-182310-full-cover-local-sorting-and-faithful-one-wall-theorem.md`
- `../../data/faithful-coefficient/faithful_orbit_graded.json`

Dependencies: `op-invariance:14`.

### 17. Full-cover local sorting

Status: proved/agent

Statement: Suppose a locally representation-directed category has a locally
finite Hom-compatible order, finite incoming and outgoing Hom support,
brick indecomposables, ordinary Auslander--Reiten meshes, and simply-laced
full-orbit ladder geometry.  Its full mesh word is locally reduced; the
complement of `D` is quotient-closed exactly when `D` is left-locally
sorted, and submodule-closed exactly when `D` is right-locally sorted.

Evidence:

- `notes/2026-07-25-182310-full-cover-local-sorting-and-faithful-one-wall-theorem.md`

Dependencies: `op-invariance:12`, `op-invariance:13`.

### 18. Free-deck voltage and cyclic recurrence reductions

Status: proved/agent

Statement: Arbitrary free groups occur as deck groups of standard
representation-finite algebras.  In the scope of claim 17, equivariant
left/right sorting has the common inverse `A_D=K_DD^(-1)` and criteria
`A_D>=0, -K_ED A_D>=0` versus `A_D>=0, -A_D K_DE>=0`.
For cyclic deck group, validity is recurrence in the finite reduced-word
automaton, and a partial monodromy `F` contributes
`1-det(I-F)=sum_(k>=1)(-1)^(k+1)tr Lambda^k F`.

Evidence:

- `notes/2026-07-25-211921-free-deck-and-signed-transfer-pause-checkpoint.md`

Dependencies: `op-invariance:15`, `op-invariance:17`.

### 19. Cyclic signed transfer and the virtual 0-Hecke character

Status: proved/agent. No independent audit or owner check of reversal.

Statement: For every finite-rank Coxeter system and k ≥ 1, the
label-separated operators `B_s^(k)=Λ^k E_s+q Λ^k U_s` on the canonical
finite reduced-word automaton give a 0-Hecke representation. The
virtual character `χ = Σ_{k≥1} (−1)^(k+1) χ_k` counts periodic
sorted masks by size on every word. It satisfies `χ(π_w)=χ(π_{w⁻¹})`
for every group element w.

Evidence:

- [Exterior action and character reduction](notes/2026-07-27-215419-cyclic-zero-hecke-action-and-character-reduction.md)
- [Reversal on all carriers](notes/2026-12-16-190459-periodic-coxeter-sorting-without-a-finiteness-condition.md#7-the-cyclic-0-hecke-character)

Dependencies: op-invariance:18, op-invariance:30.

### 20. Periodic wall signs and individual exterior characters

Status: proved/agent. No independent audit or owner check.

Statement: On every finite-rank Coxeter system the paired masks of
claim 30 have mutually inverse recurrent permutations under the
wall-sign identification, for every n-canonical automaton and the
minimal reduced-word automaton. The label-separated exterior traces
of claim 19 agree in each degree on any word and its reverse, also
with parameters per conjugacy class of generators. Each degree has
the same composition multiplicities as its transpose dual after
specialization over any algebraically closed field.

Evidence:

- [Doubled gallery, recurrent parts and individual characters](notes/2026-12-16-191209-periodic-wall-signs-and-individual-exterior-characters.md)

Dependencies: op-invariance:30. The 0-Hecke interpretation uses
op-invariance:19.

### 21. Exterior pair transport and the degree-one structure

Status: proved/agent; verified-computationally in the six-graph scope

Statement: In every exterior degree, the intertwiner equations are signed
Laurent two-cell transport on pairs of wedge states, with collisions forcing
zero components.  In degree one, `|x cap y|` is constant under cut shifts and
increases under blocked crossings, so the class digraph is acyclic;
R-connectivity implies consistency.  All six census graphs have consistent
degree-one transport and terminating kernel chains, but degree one alone has
no signed-exterior consequence.

Evidence:

- `notes/2026-07-29-093853-signed-exterior-block-duality-four-graphs.md`
- `notes/2026-07-29-090036-cyclic-exterior-reduction-correction.md`
- `notes/2026-07-27-234637-pair-transport-system-and-canonical-intertwiners.md`
- `notes/2026-07-28-013121-crossing-monotonicity-and-the-class-dag.md`
- `notes/2026-07-28-014011-r-connectivity-reduction-of-consistency.md`

Dependencies: `op-invariance:19`.

### 22. Uniform first hit for the original ladders

Status: proved/agent. No independent audit or owner check.

Statement: In any induced nonempty D of a valid translation quiver,
each source ever grounded by an original projective in the exact
clipped ladder is grounded by layer 2(|D|−1). This includes infinite
runs and sets with other ungrounded sources.

Evidence:

- [Reachable part and cofactor bound](../relative-program/notes/2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md#7-the-original-clipped-ladders-and-a-finite-cutoff)

Dependencies: op-invariance:23, relative-program:101.

### 23. Full rank and transpose symmetry of the clipped layers

Status: proved/agent. No independent audit or owner check.

Statement: For any induced restriction of a valid translation quiver
the mesh precomposition maps have maximal rank in every homogeneous
degree. The clipped ladder matrices with empty middles erased are the
graded mesh Hom dimensions, transposed under reversal.

Evidence:

- [Mesh presentation and reversal](notes/2026-07-28-095020-orbit-surgery-transpose-symmetry-mesh-category.md)
- [Full rank by radical layers](../relative-program/notes/2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md#7-the-original-clipped-ladders-and-a-finite-cutoff)

Dependencies: relative-program:83.

### 24. Exact core and door reduction

Status: proved/agent

Statement: For a valid translation quiver, exact deletability depends only on
its tau-core shape, selected internal `psi`-orbits, the deleted core set, and
the union `U` of selected external regions.  For each source it is
`e_z or (W_z cap U != empty)`, where `e_z` records internal grounding and
`W_z` its exact active core support.  Reversal preserves this finite-model
frame.

Evidence:

- `notes/2026-07-28-210107-cap-free-core-door-reduction.md`
- `notes/2026-07-28-192516-core-reduction-theorem.md`
- `experiments/op-invariance/tq_core_reduction_theorem.py`
- `experiments/op-invariance/tq_core_allfail_engine.py`

Dependencies: none.

### 25. A bijection at each fixed door

Status: proved/agent. No independent audit or owner check.

Statement: For each exact core and internal orbit choice of
[Problems A, B, C](OPEN-PROBLEMS-EXACT.md) and each prescribed door U,
the good core occupancies correspond bijectively to those of the
reversed model at the corresponding door, preserving size. This proves
all three aggregate identities.

Evidence:

- [Door construction](notes/2026-07-28-210107-cap-free-core-door-reduction.md)
- [Relabelling the blocks](notes/2026-07-28-202409-four-lemma-route.md)
- [Prescribed projective-injectives](../relative-program/notes/2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md#8-prescribed-external-projective-injectives)

Dependencies: op-invariance:24, relative-program:101.

### 26. Exact transfer and individual trace reversal for one tube family

Status: proved/agent, including a computer-assisted proof of trace reversal

Statement: For Problem B with `Delta={2,m-1}` the 38-state transfer
of the evidence gives the occupancy polynomial at door word w as
`tr M(w) − tr B(w) − tr C(w) + [w contains 1] x^m`. Each of the
three traces is itself invariant under reversing any binary word
over ℤ[x].

Evidence:

- `notes/2026-07-28-115042-tube-delta2-alive-law-transfer-theorem.md`
- `notes/2026-07-29-065409-delta2-exact-characteristic-zero-trace-reversal.md`
- `notes/2026-07-29-070511-delta2-alive-law-and-all-m-reflection-theorem.md`
- `experiments/op-invariance/tube_delta2_alive_law_transfer.py`
- `experiments/op-invariance/tube_delta2_exact_trace_reversal.sage`
- `data/op-invariance/tube_delta2_exact_trace_reversal.json`

Dependencies: op-invariance:24.

### 27. Recognition by runs for the gap-one chain

Status: proved/agent

Statement: For Problem A with `B={1}`, mark in every maximal occupied
run [p,q] the real entries at open doors and at the foot 0. Also mark
p when exactly one hole separates the run from its predecessor.
An occupancy is good exactly when every run has a mark of the parity
of q and every nonsingleton run has a real entry strictly above p.

Evidence:

- [Run and feed rules](notes/2026-07-28-214107-problem-a-gap1-exact-transpose-duality.md)
- `experiments/op-invariance/tq_problem_a_gap1_exact.py`

Dependencies: op-invariance:24.

### 28. The door polynomial for two chains with all inter-block orbits

Status: proved/agent. No independent audit or owner check.

Statement: For Problem C with all and only inter-block orbits on
(2,L), L ≥ 3, put n = L−1 and z = 1+x. Let u be the short door bit,
r the number of open long doors and k the number of maximal runs of
closed long doors. The occupancy polynomial is
`z^(1+r) + x z^(n+1) + x z^(n+2) − (1−u)(x z^(n−r) + x² + x³(n−r+k))`.

Evidence:

- [Original formula](notes/2026-07-29-081321-all-interblock-two-chain-theorem.md#4-closed-door-polynomial)
- [Reduction to zero runs](../relative-program/notes/2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md#8-prescribed-external-projective-injectives)

Dependencies: op-invariance:24.

### 29. Universal Artin level-two equality

Status: proved/agent; Ringel core-cardinality input proved/literature

Statement: For every Artin algebra `A`, quotient-closed and
submodule-closed two-element supports are in an annihilator-preserving
bijection.  Explicitly, both are parametrized by the ideals `I` for which
the corresponding minimal faithful core of `A/I` has two indecomposable
isomorphism classes.  Hence `|L_Q^2(A)|=|L_S^2(A)|` as cardinalities, and in
particular as finite numbers when `A` is representation-finite.  No
algebraic-closedness, splitness, or representation-finiteness hypothesis is
needed for the bijection.  In the algebraically closed representation-finite
scope, the contributing factors are exactly those Morita equivalent to
`k x k`, `kA_2`, or `k[epsilon]/(epsilon^2)`; their ideal count evaluates to
`binom(v,2)+m` for a basic algebra with `v` vertices and `m` arrows.

Evidence:

- `notes/2026-08-01-221449-level-two-ideal-formula-and-opposite-symmetry.md`
- `notes/2026-08-01-203103-universal-artin-level-two-equality.md`
- Ringel, *The torsionless modules of an artin algebra*, Theorem 1 and
  Corollary 1; Corollary 5 in the torsionless-finite case

Dependencies: `faithful-coefficient:1`, `faithful-coefficient:3`.

### 30. Periodic Coxeter sorting

Status: proved/agent. No independent audit or owner check.

Statement: For any Coxeter system, finite word R and diagram
automorphism σ repeat a mask with period m ≥ 1 on the blocks σ^i(R).
In every finite interval test each letter for right ascent starting
at 1 and multiply at selected positions. The two directions are in
bijection by the stable middle of finite opposite greedy sorts. This
preserves size per period, containment of every mask passing both
tests and the σ^m-twisted conjugacy class of the selected product.
It commutes with translation and grouping periods.

Evidence:

- [Arbitrary parabolics, adjunction on a gallery and stabilization](notes/2026-12-16-190459-periodic-coxeter-sorting-without-a-finiteness-condition.md)
- [Window bound when the repeating parabolic is finite](notes/2026-12-15-225827-middle-of-a-long-word-sorting-bijection.md)
- [Trace cancellation and signed formula under that hypothesis](notes/2026-12-15-222135-periodic-coxeter-sorting-by-descent-cancellation.md)

Dependencies: none.

### 31. Quotient–submodule equidistribution

Status: proved/agent. The supplied field counting proof was audited by an
agent. The sorting bijection and further refinements have no independent
audit. No owner check.

Statement: For every representation-finite Artin algebra A over R, the
quotient-closed and submodule-closed additive subcategories of mod A
are in bijection preserving the number of indecomposable isomorphism
classes, the exact common annihilator and the multiset of R-algebra
isomorphism classes of End(X)/rad End(X) over the indecomposable
classes X in the subcategory. In particular R_Q(A;q) =
R_S(A;q). The omitted sets are exactly the backward and forward
one-block masks, respectively, of the translation-orbit word on the
integer lift of the valued AR quiver. Their sorting bijection is
equivariant under isomorphisms of marked valued AR quivers and fixes
every subcategory closed both ways.

Evidence:

- [Direct proof by pairing roots with radical layers](notes/2026-12-15-231210-quotient-closure-by-pairing-roots-with-radical-layers.md).
- [Bijection and pointwise preservation of annihilators](notes/2026-12-15-225827-middle-of-a-long-word-sorting-bijection.md#5-what-the-bijection-preserves).
- [Valued AR lift, mixed matrix criterion, sorting and enumeration](notes/2026-12-15-222135-quotient-submodule-equidistribution-artin-algebras.md).
- [Fixed-point and Hecke proof, audit and residue division algebra refinement](notes/2026-12-15-235032-fixed-points-and-hecke-pairing-for-equidistribution.md).
- [Enomoto, Conjecture 1.2](https://arxiv.org/abs/2608.18024v2) for the finite-dimensional target over a field.

Dependencies: 30 for the sorting bijection. The separate count uses
Iyama, τ-Categories I §7.2, II §1.4 and arXiv:math/0307392v1, Theorems
2.1 and 3.3 and Lemma 2.5.1.

### 32. Finite valued AR graphs determine factor Hom lengths and quotient closures

Status: proved/agent

Statement: For a representation-finite Artin algebra, the finite valued
Auslander–Reiten translation graph with projective/injective marks determines,
for every subset K of indecomposable vertices, the composition lengths of
Hom spaces in (mod A)/[add K] over the source endomorphism rings, and dually
over the target endomorphism rings. It determines Fac M and Sub M for every
finite module M from its indecomposable summand support, all quotient-closed
and submodule-closed supports, their inclusion orders and size polynomials.
No standardness or field restriction is required; both valuations are retained.

Evidence:

- [Finite AR reconstruction audit](notes/2026-09-12-224139-finite-ar-reconstruction-and-enomoto-question-audit.md).
- [Independent uniform factor-ladder audit](notes/2026-07-12-1718-codex-factor-hom-correction-and-ladder-law-audit.md).
- [Valuation-scope audit](notes/2026-07-13-0436-codex-valued-corank4-scope-and-b2-obstruction.md).

Dependencies: Iyama, τ-Categories I, 7.2(2), 7.3; τ-Categories II,
1.3(5), 1.4(2)–(3), with source locators in the evidence.

### 33. Finite valued AR graphs determine approximations and homological dimensions

Status: proved/agent

Statement: For a representation-finite Artin algebra, its valued
Auslander–Reiten translation graph with projective/injective marks determines
the source and kernel of every minimal right add M-approximation of X, and
the target and cokernel of every minimal left add M-approximation, from
the summand support of M and the multiplicity vector of X. This includes
minimal projective covers, syzygies, minimal injective envelopes and
cosyzygies, with all indecomposable summand multiplicities. It also determines
every vertex's projective and injective dimensions and the algebra's global
dimension, allowing infinity. For a nonminimal right approximation,
specifying its source multiplicities also determines its kernel.
Both arrow valuations are retained; no standardness or field restriction
is required.

Evidence:

- [Normalized mesh matrix, projective covers, stable Hom and the kernel formula](notes/2026-09-12-224139-finite-ar-reconstruction-and-enomoto-question-audit.md).
- [Minimal approximation reconstruction through functor socles](../enomoto-questions/notes/2026-09-14-075808-eno018-minimal-approximation-reconstruction.md).

Dependencies: 32; Iyama I, 3.3(2), 4.1 and 7.1; representable AR
simple-functor resolutions and Artin duality, checked in the evidence.

### 34. Graded companions, integer covers, and finite-period transfer

Status: proved/agent; not independently audited or owner-checked

Statement: For every basic finite-dimensional representation-finite algebra A
over an algebraically closed field, its categorical graded companion A0 has
the same labelled Fac and Sub closure operators. The integer grading cover
has indecomposables X0⟨s⟩, X in ind A and s in Z, and every nonzero
nonisomorphism strictly decreases s. Forgetting grading identifies its
shift-invariant quotient- and submodule-closed supports with those of A0,
preserving orbit size. For every m≥1, the cyclic grading-cover algebra A_m
is representation-finite with m|ind A| indecomposables, and its closure
supports are exactly the m-periodic closed supports upstairs. Explicit
finite matrices T_Q(q),T_S(q) from bounded-degree trace/reject constraints
satisfy tr(T_Q(q)^m)=R_Q(A_m;q) and tr(T_S(q)^m)=R_S(A_m;q).
The equivalence between universal OP in this field scope and equality
of the two transfer determinants holds for this family of companions.

Evidence:

- [Graded companions and cyclic transfer](notes/2026-11-12-011917-graded-companions-and-cyclic-transfer-reduction.md), Sections 1–5.

Dependencies: 32; `multiplicative-basis-conceptual-proof:13`.

### 35. Periodic transfer spectra and primitivity

Status: proved/agent. No independent audit or owner check.

Statement: For the matrices of claim 34, the quotient and submodule
traces agree at every positive power and det(I−zT_Q(q)) = det(I−zT_S(q)).
Thus their nonzero spectra agree with multiplicities over an algebraic
closure of ℚ(q). Each transition graph has exactly one strongly connected
component containing cycles, and it is primitive. In particular the
Perron roots agree for every real q > 0, as do the irreducible factors
over ℚ(q) containing the eigenvalue branches equal to one at q = 0.

Evidence:

- [All periods and the determinant identity](notes/2026-12-15-222135-quotient-submodule-equidistribution-artin-algebras.md), Section 7.
- [Primitive components and the dominant factor](notes/2026-11-12-014320-periodic-boundary-bounds-and-dominant-transfer-factor.md), Sections 1–5.

Dependencies: 31, 34.

### 36. Split scalar extension preserves both closure lattices

Status: proved/agent; not independently audited or owner-checked

Statement: Let A be a finite-dimensional representation-finite F-algebra
such that End_A(X)/rad End_A(X) is F for every indecomposable X. For every
field extension K/F, A_K remains representation-finite and scalar extension
bijects indecomposable isomorphism classes. Under this bijection both the
quotient-closed and submodule-closed lattices agree separately, preserving
their ranks.

Evidence:

- [Split scalar extension and a covering-power counterexample](notes/2026-11-12-020510-split-scalar-extension-and-covering-power-counterexample.md), Section 1.

Dependencies: none.

### 37. Coarse-slice Markov transfer, Kalman core reduction, and adjoint seam structure

Status: proved/agent; not independently audited or owner-checked

Statement: In claims 34–35's algebraically closed scope, let H bound the
degree diameter of normalized graded representatives of A0 and d_alg bound
the nonzero algebra degrees of A0. For every integer p ≥ max(H,d_alg)+1, set
D1 = B_p and D2 = B_(2p) = [[D1,M01],[0,D1]]. Two-step seam products vanish
(M_(a-1,a) M_(a,a+1) = 0), no indecomposable meets three consecutive p-slices,
and closure in B_(Mp) (M≥2) and A_(Mp) (M≥4) is equivalent to pairwise
(S_a,B_(a,a+1),S_(a+1)) ∈ L_ε(D2). Defining (𝒯_ε^(p))_(S0,S1) =
q^|S0| K_ε^(p)(S0,S1), one has R_ε(A_(Mp);q) = tr((𝒯_ε^(p))^M) for all M≥4
and det(I−z𝒯_ε^(p)) = det(I−zT_ε(q)^p). Ideal quotients of
B_((m+3)p) satisfy claim 14 and equate u_(I_L)^(Q) (𝒯_Q^(p))^m v_(I_R)^(Q) =
u_(I_L)^(S) (𝒯_S^(p))^m v_(I_R)^(S) for all m≥0; if the Krylov subspaces
ℛ_ε,𝒪_ε contain the Fitting cores im((𝒯_ε^(p))^N) and im(((𝒯_ε^(p))^T)^N),
then det(I−z𝒯_Q^(p)) = det(I−z𝒯_S^(p)). On D2, (S0,B,S1) ∈ L_Q(D2) holds iff
∀Z∈B, ind(Ze0)⊆S0 and ind((Ze1)/(ZM01))⊆S1, and ∀Z_*∈ℬ01\B, either
(Tr_B(Z_*))e0 + Tr_(S0)(ann_(Z_* e0)(M01)) ≠ Z_* e0 or
ind((Z_* e1)/((Tr_B(Z_*))e1)) ⊈ S1; local bridges force rk(𝒯_Q^(p)) = 1,
every biclosed U ∈ L_Q(D1)∩L_S(D1) yields u_(I_U)^(Q) = (K_Q^(p))^T D_Q 1_(⊆U)
and v_(I'_U)^(S) = D_S K_S^(p) D_S 1_(⊆U), and claim 35's irreducible Perron
factor covers all nonzero transfer eigenvalues across basic representation-finite
algebras iff r = 1 universally. General core spanning remains open.

Evidence:

- [Coarse-slice Markov transfer, Kalman core reduction, and adjoint kernel structure](notes/2026-11-12-125147-coarse-slice-transfer-kalman-core-reduction-and-adjoint-kernel.md), Sections 1–5.

Dependencies: 14, 34, 35.

