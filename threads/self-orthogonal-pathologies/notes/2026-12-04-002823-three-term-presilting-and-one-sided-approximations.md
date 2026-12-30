# Three-term presilting complexes and one-sided approximations

Date: 2026-12-04T00:28:23+09:00
Agent: Codex
Status: proved/agent

## Integral summand classes in projective dimension two

Let M be a finite-dimensional basic self-orthogonal right A-module with pd M ≤ 2. Write M₁,…,Mᵣ for its indecomposable summands. If the residue division algebra of every End(Mᵢ) is k, then the [Mᵢ] span a free direct summand of K₀(per A) with this ordered basis. In particular this holds over an algebraically closed field, and at r = n(A) these classes form an integral basis.

Indeed the two heart tilts in [boundedness-counterexample:85](../../boundedness-counterexample/notes/2026-12-02-213646-low-projective-dimension-and-two-radical-layers.md#modules-of-projective-dimension-at-most-two) give objects Yⱼ in Dᵇ(mod A) for which Hom(Mᵢ,Yⱼ[h]) is zero unless i=j and h=0. In that case its k-dimension is the dimension of the residue division algebra of End(Mᵢ). Consequently the integral Euler functionals χ(−,Yⱼ) take the [Mᵢ] to the coordinate vectors in ℤʳ under our residue hypothesis. They split the map ℤʳ → K₀(per A). Over an arbitrary field the same diagonal test gives rational independence.

## Three consecutive projective terms

Let P be a basic presilting complex of projectives over any finite-dimensional k-algebra A, represented in three consecutive degrees. Then |P| ≤ n(A). Over an algebraically closed field its indecomposable summand classes form a basis of a direct summand of K₀(per A). An infinite family with all mutual positive Hom zero cannot be represented in the same three degrees.

Shift the terms to degrees 0,1,2. Take minimal representatives Pᵢ for the summands. Let B be the diagram algebra whose finite right modules are complexes of A-modules in those degrees. It is the tensor of A and the radical-square-zero path algebra of the three-vertex line, with orientation chosen for right modules. Its semisimple quotient is three copies of A/rad A, so n(B)=3n(A). A homotopy equivalence between minimal complexes is an isomorphism of complexes. A decomposition of a minimal complex as a diagram is a decomposition into minimal complexes, and a nonzero minimal complex cannot be contractible. Thus the Pᵢ are distinct indecomposable B-modules.

For each indecomposable projective Q of A add the two diagrams D₀(Q) and D₁(Q) with identity on Q in degrees (0,1) or (1,2). They are distinct indecomposable projective B-modules and are contractible as complexes. Chang and Tang's projective resolution of a diagram with projective terms has length at most two and computes its positive Ext to any diagram Y as Hom in the homotopy category to Y shifted by the same degree. Thus the sum of the Pᵢ with all 2n(A) disks is a self-orthogonal B-module of projective dimension at most two. The projective-dimension-two bound applied to B gives |P|+2n(A) ≤ 3n(A). The assertion for an infinite family follows by taking finite direct sums. [Chang–Tang, arXiv:2608.20722v2, local source Tilting-completion-self-orthogonal.tex, lines 490–561 and 606–644](https://arxiv.org/abs/2608.20722v2)

There is a surjection K₀(per B) → K₀(per A) sending a bounded complex of projective diagrams to the Euler class of its total complex. Among the indecomposable B-projectives the disks go to zero and the endpoint stalks in degree two go to the indecomposable projective classes of A. These disks and stalks give the whole projective basis, so the disks span the kernel. In a bounded B-projective resolution of Pᵢ each coordinate is a resolution of the corresponding A-projective term. Taking first its resolution cohomology shows that its total complex is quasi-isomorphic to Pᵢ as an A-complex. Over an algebraically closed field the classes of all Pᵢ and the disks span a direct summand by the first section. Quotient by the disk classes to obtain the asserted direct summand in K₀(per A). Over any field the same quotient argument gives rational independence.

## Approximations and bounded injective dimension

Let W be a full additive summand-closed self-orthogonal subcategory of mod A. If W is contravariantly finite, then for each g ≥ 0 only finitely many isomorphism classes of indecomposable objects of W have injective dimension at most g. Dually, if W is covariantly finite, only finitely many have projective dimension at most g. In particular, if A has finite global dimension, either one-sided finiteness condition forces W to have finite type.

Write H(X)=Hom_A(−,X)|_W, as an object of the abelian category of additive contravariant functors from a skeleton of W to abelian groups. For each indecomposable injective I choose a right W-approximation W₀ → I. Then H(W₀) → H(I) is an epimorphism, with kernel H(K₁) for K₁ the kernel in mod A. Iterating on these kernels gives a projective resolution of H(I) with a single finite representable in every degree. Let F_g be the finite set of indecomposables occurring in these representing objects through degree g for all indecomposable injectives I.

Suppose W′ is an indecomposable in W outside F_g. Write S for the quotient H(W′)/rad_W(−,W′). It is zero at every indecomposable other than W′ and nonzero there. Applying Hom(−,S) to the resolutions and using Yoneda gives Extʲ(H(I),S)=0 for every injective I in mod A and 0 ≤ j ≤ g, with Ext⁰ meaning Hom.

If id W′ ≤ g, take an injective coresolution of W′ of length at most g. Applying H gives an exact sequence

    0 → H(W′) → H(I⁰) → H(I¹) → ⋯ → H(Iᵍ) → 0.

Indeed on evaluation at each member of W its positive cohomology is Ext to W′ and vanishes by self-orthogonality. Apply Hom(−,S) to the successive short exact sequences. Hom(H(W′),S) embeds in Ext¹ of the next cokernel against S, then in Ext² of the following cokernel, and eventually in Extᵍ(H(Iᵍ),S)=0. For g=0 the vanishing is immediate. This contradicts the nonzero quotient to S. Thus every such W′ occurs in F_g. Applying k-duality gives the covariant assertion.

## Canonical implications

The integral basis alternative in SOP-002 holds over algebraically closed fields. Its tilting and faithfulness questions are open. The three-term question in SOP-003 has a negative answer to excess over every field. The case of arbitrarily long complexes over an algebra of global dimension two is open. In SOP-016 an infinite all-degree self-orthogonal subcategory in finite global dimension admits neither right approximations for all modules nor left approximations for all modules.
