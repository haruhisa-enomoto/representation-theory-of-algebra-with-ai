# Durable claims: incidence-op

## Canonical claim packages

For the full incidence equality see [op-invariance:31](../op-invariance/CLAIMS.md#31-quotientsubmodule-equidistribution).

### 1. Hereditary Dynkin incidence algebras satisfy graded OP by the ORT Weyl-group formula over an algebraically

Status: proved/literature in exactly the algebraically closed Dynkin scope

Statement: Hereditary Dynkin incidence algebras satisfy graded OP by the ORT Weyl-group formula over an algebraically closed field.

Evidence:
- `op-invariance:14` and the ORT source audit cited there

Dependencies: op-invariance:14

### 2. Ik(P)^op ~= Ik(P^op); hence a self-dual poset is OP-trivial

Status: proved/agent (elementary incidence-basis proof)

Statement: `I_k(P)^op ~= I_k(P^op)`; hence a self-dual poset is OP-trivial.

Evidence:
- campaign convention; `2026-07-12-1130-codex-campaign-mandate.md`

Dependencies: none

### 3. Non-palindromic incidence profiles

Status: verified-computationally in the stated finite scope

Statement: Among the 23 certified representation-finite cases in the
recorded GF(2) census of connected non-self-dual posets on four to six
points excluding forest-Hasse hereditary controls, the common profile
need not be palindromic. The largest completed case has 38
indecomposables and 172,800 quotient-closed sets.

Evidence:
- `threads/op-invariance/notes/2026-07-12-0848-claude-opweak-round-handoff.md`; paired `poset_incidence_op_hunt_v1` artifacts

Dependencies: none

### 4. Forest Hasse diagrams

Status: proved/agent

Statement: A finite poset with a forest as its undirected Hasse diagram has hereditary incidence algebra equal to its Hasse path algebra. In particular the Dynkin-Hasse case has no nontrivial incidence relations.

Evidence:
- Between any two comparable vertices there is exactly one saturated path, since the underlying graph is a forest. These paths are the incidence basis with its usual multiplication.

Dependencies: none

### 5. Rigid closure correspondences fail

Status: refuted for the two rigid mechanisms

Statement: In the scope of `op-invariance:10`, neither a universal permutation of indecomposables nor a universal grading-preserving linear intertwiner of closure operators gives the comparison. The annihilator-preserving sorting bijection of `op-invariance:31` does not require either restriction.

Evidence:
- [Rigid correspondence obstructions](../op-invariance/CLAIMS.md#10-rigid-qs-correspondence-mechanisms-fail)
- [Periodic comparison](../op-invariance/CLAIMS.md#31-quotientsubmodule-equidistribution)

Dependencies: op-invariance:10, op-invariance:31

### 6. Every representation-finite incidence algebra is l-hereditary and representation-directed; each connected

Status: proved/agent (literature-backed ingredients; assembled proof not owner-checked)

Statement: Every representation-finite incidence algebra is l-hereditary and representation-directed; each connected component has a sincere directing indecomposable and is a representation-finite tilted algebra.  Over an algebraically closed field it is strongly simply connected and dismantlable.  The hereditary source need not be Dynkin.

Evidence:
- `2026-07-12-1250-codex-finite-type-structure.md`

Dependencies: none

### 7. For every representation-finite tilted algebra, the AIRT two-sector word is reduced, its inversion roots

Status: proved/agent

Statement: For every representation-finite tilted algebra, the AIRT two-sector word is reduced, its inversion roots label all indecomposable modules, first occurrences label exactly the indecomposable projectives, and reversal gives the opposite root order.

Evidence:
- `2026-07-12-1405-codex-airt-projective-adapted-root-word.md`

Dependencies: none

### 8. The Hom-adapted AIRT word and the full trace circuits

Status: proved/agent, no independent audit or owner check

Statement: For every representation-finite tilted algebra over an algebraically closed field, the AIRT word of claim 7, in any Hom-forward order, is the AR word with its module labels. Its leftmost and rightmost reduced-subword supports give the quotient and submodule deletion masks respectively. The rooted circuits of the quotient sorting closure are exactly the inclusion-minimal collective trace implications. This includes every representation-finite incidence algebra over that field.

Evidence:
- [Hom-forward comparison](notes/2026-07-12-1425-codex-hom-forward-root-word-theorem.md)
- [Mesh identification and circuits](notes/2026-12-31-184848-tilted-root-words-are-ar-words.md)

Dependencies: incidence-op:6, incidence-op:7, op-invariance:14

### 9. For C subset ind A, with complement D, add C is quotient closed iff the module classes with a summand in D

Status: proved/agent

Statement: For `C subset ind A`, with complement `D`, `add C` is quotient closed iff the module classes with a summand in `D` form a right ideal in the Boolean Hall support semiring.  This retains quotients of arbitrary direct sums and gives the complete trace Horn system.

Evidence:
- `2026-07-12-1430-codex-hall-pbw-bridge-audit.md`

Dependencies: none

### 10. For prefixes of Lusztig-good-order words every raw PBW coordinate right-ideal diagram is PDS; plane-support

Status: proved/agent

Statement: For prefixes of Lusztig-good-order words every raw PBW coordinate right-ideal diagram is PDS; plane-support completeness, in particular monomial LS straightening, implies equality of the two diagram families.  These hypotheses are sufficient, not automatic for heart words.

Evidence:
- `2026-07-12-1620-codex-cauchon-heart-word-boundary.md`

Dependencies: none

### 11. At a doubly irreducible point, the common-image lift Fim(N)=(N,im N(h),epi,mono) is additive fully faithful

Status: proved/agent

Statement: At a doubly irreducible point, the common-image lift `F_im(N)=(N,im N(h),epi,mono)` is additive fully faithful, preserves and reflects monomorphisms and epimorphisms, and induces surjections from both closure lattices onto those of the deleted incidence algebra.

Evidence:
- `2026-07-12-1630-codex-dismantling-common-image-and-all-point-obstruction.md`

Dependencies: none

### 12. For the fixed seven-point algebra IGF(2)(([2]x[4])\{(0,2)}) with 47 indecomposables, all 1,059,840

Status: verified-computationally over `GF(2)` for exactly this presentation

Statement: For the fixed seven-point algebra `I_GF(2)(([2]x[4])\{(0,2)})` with 47 indecomposables, all 1,059,840 quotient-deletion masks equal the lex-leftmost reduced-subword supports statewise under the Hom-adapted `E_7` word; 712 nonidentity Hom edges, 469 nontrivial complete FAC rules, and symmetric difference zero are certified.  Its common OP profile is non-palindromic.

Evidence:
- `2026-07-12-1605-codex-asymmetric-e8-grid-deletion.md`; `2026-07-12-1606-codex-e8-grid-asymmetry-correction.md`; `2026-07-12-1615-codex-e7-grid-statewise-hom-sorting.md`; paired `e7_grid_hom_sorting_certificate` artifacts

Dependencies: none

### 13. In the row-12 specimen all three doubly irreducible deletions recover complete Q/S base families, but

Status: verified-computationally over `GF(2)` in exactly the stated specimens

Statement: In the row-12 specimen all three doubly irreducible deletions recover complete Q/S base families, but corresponding lower-Q/upper-S fiber aggregates differ at every base rank; full diagonal profiles still agree.  The fixed five-point specimen has the analogous failure at every nonzero base rank.

Evidence:
- `2026-07-12-1630-codex-dismantling-common-image-and-all-point-obstruction.md`; paired `dismantling_all_fiber_obstruction` artifacts

Dependencies: incidence-op:12

### 14. The cyclic raw one-sided identity PR(si tau;t)=PL(tau sj;t) holds coefficientwise for all sixteen reduced

Status: verified-computationally in exactly the finite Coxeter/QuaGroup scope

Statement: The cyclic raw one-sided identity `P_R(s_i tau;t)=P_L(tau s_j;t)` holds coefficientwise for all sixteen reduced expressions of `w_0(A_3)`, including the four words whose raw PBW and PDS families differ.

Evidence:
- `2026-07-12-1620-codex-cyclic-one-sided-apr-reduction.md`; paired `a3_pbw_one_sided_counterexample` artifacts

Dependencies: none

### 15. Strong Bautista reflections preserve the Bruhat element

Status: proved/agent, no independent audit or owner check

Statement: For a basic representation-directed algebra over an algebraically closed field and a simple projective noninjective `S` with `Hom(tau^(-1)S,A)=0`, the APR reflection preserves the orbit graph and AR-word element. There is a size-preserving bijection from old quotient-closed sets to reflected submodule-closed sets matching omission of `S` to omission of the new simple injective. The Boolean Hall one-sided profiles agree along every finite chain of such steps. Transfer to quantum PBW tables requires the corresponding Hall-cell identification.

Evidence:
- [Word rotation, signed Grothendieck classes and the two descent flags](notes/2026-12-31-184959-strong-bautista-reflections-preserve-the-bruhat-element.md)

Dependencies: incidence-op:9, op-invariance:14
