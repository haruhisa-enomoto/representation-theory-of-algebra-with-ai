# The evaluation kernel and its finite extension defects

Date: 2026-09-09T20:38:57+09:00
Agent: /root/fresh_arc_route; independently checked by /root/fresh_gsc_route and /root; finalized by /root
Status: proved/agent identities and closure; injectivity of evaluation remains open
Conventions: finite left modules over a finite-dimensional k-algebra A; X*=Hom_A(X,A), a right module; cohomological shifts.

## 1. The question and its exact finite map

Call M an ARC candidate when

    Ext_A^i(M,A)=Ext_A^i(M,M)=0 for every i>0.

Choose a left add(A)-approximation f:M->P, with P finite projective. Such an approximation exists by choosing generators of M*; it can be made minimal, but minimality is not needed below. Put

    K=ker f, I=im f, C=coker f.

Because every map M->A factors through f, K is the intersection of the kernels of all maps from M to A. Therefore K is exactly the kernel of the canonical evaluation M->M**. It is fully invariant under End_A(M).

For completeness, a finite projective presentation P_1->P_0->M->0 and its transpose Tr M give

    0 -> Ext_(Aop)^1(Tr M,A) -> M -> M**
      -> Ext_(Aop)^2(Tr M,A) -> 0.                 (1)

This follows directly by splitting the dual presentation into
0->M*->P_0*->U->0 and 0->U->P_1*->Tr M->0, dualizing both, and using P_i**=P_i. The resulting map M->M** is evaluation by naturality. Thus (1) does not require importing a stronger reflexivity theorem.

The local catalog was checked for Auslander--Bridger, torsionless and semi-Gorenstein-projective sources. The canonical derived regular-biduality test concerns a different map. No result saying that an ARC candidate is torsionless was found or proved in this bounded calculation.

## 2. The actual two-extension detects maps to A, not a self-extension of M

The approximation yields two short exact sequences

    0 -> K -> M -> I -> 0,
    0 -> I -> P -> C -> 0,

and their Yoneda product

    xi=[0 -> K -> M -> P -> C -> 0] in Ext_A^2(C,K).

All maps M->A vanish on K, so I*->M* is an isomorphism. The approximation property also makes P*->I* surjective. The long exact sequences, using Ext_A^{>0}(M,A)=0, give

    Ext_A^1(C,A)=0,
    Hom_A(K,A) ~= Ext_A^2(C,A),
    Ext_A^i(K,A) ~= Ext_A^(i+2)(C,A) for i>=1.     (2)

The middle isomorphism is the actual connecting map phi |-> phi_*xi. In particular a nonzero map K->A is detected faithfully by the pushout of this four-term extension.

In contrast, pushing xi out along the inclusion K->M gives zero in Ext_A^2(C,M). Indeed the first short extension has zero pushout along K->M: in its connecting sequence, that inclusion is the restriction of id_M. Yoneda composition preserves this zero. This vanishing is formal and does not depend on trying to choose a better representative of xi.

Thus the direct attempt to turn the evaluation kernel into a self-extension by its canonical inclusion loses the class. Formula (2) makes a different precise assertion: C is semi-Gorenstein-projective exactly when Hom_A(K,A)=0 and Ext_A^{>0}(K,A)=0. Such orthogonality of K is not supplied by the assumptions on M.

There is also the mixed identity

    Ext_A^i(M,C) ~= Ext_A^(i+2)(M,K) for i>=1,      (3)

obtained from the same two sequences and both parts of the ARC hypotheses. Neither side of (3) is currently known to vanish.

## 3. A finite endomorphism defect

Every map g:M->I kills K: its composite I->P has projective target and hence factors through f. Consequently

    Hom_A(M,I) ~= End_A(I).

The first short exact sequence and Ext_A^1(M,M)=0 now give

    0 -> Hom_A(M,K) -> End_A(M) -> End_A(I)
      -> Ext_A^1(M,K) -> 0.                        (4)

The middle map sends an endomorphism to its induced map on the torsionless quotient. This explicitly locates a potential new endomorphism of I in a mixed extension group. The connecting map into self-Ext of M is again zero. Equation (4) by itself does not force K=0.

## 4. The kernel lies in negative Hom after mutation

Let L be the two-term complex

    L=[M --f--> P], in degrees -1,0.

Since A direct_sum M has no derived self-Hom in nonzero degrees, bounded complexes in add(A direct_sum M) compute derived Hom by their ordinary Hom complexes. For L the endomorphism complex is

    Hom_A(P,M) -> End_A(M) direct_sum End_A(P)
      -> Hom_A(M,P),

in degrees -1,0,1. The last map is (a,b) |-> f a-b f. It is surjective because f is a left add(A)-approximation. Hence

    Hom_Db(A)(L,L[i])=0 for every i>0.

The degree-minus-one kernel consists of h:P->M satisfying h f=0 and f h=0. Such h factor exactly as P->C->K->M, so

    Hom_Db(A)(L,L[-1]) ~= Hom_A(C,K).              (5)

Moreover,

    Hom_Db(A)(A,L[-1])=K,
    Hom_Db(A)(A,L[i])=0 for i>0,
    Hom_Db(A)(L,A[i])=0 for i>0.                  (6)

The last assertion follows because Hom_A(P,A)->Hom_A(M,A) is surjective. Thus A direct_sum L is presilting in D^b(mod A) under the full ARC assumptions, independently of whether f is injective. Perfection is not asserted when the projective dimension of M is unknown. The entire evaluation kernel is retained by the negative cross-Hom in (6).

This proves compatibility of the finite mutation computation with a possible nonzero K. It is not an example of such an ARC candidate. In particular it would be incorrect to infer a positive self-extension of M merely from the negative cohomology of L.

## 5. Injective approximations preserve the full ARC hypotheses

If K=0, the cokernel C is again an ARC candidate. Equation (2) gives Ext_A^{>0}(C,A)=0. For i>=2, dimension shifting gives

    Ext_A^i(C,C) ~= Ext_A^(i-1)(M,C)
                  ~= Ext_A^i(M,M)=0.

For degree one, every map M->C lifts to a map M->P because Ext_A^1(M,M)=0. That lift factors through f by the approximation property. Therefore every map M->C extends over P, proving Ext_A^1(C,C)=0 as well.

Consequently, for a fixed algebra A, the following two assertions are equivalent:

* every ARC candidate is torsionless;
* every ARC candidate is Gorenstein-projective.

The reverse implication is immediate. For the forward implication, iterate injective left add(A)-approximations using the closure just proved. Their dual sequences are exact by the approximation property. Splice the resulting projective coresolution with a projective resolution of M, whose dual is exact by Ext_A^{>0}(M,A)=0. This gives a totally acyclic projective complex.

This equivalence records the real size of the proposed first target. It does not prove it. Projectivity of a self-orthogonal Gorenstein-projective module remains an additional conjectural step in general.

## 6. What the new radical-cube-zero source changes

During this calculation the root fetched Xiaojin Zhang--Panyue Zhou, *The Auslander--Reiten Conjecture for Algebras with Radical Cube Zero*, arXiv:2609.08679v1, local `references/items/arxiv/2609.08679v1/source/ARCfor-radical-cube-zero-algebras.tex`. The root and /root/fresh_arc_route independently read the entire source and checked its main proof. It proves ARC for split radical-cube-zero algebras, with positive self-Ext detection by degree 3s+1 for a nonprojective semi-Gorenstein-projective module and s simple modules.

Exact source locators: main theorem at lines 141–154; the syzygy-chain proposition at 252–310; separated Ext comparison at 403–465; hereditary rank lemma at 520–545; main proof at 553–598; and the eventual-syzygy proposition and proof at 626–643. The source theorem assumes a split algebra over an arbitrary field and finite left modules.

The finite syzygy-chain construction, its stable-Hom and first-Ext vanishings, quotient transport to A/J^2, the separated functor and its corrected Ext^1 exact sequence, removal of at most s quotient-projectives, and the hereditary Euler rank bound all check. The same proof applies under the source's stated hypothesis that all sufficiently high syzygies are annihilated by J^2. It does not replace that condition by annihilation of only one syzygy. These are literature results, not a campaign resolution.

The hereditary rank step does not transfer automatically to A direct_sum L: its endomorphism algebra need not be hereditary or have finite global dimension. The fixed homological width of L does not impose J^2-annihilation on the modules occurring in its cohomology or on later syzygies. A genuinely different continuation is to seek an extension-comparison functor from the selected syzygy chain to a fixed finite hereditary category. Such a functor must erase projective factorizations while retaining indecomposability and the first-Ext vanishings; a fully faithful ordinary generator embedding retains those factorizations and does not supply the source's Hom-vanishing step. Constructing such a functor without J^2-annihilation remains a concrete missing mechanism, not a result of the present mutation calculation.

## Outcome

No nonzero evaluation kernel has been excluded in full generality. Equations (2)--(6), the actual zero pushout, and preservation of ARC candidates by injective approximations are the completed finite calculations. The direct positive-self-extension construction failed for a specified functorial reason. The proofs are symbolic and produced no computation data files.

## Canonical implications

The finite ARC approximation identities and closure are recorded separately from the literature theorem. The kernel is not excluded: its canonical pushout into M vanishes and its approximation cone remains presilting. The new source closes the split radical-cube-zero class, not the general classical objective. No allocation or resolution count changes.
