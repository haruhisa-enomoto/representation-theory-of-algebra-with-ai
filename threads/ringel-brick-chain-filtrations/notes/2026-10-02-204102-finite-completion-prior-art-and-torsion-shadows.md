# Finite completion: prior art and torsion shadows

Date: 2026-10-02T20:41:02+09:00
Agent: Codex (Astra, high)
Status: literature comparison and agent mathematical observations.
Claim 26 remains proved/agent, not independently audited or owner-checked.
No publication novelty certification, manuscript changes, or reverse-forcing work.

## Conclusion for the current decision

The closest established language is **torsion shadows**, not a newly
defined kind of observation lattice. Fixed-module torsion decompositions,
finite interval partitions, finite stability fans, and restriction to
subcategories all have substantial prior literature.

The remaining possible contribution is precise and comparatively small:
for arbitrary finite M, construct a finite family of module tests,
realized by N=M direct-sum finitely many bounded-length bricks, such that
equality of torsion parts on N is a COMPLETE lattice congruence.
This refines the fixed-M partition without losing its information.
The core construction is a short corollary of the owner's solid-cut
finiteness plus a standard two-sided Hom-orthogonality argument.
The checked sources do not establish that completion theorem directly.
This is a provisional novelty boundary, not evidence of publication priority.

## Exact torsion-shadow comparison

Garver--McConville--Mousavand, *A categorification of biclosed sets of
strings*, arXiv:1808.10346v1, Definition 6.1 and Lemma 6.2 (p.15),
defines the C-torsion shadow of T as T intersect C, ordered by inclusion.
The local source is
references/items/arxiv/1808.10346v1/source/main.tex, lines 849--890.
The global subcategory convention at line 349 is full and
isomorphism-closed; no closure under submodules or quotients is imposed
in the general definition or lemma.

The shadow poset Q_C is always a complete lattice: it is closed under
arbitrary intersections, including the intersection of the empty family.
The restriction map preserves arbitrary meets. If C has only finitely
many indecomposable isomorphism classes and is their additive closure,
then Q_C is finite, simply because shadows are determined by membership
of those indecomposables. Thus **a finite lattice of tests by itself
is not the new part**.

For the finite closed brick set S in Claim 26 put C=add(S).
Then the candidate Sol(N) is order-isomorphic to Q_C, by
t_T(N) |-> T intersect C. The reverse test is exactly the finite-detection
argument in the original proof; ordinary membership of a general C
would not suffice. The isomorphism identifies actual torsion parts with
an existing type of shadow lattice.

### Why the general shadow lemma cannot settle the question as written

The arXiv lemma also asserts that arbitrary C gives a surjective lattice
map, including joins. That assertion fails under the stated conventions:

Take A=k(1->2), P the indecomposable length-two representation with
0 -> S2 -> P -> S1 -> 0, and C=add(P). Let T1=add(S1), T2=add(S2).
Both are torsion classes, both have zero C-shadow, and
T1 join T2=mod A. Its shadow is C. In the two-element shadow lattice,

    (T1 intersect C) join (T2 intersect C) = 0,
    (T1 join T2) intersect C = C.

C is full, additive, and isomorphism-closed, so the conventions do not
remove this example. The argument is independent of left/right choice
after passing to the opposite algebra if needed. The same witness inside
right A3 modules uses S1,S2 and P=[1,2]; this is checked below against
the existing exact QPA certificate.

The displayed proof at lines 881--884 computes shadow upper bounds by
requiring T_i contained in T. The actual requirement is only
T_i intersect C contained in T intersect C. Those conditions differ.
Meet preservation and the existence of joins in the target do not imply
that the restriction map preserves joins.

This is an agent-verified counterexample to the literal arXiv general
assertion, NOT a claim about a published erratum or a rejection of the
paper's special doubled-gentle-algebra results. Those special results
have not been audited here. The publisher page was identified through
DOI 10.1016/j.jalgebra.2019.10.041 (Journal of Algebra 546 (2020),
390--431), but direct retrieval returned HTTP 403; I have not compared
the journal body myself. Dot separately supplied a reviewer report
that indexed journal text has the same assertion; that is retained as
reported provenance, not substituted for a primary text I could inspect.
No correction was found in the focused discovery performed here.

### The sufficient property supplied by completion

It suffices that, for every X in the test family E and every torsion
class T, both t_T(X) and X/t_T(X) are represented in E. Then
T intersect E and T-perp intersect E determine one another by Hom
orthogonality. T membership handles arbitrary meets; torsion-free
membership handles arbitrary joins. The shadow is consequently a
complete quotient, not merely a complete lattice.

The [focused self-check](2026-10-02-202154-finite-completion-focused-self-check.md)
constructs such a finite E by recursion on solid cuts and composition
length. This is not an assumption true for every subcategory: C=add(P)
in the counterexample omits S1 and S2. Closure under ALL submodules and
quotients would also suffice but need not be finite. The useful point
is that closure under just the torsion endpoints can be finite.
We introduce no new name for such a subcategory.

## Closest primary results and the exact differences

All hypotheses below concern finite-dimensional modules unless a broader
ambient category is explicitly specified. A complete isomorphism of an
interval preserves joins/meets within that interval; this does not make
it a quotient map defined on the whole torsion lattice.

| Source and verified locator | Objects, operations and finiteness | Relation to the candidate |
|---|---|---|
| Pavon, *Detecting derived equivalences with the CHZ criterion*, 2509.12983v2, Section 1.3, pp.3--4; source lines 325--368 | For fixed M, groups all torsion pairs by the ACTUAL sequence 0->U->M->M/U->0. Nonempty fibers are intervals [tors(U), left-perp(M/U)]. No assertion that the partition is a congruence, or that the inclusion poset of parts is a lattice. | Exactly the uncompleted equivalence relation. Finite fibers/intervals do not imply a finite lattice quotient; the already recorded A3 example disproves that implication. |
| Enomoto, *Finiteness and growth of brick chain filtrations*, 2609.10217v2, Proposition 2.3 and Theorem 2.5; source/main.tex 349--395, 463--499; Corollary on finite labels 571--583 | Identifies solid cuts with torsion parts and proves that a fixed M has finitely many. Hence Pavon's partition is finite. | This is the load-bearing input and belongs to the owner's existing work. The finite recursive closure is the extra argument. Local Claim 13 already provides finite brick tests, but does not itself close the tests under their own torsion decompositions. |
| Garver--McConville--Mousavand, 1808.10346v1, Definition 6.1/Lemma 6.2, p.15; source/main.tex 858--890 | Shadows T intersect C under inclusion always form a complete lattice, finite when C is additively finite. Arbitrary meets are preserved. The blanket join assertion cannot be used under its literal hypotheses, as above. | Sol(N) is an existing shadow lattice for the completed brick tests. The remaining assertion is existence of a finite COMPLETE-QUOTIENT shadow retaining M. |
| Asai--Iyama, *M-TF equivalences on the real Grothendieck groups*, 2404.13232v3, Definition 3.1/Theorems 3.3 and 3.5; introductory statements source lines 447--520 | Abelian length category with finitely many simple isoclasses. Fixed M determines a finite complete generalized fan through two semistable torsion decompositions and support of the semistable factor. 'Complete' means a fan covers the weight space. | Finite fixed-module data is established here, but the parameter is a stability weight, with extra support data. It is not a map on all tors A preserving arbitrary lattice operations. Summand completion of M is not this fan completion. |
| Jasso, *Reduction of tau-tilting modules and torsion pairs*, 1302.2709v4, Theorem 3.12, p.12; sections/main-results.tex 8--23, 367--381 | For tau-rigid U, the interval [Fac U, left-perp(tau U)] is order-isomorphic to tors(U-perp intersect left-perp(tau U)) and to tors(C_U). | A reduction of one interval using a rigid object, not a quotient of all tors A for arbitrary M. C_U need not be tau-tilting finite. It does not promise retention of all decompositions of an arbitrary input module. |
| Asai--Pfeifer, *Wide subcategories and lattices of torsion classes*, 1905.01148v2, Theorem 4.2; source/arxiv-source.tex 340--365 (introductory version) | If U-perp intersect T is wide, [U,T] is isomorphic as a complete lattice to its torsion-class lattice via intersection. No general finite cardinality assertion. | Same interval/global distinction; wide reduction does not supply the finite family required here. |
| Adachi--Enomoto--Tsukamoto, *Intervals of s-torsion pairs in extriangulated categories with negative first extensions*, 2103.09549v1, Theorem 3.9; source/arxiv-source.tex 506--518 | Intervals of s-torsion pairs are poset-isomorphic to s-torsion pairs in their hearts. Extends interval reduction beyond wide hearts, including Tattar's quasi-abelian framework. | The user's own work already supplies this general internal-subcategory perspective. It describes ONE interval, not how all fixed-M fibers glue into a congruence. The construction does not assert finite completion. |
| Enomoto--Sakai, *ICE-closed subcategories and wide tau-tilting modules*, 2010.05433v2, Theorem A / Corollary 3.5 | ICE-closed subcategories are exactly torsion classes in some wide subcategories; their hearts and wide tau-tilting descriptions impose structural hypotheses. | Again, established relative torsion theory; neither an arbitrary finite test family nor its global evaluation congruence follows. The completion family is not asserted extension-closed, ICE-closed, or wide. |
| DIRRT, *Lattice theory of torsion classes: Beyond tau-tilting theory*, 1711.01785v4, Theorem 5.12; source/arxiv-source.tex 2507--2538 | For every ideal I, T->T intersect mod(A/I) is a surjective complete lattice map. Target is finite only with additional tau-tilting finiteness. | I=ann(M) retains all torsion parts of M, since their submodules and quotients are A/I-modules. But A/ann(M) can be tau-tilting infinite, e.g. faithful M over Kronecker. Thus this natural fixed-M route gives no finite quotient in general. |
| Schlegel, *Ideal Torsion Pairs for Artin Algebras*, 2405.19023v1, Proposition 2.4, Remark 2.5, Theorem 3.5 | Ideal torsion pairs correspond to all subfunctors of the identity; left C-determined torsion ideals correspond to A-End(C)-bisubmodules of a fixed C. The global lattice here is modular and generally infinite. | A genuinely fixed-object evaluation theorem, but for ideals/preradicals. Classical torsion radicals satisfy additional idempotence conditions and their lattice operations are not pointwise sum/intersection. This cannot convert our classical torsion evaluation into a complete homomorphism. |
| Treffinger, *Scattering diagrams for Artin algebras*, 2608.04233v1, Section 3, source/main.tex 715--804, 842--891, 918--922 | Restrictions to modules of length at most l, paired by Hom orthogonality; lattice quotients and inverse limit. Their cardinality is not generally finite. | Closest proof mechanism: replace the whole bounded-length class by a finite family closed under the relevant decompositions. Kronecker regular simples show why bounded length alone does not give finite cardinality. |

Primary URLs:
[Pavon](https://arxiv.org/abs/2509.12983v2),
[Enomoto](https://arxiv.org/abs/2609.10217v2),
[torsion shadows](https://arxiv.org/abs/1808.10346v1),
[M-TF](https://arxiv.org/abs/2404.13232v3),
[Jasso](https://arxiv.org/abs/1302.2709v4),
[Asai--Pfeifer](https://arxiv.org/abs/1905.01148v2),
[Adachi--Enomoto--Tsukamoto](https://arxiv.org/abs/2103.09549v1),
[Enomoto--Sakai](https://arxiv.org/abs/2010.05433v2),
[DIRRT](https://arxiv.org/abs/1711.01785v4),
[Schlegel](https://arxiv.org/abs/2405.19023v1),
[Treffinger](https://arxiv.org/abs/2608.04233v1).

## Is it already an immediate DIRRT corollary?

The checked DIRRT results do not remove the additional finiteness step.

- Theorem 3.11 gives complete congruence uniformity and brick forcing
  equivalence. This organizes congruences but does not itself supply a
  finite congruence separating arbitrary prescribed torsion classes.
- The congruence equiv_B in Proposition 3.14 (source 1589--1605) supplies
  the necessary subfactor condition on forcing. A fixed finite module
  can have infinitely many brick subfactors; a Kronecker projective of
  dimension (1,2) already has infinitely many regular simple quotients.
- Theorem 4.23 identifies forcing with filtration and pair-filtration
  orders under TAU-TILTING FINITENESS. Using it to deduce finite
  completions for arbitrary algebras would remove a hypothesis.
- Theorem 5.12 supplies algebraic quotients, with the cardinality
  obstruction just explained. The A3 twelve-element example happens
  to be algebraic; that example cannot establish a general reduction
  to quotient algebras.

Consequently the clean immediate-corollary route is from the owner's
solid-cut finiteness, using the finite endpoint closure already proved
in the self-check note, followed by standard shadow/Hom-orthogonality
machinery. Brick summands use Ringel's filtration results.
The profinite terminology is established (Barkley, 2502.05875v1,
Section 5); no new definition is needed. No forcing reverse inclusion
has been investigated.

## Reproducible evidence and coverage limits

The shadow counterexample is symbolic over every field. As a finite
check, the supplemental program below reads the existing QPA GF(5)
A3 certificate, pins its SHA-256, and verifies the witness T1=8,
T2=2, C supported by module index 4. Their global join is 26 and
restriction gives 0,0,16. It also confirms that C has exactly two
shadows. No new algebra or module operation is implemented.

Program:
experiments/ringel-brick-chain-filtrations/torsion_shadow_comparison.py
Output (ignored):
data/ringel-brick-chain-filtrations/torsion_shadow_comparison.json
Run:
uv run python experiments/ringel-brick-chain-filtrations/torsion_shadow_comparison.py

The repository forward-citation helper was run for 1808.10346v1.
Both Semantic Scholar and OpenAlex resolved and fully paginated;
the merged result contains nine citation records (including an apparent
duplicate bibliographic record). This is graph coverage, not a guarantee
of scholarly completeness. The owner's 2201.00595v1 is among the citing
works; its relevant citations concern core/shard orders, not a finite
completion theorem. No correction or exact general finite-completion
result was identified in the returned leads. Raw provenance is saved at
data/ringel-brick-chain-filtrations/torsion_shadow_forward_citations.json.

Discovery also screened relative torsion theories based on selected
exact structures and recent pseudo-torsion constructions inside a fixed
torsion class. Their changing ambient exact/morphism structures are not
an identified deduction of the candidate. Older sigma[M]/Wisbauer
literature, the inaccessible journal body, and possible unpublished
formulations remain gaps; no claim of exhaustive novelty is made.

## Canonical implications and handoff

Retain Claim 26's mathematical status and attach this boundary to its
evidence. Record torsion shadows as closest prior terminology in the
ledger/index. Stop the literature cycle at this distinction.

Recommended owner-facing claim:
'A finite complete-congruence refinement of Pavon's fixed-module
partition, realized by adding finitely many bounded-length bricks.'
It is plausible as a useful corollary of the owner's recent theorem,
not yet established as a new standalone research result. If it is
already known in another formulation, the remaining useful explanatory
question is why this particular finite completion retains both
torsion and torsion-free information; no new campaign is started.

The owner has now separately authorized the classification question: which finite complete quotients are realized by torsion-part evaluation? That follow-up is recorded separately; it does not change the novelty assessment above.


## Subsequent targeted comparison: the trim-lattice paper

[The focused trim comparison](2026-10-02-214940-trim-lattices-and-torsion-observations.md) adds an important
prior-art boundary. Asai--Iyama--Mousavand--Paquette,
arXiv:2506.13602v2, Proposition 5.9, already uses evaluation on the
sum of all bricks of a brick-finite algebra. Together with the
standard brick-membership argument, this gives the actual-submodule
order isomorphism tors A -> Sol(G), and likewise Sol(M direct-sum G).
This finite-global existence case must not be presented as new.

Their cited Aoki et al. fixed-module theorem describes graph/fan
contractions in the g-finite setting, not arbitrary complete lattice
congruences. The remaining candidate completion scope is a prescribed
finite M in a potentially brick-infinite ambient algebra, with finite
adaptive tests, the length bound and complete-congruence compatibility.
The source comparison does not certify publication novelty.

The same note proves the spine/direct-summand translation and checks
that our non-realizable eight-element quotient is trim, whereas its
realizable nine-element source quotient is not. Thus trimness is
neither a necessary nor sufficient criterion for exact module
realization of an arbitrary finite quotient map.
