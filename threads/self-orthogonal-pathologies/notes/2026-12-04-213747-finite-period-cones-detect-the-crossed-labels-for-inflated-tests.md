# Finite period cones defeat all inflated presenters for almost all labels

Date: 2026-12-04T21:37:47+09:00
Agent: Codex (finite_hull_040, constructing agent)
Status: proved/agent, without independent audit or owner check

Let C be the crossed five-simple algebra of [the crossed construction](../../enomoto-questions/CLAIMS.md#19-an-infinite-all-degree-self-orthogonal-family-over-one-ordinary-algebra), B its original four-level seed, L_n the inflation of the affine simple M_n, and e its new vertex. All modules below are finite and the field has characteristic zero. The argument constructs an ordinary finite witness for each index. It applies in particular to the three boundary tests K of [the boundary calculation](2026-12-04-210903-three-boundary-tests-in-the-crossed-enveloping-algebra.md), even though their finite inflated targets are exactly the desired semisimple category.

Fix n. Put M=M_n, embed M in a finite B-injective I, and write U=I/M. The old algebra has global dimension three. By dimension shifting in the second argument id_B U≤2; therefore the characteristic Hochschild class η_U in Ext_B³(U,U) vanishes. The bar sequence for two inflated modules lifts the class 1_U u to an element w_U∈Ext_C²(U,U). Indeed its first extra differential is η_U, and any higher differential exceeds the width-three seed. For every inflated X the associated graded of Ext_C^*(X,U) is Ext_B^*(X,U)⊗k[u]: the only possible extra differential is composition by η_U and therefore zero, and no later differential fits. Left composition with w_U on these groups has associated graded multiplication by u.

Choose an injection U→DB⊗T for a finite-dimensional space T and compose with the standard submodule DB⊗T⊂Ce⊗T. Write D for the cokernel. Since Ext_C^{>0}(U,Ce)=0, the connecting map Ext_C¹(U,D)→Ext_C²(U,U) is an isomorphism. Choose an ordinary extension 0→D→Y→U→0 representing a preimage of w_U. All its terms are finite. Its splicing with 0→U→Ce⊗T→D→0 gives w_U. The composite Ce⊗T→Y is the identity at e after identifying eY=T. Its cone Z has cohomology U in degrees −1,0 and triangle

    U[1] → Z → U →^{w_U} U[2].

For every inflated X, Ext_C^j(X,Y)=Hom_{D(C)}(X,Z[j]) for j>0, because the removed term Ce⊗T is positively right orthogonal to every inflated X.

Suppose Ext_B^{>0}(X,M)=0. Dimension shifting gives Ext_B^{>0}(X,U)=0. Thus Ext_C^*(X,U) is supported only in even degrees, and left composition by w_U is an isomorphism between consecutive even degrees, by the associated graded calculation. The long exact sequence of the last triangle shows Hom_C(X,Z[j])=0 for every j≥0, hence Ext_C^{>0}(X,Y)=0. On the other hand let X=M. Then Ext_B²(M,U)=Ext_B³(M,M)=k, and Ext_B¹(M,U)=0. In particular

    dim Ext_C²(L_n,U)=dim Hom_C(L_n,U)+1.

The cokernel of Hom_C(L_n,U)→Ext_C²(L_n,U) embeds in Hom(L_n,Z[1]) and has dimension one, since the associated graded map is injective. Hence Ext_C¹(L_n,Y)≠0. This explicitly disproves small-relative-projectivity of every L_n in the perpendicular of K.

More generally let X be any finite inflated C-module for which Ext_C^{>0}(X,L_n)=0, such that M_n is not a direct summand of X as a B-module. The positive bar-sequence vanishing first forces Ext_B¹(X,M_n)=Ext_B²(X,M_n)=0, and forces composition by η_M to be an isomorphism

    Hom_B(X,M_n) → Ext_B³(X,M_n).

In fact these middle columns cannot support or receive the width-three extra differential, and the polynomial copies of degrees zero and three have no other possible differential. Since ν_BM_n=M_n[3], the last Ext group is dual to Hom_B(M_n,X); its duality pairing with g:M_n→X evaluates η_M f g under the trace pairing. If η_M f were nonzero for some f:X→M_n, one could choose g with nonzero pairing, so f g≠0 in End(M_n)=k. This would split M_n off X. Thus the entire isomorphism is between zero spaces. All B-derived Homs from X to M_n vanish, so the constructed Y lies in X^⊥. For any finite sum of inflated testers, at most the finitely many marked indecomposable summands of the sum can escape this obstruction. Therefore no finite inflated presenter can put infinitely many marked labels among the projectives of its finite positive perpendicular. This statement concerns small relative projectives and uses an explicit finite witness, independently of the large-kernel resolving-closure obstruction.
