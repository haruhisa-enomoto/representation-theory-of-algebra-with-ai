# Finite quotient halves over the original field

Date: 2026-11-18T18:35:17+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let A be a finite-dimensional k-algebra and (𝒯,ℱ) a bicompact torsion pair of finite right modules, with finite generators M,N respectively. Suppose I,J are two-sided ideals with IJ=0. In mod A/I assume that the restricted torsion class has finitely many indecomposables. In mod A/J assume the same for the restricted torsion-free class.

**Theorem.** The pair is functorially finite. Both finiteness hypotheses can be checked over k itself, including when the simple endomorphism division algebras are inseparable. In particular every square-zero extension of a representation-finite k-algebra satisfies Asai over k. So does any triangular algebra with two representation-finite diagonal blocks over k, for every finite connecting bimodule.

For example a quotient field k(s^(1/p),t^(1/p)) over k=𝔽ₚ(s,t) is representation-finite over k. Geometrically it becomes the truncated algebra on two commuting generators x,y with xᵖ=yᵖ=0. This has infinitely many indecomposables already in dimension two, with x a single nilpotent block and y any scalar multiple of x. The native hypothesis on a diagonal block applies directly in this situation.

## Real multiplicities of an endpoint

We prove a more general finite realization assertion. Let B be a von Neumann regular k-algebra with k central and a faithful normalized matrix rank. Suppose W is a nonzero right A-module with a commuting left B-action, finitely generated projective over B. Suppose Hom_A(M,W)=Hom_A(W,N)=0 and there is an exact sequence of bimodules

    0 → F → W → T → 0,                                                  (1)

with F,T finitely generated projective over B. As right A-modules require F∈Add G and T∈Add H for finite G,H, where Add denotes summands of arbitrary direct sums. Then a finite k-witness exists, as an extension of sums of indecomposable summands of H by sums of indecomposable summands of G.

We recall how to assign nonnegative real multiplicities to one endpoint X∈Add G. Replace G by its basic version, put Γ=End_A(G), and use the idempotents eⱼ for its indecomposable summands Gⱼ. The right Γ-module Y=Hom_A(G,X) is projective. It is finitely generated projective on the left over B since it is the kernel of finitely many equations on X and B is regular. For Sⱼ=Γeⱼ/(rad Γ)eⱼ define

    vⱼ = dim_B(Y⊗_Γ Sⱼ) / dimₖ eⱼSⱼ.

Here dim_B is the rank of the idempotent defining a finite projective. Every finite left Γ-module L gives a finite projective Y⊗_Γ L over B by regularity. Projectivity of Y over Γ and a composition series give dim_B(Y⊗_Γ L)=Σⱼ vⱼ dimₖ eⱼL. If U is a k-linear covariant additive functor on Add G preserving arbitrary sums and finite on G, evaluation identifies U(X) with Y⊗_Γ U(G), first on G, then on sums and split summands. Thus

    dim_B U(X) = Σⱼ vⱼ dimₖ U(Gⱼ).

This formula applies to subfunctors and quotient functors as well. Its proof uses each native simple division algebra in the denominator. [The endpoint calculation for proper presentations](2026-11-18-171450-asai-in-native-representation-dimension-three-without-separability.md#a-finite-list-of-possible-kernel-summands)

Write Fⱼ,Tᵢ for the indecomposable types on the two lists and vⱼ,uᵢ for the respective real weights. The underlying-space functor gives Σ vⱼ dim Fⱼ + Σ uᵢ dim Tᵢ=dim_B W>0. The functors Hom(M,−) at F and (−)⊗_A DₖN at T show that every positively weighted Fⱼ has Hom(M,Fⱼ)=0 and every positively weighted Tᵢ has Hom(Tᵢ,N)=0. Indeed F is a submodule of W and T is its quotient.

## Making the subspace inequalities functorial

For the incoming Hom test put U(X)=Hom(M,X) on the upper endpoint and V(X)=Ext¹(M,X) on the lower. For the outgoing test put U(X)=Tor₁ᴬ(X,DₖN) on the upper and V(X)=X⊗_A DₖN on the lower. Both are pairs of covariant functors commuting with sums. Every class e∈Ext¹(Tᵢ,Fⱼ) gives a linear map dₑ:U(Tᵢ)→V(Fⱼ), by pullback or the Tor connecting map. These maps are natural in both endpoints.

In either system let Iᵢ⊆U(Tᵢ), Jⱼ⊆V(Fⱼ) be arbitrary native subspaces such that dₑIᵢ⊆Jⱼ for every e at every pair. Replace Iᵢ by the sum of the images U(f)Iᵢ′ over all maps f:Tᵢ′→Tᵢ. Replace Jⱼ by the intersection of V(g)⁻¹Jⱼ′ over all maps g:Fⱼ→Fⱼ′. The first replacement enlarges the inputs and the second shrinks the outputs. The resulting tuples still satisfy every inclusion. Indeed V(g)dₑU(f) is the connecting map for the class obtained from e by pullback along f and pushout along g. Denote the new tuples by I′,J′.

They define covariant subfunctors on Add H and Add G. On arbitrary sums take the sums of the indicated subspaces, which every map of sums preserves by its components. The upper and lower lists consist of finite modules, so maps out of one summand have finite support. Splitting idempotents extends the subfunctors to summands. Equivalently every object of either additive class is a direct sum of the listed indecomposables: its projective module over the corresponding artinian endomorphism ring decomposes into those projectives, and evaluation recovers the object.

The connecting map for (1) sends I′(T) into J′(F). To verify this inclusion on the underlying k-spaces, use decompositions into copies of the two lists. Projecting to any lower copy and restricting to any upper copy gives exactly dₑ for the corresponding extension entry by naturality. Both functors commute with sums, so these componentwise inclusions suffice. The subfunctors and the connecting map respect the left B-actions by naturality, regardless of the decompositions chosen as A-modules.

In the incoming system the connecting map U(T)→V(F) is injective, since Hom(M,W)=0. In the outgoing system it is surjective, since W⊗_A DₖN=0 by field duality. Apply B-dimension to the injection of subfunctors in the first case, and to the induced surjection on quotients in the second. Undoing the enlargement and shrinkage gives, in the respective systems,

    Σᵢ uᵢ dim Iᵢ ≤ Σⱼ vⱼ dim Jⱼ,
    Σᵢ uᵢ codim Iᵢ ≥ Σⱼ vⱼ codim Jⱼ.                                  (2)

For finite endpoints the dual of the Tor connecting map is the pushout connecting map from Hom(Fⱼ,N) to Ext¹(Tᵢ,N), as follows by dualizing the tensor resolution. Thus annihilators turn the second line of (2) into the usual no-shrinking condition for that pushout map.

The constraints (2) have finitely many numerical rows for the fixed lists. Together with nonnegativity, the fixed zero weights for incompatible endpoint types and normalization of mass to one, they give a nonempty rational polytope. Take a rational vertex and clear denominators. The two operator spaces of extension entries have no shrunk k-subspace for the resulting multiplicities, by the [block-space criterion](2026-11-18-182300-extension-class-inequalities-and-large-summands-in-the-radical-and-socle-quotient.md#pullback-pushout-and-the-two-inequalities). Zero weights can be discarded, since tuples extend over absent types by zero inputs and full outputs. Nonshrinking persists geometrically. For a subspace of several diagonal copies, use its projection to the first copy and its intersection with the rest to add the two lower bounds for its image span. Induction proves nonshrinking on all finite diagonal sums. A geometric shrinking subspace and its image span would be defined over a finite extension and restrict to a shrinking native subspace for such a diagonal sum. The finite matrix blow-up theorem and intersection of the two nonempty opens in the same affine space of extension entries now give a finite witness. Density gives a k-point over infinite k, and restriction of scalars from a finite extension gives the native conclusion for every k. This proves the finite realization assertion.

## From the two finite halves to the endpoints

A directed union of finite modules in add G lies in Add G. In fact Hom_A(G,−) on this union is a filtered colimit of projectives over Γ, hence flat. Flat modules over an artinian ring are projective. For this last fact take a sum of indecomposable projectives mapping isomorphically on the semisimple top of the flat module, lifting the generators by projectivity. The map is surjective by nilpotence of the radical. Flatness makes the kernel inject on tensoring with Γ/rad Γ, so its own top vanishes and it is zero. Evaluation of Hom_A(G,−) tensored with G is an isomorphism on the original union, by the isomorphism on its finite terms and passage to their colimit. This proves the assertion.

There is a dual version useful for a torsion class. If every finite quotient of X belongs to a torsion class add H of finite modules, then X∈Add H. Every finite submodule of DₖX is dual to a finite quotient of X, since any independent finite list of functionals gives a surjection onto its finite coordinate space. Thus DₖX∈Add DₖH. Dualizing shows that X** is a summand of a product of members of the finite list add H uses. Products of copies of a fixed finite module Hⱼ are sums of Hⱼ, by choosing a vector-space basis of the product of copies of k. Hence X** lies in Add H.

Every finite submodule Y⊂X then maps into a finite summand H′∈add H inside X**. There is an A-map H′→X extending the identity on Y. In finite bases, existence is solvability of finitely many linear equations on elements of X with constants in X, prescribing A-linearity and the values on Y. The system has a solution in X** by inclusion. For its linear map on finite powers of X, the image of the double dual intersects the original codomain in the original image, by separation with k-linear functionals. Thus it also has a solution in X. The image of H′ in X belongs to the finite torsion class by quotient closure and contains Y. Consequently X is a directed union of finite modules in add H, proving the dual assertion. For modules annihilated by a specified ideal these arguments can be carried out in the corresponding quotient category.

If the pair in the theorem were not functorially finite, the [normalized rank theorem](2026-11-18-130524-normalized-matrix-ranks-detect-functorial-finiteness.md#finite-fibres-and-the-ring-of-matrices) would give a map from A into a regular rank algebra B with its regular bimodule W=B a common orthogonal. Take F=WI and T=W/F. The submodule F is killed by J because IJ=0, and T is killed by I. They are finite projective on the left over B, since I is finite-dimensional and a finitely generated left ideal and its quotient over a regular ring are projective.

Every finite submodule of F has zero Hom from M and thus belongs to the given finite torsion-free half on A/J. Every finite quotient of T has zero Hom to N and belongs to the given finite torsion half on A/I. The two union arguments put F and T in the required additive classes. Finite realization gives a nonzero finite common orthogonal, contradicting the original torsion pair. Taking I=J a square-zero ideal proves the extension case. For a triangular algebra take the two complementary vertex ideals in the order with zero product. This proves the diagonal block case in the stated field generality.

## Canonical implications

The two-ideal criterion for Asai can be applied to the finite torsion and torsion-free halves over the ground field without a geometric finiteness or separability assumption. More generally, no normalized rank witness in an actual counterexample can be an extension with finite-projective rank endpoints in the additive closures of two finite lists of native modules.
