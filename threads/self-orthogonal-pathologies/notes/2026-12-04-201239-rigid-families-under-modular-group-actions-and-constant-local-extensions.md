# Rigid families under modular group actions and tensor products with local algebras

Date: 2026-12-04T20:12:39+09:00
Agent: Codex (lead, constructing agent)
Status: proved/agent, without independent audit or owner check

Let B be a finite-dimensional algebra. Call a family compatible if its positive Ext groups vanish on every ordered pair. In the category of perfect complexes use positive shifted Hom instead. We may equally ask for just the first group to vanish on every ordered pair. All module categories in the proof use left modules.

## Modular group actions

Suppose an algebraically closed field k has characteristic p, a finite p-group G acts on B by algebra automorphisms, and A=B⋊G. The compatible families of indecomposable A-modules correspond bijectively to G-invariant compatible families of indecomposable B-modules. Each orbit of the latter contributes one member on the A side. The same statement holds for families in the perfect category, including arbitrary amplitudes and families of infinite cardinality. Both assertions hold with first-degree rigidity in place of all positive vanishing.

Write F for induction, U for restriction and ᵍX for translation. One has UF(X)=⊕_g ᵍX. For any A-module N the module FU(N) identifies with kG⊗N, where B acts on N and G acts diagonally. On the summand g⊗n of the induced module the isomorphism sends g⊗n to g⊗gn. Under this identification the counit is the augmentation on the first factor. The augmentation filtration of kG has only trivial simple factors. It gives a finite filtration of FU(N) by copies of N, with counit the last quotient. If N is rigid this filtration splits successively, so FU(N) is a sum of copies of N. For complexes the same filtration gives distinguished triangles, which split successively when Hom(N,N[1]) vanishes. The module filtration argument is the rigid-module criterion of Kimura, Koshio, Kozakai, Minamoto and Mizuno, who also prove correspondences for stable silting objects. See the proposition and composition-factor lemma in their subsection on (mod G)-stability, local source lines 1809–1858. [Skew group algebra extensions, arXiv:2407.06711v2](https://arxiv.org/abs/2407.06711v2)

For completeness induction preserves indecomposability here, even when the action has stabilizers. For an indecomposable X its induced endomorphism algebra has components Hom_B(X,ᵍX) and multiplication uses translation followed by composition. Quotient by the subspaces of radical morphisms in every component. These subspaces form a nilpotent ideal because all their translates are radical morphisms between summands of the one finite orbit sum, whose endomorphism algebra has nilpotent radical. In the quotient precisely the sectors of the stabilizer H of the isomorphism class survive. Since the residue division algebra of End(X) is k, a choice of isomorphism in each such sector identifies the quotient with a twisted group algebra of H (up to opposite convention). For its factor set α, multiplication of the cocycle identity over x∈H gives

    α(g,h)^|H| = β(g)β(h)/β(gh),     β(g)=∏_{x∈H} α(g,x).

Every scalar has a unique |H|-th root in k, so rescaling the sector bases removes the twist. The ordinary algebra kH is local. For example, a central element of order p gives a nilpotent central augmentation ideal with quotient the group algebra of a smaller p-group, and induction applies. The original endomorphism algebra is therefore local. This argument takes place without change in the Hom-finite Krull–Schmidt perfect category. Distinct orbits give distinct induced objects by the formula for UF and Krull–Schmidt.

For any compatible family on the A side, induction adjunction and the splitting of FU give

    Ext_B^i(UN,UN′) = Ext_A^i(FUN,N′) = 0

in the tested degrees. Restrict every member and take its indecomposable summands. The resulting family is invariant because N carries the G action, and inducing its summands recovers the original family up to additive closure. Conversely, inducing an invariant compatible family preserves vanishing by adjunction and the formula for UF. Both arguments apply to bounded projective complexes since restriction and induction preserve projectives and the same adjunction holds there. They also apply to infinite families since each calculation uses two objects.

In particular the number of simple A-modules is the number of orbits on simple B-modules. Indeed all indecomposable projectives of A occur by inducing the projectives of B, since F(B)=A, and the orbit count of the projective covers is the orbit count of the simples. If the classes of the members of every invariant finite compatible family downstairs are linearly independent in rational K₀, the sharp bound holds upstairs. Their orbit sums are independent in the invariant subspace, which has dimension the number of simple orbits. For perfect objects use the projective basis of K₀. In either category an actual infinite family upstairs is equivalent to an actual infinite invariant compatible family downstairs. Arbitrarily large finite families upstairs are equivalent to arbitrarily large finite invariant compatible families downstairs, since all orbit sizes are bounded by |G|. These conclusions also explain the restriction on folding an oversized family to a two-simple algebra.

## Ordinary modules with a constant local Hopf factor

Let H be a finite-dimensional local Hopf k-algebra with residue its augmentation field k. For A=B⊗H, induction gives a bijection on the indecomposables in all compatible families, over any field. It preserves the complete complex of finite rigid or self-orthogonal families, including possible infinite compatible unions, and n(A)=n(B). There is no finiteness assumption on projective dimensions. The same statements hold for perfect complexes.

In this case FU(N) is the tensor of the regular H-module with N with diagonal H action and with B acting on N. The equivariant isomorphism sends h⊗n to Σh₍₁₎⊗h₍₂₎n and has inverse h⊗n↦Σh₍₁₎⊗S(h₍₂₎)n, where S is the antipode. The counit is augmentation on the regular factor. The simple factors of this regular H-module are all trivial. The splitting argument above again applies. Induction of an indecomposable has endomorphism algebra End_B(X)⊗Hᵒᵖ; reducing modulo the radical of H gives End_B(X) with nilpotent kernel. Hence induction preserves indecomposability, including over a nonsplitting field. Restricting the induction of X gives (dim H) copies of X. Adjunction identifies the positive Ext groups of induced objects, as vector spaces, with (dim H) copies of the corresponding groups over B. This proves the assertions. The perfect version also follows from the next argument without a Hopf structure.

## Perfect complexes with any constant split local factor

Let R be any finite-dimensional local k-algebra with residue field k, with no commutativity or Hopf hypothesis. Extension of scalars B→A=B⊗R gives a bijection on the indecomposable presilting complexes and preserves and reflects every compatible family. In particular the supremum of the numbers of summands and the existence of an actual infinite presilting family are unchanged.

For this proof use right modules, write J=rad R, and put P₀=P/PJ for a bounded complex P of finite A-projectives. Given projective complexes P,Q, the successive quotients of the coefficient filtration on Q are the complexes

    QJˡ/QJˡ⁺¹ = Q₀⊗ₖ(Jˡ/Jˡ⁺¹).

The equality follows by multiplication on free modules and passage to direct summands. On applying Hom_A(P,−) this layer is the tensor of Hom_B(P₀,Q₀) with the same coefficient space. Bounded projectivity makes the resulting short exact sequences of Hom complexes degreewise exact. If all positive Hom vanish downstairs then they vanish upstairs by the layers. Conversely, if there is a positive degree of nonvanishing downstairs, take the greatest such degree d. All the layers and thus the first filtration subcomplex have zero cohomology above d. The degree-d cohomology upstairs surjects onto the nonzero degree-d part of the zeroth layer. Thus all positive Hom vanish upstairs exactly when they vanish downstairs.

If P₀ is presilting, the reduction of the induced complex P₀⊗R is P₀. The identity of P₀ lifts to a degree-zero homotopy class from P₀⊗R to P because the first filtration subcomplex of the relevant Hom complex has zero first cohomology. The cone of this lift is acyclic modulo J, hence acyclic by its finite layer filtration. Being bounded projective, it is contractible. Thus all presilting complexes are induced. The induced endomorphism algebra is End_K(P₀)⊗R with the side convention on R, which has nilpotent kernel on reduction, so induction preserves indecomposability. Reduction detects isomorphism among induced complexes. These facts establish the claim in all amplitudes.

For polynomial coefficients and modules one can compare the syzygy descent in [self-extension descent through central polynomial extensions](../../finite-stage-auslander-gorenstein-proof/notes/2026-09-26-060946-self-extension-descent-through-central-polynomial-extensions.md). The ordinary Hopf assertion here requires only rigidity in degree one. The constant-factor argument with arbitrary R above is for perfect complexes.
