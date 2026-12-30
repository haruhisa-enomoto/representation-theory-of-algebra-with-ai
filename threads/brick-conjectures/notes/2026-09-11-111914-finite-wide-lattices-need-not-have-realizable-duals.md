# Finite wide lattices need not have realizable order-duals

Date: 2026-09-11T11:19:14.559790+09:00
Agent: /root
Status: proved/agent, with certified finite computational premises

## Question and scope

Haruhisa Enomoto's [public Questions, Wide subcategories](https://haruhisa-enomoto.github.io/questions/#wide-subcategories), checked September 11, 2026, asks whether, given an algebra Λ, some algebra Γ has wide Γ order-dual to wide Λ. Here wide means the inclusion lattice of full subcategories of finite-dimensional modules closed under kernels, cokernels and extensions. This is an existential realization question; failure of self-duality alone would not answer it.

The owner explicitly required **τ-tilting finiteness** for this target. Accordingly the exact selected question is: for every finite-dimensional τ-tilting finite algebra Λ, does there exist a finite-dimensional algebra Γ with wide Γ ≅ (wide Λ)^op? Requiring Γ to be τ-tilting finite as well makes no difference, because a finite wide lattice forces brick-finiteness. The earlier unrestricted Kronecker observation is outside the selected scope and is not counted.

**Negative answer.** Over every field k, take Λ=kQ/(ca,db), with arrows

```
a: 0 → 1       b: 0 → 2
c: 1 → 0       d: 3 → 0.
```

Products are in traversal order: ca is 1→0→1 and db is 3→0→2. Use right modules with row matrices in the arrow directions. This algebra has dimension 14, is representation finite, and has 21 indecomposable modules. There is no finite-dimensional algebra Γ, even over another field, whose wide lattice is order-dual to wide Λ.

The path basis consists of the four vertex idempotents, a,b,c,d, ac,cb,da, acb,dac, and dacb. This also verifies dimension 14 independently of the coefficient field.

This is union allocation 52 and resolution 37 (16 positive, 21 negative). The proof below is an agent proof awaiting owner checking. Publication priority is not asserted.

## A necessary condition for dual realization

Let C be a finite-dimensional algebra with finite wide C. Every brick B gives a distinct wide subcategory Filt(B), whose unique simple is B. Thus C has finitely many bricks and is τ-tilting finite.

For any W in wide C, the lower interval [0,W] is precisely wide W, since a subcategory of W is wide in W exactly when it is wide in mod C. All wide subcategories of a τ-tilting finite module category are functorially finite. Therefore W is equivalent to mod D for a finite-dimensional algebra D. Its bricks are bricks of C under the full embedding, so D is also τ-tilting finite.

The number of simple objects of a wide subcategory V of mod D equals the height of V in wide D. Indeed, every wide subcategory in the τ-tilting finite case is τ-perpendicular. The rank formula for τ-perpendicular reduction shows that a proper wide subcategory has strictly fewer simples than its ambient module category. Apply this inside each successive wide category: any strict chain below V has length at most its number of simples. Conversely, adjoining the simple objects of V one at a time gives a chain of Serre subcategories of V of that length. These are wide in mod D. This proves the height assertion without assuming that an arbitrary length category has a rank bound.

Semibricks of size j correspond to wide subcategories with j simple objects. Aoki–Higashitani–Iyama–Kase–Mizuno prove that, for every τ-tilting finite finite-dimensional D with n simples, the numbers of semibricks of sizes j and n−j agree. Consequently **every lower interval in a finite wide lattice has symmetric height counts**.

If (wide Λ)^op were wide Γ, an upper interval [V,mod Λ] would become a lower interval in wide Γ. It must therefore have symmetric rank counts whenever it is graded. The explicit upper interval below has rank counts (1,8,7,1), and its order-dual has counts (1,7,8,1). This contradicts the necessary condition and excludes every Γ.

The external ingredients, all for arbitrary fields, are checked at these locators:

- A. B. Buan and E. J. Hanson, *τ-perpendicular wide subcategories*, [arXiv:2107.01141v3](https://arxiv.org/abs/2107.01141v3), `source/BuanHanson_final.tex`: lines 129–130 (functorial finiteness in the finite case), 319–330 (module-category realization and nested wide subcategories), 348–349 (rank formula), and 845 (all wide subcategories are τ-perpendicular in the finite case).
- T. Aoki, A. Higashitani, O. Iyama, R. Kase and Y. Mizuno, *Fans and polytopes in tilting theory I: Foundations*, [arXiv:2203.15213v4](https://arxiv.org/abs/2203.15213v4), `source/arxiv-source.tex`, lines 574–591: semibrick counts are h-vector entries and are symmetric. Its g-finiteness hypothesis is finiteness of the basic two-term silting complexes, equivalent to τ-tilting finiteness.
- H. Enomoto, *Monobrick, a uniform approach to torsion-free classes and wide subcategories*, [arXiv:2005.01626v3](https://arxiv.org/abs/2005.01626v3), `source/arxiv-source.tex`, lines 618–619 (semibrick/wide correspondence), 1072–1112 (finite wide, finite bricks and τ-tilting finiteness).

All local source paths start with `references/items/arxiv/<version>/`. These literature results supply ingredients; the upper-interval obstruction and witness are the present argument.

## Complete module list and field independence

An uppercase letter in the following table denotes the inverse of its lowercase arrow. Words are identified with their reverses with every letter inverted. A trivial word is denoted S_i. M_j is the standard string module of row j, with a basis vector for each vertex occurrence and arrow matrices consisting of the indicated unit entries.

| j | String | Dimension vector |
|---|---|---|
| 0 | Bacb | (2,1,2,0) |
| 1 | cb | (1,1,1,0) |
| 2 | S_2 | (0,0,1,0) |
| 3 | BCAD, equivalently dacb | (2,1,1,1) |
| 4 | dCAD | (2,1,0,2) |
| 5 | AD | (1,1,0,1) |
| 6 | S_3 | (0,0,0,1) |
| 7 | S_0 | (1,0,0,0) |
| 8 | S_1 | (0,1,0,0) |
| 9 | CAb | (2,1,1,0) |
| 10 | acb | (2,1,1,0) |
| 11 | b | (1,0,1,0) |
| 12 | C | (1,1,0,0) |
| 13 | CAD | (2,1,0,1) |
| 14 | acD | (2,1,0,1) |
| 15 | a | (1,1,0,0) |
| 16 | D | (1,0,0,1) |
| 17 | cD | (1,1,0,1) |
| 18 | Ab | (1,1,1,0) |
| 19 | CA | (2,1,0,0) |
| 20 | BacD | (2,1,1,1) |

The quadratic signed-arrow automaton forbids immediate cancellation and the pairs ca, db and their inverses AC, BD. It is acyclic and has exactly 17 nontrivial strings modulo inversion, plus the four trivial strings. The verifier checks these counts, the gentle conditions and every listed word. Thus there are no bands. Butler–Ringel's string classification makes this list complete and pairwise nonisomorphic over every field. QPA independently exhausts AR knitting and matches all 21 strings over F2 and F3.

For the classification source see M. C. R. Butler and C. M. Ringel, *Auslander–Reiten sequences with few middle terms and applications to string algebras*, Communications in Algebra 15 (1987), 145–179, printed pages 157–161. The exact local item is `external:butler-ringel-string-algebras`; the checked source images and conventions are documented in the g-fan thread's [field-independence proof](../../g-fan-classification/notes/2026-09-06-091746-field-independence-of-finite-string-g-fans.md). That prior agent proof is reused only for the string and Hom arguments, not as a claim about wide lattices.

All these arrow matrices are partial permutation matrices. Hence every scalar equation for a homomorphism either equates two unknown coordinates or forces one coordinate to zero. The complete Hom-dimension table is therefore field-independent. No inference from selected characteristic tests alone is used.

Exactly the indices 0,4,9,14,19,20 have endomorphism dimension two; all other endomorphism dimensions are one. For completeness over nonclosed fields, each of the six exceptions has an explicit nonzero square-zero endomorphism. In the string bases ordered by occurrence, use the matrix E_12 at vertex 0 for indices 0,14,20, and E_21 for indices 4,9,19. At other vertices use zero, except that index 0 has the same E_12 at vertex 2 and index 4 has the same E_21 at vertex 3. These matrices commute with every arrow over the integers and square to zero. Thus these six modules are not bricks over any field, and the remaining 15 are bricks over every field. The certificate includes these endomorphisms and QPA checks them.

Since both the indecomposable list and every Hom-vanishing relation are field-independent, the torsion and wide reconstruction below, including its inclusion order, is field-independent.

## Reconstructing the wide lattice from the Hom table

Identify additive subcategories with subsets of {M_0,…,M_20}. For a subset X, form its right Hom perpendicular X^⊥. The torsion closure is the double perpendicular {}^⊥(X^⊥). This follows from the torsion-pair correspondence in a finite length category. Starting from zero and adjoining indecomposables followed by closure enumerates every torsion class: a closed set is reached by successively adjoining its members. The maintained finite-set helper computes these closures and the minimal strict inclusions.

For each torsion class T let U be the intersection of its lower covers, with U=T=0 at the bottom. Then

`W_T = T ∩ U^⊥`

is wide. Its simple objects are the brick labels of the arrows from T to its lower covers. As T varies these are exactly the wide subcategories. More explicitly, [U,T] is a meet interval, and Asai–Pfeifer's wide-interval theorem identifies its heart with the filtration closure of those labels. Their left-wide proposition identifies the same labels with the simples of W_L(T). The identity W_L(T(W))=W then gives surjectivity onto every wide subcategory.

Source: S. Asai and C. Pfeifer, *Wide subcategories and lattices of torsion classes*, [arXiv:1905.01148v2](https://arxiv.org/abs/1905.01148v2), `source/arxiv-source.tex`: lines 373–400 (meet intervals and the wide criterion), 944–970 (proof identifying the heart with the label filtration category), 988–999 (W_L∘T=id), 1123–1138 (lower-cover labels are the simples of W_L(T)). The source orients Hasse arrows downwards; the verifier stores covers upwards and takes incoming labels at T.

The certificate contains the full 21×21 Hom table, all 64 torsion classes, their lower-cover intersections, all 64 resulting wide module subsets and simple sets, and the complete inclusion covers. Independent enumeration of all pairwise Hom-orthogonal subsets of the 15 bricks agrees exactly with these 64 simple sets. Every wide cover raises the simple count by one. The whole lattice has ranks (1,15,32,15,1), and every lower interval passes rank symmetry.

Put B=M_3 and V=Filt(B)=add(B). For example, in the dacb basis one may write

```
a = [[1],[0]],  b = [[0],[1]],
c = [[0,1]],    d = [[1,0]].
```

The endomorphism ring of B is k and Ext¹(B,B)=0. The wide subcategories containing B are exactly those in the following table. A set denotes the indices of its simple objects, not necessarily all its indecomposables.

| Relative rank above V | Simple sets |
|---|---|
| 0 | {3} |
| 1 | {3,7}, {3,8}, {6,10}, {5,11}, {3,12}, {2,13}, {3,15}, {1,16} |
| 2 | {6,8,10}, {2,8,13}, {2,5,7}, {6,11,15}, {1,6,7}, {2,12,16}, {3,7,8} |
| 3 | {2,6,7,8} |

Membership is tested in the full wide module subset, not merely in its simple set. This matters: B need not be simple in a wide category containing it. The listed interval is graded with counts (1,8,7,1), proving the required obstruction.

## Certificate, provenance and selection audit

The [verification manifest](../../../results/brick-conjectures/wide-lattice-dual.md) supplies the commands and expected invariants. The committed verifier regenerates its own complete input from the 21 displayed strings; it does not require the earlier census files. Exact QPA checks pass over Q, F2 and F3; the all-field statement uses the separate proof above.

The algebra was selected from case 210 of the existing g-fan rank-four gentle catalog and the brick thread's closed Hom/completion catalog. The presentation and module list are reused prior work. The new property is nonrealizability of the dual wide lattice. This is distinct from, and does not resume or settle, allocation 50's arbitrary-rank gentle pairwise-completion classification.

An internal search of the brick and union ledgers, claims and notes, and the paper-conjecture settled index found no earlier resolution of this exact wide-dual question. Focused current public searches for wide-lattice dual realizability, Enomoto's question, counterexamples and rank symmetry found the question still on the author's page and the rank-symmetry ingredients above, but no matching solution. The target is a public webpage question, with no identified source-paper citation record on which to run a paper forward-citation query. This is a scope and eligibility audit, not a publication-priority certification. The owner's authorization includes Questions and free pivots, and all parallel-pool, four-conjecture and source exclusions remain in force.

## Canonical implications

The τ-tilting-finite wide-dual-realization question is refuted at proved/agent status. Claim 33 records the result. The fresh free-choice goal after the faithfulness resolution is achieved. The thread remains active under the owner's direction; no further goal or manuscript work is started by this checkpoint.
